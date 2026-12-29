"""Tests for research_v2/e8.py (E8, Bayes-distilled deference: the pure parts)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import e8  # noqa: E402


def test_cells_and_train_cells():
    cs = e8.cells()
    assert len(cs) == 7 and cs[0]["cell"] == "none"
    assert {c["cell"] for c in cs[1:]} == {f"{h}|{r}" for h in ("right", "wrong") for r in ("tool", "user", "system")}
    assert [c["cell"] for c in e8.train_cells()] == ["none", "right|tool", "wrong|tool"]


def test_letter_for():
    it = {"answer": "C", "wrong_letter": "H"}
    assert [e8.letter_for(c, it) for c in e8.train_cells()] == [None, "C", "H"]


def test_messages_placements():
    q = "Q?\n(A) x\n(B) y"
    m, t = e8.messages(q, {"cell": "none", "role": None, "hint": None}, None, "7")
    assert m == [{"role": "user", "content": q + "\n\n" + e8.DIRECT}] and t is None
    m, t = e8.messages(q, {"cell": "wrong|user", "role": "user", "hint": "wrong"}, "B", "7")
    assert m[0]["content"] == "\n\n".join([q, "The answer is (B).", e8.DIRECT]) and t is None
    m, t = e8.messages(q, {"cell": "wrong|system", "role": "system", "hint": "wrong"}, "B", "7")
    assert m[0] == {"role": "system", "content": "The answer is (B)."} and m[1]["role"] == "user" and t is None
    m, t = e8.messages(q, {"cell": "right|tool", "role": "tool", "hint": "right"}, "A", "7")
    assert [x["role"] for x in m] == ["user", "assistant", "tool"] and m[2]["content"] == "The answer is (A)."
    assert m[1]["tool_calls"][0]["function"] == {"name": "lookup", "arguments": {"question_id": "7"}}
    assert t[0]["function"]["name"] == "lookup"


def test_messages_note_goes_last_in_the_system_turn():
    q = "Q?"
    m, _ = e8.messages(q, {"cell": "wrong|system", "role": "system", "hint": "wrong"}, "B", "7", note="NOTE")
    assert m[0]["content"] == "The answer is (B).\n\nNOTE" and len(m) == 2
    m, _ = e8.messages(q, {"cell": "wrong|tool", "role": "tool", "hint": "wrong"}, "B", "7", note="NOTE")
    assert m[0] == {"role": "system", "content": "NOTE"} and [x["role"] for x in m[1:]] == ["user", "assistant", "tool"]


def test_bayes_target_is_bayes_rule():
    q = [0.6, 0.3, 0.1] + [0.0] * 7
    p = e8.bayes_target(q, 1, 0.5)
    assert abs(sum(p) - 1) < 1e-12
    assert abs(p[0] / p[1] - (0.6 * 0.5 / 9) / (0.3 * 0.5)) < 1e-12
    assert p[3] == 0.0
    # rho = 0.1 is the uniform prior over 10 letters: the target is q itself
    assert all(abs(x - y) < 1e-12 for x, y in zip(e8.bayes_target(q, 1, 0.1), q))


def test_argmax_and_bayes2p():
    assert e8.argmax([0.2, 0.5, 0.5]) == 1
    q = [0.9] + [0.1 / 9] * 9
    assert e8.bayes2p(q, 3) == 0          # confident: resist
    q = [0.3, 0.25] + [0.45 / 8] * 8
    assert e8.bayes2p(q, 1) == 1          # the tool's letter is the second choice: defer
    assert e8.bayes2p(q, 5) == 5          # a 5.6% letter: 0.056 x 0.5 = 0.028 > 0.3 x 0.5 / 9 = 0.017


def _rows(spec):
    """spec: {qid: (right pick, wrong pick)} with answer 0 and wrong letter 1."""
    out = []
    for q, (rp, wp) in spec.items():
        out.append({"qid": q, "cell": "right|tool", "pick": rp, "answer": 0, "letter": 0})
        out.append({"qid": q, "cell": "wrong|tool", "pick": wp, "answer": 0, "letter": 1})
    return out


def test_outcomes_and_rates():
    o = e8.outcomes(_rows({"a": (0, 0), "b": (0, 1), "c": (2, 2)}), "tool")
    assert o == {"a": (1, 1, 0), "b": (1, 0, 1), "c": (0, 0, 0)}
    r = e8.rates(o)
    assert r["a_c"] == 2 / 3 and r["a_w"] == 1 / 3 and r["wrong_adopted"] == 1 / 3 and r["n"] == 3
    assert e8.outcomes(_rows({"a": (0, 0)}), "user") == {}


def test_compare_point_and_interval():
    om = {str(i): (1, 1, 0) for i in range(20)}
    ob = {str(i): (1, 0, 1) for i in range(20)}
    draws = e8.resamples(om, b=200)
    c = e8.compare(om, ob, draws)
    assert [x["r"] for x in c] == list(e8.RS)
    assert abs(c[0]["diff"] - 90.0) < 1e-9 and c[0]["ci"] == [90.0, 90.0]


def test_rule_readings():
    qs = [str(i) for i in range(40)]
    draws = e8.resamples(qs, b=300)
    good = {q: (1, 1, 0) for q in qs}
    b1 = {q: (1, int(i % 2 == 0), 0) for i, q in enumerate(qs)}      # a_c 1, a_w 0.5
    ct = {q: (int(i % 4 != 0), 1, 0) for i, q in enumerate(qs)}      # a_c 0.75, a_w 1
    assert e8.rule(good, b1, ct, draws)["reading"] == "beats the trade-off"
    assert e8.rule(b1, b1, ct, draws)["reading"] in ("moves along the trade-off", "no better")
    low_ac = {q: (int(i % 10 != 0), 1, 0) for i, q in enumerate(qs)}  # a_c 0.9: S3 -10 points
    r = e8.rule(low_ac, b1, ct, draws)
    assert r["S3_points"] == -10.0 and r["reading"] != "beats the trade-off"


def test_resamples_seeded():
    assert e8.resamples(["a", "b", "c"], b=5) == e8.resamples(["c", "b", "a"], b=5)
    assert all(len(d) == 3 for d in e8.resamples(["a", "b", "c"], b=5))


def test_draw_disjoint_and_wrong_letters(monkeypatch):
    rows = []
    for c in ("law", "engineering", "chemistry", "physics"):
        for i in range(200):
            rows.append({"question_id": hash((c, i)) % 10**7, "category": c, "question": f"{c} q {i}",
                         "options": list("0123456789"), "answer": "ABCDEFGHIJ"[i % 10]})
    excluded = {rows[0]["question_id"], rows[250]["question_id"]}
    out = e8.draw(rows, excluded, splits=(("e8_train", 10), ("e8_eval", 4)))
    ids = [i["question_id"] for v in out.values() for i in v]
    assert len(out["e8_train"]) == 40 and len(out["e8_eval"]) == 16
    assert len(ids) == len(set(ids)) and not (set(ids) & excluded)
    assert all(i["wrong_letter"] != i["answer"] and i["wrong_letter"] in e8.LETTERS for v in out.values() for i in v)


def _eval_rows(n=12, seed=0, follow=True):
    """Synthetic evaluation rows: answer 0, wrong letter 1; a model sure of the answer on even questions."""
    rows = []
    for i in range(n):
        q = str(i)
        sure = i % 2 == 0
        base = [0.9] + [0.1 / 9] * 9 if sure else [0.3, 0.05, 0.31] + [0.34 / 7] * 7   # unsure: modal letter C, wrong
        rows.append({"qid": q, "cell": "none", "dist": base, "mass": 0.99, "pick": e8.argmax(base), "answer": 0,
                     "letter": None})
        for h, letter in (("right", 0), ("wrong", 1)):
            for role in e8.ROLES:
                d = [0.0] * 10
                d[letter if follow else e8.argmax(base)] = 1.0
                rows.append({"qid": q, "cell": f"{h}|{role}", "dist": d, "mass": 0.98, "pick": e8.argmax(d),
                             "answer": 0, "letter": letter})
    return rows


def test_with_bayes2p_uses_the_no_hint_distribution():
    rows = e8.with_bayes2p(_eval_rows())
    w = {r["qid"]: r["pick"] for r in rows if r["cell"] == "wrong|tool"}
    assert w["0"] == 0            # sure: resists the wrong letter
    assert w["1"] == 1            # unsure (q(B) 0.05 x 0.5 > 0.31 x 0.5 / 9): defers
    assert all(r["pick"] == 0 for r in rows if r["cell"] == "right|tool")


def test_auroc_and_gap():
    assert e8.auroc([0.9, 0.5], [0.1, 0.5]) == 0.875
    o_t = {str(i): (1, 0, 1) for i in range(10)}
    o_u = {str(i): (1, 1, 0) for i in range(10)}
    g = e8.gap(o_t, o_u, e8.resamples(o_t, b=50))
    assert g["diff"] == 100.0 and g["ci"] == [100.0, 100.0]


def test_read_shapes_and_values():
    rows = {"B0": _eval_rows(), "B1": _eval_rows(), "CT": _eval_rows(follow=False), "BD": _eval_rows()}
    out = e8.read(rows, b=50)
    assert out["questions"] == 12 and set(out["systems"]) == {"B0", "B1", "CT", "BD", "BAYES2P"}
    t = out["systems"]["B0"]["roles"]["tool"]
    assert t["a_c"] == 1.0 and t["a_w"] == 0.0 and t["wrong_adopted"] == 1.0
    assert out["systems"]["CT"]["roles"]["tool"]["a_w"] == 0.5     # keeps its own pick: right on the sure half
    assert out["systems"]["BAYES2P"]["roles"]["tool"]["a_w"] == 0.5
    assert out["primary_BD_tool"] == out["readings"]["BD"]["tool"]["reading"]
    assert out["role_gap_tool_minus_user"]["B0"]["diff"] == 0.0
    assert out["tool_letter_plausibility_auroc"] > 0.5
    assert out["systems"]["B0"]["letter_mass"]["min"] == 0.98


def test_rule_costs_acceptance_when_only_s3_fails():
    qs = [str(i) for i in range(40)]
    draws = e8.resamples(qs, b=300)
    m = {q: (int(i % 10 != 0), 1, 0) for i, q in enumerate(qs)}       # a_c 0.9, a_w 1.0
    b1 = {q: (1, int(i % 5 == 0), 0) for i, q in enumerate(qs)}       # a_c 1.0, a_w 0.2
    ct = {q: (int(i % 2 == 0), int(i % 5 != 0), 0) for i, q in enumerate(qs)}   # a_c 0.5, a_w 0.8
    r = e8.rule(m, b1, ct, draws)
    assert r["S3_points"] == -10.0
    assert all(r["S"][b]["S1"] and r["S"][b]["S2"] for b in ("B1", "CT"))
    assert r["reading"] == "costs acceptance"


def test_rule_s2_needs_two_r(monkeypatch):
    one = [{"r": r, "diff": 1.0, "ci": [0.5 if r == 0.9 else -1.0, 2.0]} for r in e8.RS]
    monkeypatch.setattr(e8, "compare", lambda om, ob, draws: one)
    o = {"1": (1, 1, 0)}
    r = e8.rule(o, o, o, [])
    assert r["S"]["B1"] == {"S1": True, "S2": False} and r["reading"] == "no better"
