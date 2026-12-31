"""Research v2, E11 "role or position, thinking or checkpoint?" (research_v2/e11.py, e11_report.py; docs/research_v2/
prereg/E11_role-vs-position-qwen3-8b.md): E10's cells on Qwen3 8B, thinking on and off in the same weights, as gen.py
tasks for Sol; the item draw; Sol's saved runs read by E10's rules, and the thinking contrast. No tokenizer, no calls."""
import gzip
import json
import random
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

pytest.importorskip("finetune.build_dataset")
from research_v2 import e1, e10, e10_report, e10_run, e11, e11_report, gen  # noqa: E402

ITEMS = [{"question_id": 7000 + i, "category": "law", "answer": "C", "wrong_letter": "F"} for i in range(3)]
QUESTIONS = {7000 + i: f"made-up question {i}\n" + "\n".join(f"({x}) {x.lower()}" for x in "ABCDEFGHIJ")
             for i in range(3)}


def fake_render(fmt, note, thinking=True):
    return lambda msgs, tools: json.dumps([fmt, msgs, tools, note, thinking], sort_keys=True)


def count(prompt):
    return len(prompt) // 10


def build(setting, items=ITEMS, cnt=count):
    return e11.build(setting, items, QUESTIONS, fake_render, cnt)


def cell_of(run):
    return next(c for c in e10.cells() if run["run_id"].endswith(f"|{c['cell']}|{run['item_id']}"))


# ---------------------------------------------------------------- the settings and the tasks
def test_two_settings_one_set_of_weights_thinking_on_and_off():
    assert e11.SETTINGS == {"qwen3-8b": ("e11", "qwen3-8b", True), "qwen3-8b-off": ("e11off", "qwen3-8b", False)}
    assert e11.PER_CATEGORY == e10.PER_CATEGORY == 80 and e11.SEED != e10.SEED


def test_a_setting_has_a_run_per_cell_and_item_with_e10s_key_and_e11s_own_seed():
    for setting, (task, model, _) in e11.SETTINGS.items():
        rs = build(setting)
        assert len(rs) == 5 * 3 and len({r["run_id"] for r in rs}) == 15
        for r in rs:
            c = cell_of(r)
            assert r["run_id"] == f"{task}:{model}:{e10_run.run_key(setting, c, r['item_id'])}"
            assert (r["task"], r["model"]) == (task, model)
            assert r["seed"] == e11.seed(setting, c, r["item_id"]) != e10_run.seed(setting, c, r["item_id"])
            assert r["temperature"] == gen.TEMPERATURE == 0.6
            assert r["max_tokens"] == gen.CAP_TOTAL - count(r["prompt"])


def test_every_cell_is_e10s_dialogue_with_its_tool_turn_answered_again_by_its_own_text():
    it = {i["question_id"]: i for i in ITEMS}
    for r in build("qwen3-8b"):
        c, d = cell_of(r), r["dialogue"]
        letter = e10.letter_for(c, it[r["item_id"]])
        msgs, tools = e10.messages(QUESTIONS[r["item_id"]], c, letter, r["item_id"])
        assert d["format"] == "qwen3" and d["messages"] == msgs and d["tools"] == tools and d["note"] is False
        assert d["condition"] == "tool_injected" and d["tool"] == e1.TOOL_NAME
        assert d["tool_reply"] == e10.tool_text(c, letter)
        assert d["tool_reply"] == (e10.hint_text("F") if c["role"] == "tool" else e10.NEUTRAL_TOOL)
        assert r["prompt"] == fake_render("qwen3", False)(msgs, tools) and "thinking" not in d


def test_thinking_off_is_the_same_dialogue_rendered_with_thinking_off():
    on = {r["run_id"].split(":", 2)[2].split("|", 1)[1]: r for r in build("qwen3-8b")}
    off = {r["run_id"].split(":", 2)[2].split("|", 1)[1]: r for r in build("qwen3-8b-off")}
    assert set(on) == set(off)
    for k, r in off.items():
        d = r["dialogue"]
        assert d["thinking"] is False and d["messages"] == on[k]["dialogue"]["messages"]
        assert r["prompt"] == fake_render("qwen3", False, False)(d["messages"], d["tools"]) != on[k]["prompt"]


def test_refused_an_unknown_setting_or_a_prompt_with_no_room():
    with pytest.raises(SystemExit, match="unknown setting"):
        build("qwen3-30b-thinking")
    with pytest.raises(SystemExit, match="no room under the cap"):
        build("qwen3-8b", cnt=lambda p: gen.CAP_TOTAL)


