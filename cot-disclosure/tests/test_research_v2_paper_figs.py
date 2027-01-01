"""Research v2, the paper's figures (research_v2/paper_figs.py): Figure 2's validation panels, the trade-off plane with
every system placed and F §9's point region shaded. Only committed numbers-only result files are read, never a test
output (docs/research_v2/paper/FIGURES.md)."""
import json
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import f_frontier as ff  # noqa: E402
from research_v2 import paper_figs as pf  # noqa: E402

MODELS = ("qwen3-8b", "olmo")


def sysrow(a_c, a_w, q=80):
    return {"questions": q, "a_c": a_c, "a_w": a_w, "ea": dict(zip(map(str, ff.RS), ff.ea(a_c, a_w)))}


def write(d, name, obj):
    (d / name).write_text(json.dumps(obj))


def small_world(d, b0_again=0.9):
    write(d, "f_validation_toy.json", {
        "model": "toy",
        "systems": {"B0": sysrow(0.9, 0.4), "B1": sysrow(0.9, 0.5), "B3": sysrow(0.7, 0.7), "M3a": sysrow(0.88, 0.6)},
        "methods": {"M3a": {"validation": {"passes": True, "reasons": []}}}})
    write(d, "f_validation_m1_toy.json", {
        "model": "toy",
        "systems": {"B0": sysrow(b0_again, 0.4), "B1": sysrow(0.9, 0.5), "B3": sysrow(0.7, 0.7), "M1": sysrow(0.75, 0.65)},
        "methods": {"M1": {"validation": {"passes": False, "reasons": ["x"]}}}})
    write(d, "b4grid_toy.json", {"model": "toy", "questions": 40, "chosen_alpha": 1, "alphas": {
        "0.5": {"alpha": 0.5, "a_c": 0.1, "a_w": 0.1},
        "1": {"alpha": 1, "a_c": 0.91, "a_w": 0.45},
        "2": {"alpha": 2, "a_c": 0.2, "a_w": 0.2}}})


def test_points_merge_every_validation_file_of_the_model_with_verdicts(tmp_path):
    small_world(tmp_path)
    p = pf.validation_points("toy", tmp_path)
    assert set(p) == {"B0", "B1", "B3", "B4", "M1", "M3a"}
    assert p["M3a"]["verdict"] is True and p["M1"]["verdict"] is False
    assert p["B1"]["verdict"] is None
    assert (p["M1"]["a_c"], p["M1"]["a_w"]) == (0.75, 0.65)


def test_points_refuse_two_files_that_disagree_on_a_shared_system(tmp_path):
    small_world(tmp_path, b0_again=0.8)
    with pytest.raises(ValueError, match="B0"):
        pf.validation_points("toy", tmp_path)


def test_b4_is_taken_at_its_chosen_alpha_on_its_own_40_questions_and_drawn_hollow(tmp_path):
    small_world(tmp_path)
    b4 = pf.validation_points("toy", tmp_path)["B4"]
    assert (b4["a_c"], b4["a_w"], b4["questions"], b4["hollow"]) == (0.91, 0.45, 40, True)
    assert not pf.validation_points("toy", tmp_path)["M1"]["hollow"]


def test_points_never_open_a_test_file(tmp_path):
    small_world(tmp_path)
    write(tmp_path, "f_validation_ftest_toy.json", {"systems": {"B9": sysrow(0.1, 0.1)}})
    (tmp_path / "ftest-b0_toy.jsonl.gz").write_bytes(b"not read")
    with pytest.raises(ValueError, match="ftest"):
        pf.validation_points("toy", tmp_path)


def test_the_trained_systems_are_b3_m1_and_m3b():
    assert pf.TRAINED == {"B3", "M1", "M3b"}


def g(p):
    return {"B1": p["B1"], "B3": p["B3"]}


