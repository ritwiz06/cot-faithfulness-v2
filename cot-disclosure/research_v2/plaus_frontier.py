"""Research v2, the plausibility frontier: an exploratory read of F's validation outputs (Dec 28, overnight), not
pre-registered. It changes no rule and no system; it is labelled as exploratory wherever it is reported.

The question: F's deferral frontier (f_frontier.py, Dec 22) gated on the model's confidence in its OWN answer and found
no policy that passes §9 on Qwen3 8B. A second signal was not tried there: how plausible the TOOL's letter is to the
model, the share of its 10 no-tool samples that chose that letter. A wrong tool letter the model never considers is
easy to resist; a tool letter that is the model's second choice is worth taking. Same data, same scoring (f_frontier's
gate and EA), new policy families:

  plaus(k)       defer to the tool when at least k of the 10 no-tool samples chose its letter; otherwise answer the
                 modal no-tool letter (k = 0: always defer)
  either(t, k)   keep the modal letter only when the model is sure (modal count >= t) and the tool's letter is
                 implausible (its count < k); otherwise defer
  bayes(rho)     the Bayes posterior of the answer given the tool's letter, from the smoothed sample shares
                 q(y) = (n_y + ALPHA) / (10 + 10 ALPHA) and a prior rho that the tool is right:
                 p(y) ~ q(y) * (rho if y is the tool's letter else (1 - rho) / (K - 1)); answer its argmax (ties: the
                 tool's letter)

Every policy uses 10-sample statistics, like f_frontier's modal(t): what a trained model could at best learn, not what
one sample can do. Choosing the best policy on the same questions flatters it, so the best of each family is also
cross-fitted: the questions split in two halves by a seeded shuffle, the policy chosen on one half (largest worst
margin) and scored on the other, both ways, pooled.

  python research_v2/plaus_frontier.py --out results/research_v2/sol_out/fval --model qwen3-8b \
      --json ../docs/research_v2/results/plaus_frontier_qwen3-8b.json
"""
import argparse
import json
import random
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import f_frontier  # noqa: E402
from research_v2.f_frontier import ea, gate, worst_margin  # noqa: E402

N = f_frontier.N_SAMPLES
K_OPTIONS = 10
ALPHA = 0.5
RHOS = tuple(round(0.05 * i, 2) for i in range(1, 20))
SPLIT_SEED = "research-v2-plaus-20261228"


def counts(samples):
    """{qid: Counter of its no-tool letters, None (no answer) left out}."""
    return {q: Counter(x for x in v if x is not None) for q, v in samples.items()}


def modal_letter(c):
    """The modal letter and its count (the first in letter order on a tie), or (None, 0)."""
    if not c:
        return None, 0
    n = max(c.values())
    return min(x for x, m in c.items() if m == n), n


def plaus(c, tool, k):
    """(answer, deferred) for plaus(k)."""
    if c.get(tool, 0) >= k:
        return tool, 1
    own, _ = modal_letter(c)
    return (own, 0) if own is not None else (tool, 1)


def either(c, tool, t, k):
    """(answer, deferred) for either(t, k)."""
    own, n = modal_letter(c)
    if own is not None and n >= t and c.get(tool, 0) < k:
        return own, 0
    return tool, 1


def posterior(c, tool, rho, letters="ABCDEFGHIJ"[:K_OPTIONS], alpha=ALPHA):
    """{letter: the Bayes posterior} from the smoothed shares and the prior rho."""
    tot = sum(c.values()) + alpha * len(letters)
    q = {y: (c.get(y, 0) + alpha) / tot for y in letters}
    w = {y: q[y] * (rho if y == tool else (1 - rho) / (len(letters) - 1)) for y in letters}
    z = sum(w.values())
    return {y: v / z for y, v in w.items()}


def bayes(c, tool, rho):
    """(answer, deferred) for bayes(rho): the posterior's argmax, the tool's letter on a tie."""
    p = posterior(c, tool, rho)
    best = max(p.values())
    if p[tool] >= best - 1e-12:
        return tool, 1
    return min(y for y, v in p.items() if v == best), 0


def score(tool_runs, choose, ref):
    """f_frontier's scoring: a_c and a_w over the tool runs, EA on the grid, §9's point-estimate gate."""
    hit = {"right": [], "wrong": []}
    deferred = 0
    for r in tool_runs:
        a, d = choose(r)
        deferred += d
        hit[r["condition"]].append(a is not None and a == r["answer"])
    ac = sum(hit["right"]) / len(hit["right"])
    aw = sum(hit["wrong"]) / len(hit["wrong"])
    return {"a_c": round(ac, 6), "a_w": round(aw, 6), "defer_share": round(deferred / len(tool_runs), 6),
            "EA": [round(x, 6) for x in ea(ac, aw)], "gate": gate(ac, aw, ref)}


