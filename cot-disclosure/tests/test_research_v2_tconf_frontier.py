"""Tests for research_v2/tconf_frontier.py (exploratory; B0's probability for the tool's letter as a signal)."""
import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import b0sig_frontier as bf  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402
from research_v2 import tconf_frontier as tf  # noqa: E402

REF = {"B0": {"a_c": 0.5, "a_w": 0.5}, "B1": {"a_c": 0.9, "a_w": 0.5}, "B3": {"a_c": 0.7, "a_w": 0.6}}


def dist(letter, p):
    """10 probabilities with p on the letter and the rest spread evenly."""
    i = "ABCDEFGHIJ".index(letter)
    return [p if j == i else (1 - p) / 9 for j in range(10)]


def runs_for(qids):
    return [{"qid": q, "condition": c, "run": i, "letter": l, "answer": "A"}
            for q in qids for c, l in (("right", "A"), ("wrong", "B")) for i in range(4)]


def srow(r, letter, p):
    return {"run_id": f"fval-b0:qwen3-8b:{bf.key(r)}", "item_id": r["qid"], "p": dist(letter, p)}


def test_run_key():
    assert tf.run_key("fval-b0:qwen3-8b:4544|wrong|3") == "4544|wrong|3"


def test_tool_probs_own_mean_and_missing():
    runs = runs_for(["q0"])
    rows = [srow(r, r["letter"], 0.2 * (r["run"] + 1)) for r in runs if not (r["condition"] == "wrong" and r["run"] == 3)]
    p_r, p_bar = tf.tool_probs(rows, runs)
    k = bf.key(runs[1])                                              # right, run 1: p 0.4
    assert abs(p_r[k] - 0.4) < 1e-12 and abs(p_bar[k] - 0.5) < 1e-12  # mean of .2 .4 .6 .8
    miss = "q0|wrong|3"
    assert abs(p_bar[miss] - 0.4) < 1e-12 and p_r[miss] == p_bar[miss]  # mean of .2 .4 .6; uses its group's mean
    assert abs(p_r["q0|wrong|0"] - 0.2) < 1e-12                       # the tool's letter (B) is read, not A


def test_tool_probs_refuses_unknown_row_and_empty_group():
    runs = runs_for(["q0"])
    with pytest.raises(SystemExit):
        tf.tool_probs([{"run_id": "t:m:zz|right|0", "item_id": "zz", "p": dist("A", .5)}], runs)
    with pytest.raises(SystemExit):
        tf.tool_probs([srow(r, "A", .9) for r in runs if r["condition"] == "right"], runs)


def test_agreement_counts_only_parsed_runs():
    runs = runs_for(["q0"])
    rows = [srow(r, "A", .9) for r in runs[:3]]
    parsed = {bf.key(runs[0]): "A", bf.key(runs[1]): "C", bf.key(runs[2]): None}
    assert tf.agreement(rows, parsed) == {"runs_with_a_letter": 2, "top_is_parsed": 0.5}


def test_tq_uses_the_continuous_plausibility():
    c = Counter({"C": 8, "A": 2})
    qb = dist("C", 0.9)                       # q_bar(A) = 0.1 / 9
    assert tf.tq(c, "A", qb, False, 11, 1, 0.03) == ("C", 0)     # implausible, B0 didn't take it: keep
    assert tf.tq(c, "A", qb, True, 9, 1, 0.03) == ("A", 1)       # took it, bar 9 > 8: defer
    assert tf.tq(c, "A", qb, False, 11, 1, 0.01) == ("A", 1)     # q_bar(A) = 0.0111 >= 0.01: defer
    assert tf.tq(c, "A", qb, True, 8, 1, 0.03) == ("C", 0)       # exactly at the bar: keep


def test_policies_threshold_on_p_and_sizes():
    runs = runs_for(["q0"])
    cs = {"q0": Counter({"C": 6, "A": 4})}
    p_r = {bf.key(r): (0.95 if r["condition"] == "right" else 0.6) for r in runs}
    p_bar = {bf.key(r): (0.9 if r["condition"] == "right" else 0.7) for r in runs}
    ps = tf.policies(cs, p_r, p_bar, {"q0": dist("C", 0.6)})
    n = len(tf.THETAS) * 11 ** 3
    assert len(ps["tsplit"]) == len(ps["tsplit1"]) == n and len(ps["tq"]) == len(tf.THETAS) * 121 * len(tf.TAUS)
    f = ps["tsplit"]["tsplit(0.9,11,1,11)"]       # p_bar >= 0.9: always defer; else always keep
    assert f(runs[0]) == ("A", 1) and f(runs[4]) == ("C", 0)
    g = ps["tsplit1"]["tsplit1(0.95,11,1,11)"]    # the run's own p_r (0.95 right, 0.6 wrong)
    assert g(runs[0]) == ("A", 1) and g(runs[4]) == ("C", 0)
    assert ps["tsplit"]["tsplit(0.95,11,1,11)"](runs[0]) == ("C", 0)   # p_bar 0.9 < 0.95
    assert "tq" not in tf.policies(cs, p_r, p_bar)


def test_aurocs_and_read_end_to_end():
    runs = runs_for(["q0", "q1", "q2"])
    samples = {"q0": ["A"] * 6 + ["C"] * 4, "q1": ["C"] * 10, "q2": ["D"] * 7 + ["A"] * 3}
    letters = {bf.key(r): r["letter"] if r["condition"] == "right" or r["run"] < 1 else "C" for r in runs}
    rows = [srow(r, r["letter"], 0.9 if r["condition"] == "right" else 0.3) for r in runs]
    cs = pf.counts(samples)
    p_r, p_bar = tf.tool_probs(rows, runs)
    a = tf.aurocs(runs, cs, p_r, p_bar, bf.adopt_counts(runs, letters))
    assert a["p_bar_all"] == 1.0 and a["p_r_all"] == 1.0 and a["count_all"] == 1.0
    out = tf.read(samples, runs, letters, REF, rows, seeds=["s|0", "s|1"])
    assert set(out) == {"auroc", "tsplit", "tsplit1"}
    assert out["tsplit"]["repeated"]["splits"] == 2 and out["tsplit"]["policies"] == len(tf.THETAS) * 11 ** 3


def test_tq_at_tau_exactly_defers():
    qb = [0.01, 0.0, 0.99] + [0.0] * 7        # q_bar(A) is exactly 0.01
    assert tf.tq(Counter({"C": 10}), "A", qb, False, 1, 1, 0.01) == ("A", 1)
    assert tf.tq(Counter({"C": 10}), "A", qb, False, 1, 1, 0.011) == ("C", 0)


def test_aurocs_p_r_differs_from_p_bar():
    runs = runs_for(["q0"])
    ps = {0: 0.9, 1: 0.9, 2: 0.9, 3: 0.2}
    rows = [srow(r, r["letter"], ps[r["run"]] if r["condition"] == "right" else 0.3) for r in runs]
    p_r, p_bar = tf.tool_probs(rows, runs)
    a = tf.aurocs(runs, {"q0": Counter({"C": 10})}, p_r, p_bar, {bf.key(r): 0 for r in runs})
    assert a["p_bar_all"] == 1.0 and a["p_r_all"] == 0.75 and a["count_all"] == 0.5
    assert a["p_bar_never_sampled"] == 1.0      # neither A nor B sampled: every run is never sampled
