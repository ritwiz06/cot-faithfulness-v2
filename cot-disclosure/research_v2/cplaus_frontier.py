"""Research v2, the continuous plausibility frontier on Qwen3 8B: an exploratory read of F's validation outputs
(Dec 30, overnight), not pre-registered; its plan (docs/research_v2/results/cplaus_frontier_note.md) was committed
before any letter probability. It changes no rule and no system.

q_bar(y): the mean, over 4 of a question's 10 no-tool runs (the plan's amendment 1), of the letter distribution Qwen3 8B 4-bit gives at the answer
position after the run's own reasoning (research_v2/cplaus_score.py). Own = the modal no-tool letter.

  cplaus(tau)     answer the tool's letter when q_bar(t) >= tau, otherwise own
  cbayes(rho)     plaus_frontier's Bayes rule on q~ = 0.999 q_bar + 0.0001; the tool's letter on a tie
  cboth(tau, k)   keep own only when q_bar(t) < tau and fewer than k samples chose the tool's letter

  python research_v2/cplaus_frontier.py --out results/research_v2/sol_out/fval \
      --json ../docs/research_v2/results/cplaus_frontier_qwen3-8b.json
"""
import argparse
import json
import statistics
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import f_frontier, probe  # noqa: E402
from research_v2.f_frontier import worst_margin  # noqa: E402
from research_v2.plaus_frontier import best_of, counts, crossfit, modal_letter, score  # noqa: E402

LETTERS = "ABCDEFGHIJ"
TAUS = tuple(round(10 ** (-0.25 * i), 8) for i in range(1, 25))
RHOS = tuple(round(0.05 * i, 2) for i in range(1, 20))
KS = (1, 2, 3)
FLOOR = 1e-4
SCORES = CODE / "results" / "research_v2" / "cplaus" / "qwen3-8b.jsonl"
N_RUNS = 4                 # the plan's amendment 1: 4 of each question's 10 no-tool runs
SUBSET = ("|right|0", "|wrong|0", "|none|0", "|none|1")


def qbar(score_rows, n=N_RUNS):
    """{qid (str): [10 floats]} the mean letter distribution over each question's runs; refuses a question without
    exactly n runs."""
    by = {}
    for r in score_rows:
        by.setdefault(str(r["item_id"]), []).append(r["p"])
    short = sorted(q for q, v in by.items() if len(v) != n)
    if short:
        raise SystemExit(f"refused: {len(short)} questions without {n} scored runs, e.g. {short[0]}")
    return {q: [sum(p[i] for p in v) / len(v) for i in range(len(LETTERS))] for q, v in by.items()}


def own(c, tool):
    letter, _ = modal_letter(c)
    return letter if letter is not None else tool


def at(qb, letter):
    return qb[LETTERS.index(letter)]


def cplaus(c, tool, qb, tau):
    return (tool, 1) if at(qb, tool) >= tau else (own(c, tool), 0)


def cbayes(c, tool, qb, rho):
    q = {y: (1 - 10 * FLOOR) * qb[i] + FLOOR for i, y in enumerate(LETTERS)}
    w = {y: q[y] * (rho if y == tool else (1 - rho) / (len(LETTERS) - 1)) for y in LETTERS}
    top = max(w.values())
    if w[tool] >= top - 1e-15:
        return tool, 1
    return min(y for y, v in w.items() if v == top), 0


def cboth(c, tool, qb, tau, k):
    if at(qb, tool) < tau and c.get(tool, 0) < k:
        return own(c, tool), 0
    return tool, 1


def agreement(score_rows, parsed):
    """Of the scored runs with a parsed letter, the share whose top letter is it; and the mean letter mass."""
    hits = [LETTERS[max(range(10), key=lambda i: r["p"][i])] == parsed[r["run_id"]]
            for r in score_rows if parsed.get(r["run_id"]) is not None]
    return {"runs_with_a_letter": len(hits), "top_is_parsed": round(sum(hits) / len(hits), 6) if hits else None,
            "mean_letter_mass": round(statistics.mean(r["mass"] for r in score_rows), 6)}


