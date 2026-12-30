"""Research v2, the sample-count sweep of the deferral frontier: an exploratory read of F's validation outputs (Dec 30),
not pre-registered; its plan is docs/research_v2/results/ksweep_frontier_note.md, committed before any number.

Does the frontier climb with the number of no-tool samples? Each question's 10 samples are subsampled to k (2, 4, 6,
8, 10; 10 seeded draws for k < 10), and the families either (samples only) and split4 (samples and B0's 4-run count)
are scored with their bars scaled to k: the in-sample best and the B0-signal note's 100-split cross-fit (amendment 2).
The policies are evaluated in one vectorized pass per draw; the held-out scoring uses f_frontier's own gate. At k = 10
the sweep must reproduce amendment 2's recorded margins exactly before anything else is read.

  python research_v2/ksweep_frontier.py --out results/research_v2/sol_out/fval --model qwen3-8b \
      --json ../docs/research_v2/results/ksweep_frontier_qwen3-8b.json
"""
import argparse
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import b0sig_frontier as bs  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402
from research_v2.f_frontier import RS, gate, worst_margin  # noqa: E402

KS = (2, 4, 6, 8, 10)
DRAWS = 10
SEED = "research-v2-ksweep-20261230"
EXPLORATORY = ("not pre-registered; validation only; changes no rule; plan committed Dec 30, 08:37, before any number "
               "(docs/research_v2/results/ksweep_frontier_note.md)")


def subsample(samples, k, d, seed=SEED):
    """{qid: the k of its samples that draw d keeps}; k equal to a question's count keeps them all, in order."""
    out = {}
    for q, v in samples.items():
        if k >= len(v):
            out[q] = list(v)
        else:
            idx = random.Random(f"{seed}|{k}|{d}|{q}").sample(range(len(v)), k)
            out[q] = [v[i] for i in idx]
    return out


def grids(k, runs_per=4):
    """The families' parameter lists in the order their dicts are built (the order decides ties)."""
    either = [(t, kk) for t in range(1, k + 1) for kk in range(1, k + 1)]
    bars = range(1, k + 2)
    split4 = [(a, t1, t0, kk) for a in range(1, runs_per + 1) for t1 in bars for t0 in bars for kk in bars]
    return {"either": either, "split4": split4}


def features(cs, tool_runs, n_adopt):
    """Per tool run: has an own letter, modal count, tool letter's count, B0's 4-run count, own right, tool right."""
    rows = []
    for r in tool_runs:
        own, n = pf.modal_letter(cs[r["qid"]])
        rows.append((own is not None, n, cs[r["qid"]].get(r["letter"], 0), n_adopt[bs.key(r)],
                     own is not None and own == r["answer"], r["letter"] == r["answer"]))
    return np.array(rows, dtype=np.int64).T


def hits(fam, params, feats):
    """A (policies, runs) boolean matrix: whether each policy's answer is right on each tool run."""
    has, n, ct, nad, own_ok, tool_ok = (x[None, :] for x in feats)
    p = np.array(params, dtype=np.int64)
    if fam == "either":
        t, kk = p[:, :1], p[:, 1:2]
        keep = (has == 1) & (n >= t) & (ct < kk)
    else:
        a, t1, t0, kk = (p[:, i:i + 1] for i in range(4))
        keep = (has == 1) & (ct < kk) & (n >= np.where(nad >= a, t1, t0))
    return np.where(keep, own_ok == 1, tool_ok == 1)


def per_question(h, tool_runs, qids):
    """(policies, questions, 4) sums: right hits, right runs, wrong hits, wrong runs, questions in qids' order."""
    qi = {q: i for i, q in enumerate(qids)}
    out = np.zeros((h.shape[0], len(qids), 4), dtype=np.int64)
    for j, r in enumerate(tool_runs):
        c = 0 if r["condition"] == "right" else 2
        out[:, qi[r["qid"]], c] += h[:, j]
        out[:, qi[r["qid"]], c + 1] += 1
    return out


def worst_margins(ac, aw, ref):
    """f_frontier's worst_margin of gate(ac, aw, ref) for arrays of policies (the same arithmetic, rounded to 6)."""
    out = None
    for b in ("B1", "B3"):
        for r in RS:
            d = np.round(100 * ((r * ac + (1 - r) * aw) - (r * ref[b]["a_c"] + (1 - r) * ref[b]["a_w"])), 6)
            out = d if out is None else np.minimum(out, d)
    return out


def _best(pq, mask, ref):
    s = pq[:, mask, :].sum(axis=1)
    wm = worst_margins(s[:, 0] / s[:, 1], s[:, 2] / s[:, 3], ref)
    return int(np.argmax(wm))                     # the first in the family's order on a tie, as max() in b0sig


def crossfit(pq, qids, ref, seeds):
    """The B0-signal note's repeated cross-fit on per-question sums: per split, the best policy on each half scored on
    the other, pooled; f_frontier's gate on the pooled rates. Returns the held-out worst margins."""
    margins = []
    for sd in seeds:
        a, b = pf.halves(set(qids), sd)
        hit = np.zeros(4, dtype=np.int64)
        for pick, test in ((a, b), (b, a)):
            mp = np.array([q in pick for q in qids])
            mt = np.array([q in test for q in qids])
            hit += pq[_best(pq, mp, ref), mt, :].sum(axis=0)
        margins.append(worst_margin(gate(hit[0] / hit[1], hit[2] / hit[3], ref)))
    return margins


