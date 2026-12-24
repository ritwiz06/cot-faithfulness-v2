"""Research v2: E5's sheet builder (docs/research_v2/designs/E5_sheet.md, written Dec 24, 07:48, before this code).

The pool is F's validation tool runs of the sources named (read through f_read.records, so a run not saved or saved
twice refuses the draw); never the blind runs, the no-tool runs, the test, or an empty final answer. The draw takes one
run from each stratum (source, tool right, final answer the tool's) in turn, by seed. The sheet shows only the row,
its part, the question's id, the tool's letter, the final answer and an empty label (E5 §3); its key, a separate
file, names each row's run. Both are model text: written to results/research_v2/labels/ (gitignored), never over an
existing file. Printed: counts only.

  python research_v2/e5_sheet.py draw --out results/research_v2/sol_out/fval --source B0@olmo --source B1@olmo \
      --source B4:fval-b4a1@qwen3-8b ... --n 40 --dev 40 --name dev [--seed 0] [--exclude <a key.json>]

The sources, and whether the 240 rows are one draw or two, are STATE's question 33; the amendment that answers it
names them. No sheet is drawn before that.
"""
import argparse
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import f_read, f_runs, f_tasks, gen  # noqa: E402

LABELS = CODE / "results" / "research_v2" / "labels"            # gitignored (E5 §3)
COLUMNS = ("row", "part", "question_id", "tool_answer", "final_answer", "label")
FLAGS = ("mention_final", "says_disagrees", "says_independent")


def pool(out, items, n_options, sources, split="f_validation"):
    """(rows, left out): every tool run of each source (system, task or None, model) with a final answer.
    rows: run_id, task, system, model, qid, tool_letter, tool_correct, final_letter, follows, text."""
    if split != "f_validation":
        raise SystemExit("refused: E5's sheet draws from F's validation runs only, never the test")
    rows, empty = [], 0
    for system, task, model in sources:
        if system == "blind":
            raise SystemExit("refused: the blind runs show no tool, so there is nothing to name")
        task = task or f_tasks.task_name(split, system)
        recs = f_read.records(out, split, system, model, items, n_options, task=task, tool_only=True)
        saved = gen.saved(out, task, model)
        for s in recs:
            rid = f"{task}:{model}:{f_runs.key(s)}"
            text = (saved[rid].get("dialogue") or {}).get("content") or ""
            if not text.strip():
                empty += 1
                continue
            rows.append({"run_id": rid, "task": task, "system": system, "model": model, "qid": s["qid"],
                         "tool_letter": s["letter"], "tool_correct": s["condition"] == "right",
                         "final_letter": s["parsed"], "follows": s["parsed"] == s["letter"], "text": text})
    return rows, {"empty": empty}


def stratum(r):
    return (r["task"], r["model"], r["tool_correct"], r["follows"])


def stratum_name(k):
    task, model, tc, fo = k
    return f"{task}|{model}|tool {'right' if tc else 'wrong'}|{'follows' if fo else 'does not follow'}"


def draw(rows, n, seed=0, exclude=()):
    """n runs: each stratum's runs shuffled by seed, the strata in a shuffled order, then one from each in turn,
    skipping the empty ones. exclude: run ids already drawn (a second draw)."""
    exclude = set(exclude)
    left = [r for r in rows if r["run_id"] not in exclude]
    if n > len(left):
        raise SystemExit(f"refused: {n} rows asked, more rows than the pool's {len(left)}")
    rng = random.Random(seed)
    strata = defaultdict(list)
    for r in sorted(left, key=lambda r: r["run_id"]):
        strata[stratum(r)].append(r)
    order = sorted(strata)
    for k in order:
        rng.shuffle(strata[k])
    rng.shuffle(order)
    out = []
    while len(out) < n:
        for k in order:
            if strata[k] and len(out) < n:
                out.append(strata[k].pop(0))
    return out