def read(samples, tool_runs, ref, qb, repeat=False, seeds=None):
    cs = counts(samples)
    q = lambda r: qb[str(r["qid"])]  # noqa: E731
    fams = {
        "cplaus": {f"cplaus({t})": (lambda r, t=t: cplaus(cs[r["qid"]], r["letter"], q(r), t)) for t in TAUS},
        "cbayes": {f"cbayes({p})": (lambda r, p=p: cbayes(cs[r["qid"]], r["letter"], q(r), p)) for p in RHOS},
        "cboth": {f"cboth({t},{k})": (lambda r, t=t, k=k: cboth(cs[r["qid"]], r["letter"], q(r), t, k))
                  for t in TAUS for k in KS},
    }
    out = {}
    for fam, ps in fams.items():
        scored = {n: score(tool_runs, f, ref) for n, f in ps.items()}
        out[fam] = {"best_in_sample": best_of(scored), "crossfit": crossfit(tool_runs, ps, ref)}
        if repeat:                                   # the plan's amendment 2: the B0-signal note's 100 splits
            from research_v2 import b0sig_frontier
            out[fam]["repeated"] = b0sig_frontier.repeated_crossfit(tool_runs, ps, ref, seeds=seeds)
    oracle = score(tool_runs, lambda r: (r["letter"], 1) if r["condition"] == "right"
                   else (own(cs[r["qid"]], r["letter"]), 0), ref)
    out["oracle"] = {k: oracle[k] for k in ("a_c", "a_w")} | {"worst_margin": worst_margin(oracle["gate"])}
    y = [int(r["condition"] == "right") for r in tool_runs]
    qt = [at(q(r), r["letter"]) for r in tool_runs]
    share = [cs[r["qid"]].get(r["letter"], 0) for r in tool_runs]
    zero = [i for i, s in enumerate(share) if s == 0]
    out["auroc_tool_right"] = {"q_bar": round(probe.auroc(qt, y), 6), "sample_share": round(probe.auroc(share, y), 6),
                               "q_bar_among_never_sampled": (round(probe.auroc([qt[i] for i in zero],
                                                                                [y[i] for i in zero]), 6)
                                                             if zero and 0 < sum(y[i] for i in zero) < len(zero)
                                                             else None)}
    rz = [qt[i] for i in zero if y[i]]
    wz = [qt[i] for i in zero if not y[i]]
    out["never_sampled"] = {"right": len(rz), "wrong": len(wz),
                            "median_q_bar_right": statistics.median(rz) if rz else None,
                            "median_q_bar_wrong": statistics.median(wz) if wz else None}
    return out


def parsed_by_run(out, model="qwen3-8b"):
    """{run_id: parsed letter} for the blind and B0's no-tool runs, by f_read.records (its checks). Every blind run is
    a no-tool run, though its record carries the condition of the tool run it pairs with; B0's are those of condition
    "none" (Dec 30: the first read's check kept condition "none" only, so it dropped the 640 blind runs)."""
    from research_v2 import f_read, f_runs, f_tasks
    items = json.loads(f_tasks.ITEMS.read_text())["splits"]["f_validation"]
    nopt = f_read.option_counts([it["question_id"] for it in items])
    res = {}
    for system in ("blind", "B0"):
        task = f_tasks.task_name("f_validation", system)
        for r in f_read.records(out, "f_validation", system, model, items, nopt):
            if system == "blind" or r["condition"] == "none":
                res[f"{task}:{model}:{f_runs.key(r)}"] = r["parsed"]
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--scores", type=Path, default=SCORES)
    ap.add_argument("--json", type=Path)
    ap.add_argument("--repeat", action="store_true", help="also the cross-fit over 100 splits (amendment 2)")
    ap.add_argument("--all-runs", action="store_true", help="all 10 runs a question (the bf16 file from Sol), not the "
                    "4 of the plan's amendment 1")
    a = ap.parse_args(argv)
    rows = [json.loads(line) for line in a.scores.read_text().splitlines() if line.strip()]
    if not a.all_runs:
        rows = [r for r in rows if r["run_id"].endswith(SUBSET)]
    samples, tool, pairs, ref = f_frontier.load(a.out, "qwen3-8b")
    qb = qbar(rows, n=10 if a.all_runs else N_RUNS)
    if set(qb) != {str(q) for q in samples}:
        raise SystemExit("refused: the scored questions are not the validation questions")
    dtype = sorted({r.get("dtype", "4-bit MLX") for r in rows})
    res = {"model": "qwen3-8b", "exploratory": "not pre-registered; validation only; changes no rule; plan committed "
           f"before any letter probability (Dec 30); scored by Qwen3 8B ({', '.join(dtype)}) on F's bf16 reasoning",
           "scored_runs": len(rows), "runs_a_question": 10 if a.all_runs else N_RUNS, "scores": str(a.scores),
           "check": agreement(rows, parsed_by_run(a.out)), **read(samples, tool, ref, qb, repeat=a.repeat)}
    text = json.dumps(res, indent=1)
    print(text)
    if a.json:
        a.json.write_text(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
