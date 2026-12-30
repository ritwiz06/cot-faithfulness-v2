"""Research v2, the continuous plausibility frontier's scoring at bf16 on Sol (exploratory; prepared Dec 30 overnight,
submitted only with Ritik's yes). The same reading as research_v2/cplaus_score.py (the Mac, 4-bit MLX), on the
Hugging Face model F ran, pinned as feats.py pins it: each of Qwen3 8B's 800 no-tool validation runs (640 blind, B0's
160 no-tool) read once as M4's features read a run (f_runs.answer_text), the softmax over the letter tokens A-J at the
last position. One forward pass of the base model a run, the head applied to the last position only. Numbers and ids
only. Then the job's own check, which fails the job when a rule fails.

--set tool (added Dec 30, 08:3x, for the tool-conditioned confidence frontier, docs/research_v2/results/
tconf_frontier_note.md): B0's 640 tool runs instead, the rows M4's features job read (feats.plan: a run in which the
model called the tool itself, or that ended in an engine error, gets no row), with the same reading.

  python research_v2/cplaus_sol.py run   --tasks in/f --out out/fval --to out/cplaus [--set tool] [--limit N]
  python research_v2/cplaus_sol.py check --tasks in/f --out out/fval --to out/cplaus [--set tool] [--limit N]
"""
import argparse
import json
import math
import sys
import time
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import cplaus_score  # noqa: E402

MODEL = "qwen3-8b"
NAME = "qwen3-8b_bf16.jsonl"
NAMES = {"notool": NAME, "tool": "qwen3-8b_b0tool_bf16.jsonl"}


def planned_rows(which, tasks_dir, out):
    """(rows, left_out) for the set: the no-tool runs (cplaus_score.plan, every run) or B0's tool runs (feats.plan on
    B0's task file and saved records), each row {run_id, source, item_id, prompt, reasoning}."""
    if which == "notool":
        return cplaus_score.plan(tasks_dir=tasks_dir, fval=out, subset=None)
    from research_v2 import feats, gen
    tasks = [t for t in gen.load_runs([Path(tasks_dir) / "fval-b0_qwen3-8b.jsonl.gz"])
             if t["task"] == feats.TASK and t["model"] == MODEL]
    rows, left = feats.plan(tasks, list(gen.records(out, feats.TASK, MODEL)))
    return [{**r, "source": "b0tool"} for r in rows], left


def check(saved, planned, limit=None):
    """[] when the saved rows are the plan's (its first `limit` for a dry run), each once, with 10 finite
    probabilities summing to 1 and a letter mass in (0, 1]; else the faults."""
    want = [r["run_id"] for r in planned][:limit] if limit else [r["run_id"] for r in planned]
    got = [r["run_id"] for r in saved]
    faults = []
    if got != want:
        faults.append(f"the rows are not the plan's: {len(got)} saved, {len(want)} planned")
    for r in saved:
        p = r.get("p") or []
        if len(p) != 10 or not all(isinstance(x, float) and math.isfinite(x) and x >= 0 for x in p):
            faults.append(f"{r['run_id']}: not 10 finite probabilities")
        elif abs(sum(p) - 1) > 1e-4:
            faults.append(f"{r['run_id']}: probabilities sum to {sum(p):.6f}")
        if not (0 < r.get("mass", 0) <= 1 + 1e-6):
            faults.append(f"{r['run_id']}: letter mass {r.get('mass')}")
    return faults


def letter_probs(model, ids, lid):
    """The softmax over the letter tokens at the last position: the base model's last hidden state, the head on it."""
    import torch
    with torch.no_grad():
        h = model.model(input_ids=torch.tensor([ids], device=model.device)).last_hidden_state[:, -1]
        p = torch.softmax(model.lm_head(h)[0].float(), dim=-1)
    return [float(x) for x in p[lid].tolist()]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("run", "check"))
    ap.add_argument("--tasks", type=Path, required=True, help="the folder of F's task files (in/f on Sol)")
    ap.add_argument("--out", type=Path, required=True, help="gen.py's validation outputs (out/fval on Sol)")
    ap.add_argument("--to", type=Path, required=True)
    ap.add_argument("--limit", type=int, help="a dry run: the first N runs")
    ap.add_argument("--set", dest="which", choices=sorted(NAMES), default="notool",
                    help="the no-tool runs (default) or B0's tool runs")
    a = ap.parse_args(argv)
    planned, left = planned_rows(a.which, a.tasks, a.out)
    dest = a.to / NAMES[a.which]
    if a.cmd == "check":
        saved = [json.loads(line) for line in dest.read_text().splitlines() if line.strip()]
        faults = check(saved, planned, a.limit)
        print(json.dumps({"rows": len(saved), "planned": len(planned), "left_out": left, "faults": faults[:20],
                          "pass": not faults}, indent=1))
        return 1 if faults else 0
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    from research_v2 import f_runs
    from research_v2.bench import MODELS
    from research_v2.train_lora import snapshot
    m = MODELS[MODEL]
    path = snapshot(repo=m["repo"], revision=m["revision"])
    tok = AutoTokenizer.from_pretrained(path)
    model = AutoModelForCausalLM.from_pretrained(path, dtype=torch.bfloat16, attn_implementation="sdpa").to("cuda").eval()
    lid = []
    for x in cplaus_score.LETTERS:
        ids = tok(x, add_special_tokens=False)["input_ids"]
        if len(ids) != 1:
            raise SystemExit(f"refused: the letter {x} is not one token")
        lid.append(ids[0])
    rows = planned[:a.limit] if a.limit else planned
    a.to.mkdir(parents=True, exist_ok=True)
    t0, n_tok = time.time(), 0
    with dest.open("w") as f:
        for r in rows:
            ids = tok(f_runs.answer_text(MODEL, r["prompt"], r["reasoning"]), add_special_tokens=False)["input_ids"]
            pl = letter_probs(model, ids, lid)
            mass = sum(pl)
            n_tok += len(ids)
            f.write(json.dumps({"run_id": r["run_id"], "source": r["source"], "item_id": r["item_id"],
                                "tokens": len(ids), "mass": round(mass, 6), "dtype": "bf16",
                                "p": [round(x / mass, 8) for x in pl]}) + "\n")
    dt = time.time() - t0
    print(json.dumps({"rows": len(rows), "left_out": left, "tokens": n_tok, "seconds": round(dt, 1),
                      "tokens_per_s": round(n_tok / dt, 1) if dt else None, "repo": m["repo"],
                      "revision": m["revision"]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
