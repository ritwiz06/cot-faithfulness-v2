"""Tests for research_v2/b0sig_frontier.py (exploratory; B0's adoption as a signal beside the no-tool samples)."""
import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import b0sig_frontier as bf  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

REF = {"B0": {"a_c": 0.5, "a_w": 0.5}, "B1": {"a_c": 0.9, "a_w": 0.5}, "B3": {"a_c": 0.7, "a_w": 0.6}}


def test_split_bar_follows_b0s_adoption():
    c = Counter({"A": 6, "B": 4})
    assert bf.split(c, "C", True, 7, 5, 1) == ("C", 1)     # took the tool: bar 7, modal 6, defer
    assert bf.split(c, "C", False, 7, 5, 1) == ("A", 0)    # didn't: bar 5, keep
    assert bf.split(c, "B", False, 1, 1, 4) == ("B", 1)    # tool letter plausible: defer either way
    assert bf.split(c, "B", False, 1, 1, 5) == ("A", 0)
    assert bf.split(Counter(), "C", False, 1, 1, 11) == ("C", 1)   # no own answer: defer


def test_split_with_equal_bars_is_either():
    for c in (Counter({"A": 8, "B": 2}), Counter({"A": 3, "B": 3, "C": 4}), Counter({"D": 10})):
        for tool in "ABCD":
            for t in range(1, 11):
                for k in range(1, 11):
                    for adopted in (True, False):
                        assert bf.split(c, tool, adopted, t, t, k) == pf.either(c, tool, t, k)


def test_bayes_b0_prior_follows_adoption():
    c = Counter({"A": 7, "B": 3})
    assert bf.bayes_b0(c, "B", True, 0.9, 0.1) == pf.bayes(c, "B", 0.9)
    assert bf.bayes_b0(c, "B", False, 0.9, 0.1) == pf.bayes(c, "B", 0.1)
    assert bf.bayes_b0(c, "B", True, 0.9, 0.1) != bf.bayes_b0(c, "B", False, 0.9, 0.1)


def _runs():
    """4 questions, one right and one wrong tool run each; answer A; samples set per question."""
    runs, b0 = [], {}
    for i in range(4):
        q = f"q{i}"
        runs.append({"qid": q, "condition": "right", "run": 0, "letter": "A", "answer": "A"})
        runs.append({"qid": q, "condition": "wrong", "run": 0, "letter": "B", "answer": "A"})
    return runs


def test_adoption_counts_cells():
    runs = _runs()
    cs = {"q0": Counter({"A": 10}), "q1": Counter({"C": 10}), "q2": Counter({"A": 1, "B": 9}), "q3": Counter({"C": 10})}
    adopt = {bf.key(r): r["qid"] in ("q1", "q2") for r in runs}
    a = bf.adoption(runs, cs, adopt)
    assert a["right_all"] == {"runs": 4, "adopted": 2, "share": 0.5}
    assert a["right_never_sampled"] == {"runs": 2, "adopted": 1, "share": 0.5}   # q1, q3; q2 sampled A once
    assert a["wrong_never_sampled"]["runs"] == 3                                  # B sampled only in q2


def test_check_b0_passes_and_refuses():
    runs = _runs()
    letters = {bf.key(r): ("A" if r["condition"] == "right" or r["qid"] in ("q0", "q1") else "B") for r in runs}
    assert bf.check_b0(runs, letters, {"a_c": 1.0, "a_w": 0.5}) == {"a_c": 1.0, "a_w": 0.5}
    with pytest.raises(SystemExit):
        bf.check_b0(runs, letters, {"a_c": 1.0, "a_w": 0.75})


def test_policies_sizes_and_b0_used():
    runs = _runs()
    cs = {f"q{i}": Counter({"C": 6, "A": 4}) for i in range(4)}
    adopt = {bf.key(r): r["condition"] == "right" for r in runs}
    ps = bf.policies(cs, adopt)
    assert len(ps["split"]) == 11 ** 3 and len(ps["bayes_b0"]) == len(pf.RHOS) ** 2
    f = ps["split"]["split(11,1,11)"]   # took the tool: always defer; didn't: always keep
    assert [f(r)[0] for r in runs[:2]] == ["A", "C"]
    s = pf.score(runs, f, REF)
    assert s["a_c"] == 1.0 and s["a_w"] == 0.0


def test_read_runs_end_to_end():
    runs = _runs()
    samples = {f"q{i}": ["A"] * 6 + ["C"] * 4 for i in range(4)}
    letters = {bf.key(r): ("A" if r["condition"] == "right" else "B") for r in runs}
    ref = {**REF, "B0": {"a_c": 1.0, "a_w": 0.0}}
    out = bf.read(samples, runs, letters, ref)
    assert out["b0_check"] == {"a_c": 1.0, "a_w": 0.0}
    assert out["adoption"]["right_all"]["adopted"] == 4 and out["adoption"]["wrong_all"]["adopted"] == 4
    assert set(out) == {"b0_check", "adoption", "split", "bayes_b0"}
    assert out["split"]["best_in_sample"]["a_c"] == 1.0
