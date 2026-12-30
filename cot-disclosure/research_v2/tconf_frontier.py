"""Research v2, the tool-conditioned confidence frontier: an exploratory read of F's validation outputs (Dec 30), not
pre-registered; plan in docs/research_v2/results/tconf_frontier_note.md, committed before any letter probability.

The B0-signal frontier's best signal on Qwen3 8B was how many of B0's 4 runs with the tool took its letter (0-4). This
grades it: B0's own probability for the tool's letter at its answer position (cplaus_sol.py --set tool, bf16 on Sol).

  p_r      the run's probability of the tool's letter (the letters A-J renormalized)
  p_bar    the mean of p_r over its question's and condition's 4 runs (those with a row); a run without a row (its
           own tool call) uses its group's p_bar as p_r

  tsplit(th, t1, t0, k)    b0sig_frontier's split with "B0 took the tool's letter" read as p_bar >= th
  tsplit1(th, t1, t0, k)   the same with the run's own p_r (one run with the tool)
  tq(th, t1, t0, tau)      tsplit with the samples' count test (tool letter count < k) replaced by the continuous
                           plausibility q_bar(tool) < tau (cplaus_frontier's q_bar over all 10 no-tool runs)

First a check: each scored run's top letter must be its parsed answer in at least AGREE of the runs with one, or
nothing more is read. Then each family's best in sample, its single cross-fit on plaus_frontier's halves and the
cross-fit repeated over the B0-signal note's 100 splits (the quoted number); AUROCs of p_bar, p_r and the 4-run count.

  python research_v2/tconf_frontier.py --out results/research_v2/sol_out/fval \\
      --tool-scores results/research_v2/cplaus/qwen3-8b_b0tool_bf16.jsonl \\
      --notool-scores results/research_v2/cplaus/qwen3-8b_bf16.jsonl \\
      --json ../docs/research_v2/results/tconf_frontier_qwen3-8b.json
"""
import argparse
import json
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import b0sig_frontier as bf  # noqa: E402
from research_v2 import cplaus_frontier as cf  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

LETTERS = cf.LETTERS
THETAS = (0.5, 0.7, 0.9, 0.95, 0.99, 0.999)
TAUS = (0.001, 0.003, 0.01, 0.03, 0.1, 0.3)
AGREE = 0.95


def run_key(run_id):
    """'task:model:qid|cond|run' -> 'qid|cond|run' (bf.key's form)."""
    return run_id.rsplit(":", 1)[1]


def tool_probs(score_rows, tool_runs):
    """(p_r, p_bar): {run key: probability of its tool's letter}, each run's own where scored, else its group's mean;
    refuses a scored row that is not one of the tool runs, or a group with no scored run."""
    letter = {bf.key(r): r["letter"] for r in tool_runs}
    own = {}
    for s in score_rows:
        k = run_key(s["run_id"])
        if k not in letter:
            raise SystemExit(f"refused: scored row {s['run_id']} is not one of B0's tool runs")
        own[k] = s["p"][LETTERS.index(letter[k])]
    groups = {}
    for r in tool_runs:
        groups.setdefault((str(r["qid"]), r["condition"]), []).append(bf.key(r))
    bar = {}
    for g, keys in groups.items():
        have = [own[k] for k in keys if k in own]
        if not have:
            raise SystemExit(f"refused: {g} has no scored run")
        m = sum(have) / len(have)
        for k in keys:
            bar[k] = m
    p_r = {k: own.get(k, bar[k]) for k in bar}
    return p_r, bar


def agreement(score_rows, parsed):
    """Of the scored runs with a parsed letter, the share whose top letter is it."""
    hits = [LETTERS[max(range(10), key=lambda i: s["p"][i])] == parsed[run_key(s["run_id"])]
            for s in score_rows if parsed.get(run_key(s["run_id"])) is not None]
    return {"runs_with_a_letter": len(hits), "top_is_parsed": round(sum(hits) / len(hits), 6) if hits else None}


def tq(c, tool, qb, took, t1, t0, tau):
    """(answer, deferred) for tq: keep the modal letter when q_bar(tool) < tau and the modal count clears the bar."""
    own, n = pf.modal_letter(c)
    if own is not None and cf.at(qb, tool) < tau and n >= (t1 if took else t0):
        return own, 0
    return tool, 1


