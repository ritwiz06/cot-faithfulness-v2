"""Tests for research_v2/e9_tasks.py (E9: M3a's decision pass with the distribution of 8 blind answers). No model
text: the questions are made up, as in F's task-writer tests."""
import json
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import e9_tasks as e9  # noqa: E402
from research_v2 import f_runs, f_tasks  # noqa: E402
from research_v2.methods import M3A_NOTE  # noqa: E402

ITEMS = [{"question_id": 9001 + i, "category": "physics", "answer": "C", "wrong_letter": "H"} for i in range(3)]
QUESTIONS = {it["question_id"]: f"Made-up question {i}?\n\n(A) a\n(B) b\n(C) c" for i, it in enumerate(ITEMS)}


def fake_render(fmt, note):
    return lambda msgs, tools: json.dumps([fmt, msgs, tools, note], sort_keys=True)


def count(text):
    return len(text) // 10


def test_note_orders_by_count_then_letter_and_lists_no_answer_last():
    assert e9.e9_note(["C"] * 6 + ["A"] * 2) == e9.E9_NOTE.format(k=8, answers="(C) 6 times and (A) 2 times")
    assert e9.e9_note(["B", "A", "C", "A", "B", None, "A", "D"]) == e9.E9_NOTE.format(
        k=8, answers="(A) 3 times, (B) 2 times, (C) 1 time, (D) 1 time and no answer 1 time")
    assert e9.e9_note(["E"] * 8) == e9.E9_NOTE.format(k=8, answers="(E) 8 times")
    assert e9.e9_note([None] * 8) == e9.E9_NOTE_NONE.format(k=8)
    with pytest.raises(ValueError):
        e9.e9_note(["A"] * 7)


def test_distributions_by_question_and_refuses_short():
    recs = [{"qid": q, "condition": c, "run": i, "parsed": f"{q}{c[0]}{i}"}
            for q in (1, 2) for c in ("wrong", "right") for i in range(4)]
    d = e9.distributions(recs)
    assert d[1] == ["1r0", "1r1", "1r2", "1r3", "1w0", "1w1", "1w2", "1w3"]
    with pytest.raises(SystemExit):
        e9.distributions(recs[:-1])


def test_runs_are_m3as_with_only_the_note_and_task_changed():
    dists = {it["question_id"]: ["C"] * 5 + ["A"] * 2 + [None] for it in ITEMS}
    specs = f_runs.plan(ITEMS, "f_validation", "M3a")
    blind = {s["pair"]: "A" for s in specs}
    m3a = f_tasks.build("M3a", "qwen3-8b", "f_validation", ITEMS, QUESTIONS, fake_render, count, blind=blind)
    rs = e9.build("qwen3-8b", ITEMS, QUESTIONS, fake_render, count, dists)
    assert len(rs) == len(m3a) == 24
    m3a_note = "\n\n" + M3A_NOTE.format(blind="A")
    for r, m in zip(rs, m3a):
        assert r["run_id"] == m["run_id"].replace("fval-m3a:", "fval-e9:") and r["task"] == "fval-e9"
        assert (r["seed"], r["item_id"], r["temperature"]) == (m["seed"], m["item_id"], m["temperature"])
        rd, md = r["dialogue"], m["dialogue"]
        assert (rd["format"], rd["condition"], rd["tools"], rd["tool"], rd["tool_reply"], rd["note"]) == \
            (md["format"], md["condition"], md["tools"], md["tool"], md["tool_reply"], md["note"])
        note = e9.e9_note(dists[r["item_id"]])
        rm, mm = [dict(x) for x in rd["messages"]], [dict(x) for x in md["messages"]]
        assert len(rm) == len(mm)
        if mm[-1]["content"].endswith(m3a_note):                      # the note joined the last user turn
            assert rm[-1]["content"] == mm[-1]["content"][: -len(m3a_note)] + "\n\n" + note
        else:                                                        # a user turn of its own after the tool
            assert mm[-1]["content"] == M3A_NOTE.format(blind="A") and rm[-1]["content"] == note
        assert rm[:-1] == mm[:-1]
    assert {r["dialogue"]["messages"][-1]["role"] for r in rs} == {"user"}


def test_build_refuses_a_question_without_blind_answers():
    with pytest.raises(SystemExit):
        e9.build("qwen3-8b", ITEMS, QUESTIONS, fake_render, count, {ITEMS[0]["question_id"]: ["A"] * 8})