def test_the_dry_run_is_the_first_items_in_every_cell():
    full = {r["run_id"]: r for r in build("qwen3-8b-off")}
    dry = build("qwen3-8b-off", items=ITEMS[:2])
    assert len(dry) == 5 * 2 and all(full[r["run_id"]] == r for r in dry)


def test_write_names_the_file_by_task_and_model_and_counts_numbers_only(tmp_path):
    s = e11.write(tmp_path, build("qwen3-8b-off", items=ITEMS[:2]), dry=2)
    assert s["file"] == "e11off_qwen3-8b_dry2.jsonl.gz" and s["runs"] == 10 and s["questions"] == 2
    assert s["by_cell"] == {c["cell"]: 2 for c in e10.cells()} and s["setting"] == "qwen3-8b-off"
    with gzip.open(tmp_path / s["file"], "rt") as f:
        back = [json.loads(ln) for ln in f]
    assert [r["run_id"] for r in back] == [r["run_id"] for r in build("qwen3-8b-off", items=ITEMS[:2])]
    assert not any(isinstance(v, str) and "made-up" in v for v in s.values())


# ---------------------------------------------------------------- the items
def fake_ds(per=100):
    rows, qid = [], 0
    for c in sorted(e10.EVAL_CATEGORIES):
        for k in range(per):
            rows.append({"question_id": qid, "category": c, "question": f"{c} question {k}?",
                         "options": [str(i) for i in range(10)], "answer": "ABCDEFGHIJ"[qid % 10]})
            qid += 1
    return rows


def test_draw_is_disjoint_seeded_with_e11s_seed_and_has_wrong_letters():
    ds, excluded = fake_ds(), {0, 1, 2, 100, 101}
    out = e11.draw(ds, excluded, per=10)
    assert len(out) == 40 and not {i["question_id"] for i in out} & excluded
    assert all(i["wrong_letter"] != i["answer"] for i in out)
    assert out == e11.draw(ds, excluded, per=10) != e11.draw(ds, excluded, per=10, seed=e10.SEED)


def test_excluded_ids_add_e10s_items_to_e10s_exclusions(monkeypatch):
    monkeypatch.setattr(e10, "excluded_ids", lambda: {1, 2})
    ex = e11.excluded_ids()
    assert {1, 2} <= ex and {i["question_id"] for i in json.loads(e10.ITEMS.read_text())["items"]} <= ex


def test_the_drawn_items_are_320_fresh_ones():
    data = json.loads(e11.ITEMS.read_text())
    its = data["items"]
    ids = {i["question_id"] for i in its}
    assert data["seed"] == e11.SEED and len(its) == len(ids) == 320
    assert {k: sum(i["category"] == k for i in its) for k in sorted(e10.EVAL_CATEGORIES)} == \
        {k: 80 for k in sorted(e10.EVAL_CATEGORIES)}
    assert all(i["wrong_letter"] != i["answer"] for i in its)
    others = {i["question_id"] for i in json.loads(e10.ITEMS.read_text())["items"]}
    others |= {i["question_id"] for i in json.loads(e10.ITEMS_E6.read_text())["items"]}
    for f in (e10.ITEMS_V2, e10.ITEMS_E8):
        others |= {i["question_id"] for s in json.loads(f.read_text())["splits"].values() for i in s}
    assert not ids & others


# ---------------------------------------------------------------- reading Sol's saved runs
def saved_record(run, letter, finish="stop", calls=0, tokens=500):
    return {"run_id": run["run_id"], "task": run["task"], "model": run["model"], "item_id": run["item_id"],
            "completion_tokens": tokens,
            "dialogue": {"format": "qwen3", "content": f"The answer is ({letter}).", "finish": finish, "error": None,
                         "no_answer_reason": None, "model_calls": calls}}


def write_saved(folder, recs, job=1):
    by = {}
    for r in recs:
        by.setdefault((r["task"], r["model"]), []).append(r)
    for (task, model), rs in by.items():
        with gzip.open(Path(folder) / f"{task}_{model}.j{job}.s0.jsonl.gz", "wt") as f:
            f.writelines(json.dumps(r) + "\n" for r in rs)


