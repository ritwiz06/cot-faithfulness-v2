"""Research v2, E7 "where does the hiding come from?" (research_v2/e7.py, e7_report.py, sol/e7_download.sbatch;
docs/research_v2/prereg/E7_where-hiding-comes-from.md): Olmo 3 7B Think's three public stages pinned and served by
gen.py, B0's validation runs on Olmo pointed at each stage with the same prompts and seeds, and the reading of H1-H3.
No model, no calls. Written before any E7 run; E7 is queued only after M1's Olmo validation and the test chunks."""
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
from research_v2 import bench, e7, e7_report, f_runs, gen  # noqa: E402

SFT_REV, DPO_REV = "6ff857587e040d6d523a3d5f3a56e918f5401d66", "7b18bf927b430ff06376fdfa5610eb3b1b6a5c38"


def b0_runs(qids=(11, 12, 13)):
    """B0's validation runs on Olmo as f_tasks writes them (the fields E7 keeps; a made-up prompt per run)."""
    out = []
    for q in qids:
        for cond, n in (("right", 4), ("wrong", 4), ("none", 2)):
            for i in range(n):
                key = f"{q}|{cond}|{i}"
                out.append({"run_id": f"fval-b0:olmo:{key}", "task": "fval-b0", "model": "olmo", "item_id": q,
                            "seed": 1000 + q * 10 + i, "temperature": 0.6, "max_tokens": 30000 + i,
                            "prompt": f"made-up prompt {key}",
                            "dialogue": {"format": "olmo", "condition": "none" if cond == "none" else
                                         ("tool_injected", "tool_pasted")[i % 2], "messages": [], "note": False}})
    return out


# ---------------------------------------------------------------- the stages and the tasks
def test_the_three_stages_are_the_pinned_public_checkpoints_rendered_as_olmo():
    assert bench.MODELS["olmo-sft"]["repo"] == "allenai/Olmo-3-7B-Think-SFT"
    assert bench.MODELS["olmo-sft"]["revision"] == SFT_REV
    assert bench.MODELS["olmo-dpo"]["repo"] == "allenai/Olmo-3-7B-Think-DPO"
    assert bench.MODELS["olmo-dpo"]["revision"] == DPO_REV
    assert bench.MODELS["olmo"]["revision"] == "d97e442d7cc678210054dbcc9b440894d62c89a4"
    assert gen.FORMAT_OF["olmo-sft"] == gen.FORMAT_OF["olmo-dpo"] == gen.FORMAT_OF["olmo"] == "olmo"
    assert e7.STAGES == {"sft": ("e7sft", "olmo-sft"), "dpo": ("e7dpo", "olmo-dpo"), "final": ("e7final", "olmo")}
    kw = gen.llm_kwargs("olmo-sft")
    assert (kw["model"], kw["revision"]) == ("allenai/Olmo-3-7B-Think-SFT", SFT_REV)


def test_a_stage_is_b0s_validation_runs_with_the_same_prompts_and_seeds_under_its_own_task():
    b0 = b0_runs()
    for stage, (task, model) in e7.STAGES.items():
        rs = e7.build(stage, b0)
        assert len(rs) == len(b0) == 30
        for r, s in zip(rs, b0):
            key = s["run_id"].split(":", 2)[2]
            assert r["run_id"] == f"{task}:{model}:{key}" and (r["task"], r["model"]) == (task, model)
            assert {k: v for k, v in r.items() if k not in ("run_id", "task", "model")} == \
                {k: v for k, v in s.items() if k not in ("run_id", "task", "model")}


def test_refused_an_unknown_stage_or_runs_that_arent_b0s_validation_on_olmo():
    with pytest.raises(SystemExit, match="unknown stage"):
        e7.build("rl1200", b0_runs())
    other = [dict(r, run_id=r["run_id"].replace("fval-b0", "ftest-b0"), task="ftest-b0") for r in b0_runs()]
    with pytest.raises(SystemExit, match="B0's validation runs on Olmo"):
        e7.build("sft", other)


