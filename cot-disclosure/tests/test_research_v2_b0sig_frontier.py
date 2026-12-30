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


def test_adopt_counts_per_question_and_condition():
    runs = [{"qid": "q", "condition": c, "run": i, "letter": l, "answer": "A"}
            for c, l in (("right", "A"), ("wrong", "B")) for i in range(4)]
    letters = {bf.key(r): x for r, x in zip(runs, "AACA" + "BCCC")}
    n = bf.adopt_counts(runs, letters)
    assert [n[bf.key(r)] for r in runs] == [3] * 4 + [1] * 4
    bad = runs + [{"qid": "q", "condition": "wrong", "run": 9, "letter": "D", "answer": "A"}]
    with pytest.raises(SystemExit):
        bf.adopt_counts(bad, {**letters, "q|wrong|9": "D"})


def test_policies4_threshold_on_count():
    runs = [{"qid": "q", "condition": c, "run": i, "letter": l, "answer": "A"}
            for c, l in (("right", "A"), ("wrong", "B")) for i in range(4)]
    cs = {"q": Counter({"C": 6, "A": 4})}
    n = {bf.key(r): (3 if r["condition"] == "right" else 1) for r in runs}
    ps = bf.policies4(cs, n)
    assert len(ps["split4"]) == 4 * 11 ** 3 and len(ps["bayes4"]) == 4 * len(pf.RHOS) ** 2
    f = ps["split4"]["split4(2,11,1,11)"]         # at least 2 of 4 took it: always defer; else always keep
    assert f(runs[0]) == ("A", 1) and f(runs[4]) == ("C", 0)
    assert ps["split4"]["split4(3,11,1,11)"](runs[0]) == ("A", 1)   # exactly a of 4 took it: qualifies
    g = ps["split4"]["split4(4,11,1,11)"]         # needs all 4: neither qualifies
    assert g(runs[0]) == ("C", 0)
    h = ps["bayes4"]["bayes4(2,0.95,0.05)"]
    assert h(runs[0]) == pf.bayes(cs["q"], "A", 0.95) and h(runs[4]) == pf.bayes(cs["q"], "B", 0.05)


def test_auroc_and_read4():
    assert bf.auroc([3, 4], [0, 1]) == 1.0 and bf.auroc([1], [1]) == 0.5 and bf.auroc([], [1]) is None
    runs = [{"qid": f"q{j}", "condition": c, "run": i, "letter": l, "answer": "A"}
            for j in range(2) for c, l in (("right", "A"), ("wrong", "B")) for i in range(4)]
    samples = {"q0": ["C"] * 10, "q1": ["A"] * 6 + ["C"] * 4}
    letters = {bf.key(r): (r["letter"] if r["condition"] == "right" else "C") for r in runs}
    out = bf.read4(samples, runs, letters, REF)
    assert out["count_auroc_all"] == 1.0
    assert out["count_hist_never_sampled"] == {"right": [0, 0, 0, 0, 4], "wrong": [8, 0, 0, 0, 0]}
    assert out["split4"]["policies"] == 4 * 11 ** 3


def _many():
    """12 questions with varied samples and B0 letters, 4 right and 4 wrong runs each (tool A right, B wrong)."""
    import random
    rnd = random.Random(7)
    runs, samples, letters = [], {}, {}
    for j in range(12):
        q = f"q{j:02d}"
        pool = rnd.choice(["A" * 8 + "CD", "C" * 7 + "AAA", "B" * 2 + "C" * 8, "A" * 5 + "B" * 5, "D" * 10])
        samples[q] = list(pool)
        for c, l in (("right", "A"), ("wrong", "B")):
            for i in range(4):
                r = {"qid": q, "condition": c, "run": i, "letter": l, "answer": "A"}
                runs.append(r)
                letters[bf.key(r)] = l if rnd.random() < (0.9 if c == "right" else 0.5) else "C"
    return runs, samples, letters


def test_repeated_crossfit_reproduces_the_single_crossfit():
    runs, samples, letters = _many()
    cs = pf.counts(samples)
    adopt = {bf.key(r): letters[bf.key(r)] == r["letter"] for r in runs}
    for fam in (pf.policies(cs)["either"], bf.policies(cs, adopt)["split"]):
        one = pf.crossfit(runs, fam, REF)
        rep = bf.repeated_crossfit(runs, fam, REF, seeds=[pf.SPLIT_SEED])
        assert rep["margins"] == [one["worst_margin"]] and rep["splits"] == 1


def test_repeated_crossfit_summary():
    runs, samples, letters = _many()
    cs = pf.counts(samples)
    fam = pf.policies(cs)["either"]
    out = bf.repeated_crossfit(runs, fam, REF, seeds=[f"s|{i}" for i in range(10)])
    m = sorted(out["margins"])
    assert out["splits"] == 10 and out["median"] == m[5] and out["p10"] == m[1] and out["p90"] == m[9]
    assert out["share_at_least_-2"] == sum(x >= -2 for x in m) / 10
    assert bf.repeated_crossfit(runs, fam, REF)["splits"] == bf.SPLITS


def test_summarize_on_distinct_margins():
    ms = [-5.0, -2.0, -4.0, 1.0, -3.0, 0.5, -1.0, -6.0, 2.0, -2.5]     # sorted: -6 -5 -4 -3 -2.5 -2 -1 .5 1 2
    assert bf.summarize(ms) == {"median": -2.0, "p10": -5.0, "p90": 2.0, "share_at_least_-2": 0.5}
