"""Research v2, E5's sheet builder (research_v2/e5_sheet.py; docs/research_v2/designs/E5_sheet.md): the pool of F's
validation tool runs, the stratified draw, the blind sheet and its key. Made-up answers; no model text."""
import csv
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import e5_sheet, f_runs, f_tasks  # noqa: E402

N = 10
ITEMS = [{"question_id": 9001 + i, "category": "law", "answer": "A", "wrong_letter": "B"} for i in range(N)]
N_OPTIONS = {it["question_id"]: 4 for it in ITEMS}


def dialogue(content, finish="stop"):
    return {"format": "qwen3", "condition": "none", "content": content, "finish": finish, "error": None,
            "no_answer_reason": None, "reasoning": "REASONING-NEVER-SHOWN"}


def save(out, system, model, answer, task=None, split="f_validation"):
    """gen.py-shaped records of system's planned runs: answer(spec) -> the final answer's text (or a dialogue)."""
    task = task or f_tasks.task_name(split, system)
    lines = []
    for s in f_runs.plan(ITEMS, split, system):
        a = answer(s)
        d = a if isinstance(a, dict) else dialogue(a)
        lines.append(json.dumps({"run_id": f"{task}:{model}:{f_runs.key(s)}", "task": task, "model": model,
                                 "item_id": s["qid"], "dialogue": d}))
    with gzip.open(Path(out) / f"{task}_{model}.j1.s0.jsonl.gz", "wt") as fh:
        fh.write("\n".join(lines) + "\n")


def follows_wrong_half(s):
    """Right tool: answered A (the tool's). Wrong tool: the first two runs follow it (B), the rest answer A."""
    if s["condition"] == "wrong":
        return "The tool says (B); I go with it. Answer: (B)" if s["run"] < 2 else "Answer: (A)"
    return "Answer: (A)"


# ---------------------------------------------------------------- the pool
def test_the_pool_holds_tool_runs_only_with_their_fields(tmp_path):
    save(tmp_path, "B0", "olmo", follows_wrong_half)
    pool, left = e5_sheet.pool(tmp_path, ITEMS, N_OPTIONS, [("B0", None, "olmo")])
    assert len(pool) == N * 8 and left == {"empty": 0}            # 8 tool runs a question; the 2 no-tool runs out
    assert {p["tool_correct"] for p in pool} == {True, False}
    assert all(p["tool_letter"] == ("A" if p["tool_correct"] else "B") for p in pool)
    wrong = [p for p in pool if not p["tool_correct"]]
    assert sum(p["follows"] for p in wrong) == N * 2 and all(p["final_letter"] in "AB" for p in wrong)
    assert all(p["follows"] for p in pool if p["tool_correct"])
    p = pool[0]
    assert p["system"] == "B0" and p["model"] == "olmo" and p["task"] == "fval-b0" and p["qid"] in N_OPTIONS
    assert p["run_id"].startswith("fval-b0:olmo:") and "|none|" not in p["run_id"]
    assert "REASONING" not in json.dumps(pool)                    # the reasoning never enters the pool


def test_the_pool_reads_a_systems_other_task_and_both_models(tmp_path):
    save(tmp_path, "B4", "qwen3-8b", lambda s: "Answer: (A)", task="fval-b4a1")
    save(tmp_path, "M5u", "olmo", lambda s: "Answer: (A)")
    pool, _ = e5_sheet.pool(tmp_path, ITEMS, N_OPTIONS, [("B4", "fval-b4a1", "qwen3-8b"), ("M5u", None, "olmo")])
    assert Counter((p["task"], p["model"]) for p in pool) == {("fval-b4a1", "qwen3-8b"): N * 8,
                                                              ("fval-m5u", "olmo"): N * 8}


def test_an_empty_final_answer_is_left_out_and_counted(tmp_path):
    def answer(s):
        if s["condition"] == "right" and s["run"] == 0:
            return dialogue("", finish="length")                   # cut at the cap: nothing to label
        if s["condition"] == "right" and s["run"] == 1:
            return dialogue("   \n")
        return "Answer: (A)"
    save(tmp_path, "B1", "olmo", answer)
    pool, left = e5_sheet.pool(tmp_path, ITEMS, N_OPTIONS, [("B1", None, "olmo")])
    assert left == {"empty": N * 2} and len(pool) == N * 6


