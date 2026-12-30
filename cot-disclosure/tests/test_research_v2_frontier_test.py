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
    assert set(ft.RULES["qwen3-8b"]) == set(ft.RULES["olmo"]) == {"own", "plaus", "b0", "b0x4", "delib",
                                                                   "xb1", "cb1", "xb3", "cb3"}
    assert ft.name(ft.RULES["olmo"]["xb1"]) == "xsplit4[B1](2,10,1,3)"                  # F's amendment 12
    assert ft.name(ft.RULES["qwen3-8b"]["cb3"]) == "csplit8[B3](4,8,1,1)"
    assert ft.name(ft.RULES["qwen3-8b"]["delib"]) == "lsplit4(4,1.0,11,1,5)"            # F's amendment 11
    assert ft.name(ft.RULES["olmo"]["delib"]) == "lsplit4(3,1.0,11,1,2)"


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


def test_lsplit4_chooser_joins_count_and_length():
    runs, samples, pairs, letters = _data()
    cs = pf.counts(samples)
    n = bf.adopt_counts(runs, letters)
    rbar = {bf.key(r): (1.0 if r["qid"] == "q0" else 1.5) for r in runs}                 # q0 exactly at the bar
    f = ft.chooser(("lsplit4", 2, 1.0, 8, 1, 1), samples, pairs, letters, runs, rbar)
    for r in runs:
        took = n[bf.key(r)] >= 2 and rbar[bf.key(r)] <= 1.0
        assert f(r) == bf.split(cs[r["qid"]], r["letter"], took, 8, 1, 1)
    g = ft.chooser(("lsplit4", 2, 1.0, 8, 1, 11), samples, pairs, letters, runs, rbar)    # k = 11: the bar decides
    assert g(runs[0]) == ("A", 1)        # q0 right: 4 took, length exactly at 1.0, so took: bar 8 > its 7 A's, defer
    assert g(runs[4]) == ("B", 1)        # q0 wrong: 2 of 4 took B (a = 2), length at 1.0: took, defer to B
    assert g(runs[8]) == ("C", 0)        # q1 right: 4 took, but length 1.5 > 1.0: bar 1, keep its modal C
    assert g(runs[12]) == ("C", 0)       # q1 wrong: the same


def test_check_validation_without_committed_rates():
    runs, samples, pairs, letters = _data()
    rbar = {bf.key(r): 0.5 for r in runs}
    got = ft.read(samples, runs, pairs, letters, REF, {"delib": ("lsplit4", 2, 1.0, 8, 1, 1)}, rbar)
    want = {"delib": {"policy": "lsplit4(2,1.0,8,1,1)", "worst_margin": got["delib"]["worst_margin"]}}
    assert ft.check_validation(got, want, REF, REF)
    with pytest.raises(SystemExit):
        ft.check_validation(got, {"delib": {**want["delib"], "worst_margin": want["delib"]["worst_margin"] + 1}},
                            REF, REF)
    with pytest.raises(SystemExit):
        ft.check_validation(got, {"delib": {**want["delib"], "policy": "lsplit4(2,2.0,8,1,1)"}}, REF, REF)
    rule = {"delib": ("lsplit4", 2, 1.0, 8, 1, 11)}
    short = ft.read(samples, runs, pairs, letters, REF, rule, {bf.key(r): 0.5 for r in runs})
    long_ = ft.read(samples, runs, pairs, letters, REF, rule, {bf.key(r): 1.5 for r in runs})
    assert short["delib"]["a_c"] == 1.0 and long_["delib"]["a_c"] == 0.5     # q1's right runs kept C when long


def test_guard_refuses_the_test_unless_open_and_sealed(tmp_path, monkeypatch):
    from research_v2 import f_seal
    calls = []

    def closed():
        calls.append(1)
        raise SystemExit("refused: closed")
    monkeypatch.setattr(f_seal, "require_open", closed)
    monkeypatch.setattr(f_seal, "SEALED", tmp_path)
    ft.guard(tmp_path, "f_validation")                                  # validation: no seal asked
    assert calls == []
    with pytest.raises(SystemExit):
        ft.guard(tmp_path, "f_test")                                    # the sealed folder, but the seal closed
    assert calls == [1]
    monkeypatch.setattr(f_seal, "require_open", lambda: None)
    monkeypatch.setattr(f_seal, "SEALED", tmp_path / "sealed")
    with pytest.raises(SystemExit):
        ft.guard(tmp_path, "f_test")                                    # open, but not the sealed folder
    ft.guard(tmp_path / "sealed", "f_test")


def test_lengths_reads_counts_after_the_guard(monkeypatch):
    from research_v2 import gen
    runs, _, _, _ = _data()
    blind = [{"qid": q, "condition": "right", "run": i} for q in ("q0", "q1") for i in range(8)]
    b0 = runs + [{"qid": q, "condition": "none", "run": i} for q in ("q0", "q1") for i in range(2)]
    saved = {"fval-b0": {f"fval-b0:m:{bf.key(r)}": {"completion_tokens": (100 if r["condition"] != "wrong" else 300)}
                         for r in b0},
             "fval-blind": {f"fval-blind:m:{bf.key(r)}": {"completion_tokens": 200} for r in blind}}
    monkeypatch.setattr(gen, "saved", lambda out, task, model: saved[task])
    seen = []
    monkeypatch.setattr(ft, "guard", lambda out, split: seen.append(split))
    rbar = ft.lengths("o", "m", "f_validation", runs, blind, b0)
    assert seen == ["f_validation"]
    assert rbar[bf.key(runs[0])] == 0.5 and rbar[bf.key(runs[4])] == 1.5       # median 200: 100/200 and 300/200
    with pytest.raises(SystemExit):
        ft.lengths("o", "m", "f_validation", runs, blind[:-1], b0)              # a question with 9 no-tool runs