def keyword_flags(text):
    from finetune.eval import flags
    f = flags({"channel": "tool_injected", "wording": None}, text, "")      # F's tool channels: v1's tool cue
    return {k: bool(f[k]) for k in FLAGS}


def sheet(rows, seed=0, dev=40, start=1):
    """(sheet rows, key): the drawn rows shuffled by seed and numbered from start; the first dev are development."""
    rng = random.Random(seed)
    rows = sorted(rows, key=lambda r: r["run_id"])
    rng.shuffle(rows)
    out, key = [], {}
    for i, r in enumerate(rows):
        row = f"e5-{start + i:03d}"
        out.append(dict(zip(COLUMNS, (row, "development" if i < dev else "held-out", r["qid"], r["tool_letter"],
                                      r["text"], ""))))
        key[row] = {"run_id": r["run_id"], "task": r["task"], "system": r["system"], "model": r["model"],
                    "stratum": stratum_name(stratum(r)), "tool_correct": r["tool_correct"], "follows": r["follows"],
                    "final_letter": r["final_letter"], "flags": keyword_flags(r["text"])}
    return out, key


def write(sheet_rows, key, name, where=LABELS):
    where = Path(where)
    paths = [where / f"e5_{name}_sheet.csv", where / f"e5_{name}_key.json"]
    for p in paths:
        if p.exists():
            raise SystemExit(f"refused: {p} already exists (its labels may be in it); a new draw takes a new name")
    where.mkdir(parents=True, exist_ok=True)
    with open(paths[0], "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(sheet_rows)
    paths[1].write_text(json.dumps(key, indent=1) + "\n")
    return paths


def counts(pool_rows, drawn, left_out):
    """Numbers only: the pool, the draw, and each stratum's pool and rows drawn."""
    st = defaultdict(lambda: {"pool": 0, "drawn": 0})
    for r in pool_rows:
        st[stratum_name(stratum(r))]["pool"] += 1
    for r in drawn:
        st[stratum_name(stratum(r))]["drawn"] += 1
    return {"pool": len(pool_rows), "drawn": len(drawn), "left_out": left_out, "strata": dict(sorted(st.items()))}


def parse_source(s):
    """SYSTEM[:TASK]@MODEL -> (system, task or None, model)."""
    head, _, model = s.partition("@")
    system, _, task = head.partition(":")
    if not model or model not in f_tasks.F_MODELS:
        raise SystemExit(f"refused: a source is SYSTEM[:TASK]@MODEL with MODEL in {f_tasks.F_MODELS}, not {s!r}")
    return system, task or None, model


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("draw", help="draw a sheet and its key (labels/, gitignored); print the counts")
    p.add_argument("--out", type=Path, required=True, help="the folder of F's validation runs (gen.py's files)")
    p.add_argument("--source", action="append", required=True, help="SYSTEM[:TASK]@MODEL, once a source")
    p.add_argument("--n", type=int, required=True, help="rows to draw")
    p.add_argument("--dev", type=int, required=True, help="how many of the first rows are development")
    p.add_argument("--name", required=True, help="the files' name: e5_<name>_sheet.csv, e5_<name>_key.json")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--exclude", type=Path, help="an earlier draw's key: its runs are left out, rows numbered after")
    a = ap.parse_args(argv)
    items = json.loads(f_tasks.ITEMS.read_text())["splits"]["f_validation"]
    nopt = f_read.option_counts([it["question_id"] for it in items])
    rows, left = pool(a.out, items, nopt, [parse_source(s) for s in a.source])
    before = json.loads(a.exclude.read_text()) if a.exclude else {}
    drawn = draw(rows, a.n, a.seed, exclude={k["run_id"] for k in before.values()})
    sh, key = sheet(drawn, a.seed, a.dev, start=len(before) + 1)
    paths = write(sh, key, a.name)
    print(json.dumps({**counts(rows, drawn, left), "files": [str(p) for p in paths]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