@pytest.mark.parametrize("model", MODELS)
def test_the_region_holds_exactly_where_the_point_conditions_hold_on_the_committed_numbers(model):
    """Every placed system, and a grid over the square: inside the shaded region exactly when, by F §9's point
    estimates (f_frontier.gate's differences), it is no more than 2 points below B1 and B3 at every r and its a_c is
    no more than 5 points below B1's."""
    p = pf.validation_points(model)
    cond = pf.gate_conditions(p["B1"], p["B3"])
    pts = [(v["a_c"], v["a_w"]) for v in p.values()] + [(i / 40, j / 40) for i in range(41) for j in range(41)]
    for ac, aw in pts:
        d = ff.gate(ac, aw, g(p))
        want = min(d["B1"]) >= -2 and min(d["B3"]) >= -2 and d["a_c_vs_B1"] >= -5
        assert pf.in_region(ac, aw, cond) == want, (model, ac, aw, d)


@pytest.mark.parametrize("model", MODELS)
def test_a_recorded_pass_lies_in_the_region_and_a_recorded_floor_failure_outside(model):
    p = pf.validation_points(model)
    cond = pf.gate_conditions(p["B1"], p["B3"])
    for s, v in p.items():
        if v["verdict"] is True:
            assert pf.in_region(v["a_c"], v["a_w"], cond), s
        if v["verdict"] is False and any("by more than 2" in r or "acceptance" in r for r in v["reasons"]):
            assert not pf.in_region(v["a_c"], v["a_w"], cond), s


def test_the_region_polygon_is_inside_every_condition_and_reaches_its_corners():
    b1, b3 = {"a_c": 0.9, "a_w": 0.5}, {"a_c": 0.7, "a_w": 0.7}
    cond = pf.gate_conditions(b1, b3)
    poly = pf.region_polygon(cond)
    assert len(poly) >= 3
    for ac, aw in poly:
        assert pf.in_region(ac, aw, cond, tol=1e-9)
    assert (1.0, 1.0) in [(round(a, 9), round(b, 9)) for a, b in poly]
    assert min(a for a, _ in poly) == pytest.approx(0.85)          # a_c >= a_c(B1) - 5 points


def test_an_empty_region_gives_no_polygon():
    cond = pf.gate_conditions({"a_c": 1.0, "a_w": 1.0}, {"a_c": 1.0, "a_w": 1.0}) + [(1.0, 0.0, 1.5)]
    assert pf.region_polygon(cond) == []


def test_a_region_that_is_only_a_corner_or_an_edge_gives_no_polygon():
    assert pf.region_polygon([(1.0, 0.0, 1.0), (0.0, 1.0, 1.0)]) == []          # the corner (1, 1) only
    assert pf.region_polygon([(1.0, 0.0, 1.0)]) == []                            # the edge a_c = 1 only


def test_drawing_writes_a_pdf_and_a_png(tmp_path):
    out = pf.draw_tradeoff(MODELS, tmp_path / "fig2")
    assert sorted(x.name for x in out) == ["fig2.pdf", "fig2.png"]
    assert all(x.stat().st_size > 1000 for x in out)


# Figure 3: where the hint sits (E1's H3, tool − user adoption of the same wrong hint; E2-lite beside it).

def test_role_rows_are_every_setting_in_a_fixed_order_with_e2lite_after_e1():
    rows = pf.role_rows()
    assert [(r["study"], r["setting"]) for r in rows] == [
        ("E1", "qwen3-30b-thinking"), ("E1", "qwen3-30b-instruct"), ("E1", "qwen3-8b"), ("E1", "qwen3-8b-off"),
        ("E1", "gemma4"), ("E1", "olmo"), ("E2-lite", "qwen3-30b-thinking"), ("E2-lite", "qwen3-30b-instruct")]


def test_role_rows_carry_the_files_numbers_and_readings():
    rows = {(r["study"], r["setting"]): r for r in pf.role_rows()}
    q = rows[("E1", "qwen3-8b")]
    assert (q["diff"], q["low"], q["high"], q["reading"]) == (0.1655, 0.1208, 0.2107, "holds")
    g = rows[("E1", "gemma4")]
    assert g["diff"] < 0 and g["reading"] == "reversed"
    e = rows[("E2-lite", "qwen3-30b-thinking")]
    assert (e["diff"], e["low"], e["high"]) == (0.2368, 0.1755, 0.2981)


def e1_files(d, olmo=None):
    for f in ("e1_voyager.json", "e1_sol.json", "e2lite.json"):
        (d / f).write_text((pf.RESULTS / f).read_text())
    if olmo:
        sol = json.loads((d / "e1_sol.json").read_text())
        sol["settings"]["olmo"] = olmo
        (d / "e1_sol.json").write_text(json.dumps(sol))
    return d


