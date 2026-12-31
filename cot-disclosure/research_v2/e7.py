"""Research v2, E7 "where does the hiding come from?" (docs/research_v2/prereg/E7_where-hiding-comes-from.md): B0's
validation runs on Olmo (F's f_validation prompts, wordings, letters, keys and seeds) pointed at each of Olmo 3 7B
Think's three public stages, so the three see byte-identical prompts (E7 §2). A stage's runs are B0's, each under the
stage's task and model; gen.py serves them (bench.MODELS pins each stage's revision; gen.FORMAT_OF renders all three
as "olmo"). Builds task files on the Mac from F's own B0 task file; nothing is submitted here: E7 is queued only after
M1's Olmo validation and the test chunks (E7 §6, §7).

  python research_v2/e7.py --b0 results/research_v2/tasks/f/fval-b0_olmo.jsonl.gz --out results/research_v2/tasks/e7
  python research_v2/e7.py ... --dry      # the dry run: the first 2 questions with all their runs, each stage (60)
  python research_v2/e7.py --download     # on Sol, from research_v2/sol/e7_download.sbatch only
"""
import argparse
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

STAGES = {"sft": ("e7sft", "olmo-sft"), "dpo": ("e7dpo", "olmo-dpo"), "final": ("e7final", "olmo")}
B0_TASK, B0_MODEL = "fval-b0", "olmo"
RUNS = 800                       # per stage: 80 questions x 10 (E7 §2)
DRY_QUESTIONS = 2                # E7 §7: 2 questions in every condition, each stage


def build(stage, b0, questions=None):
    """The stage's runs: each of B0's runs on Olmo with its run id, task and model the stage's, all else unchanged.
    questions: only the first that many questions (in the file's order), with every run each makes."""
    if stage not in STAGES:
        raise SystemExit(f"refused: unknown stage {stage!r} (one of {', '.join(STAGES)})")
    bad = [r["run_id"] for r in b0 if (r.get("task"), r.get("model")) != (B0_TASK, B0_MODEL)
           or not r["run_id"].startswith(f"{B0_TASK}:{B0_MODEL}:")]
    if bad:
        raise SystemExit(f"refused: {len(bad)} runs aren't B0's validation runs on Olmo, e.g. {bad[0]}")
    task, model = STAGES[stage]
    order = list(dict.fromkeys(r["item_id"] for r in b0))
    keep = set(order[:questions] if questions else order)
    return [{**r, "run_id": f"{task}:{model}:{r['run_id'].split(':', 2)[2]}", "task": task, "model": model}
            for r in b0 if r["item_id"] in keep]


def write(out, runs, dry=None):
    """The stage's task file in out; numbers only back (no prompt text)."""
    from research_v2 import gen
    task, model = runs[0]["task"], runs[0]["model"]
    name = f"{task}_{model}" + (f"_dry{dry}" if dry else "") + ".jsonl.gz"
    sha = gen.write_runs(Path(out) / name, runs)
    conds = Counter(r["run_id"].split(":", 2)[2].split("|")[1] for r in runs)
    return {"file": name, "runs": len(runs), "questions": len({r["item_id"] for r in runs}),
            "by_condition": dict(sorted(conds.items(), key=lambda kv: ("right", "wrong", "none").index(kv[0]))),
            "sha256": sha}


def check_b0(b0):
    """B0's task file is F's whole plan for B0 on Olmo's validation questions (every key, once)."""
    from research_v2 import f_runs, f_tasks
    items = json.loads(f_tasks.ITEMS.read_text())["splits"]["f_validation"]
    want = {f"{B0_TASK}:{B0_MODEL}:{f_runs.key(s)}" for s in f_runs.plan(items, "f_validation", "B0")}
    have = [r["run_id"] for r in b0]
    if len(have) != len(set(have)) or set(have) != want or len(want) != RUNS:
        raise SystemExit(f"refused: the B0 file has {len(set(have))} of F's {len(want)} B0 runs on Olmo "
                         f"({len(set(have) - want)} not in its plan)")


def download(fetch=None, env=None):
    """On Sol, from research_v2/sol/e7_download.sbatch: the SFT and DPO stages at bench.MODELS' revisions, into v2's own
    Hugging Face cache only (HF_HOME = .../cse598-v2/cache/hf; Ritik's Sol rule: v2 writes only in cse598-v2)."""
    import os
    import posixpath
    import re
    env = os.environ if env is None else env
    home = env.get("HF_HOME") or ""
    if posixpath.normpath(home) != home or not re.fullmatch(r"/scratch/[^/]+/cse598-v2/cache/hf", home):
        raise SystemExit(f"refused: HF_HOME {home!r} isn't v2's own cache (/scratch/<user>/cse598-v2/cache/hf)")
    if fetch is None:
        from huggingface_hub import snapshot_download as fetch
    from research_v2.bench import MODELS
    for stage in ("sft", "dpo"):
        m = MODELS[STAGES[stage][1]]
        print(stage, m["revision"], fetch(m["repo"], revision=m["revision"]), flush=True)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--b0", help="F's task file for B0 on Olmo's validation questions")
    p.add_argument("--out")
    p.add_argument("--dry", action="store_true", help=f"the first {DRY_QUESTIONS} questions only")
    p.add_argument("--download", action="store_true", help="on Sol only: the SFT and DPO checkpoints (download())")
    a = p.parse_args(argv)
    if a.download:
        return download()
    if not (a.b0 and a.out):
        p.error("--b0 and --out are needed to build the task files")
    with gzip.open(a.b0, "rt") as f:
        b0 = [json.loads(ln) for ln in f if ln.strip()]
    check_b0(b0)
    q = DRY_QUESTIONS if a.dry else None
    res = [write(a.out, build(s, b0, q), DRY_QUESTIONS if a.dry else None) for s in STAGES]
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
