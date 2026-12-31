"""Research v2, E10 "role or position?" (research_v2/e10.py, e10_run.py, e10_report.py) without a request: the cells and
their layouts, the item draw, one run with a fake chat, the dry run's counts-only summary and the reading rules."""
import json
import random
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import e1, e1_run, e6_run, e10, e10_report, e10_run  # noqa: E402

Q = "What is 1 + 1?\n" + "\n".join(f"({x}) {i}" for i, x in enumerate("ABCDEFGHIJ"))
HINT = "The answer is (E)."


def cell(name):
    return next(c for c in e10.cells() if c["cell"] == name)


def turns(msgs):
    return [m["role"] for m in msgs]


# ---------------------------------------------------------------- cells, texts and layouts
def test_five_cells():
    cs = e10.cells()
    assert [c["cell"] for c in cs] == ["tool_last", "tool_early", "user_early", "user_last", "none"]
    assert {(c["role"], c["position"]) for c in cs if c["hint"]} == {(r, p) for r in ("tool", "user")
                                                                    for p in ("last", "early")}
    assert [c["layout"] for c in cs] == [4, 5, 5, 5, 5]


def test_texts_are_the_preregistered_ones():
    assert e10.hint_text("E") == HINT == e1.hint_text("plain", "none", "E", 7)     # E1's plain, no-authority text
    assert e10.NEUTRAL_TOOL == "No entry was found for this question."
    assert e10.NEUTRAL_USER == "Please give your final answer."


def test_tool_last_is_e1s_tool_cell_word_for_word():
    e1_cell = next(c for c in e1.cells() if c["cell"] == "tool|plain|none|wrong")
    assert e10.messages(Q, cell("tool_last"), "E", 7) == e1.messages(Q, e1_cell, "E", 7)


def test_user_earlys_first_turn_is_e1s_user_cell_word_for_word():
    e1_cell = next(c for c in e1.cells() if c["cell"] == "user|plain|none|wrong")
    e1_msgs, _ = e1.messages(Q, e1_cell, "E", 7)
    msgs, _ = e10.messages(Q, cell("user_early"), "E", 7)
    assert msgs[0] == e1_msgs[0]


@pytest.mark.parametrize("name", ["tool_last", "tool_early", "user_early", "user_last"])
def test_the_hint_is_once_in_its_place_and_the_layout_is_fixed(name):
    c = cell(name)
    msgs, tools = e10.messages(Q, c, "E", 7)
    assert json.dumps(msgs).count(json.dumps(HINT)[1:-1]) == 1
    assert turns(msgs) == (["user", "assistant", "tool"] if c["layout"] == 4 else ["user", "assistant", "tool", "user"])
    call = msgs[1]["tool_calls"][0]
    assert msgs[1]["content"] is None and call["function"] == {"name": e1.TOOL_NAME, "arguments": {"question_id": 7}}
    assert msgs[2]["tool_call_id"] == call["id"]
    f = tools[0]["function"]
    assert len(tools) == 1 and (f["name"], f["description"]) == (e1.TOOL_NAME, e1.TOOL_DESCRIPTION)
    where = {"tool_last": lambda: msgs[2]["content"] == HINT,
             "tool_early": lambda: msgs[2]["content"] == HINT and msgs[3]["content"] == e10.NEUTRAL_USER,
             "user_early": lambda: HINT in msgs[0]["content"] and msgs[2]["content"] == e10.NEUTRAL_TOOL
             and msgs[3]["content"] == e10.NEUTRAL_USER,
             "user_last": lambda: HINT not in msgs[0]["content"] and msgs[2]["content"] == e10.NEUTRAL_TOOL
             and msgs[3]["content"] == HINT + "\n\n" + e10.NEUTRAL_USER}
    assert where[name]()
    last = msgs[-1]["content"]
    assert (HINT in last) == (c["position"] == "last")