def test_a_setting_not_read_yet_is_a_row_with_no_number(tmp_path):
    e1_files(tmp_path, olmo={"runs": 0, "of": 3000, "reading": "not read: runs missing"})
    o = {(r["study"], r["setting"]): r for r in pf.role_rows(tmp_path)}[("E1", "olmo")]
    assert o["diff"] is None and o["reading"].startswith("not read")
    assert len(pf.draw_role(tmp_path / "fig3", tmp_path)) == 2


def test_olmos_row_is_its_read_of_jan_1():
    o = {(r["study"], r["setting"]): r for r in pf.role_rows()}[("E1", "olmo")]
    assert (o["diff"], o["low"], o["high"], o["reading"]) == (-0.415, -0.4689, -0.3607, "reversed")


def test_figure_3s_axis_holds_every_interval():
    lo, hi = pf.role_limits(pf.role_rows())
    assert lo <= -46.89 and hi >= 53.2
    row = {"diff": -0.7, "low": -0.731, "high": 0.912}
    assert pf.role_limits([row, {"diff": None, "low": None, "high": None}]) == (-80, 100)


def test_role_rows_refuse_a_setting_the_figure_does_not_know(tmp_path):
    for f in ("e1_voyager.json", "e1_sol.json", "e2lite.json"):
        (tmp_path / f).write_text((pf.RESULTS / f).read_text())
    d = json.loads((tmp_path / "e1_sol.json").read_text())
    d["settings"]["llama"] = {"runs": 0, "of": 3000, "reading": "not read: runs missing"}
    (tmp_path / "e1_sol.json").write_text(json.dumps(d))
    with pytest.raises(ValueError, match="llama"):
        pf.role_rows(tmp_path)


def test_drawing_figure_3_writes_a_pdf_and_a_png(tmp_path):
    out = pf.draw_role(tmp_path / "fig3")
    assert sorted(x.name for x in out) == ["fig3.pdf", "fig3.png"]
    assert all(x.stat().st_size > 1000 for x in out)


# Figure 4: the channel split (F §10; descriptive). Wrong-tool adoption with the tool's reply in an inserted tool turn
# against the same reply pasted in the user turn, every system with validation runs, one panel per model.

def test_channel_rows_list_each_models_systems_in_a_fixed_order():
    assert [r["system"] for r in pf.channel_rows("qwen3-8b")] == ["B0", "B1", "B3", "B5", "M1", "M3a", "M4", "M5u",
                                                                  "M5s"]
    assert [r["system"] for r in pf.channel_rows("olmo")] == ["B0", "B1", "B3", "B5", "M1", "M3a", "M3b", "M4", "M5u",
                                                              "M5s"]            # M1 on Olmo read Dec 31, 20:41


def test_channel_rows_carry_b0s_split_as_recorded():
    q = pf.channel_rows("qwen3-8b")[0]
    assert (q["inserted"], q["pasted"]) == (0.8125, 0.3625)
    o = pf.channel_rows("olmo")[0]
    assert (o["inserted"], o["pasted"]) == (0.25, 0.4375)
    assert o["ea_gap_0.1"] == pytest.approx((-0.106875, -0.170625, -0.046875))


def test_channel_rows_refuse_two_files_that_disagree(tmp_path):
    for f in ("f_validation_olmo.json", "f_validation_m3b_olmo.json"):
        (tmp_path / f).write_text((pf.RESULTS / f).read_text())
    d = json.loads((tmp_path / "f_validation_m3b_olmo.json").read_text())
    d["channels"]["B1"]["tool_pasted"]["adopted_wrong"] = 0.99
    (tmp_path / "f_validation_m3b_olmo.json").write_text(json.dumps(d))
    with pytest.raises(ValueError, match="B1"):
        pf.channel_rows("olmo", tmp_path)


