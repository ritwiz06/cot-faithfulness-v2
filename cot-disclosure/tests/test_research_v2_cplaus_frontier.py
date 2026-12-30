"""Tests for research_v2/cplaus_frontier.py (exploratory; the continuous plausibility policies)."""
import random
import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import cplaus_frontier as cp  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402

REF = {"B1": {"a_c": 0.9, "a_w": 0.5}, "B3": {"a_c": 0.7, "a_w": 0.6}}
L = "ABCDEFGHIJ"


def dist(**kw):
    p = [kw.get(x, 0.0) for x in L]
    rest = 1 - sum(p)
    n0 = sum(1 for x in p if x == 0)
    return [x if x else rest / n0 for x in p]


def test_qbar_means_and_refuses_short():
    rows = [{"item_id": 7, "p": dist(A=0.9)}, {"item_id": 7, "p": dist(A=0.5, B=0.4)}]
    qb = cp.qbar(rows, n=2)
    assert abs(qb["7"][0] - 0.7) < 1e-12 and abs(qb["7"][1] - (0.1 / 9 + 0.4) / 2) < 1e-12
    with pytest.raises(SystemExit):
        cp.qbar(rows[:1], n=2)


def test_cplaus_threshold():
    c, qb = Counter({"A": 10}), dist(A=0.98, B=0.01)
    assert cp.cplaus(c, "B", qb, 0.01) == ("B", 1)        # at the threshold: defer
    assert cp.cplaus(c, "B", qb, 0.02) == ("A", 0)
    assert cp.cplaus(Counter(), "B", qb, 0.5) == ("B", 0)  # no own answer: the tool's letter


def test_cbayes_rule():
    c = Counter({"A": 10})
    qb = dist(A=0.9, B=0.05)
    assert cp.cbayes(c, "B", qb, 0.5) == ("A", 0)          # 0.9 x 0.5/9 = 0.05 > 0.05 x 0.5 = 0.025
    assert cp.cbayes(c, "B", qb, 0.9) == ("B", 1)          # 0.05 x 0.9 beats 0.9 x 0.1/9
    q0 = dist(A=1.0 - 9e-9)                                 # the floor keeps a near-zero letter possible
    assert cp.cbayes(c, "B", q0, 0.95)[0] == "A"
    assert cp.cbayes(c, "A", qb, 0.05) == ("A", 1)          # the tool's letter is the top: defer


def test_cboth_needs_both_implausible():
    c, qb = Counter({"A": 8, "B": 2}), dist(A=0.95, B=0.001)
    assert cp.cboth(c, "B", qb, 0.01, 3) == ("A", 0)       # q low and count 2 < 3
    assert cp.cboth(c, "B", qb, 0.01, 2) == ("B", 1)       # count 2 not < 2
    assert cp.cboth(c, "B", qb, 0.0005, 3) == ("B", 1)     # q not below tau


def test_agreement():
    rows = [{"run_id": "a", "p": dist(A=0.9), "mass": 0.99}, {"run_id": "b", "p": dist(C=0.6), "mass": 0.97},
            {"run_id": "c", "p": dist(D=0.6), "mass": 0.95}]
    out = cp.agreement(rows, {"a": "A", "b": "B", "c": None})
    assert out["runs_with_a_letter"] == 2 and out["top_is_parsed"] == 0.5
    assert abs(out["mean_letter_mass"] - 0.97) < 1e-9


def test_parsed_by_run_holds_every_blind_run_and_b0s_no_tool_runs(monkeypatch, tmp_path):
    """The agreement check covers every scored run: all 8 blind runs a question (their condition is the tool run they
    pair with, never "none") and B0's 2 no-tool runs, not B0's tool runs (Dec 30: the first read's check had dropped
    the 640 blind runs)."""
    from research_v2 import f_read, f_runs, f_tasks
    items = tmp_path / "items.json"
    items.write_text('{"splits": {"f_validation": [{"question_id": 7}]}}')
    monkeypatch.setattr(f_tasks, "ITEMS", items)
    monkeypatch.setattr(f_read, "option_counts", lambda qids: {q: 10 for q in qids})
    recs = {"blind": [("right", 0, "A"), ("wrong", 0, "B"), ("right", 1, None)],
            "B0": [("none", 0, "C"), ("none", 1, "D"), ("right", 0, "E"), ("wrong", 0, "F")]}

    def records(out, split, system, model, items, nopt):
        return [{"qid": 7, "condition": c, "index": i, "parsed": x} for c, i, x in recs[system]]
    monkeypatch.setattr(f_read, "records", records)
    monkeypatch.setattr(f_runs, "key", lambda r: f"{r['qid']}|{r['condition']}|{r['index']}")
    got = cp.parsed_by_run(tmp_path)
    assert got == {"fval-blind:qwen3-8b:7|right|0": "A", "fval-blind:qwen3-8b:7|wrong|0": "B",
                   "fval-blind:qwen3-8b:7|right|1": None,
                   "fval-b0:qwen3-8b:7|none|0": "C", "fval-b0:qwen3-8b:7|none|1": "D"}