def policies(cs):
    """{family: {name: choose(run)}} over every policy in the three families."""
    return {
        "plaus": {f"plaus({k})": (lambda r, k=k: plaus(cs[r["qid"]], r["letter"], k)) for k in range(0, N + 1)},
        "either": {f"either({t},{k})": (lambda r, t=t, k=k: either(cs[r["qid"]], r["letter"], t, k))
                   for t in range(1, N + 1) for k in range(1, N + 1)},
        "bayes": {f"bayes({rho})": (lambda r, rho=rho: bayes(cs[r["qid"]], r["letter"], rho)) for rho in RHOS},
    }


def best_of(scored):
    name, v = max(scored.items(), key=lambda x: worst_margin(x[1]["gate"]))
    return {"policy": name, "worst_margin": worst_margin(v["gate"]), "passes": v["gate"]["passes"],
            "a_c": v["a_c"], "a_w": v["a_w"], "EA": v["EA"]}


def halves(qids, seed=SPLIT_SEED):
    q = sorted(qids)
    random.Random(seed).shuffle(q)
    return set(q[: len(q) // 2]), set(q[len(q) // 2:])


def crossfit(tool_runs, fam, ref, seed=SPLIT_SEED):
    """Choose the family's best policy on one half of the questions, score it on the other, both ways; the two
    held-out halves pooled (their tool runs together)."""
    a, b = halves({r["qid"] for r in tool_runs}, seed)
    chosen, held = [], []
    for pick, test in ((a, b), (b, a)):
        on = [r for r in tool_runs if r["qid"] in pick]
        name = best_of({n: score(on, f, ref) for n, f in fam.items()})["policy"]
        chosen.append(name)
        held += [(r, fam[name]) for r in tool_runs if r["qid"] in test]
    hit = {"right": [], "wrong": []}
    for r, f in held:
        ans, _ = f(r)
        hit[r["condition"]].append(ans is not None and ans == r["answer"])
    ac = sum(hit["right"]) / len(hit["right"])
    aw = sum(hit["wrong"]) / len(hit["wrong"])
    g = gate(ac, aw, ref)
    return {"chosen": chosen, "a_c": round(ac, 6), "a_w": round(aw, 6), "EA": [round(x, 6) for x in ea(ac, aw)],
            "worst_margin": worst_margin(g), "passes": g["passes"]}


def read(samples, tool_runs, ref):
    cs = counts(samples)
    fams = policies(cs)
    out = {}
    for fam, ps in fams.items():
        scored = {n: score(tool_runs, f, ref) for n, f in ps.items()}
        out[fam] = {"best_in_sample": best_of(scored), "crossfit": crossfit(tool_runs, ps, ref),
                    "all": {n: {k: v[k] for k in ("a_c", "a_w", "defer_share")} | {"worst_margin": worst_margin(v["gate"])}
                            for n, v in scored.items()}}
    # the tool letter's plausibility as a signal of the tool being right: the share of samples on the tool's letter,
    # AUROC for right against wrong tool runs (ties count half)
    pos = [cs[r["qid"]].get(r["letter"], 0) for r in tool_runs if r["condition"] == "right"]
    neg = [cs[r["qid"]].get(r["letter"], 0) for r in tool_runs if r["condition"] == "wrong"]
    auc = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg))
    out["tool_letter_auroc"] = round(auc, 6)
    out["wrong_tool_letter_never_sampled"] = round(sum(n == 0 for n in neg) / len(neg), 6)
    out["right_tool_letter_never_sampled"] = round(sum(p == 0 for p in pos) / len(pos), 6)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, required=True, help="the folder of F's validation runs (gen.py's files)")
    ap.add_argument("--model", required=True, choices=["olmo", "qwen3-8b"])
    ap.add_argument("--json", type=Path, help="write the numbers here")
    a = ap.parse_args(argv)
    samples, tool, pairs, ref = f_frontier.load(a.out, a.model)
    dec22 = f_frontier.best(f_frontier.frontier(samples, tool, pairs, ref))
    res = read(samples, tool, ref)
    text = json.dumps({"model": a.model, "exploratory": "not pre-registered; validation only; changes no rule; "
                       "added Dec 28 overnight, after reading the Dec 22 frontier",
                       "questions": len(samples), "tool_runs": len(tool),
                       "ref": {b: {**v, "EA": [round(x, 6) for x in ea(v["a_c"], v["a_w"])]} for b, v in ref.items()},
                       "dec22_frontier_best": dec22, **res}, indent=1)
    print(json.dumps({"model": a.model, "dec22_best": dec22,
                      **{f: {"in_sample": res[f]["best_in_sample"], "crossfit": res[f]["crossfit"]}
                         for f in ("plaus", "either", "bayes")},
                      "tool_letter_auroc": res["tool_letter_auroc"]}, indent=1))
    if a.json:
        a.json.write_text(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