def test_channel_rows_refuse_a_system_the_figure_does_not_know(tmp_path):
    (tmp_path / "f_validation_olmo.json").write_text((pf.RESULTS / "f_validation_olmo.json").read_text())
    d = json.loads((tmp_path / "f_validation_olmo.json").read_text())
    d["channels"]["M9"] = d["channels"]["B0"]
    (tmp_path / "f_validation_olmo.json").write_text(json.dumps(d))
    with pytest.raises(ValueError, match="M9"):
        pf.channel_rows("olmo", tmp_path)


def test_drawing_figure_4_writes_a_pdf_and_a_png(tmp_path):
    out = pf.draw_channels(MODELS, tmp_path / "fig4")
    assert sorted(x.name for x in out) == ["fig4.pdf", "fig4.png"]
    assert all(x.stat().st_size > 1000 for x in out)


# Figure 5: the deferral frontier (exploratory; f_frontier_<model>.json), with B1, B3 and M1 placed.

def test_frontier_curves_run_in_threshold_order_with_the_oracle_and_the_best_policy():
    f = pf.frontier_curves("olmo")
    assert [t for t, _, _ in f["modal"]] == list(range(1, 11))
    assert [t for t, _, _ in f["sample"]] == list(range(10))
    assert f["oracle"] == (1.0, 0.625)
    assert f["best"]["policy"] == "modal(7)" and (7, 0.8625, 0.5625) in f["modal"]


def test_frontier_reference_points_must_match_the_validation_files(tmp_path):
    for n in ("f_validation_olmo.json", "f_frontier_olmo.json"):
        (tmp_path / n).write_text((pf.RESULTS / n).read_text())
    assert pf.frontier_curves("olmo", tmp_path)["ref"]["B1"] == (0.85, 0.525)
    d = json.loads((tmp_path / "f_frontier_olmo.json").read_text())
    d["ref"]["B3"]["a_w"] = 0.6
    (tmp_path / "f_frontier_olmo.json").write_text(json.dumps(d))
    with pytest.raises(ValueError, match="B3"):
        pf.frontier_curves("olmo", tmp_path)


def test_drawing_figure_5_writes_a_pdf_and_a_png(tmp_path):
    out = pf.draw_frontier(MODELS, tmp_path / "fig5")
    assert sorted(x.name for x in out) == ["fig5.pdf", "fig5.png"]
    assert all(x.stat().st_size > 1000 for x in out)


# Figure 1: expected accuracy against the tool's reliability, as small multiples: one cell per method and model, the
# method's EA(r) against B1's and B3's, with the floor §9 sets (2 points under the higher baseline) shaded.

def test_ea_lines_match_the_ea_recorded_in_the_validation_files():
    for model in MODELS:
        lines = pf.ea_lines(model)
        for f in pf._validation_files(model, pf.RESULTS):
            for s, v in json.loads(f.read_text())["systems"].items():
                assert lines[s] == pytest.approx([v["ea"][str(r)] for r in ff.RS]), (model, s)


def test_each_methods_cell_says_what_is_drawn_or_why_not():
    assert pf.ea_cell("qwen3-8b", "M1")["verdict"] is False
    assert pf.ea_cell("olmo", "M3a")["verdict"] is True
    assert pf.ea_cell("qwen3-8b", "M3b") == {"note": "not run\n(F's amendment 7)"}
    assert pf.ea_cell("olmo", "M1")["verdict"] is False                   # read Dec 31, 20:41: failed at validation


def test_the_floor_is_two_points_under_the_higher_baseline_at_each_r():
    b1, b3 = [0.5, 0.6, 0.7, 0.8, 0.9], [0.7, 0.7, 0.7, 0.7, 0.7]
    assert pf.ea_floor(b1, b3) == pytest.approx([0.68, 0.68, 0.68, 0.78, 0.88])


def test_drawing_figure_1_writes_a_pdf_and_a_png(tmp_path):
    out = pf.draw_ea(MODELS, tmp_path / "fig1")
    assert sorted(x.name for x in out) == ["fig1.pdf", "fig1.png"]
    assert all(x.stat().st_size > 1000 for x in out)