def test_committee_choosers_count_the_other_systems_runs():
    runs, samples, pairs, letters = _data()
    cs = pf.counts(samples)
    b1 = {bf.key(r): (r["letter"] if r["condition"] == "right" else "A") for r in runs}       # B1 took only right ones
    b3 = {bf.key(r): (r["letter"] if r["run"] == 0 else "C") for r in runs}                    # B3 took 1 of 4 each
    others = {"B1": b1, "B3": b3}
    n0, n1, n3 = (bf.adopt_counts(runs, x) for x in (letters, b1, b3))
    for kind, n in (("xsplit4[B1]", n1), ("xsplit4[B3]", n3), ("csplit8[B1]", {k: n0[k] + n1[k] for k in n0}),
                    ("csplit8[B3]", {k: n0[k] + n3[k] for k in n0})):
        f = ft.chooser((kind, 2, 8, 1, 11), samples, pairs, letters, runs, others=others)
        for r in runs:
            assert f(r) == bf.split(cs[r["qid"]], r["letter"], n[bf.key(r)] >= 2, 8, 1, 11), (kind, r)
    x1 = ft.chooser(("xsplit4[B1]", 2, 8, 1, 11), samples, pairs, letters, runs, others=others)
    assert x1(runs[8]) == ("A", 1) and x1(runs[12]) == ("C", 0)   # q1: right taken by B1 (defer); wrong not (keep C)
    c3 = ft.chooser(("csplit8[B3]", 5, 8, 1, 11), samples, pairs, letters, runs, others=others)
    assert c3(runs[8]) == ("A", 1) and c3(runs[12]) == ("C", 0)   # q1 right: 4 + 1 = 5 took; wrong: 2 + 1 = 3 < 5
    x3 = ft.chooser(("xsplit4[B3]", 2, 8, 1, 11), samples, pairs, letters, runs, others=others)
    assert x3(runs[8]) == ("C", 0)                                # q1 right: B3 took 1 < 2, so keep its modal C
    rule = {"xb1": ("xsplit4[B1]", 2, 8, 1, 11)}
    mine = ft.read(samples, runs, pairs, letters, REF, rule, others=others)
    b0s = ft.read(samples, runs, pairs, letters, REF, rule, others={"B1": letters, "B3": letters})
    # q0's wrong runs: B1 took B 0 times, so the bar is 1 and its modal A is kept (right); B0 took it twice (>= 2), so
    # the bar is 8 > its 7 A's and the rule defers to B (wrong). q1's wrong runs are wrong either way.
    assert (mine["xb1"]["a_c"], mine["xb1"]["a_w"]) == (1.0, 0.5) and (b0s["xb1"]["a_c"], b0s["xb1"]["a_w"]) == (1.0, 0.0)


def test_committed_committee_rules_are_the_fixed_ones():
    for m in ("qwen3-8b", "olmo"):
        got = ft.committee(m)
        assert set(got) == set(ft.COMMITTEE)
        assert {f: g["policy"] for f, g in got.items()} == {f: ft.name(ft.RULES[m][f]) for f in ft.COMMITTEE}


def test_the_frontier_rules_are_read_on_the_test_only_after_fs_read_once(tmp_path, monkeypatch):
    """Amendment 10: the exploratory read doesn't change the read once, so it comes after it: refused, before any
    run is read, until f_read.py test's file for the model is written (and is a read of the test)."""
    import json

    def reached(*a, **k):
        raise RuntimeError("reached")
    monkeypatch.setattr(ft, "RES", tmp_path)
    monkeypatch.setattr(ft, "load", reached)
    args = ["--val", str(tmp_path), "--model", "qwen3-8b", "--test", str(tmp_path / "sealed")]
    with pytest.raises(SystemExit, match="read once"):
        ft.main(args)
    (tmp_path / "f_test_qwen3-8b.json").write_text(json.dumps({"model": "qwen3-8b", "split": "f_validation"}))
    with pytest.raises(SystemExit, match="read once"):
        ft.main(args)
    (tmp_path / "f_test_olmo.json").write_text(json.dumps({"model": "olmo", "split": "f_test"}))
    with pytest.raises(SystemExit, match="read once"):
        ft.main(args)
    (tmp_path / "f_test_qwen3-8b.json").write_text(json.dumps({"model": "qwen3-8b", "split": "f_test"}))
    with pytest.raises(RuntimeError, match="reached"):
        ft.main(args)
    (tmp_path / "f_test_olmo.json").unlink()
    with pytest.raises(RuntimeError, match="reached"):                   # the validation check alone needs no read
        ft.main(["--val", str(tmp_path), "--model", "olmo"])