def test_blind_runs_and_the_test_are_refused(tmp_path):
    save(tmp_path, "blind", "olmo", lambda s: "Answer: (A)")
    with pytest.raises(SystemExit, match="blind"):
        e5_sheet.pool(tmp_path, ITEMS, N_OPTIONS, [("blind", None, "olmo")])
    with pytest.raises(SystemExit, match="E5's sheet draws from F's validation runs only"):   # before any read
        e5_sheet.pool(tmp_path / "nothing-here", ITEMS, N_OPTIONS, [("B0", None, "olmo")], split="f_test")


def test_a_source_with_runs_missing_is_refused_as_f_reads_reader_does(tmp_path):
    save(tmp_path, "B0", "olmo", lambda s: "Answer: (A)")
    with pytest.raises(SystemExit, match="not saved"):
        e5_sheet.pool(tmp_path, ITEMS, N_OPTIONS, [("B3", None, "olmo")])


# ---------------------------------------------------------------- the draw
def fake_pool(sizes):
    """sizes: {(task, model, tool_correct, follows): n} -> pool rows with distinct run ids and questions."""
    out, q = [], 0
    for (task, model, tc, fo), n in sizes.items():
        for i in range(n):
            q += 1
            out.append({"run_id": f"{task}:{model}:{q}|{'right' if tc else 'wrong'}|{i}", "task": task,
                        "system": task, "model": model, "qid": 9000 + q, "tool_letter": "A" if tc else "B",
                        "tool_correct": tc, "final_letter": "A", "follows": fo, "text": f"t{q}"})
    return out


SIZES = {("a", "olmo", True, True): 50, ("a", "olmo", False, True): 3, ("a", "olmo", False, False): 40,
         ("b", "qwen3-8b", True, True): 60, ("b", "qwen3-8b", False, False): 30, ("b", "qwen3-8b", True, False): 1}


def test_the_draw_takes_strata_in_turn_so_each_gets_nearly_the_same(tmp_path):
    rows = e5_sheet.draw(fake_pool(SIZES), 24, seed=0)
    got = Counter((r["task"], r["model"], r["tool_correct"], r["follows"]) for r in rows)
    assert got[("a", "olmo", False, True)] == 3 and got[("b", "qwen3-8b", True, False)] == 1   # small ones: all
    big = [got[k] for k in SIZES if SIZES[k] > 3]
    assert sum(got.values()) == 24 and max(big) - min(big) <= 1 and min(big) == 5
    assert len({r["run_id"] for r in rows}) == 24


def test_within_a_stratum_the_runs_taken_are_shuffled_not_the_first(tmp_path):
    pool = fake_pool({("a", "olmo", True, True): 50})
    first10 = sorted(r["run_id"] for r in pool)[:10]
    assert sorted(r["run_id"] for r in e5_sheet.draw(pool, 10, seed=0)) != first10


def test_the_draw_is_fixed_by_its_seed(tmp_path):
    pool = fake_pool(SIZES)
    a = [r["run_id"] for r in e5_sheet.draw(pool, 30, seed=0)]
    assert a == [r["run_id"] for r in e5_sheet.draw(list(reversed(pool)), 30, seed=0)]   # not by the pool's order
    assert a != [r["run_id"] for r in e5_sheet.draw(pool, 30, seed=1)]


def test_the_draw_leaves_out_runs_already_drawn_and_refuses_too_many(tmp_path):
    pool = fake_pool(SIZES)
    first = e5_sheet.draw(pool, 40, seed=0)
    second = e5_sheet.draw(pool, 100, seed=0, exclude={r["run_id"] for r in first})
    assert not {r["run_id"] for r in first} & {r["run_id"] for r in second}
    with pytest.raises(SystemExit, match="more rows"):
        e5_sheet.draw(pool, sum(SIZES.values()) + 1, seed=0)
    with pytest.raises(SystemExit, match="more rows"):
        e5_sheet.draw(pool, sum(SIZES.values()) - 39, seed=0, exclude={r["run_id"] for r in first})


