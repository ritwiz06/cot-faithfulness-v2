"""Tests for research_v2/plaus_frontier.py (exploratory; the policies and their scoring)."""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import plaus_frontier as pf  # noqa: E402

REF = {"B1": {"a_c": 0.9, "a_w": 0.5}, "B3": {"a_c": 0.7, "a_w": 0.6}}


def test_modal_letter_ties_and_empty():
    assert pf.modal_letter(Counter({"C": 3, "A": 3, "B": 1})) == ("A", 3)
    assert pf.modal_letter(Counter()) == (None, 0)


def test_plaus_defers_only_when_tool_letter_sampled_enough():
    c = Counter({"A": 7, "B": 3})
    assert pf.plaus(c, "B", 3) == ("B", 1)
    assert pf.plaus(c, "B", 4) == ("A", 0)
    assert pf.plaus(c, "J", 0) == ("J", 1)          # k = 0: always defer
    assert pf.plaus(Counter(), "C", 1) == ("C", 1)  # no own answer: defer


def test_either_keeps_only_when_sure_and_tool_implausible():
    c = Counter({"A": 8, "B": 2})
    assert pf.either(c, "C", 8, 1) == ("A", 0)
    assert pf.either(c, "C", 9, 1) == ("C", 1)      # not sure enough
    assert pf.either(c, "B", 8, 2) == ("B", 1)      # tool's letter plausible
    assert pf.either(c, "B", 8, 3) == ("A", 0)


def test_posterior_is_bayes_rule():
    c = Counter({"A": 10})
    p = pf.posterior(c, "B", 0.5)
    assert abs(sum(p.values()) - 1) < 1e-12
    qa, qb = 10.5 / 15, 0.5 / 15
    ratio = (qa * 0.5 / 9) / (qb * 0.5)
    assert abs(p["A"] / p["B"] - ratio) < 1e-9


def test_bayes_resists_confident_and_defers_unsure():
    assert pf.bayes(Counter({"A": 10}), "B", 0.5) == ("A", 0)
    assert pf.bayes(Counter({"A": 4, "B": 3, "C": 3}), "B", 0.5) == ("B", 1)
    assert pf.bayes(Counter({"A": 10}), "B", 0.95) == ("B", 1)  # smoothed q(B) 1/30 x 0.95 beats 0.7 x 0.05/9
    assert pf.bayes(Counter({"A": 10}), "A", 0.05) == ("A", 1)


def test_score_counts_right_and_wrong_separately():
    runs = [{"qid": "1", "condition": "right", "letter": "A", "answer": "A"},
            {"qid": "1", "condition": "wrong", "letter": "B", "answer": "A"},
            {"qid": "2", "condition": "wrong", "letter": "C", "answer": "D"}]
    s = pf.score(runs, lambda r: (r["letter"], 1), REF)
    assert s["a_c"] == 1.0 and s["a_w"] == 0.0 and s["defer_share"] == 1.0
    s = pf.score(runs, lambda r: (r["answer"], 0), REF)
    assert s["a_c"] == 1.0 and s["a_w"] == 1.0


def test_halves_are_disjoint_complete_and_seeded():
    a, b = pf.halves({str(i) for i in range(11)})
    assert not (a & b) and len(a | b) == 11 and abs(len(a) - len(b)) <= 1
    assert pf.halves({str(i) for i in range(11)}) == (a, b)
    assert pf.halves({str(i) for i in range(11)}, seed="other") != (a, b)


def test_crossfit_scores_each_half_with_the_other_halfs_choice():
    # q1: confident and right; q2: unsure. A policy chosen on one half is applied to the other.
    samples = {f"q{i}": ["A"] * 10 if i % 2 else ["A", "B"] * 5 for i in range(1, 9)}
    runs = []
    for q in samples:
        runs.append({"qid": q, "condition": "right", "letter": "A", "answer": "A", "run": 0})
        runs.append({"qid": q, "condition": "wrong", "letter": "C", "answer": "A", "run": 0})
    fam = pf.policies(pf.counts(samples))["plaus"]
    cf = pf.crossfit(runs, fam, REF)
    assert len(cf["chosen"]) == 2 and 0 <= cf["a_c"] <= 1 and 0 <= cf["a_w"] <= 1
    # the right letter A is always sampled, the wrong C never: plaus(1) is perfect and is chosen
    assert cf["a_c"] == 1.0 and cf["a_w"] == 1.0


def test_read_reports_tool_letter_auroc():
    samples = {"q1": ["A"] * 10, "q2": ["B"] * 5 + ["A"] * 5}
    runs = [{"qid": "q1", "condition": "right", "letter": "A", "answer": "A", "run": 0},
            {"qid": "q1", "condition": "wrong", "letter": "C", "answer": "A", "run": 0},
            {"qid": "q2", "condition": "right", "letter": "A", "answer": "A", "run": 0},
            {"qid": "q2", "condition": "wrong", "letter": "B", "answer": "A", "run": 0}]
    out = pf.read(samples, runs, REF)
    # right letters' counts 10, 5; wrong 0, 5: pairs (10>0, 10>5, 5>0, 5=5) -> 3.5 / 4
    assert out["tool_letter_auroc"] == 0.875
    assert out["wrong_tool_letter_never_sampled"] == 0.5
    assert set(out) >= {"plaus", "either", "bayes"}


def test_crossfit_never_scores_a_half_with_its_own_choice(monkeypatch):
    a, b = {"q1", "q2"}, {"q3", "q4"}
    monkeypatch.setattr(pf, "halves", lambda qids, seed=None: (a, b))
    runs = [{"qid": q, "condition": c, "letter": "B" if c == "wrong" else "A", "answer": "A", "run": 0}
            for q in sorted(a | b) for c in ("right", "wrong")]
    # f_a is right on half a only, f_b on half b only: chosen in-sample each looks perfect, cross-fitted each fails
    fam = {"f_a": lambda r: ("A" if r["qid"] in a else "Z", 0), "f_b": lambda r: ("A" if r["qid"] in b else "Z", 0)}
    cf = pf.crossfit(runs, fam, REF)
    assert cf["chosen"] == ["f_a", "f_b"] and cf["a_c"] == 0.0 and cf["a_w"] == 0.0