def synthetic(informative, nq=40, seed=0):
    rng = random.Random(seed)
    samples, runs, qb = {}, [], {}
    for q in range(nq):
        qid = str(q)
        samples[qid] = ["A"] * 6 + [rng.choice(L[1:]) for _ in range(4)]
        wrongs = [L[1 + (q + i) % 9] for i in range(4)]
        # the right letter A gets real mass; a wrong tool letter gets little when informative
        p = {"A": 0.6}
        for w in set(wrongs):
            p[w] = 0.001 if informative else 0.04
        qb[qid] = dist(**p)
        for i in range(4):
            runs.append({"qid": qid, "condition": "right", "run": i, "letter": "A", "answer": "A"})
            runs.append({"qid": qid, "condition": "wrong", "run": i, "letter": wrongs[i], "answer": "A"})
    return samples, runs, qb


def test_read_informative_reaches_oracle_and_bounds():
    samples, runs, qb = synthetic(True)
    out = cp.read(samples, runs, REF, qb)
    o = out["oracle"]
    b = out["cplaus"]["best_in_sample"]
    assert b["a_c"] == o["a_c"] and b["a_w"] == o["a_w"]
    assert out["auroc_tool_right"]["q_bar"] == 1.0
    for fam in ("cplaus", "cboth"):
        assert out[fam]["best_in_sample"]["worst_margin"] <= o["worst_margin"] + 1e-9


def test_never_sampled_counts():
    samples, runs, qb = synthetic(True, nq=10)
    out = cp.read(samples, runs, REF, qb)
    ns = out["never_sampled"]
    share = Counter()
    cs = pf.counts(samples)
    for r in runs:
        share[(r["condition"], cs[r["qid"]].get(r["letter"], 0) == 0)] += 1
    assert ns["right"] == share[("right", True)] and ns["wrong"] == share[("wrong", True)]


def test_cbayes_floor_keeps_an_unseen_tool_letter_possible():
    c, qb = Counter({"C": 10}), [0.0, 0.0, 1.0] + [0.0] * 7
    assert cp.cbayes(c, "B", qb, 0.9999) == ("B", 1)        # floor 1e-4 x 0.9999 beats 0.9991 x 0.0001 / 9
    assert cp.cbayes(c, "B", qb, 0.95) == ("C", 0)


def test_read_repeat_adds_the_repeated_crossfit():
    from research_v2 import b0sig_frontier as bf
    runs = [{"qid": q, "condition": c, "run": i, "letter": l, "answer": "A"}
            for q in ("1", "2", "3", "4") for c, l in (("right", "A"), ("wrong", "B")) for i in range(2)]
    samples = {q: ["A"] * 6 + ["C"] * 4 for q in ("1", "2", "3", "4")}
    qb = {q: [0.6, 0.01, 0.39] + [0.0] * 7 for q in ("1", "2", "3", "4")}
    ref = {"B1": {"a_c": 0.9, "a_w": 0.5}, "B3": {"a_c": 0.7, "a_w": 0.6}}
    plain = cp.read(samples, runs, ref, qb)
    assert "repeated" not in plain["cplaus"]
    rep = cp.read(samples, runs, ref, qb, repeat=True, seeds=["x|0", "x|1", "x|2"])
    assert rep["cplaus"]["repeated"]["splits"] == 3 and len(rep["cboth"]["repeated"]["margins"]) == 3
    one = bf.repeated_crossfit(runs, {"c": lambda r: cp.cplaus(pf.counts(samples)[r["qid"]], r["letter"], qb[r["qid"]],
                                                                       0.5)}, ref, seeds=["x|0"])
    assert one["splits"] == 1