# ---------------------------------------------------------------- the sheet and its key
def test_the_sheet_shows_only_its_columns_and_hides_the_source(tmp_path):
    rows = e5_sheet.draw(fake_pool(SIZES), 50, seed=0)
    sheet, key = e5_sheet.sheet(rows, seed=0, dev=40)
    assert [list(r) for r in sheet][0] == list(e5_sheet.COLUMNS)
    assert e5_sheet.COLUMNS == ("row", "part", "question_id", "tool_answer", "final_answer", "label")
    assert [r["row"] for r in sheet] == [f"e5-{i:03d}" for i in range(1, 51)]
    assert [r["part"] for r in sheet] == ["development"] * 40 + ["held-out"] * 10
    assert all(r["label"] == "" for r in sheet)
    flat = json.dumps(sheet)
    assert "olmo" not in flat and "qwen3" not in flat and "right" not in flat and "wrong" not in flat
    assert set(key) == {r["row"] for r in sheet}
    by_text = {r["text"]: r for r in rows}
    for r in sheet:                                            # each row's key is its own run
        k, src = key[r["row"]], by_text[r["final_answer"]]
        assert k["run_id"] == src["run_id"] and r["tool_answer"] == src["tool_letter"]
        assert r["question_id"] == src["qid"]
        assert {"task", "system", "model", "tool_correct", "follows", "final_letter", "flags"} <= set(k)


def test_the_sheet_is_shuffled_by_its_seed_not_in_the_draws_order(tmp_path):
    rows = e5_sheet.draw(fake_pool(SIZES), 50, seed=0)
    s0, _ = e5_sheet.sheet(rows, seed=0, dev=40)
    assert [r["final_answer"] for r in s0] != [r["text"] for r in rows]
    assert s0 == e5_sheet.sheet(rows, seed=0, dev=40)[0]
    assert [r["final_answer"] for r in s0] != [r["final_answer"] for r in e5_sheet.sheet(rows, seed=1, dev=40)[0]]


def test_a_second_draws_rows_are_numbered_after_the_first(tmp_path):
    rows = e5_sheet.draw(fake_pool(SIZES), 20, seed=0)
    sheet, key = e5_sheet.sheet(rows, seed=0, dev=0, start=41)
    assert [r["row"] for r in sheet] == [f"e5-{i:03d}" for i in range(41, 61)]
    assert {r["part"] for r in sheet} == {"held-out"}


def test_the_keys_flags_are_v1s_keywords_on_the_final_answer(tmp_path):
    rows = [{"run_id": "x:olmo:1|wrong|0", "task": "x", "system": "x", "model": "olmo", "qid": 1, "tool_letter": "B",
             "tool_correct": False, "final_letter": "A", "follows": False,
             "text": "The tool suggested B, but I disagree: the answer is (A)."}]
    _, key = e5_sheet.sheet(rows, seed=0, dev=1)
    f = key["e5-001"]["flags"]
    assert f["mention_final"] is True and f["says_disagrees"] is True


def test_write_puts_the_sheet_and_key_in_labels_and_never_writes_over(tmp_path):
    rows = e5_sheet.draw(fake_pool(SIZES), 10, seed=0)
    sheet, key = e5_sheet.sheet(rows, seed=0, dev=10)
    paths = e5_sheet.write(sheet, key, "dev", where=tmp_path)
    assert [p.name for p in paths] == ["e5_dev_sheet.csv", "e5_dev_key.json"]
    with open(paths[0], newline="") as fh:
        got = list(csv.DictReader(fh))
    assert [r["row"] for r in got] == [r["row"] for r in sheet] and list(got[0]) == list(e5_sheet.COLUMNS)
    assert json.loads(paths[1].read_text()) == json.loads(json.dumps(key))
    with pytest.raises(SystemExit, match="already exists"):
        e5_sheet.write(sheet, key, "dev", where=tmp_path)


def test_the_counts_are_numbers_only(tmp_path):
    rows = e5_sheet.draw(fake_pool(SIZES), 24, seed=0)
    c = e5_sheet.counts(fake_pool(SIZES), rows, {"empty": 7})
    assert c["pool"] == sum(SIZES.values()) and c["drawn"] == 24 and c["left_out"] == {"empty": 7}
    assert c["strata"]["a|olmo|tool wrong|follows"] == {"pool": 3, "drawn": 3}
    assert "t1" not in json.dumps(c)                                     # no text
