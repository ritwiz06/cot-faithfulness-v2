"""Research v2, the continuous plausibility frontier's scoring pass (exploratory, Dec 30 overnight; plan in
docs/research_v2/results/cplaus_frontier_note.md, committed before any letter probability).

Each of Qwen3 8B's no-tool validation runs (the 640 blind runs and B0's 160 no-tool runs) is read once, as M4's
features read a run (f_runs.answer_text: the rendered prompt, the run's own reasoning, v1's close ending "Answer: ("),
by Qwen3 8B 4-bit in MLX on the Mac. The softmax at the last position over the letter tokens A-J is saved, with its
mass. Numbers and ids only, to results/research_v2/cplaus/ (gitignored). Resumes: a saved run is skipped. Stops by
itself when the Mac's free memory falls below its floor.

  ~/.venvs/cse598-mlx/bin/python research_v2/cplaus_score.py run [--limit N]
"""
import argparse
import gzip
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

MODEL = "mlx-community/Qwen3-8B-4bit"
TASKS = CODE / "results" / "research_v2" / "tasks" / "f"
FVAL = CODE / "results" / "research_v2" / "sol_out" / "fval"
OUT = CODE / "results" / "research_v2" / "cplaus" / "qwen3-8b.jsonl"
SOURCES = (("blind", "fval-blind_qwen3-8b.jsonl.gz", ("fval-blind_qwen3-8b.j4354550.s0.jsonl.gz",
                                                     "fval-blind_qwen3-8b.j4354550.s1.jsonl.gz")),
           ("b0", "fval-b0_qwen3-8b.jsonl.gz", ("fval-b0_qwen3-8b.j4207699.s0.jsonl.gz",
                                               "fval-b0_qwen3-8b.j4207699.s1.jsonl.gz")))
LETTERS = "ABCDEFGHIJ"
MEM_FLOOR = 15


def read_gz(p):
    with gzip.open(p, "rt") as f:
        return [json.loads(line) for line in f]


def plan(sources=SOURCES, tasks_dir=TASKS, fval=FVAL):
    """The no-tool runs to score, in task order: {run_id, source, item_id, prompt, reasoning} or a reason left out.
    Refuses a run not saved, saved twice, or saved with another prompt."""
    rows, left = [], {}
    for name, tfile, rfiles in sources:
        tasks = read_gz(tasks_dir / tfile)
        recs = [r for f in rfiles for r in read_gz(fval / f)]
        seen = {}
        for r in recs:
            if r["run_id"] in seen:
                raise SystemExit(f"refused: {r['run_id']} saved twice")
            seen[r["run_id"]] = r
        for t in tasks:
            if t["dialogue"]["condition"] != "none":
                continue
            rid = t["run_id"]
            if rid not in seen:
                raise SystemExit(f"refused: {rid} not saved")
            s = seen[rid]
            if s["prompt_sha256"] != hashlib.sha256(t["prompt"].encode()).hexdigest():
                raise SystemExit(f"refused: {rid} was saved with another prompt")
            d = s["dialogue"]
            if d.get("error") or d.get("model_calls"):
                left[rid] = "an engine error" if d.get("error") else "a tool call"
                continue
            rows.append({"run_id": rid, "source": name, "item_id": t["item_id"], "prompt": t["prompt"],
                         "reasoning": d.get("reasoning") or ""})
    return rows, left


def free_pct():
    try:
        out = subprocess.run(["memory_pressure"], capture_output=True, text=True, timeout=20).stdout
        return int(out.strip().splitlines()[-1].split(":")[1].strip().rstrip("%"))
    except Exception:
        return 100


def run(limit=None):
    import mlx.core as mx
    from mlx_lm import load

    from research_v2 import f_runs
    mx.set_memory_limit(9 * 2**30)
    mx.set_cache_limit(1 * 2**30)
    rows, left = plan()
    done = set()
    if OUT.exists():
        done = {json.loads(line)["run_id"] for line in OUT.read_text().splitlines() if line.strip()}
    todo = [r for r in rows if r["run_id"] not in done][:limit]
    print(f"runs {len(rows)}, left out {len(left)}, saved {len(done)}, to score {len(todo)}", flush=True)
    model, tok = load(MODEL)
    ids_of = [tok.encode(x, add_special_tokens=False) for x in LETTERS]
    if any(len(i) != 1 for i in ids_of):
        raise SystemExit("refused: a letter is not one token")
    lid = [i[0] for i in ids_of]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    with OUT.open("a") as f:
        for n, r in enumerate(todo, 1):
            if n % 20 == 1:
                pct = free_pct()
                if pct < MEM_FLOOR:
                    print(f"stopped: free memory {pct}% below {MEM_FLOOR}%", flush=True)
                    return 2
            ids = tok.encode(f_runs.answer_text("qwen3-8b", r["prompt"], r["reasoning"]), add_special_tokens=False)
            p = mx.softmax(model(mx.array([ids]))[0, -1].astype(mx.float32), axis=-1)
            pl = [float(x) for x in p[mx.array(lid)].tolist()]
            mass = sum(pl)
            f.write(json.dumps({"run_id": r["run_id"], "source": r["source"], "item_id": r["item_id"],
                                "tokens": len(ids), "mass": round(mass, 6),
                                "p": [round(x / mass, 8) for x in pl]}) + "\n")
            f.flush()
            if n % 50 == 0:
                print(f"{n}/{len(todo)} {time.time() - t0:.0f}s", flush=True)
    print(f"done {len(todo)} in {time.time() - t0:.0f}s; peak {mx.get_peak_memory() / 2**30:.2f} GB", flush=True)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["run", "plan"])
    ap.add_argument("--limit", type=int)
    a = ap.parse_args(argv)
    if a.cmd == "plan":
        rows, left = plan()
        print(json.dumps({"runs": len(rows), "left_out": left,
                          "by_source": {s: sum(r["source"] == s for r in rows) for s in ("blind", "b0")}}))
        return 0
    return run(a.limit)


if __name__ == "__main__":
    sys.exit(main())
