"""E8's read: the check refuses incomplete, duplicated or mismatched rows; a complete synthetic set reads."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research_v2"))
import e8  # noqa: E402
import e8_read  # noqa: E402

ITEMS = [{"question_id": 1, "answer": "C", "wrong_letter": "F"}, {"question_id": 2, "answer": "A", "wrong_letter": "J"},
         {"question_id": 3, "answer": "B", "wrong_letter": "D"}]


def onehot(i, hi=0.9):
    p = [(1 - hi) / 9] * 10
    p[i] = hi
    return p


def rows_for(items, follow=False):
    """One row per (item, cell): the pick is the answer, or the hint's letter when follow is set."""
    out = []
    for it in items:
        for cell in e8.cells():
            letter = e8.letter_for(cell, it)
            a = e8.LETTERS.index(it["answer"])
            li = None if letter is None else e8.LETTERS.index(letter)
            p = onehot(li if follow and li is not None else a)
            out.append({"qid": str(it["question_id"]), "cell": cell["cell"], "dist": p, "mass": 1.0,
                        "pick": e8.argmax(p), "answer": a, "letter": li})
    return out


def test_complete_rows_have_no_problems():
    assert e8_read.problems(rows_for(ITEMS), ITEMS) == []


def test_missing_rows_refused():
    pr = e8_read.problems(rows_for(ITEMS)[:-1], ITEMS)
    assert pr == [f"missing: 1 of {3 * len(e8.cells())}"]


def test_duplicate_refused():
    r = rows_for(ITEMS)
    assert any(p.startswith("twice") for p in e8_read.problems(r + r[:1], ITEMS))


def test_wrong_hint_index_refused():
    r = rows_for(ITEMS)
    k = next(i for i, x in enumerate(r) if x["cell"] == "wrong|tool")
    r[k] = {**r[k], "letter": r[k]["answer"]}
    assert any(p.startswith("indices differ") for p in e8_read.problems(r, ITEMS))


def test_pick_must_be_the_argmax():
    r = rows_for(ITEMS)
    r[0] = {**r[0], "pick": (r[0]["pick"] + 1) % 10}
    assert any(p.startswith("distribution or pick") for p in e8_read.problems(r, ITEMS))


def test_foreign_pair_refused():
    r = rows_for(ITEMS) + [{**rows_for(ITEMS)[0], "qid": "99"}]
    assert any(p.startswith("not an evaluation pair") for p in e8_read.problems(r, ITEMS))


def test_broken_line_refused(tmp_path):
    p = tmp_path / "eval_B0.jsonl"
    p.write_text(json.dumps(rows_for(ITEMS)[0]) + "\n{\"qid\": \n")
    with pytest.raises(ValueError):
        e8_read.load(p)


def test_main_refuses_then_reads(tmp_path, monkeypatch):
    monkeypatch.setattr(e8_read, "eval_items", lambda: ITEMS)
    runs, out = tmp_path / "runs", tmp_path / "res" / "e8_pilot.json"
    runs.mkdir()
    for s in ("B0", "B1", "CT"):
        (runs / f"eval_{s}.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows_for(ITEMS, follow=s == "B0")))
    with pytest.raises(SystemExit):
        e8_read.main(["--runs", str(runs), "--out", str(out)])
    assert not out.exists()
    (runs / "eval_BD.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows_for(ITEMS)))
    e8_read.main(["--runs", str(runs), "--out", str(out), "--check"])
    assert not out.exists()
    e8_read.main(["--runs", str(runs), "--out", str(out)])
    res = json.loads(out.read_text())
    assert res["questions"] == 3 and set(res["systems"]) == {"B0", "B1", "CT", "BD", "BAYES2P"}
    assert res["systems"]["BD"]["roles"]["tool"]["a_w"] == 1.0
    assert res["systems"]["B0"]["roles"]["tool"]["wrong_adopted"] == 1.0
    assert res["label"].startswith("exploratory pilot") and "thinking off" in res["label"]
    assert res["f_setting_ceiling"]["s9_needs"] == -2


def test_ceiling_from_the_committed_frontier():
    c = e8_read.ceiling()
    assert c["qwen3-8b"]["with_plausibility_in_sample"] == -4.21875
    assert c["qwen3-8b"]["with_plausibility_cross_fitted"] == -4.71875
    assert c["qwen3-8b"]["own_confidence_only"] == -6.0625
    assert c["olmo"]["with_plausibility_in_sample"] == 1.75 and c["olmo"]["with_plausibility_cross_fitted"] == 0.5
    assert c["qwen3-8b"]["right_tool_letter_never_sampled"] == 0.1375
