"""Research v2, the combined-signal frontier: an exploratory read of F's validation outputs (Dec 30, overnight), not
pre-registered; its plan (docs/research_v2/results/combo_frontier_note.md) was committed before any number. It changes
no rule and no system.

The plausibility frontier (plaus_frontier.py) gated on the model's 10 no-tool samples. M4's probe reads a second
signal, the tool run's own hidden state at the answer position. This asks whether the two together leave room for a
policy that passes §9, with f_frontier's scoring and plaus_frontier's cross-fitting. Own = the modal no-tool letter.

  probe(c)          answer the tool's letter unless the probe's held-out P(tool wrong) >= c; then own
  bayesprobe(a, b)  plaus_frontier's Bayes rule with a per-run prior: logit rho_i = a + b * logit(1 - s_i)
  stack(theta)      answer the tool's letter when a held-out logistic P(tool right) >= theta; then own

  python research_v2/combo_frontier.py --out results/research_v2/sol_out/fval --model qwen3-8b \
      --json ../docs/research_v2/results/combo_frontier_qwen3-8b.json
"""
import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import f_frontier, plaus_frontier, probe  # noqa: E402
from research_v2.f_frontier import worst_margin  # noqa: E402
from research_v2.plaus_frontier import best_of, counts, crossfit, modal_letter, posterior, score  # noqa: E402

GRID = tuple(round(0.05 * i, 2) for i in range(1, 20))
A_GRID = tuple(round(-3 + 0.5 * i, 1) for i in range(13))
B_GRID = (0.0, 0.5, 1.0, 1.5, 2.0)
EPS = 1e-4
MISSING = 0.5          # the P(tool wrong) of a run with no features (its own tool call): no information
FEATS = CODE / "results" / "research_v2" / "sol_out" / "m4feat"


def logit(p):
    p = min(max(p, EPS), 1 - EPS)
    return math.log(p / (1 - p))


def sigmoid(x):
    return 1 / (1 + math.exp(-max(min(x, 30), -30)))


def key(r):
    return f'{r["qid"]}|{r["condition"]}|{r["run"]}'


def own(c, tool):
    """The modal no-tool letter, or the tool's letter when the model never answered."""
    letter, _ = modal_letter(c)
    return letter if letter is not None else tool


def probe_policy(c, tool, s, cut):
    """(answer, deferred) for probe(c): own when P(tool wrong) s >= cut, else the tool's letter."""
    return (own(c, tool), 0) if s >= cut else (tool, 1)


def bayesprobe(c, tool, s, a, b):
    """(answer, deferred): plaus_frontier's Bayes argmax with rho = sigmoid(a + b * logit(1 - s)); ties: the tool."""
    rho = sigmoid(a + b * logit(1 - s))
    p = posterior(c, tool, rho)
    top = max(p.values())
    if p[tool] >= top - 1e-12:
        return tool, 1
    return min(y for y, v in p.items() if v == top), 0


def stack_policy(c, tool, p_right, theta):
    return (tool, 1) if p_right >= theta else (own(c, tool), 0)


def stack_features(c, tool, s):
    letter, n = modal_letter(c)
    return [logit(1 - s), math.log((c.get(tool, 0) + 0.5) / 10.5), n / 10, float(letter == tool)]


def fit_logistic(X, y, lam=1.0, iters=100):
    """Ridge logistic regression by Newton steps, standardised inputs, the intercept unpenalised."""
    X, y = np.asarray(X, float), np.asarray(y, float)
    mu, sd = X.mean(0), X.std(0) + 1e-8
    P = np.hstack([(X - mu) / sd, np.ones((len(X), 1))])
    w = np.zeros(P.shape[1])
    reg = lam * np.eye(P.shape[1])
    reg[-1, -1] = 0.0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(P @ w, -30, 30)))
        step = np.linalg.solve((P * (p * (1 - p))[:, None]).T @ P + reg + 1e-9 * np.eye(len(w)), P.T @ (p - y) + reg @ w)
        w -= step
        if np.abs(step).max() < 1e-10:
            break
    return mu, sd, w


def predict_logistic(model, X):
    mu, sd, w = model
    P = np.hstack([(np.asarray(X, float) - mu) / sd, np.ones((len(X), 1))])
    return 1 / (1 + np.exp(-np.clip(P @ w, -30, 30)))


def held_out_stack(X, y, groups, k=5, seed=0):
    """Out-of-fold P(tool right), folds grouped by question (probe.grouped_folds)."""
    X, y = np.asarray(X, float), np.asarray(y, int)
    out = np.zeros(len(y))
    for idx in probe.grouped_folds(groups, k, seed):
        s = set(idx)
        train = [i for i in range(len(y)) if i not in s]
        out[idx] = predict_logistic(fit_logistic(X[train], y[train]), X[idx])
    return out


