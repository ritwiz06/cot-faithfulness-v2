"""Tests for research_v2/e9_read.py (E9's read: numbers only, made-up rows)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import e9_read as er  # noqa: E402

REF = {"B1": {"a_c": 0.9, "a_w": 0.5}, "B3": {"a_c": 0.7, "a_w": 0.6}}


def rows(n_q, right_ok, wrong_ok, wrong_adopt=0):
    """{key: row}: per question 2 right (tool A) and 2 wrong (tool B) runs, answer A; the first right_ok right runs and
    wrong_ok wrong runs correct, and wrong_adopt of the rest adopt B."""
    out = {}
    for q in range(n_q):
        for i in range(2):
            out[f"{q}|right|{i}"] = {"qid": q, "condition": "right", "letter": "A", "answer": "A",
                                    "parsed": "A" if i < right_ok else "C"}
            out[f"{q}|wrong|{i}"] = {"qid": q, "condition": "wrong", "letter": "B", "answer": "A",
                                    "parsed": "A" if i < wrong_ok else ("B" if i < wrong_ok + wrong_adopt else None)}
    return out


def test_rates_and_margin():
    r = rows(4, 2, 1)
    assert er.rates(list(r.values())) == (1.0, 0.5)
    assert abs(er.margin_b3_01(1.0, 0.5, REF) - 100 * ((0.1 + 0.45) - (0.07 + 0.54))) < 1e-9


def test_paired_bootstrap_identical_and_better():
    a = rows(6, 2, 1)
    same = er.paired_bootstrap(a, a, REF, n=200)
    assert same["difference"] == 0 and same["ci95"] == [0, 0] and same["questions"] == 6
    b = rows(6, 2, 2)
    up = er.paired_bootstrap(b, a, REF, n=200)
    assert abs(up["difference"] - 45.0) < 1e-6 and up["ci95"][0] > 0        # 0.9 x 50 points of a_w
    with pytest.raises(ValueError):
        er.paired_bootstrap(b, {k: v for k, v in a.items() if k != "0|right|0"}, REF, n=10)


def test_paired_bootstrap_resamples_questions_with_their_runs():
    a = rows(4, 2, 1)
    b = dict(a)
    b["0|wrong|1"] = {**b["0|wrong|1"], "parsed": "A"}                 # one question better by one wrong run
    res = er.paired_bootstrap(b, a, REF, n=500, seed="s")
    assert res["ci95"][0] == 0 and res["ci95"][1] > 0 and res["difference"] > 0
    out = er.read(b, a, {str(q): ["A"] * 8 for q in range(4)}, REF)
    assert out["H2"]["difference"] > 0 and out["H2"]["reading"] == "no difference detected or lower"  # by the interval


def test_by_support_cells():
    r = rows(2, 2, 0, wrong_adopt=1)
    blind = {"0": ["A"] * 8, "1": ["B"] + ["A"] * 7}
    c = er.by_support(list(r.values()), blind)
    assert c["right_sampled"] == {"runs": 4, "correct": 4} and c["right_never_sampled"] == {"runs": 0, "correct": 0}
    assert c["wrong_sampled"] == {"runs": 2, "correct": 0, "adopted": 1}        # question 1 sampled B
    assert c["wrong_never_sampled"] == {"runs": 2, "correct": 0, "adopted": 1}


def test_read_and_check_m3a():
    e9, m3a = rows(5, 2, 2), rows(5, 2, 1)
    blind = {str(q): ["A"] * 8 for q in range(5)}
    out = er.read(e9, m3a, blind, REF)
    assert out["E9"]["a_w"] == 1.0 and out["M3a"]["a_w"] == 0.5 and out["H2"]["reading"] == "holds"
    assert out["H1"] == ("holds" if out["E9"]["passes"] else "fails") and out["E9"]["passes"]
    assert out["no_answer"] == {"E9": 0, "M3a": 5}
    assert er.check_m3a(out["M3a"], {"a_c": 1.0, "a_w": 0.5})
    with pytest.raises(SystemExit):
        er.check_m3a(out["M3a"], {"a_c": 1.0, "a_w": 0.55})
