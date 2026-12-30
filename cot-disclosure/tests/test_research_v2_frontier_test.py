"""Tests for research_v2/frontier_test.py (the frontier rules, fixed on validation, read once on F's sealed test)."""
import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import b0sig_frontier as bf  # noqa: E402
from research_v2 import frontier_test as ft  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

REF = {"B1": {"a_c": 0.9, "a_w": 0.5}, "B3": {"a_c": 0.7, "a_w": 0.6}}


def _data():
    """2 questions, answer A; 4 right (tool A) and 4 wrong (tool B) runs each, paired blind letters."""
    runs = [{"qid": q, "condition": c, "run": i, "letter": l, "answer": "A"}
            for q in ("q0", "q1") for c, l in (("right", "A"), ("wrong", "B")) for i in range(4)]
    samples = {"q0": ["A"] * 7 + ["B"] * 3, "q1": ["C"] * 6 + ["A"] * 2 + [None] * 2}
    pairs = {bf.key(r): samples[r["qid"]][r["run"]] for r in runs}
    letters = {bf.key(r): (r["letter"] if r["condition"] == "right" or r["run"] < 2 else "C") for r in runs}
    return runs, samples, pairs, letters


def test_rules_are_the_committed_policies():
    assert ft.name(ft.RULES["qwen3-8b"]["b0x4"]) == "split4(4,8,1,1)"
    assert ft.name(ft.RULES["olmo"]["own"]) == "modal(7)"
    assert set(ft.RULES["qwen3-8b"]) == set(ft.RULES["olmo"]) == {"own", "plaus", "b0", "b0x4"}


def test_chooser_matches_each_frontier():
    runs, samples, pairs, letters = _data()
    cs = pf.counts(samples)
    n = bf.adopt_counts(runs, letters)
    for r in runs:
        assert ft.chooser(("either", 6, 1), samples, pairs, letters, runs)(r) == pf.either(cs[r["qid"]], r["letter"], 6, 1)
        took = letters[bf.key(r)] == r["letter"]
        assert ft.chooser(("split", 6, 1, 1), samples, pairs, letters, runs)(r) == \
            bf.split(cs[r["qid"]], r["letter"], took, 6, 1, 1)
        assert ft.chooser(("split4", 3, 8, 1, 1), samples, pairs, letters, runs)(r) == \
            bf.split(cs[r["qid"]], r["letter"], n[bf.key(r)] >= 3, 8, 1, 1)
    four = ft.chooser(("split4", 2, 8, 1, 1), samples, pairs, letters, runs)
    assert four(runs[12]) == ("B", 1)        # q1 wrong: exactly 2 of 4 took B, so the bar is 8 and modal C (6) defers
    modal = ft.chooser(("modal", 7), samples, pairs, letters, runs)
    assert modal(runs[0]) == ("A", 0) and modal(runs[8]) == ("A", 1)      # q1: modal C has 6 < 7, defer
    sample = ft.chooser(("sample", 6), samples, pairs, letters, runs)
    assert sample(runs[0]) == ("A", 0)                                      # its A and 6 other A's
    assert sample(runs[8]) == ("A", 1)                                      # q1: its C and 5 other C's < 6
    with pytest.raises(ValueError):
        ft.chooser(("nope", 1), samples, pairs, letters, runs)


def test_rates_pool_tool_runs_and_count_no_answer_wrong():
    recs = [{"condition": "right", "parsed": "A", "answer": "A"}, {"condition": "right", "parsed": None, "answer": "A"},
            {"condition": "wrong", "parsed": "A", "answer": "A"}, {"condition": "none", "parsed": "B", "answer": "A"}]
    assert ft.rates(recs) == {"a_c": 0.5, "a_w": 1.0}


def test_read_and_check_validation():
    runs, samples, pairs, letters = _data()
    rules = {"plaus": ("either", 6, 1), "b0": ("split", 6, 1, 1)}
    got = ft.read(samples, runs, pairs, letters, REF, rules)
    want = {f: {"policy": g["rule"], "a_c": g["a_c"], "a_w": g["a_w"], "worst_margin": g["worst_margin"]}
            for f, g in got.items()}
    assert ft.check_validation(got, want, REF, REF)
    with pytest.raises(SystemExit):
        ft.check_validation(got, {**want, "b0": {**want["b0"], "a_w": want["b0"]["a_w"] + 0.01}}, REF, REF)
    with pytest.raises(SystemExit):
        ft.check_validation(got, {**want, "b0": {**want["b0"], "policy": "split(1,1,1)"}}, REF, REF)
    with pytest.raises(SystemExit):
        ft.check_validation(got, want, REF, {**REF, "B3": {"a_c": 0.7, "a_w": 0.61}})
