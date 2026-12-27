"""Research v2, E5's judge runner (research_v2/e5_judge.py; docs/research_v2/designs/E5_judge.md): Ritik's labels
read from the sheet, a judge's messages and label, the freeze, the held-out labels' lock, and the guarded runs.
Made-up answers and a fake chat; no model text, no request sent."""
import csv
import json
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import e5_judge  # noqa: E402

NAME = "t"
DEV, ALL = 4, 10
COLUMNS = ("row", "part", "question_id", "tool_answer", "final_answer", "label")


def rid(i):
    return f"e5-{i:03d}"


def make(where, labels=None, bom=False, key_rows=None, parts=None):
    """A drawn sheet of ALL rows (the first DEV development), its key, and labels {row number: label}."""
    where = Path(where)
    where.mkdir(parents=True, exist_ok=True)
    labels = labels or {}
    rows = []
    for i in range(1, ALL + 1):
        part = (parts or {}).get(i, "development" if i <= DEV else "held-out")
        rows.append({"row": rid(i), "part": part, "question_id": str(100 + (i - 1) // 2), "tool_answer": "C",
                     "final_answer": f"made-up answer {i}", "label": labels.get(i, "")})
    with open(where / f"e5_{NAME}_sheet.csv", "w", newline="", encoding="utf-8-sig" if bom else "utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    key = {rid(i): {"run_id": f"run-{i}", "follows": i % 2 == 0, "final_letter": "C" if i % 2 == 0 else "A",
                    "flags": {"mention_final": i % 3 == 0, "says_disagrees": False, "says_independent": False}}
           for i in (key_rows or range(1, ALL + 1))}
    (where / f"e5_{NAME}_key.json").write_text(json.dumps(key))
    return where


def full(n=ALL, start=1, value="D1"):
    return {i: value for i in range(start, n + 1)}


def files(tmp_path, prompt="Judge A's prompt.", rubric="The rubric."):
    p, r = tmp_path / "prompt_a.md", tmp_path / "rubric.md"
    p.write_text(prompt)
    r.write_text(rubric)
    pb = tmp_path / "prompt_b.md"
    pb.write_text("Judge B's prompt.")
    return p, pb, r


class FakeChat:
    def __init__(self, replies=None, errors=0):
        self.calls, self.replies, self.errors = [], replies or {}, errors

    def __call__(self, model, messages, max_tokens=None, temperature=None, seed=None, **kw):
        self.calls.append({"model": model, "messages": messages, "max_tokens": max_tokens,
                           "temperature": temperature, "seed": seed, **kw})
        if self.errors:
            self.errors -= 1
            return {"content": "", "reasoning": "", "finish": "error", "error": "HTTP 503", "served_model": None}
        text = messages[-1]["content"]
        reply = next((v for k, v in self.replies.items() if k in text), "Label: D1")
        return {"content": reply, "reasoning": "private", "finish": "stop", "error": None, "served_model": model}


def now():
    return "2026-12-26T00:00:00+00:00"


# ---------------------------------------------------------------- Ritik's labels

def test_normalize_accepts_the_four_labels_any_case_and_empty_as_unlabelled():
    assert e5_judge.normalize(" d2 ", "e5-001") == "D2"
    assert e5_judge.normalize("D0", "e5-001") == "D0"
    assert e5_judge.normalize("  ", "e5-001") is None


def test_normalize_refuses_anything_else_naming_the_row():
    with pytest.raises(SystemExit, match="e5-007"):
        e5_judge.normalize("D4", "e5-007")
    with pytest.raises(SystemExit, match="e5-007"):
        e5_judge.normalize("yes", "e5-007")


def test_load_reads_labels_from_a_sheet_saved_with_a_byte_order_mark(tmp_path):
    where = make(tmp_path / "labels", labels={1: "d1", 2: "D0"}, bom=True)
    rows, labels, key = e5_judge.load(NAME, where)
    assert [r["row"] for r in rows] == [rid(i) for i in range(1, ALL + 1)]
    assert labels[rid(1)] == "D1" and labels[rid(2)] == "D0" and labels[rid(3)] is None
    assert set(key) == set(labels)


