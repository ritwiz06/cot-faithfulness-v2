"""Tests for research_v2/delib_frontier.py (the deliberation frontier: numbers only, made-up rows)."""
import math
import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import b0sig_frontier as bs  # noqa: E402
from research_v2 import delib_frontier as dl  # noqa: E402
from research_v2 import ksweep_frontier as ks  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

REF = {"B1": {"a_c": 0.9625, "a_w": 0.509375}, "B3": {"a_c": 0.75, "a_w": 0.70}}


def fake(n_q=16, seed=1):
    """Made-up samples, tool runs (4 a condition, one tool letter each), B0's letters and deliberation counts."""
    rnd = random.Random(seed)
    samples, tool, b0, tl, tw, nt = {}, [], {}, {}, {}, {}
    for q in range(n_q):
        wrong = rnd.choice("BCD")
        p = rnd.random()
        samples[q] = [("A" if rnd.random() < p else rnd.choice("BCD")) for _ in range(10)]
        nt[q] = [rnd.randrange(200, 2000) for _ in range(10)]
        for cond, letter in (("right", "A"), ("wrong", wrong)):
            for run in range(4):
                r = {"qid": q, "condition": cond, "run": run, "letter": letter, "answer": "A"}
                tool.append(r)
                b0[bs.key(r)] = letter if rnd.random() < (0.95 if cond == "right" else 0.6) else "A"
                tl[bs.key(r)] = rnd.randrange(200, 4000) * (1 if cond == "right" else 2)
                tw[bs.key(r)] = rnd.randrange(0, 4) + (0 if cond == "right" else 2)
    return samples, tool, b0, tl, tw, nt


def test_tokens_and_waits():
    rec = {"completion_tokens": 9, "dialogue": {"requests": [{"completion_tokens": 5}, {"completion_tokens": 7}],
                                                "reasoning": "Wait, no. wait... WAIT! waiting, await, wait"}}
    assert dl.tokens(rec) == 12 and dl.waits(rec) == 4
    assert dl.tokens({"completion_tokens": 9, "dialogue": {"requests": []}}) == 9
    assert dl.waits({"dialogue": {"reasoning": None}}) == 0


def test_deliberation_ratios_and_means():
    tool = [{"qid": 0, "condition": "right", "run": i, "letter": "A", "answer": "A"} for i in range(2)]
    tl = {"0|right|0": 100, "0|right|1": 300}
    tw = {"0|right|0": 1, "0|right|1": 4}
    rho, rbar, wbar = dl.deliberation(tool, tl, tw, {0: [100, 200, 300, 1000]})       # median 250
    assert rho == {"0|right|0": 0.4, "0|right|1": 1.2}
    assert rbar["0|right|0"] == rbar["0|right|1"] == pytest.approx(0.8) and wbar["0|right|1"] == 2.5


def test_vectorized_family_equals_python_policies():
    samples, tool, b0, tl, tw, nt = fake()
    tool = [r for r in tool if bs.key(r) != "0|wrong|3"]                   # unequal right and wrong runs
    cs = pf.counts(samples)
    n_adopt = bs.adopt_counts(tool, b0)
    _, rbar, _ = dl.deliberation(tool, tl, tw, nt)
    rbar = {k: (1.0 if int(k.split("|")[0]) % 2 == 0 else v) for k, v in rbar.items()}   # some exactly at a bar
    qids = sorted({r["qid"] for r in tool}, key=str)
    params = dl.grid(dl.THETAS)
    pq = dl.per_question(params, dl.features(cs, tool, n_adopt, rbar), tool, qids, chunk=1000)
    rnd = random.Random(5)
    at_one = [i for i, p in enumerate(params) if p[1] == 1.0]
    for i in rnd.sample(range(len(params)), 300) + rnd.sample(at_one, 200) + [0, len(params) - 1]:
        a, x, t1, t0, k = params[i]
        want = {}
        for r in tool:
            took = n_adopt[bs.key(r)] >= a and rbar[bs.key(r)] <= x
            ans, _ = bs.split(cs[r["qid"]], r["letter"], took, t1, t0, k)
            h = want.setdefault(r["qid"], [0, 0, 0, 0])
            c = 0 if r["condition"] == "right" else 2
            h[c] += ans is not None and ans == r["answer"]
            h[c + 1] += 1
        assert [list(pq[i, qids.index(q)]) for q in qids] == [want[q] for q in qids], params[i]


