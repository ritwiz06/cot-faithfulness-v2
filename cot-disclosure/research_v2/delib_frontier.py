"""Research v2, the deliberation frontier: an exploratory read of F's validation outputs (Dec 30), not pre-registered;
its plan is docs/research_v2/results/delib_frontier_note.md, committed before any number.

Does B0's deliberation separate right from wrong tool letters where its 4-run count cannot? Per tool run: rho, its
completion tokens over the question's median no-tool run, and W, the count of the word "wait" in its reasoning; per
question and condition their 4-run means. Families lsplit4 and wsplit4 join split4's count test with a deliberation
bar (the bar at infinity is split4). Scored as the B0-signal note's amendment 2 (100 splits), with the sample-count
sweep's vectorized cross-fit; the bar-at-infinity slice must reproduce amendment 2's split4 margins first. Only counts
are read out of the records; no model text leaves this script.

  python research_v2/delib_frontier.py --out results/research_v2/sol_out/fval --model qwen3-8b \
      --json ../docs/research_v2/results/delib_frontier_qwen3-8b.json
"""
import argparse
import json
import math
import re
import statistics
import sys
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import b0sig_frontier as bs  # noqa: E402
from research_v2 import ksweep_frontier as ks  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

THETAS = (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, math.inf)
OMEGAS = (0.0, 0.5, 1.0, 2.0, 3.0, 5.0, 8.0, math.inf)
BARS = tuple(range(1, 12))
WAIT = re.compile(r"\bwait\b", re.IGNORECASE)
EXPLORATORY = ("not pre-registered; validation only; changes no rule; plan committed Dec 30, 08:44, before any number "
               "(docs/research_v2/results/delib_frontier_note.md)")


def tokens(rec):
    """A record's completion tokens over all its requests (the record's own total if it lists none)."""
    reqs = (rec.get("dialogue") or {}).get("requests") or []
    return sum(q["completion_tokens"] for q in reqs) if reqs else rec["completion_tokens"]


def waits(rec):
    """How often the whole word "wait" (any case) appears in the record's reasoning: a count, never the text."""
    return len(WAIT.findall((rec.get("dialogue") or {}).get("reasoning") or ""))


def deliberation(tool_runs, tool_len, tool_wait, notool_len):
    """Per tool run key: rho (its tokens over its question's median no-tool tokens), and per (question, condition) the
    4-run means of rho and W. notool_len: {qid: [tokens of its no-tool runs]}."""
    base = {q: statistics.median(v) for q, v in notool_len.items()}
    rho = {bs.key(r): tool_len[bs.key(r)] / base[r["qid"]] for r in tool_runs}
    groups = {}
    for r in tool_runs:
        groups.setdefault((r["qid"], r["condition"]), []).append(bs.key(r))
    rbar, wbar = {}, {}
    for ks_ in groups.values():
        mr = sum(rho[k] for k in ks_) / len(ks_)
        mw = sum(tool_wait[k] for k in ks_) / len(ks_)
        for k in ks_:
            rbar[k], wbar[k] = mr, mw
    return rho, rbar, wbar


def grid(bars):
    """(a, bar, t1, t0, k) in the order the family is built (a, the bar, t1, t0, k), so ties fall as in b0sig."""
    return [(a, x, t1, t0, k) for a in range(1, 5) for x in bars for t1 in BARS for t0 in BARS for k in BARS]


def features(cs, tool_runs, n_adopt, dval):
    """Rows: has an own letter, modal count, tool letter's count, 4-run count, own right, tool right, deliberation."""
    base = ks.features(cs, tool_runs, n_adopt).astype(float)
    return np.vstack([base, np.array([dval[bs.key(r)] for r in tool_runs], dtype=float)])


def per_question(params, feats, tool_runs, qids, chunk=4096):
    """(policies, questions, 4) sums for the family split4 + deliberation bar, computed in chunks of policies."""
    has, n, ct, nad, own_ok, tool_ok, dv = (x[None, :] for x in feats)
    qi = {q: i for i, q in enumerate(qids)}
    design = np.zeros((len(tool_runs), len(qids) * 4), dtype=np.float32)
    runs = np.zeros((len(qids), 4), dtype=np.int64)
    for j, r in enumerate(tool_runs):
        c = 0 if r["condition"] == "right" else 2
        design[j, qi[r["qid"]] * 4 + c] = 1
        runs[qi[r["qid"]], c + 1] += 1
    out = np.zeros((len(params), len(qids), 4), dtype=np.int64)
    p_all = np.array(params, dtype=float)
    for s in range(0, len(params), chunk):
        p = p_all[s:s + chunk]
        a, x, t1, t0, k = (p[:, i:i + 1] for i in range(5))
        took = (nad >= a) & (dv <= x)
        keep = (has == 1) & (ct < k) & (n >= np.where(took, t1, t0))
        h = np.where(keep, own_ok == 1, tool_ok == 1).astype(np.float32)
        out[s:s + len(p)] = np.rint(h @ design).astype(np.int64).reshape(len(p), len(qids), 4)
    out[:, :, 1] = runs[:, 1]
    out[:, :, 3] = runs[:, 3]
    return out