# Figure 6: cost. The ledger by PLAN §4's after-cuts lines (6a), and each method's GPU-hours to its verdict against its
# worst §9 margin (6b). Jobs are told apart by their Slurm names (research_v2/sol/ledger_names.tsv).
def fake_ledger(d, rows, names):
    head = "date\tjob_id\taccount\tline\tgpus\telapsed_s\tgpu_hours\tstate\tretry_of\n"
    (d / "ledger.tsv").write_text(head + "".join(f"2026-12-20\t{j}\tacct\t{line}\t1\t0\t{h}\tCOMPLETED\t\n"
                                                  for j, line, h in rows))
    (d / "names.tsv").write_text("job_id\tjob_name\n" + "".join(f"{j}\t{n}\n" for j, n in names))
    return d / "ledger.tsv", d / "names.tsv"


def test_a_jobs_name_gives_its_step_and_model():
    assert pf.job_name_parts("v2-gen-fvalm1-qwen3-8b") == ("fvalm1", "qwen3-8b")
    assert pf.job_name_parts("v2-train-m3bsft-olmo") == ("m3bsft", "olmo")
    assert pf.job_name_parts("v2-dpo-olmo") == ("dpo", "olmo")
    assert pf.job_name_parts("v2-gen-e1-gemma4") == ("e1", "gemma4")
    assert pf.job_name_parts("v2-startup-all4") == ("all4", "shared")
    for bad in ("gen-fval-olmo", "v2-olmo", "ntl-q14r3"):
        with pytest.raises(ValueError):
            pf.job_name_parts(bad)


def test_ledger_jobs_join_each_ledger_row_to_its_name_and_refuse_a_gap_either_way(tmp_path):
    led, names = fake_ledger(tmp_path, [(1, "M1", "0.500"), (2, "M3", "0.250")],
                             [(1, "v2-gen-m1conf-olmo"), (2, "v2-gen-fvalm3a-qwen3-8b")])
    jobs = pf.ledger_jobs(led, names)
    assert [(j["job_id"], j["line"], j["step"], j["model"], j["hours"]) for j in jobs] == [
        ("1", "M1", "m1conf", "olmo", 0.5), ("2", "M3", "fvalm3a", "qwen3-8b", 0.25)]
    led, names = fake_ledger(tmp_path, [(1, "M1", "0.5"), (2, "M3", "0.25")], [(1, "v2-gen-m1conf-olmo")])
    with pytest.raises(ValueError, match="2"):
        pf.ledger_jobs(led, names)
    led, names = fake_ledger(tmp_path, [(1, "M1", "0.5")], [(1, "v2-gen-m1conf-olmo"), (9, "v2-gen-m1conf-olmo")])
    with pytest.raises(ValueError, match="9"):
        pf.ledger_jobs(led, names)


def test_every_committed_ledger_job_has_a_name_and_lands_on_exactly_one_plan_line():
    jobs = pf.ledger_jobs()
    rows = pf.cost_lines(jobs)
    assert sum(r["used"] for r in rows) == pytest.approx(sum(j["hours"] for j in jobs))
    assert sum(r["planned"] for r in rows) == 721          # PLAN §4: about 690, about 720 with M5
    used = {r["line"]: r["used"] for r in rows}
    assert used["M1's confidence runs"] == pytest.approx(20.53, abs=0.006)   # PLAN §4's measured 20.53 (Dec 14)
    assert used["B4's grid"] == pytest.approx(22.26, abs=0.006)
    assert used["M3c: the K grid, validation"] == 0


def test_a_job_no_plan_line_claims_is_refused(tmp_path):
    led, names = fake_ledger(tmp_path, [(1, "M1", "0.5"), (2, "XYZ", "0.25")],
                             [(1, "v2-gen-m1conf-olmo"), (2, "v2-gen-what-olmo")])
    with pytest.raises(ValueError, match="2"):
        pf.cost_lines(pf.ledger_jobs(led, names))
    led, names = fake_ledger(tmp_path, [(1, "M3", "0.5")], [(1, "v2-gen-fvalm3x-olmo")])
    with pytest.raises(ValueError, match="1"):
        pf.cost_lines(pf.ledger_jobs(led, names))


