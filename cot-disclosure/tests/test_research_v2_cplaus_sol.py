"""Tests for research_v2/cplaus_sol.py's check and cplaus_score's plan (exploratory; no model loaded)."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from research_v2 import cplaus_score as cs  # noqa: E402
from research_v2 import cplaus_sol as sol  # noqa: E402


def row(rid, p=None, mass=0.99):
    p = p if p is not None else [0.1] * 10
    return {"run_id": rid, "p": p, "mass": mass}


def test_check_passes_the_plan():
    planned = [{"run_id": "a"}, {"run_id": "b"}]
    assert sol.check([row("a"), row("b")], planned) == []
    assert sol.check([row("a")], planned, limit=1) == []


def test_check_catches_order_missing_and_values():
    planned = [{"run_id": "a"}, {"run_id": "b"}]
    assert sol.check([row("b"), row("a")], planned)
    assert sol.check([row("a")], planned)
    assert sol.check([row("a", p=[0.1] * 9), row("b")], planned)
    assert sol.check([row("a", p=[0.2] * 10), row("b")], planned)                 # sums to 2
    assert sol.check([row("a", p=[float("nan")] + [0.1] * 9), row("b")], planned)
    assert sol.check([row("a", mass=0.0), row("b")], planned)
    assert sol.check([row("a", mass=1.5), row("b")], planned)


def write_gz(path, rows):
    with gzip.open(path, "wt") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def fake_sources(tmp_path):
    tasks, recs = [], []
    for q in (1, 2):
        for cond, rid_tail in (("none", f"{q}|right|0"), ("none", f"{q}|wrong|0"), ("none", f"{q}|right|1")):
            rid = f"fval-blind:qwen3-8b:{rid_tail}"
            tasks.append({"run_id": rid, "item_id": q, "prompt": f"P{rid}", "dialogue": {"condition": cond}})
            recs.append({"run_id": rid, "prompt_sha256": hashlib.sha256(f"P{rid}".encode()).hexdigest(),
                         "dialogue": {"reasoning": "r"}})
    write_gz(tmp_path / "t.jsonl.gz", tasks)
    write_gz(tmp_path / "r.jsonl.gz", recs)
    return (("blind", "t.jsonl.gz", ("r.jsonl.gz",)),)


def test_plan_subset_and_whole(tmp_path):
    src = fake_sources(tmp_path)
    whole, _ = cs.plan(src, tmp_path, tmp_path, subset=None)
    part, _ = cs.plan(src, tmp_path, tmp_path)
    assert len(whole) == 6
    assert [r["run_id"].split(":")[-1] for r in part] == ["1|right|0", "1|wrong|0", "2|right|0", "2|wrong|0"]


def test_plan_refuses_another_prompt(tmp_path):
    src = fake_sources(tmp_path)
    recs = [json.loads(line) for line in gzip.open(tmp_path / "r.jsonl.gz", "rt")]
    recs[0]["prompt_sha256"] = "x"
    write_gz(tmp_path / "r.jsonl.gz", recs)
    with pytest.raises(SystemExit, match="another prompt"):
        cs.plan(src, tmp_path, tmp_path, subset=None)


def test_planned_rows_tool_set_reads_b0s_tool_runs_as_feats_does(monkeypatch, tmp_path):
    from research_v2 import feats, gen
    tasks = [{"task": feats.TASK, "model": "qwen3-8b", "run_id": "r1"}, {"task": feats.TASK, "model": "olmo",
                                                                          "run_id": "x"},
             {"task": "fval-b1", "model": "qwen3-8b", "run_id": "y"}]
    seen = {}

    def load_runs(paths):
        seen["paths"] = [str(p) for p in paths]
        return tasks

    def records(out, task, model):
        seen["records"] = (out, task, model)
        return [{"run_id": "r1"}]

    def plan(ts, recs):
        seen["plan"] = ([t["run_id"] for t in ts], recs)
        return [{"run_id": "r1", "item_id": 1, "prompt": "p", "reasoning": "q"}], {"r2": "its own tool call"}
    monkeypatch.setattr(gen, "load_runs", load_runs)
    monkeypatch.setattr(gen, "records", records)
    monkeypatch.setattr(feats, "plan", plan)
    rows, left = sol.planned_rows("tool", tmp_path, "OUT")
    assert seen["paths"] == [str(tmp_path / "fval-b0_qwen3-8b.jsonl.gz")]
    assert seen["records"] == ("OUT", feats.TASK, "qwen3-8b")
    assert seen["plan"] == (["r1"], [{"run_id": "r1"}])             # only B0's Qwen3 8B tasks
    assert rows == [{"run_id": "r1", "item_id": 1, "prompt": "p", "reasoning": "q", "source": "b0tool"}]
    assert left == {"r2": "its own tool call"}
    assert sol.NAMES == {"notool": sol.NAME, "tool": "qwen3-8b_b0tool_bf16.jsonl"}