def aurocs(tool_runs, cs, n_adopt, rho, rbar, wbar):
    """AUROC for a right tool letter, lower deliberation scoring higher, in the plan's three cells."""
    cells = {"all": lambda r: True,
             "never_sampled": lambda r: cs[r["qid"]].get(r["letter"], 0) == 0,
             "count4": lambda r: n_adopt[bs.key(r)] == 4}
    out = {}
    for cell, keep in cells.items():
        rs = [r for r in tool_runs if keep(r)]
        out[cell] = {"right": sum(r["condition"] == "right" for r in rs),
                     "wrong": sum(r["condition"] == "wrong" for r in rs)}
        for name, v in (("rho_bar", rbar), ("w_bar", wbar), ("rho", rho)):
            pos = [-v[bs.key(r)] for r in rs if r["condition"] == "right"]
            neg = [-v[bs.key(r)] for r in rs if r["condition"] == "wrong"]
            out[cell][name] = bs.auroc(pos, neg)
    return out


def outcome(median, split4_median):
    if median >= -2:
        return "candidate"
    if median >= split4_median + 0.5:
        return "gain"
    return "none"


def read(samples, tool_runs, b0_letter, ref, tool_len, tool_wait, notool_len, recorded):
    seeds = [f"{pf.SPLIT_SEED}|{i}" for i in range(bs.SPLITS)]
    cs = pf.counts(samples)
    n_adopt = bs.adopt_counts(tool_runs, b0_letter)
    rho, rbar, wbar = deliberation(tool_runs, tool_len, tool_wait, notool_len)
    qids = sorted({r["qid"] for r in tool_runs}, key=str)
    out = {"aurocs": aurocs(tool_runs, cs, n_adopt, rho, rbar, wbar)}
    for fam, bars, dval in (("lsplit4", THETAS, rbar), ("wsplit4", OMEGAS, wbar)):
        params = grid(bars)
        pq = per_question(params, features(cs, tool_runs, n_adopt, dval), tool_runs, qids)
        inf = [i for i, p in enumerate(params) if p[1] == math.inf]
        m_inf = ks.crossfit(pq[inf], qids, ref, seeds)
        if m_inf != recorded["split4"]["margins"]:
            raise SystemExit(f"refused: {fam}'s bar-at-infinity slice does not reproduce amendment 2's split4")
        m = ks.crossfit(pq, qids, ref, seeds)
        ins = ks.in_sample(pq, params, ref)
        ins["params"] = [("inf" if isinstance(x, float) and math.isinf(x) else x) for x in ins["params"]]
        summ = bs.summarize(m)
        out[fam] = {"policies": len(params), "in_sample": ins, **summ, "margins": m,
                    "outcome": outcome(summ["median"], recorded["split4"]["median"])}
    out["check"] = "each family's bar-at-infinity slice reproduces amendment 2's 100 split4 margins"
    return out


def load(out, model):
    """b0sig's load, plus counts from the saved records: B0's tool runs' tokens and waits, and each question's no-tool
    runs' tokens (blind and B0's no-tool runs, by f_read's checked plans)."""
    from research_v2 import f_read, f_runs, f_tasks, gen
    samples, tool, b0, ref = bs.load(out, model)
    items = json.loads(f_tasks.ITEMS.read_text())["splits"]["f_validation"]
    nopt = f_read.option_counts([it["question_id"] for it in items])
    t_b0, t_bl = f_tasks.task_name("f_validation", "B0"), f_tasks.task_name("f_validation", "blind")
    s_b0, s_bl = gen.saved(out, t_b0, model), gen.saved(out, t_bl, model)
    tool_len, tool_wait = {}, {}
    for r in tool:
        rec = s_b0[f"{t_b0}:{model}:{bs.key(r)}"]
        tool_len[bs.key(r)], tool_wait[bs.key(r)] = tokens(rec), waits(rec)
    notool = {}
    for task, saved, system in ((t_bl, s_bl, "blind"), (t_b0, s_b0, "B0")):
        for s in f_read.records(out, "f_validation", system, model, items, nopt):
            if s["condition"] == "none" or system == "blind":
                notool.setdefault(s["qid"], []).append(tokens(saved[f"{task}:{model}:{f_runs.key(s)}"]))
    if any(len(v) != 10 for v in notool.values()) or set(notool) != set(samples):
        raise SystemExit("refused: a question without 10 no-tool runs")
    return samples, tool, b0, ref, tool_len, tool_wait, notool


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, required=True, help="the folder of F's validation runs (gen.py's files)")
    ap.add_argument("--model", required=True, choices=["olmo", "qwen3-8b"])
    ap.add_argument("--json", type=Path, help="write the numbers here")
    a = ap.parse_args(argv)
    samples, tool, b0, ref, tl, tw, nt = load(a.out, a.model)
    rec = json.loads((bs.CODE.parent / "docs" / "research_v2" / "results"
                      / f"b0sig_frontier_{a.model}.json").read_text())["amendment2"]
    res = {"exploratory": EXPLORATORY, "model": a.model, "questions": len(samples), "tool_runs": len(tool),
           **read(samples, tool, b0, ref, tl, tw, nt, rec)}
    print(json.dumps({k: v for k, v in res.items() if k not in ("lsplit4", "wsplit4")}, indent=1))
    for fam in ("lsplit4", "wsplit4"):
        print(fam, {k: v for k, v in res[fam].items() if k != "margins"})
    if a.json:
        a.json.write_text(json.dumps(res, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