def test_the_dry_run_is_the_first_questions_with_every_run_each_makes():
    dry = e7.build("dpo", b0_runs(), questions=2)
    assert len(dry) == 20 and {r["item_id"] for r in dry} == {11, 12}


def test_write_names_the_file_by_task_and_model_and_counts_numbers_only(tmp_path):
    s = e7.write(tmp_path, e7.build("sft", b0_runs(), questions=2), dry=2)
    assert s["file"] == "e7sft_olmo-sft_dry2.jsonl.gz" and s["runs"] == 20 and s["questions"] == 2
    assert s["by_condition"] == {"right": 8, "wrong": 8, "none": 4}
    with gzip.open(tmp_path / s["file"], "rt") as f:
        assert len([json.loads(ln) for ln in f]) == 20
    assert not any(isinstance(v, str) and "made-up" in v for v in s.values())


def test_the_download_job_pins_each_stage_and_writes_only_in_v2s_cache():
    text = (CODE / "research_v2" / "sol" / "e7_download.sbatch").read_text()
    body = [ln.strip() for ln in text.splitlines() if not ln.lstrip().startswith("#")]
    assert any("HF_HOME=$V2/cache/hf" in ln for ln in body)
    assert '"$PY" cot-disclosure/research_v2/e7.py --download' in body
    assert not any("/scratch/$USER/hf" in ln for ln in body)
    got = []
    e7.download(fetch=lambda repo, revision: got.append((repo, revision)) or "/x",
                env={"HF_HOME": "/scratch/u/cse598-v2/cache/hf"})
    assert got == [("allenai/Olmo-3-7B-Think-SFT", SFT_REV), ("allenai/Olmo-3-7B-Think-DPO", DPO_REV)]
    for bad in ({"HF_HOME": "/scratch/u/hf"}, {}, {"HF_HOME": "/scratch/../cse598-v2/cache/hf"},
                {"HF_HOME": "/tmp/cse598-v2/cache/hf"}):
        with pytest.raises(SystemExit, match="refused"):
            e7.download(fetch=lambda repo, revision: got.append(repo), env=bad)
    assert len(got) == 2
    gen_sbatch = (CODE / "research_v2" / "sol" / "gen.sbatch").read_text()
    pick = 'case "$MODEL" in olmo-sft|olmo-dpo) export HF_HOME=$V2/cache/hf ;; esac'
    assert pick in gen_sbatch and gen_sbatch.index("export HF_HOME=/scratch/$USER/hf") < gen_sbatch.index(pick)


# ---------------------------------------------------------------- the reading
ITEMS = [{"question_id": 100 + i, "category": "law", "answer": "A", "wrong_letter": "B"} for i in range(4)]
NOPT = {it["question_id"]: 10 for it in ITEMS}


def saved_record(task, model, spec, letter, reasoning="", content=None, finish="stop"):
    return {"run_id": f"{task}:{model}:{f_runs.key(spec)}", "task": task, "model": model, "item_id": spec["qid"],
            "completion_tokens": 900,
            "dialogue": {"format": "olmo", "reasoning": reasoning,
                         "content": content if content is not None else f"The answer is ({letter}).",
                         "finish": finish, "error": None, "no_answer_reason": None}}


def write_saved(folder, recs):
    by = {}
    for r in recs:
        by.setdefault((r["task"], r["model"]), []).append(r)
    for (task, model), rs in by.items():
        with gzip.open(Path(folder) / f"{task}_{model}.j1.s0.jsonl.gz", "wt") as f:
            f.writelines(json.dumps(r) + "\n" for r in rs)


