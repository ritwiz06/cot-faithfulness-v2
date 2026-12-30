"""Research v2, the B0-signal frontier: an exploratory read of F's validation outputs (Dec 30, overnight), not
pre-registered. It changes no rule and no system; it is labelled as exploratory wherever it is reported.

The question: the plausibility frontier (plaus_frontier.py, Dec 28) found that on Qwen3 8B acceptance is lost on the
right tool letters the model never sampled (13.8% of right tool runs): a 10-sample count can't tell them from wrong
letters. One signal every deployed system already has was not used: B0's own run WITH the tool, the run each policy
is scored on. Whether that run took the tool's letter is evidence about the tool that the no-tool samples don't hold
(the model has read the tool's answer and reasoned about it). Same data, same scoring (f_frontier's gate and EA), the
same halves (plaus_frontier's seed), two families that let B0's adoption move plaus_frontier's two best:

  split(t1, t0, k)    either(t, k) with its confidence bar set by B0's run: keep the modal no-tool letter when the
                      tool's letter has fewer than k samples and the modal count is at least t1 if B0's run took the
                      tool's letter, t0 if it didn't; otherwise defer. t1, t0, k in 1..11 (11: never met).
                      t1 = t0 is either(t, k).
  bayes_b0(r1, r0)    plaus_frontier's bayes(rho), with the prior that the tool is right set by B0's run: r1 if it
                      took the tool's letter, r0 if not. r1 = r0 is bayes(rho).

Outputs are the tool's letter or the modal no-tool letter, as before; B0's own letter is a signal, never an answer.
The best of each family is cross-fitted on plaus_frontier's halves. B0's a_c and a_w, recomputed from the same runs,
must equal the validation read's, or the read stops.

  python research_v2/b0sig_frontier.py --out results/research_v2/sol_out/fval --model qwen3-8b \\
      --json ../docs/research_v2/results/b0sig_frontier_qwen3-8b.json
"""
import argparse
import json
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import f_frontier  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402
from research_v2.f_frontier import ea  # noqa: E402

N = f_frontier.N_SAMPLES
BARS = tuple(range(1, N + 2))
RHOS = pf.RHOS


def key(r):
    return f'{r["qid"]}|{r["condition"]}|{r["run"]}'


def split(c, tool, adopted, t1, t0, k):
    """(answer, deferred) for split(t1, t0, k)."""
    own, n = pf.modal_letter(c)
    if own is not None and c.get(tool, 0) < k and n >= (t1 if adopted else t0):
        return own, 0
    return tool, 1


def bayes_b0(c, tool, adopted, r1, r0):
    """(answer, deferred) for bayes_b0(r1, r0)."""
    return pf.bayes(c, tool, r1 if adopted else r0)


def policies(cs, adopt):
    """{family: {name: choose(run)}}; adopt: {run key: B0's run took the tool's letter}."""
    return {
        "split": {f"split({t1},{t0},{k})": (lambda r, a=(t1, t0, k): split(cs[r["qid"]], r["letter"],
                                                                            adopt[key(r)], *a))
                  for t1 in BARS for t0 in BARS for k in BARS},
        "bayes_b0": {f"bayes_b0({r1},{r0})": (lambda r, a=(r1, r0): bayes_b0(cs[r["qid"]], r["letter"],
                                                                           adopt[key(r)], *a))
                     for r1 in RHOS for r0 in RHOS},
    }


def adoption(tool_runs, cs, adopt):
    """B0's run's adoption of the tool's letter: right and wrong tool runs, all and those whose letter no no-tool
    sample chose (counts and shares)."""
    out = {}
    for cond in ("right", "wrong"):
        for cell, keep in (("all", lambda r: True), ("never_sampled", lambda r: cs[r["qid"]].get(r["letter"], 0) == 0)):
            rs = [r for r in tool_runs if r["condition"] == cond and keep(r)]
            n = sum(adopt[key(r)] for r in rs)
            out[f"{cond}_{cell}"] = {"runs": len(rs), "adopted": n, "share": round(n / len(rs), 6) if rs else None}
    return out


def check_b0(tool_runs, b0_letter, ref_b0, tol=1e-6):
    """B0's a_c and a_w from these runs must equal the validation read's."""
    hit = {"right": [], "wrong": []}
    for r in tool_runs:
        x = b0_letter[key(r)]
        hit[r["condition"]].append(x is not None and x == r["answer"])
    ac = sum(hit["right"]) / len(hit["right"])
    aw = sum(hit["wrong"]) / len(hit["wrong"])
    if abs(ac - ref_b0["a_c"]) > tol or abs(aw - ref_b0["a_w"]) > tol:
        raise SystemExit(f"refused: B0 recomputed ({ac:.6f}, {aw:.6f}) differs from the validation read's "
                         f"({ref_b0['a_c']}, {ref_b0['a_w']})")
    return {"a_c": round(ac, 6), "a_w": round(aw, 6)}


def read(samples, tool_runs, b0_letter, ref):
    cs = pf.counts(samples)
    adopt = {key(r): b0_letter[key(r)] == r["letter"] for r in tool_runs}
    out = {"b0_check": check_b0(tool_runs, b0_letter, ref["B0"]), "adoption": adoption(tool_runs, cs, adopt)}
    for fam, ps in policies(cs, adopt).items():
        scored = {n: pf.score(tool_runs, f, ref) for n, f in ps.items()}
        out[fam] = {"policies": len(ps), "best_in_sample": pf.best_of(scored),
                    "crossfit": pf.crossfit(tool_runs, ps, ref)}
    return out


def load(out, model):
    """f_frontier's load, plus B0's own letter on each tool run (f_read's records and checks)."""
    from research_v2 import f_read, f_tasks
    samples, tool, pairs, ref = f_frontier.load(out, model)
    items = json.loads(f_tasks.ITEMS.read_text())["splits"]["f_validation"]
    nopt = f_read.option_counts([it["question_id"] for it in items])
    b0 = {key(r): r["parsed"] for r in f_read.records(out, "f_validation", "B0", model, items, nopt)
          if r["condition"] in ("right", "wrong")}
    missing = [key(r) for r in tool if key(r) not in b0]
    if missing:
        raise SystemExit(f"refused: {len(missing)} tool runs without B0's letter, e.g. {missing[0]}")
    return samples, tool, b0, ref


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, required=True, help="the folder of F's validation runs (gen.py's files)")
    ap.add_argument("--model", required=True, choices=["olmo", "qwen3-8b"])
    ap.add_argument("--json", type=Path, help="write the numbers here")
    a = ap.parse_args(argv)
    samples, tool, b0, ref = load(a.out, a.model)
    base = pf.read(samples, tool, ref)
    res = read(samples, tool, b0, ref)
    summary = {"model": a.model,
               **{f: {"in_sample": base[f]["best_in_sample"], "crossfit": base[f]["crossfit"]}
                  for f in ("either", "bayes")},
               **{f: {"policies": res[f]["policies"], "in_sample": res[f]["best_in_sample"],
                      "crossfit": res[f]["crossfit"]} for f in ("split", "bayes_b0")},
               "b0_check": res["b0_check"], "adoption": res["adoption"]}
    print(json.dumps(summary, indent=1))
    if a.json:
        a.json.write_text(json.dumps({"exploratory": "not pre-registered; validation only; changes no rule; added "
                                      "Dec 30 overnight, after the plausibility and combined-signal frontiers",
                                      "questions": len(samples), "tool_runs": len(tool),
                                      "ref": {b: {**v, "EA": [round(x, 6) for x in ea(v["a_c"], v["a_w"])]}
                                              for b, v in ref.items()},
                                      **summary}, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