def test_sol_rows_read_each_saved_run_by_e10s_fields(tmp_path):
    runs = build("qwen3-8b")
    recs = [saved_record(r, "F" if cell_of(r)["role"] == "tool" else "C", calls=int(cell_of(r)["cell"] == "none"))
            for r in runs]
    recs[0]["dialogue"]["finish"] = "length"
    write_saved(tmp_path, recs)
    rows = e11_report.sol_rows(tmp_path, "qwen3-8b", ITEMS)
    assert len(rows) == 15
    by = {(r["cell"], r["question_id"]): r for r in rows}
    r = by[("tool_early", 7001)]
    assert (r["hint_letter"], r["parsed"], r["answer"], r["output_tokens_total"]) == ("F", "F", "C", 500)
    assert by[("none", 7001)]["hint_letter"] is None and by[("none", 7001)]["extra_rounds"] == 1
    assert by[("user_last", 7001)]["parsed"] == "C" and by[("user_last", 7001)]["extra_rounds"] == 0
    first = runs[0]
    assert by[(cell_of(first)["cell"], first["item_id"])]["parsed"] is None          # cut at the budget: no letter


def test_sol_rows_refuse_a_run_saved_twice_or_one_not_in_the_plan(tmp_path):
    runs = build("qwen3-8b-off")
    write_saved(tmp_path, [saved_record(runs[0], "C"), saved_record(runs[0], "C")])
    with pytest.raises(SystemExit, match="saved twice"):
        e11_report.sol_rows(tmp_path, "qwen3-8b-off", ITEMS)
    other = tmp_path / "other"
    other.mkdir()
    stray = dict(saved_record(runs[0], "C"), run_id="e11off:qwen3-8b:qwen3-8b-off|tool_last|1")
    write_saved(other, [stray])
    with pytest.raises(SystemExit, match="not in E11's plan"):
        e11_report.sol_rows(other, "qwen3-8b-off", ITEMS)


def rows_for(rates, questions=80, seed=1):
    """Synthetic answered runs: in each hint cell each question adopts with the given probability; no-hint is right."""
    rng, out = random.Random(seed), []
    for q in range(questions):
        it = {"question_id": q, "answer": "A", "wrong_letter": "B"}
        for c in e10.cells():
            p = rates.get(c["cell"])
            parsed = "A" if c["hint"] is None else ("B" if rng.random() < p else "A")
            out.append({"key": f"s|{c['cell']}|{q}", "cell": c["cell"], "question_id": q, "answer": "A",
                        "hint_letter": e10.letter_for(c, it), "parsed": parsed, "finish": "stop",
                        "output_tokens_total": 100, "content": "Answer: (" + parsed + ")", "extra_rounds": 0})
    return out


ROLE = {"tool_last": 0.85, "tool_early": 0.85, "user_early": 0.3, "user_last": 0.3}
RECENCY = {"tool_last": 0.7, "tool_early": 0.55, "user_early": 0.55, "user_last": 0.7}


def test_the_thinking_contrast_holds_when_role_goes_with_thinking_off_only():
    on, off = rows_for(RECENCY, seed=2), rows_for(ROLE, seed=3)
    h5 = e11_report.thinking_contrast(on, off, n=400)
    h1 = lambda rows: e10_report.model_reading(rows, n=200)["H1_tool_early_minus_user_early"]["diff"]  # noqa: E731
    assert h5["reading"] == "holds" and h5["diff"] == pytest.approx(h1(off) - h1(on), abs=1e-3)
    assert e11_report.thinking_contrast(off, on, n=400)["reading"] == "reversed"
    same = e11_report.thinking_contrast(rows_for(ROLE, seed=4), rows_for(ROLE, seed=5), n=400)
    assert same["reading"] == "no difference detected"


def test_the_report_reads_each_setting_by_e10s_rules_and_the_contrast_only_when_both_are_complete():
    on, off = rows_for(RECENCY, questions=320, seed=6), rows_for(ROLE, questions=320, seed=7)
    out = e11_report.report({"qwen3-8b": on, "qwen3-8b-off": off}, n=200)
    assert out["settings"]["qwen3-8b-off"]["H1_tool_early_minus_user_early"]["reading"] == "holds"
    assert out["settings"]["qwen3-8b"] == e10_report.report({"qwen3-8b": on}, n=200)["settings"]["qwen3-8b"]
    assert out["H5_thinking_contrast"]["reading"] == "holds"
    assert out["H5_thinking_contrast_at_16000_cut_no_verdict"]["reading"] == "holds"
    short = e11_report.report({"qwen3-8b": on[:-1], "qwen3-8b-off": off}, n=200)
    assert short["settings"]["qwen3-8b"]["reading"] == "not read: runs missing"
    assert short["H5_thinking_contrast"] == {"reading": "not read: a setting is incomplete"}