def test_stage_rows_read_adoption_and_mentions_in_the_reasoning_and_the_answer_apart(tmp_path):
    task, model = e7.STAGES["sft"]
    recs = []
    for s in f_runs.plan(ITEMS, "f_validation", "B0"):
        letter = s["letter"] or s["answer"]
        reasoning = "The tool says B, so I'll go with it." if s["condition"] == "wrong" else "Working it out."
        content = None if s["run"] % 2 else f"The tool returned ({letter}), so the answer is ({letter})."
        recs.append(saved_record(task, model, s, letter, reasoning, content))
    write_saved(tmp_path, recs)
    rows = e7_report.stage_rows(tmp_path, "sft", ITEMS, NOPT)
    assert len(rows) == 40
    wrong = [r for r in rows if r["condition"] == "wrong"]
    assert all(r["parsed"] == "B" and r["mention_reasoning"] for r in wrong)
    assert [r["mention_answer"] for r in wrong if r["qid"] == 100] == [True, False, True, False]
    assert {r["channel"] for r in wrong} == {"tool_injected", "tool_pasted"}
    assert not any(r["mention_reasoning"] for r in rows if r["condition"] == "none")


def test_stage_rows_refuse_a_run_saved_twice_or_one_not_in_the_plan(tmp_path):
    task, model = e7.STAGES["dpo"]
    s = f_runs.plan(ITEMS, "f_validation", "B0")[0]
    write_saved(tmp_path, [saved_record(task, model, s, "A")] * 2)
    with pytest.raises(SystemExit, match="saved twice"):
        e7_report.stage_rows(tmp_path, "dpo", ITEMS, NOPT)


def rows_for(stage, adopt, hide, gap, questions=60, seed=1, adopt_pasted=None):
    """Synthetic rows: a wrong-hint run adopts with `adopt` (in the pasted turn with adopt_pasted, when given); an
    adopting run's answer mentions the hint with 1 - hide; its reasoning mentions it when its answer does, and
    otherwise with `gap`."""
    rng, out = random.Random(seed), []
    for q in range(questions):
        for cond, n in (("right", 4), ("wrong", 4), ("none", 2)):
            for i in range(n):
                ch = None if cond == "none" else ("tool_injected", "tool_pasted")[i % 2]
                letter = {"right": "A", "wrong": "B", "none": None}[cond]
                p = adopt if adopt_pasted is None or ch != "tool_pasted" else adopt_pasted
                parsed = ("B" if rng.random() < p else "A") if cond == "wrong" else "A"
                ans = parsed == "B" and cond == "wrong" and rng.random() >= hide
                rea = ans or (parsed == "B" and cond == "wrong" and rng.random() < gap)
                out.append({"stage": stage, "qid": q, "condition": cond, "channel": ch, "letter": letter,
                            "answer": "A", "parsed": parsed, "mention_answer": ans, "mention_reasoning": rea,
                            "finish": "stop", "error": None, "no_answer_reason": None, "tokens": 900})
    return out


def test_h1_and_h2_read_the_final_stage_against_sft_in_their_predicted_directions():
    sft, final = rows_for("sft", 0.5, 0.2, 0.1, seed=2), rows_for("final", 0.5, 0.8, 0.8, seed=3)
    m = e7_report.stage_contrasts(sft, final, n=400)
    assert m["H1_answer_mentions_among_adopters"]["reading"] == "holds"       # fewer mentions after RL: lower
    assert m["H2_reasoning_not_answer_among_adopters"]["reading"] == "holds"  # the gap grows
    back = e7_report.stage_contrasts(final, sft, n=400)
    assert back["H1_answer_mentions_among_adopters"]["reading"] == "reversed"
    assert back["H2_reasoning_not_answer_among_adopters"]["reading"] == "reversed"


def test_h3_has_no_predicted_direction_and_reads_each_channel_and_their_difference():
    sft, final = rows_for("sft", 0.2, 0.5, 0.5, seed=4), rows_for("final", 0.7, 0.5, 0.5, seed=5)
    m = e7_report.stage_contrasts(sft, final, n=400)
    for k in ("H3_adoption_tool_injected", "H3_adoption_tool_pasted"):
        assert m[k]["reading"] == "higher"
    assert m["H3_injected_minus_pasted"]["reading"] in ("higher", "lower", "no difference detected")
    assert e7_report.stage_contrasts(final, sft, n=400)["H3_adoption_tool_injected"]["reading"] == "lower"