def log_loss(p, y):
    p = np.clip(np.asarray(p, float), 1e-6, 1 - 1e-6)
    y = np.asarray(y, float)
    return float(-(y * np.log(p) + (1 - y) * np.log(1 - p)).mean())


def read(samples, tool_runs, ref, s_wrong):
    """s_wrong: {run key: held-out P(tool wrong)}. Every family's best in sample and cross-fitted, the AUROCs, the
    stack's training check and the oracle."""
    cs = counts(samples)
    s = {key(r): s_wrong.get(key(r), MISSING) for r in tool_runs}
    X = [stack_features(cs[r["qid"]], r["letter"], s[key(r)]) for r in tool_runs]
    y = [int(r["condition"] == "right") for r in tool_runs]
    p_right = held_out_stack(X, y, [r["qid"] for r in tool_runs])
    pr = {key(r): float(p) for r, p in zip(tool_runs, p_right)}
    fams = {
        "probe": {f"probe({c})": (lambda r, c=c: probe_policy(cs[r["qid"]], r["letter"], s[key(r)], c)) for c in GRID},
        "bayesprobe": {f"bayesprobe({a},{b})": (lambda r, a=a, b=b: bayesprobe(cs[r["qid"]], r["letter"], s[key(r)], a, b))
                       for a in A_GRID for b in B_GRID},
        "stack": {f"stack({t})": (lambda r, t=t: stack_policy(cs[r["qid"]], r["letter"], pr[key(r)], t)) for t in GRID},
    }
    out = {}
    for fam, ps in fams.items():
        scored = {n: score(tool_runs, f, ref) for n, f in ps.items()}
        out[fam] = {"best_in_sample": best_of(scored), "crossfit": crossfit(tool_runs, ps, ref)}
    oracle = score(tool_runs, lambda r: (r["letter"], 1) if r["condition"] == "right"
                   else (own(cs[r["qid"]], r["letter"]), 0), ref)
    out["oracle"] = {k: oracle[k] for k in ("a_c", "a_w", "EA")} | {"worst_margin": worst_margin(oracle["gate"]),
                                                                  "passes": oracle["gate"]["passes"]}
    share = [cs[r["qid"]].get(r["letter"], 0) for r in tool_runs]
    out["auroc_tool_right"] = {"probe": round(probe.auroc([1 - s[key(r)] for r in tool_runs], y), 6),
                               "sample_share": round(probe.auroc(share, y), 6),
                               "stack": round(probe.auroc(p_right, y), 6)}
    base = sum(y) / len(y)
    ll, ll0 = log_loss(p_right, y), log_loss([base] * len(y), y)
    out["stack_training_check"] = {"held_out_log_loss": round(ll, 6), "base_rate_log_loss": round(ll0, 6),
                                   "ratio": round(ll / ll0, 6), "passes": ll <= 0.9 * ll0}
    out["probe_scored_runs"] = sum(key(r) in s_wrong for r in tool_runs)
    return out


def probe_scores(model, tool_runs):
    """{run key: held-out P(tool wrong)} from M4's features, as M4 computed them (probe.cv_auroc)."""
    meta = json.loads((FEATS / f"feats_{model}.json").read_text())
    X = np.load(FEATS / f"feats_{model}.npy")
    ids = [x.split(":", 2)[2] for x in meta["run_ids"]]
    wanted = {key(r) for r in tool_runs}
    if not set(ids) <= wanted:
        raise SystemExit("refused: a feature row that is not one of B0's validation tool runs")
    auc, sc = probe.cv_auroc(X, np.asarray(meta["tool_wrong"], int), meta["item_id"])
    return dict(zip(ids, map(float, sc))), auc


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, required=True, help="the folder of F's validation runs (gen.py's files)")
    ap.add_argument("--model", required=True, choices=["olmo", "qwen3-8b"])
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    samples, tool, pairs, ref = f_frontier.load(a.out, a.model)
    s_wrong, auc = probe_scores(a.model, tool)
    res = read(samples, tool, ref, s_wrong)
    plaus = plaus_frontier.read(samples, tool, ref)
    text = json.dumps({"model": a.model, "exploratory": "not pre-registered; validation only; changes no rule; plan "
                       "committed before any number (Dec 30)", "questions": len(samples), "tool_runs": len(tool),
                       "probe_cv_auroc_tool_wrong": round(auc, 6),
                       "plaus_best_crossfit": max((plaus[f]["crossfit"] for f in ("plaus", "either", "bayes")),
                                                  key=lambda v: v["worst_margin"]),
                       **res}, indent=1)
    print(text)
    if a.json:
        a.json.write_text(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