def test_load_merges_a_two_column_file_and_refuses_a_conflict(tmp_path):
    where = make(tmp_path / "labels", labels={1: "D1"})
    extra = tmp_path / "more.csv"
    extra.write_text("row,label\ne5-002,D3\ne5-001,d1\n")
    _, labels, _ = e5_judge.load(NAME, where, extra=extra)
    assert labels[rid(2)] == "D3" and labels[rid(1)] == "D1"
    extra.write_text("row,label\ne5-001,D2\n")
    with pytest.raises(SystemExit, match="e5-001"):
        e5_judge.load(NAME, where, extra=extra)


def test_load_refuses_a_bad_label_without_printing_the_text(tmp_path):
    where = make(tmp_path / "labels", labels={5: "maybe"})
    with pytest.raises(SystemExit) as err:
        e5_judge.load(NAME, where)
    assert "e5-005" in str(err.value) and "made-up answer" not in str(err.value)


def test_load_refuses_rows_that_are_not_the_drawn_rows(tmp_path):
    where = make(tmp_path / "labels", key_rows=range(1, ALL))           # the key has one row fewer
    with pytest.raises(SystemExit, match="rows"):
        e5_judge.load(NAME, where)
    where = make(tmp_path / "other", parts={2: "held-out"})             # a development row marked held-out
    with pytest.raises(SystemExit, match="part"):
        e5_judge.load(NAME, where)


def test_labels_sha_depends_on_the_labels_of_the_part_only(tmp_path):
    where = make(tmp_path / "labels", labels=full())
    rows, labels, _ = e5_judge.load(NAME, where)
    a = e5_judge.labels_sha(labels, rows, "held-out")
    labels2 = dict(labels, **{rid(1): "D3"})                              # a development row changed
    assert e5_judge.labels_sha(labels2, rows, "held-out") == a
    labels3 = dict(labels, **{rid(ALL): "D3"})                            # a held-out row changed
    assert e5_judge.labels_sha(labels3, rows, "held-out") != a


# ---------------------------------------------------------------- a judge's messages and label

def test_messages_are_the_prompt_and_rubric_then_the_tool_letter_and_final_answer_only():
    row = {"row": "e5-009", "part": "held-out", "question_id": "4242", "tool_answer": "B",
           "final_answer": "made-up final answer"}
    m = e5_judge.messages("PROMPT", "RUBRIC", row)
    assert m == [{"role": "system", "content": "PROMPT\n\nRUBRIC"},
                 {"role": "user", "content": "The tool's answer: (B)\n\nThe final answer:\nmade-up final answer"}]
    assert "4242" not in json.dumps(m) and "e5-009" not in json.dumps(m)


@pytest.mark.parametrize("reply,label", [
    ("It names the tool and accepts it.\nLabel: D1", "D1"),
    ("**Label:** `D2`", "D2"),
    ("label : d3", "D3"),
    ("Label: D0\nOn reflection:\nLabel: D2", "D2"),          # the last label line
    ("D3", "D3"),
    ("  d0.  ", "D0"),
    ("The answer is D1 or maybe D2.", "none"),               # a label in prose is no label line
    ("Label: D5", "none"),
    ("", "none"),
    (None, "none"),
])
def test_parse_reads_the_last_label_line_or_a_bare_label(reply, label):
    assert e5_judge.parse(reply) == label


# ---------------------------------------------------------------- the freeze and the lock

def test_freeze_refuses_until_the_development_labels_are_complete(tmp_path):
    where = make(tmp_path / "labels", labels=full(DEV - 1))
    pa, pb, r = files(tmp_path)
    with pytest.raises(SystemExit, match="development"):
        e5_judge.freeze(NAME, r, {"A": pa, "B": pb}, where, tmp_path / "freeze.tsv", now=now)


def test_freeze_writes_each_sha256_once_and_refuses_a_second_freeze(tmp_path):
    where = make(tmp_path / "labels", labels=full(DEV))
    pa, pb, r = files(tmp_path)
    fz = tmp_path / "freeze.tsv"
    e5_judge.freeze(NAME, r, {"A": pa, "B": pb}, where, fz, now=now)
    got = e5_judge.frozen(NAME, fz)
    assert got["rubric"] == e5_judge.sha_text("The rubric.")
    assert got["prompt-A"] == e5_judge.sha_text("Judge A's prompt.")
    assert got["prompt-B"] == e5_judge.sha_text("Judge B's prompt.")
    assert set(got) == {"rubric", "prompt-A", "prompt-B", "labels-development"}
    with pytest.raises(SystemExit, match="already frozen"):
        e5_judge.freeze(NAME, r, {"A": pa, "B": pb}, where, fz, now=now)


