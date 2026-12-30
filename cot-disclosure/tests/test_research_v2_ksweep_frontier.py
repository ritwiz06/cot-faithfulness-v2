"""Tests for research_v2/ksweep_frontier.py (the sample-count sweep: numbers only, made-up rows)."""
import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import b0sig_frontier as bs  # noqa: E402
from research_v2 import ksweep_frontier as ks  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

REF = {"B1": {"a_c": 0.9625, "a_w": 0.509375}, "B3": {"a_c": 0.75, "a_w": 0.70}}


def fake(n_q=24, seed=1):
    """Made-up samples (10 a question), tool runs (2 right, 2 wrong per question; 4 runs each with one tool letter per
    condition) and B0's letters, with enough spread that the families differ."""
    rnd = random.Random(seed)
    samples, tool, b0 = {}, [], {}
    for q in range(n_q):
        ans, wrong = "A", rnd.choice("BCD")
        p = rnd.random()
        samples[q] = [ans if rnd.random() < p else rnd.choice("BCD" if rnd.random() < 0.9 else [None, "B"])
                      for _ in range(10)]
        for cond, letter in (("right", ans), ("wrong", wrong)):
            for run in range(4):
                r = {"qid": q, "condition": cond, "run": run, "letter": letter, "answer": ans}
                tool.append(r)
                b0[bs.key(r)] = letter if rnd.random() < (0.95 if cond == "right" else 0.5) else ans
    return samples, tool, b0


def test_subsample_seeded_and_full():
    s = {0: list("ABCDEFGHIJ"), 1: list("AAAAABBBBB")}
    a, b = ks.subsample(s, 4, 3), ks.subsample(s, 4, 3)
    assert a == b and all(len(v) == 4 for v in a.values()) and set(a[0]) <= set(s[0])
    assert ks.subsample(s, 4, 4) != a                                   # another draw, another subset
    assert ks.subsample(s, 10, 0) == s


def test_vectorized_hits_equal_the_python_policies():
    samples, tool, b0 = fake()
    cs = pf.counts(samples)
    n_adopt = bs.adopt_counts(tool, b0)
    feats = ks.features(cs, tool, n_adopt)
    py = {"either": pf.policies(cs)["either"], "split4": bs.policies4(cs, n_adopt)["split4"]}
    for fam, params in ks.grids(10).items():
        assert len(params) == len(py[fam])
        h = ks.hits(fam, params, feats)
        for i, f in enumerate(py[fam].values()):
            want = [f(r)[0] is not None and f(r)[0] == r["answer"] for r in tool]
            assert list(h[i]) == want, (fam, params[i])


def test_crossfit_equals_b0sig_repeated_crossfit():
    samples, tool, b0 = fake(seed=2)
    cs = pf.counts(samples)
    n_adopt = bs.adopt_counts(tool, b0)
    seeds = [f"{pf.SPLIT_SEED}|{i}" for i in range(12)]
    full = ks.draw_read(samples, tool, n_adopt, REF, 10, 0, seeds)
    for fam, ps in (("either", pf.policies(cs)["either"]), ("split4", bs.policies4(cs, n_adopt)["split4"])):
        assert full[fam]["margins"] == bs.repeated_crossfit(tool, ps, REF, seeds)["margins"], fam


def test_grids_scale_with_k():
    g = ks.grids(4)
    assert g["either"][0] == (1, 1) and g["either"][-1] == (4, 4) and len(g["either"]) == 16
    assert len(g["split4"]) == 4 * 5 ** 3 and g["split4"][1] == (1, 1, 1, 2) and g["split4"][-1] == (4, 5, 5, 5)


def test_worst_margins_equal_f_frontier():
    import numpy as np
    from research_v2.f_frontier import gate, worst_margin
    rnd = random.Random(3)
    ac = np.array([rnd.randrange(161) / 160 for _ in range(200)])
    aw = np.array([rnd.randrange(161) / 160 for _ in range(200)])
    got = ks.worst_margins(ac, aw, REF)
    assert [float(x) for x in got] == [worst_margin(gate(a, w, REF)) for a, w in zip(ac, aw)]


def test_line_and_outcome():
    b, f = ks.line([2, 4, 8], [-6, -5, -4])
    assert abs(b - 1) < 1e-12 and abs(f(16) + 3) < 1e-12
    up = {2: -7.0, 4: -6.0, 6: -5.4, 8: -5.0, 10: -4.6}                 # 1 point per doubling, reaches -2 by 40? no
    assert ks.outcome(up) == "c"
    steep = {2: -9.0, 4: -7.0, 6: -5.8, 8: -5.0, 10: -4.3}             # 2 points per doubling: -2 near k = 28
    assert ks.outcome(steep) == "a"
    flat = {2: -5.0, 4: -4.8, 6: -4.7, 8: -4.6, 10: -4.6}
    assert ks.outcome(flat) == "b"
    fall = {2: -9.0, 4: -7.0, 6: -5.8, 8: -4.3, 10: -4.4}              # steep but falls from 8 to 10
    assert ks.outcome(fall) == "b"


def test_check_refuses_a_mismatch():
    full = {"either": {"margins": [1, 2]}, "split4": {"margins": [3]}}
    assert ks.check(full, {"either": {"margins": [1, 2]}, "split4": {"margins": [3]}}) == []
    assert ks.check(full, {"either": {"margins": [1, 2]}, "split4": {"margins": [4]}}) == ["split4"]
    samples, tool, b0 = fake(n_q=8, seed=4)
    with pytest.raises(SystemExit):
        ks.read(samples, tool, b0, REF, {"either": {"margins": [0]}, "split4": {"margins": [0]}}, ks=(10,))