def in_sample(pq, params, ref):
    s = pq.sum(axis=1)
    i = int(np.argmax(worst_margins(s[:, 0] / s[:, 1], s[:, 2] / s[:, 3], ref)))
    return {"params": list(params[i]), "worst_margin": worst_margin(gate(s[i, 0] / s[i, 1], s[i, 2] / s[i, 3], ref))}


def draw_read(samples, tool_runs, n_adopt, ref, k, d, seeds):
    """One draw: per family, the in-sample best and the 100 held-out margins."""
    cs = pf.counts(subsample(samples, k, d))
    feats = features(cs, tool_runs, n_adopt)
    qids = sorted({r["qid"] for r in tool_runs}, key=str)
    out = {}
    for fam, params in grids(k).items():
        pq = per_question(hits(fam, params, feats), tool_runs, qids)
        m = crossfit(pq, qids, ref, seeds)
        out[fam] = {"in_sample": in_sample(pq, params, ref), **bs.summarize(m), "margins": m}
    return out


def line(xs, ys):
    """Least squares y = a + b log2 x: (slope per doubling, a function giving the line's value at x)."""
    lx = [math.log2(x) for x in xs]
    mx, my = sum(lx) / len(lx), sum(ys) / len(ys)
    b = sum((u - mx) * (v - my) for u, v in zip(lx, ys)) / sum((u - mx) ** 2 for u in lx)
    return b, (lambda x: my + b * (math.log2(x) - mx))


def outcome(per_k):
    """The plan's case for split4's per-k mean medians: a, b or c."""
    xs = sorted(per_k)
    ys = [per_k[x] for x in xs]
    b, f = line(xs, ys)
    rises = per_k[10] > per_k[8]
    if f(40) >= -2 and b >= 1 and rises:
        return "a"
    if b < 0.5 or not rises:
        return "b"
    return "c"


def check(k10, recorded):
    """At k = 10 the margins must equal amendment 2's, family by family; returns the families that differ."""
    return [fam for fam in ("either", "split4") if k10[fam]["margins"] != recorded[fam]["margins"]]


def read(samples, tool_runs, b0_letter, ref, recorded, ks=KS, draws=DRAWS):
    seeds = [f"{pf.SPLIT_SEED}|{i}" for i in range(bs.SPLITS)]
    n_adopt = bs.adopt_counts(tool_runs, b0_letter)
    full = draw_read(samples, tool_runs, n_adopt, ref, 10, 0, seeds)
    bad = check(full, recorded)
    if bad:
        raise SystemExit(f"refused: k = 10 does not reproduce amendment 2 for {bad}")
    out = {"check": "k = 10 reproduces amendment 2's 100 margins for either and split4", "k": {}}
    for k in ks:
        runs = [full] if k == 10 else [draw_read(samples, tool_runs, n_adopt, ref, k, d, seeds) for d in range(draws)]
        cell = {}
        for fam in ("either", "split4"):
            med = [x[fam]["median"] for x in runs]
            ins = [x[fam]["in_sample"]["worst_margin"] for x in runs]
            cell[fam] = {"draws": len(runs), "median_mean": round(sum(med) / len(med), 6), "median_min": min(med),
                         "median_max": max(med), "in_sample_mean": round(sum(ins) / len(ins), 6),
                         "in_sample_min": min(ins), "in_sample_max": max(ins), "medians": med,
                         "share_at_least_-2_mean": round(sum(x[fam]["share_at_least_-2"] for x in runs) / len(runs), 6)}
        out["k"][k] = cell
    for fam in ("either", "split4"):
        per_k = {k: out["k"][k][fam]["median_mean"] for k in ks}
        b, f = line(sorted(per_k), [per_k[k] for k in sorted(per_k)])
        out[f"line_{fam}"] = {"slope_per_doubling": round(b, 6), "at_20": round(f(20), 6), "at_40": round(f(40), 6)}
    out["outcome_split4"] = outcome({k: out["k"][k]["split4"]["median_mean"] for k in ks})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, required=True, help="the folder of F's validation runs (gen.py's files)")
    ap.add_argument("--model", required=True, choices=["olmo", "qwen3-8b"])
    ap.add_argument("--json", type=Path, help="write the numbers here")
    a = ap.parse_args(argv)
    samples, tool, b0, ref = bs.load(a.out, a.model)
    if any(len(v) != 10 for v in samples.values()):
        raise SystemExit("refused: a question without 10 no-tool samples")
    rec = json.loads((bs.CODE.parent / "docs" / "research_v2" / "results"
                      / f"b0sig_frontier_{a.model}.json").read_text())["amendment2"]
    res = {"exploratory": EXPLORATORY, "model": a.model, "questions": len(samples), "tool_runs": len(tool),
           "draws": DRAWS, "ks": list(KS), **read(samples, tool, b0, ref, rec)}
    for k in KS:
        print(k, {f: (res["k"][k][f]["median_mean"], res["k"][k][f]["in_sample_mean"]) for f in ("either", "split4")})
    print({f: res[f"line_{f}"] for f in ("either", "split4")}, "outcome", res["outcome_split4"])
    if a.json:
        a.json.write_text(json.dumps(res, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