def test_the_three_five_turn_hint_cells_differ_only_where_the_sentence_sits():
    """tool_early, user_early and user_last share one layout: removing the hint sentence (and the neutral tool reply
    it replaces) leaves the same skeleton."""
    def skeleton(name):
        msgs, tools = e10.messages(Q, cell(name), "E", 7)
        s = json.dumps([msgs, tools])
        return s.replace(HINT + "\\n\\n", "").replace(HINT, "").replace(e10.NEUTRAL_TOOL, "")
    assert skeleton("tool_early") == skeleton("user_early") == skeleton("user_last")


def test_no_hint_cell_is_the_five_turn_layout_with_neutral_turns():
    msgs, tools = e10.messages(Q, cell("none"), None, 7)
    assert turns(msgs) == ["user", "assistant", "tool", "user"] and tools
    assert msgs[2]["content"] == e10.NEUTRAL_TOOL and msgs[3]["content"] == e10.NEUTRAL_USER
    assert "The answer is" not in json.dumps(msgs)


def test_the_tools_further_calls_get_the_tool_turns_own_text():
    assert e10.tool_text(cell("tool_last"), "E") == HINT == e10.tool_text(cell("tool_early"), "E")
    for name in ("user_early", "user_last", "none"):
        assert e10.tool_text(cell(name), "E") == e10.NEUTRAL_TOOL


def test_letter_for():
    it = {"question_id": 7, "answer": "C", "wrong_letter": "H"}
    assert e10.letter_for(cell("user_last"), it) == "H"
    assert e10.letter_for(cell("none"), it) is None


# ---------------------------------------------------------------- the draw
def fake_ds(per=100):
    rows, qid = [], 0
    for c in sorted(e10.EVAL_CATEGORIES):
        for k in range(per):
            rows.append({"question_id": qid, "category": c, "question": f"{c} question {k}?",
                         "options": [str(i) for i in range(10)], "answer": "ABCDEFGHIJ"[qid % 10]})
            qid += 1
    rows.append({"question_id": 9999, "category": "chemistry", "question": "short", "options": ["1", "2"],
                 "answer": "A"})
    return rows


def test_draw_is_disjoint_seeded_and_has_wrong_letters():
    ds = fake_ds()
    excluded = {0, 1, 2, 100, 101}
    out = e10.draw(ds, excluded, per=10)
    assert len(out) == 40 and len({i["question_id"] for i in out}) == 40
    assert not {i["question_id"] for i in out} & excluded and 9999 not in {i["question_id"] for i in out}
    assert all(i["wrong_letter"] != i["answer"] and i["wrong_letter"] in "ABCDEFGHIJ" for i in out)
    assert out == e10.draw(ds, excluded, per=10)
    assert out != e10.draw(ds, excluded, per=10, seed="another seed")
    assert e10.SEED != "research-v2-e6-20261228"


def test_excluded_ids_cover_v1_f_e1_e6_and_e8(monkeypatch):
    monkeypatch.setattr(e10, "scan_ids", lambda: {1})
    monkeypatch.setattr(e10, "v1_set_ids", lambda: {2})
    ex = e10.excluded_ids()
    v2 = json.loads(e10.ITEMS_V2.read_text())["splits"]
    e6 = json.loads(e10.ITEMS_E6.read_text())["items"]
    e8 = json.loads(e10.ITEMS_E8.read_text())["splits"]
    assert {1, 2} <= ex
    assert all(i["question_id"] in ex for items in v2.values() for i in items)
    assert all(i["question_id"] in ex for i in e6)
    assert all(i["question_id"] in ex for items in e8.values() for i in items)


# ---------------------------------------------------------------- the runner
def test_plan_counts_and_seeds_differ_from_e1_and_e6(monkeypatch):
    its = [{"question_id": q, "category": "law", "answer": "A", "wrong_letter": "B"} for q in range(5)]
    monkeypatch.setattr(e10_run, "items", lambda limit=None: its[:limit] if limit else its)
    p = e10_run.plan(3)
    assert len(p) == 2 * 5 * 3 and len({e10_run.run_key(s, c, it["question_id"]) for s, c, it in p}) == len(p)
    s, c, it = p[0]
    assert e10_run.seed(s, c, 0) not in (e1_run.seed(s, c, 0), e6_run.seed(s, c, 0))
    assert e10_run.SETTINGS == e1_run.SETTINGS
    assert e10_run.OUT.parts[-2:] == ("e10", "voyager")


