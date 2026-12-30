"""Tests for research_v2/combo_frontier.py (exploratory; the combined-signal policies, the stack and its check)."""
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import combo_frontier as cf  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

REF = {"B1": {"a_c": 0.9, "a_w": 0.5}, "B3": {"a_c": 0.7, "a_w": 0.6}}
LETTERS = "ABCDEFGHIJ"


def synthetic(nq=40, seed=0):
    """nq questions, the answer A, 10 no-tool samples (a mix), 4 right and 4 wrong tool runs each."""
    rng = random.Random(seed)
    samples, runs = {}, []
    for q in range(nq):
        qid = str(q)
        k = rng.randint(3, 10)
        samples[qid] = ["A"] * k + [rng.choice(LETTERS[1:]) for _ in range(10 - k)]
        for i in range(4):
            runs.append({"qid": qid, "condition": "right", "run": i, "letter": "A", "answer": "A"})
            runs.append({"qid": qid, "condition": "wrong", "run": i, "letter": LETTERS[1 + (q + i) % 9], "answer": "A"})
    return samples, runs


def test_probe_policy_cut():
    c = Counter({"A": 6, "B": 4})
    assert cf.probe_policy(c, "C", 0.8, 0.5) == ("A", 0)
    assert cf.probe_policy(c, "C", 0.4, 0.5) == ("C", 1)
    assert cf.probe_policy(c, "C", 0.5, 0.5) == ("A", 0)          # at the cut: fires
    assert cf.probe_policy(Counter(), "C", 0.9, 0.5) == ("C", 0)  # no own answer: the tool's letter


def test_bayesprobe_with_b0_is_bayes():
    for c in (Counter({"A": 10}), Counter({"A": 4, "B": 3, "C": 3}), Counter({"B": 6, "A": 4})):
        for a in cf.A_GRID:
            for s in (0.1, 0.5, 0.9):
                assert cf.bayesprobe(c, "B", s, a, 0.0) == pf.bayes(c, "B", cf.sigmoid(a))


def test_bayesprobe_follows_the_probe():
    c = Counter({"A": 7, "B": 3})
    assert cf.bayesprobe(c, "B", 0.01, 0.0, 2.0) == ("B", 1)   # the probe says the tool is right
    assert cf.bayesprobe(c, "B", 0.99, 0.0, 2.0) == ("A", 0)   # the probe says it is wrong


def test_stack_features():
    f = cf.stack_features(Counter({"A": 7, "B": 3}), "B", 0.5)
    assert abs(f[0]) < 1e-9
    assert abs(f[1] - np.log(3.5 / 10.5)) < 1e-12
    assert f[2] == 0.7 and f[3] == 0.0
    assert cf.stack_features(Counter({"B": 7, "A": 3}), "B", 0.5)[3] == 1.0


def test_held_out_stack_does_not_leak():
    rng = np.random.default_rng(0)
    groups = [i // 8 for i in range(400)]
    X = rng.normal(size=(400, 120))
    y = rng.integers(0, 2, 400)                              # labels unrelated to X; in sample, 120 inputs overfit
    p = cf.held_out_stack(X, y, groups)
    assert abs(cf.probe.auroc(p, y) - 0.5) < 0.1
    X2 = np.column_stack([y + 0.1 * rng.normal(size=400), rng.normal(size=(400, 3))])
    assert cf.probe.auroc(cf.held_out_stack(X2, y, groups), y) > 0.95


def test_log_loss_and_base():
    assert abs(cf.log_loss([0.5, 0.5], [1, 0]) - np.log(2)) < 1e-12
    assert cf.log_loss([0.9, 0.1], [1, 0]) < cf.log_loss([0.5, 0.5], [1, 0])


def test_read_perfect_probe_reaches_oracle():
    samples, runs = synthetic()
    s_wrong = {cf.key(r): (0.95 if r["condition"] == "wrong" else 0.05) for r in runs}
    out = cf.read(samples, runs, REF, s_wrong)
    o = out["oracle"]
    assert o["a_c"] == 1.0
    best = out["probe"]["best_in_sample"]
    assert best["a_c"] == o["a_c"] and best["a_w"] == o["a_w"]
    st = out["stack"]["best_in_sample"]
    assert st["a_c"] == o["a_c"] and st["a_w"] == o["a_w"]
    assert out["auroc_tool_right"]["probe"] == 1.0
    assert out["stack_training_check"]["passes"]
    assert out["probe_scored_runs"] == len(runs)


def test_read_uninformative_probe_fails_check_or_matches_samples():
    samples, runs = synthetic()
    rng = random.Random(1)
    s_wrong = {cf.key(r): rng.random() for r in runs}
    out = cf.read(samples, runs, REF, s_wrong)
    assert abs(out["auroc_tool_right"]["probe"] - 0.5) < 0.1
    # the oracle bounds the families that answer only the tool or own (bayesprobe may pick a second letter)
    for fam in ("probe", "stack"):
        assert out[fam]["best_in_sample"]["worst_margin"] <= out["oracle"]["worst_margin"] + 1e-9


def test_missing_probe_score_is_half():
    samples, runs = synthetic(nq=10)
    s_wrong = {cf.key(r): 0.9 for r in runs[1:]}
    out = cf.read(samples, runs, REF, s_wrong)
    assert out["probe_scored_runs"] == len(runs) - 1
    assert cf.MISSING == 0.5
    one = cf.read(samples, runs[:1] + runs[8:], REF, {cf.key(r): 0.9 for r in runs[8:]})
    # the unscored right run (score 0.5) defers at probe(0.55) and keeps own at probe(0.5)
    assert cf.probe_policy(Counter(samples[runs[0]["qid"]]), "A", cf.MISSING, 0.55) == ("A", 1)
    assert one["probe_scored_runs"] == len(runs) - 8


def test_stack_check_fails_without_signal():
    rng = random.Random(2)
    samples, runs = {}, []
    for q in range(60):
        qid, ans = str(q), rng.choice(LETTERS)
        samples[qid] = list(LETTERS)                          # every letter once: no plausibility signal
        wrong = [x for x in LETTERS if x != ans]
        for i in range(4):
            runs.append({"qid": qid, "condition": "right", "run": i, "letter": ans, "answer": ans})
            runs.append({"qid": qid, "condition": "wrong", "run": i, "letter": rng.choice(wrong), "answer": ans})
    out = cf.read(samples, runs, REF, {cf.key(r): rng.random() for r in runs})
    assert not out["stack_training_check"]["passes"]
    assert out["stack_training_check"]["ratio"] > 0.9