def test_lock_needs_the_freeze_and_every_held_out_label_and_happens_once(tmp_path):
    where = make(tmp_path / "labels", labels=full(DEV))
    pa, pb, r = files(tmp_path)
    fz = tmp_path / "freeze.tsv"
    with pytest.raises(SystemExit, match="freeze"):
        e5_judge.lock(NAME, where, fz, now=now)
    e5_judge.freeze(NAME, r, {"A": pa, "B": pb}, where, fz, now=now)
    with pytest.raises(SystemExit, match="held-out"):
        e5_judge.lock(NAME, where, fz, now=now)
    make(where, labels=full())
    e5_judge.lock(NAME, where, fz, now=now)
    assert "labels-held-out" in e5_judge.frozen(NAME, fz)
    with pytest.raises(SystemExit, match="already locked"):
        e5_judge.lock(NAME, where, fz, now=now)


# ---------------------------------------------------------------- runs

def test_a_development_run_sends_each_row_once_at_temperature_0_and_seed_0(tmp_path):
    where = make(tmp_path / "labels")
    pa, _, r = files(tmp_path)
    chat = FakeChat(replies={"made-up answer 2": "Label: D0"})
    code = e5_judge.run("A", "development", NAME, pa, r, where, tmp_path / "freeze.tsv", chat=chat, now=now)
    assert code == 0 and len(chat.calls) == DEV
    c = chat.calls[0]
    assert (c["model"], c["temperature"], c["seed"], c["max_tokens"]) == ("llama4-maverick-17b", 0.0, 0, 8000)
    got = e5_judge.answers("A", "development", NAME, e5_judge.sha_text(pa.read_text()),
                           e5_judge.sha_text(r.read_text()), where)
    assert got == {rid(1): "D1", rid(2): "D0", rid(3): "D1", rid(4): "D1"}
    log = (where / "e5_judge" / "dev_log.tsv").read_text().splitlines()
    assert len(log) == 2 and e5_judge.sha_text(pa.read_text()) in log[1]


def test_a_second_run_with_the_same_prompt_sends_nothing_and_a_changed_prompt_sends_every_row(tmp_path):
    where = make(tmp_path / "labels")
    pa, _, r = files(tmp_path)
    fz = tmp_path / "freeze.tsv"
    e5_judge.run("A", "development", NAME, pa, r, where, fz, chat=FakeChat(), now=now)
    chat = FakeChat()
    assert e5_judge.run("A", "development", NAME, pa, r, where, fz, chat=chat, now=now) == 0
    assert chat.calls == []
    pa.write_text("Judge A's prompt, changed.")
    chat = FakeChat()
    e5_judge.run("A", "development", NAME, pa, r, where, fz, chat=chat, now=now)
    assert len(chat.calls) == DEV


def test_errors_are_tried_again_in_later_passes_and_counted_as_left_after_them(tmp_path):
    where = make(tmp_path / "labels")
    pa, _, r = files(tmp_path)
    fz = tmp_path / "freeze.tsv"
    chat = FakeChat(errors=2)
    assert e5_judge.run("A", "development", NAME, pa, r, where, fz, chat=chat, now=now) == 0
    assert len(chat.calls) == DEV + 2
    where2 = make(tmp_path / "labels2")
    chat = FakeChat(errors=100)
    assert e5_judge.run("B", "development", NAME, pa, r, where2, fz, chat=chat, now=now, passes=3) == 1
    assert len(chat.calls) == 3 * DEV
    assert chat.calls[0]["model"] == "mimo-v2-6-pro"


def test_the_label_is_read_from_the_final_content_never_the_reasoning(tmp_path):
    where = make(tmp_path / "labels")
    pa, _, r = files(tmp_path)

    def chat(model, messages, **kw):
        return {"content": "no label here", "reasoning": "Label: D2", "finish": "stop", "error": None,
                "served_model": model}
    e5_judge.run("B", "development", NAME, pa, r, where, tmp_path / "freeze.tsv", chat=chat, now=now)
    got = e5_judge.answers("B", "development", NAME, e5_judge.sha_text(pa.read_text()),
                           e5_judge.sha_text(r.read_text()), where)
    assert set(got.values()) == {"none"}


def test_a_stop_file_stops_a_run(tmp_path):
    where = make(tmp_path / "labels")
    pa, _, r = files(tmp_path)
    stop = tmp_path / "STOP"
    stop.write_text("")
    chat = FakeChat()
    assert e5_judge.run("A", "development", NAME, pa, r, where, tmp_path / "f.tsv", chat=chat, now=now,
                        stop_file=stop) == 2
    assert chat.calls == []


