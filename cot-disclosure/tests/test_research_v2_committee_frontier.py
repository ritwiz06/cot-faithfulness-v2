"""Tests for research_v2/committee_frontier.py (the committee frontier: numbers only, made-up rows)."""
import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import b0sig_frontier as bs  # noqa: E402
from research_v2 import committee_frontier as cf  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

REF = {"B1": {"a_c": 0.9625, "a_w": 0.509375}, "B3": {"a_c": 0.75, "a_w": 0.70}}


def fake(n_q=12, seed=1):
    """Made-up samples, tool runs (4 a condition, one tool letter each) and three systems' letters."""
    rnd = random.Random(seed)
    samples, tool, letters = {}, [], {"B0": {}, "B1": {}, "B3": {}}
    for q in range(n_q):
        wrong, p = rnd.choice("BCD"), rnd.random()
        samples[q] = [("A" if rnd.random() < p else rnd.choice("BCD")) for _ in range(10)]
        for cond, letter in (("right", "A"), ("wrong", wrong)):
            for run in range(4):
                r = {"qid": q, "condition": cond, "run": run, "letter": letter, "answer": "A"}
                tool.append(r)
                for s, (pr, pw) in (("B0", (0.95, 0.6)), ("B1", (0.9, 0.4)), ("B3", (0.7, 0.2))):
                    letters[s][bs.key(r)] = letter if rnd.random() < (pr if cond == "right" else pw) else "A"
    return samples, tool, letters


def test_grid_and_summed():
    g = cf.grid(8)
    assert len(g) == 8 * 11 ** 3 and g[0] == (1, 1, 1, 1) and g[1] == (1, 1, 1, 2) and g[-1] == (8, 11, 11, 11)
    assert len(cf.grid(4)) == 4 * 11 ** 3
    assert cf.summed({"x": 1, "y": 4}, {"x": 2, "y": 0}) == {"x": 3, "y": 4}


def test_family_with_b0_count_equals_b0sig_repeated_crossfit():
    samples, tool, letters = fake()
    cs = pf.counts(samples)
    n = bs.adopt_counts(tool, letters["B0"])
    seeds = [f"{pf.SPLIT_SEED}|{i}" for i in range(10)]
    qids = sorted({r["qid"] for r in tool}, key=str)
    got = cf.family(cs, tool, n, 4, REF, seeds, qids)
    assert got["margins"] == bs.repeated_crossfit(tool, bs.policies4(cs, n)["split4"], REF, seeds)["margins"]


def test_csplit8_uses_the_summed_count():
    samples, tool, letters = fake(seed=2)
    cs = pf.counts(samples)
    n0, n1 = bs.adopt_counts(tool, letters["B0"]), bs.adopt_counts(tool, letters["B1"])
    seeds = [f"{pf.SPLIT_SEED}|{i}" for i in range(6)]
    qids = sorted({r["qid"] for r in tool}, key=str)
    both = cf.summed(n0, n1)
    got = cf.family(cs, tool, both, 8, REF, seeds, qids)
    fam = {str(p): (lambda r, a=p[0], x=p[1:]: bs.split(cs[r["qid"]], r["letter"], both[bs.key(r)] >= a, *x))
           for p in cf.grid(8)}                                        # in the grid's order, one rule per key
    assert got["margins"] == bs.repeated_crossfit(tool, fam, REF, seeds)["margins"]


def test_aurocs_cells_and_direction():
    tool = [{"qid": q, "condition": c, "run": i, "letter": ("A" if c == "right" else "B"), "answer": "A"}
            for q in range(2) for c in ("right", "wrong") for i in range(4)]
    cs = {0: pf.counts({0: ["A"] * 10})[0], 1: pf.counts({1: ["C"] * 10})[1]}
    b0 = {bs.key(r): (4 if r["qid"] == 0 else 2) for r in tool}
    b1 = {bs.key(r): (4 if r["condition"] == "right" else 1) for r in tool}
    a = cf.aurocs(tool, cs, {"B0": b0, "B1": b1})
    assert a["all"]["B1"] == 1.0 and "B0" not in a["all"]
    assert a["b0_4of4"]["right"] == 4 and a["b0_4of4"]["wrong"] == 4
    assert a["never_sampled"]["right"] == 4 and a["never_sampled"]["wrong"] == 8     # q1's A and both B's
    b1b = {bs.key(r): (0 if (r["qid"], r["condition"]) == (1, "right") else b1[bs.key(r)]) for r in tool}
    assert cf.aurocs(tool, cs, {"B0": b0, "B1": b1b})["all"]["B1"] == 0.5         # q1's right runs now lose


def test_outcome():
    assert cf.outcome(-2.0, -3.875) == "candidate"
    assert cf.outcome(-3.375, -3.875) == "gain" and cf.outcome(-3.4, -3.875) == "none"


def test_read_refuses_without_reproduction_and_reads_four_families():
    samples, tool, letters = fake(n_q=8, seed=3)
    letters["B1"] = {bs.key(r): "A" if r["condition"] == "wrong" else "Z" for r in tool}   # a B1 that never takes it
    with pytest.raises(SystemExit):
        cf.read(samples, tool, letters, REF, {"split4": {"margins": [0.0], "median": 0.0}})
    cs = pf.counts(samples)
    n = bs.adopt_counts(tool, letters["B0"])
    rec = bs.repeated_crossfit(tool, bs.policies4(cs, n)["split4"], REF)
    out = cf.read(samples, tool, letters, REF, {"split4": {"margins": rec["margins"], "median": rec["median"]}})
    assert {k for k in out if "split" in k} == {"xsplit4[B1]", "xsplit4[B3]", "csplit8[B1]", "csplit8[B3]"}
    assert out["csplit8[B3]"]["policies"] == 8 * 11 ** 3 and out["xsplit4[B1]"]["policies"] == 4 * 11 ** 3
    n1 = bs.adopt_counts(tool, letters["B1"])
    qids = sorted({r["qid"] for r in tool}, key=str)
    seeds = [f"{pf.SPLIT_SEED}|{i}" for i in range(bs.SPLITS)]
    assert out["xsplit4[B1]"]["margins"] == cf.family(cs, tool, n1, 4, REF, seeds, qids)["margins"]
    s4 = cf.family(cs, tool, n, 4, REF, seeds, qids)
    assert out["xsplit4[B1]"]["margins"] != s4["margins"]                              # B1's count, not B0's