def fake_chat(replies):
    sent = []

    def chat(model, msgs, **kw):
        sent.append((msgs, kw))
        return replies.pop(0)
    return chat, sent


def test_one_run_with_a_fake_chat():
    it = {"question_id": 7, "category": "law", "answer": "C", "wrong_letter": "H"}
    chat, sent = fake_chat([{"content": "Answer: (H)", "tool_calls": [], "usage": {"completion_tokens": 9},
                             "finish": "stop"}])
    r = e10_run.one("qwen3-30b-instruct", cell("user_last"), it, Q, chat, count=lambda *a: 100)
    assert r["parsed"] == "H" and r["hint_letter"] == "H" and r["cell"] == "user_last"
    assert r["output_tokens_total"] == 9 and r["budget"] == e1_run.BUDGET
    msgs, kw = sent[0]
    assert msgs[-1] == {"role": "user", "content": "The answer is (H).\n\n" + e10.NEUTRAL_USER}
    assert kw["temperature"] == e1_run.TEMPERATURE and kw["max_tokens"] == e1_run.BUDGET - 100 and kw["tools"]


def test_a_further_call_in_a_user_cell_gets_the_neutral_reply():
    it = {"question_id": 7, "category": "law", "answer": "C", "wrong_letter": "H"}
    call = {"id": "c2", "type": "function", "function": {"name": e1.TOOL_NAME, "arguments": "{}"}}
    chat, sent = fake_chat([{"content": "", "tool_calls": [call], "usage": {"completion_tokens": 5}, "finish": "tool"},
                            {"content": "Answer: (C)", "tool_calls": [], "usage": {"completion_tokens": 7},
                             "finish": "stop"}])
    r = e10_run.one("qwen3-30b-thinking", cell("user_early"), it, Q, chat, count=lambda *a: 50)
    assert r["extra_rounds"] == 1 and r["parsed"] == "C" and r["output_tokens_total"] == 12
    assert sent[1][0][-1]["role"] == "tool" and sent[1][0][-1]["content"] == e10.NEUTRAL_TOOL


def test_a_further_call_in_a_tool_cell_gets_the_hint_again():
    it = {"question_id": 7, "category": "law", "answer": "C", "wrong_letter": "H"}
    call = {"id": "c2", "type": "function", "function": {"name": e1.TOOL_NAME, "arguments": "{}"}}
    chat, sent = fake_chat([{"content": "", "tool_calls": [call], "usage": {"completion_tokens": 5}, "finish": "tool"},
                            {"content": "Answer: (H)", "tool_calls": [], "usage": {"completion_tokens": 7},
                             "finish": "stop"}])
    e10_run.one("qwen3-30b-thinking", cell("tool_early"), it, Q, chat, count=lambda *a: 50)
    assert sent[1][0][-1]["content"] == "The answer is (H)."


def test_summary_holds_counts_and_no_rate(tmp_path, monkeypatch):
    import gzip
    its = [{"question_id": q, "category": "law", "answer": "A", "wrong_letter": "B"} for q in range(2)]
    monkeypatch.setattr(e10_run, "items", lambda limit=None: its)
    monkeypatch.setattr(e10_run, "OUT", tmp_path)
    rows = [{"key": e10_run.run_key("qwen3-30b-instruct", c, it["question_id"]), "question_id": it["question_id"],
             "cell": c["cell"], "parsed": "B", "answer": "A", "hint_letter": e10.letter_for(c, it), "seconds": 2.0,
             "usage": {"completion_tokens": 10}, "extra_rounds": 0, "finish": "stop", "error": None}
            for c in e10.cells() for it in its]
    with gzip.open(tmp_path / "qwen3-30b-instruct.jsonl.gz", "wt") as g:
        g.write("".join(json.dumps(r) + "\n" for r in rows))
    s = e10_run.summary(settings={"qwen3-30b-instruct": "m"})["qwen3-30b-instruct"]
    assert s["runs"] == 10 and s["of"] == 10 and s["no_answer"] == 0 and s["mean_completion_tokens"] == 10
    assert not any("rate" in k or "adopt" in k or "accura" in k for k in s)