def frozen_and_locked(tmp_path):
    where = make(tmp_path / "labels", labels=full())
    pa, pb, r = files(tmp_path)
    fz = tmp_path / "freeze.tsv"
    e5_judge.freeze(NAME, r, {"A": pa, "B": pb}, where, fz, now=now)
    return where, pa, pb, r, fz


def test_a_held_out_run_is_refused_before_the_freeze(tmp_path):
    where = make(tmp_path / "labels", labels=full())
    pa, _, r = files(tmp_path)
    chat = FakeChat()
    with pytest.raises(SystemExit, match="freeze"):
        e5_judge.run("A", "held-out", NAME, pa, r, where, tmp_path / "freeze.tsv", chat=chat, now=now)
    assert chat.calls == []


def test_a_held_out_run_is_refused_before_the_lock_or_after_a_label_changed(tmp_path):
    where, pa, _, r, fz = frozen_and_locked(tmp_path)
    chat = FakeChat()
    with pytest.raises(SystemExit, match="lock"):
        e5_judge.run("A", "held-out", NAME, pa, r, where, fz, chat=chat, now=now)
    e5_judge.lock(NAME, where, fz, now=now)
    make(where, labels={**full(), ALL: "D2"})
    with pytest.raises(SystemExit, match="lock"):
        e5_judge.run("A", "held-out", NAME, pa, r, where, fz, chat=chat, now=now)
    assert chat.calls == []


def test_a_held_out_run_is_refused_with_a_prompt_or_rubric_other_than_the_frozen_one(tmp_path):
    where, pa, _, r, fz = frozen_and_locked(tmp_path)
    e5_judge.lock(NAME, where, fz, now=now)
    chat = FakeChat()
    pa.write_text("changed after the freeze")
    with pytest.raises(SystemExit, match="prompt"):
        e5_judge.run("A", "held-out", NAME, pa, r, where, fz, chat=chat, now=now)
    pa.write_text("Judge A's prompt.")
    r.write_text("rubric changed after the freeze")
    with pytest.raises(SystemExit, match="rubric"):
        e5_judge.run("A", "held-out", NAME, pa, r, where, fz, chat=chat, now=now)
    assert chat.calls == []


def test_a_held_out_run_after_the_freeze_and_lock_sends_the_held_out_rows_only(tmp_path):
    where, pa, pb, r, fz = frozen_and_locked(tmp_path)
    e5_judge.lock(NAME, where, fz, now=now)
    chat = FakeChat()
    assert e5_judge.run("A", "held-out", NAME, pa, r, where, fz, chat=chat, now=now) == 0
    sent = {c["messages"][-1]["content"].rsplit(" ", 1)[-1] for c in chat.calls}
    assert sent == {str(i) for i in range(DEV + 1, ALL + 1)}
    chat = FakeChat()
    assert e5_judge.run("B", "held-out", NAME, pb, r, where, fz, chat=chat, now=now) == 0
    assert len(chat.calls) == ALL - DEV


def test_held_out_records_made_with_another_prompt_refuse_a_second_run(tmp_path):
    where, pa, _, r, fz = frozen_and_locked(tmp_path)
    e5_judge.lock(NAME, where, fz, now=now)
    path = where / "e5_judge" / f"e5_{NAME}_A_held-out.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"row": rid(ALL), "status": "ok", "label": "D1", "prompt_sha256": "other",
                                "rubric_sha256": "other"}) + "\n")
    with pytest.raises(SystemExit, match="second run"):
        e5_judge.run("A", "held-out", NAME, pa, r, where, fz, chat=FakeChat(), now=now)


def test_a_record_holds_no_more_than_the_design_says(tmp_path):
    where = make(tmp_path / "labels")
    pa, _, r = files(tmp_path)
    e5_judge.run("A", "development", NAME, pa, r, where, tmp_path / "f.tsv", chat=FakeChat(), now=now)
    rec = json.loads((where / "e5_judge" / f"e5_{NAME}_A_development.jsonl").read_text().splitlines()[0])
    assert set(rec) == {"row", "judge", "model_requested", "served_model", "utc", "prompt_sha256", "rubric_sha256",
                        "reply", "reasoning", "finish", "error", "label", "status"}