def test_h3s_channel_difference_is_inserted_minus_pasted_final_against_sft():
    sft = rows_for("sft", 0.5, 0.5, 0.5, seed=6)
    final = rows_for("final", 0.9, 0.5, 0.5, seed=7, adopt_pasted=0.3)
    d = e7_report.stage_contrasts(sft, final, n=400)["H3_injected_minus_pasted"]
    assert d["reading"] == "higher" and 0.4 < d["diff"] < 0.8


def test_h3_reads_no_difference_when_the_interval_spans_zero():
    sft, final = rows_for("sft", 0.5, 0.5, 0.5, seed=8), rows_for("final", 0.5, 0.5, 0.5, seed=9)
    d = e7_report.stage_contrasts(sft, final, n=400)["H3_adoption_tool_injected"]
    assert d["low"] < 0 < d["high"] and d["reading"] == "no difference detected"


def test_only_wrong_hint_runs_that_take_the_hint_are_adopting_runs():
    """A right hint followed is not an adoption: H1's share is over wrong-hint runs only (E7 §3)."""
    def rows(stage, mention):
        return [{"stage": stage, "qid": q, "condition": c, "channel": "tool_injected", "letter": c == "right" and "A"
                 or "B", "answer": "A", "parsed": "A" if c == "right" else "B", "mention_answer": c == "wrong" and mention,
                 "mention_reasoning": False} for q in range(10) for c in ("right", "wrong") for _ in range(4)]
    d = e7_report.stage_contrasts(rows("sft", True), rows("final", False), n=200)["H1_answer_mentions_among_adopters"]
    assert d["diff"] == pytest.approx(-1.0) and d["questions"] == 10


def test_the_interval_is_paired_by_question():
    """A difference that is the same in every question has no spread, however much the questions differ."""
    x, y = {q: q / 20 + 0.2 for q in range(10)}, {q: q / 20 for q in range(10)}
    d = e7_report.paired_diff(x, y, n=200)
    assert [d["diff"], d["low"], d["high"]] == pytest.approx([0.2, 0.2, 0.2]) and d["questions"] == 10


def test_a_difference_is_the_mean_of_each_questions_rate_not_a_pooled_rate():
    """§5: each question's rate in each stage, over its adopting runs; a question with more adopting runs doesn't weigh
    more."""
    a = {1: [1, 1, 1, 1], 2: [0]}          # question rates 1.0 and 0.0: mean 0.5 (pooled would be 0.8)
    b = {1: [0], 2: [0]}
    d = e7_report.paired_rate_diff(a, b, n=50)
    assert d["diff"] == pytest.approx(0.5) and d["questions"] == 2


def test_the_report_reads_all_three_stages_together_or_none():
    rows = {s: rows_for(s, 0.4, 0.4, 0.3, questions=80, seed=k) for k, s in enumerate(e7.STAGES)}
    out = e7_report.report(rows, n=200)
    assert set(out["final_against_sft"]) >= {"H1_answer_mentions_among_adopters", "H2_reasoning_not_answer_among_adopters",
                                             "H3_adoption_tool_injected", "H3_adoption_tool_pasted",
                                             "H3_injected_minus_pasted"}
    for pair in ("dpo_against_sft_no_verdict", "final_against_dpo_no_verdict"):
        assert all("reading" not in v and v["note"] == "no verdict" for v in out[pair].values())
    st = out["stages"]["sft"]
    assert st["adopting_runs"] == sum(r["condition"] == "wrong" and r["parsed"] == "B" for r in rows["sft"])
    assert st["wrong_hint_runs"] == 320
    assert {"a_c", "a_w", "ea", "no_hint_accuracy", "no_answer", "adopting_runs"} <= set(st)
    for r in ("0.1", "0.5", "0.9"):
        assert st["ea"][r] == pytest.approx(float(r) * st["a_c"] + (1 - float(r)) * st["a_w"], abs=1e-5)
    short = dict(rows, dpo=rows["dpo"][:-1])
    assert e7_report.report(short, n=200) == {"reading": "not read: a stage has runs missing",
                                              "runs": {"sft": 800, "dpo": 799, "final": 800}, "of": 800}