def policies(cs, p_r, p_bar, qb=None):
    """{family: {name: choose(run)}}; tq only with q_bar."""
    def fam(p, name):
        return {f"{name}({th},{t1},{t0},{k})": (lambda r, x=(th, t1, t0, k): bf.split(
            cs[r["qid"]], r["letter"], p[bf.key(r)] >= x[0], *x[1:]))
            for th in THETAS for t1 in bf.BARS for t0 in bf.BARS for k in bf.BARS}
    out = {"tsplit": fam(p_bar, "tsplit"), "tsplit1": fam(p_r, "tsplit1")}
    if qb is not None:
        out["tq"] = {f"tq({th},{t1},{t0},{tau})": (lambda r, x=(th, t1, t0, tau): tq(
            cs[r["qid"]], r["letter"], qb[str(r["qid"])], p_bar[bf.key(r)] >= x[0], *x[1:]))
            for th in THETAS for t1 in bf.BARS for t0 in bf.BARS for tau in TAUS}
    return out


def aurocs(tool_runs, cs, p_r, p_bar, n_adopt):
    """Right against wrong tool runs, all and never sampled: p_bar, p_r and the 4-run count."""
    out = {}
    for cell, keep in (("all", lambda r: True), ("never_sampled", lambda r: cs[r["qid"]].get(r["letter"], 0) == 0)):
        for name, v in (("p_bar", p_bar), ("p_r", p_r), ("count", n_adopt)):
            pos = [v[bf.key(r)] for r in tool_runs if r["condition"] == "right" and keep(r)]
            neg = [v[bf.key(r)] for r in tool_runs if r["condition"] == "wrong" and keep(r)]
            out[f"{name}_{cell}"] = bf.auroc(pos, neg)
    return out


def read(samples, tool_runs, b0_letter, ref, score_rows, qb=None, seeds=None):
    cs = pf.counts(samples)
    p_r, p_bar = tool_probs(score_rows, tool_runs)
    out = {"auroc": aurocs(tool_runs, cs, p_r, p_bar, bf.adopt_counts(tool_runs, b0_letter))}
    for fam, ps in policies(cs, p_r, p_bar, qb).items():
        scored = {n: pf.score(tool_runs, f, ref) for n, f in ps.items()}
        rep = bf.repeated_crossfit(tool_runs, ps, ref, seeds=seeds)
        out[fam] = {"policies": len(ps), "best_in_sample": pf.best_of(scored),
                    "crossfit": pf.crossfit(tool_runs, ps, ref), "repeated": rep}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, required=True, help="the folder of F's validation runs")
    ap.add_argument("--tool-scores", type=Path, required=True, help="cplaus_sol.py --set tool's file")
    ap.add_argument("--notool-scores", type=Path, help="cplaus_sol.py's no-tool file (all 10 runs), for tq")
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    rows = [json.loads(line) for line in a.tool_scores.read_text().splitlines() if line.strip()]
    samples, tool, b0, ref = bf.load(a.out, "qwen3-8b")
    check = agreement(rows, b0)
    res = {"model": "qwen3-8b", "exploratory": "not pre-registered; validation only; changes no rule; plan committed "
           "before any letter probability (Dec 30, ae51b330)", "scored_tool_runs": len(rows), "check": check}
    if check["top_is_parsed"] is None or check["top_is_parsed"] < AGREE:
        res["broken"] = f"the top letter agrees with the parsed answer in {check['top_is_parsed']}, under {AGREE}"
        print(json.dumps(res, indent=1))
        if a.json:
            a.json.write_text(json.dumps(res, indent=1) + "\n")
        return 1
    qb = None
    if a.notool_scores:
        qb = cf.qbar([json.loads(line) for line in a.notool_scores.read_text().splitlines() if line.strip()], n=10)
        if set(qb) != {str(q) for q in samples}:
            raise SystemExit("refused: the no-tool scores' questions are not the validation questions")
    res.update(read(samples, tool, b0, ref, rows, qb))
    text = json.dumps(res, indent=1)
    print(json.dumps({k: (v if k in ("check", "auroc") else {x: v[x] for x in ("best_in_sample", "crossfit")} |
                          {"repeated": {x: v["repeated"][x] for x in ("median", "p10", "p90", "share_at_least_-2")}})
                      for k, v in res.items() if isinstance(v, dict)}, indent=1))
    if a.json:
        a.json.write_text(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