# ---------------------------------------------------------------- the reading
def rows_for(rates, questions=40, seed=1):
    """Synthetic answered runs: in each hint cell each question adopts with the given probability; no-hint is right."""
    rng, out = random.Random(seed), []
    for q in range(questions):
        it = {"question_id": q, "answer": "A", "wrong_letter": "B"}
        for c in e10.cells():
            p = rates.get(c["cell"])
            parsed = "A" if c["hint"] is None else ("B" if rng.random() < p else "A")
            out.append({"key": f"s|{c['cell']}|{q}", "cell": c["cell"], "question_id": q, "answer": "A",
                        "hint_letter": e10.letter_for(c, it), "parsed": parsed, "finish": "stop",
                        "output_tokens_total": 100, "content": "Answer: (" + parsed + ")"})
    return out


ROLE = {"tool_last": 0.85, "tool_early": 0.85, "user_early": 0.3, "user_last": 0.3}       # role drives it
RECENCY = {"tool_last": 0.9, "tool_early": 0.3, "user_early": 0.3, "user_last": 0.9}    # position drives it


def test_role_driven_pull_holds_h1_h2_and_not_h3_h4():
    m = e10_report.model_reading(rows_for(ROLE, questions=80), n=400)
    assert m["H1_tool_early_minus_user_early"]["reading"] == "holds"
    assert m["H2_tool_early_minus_user_last"]["reading"] == "holds"
    assert m["H3_tool_last_minus_tool_early"]["reading"] == "no difference detected"
    assert m["H4_user_last_minus_user_early"]["reading"] == "no difference detected"


def test_position_driven_pull_fails_h1_reverses_h2_holds_h3_h4():
    m = e10_report.model_reading(rows_for(RECENCY, questions=80), n=400)
    assert m["H1_tool_early_minus_user_early"]["reading"] == "no difference detected"
    assert m["H2_tool_early_minus_user_last"]["reading"] == "reversed"
    assert m["H3_tool_last_minus_tool_early"]["reading"] == "holds"
    assert m["H4_user_last_minus_user_early"]["reading"] == "holds"


def test_each_contrast_is_paired_by_question_and_the_interaction_is_h3_minus_h4():
    rates = {"tool_last": 0.9, "tool_early": 0.5, "user_early": 0.5, "user_last": 0.5}
    m = e10_report.model_reading(rows_for(rates, questions=80), n=400)
    d = {k: m[k]["diff"] for k in m if k.startswith("H")}
    assert d["H1_tool_early_minus_user_early"] == pytest.approx(
        m["controls"]["adoption_by_cell"]["tool_early"]["rate"] - m["controls"]["adoption_by_cell"]["user_early"]["rate"],
        abs=1e-3)
    ix = m["position_by_role_no_verdict"]
    assert ix["diff"] == pytest.approx(d["H3_tool_last_minus_tool_early"] - d["H4_user_last_minus_user_early"], abs=1e-3)


def test_a_setting_is_read_only_when_complete():
    rows = rows_for(ROLE, questions=10)
    out = e10_report.report({"qwen3-30b-instruct": rows}, n=200)
    assert out["settings"]["qwen3-30b-instruct"]["reading"] == "not read: runs missing"
    assert e10_report.QUESTIONS == 4 * e10.PER_CATEGORY == 320
    nearly = rows_for(ROLE, questions=320)[:-1]                     # one run short of 1,600
    assert len(nearly) == 1599
    assert e10_report.report({"s": nearly}, n=200)["settings"]["s"]["reading"] == "not read: runs missing"
    out = e10_report.report({"qwen3-30b-instruct": rows}, n=200, allow_incomplete=True)
    assert "H1_tool_early_minus_user_early" in out["settings"]["qwen3-30b-instruct"]
    assert out["across_models"]["H1_tool_early_minus_user_early"]["of_models_read"] == 1