def test_infinite_bar_slice_is_split4():
    samples, tool, b0, tl, tw, nt = fake(seed=2)
    cs = pf.counts(samples)
    n_adopt = bs.adopt_counts(tool, b0)
    _, _, wbar = dl.deliberation(tool, tl, tw, nt)
    qids = sorted({r["qid"] for r in tool}, key=str)
    params = dl.grid(dl.OMEGAS)
    pq = dl.per_question(params, dl.features(cs, tool, n_adopt, wbar), tool, qids)
    inf = [i for i, p in enumerate(params) if p[1] == math.inf]
    s4 = ks.per_question(ks.hits("split4", ks.grids(10)["split4"], ks.features(cs, tool, n_adopt)), tool, qids)
    assert len(inf) == len(ks.grids(10)["split4"]) and (pq[inf] == s4).all()


def test_aurocs_cells():
    samples, tool, b0, tl, tw, nt = fake(seed=3)
    cs = pf.counts(samples)
    n_adopt = bs.adopt_counts(tool, b0)
    tl2 = {bs.key(r): (100 if r["condition"] == "right" else 900) for r in tool}       # right runs deliberate less
    rho, rbar, wbar = dl.deliberation(tool, tl2, tw, nt)
    a = dl.aurocs(tool, cs, n_adopt, rho, rbar, wbar)
    assert a["all"]["rho"] == 1.0 and a["all"]["rho_bar"] == 1.0 and a["all"]["right"] == a["all"]["wrong"] == 64
    assert a["count4"]["right"] == sum(n_adopt[bs.key(r)] == 4 for r in tool if r["condition"] == "right")


def test_outcome():
    assert dl.outcome(-2.0, -3.875) == "candidate"
    assert dl.outcome(-3.375, -3.875) == "gain" and dl.outcome(-3.4, -3.875) == "none"


def test_read_refuses_without_reproduction():
    samples, tool, b0, tl, tw, nt = fake(n_q=8, seed=4)
    with pytest.raises(SystemExit):
        dl.read(samples, tool, b0, REF, tl, tw, nt, {"split4": {"margins": [0.0], "median": 0.0}})


def test_grid_order():
    g = dl.grid((1.0, math.inf))
    assert len(g) == 4 * 2 * 11 ** 3 and g[0] == (1, 1.0, 1, 1, 1) and g[1] == (1, 1.0, 1, 1, 2)
    assert g[11 ** 3] == (1, math.inf, 1, 1, 1) and g[2 * 11 ** 3] == (2, 1.0, 1, 1, 1) and g[-1] == (4, math.inf, 11, 11, 11)


def test_aurocs_direction_and_count4_cell():
    tool = [{"qid": q, "condition": c, "run": i, "letter": ("A" if c == "right" else "B"), "answer": "A"}
            for q in range(2) for c in ("right", "wrong") for i in range(4)]
    cs = {0: pf.counts({0: ["A"] * 10})[0], 1: pf.counts({1: ["A"] * 10})[1]}
    n_adopt = {bs.key(r): (4 if r["qid"] == 0 else 3) for r in tool}
    v = {bs.key(r): (900.0 if r["condition"] == "right" else 100.0) for r in tool}     # right runs deliberate MORE
    a = dl.aurocs(tool, cs, n_adopt, v, v, v)
    assert a["all"]["rho"] == 0.0 and a["all"]["w_bar"] == 0.0
    assert a["count4"]["right"] == 4 and a["count4"]["wrong"] == 4 and a["never_sampled"]["wrong"] == 8