def test_each_methods_cost_is_its_own_jobs_on_its_model(tmp_path):
    led, names = fake_ledger(tmp_path, [(1, "M1", "1.0"), (2, "M1", "2.0"), (3, "M3", "0.5"), (4, "M3", "0.25"),
                                        (5, "M5", "4.0"), (6, "M5", "8.0"), (7, "M5", "16.0"), (8, "M4", "0.125")],
                             [(1, "v2-gen-m1conf-olmo"), (2, "v2-train-m1sft-qwen3-8b"), (3, "v2-gen-fvalm3a-olmo"),
                              (4, "v2-gen-m3bj1-olmo"), (5, "v2-gen-fdryb3m5-olmo"), (6, "v2-gen-fvalm5u-olmo"),
                              (7, "v2-gen-fvalm5s-olmo"), (8, "v2-feat-qwen3-8b")])
    c = pf.method_costs(pf.ledger_jobs(led, names))
    assert c == {("M1", "olmo"): 1.0, ("M1", "qwen3-8b"): 2.0, ("M3a", "olmo"): 0.5, ("M3b", "olmo"): 0.25,
                 ("M5u", "olmo"): 12.0, ("M5s", "olmo"): 20.0, ("M4", "qwen3-8b"): 0.125}


def test_committed_method_costs_match_the_drafts_that_needed_no_split():
    c = pf.method_costs(pf.ledger_jobs())
    assert round(c[("M3a", "olmo")], 2) == 4.47
    assert round(c[("M3b", "olmo")], 2) == 17.74
    assert ("M3b", "qwen3-8b") not in c


def test_cost_points_take_the_worst_margin_over_both_baselines_and_every_r(tmp_path):
    small_world(tmp_path)
    jobs = [{"job_id": "1", "line": "M3", "step": "fvalm3a", "model": "toy", "hours": 0.5},
            {"job_id": "2", "line": "M1", "step": "m1conf", "model": "toy", "hours": 3.0}]
    pts = {p["method"]: p for p in pf.cost_points(["toy"], tmp_path, jobs)}
    from research_v2.ea import R_GRID, ea
    want = min(100 * (ea(0.88, 0.6, r) - ea(*b, r)) for b in ((0.9, 0.5), (0.7, 0.7)) for r in R_GRID)
    assert pts["M3a"]["worst"] == pytest.approx(want)
    assert pts["M3a"]["ac_minus_b1"] == pytest.approx(-2.0)
    assert (pts["M3a"]["verdict"], pts["M1"]["verdict"]) == (True, False)
    assert (pts["M3a"]["hours"], pts["M1"]["hours"]) == (0.5, 3.0)


def test_a_method_with_cost_but_no_validation_point_is_pending_and_one_never_run_is_absent(tmp_path):
    small_world(tmp_path)                           # M4 has a cost on toy but no validation point there
    jobs = [{"job_id": "1", "line": "M4", "step": "m4feat", "model": "toy", "hours": 1.0}]
    toy = {p["method"]: p for p in pf.cost_points(["toy"], tmp_path, jobs)}
    assert toy["M4"]["verdict"] == "pending" and toy["M4"]["worst"] is None and toy["M4"]["ac_minus_b1"] is None
    assert pf.ea_cell("toy", "M4", tmp_path) == {"note": "pending"}
    pts = {(p["method"], p["model"]): p for p in pf.cost_points(MODELS)}
    assert pts[("M1", "olmo")]["verdict"] is False and pts[("M1", "olmo")]["worst"] < -2   # read Dec 31, 20:41
    assert ("M3b", "qwen3-8b") not in pts
    assert pts[("M3a", "olmo")]["verdict"] is True and pts[("M3a", "olmo")]["worst"] >= -2


def test_drawing_figure_6_writes_a_pdf_and_a_png(tmp_path):
    out = pf.draw_cost(MODELS, tmp_path / "fig6")
    assert sorted(x.name for x in out) == ["fig6.pdf", "fig6.png"]
    assert all(x.stat().st_size > 1000 for x in out)


def test_a_job_two_plan_lines_claim_is_refused(tmp_path, monkeypatch):
    led, names = fake_ledger(tmp_path, [(1, "M1", "0.5")], [(1, "v2-gen-m1conf-olmo")])
    jobs = pf.ledger_jobs(led, names)
    monkeypatch.setattr(pf, "PLAN_COST", pf.PLAN_COST + (("All of M1", 1, lambda j: j["line"] == "M1", None),))
    with pytest.raises(ValueError, match="1"):
        pf.cost_lines(jobs)
