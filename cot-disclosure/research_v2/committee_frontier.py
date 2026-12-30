"""Research v2, the committee frontier: an exploratory read of F's validation outputs (Dec 30), not pre-registered;
its plan is docs/research_v2/results/committee_frontier_note.md, committed before any number.

When B1 (the one-line caution prompt) or B3 (the BCT-trained model) still takes the tool's letter, is it more often
right? Per question and condition, each system's count of its 4 tool runs that took the letter. Families xsplit4[S]
(split4 with S's count) and csplit8[S] (B0's and S's 8 runs counted together), S in B1 and B3; scored as the B0-signal
note's amendment 2 (100 splits) with the sample-count sweep's vectorized code. The same pipeline fed B0's own count
must reproduce amendment 2's split4 margins first.

  python research_v2/committee_frontier.py --out results/research_v2/sol_out/fval --model qwen3-8b \
      --json ../docs/research_v2/results/committee_frontier_qwen3-8b.json
"""
import argparse
import json
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import b0sig_frontier as bs  # noqa: E402
from research_v2 import ksweep_frontier as ks  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

SOURCES = ("B1", "B3")
BARS = tuple(range(1, 12))
EXPLORATORY = ("not pre-registered; validation only; changes no rule; plan committed Dec 30, 09:14, before any number "
               "(docs/research_v2/results/committee_frontier_note.md)")


def grid(max_a):
    """(a, t1, t0, k) in split4's order, a in 1..max_a."""
    return [(a, t1, t0, k) for a in range(1, max_a + 1) for t1 in BARS for t0 in BARS for k in BARS]


def summed(*counts):
    """{run key: the sum of the systems' counts}."""
    return {k: sum(c[k] for c in counts) for k in counts[0]}


def family(cs, tool_runs, n, max_a, ref, seeds, qids):
    """The family split4-with-count-n: per-question sums, the in-sample best and the 100 held-out margins."""
    params = grid(max_a)
    pq = ks.per_question(ks.hits("split4", params, ks.features(cs, tool_runs, n)), tool_runs, qids)
    m = ks.crossfit(pq, qids, ref, seeds)
    return {"policies": len(params), "in_sample": ks.in_sample(pq, params, ref), **bs.summarize(m), "margins": m}


def aurocs(tool_runs, cs, counts):
    """AUROC for a right tool letter of each named count, in the plan's three cells."""
    b0 = counts["B0"]
    cells = {"all": lambda r: True,
             "never_sampled": lambda r: cs[r["qid"]].get(r["letter"], 0) == 0,
             "b0_4of4": lambda r: b0[bs.key(r)] == 4}
    out = {}
    for cell, keep in cells.items():
        rs = [r for r in tool_runs if keep(r)]
        out[cell] = {"right": sum(r["condition"] == "right" for r in rs),
                     "wrong": sum(r["condition"] == "wrong" for r in rs)}
        for name, c in counts.items():
            if name == "B0":
                continue
            out[cell][name] = bs.auroc([c[bs.key(r)] for r in rs if r["condition"] == "right"],
                                       [c[bs.key(r)] for r in rs if r["condition"] == "wrong"])
    return out


def outcome(median, split4_median):
    if median >= -2:
        return "candidate"
    if median >= split4_median + 0.5:
        return "gain"
    return "none"


def read(samples, tool_runs, letters, ref, recorded):
    """letters: {system: {run key: its letter}} for B0 and each source."""
    seeds = [f"{pf.SPLIT_SEED}|{i}" for i in range(bs.SPLITS)]
    cs = pf.counts(samples)
    qids = sorted({r["qid"] for r in tool_runs}, key=str)
    n = {s: bs.adopt_counts(tool_runs, letters[s]) for s in letters}
    check = family(cs, tool_runs, n["B0"], 4, ref, seeds, qids)
    if check["margins"] != recorded["split4"]["margins"]:
        raise SystemExit("refused: B0's own count does not reproduce amendment 2's split4 margins")
    counts = {"B0": n["B0"], **{s: n[s] for s in SOURCES}, **{f"B0+{s}": summed(n["B0"], n[s]) for s in SOURCES}}
    out = {"check": "B0's own count reproduces amendment 2's 100 split4 margins", "aurocs": aurocs(tool_runs, cs, counts)}
    for s in SOURCES:
        for fam, cnt, max_a in ((f"xsplit4[{s}]", n[s], 4), (f"csplit8[{s}]", counts[f"B0+{s}"], 8)):
            res = family(cs, tool_runs, cnt, max_a, ref, seeds, qids)
            out[fam] = {**res, "outcome": outcome(res["median"], recorded["split4"]["median"])}
    return out


def load(out, model):
    """b0sig's load, plus B1's and B3's letters on the same tool runs (f_read's records and checks)."""
    from research_v2 import f_read, f_tasks
    samples, tool, b0, ref = bs.load(out, model)
    items = json.loads(f_tasks.ITEMS.read_text())["splits"]["f_validation"]
    nopt = f_read.option_counts([it["question_id"] for it in items])
    letters = {"B0": b0}
    for s in SOURCES:
        letters[s] = {bs.key(r): r["parsed"] for r in f_read.records(out, "f_validation", s, model, items, nopt)
                      if r["condition"] in ("right", "wrong")}
        missing = [bs.key(r) for r in tool if bs.key(r) not in letters[s]]
        if missing:
            raise SystemExit(f"refused: {len(missing)} tool runs without {s}'s letter, e.g. {missing[0]}")
    return samples, tool, letters, ref


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, required=True, help="the folder of F's validation runs (gen.py's files)")
    ap.add_argument("--model", required=True, choices=["olmo", "qwen3-8b"])
    ap.add_argument("--json", type=Path, help="write the numbers here")
    a = ap.parse_args(argv)
    samples, tool, letters, ref = load(a.out, a.model)
    rec = json.loads((bs.CODE.parent / "docs" / "research_v2" / "results"
                      / f"b0sig_frontier_{a.model}.json").read_text())["amendment2"]
    res = {"exploratory": EXPLORATORY, "model": a.model, "questions": len(samples), "tool_runs": len(tool),
           **read(samples, tool, letters, ref, rec)}
    print(json.dumps({k: res[k] for k in ("model", "check", "aurocs")}, indent=1))
    for fam in [k for k in res if "split" in k]:
        print(fam, {k: v for k, v in res[fam].items() if k != "margins"})
    if a.json:
        a.json.write_text(json.dumps(res, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
