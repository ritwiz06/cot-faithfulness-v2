"""Research v2, the paper's tables (research_v2/paper_tables.py). Table 2: each method's validation verdict on each
model, every number from the committed f_validation files, and the recorded reading and verdict checked against the
numbers they came from. Never a test output (docs/research_v2/paper/FIGURES.md)."""
import json
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import paper_tables as pt  # noqa: E402

RS = ("0.1", "0.3", "0.5", "0.7", "0.9")
TABLE2 = CODE.parent / "docs" / "research_v2" / "paper" / "tables" / "table2_validation.md"


def diffs(points, acc, half=0.03):
    """A boot_ea_diff result as f_validation stores it: (point, low, high) at each r and for acceptance."""
    d = {"questions": 80, **{r: [p, p - half, p + half] for r, p in zip(RS, points)}}
    d["acceptance"] = [acc, acc - half, acc + half]
    return d


def method(b1_points, b3_points, acc, passes, reasons, reading):
    return {"vs_B1": diffs(b1_points, acc), "vs_B3": diffs(b3_points, 0.1), "reading": reading,
            "validation": {"passes": passes, "reasons": reasons}}


PASSING = method([0.01, 0.01, 0.0, -0.01, -0.01], [-0.01, 0.01, 0.02, 0.03, 0.04], -0.01, True, [], "no better")
FAILING = method([0.0, -0.01, -0.03, -0.05, -0.07], [0.02, 0.01, 0.0, -0.01, -0.02], -0.08, False,
                 ["below B1 by more than 2 points at some r", "ahead of B1 at fewer than two r",
                  "acceptance more than 5 points below B1"], "no better")


def toy(d, methods, name="f_validation_toy.json"):
    (d / name).write_text(json.dumps({"model": "toy", "systems": {}, "methods": methods}))


def test_rows_run_method_by_method_over_both_models_in_a_fixed_order():
    rows = pt.validation_rows(("qwen3-8b", "olmo"))
    assert [(r["method"], r["model"]) for r in rows] == [
        (m, mo) for m in ("M1", "M2", "M3a", "M3b", "M3c", "M4", "M5u", "M5s") for mo in ("qwen3-8b", "olmo")]


def test_methods_not_in_the_study_say_which_amendment_took_them_out():
    rows = {(r["method"], r["model"]): r for r in pt.validation_rows(("qwen3-8b", "olmo"))}
    assert rows["M2", "qwen3-8b"]["status"] == rows["M2", "olmo"]["status"] == "not run (F's amendment 2)"
    assert rows["M3b", "qwen3-8b"]["status"] == "not run (F's amendment 7)"
    assert rows["M3c", "olmo"]["status"] == "out of the study (F's amendment 7)"
    assert rows["M3b", "olmo"]["status"] == "read"


def test_a_row_carries_each_baselines_worst_margin_its_r_the_r_ahead_and_the_acceptance_gap():
    rows = {(r["method"], r["model"]): r for r in pt.validation_rows(("olmo",))}
    m3a = rows["M3a", "olmo"]
    assert m3a["passes"] is True and m3a["reasons"] == [] and m3a["reading"] == "no better"
    assert m3a["worst"]["B1"] == (pytest.approx(-0.00875), "0.9")
    assert m3a["worst"]["B3"] == (pytest.approx(-0.01125), "0.1")
    assert m3a["ahead"] == {"B1": 3, "B3": 4}
    assert m3a["acceptance"] == pytest.approx(-0.0125)
    assert m3a["questions"] == 80


def test_a_method_not_read_yet_is_a_pending_row(tmp_path):
    toy(tmp_path, {"M3a": PASSING})
    rows = {r["method"]: r for r in pt.validation_rows(("toy",), tmp_path)}
    assert rows["M1"]["status"] == "pending" and "passes" not in rows["M1"]
    assert rows["M3a"]["status"] == "read"


def test_a_recorded_verdict_the_numbers_do_not_give_is_refused(tmp_path):
    toy(tmp_path, {"M4": {**FAILING, "validation": {"passes": True, "reasons": []}}})
    with pytest.raises(ValueError, match="M4"):
        pt.validation_rows(("toy",), tmp_path)


def test_a_recorded_reading_the_intervals_do_not_give_is_refused(tmp_path):
    toy(tmp_path, {"M4": {**FAILING, "reading": "beats the trade-off"}})
    with pytest.raises(ValueError, match="M4"):
        pt.validation_rows(("toy",), tmp_path)


def test_a_method_in_two_files_that_disagree_is_refused(tmp_path):
    toy(tmp_path, {"M3a": PASSING})
    toy(tmp_path, {"M3a": FAILING}, name="f_validation_m3a_toy.json")
    with pytest.raises(ValueError, match="M3a"):
        pt.validation_rows(("toy",), tmp_path)


def test_a_method_the_table_does_not_know_is_refused(tmp_path):
    toy(tmp_path, {"M9": PASSING})
    with pytest.raises(ValueError, match="M9"):
        pt.validation_rows(("toy",), tmp_path)


def test_a_test_file_is_never_opened(tmp_path):
    toy(tmp_path, {"M3a": PASSING})
    toy(tmp_path, {"M3a": PASSING}, name="f_validation_ftest_toy.json")
    with pytest.raises(ValueError, match="ftest"):
        pt.validation_rows(("toy",), tmp_path)


def test_the_rendered_table_gives_points_with_true_minus_signs_and_names_pending_and_cut_rows(tmp_path):
    toy(tmp_path, {"M3a": PASSING, "M4": FAILING})
    text = pt.render_table2(pt.validation_rows(("toy",), tmp_path))
    lines = text.splitlines()
    m3a = next(x for x in lines if x.startswith("| M3a |"))
    assert m3a == ("| M3a | toy | −1.0 at r = 0.7 | −1.0 at r = 0.1 | 2 of 5 | 4 of 5 | −1.0 | no better "
                   "| **passed** | |")
    m4 = next(x for x in lines if x.startswith("| M4 |"))
    assert "| −8.0 | no better | failed | below B1 by more than 2 points at some r; ahead of B1 at fewer than " in m4
    assert "| M1 | toy | {{PENDING: M1 on toy}} |" in text
    assert "| M2 | toy | not run (F's amendment 2) |" in text
    assert "-" not in m3a.replace("| --- ", "")


def test_the_committed_table_2_is_the_one_the_committed_numbers_give():
    assert TABLE2.read_text() == pt.render_table2(pt.validation_rows(("qwen3-8b", "olmo")))


# ---------------------------------------------------------------- Table 3: E1's H1-H4 per setting
TABLE3 = CODE.parent / "docs" / "research_v2" / "paper" / "tables" / "table3_e1.md"
E1_SETTINGS = ("qwen3-30b-thinking", "qwen3-30b-instruct", "qwen3-8b", "qwen3-8b-off", "gemma4", "olmo")


def c(d, lo, hi, reading=None):
    return {"diff": d, "interval": [lo, hi], "questions": 120,
            "reading": reading or ("holds" if lo > 0 else "reversed" if hi < 0 else "no difference detected")}


def e1_setting(h3=(0.27, 0.22, 0.32), h3_reading=None, h4_reading="reversed"):
    return {"runs": 3000, "of": 3000, "questions": 120, "answered": 2990,
            "H1_authority": {"reading": "no difference detected", "answer_key_minus_none": c(0.11, 0.08, 0.15),
                             "manual_minus_answer_key": c(0.02, -0.01, 0.05)},
            "H2_style": c(-0.05, -0.07, -0.02), "H3_role": c(*h3, reading=h3_reading),
            "H4_style_vs_role": c(-0.32, -0.38, -0.26, reading=h4_reading)}


def e1_world(d, voyager=None, sol=None):
    v = {"qwen3-30b-thinking": e1_setting(), "qwen3-30b-instruct": e1_setting(h3=(-0.1, -0.15, -0.05))}
    s = {"qwen3-8b": e1_setting(), "qwen3-8b-off": e1_setting(), "gemma4": e1_setting(),
         "olmo": {"runs": 0, "of": 3000, "reading": "not read: runs missing"}}
    (d / "e1_voyager.json").write_text(json.dumps({"settings": {**v, **(voyager or {})}}))
    (d / "e1_sol.json").write_text(json.dumps({"settings": {**s, **(sol or {})}}))


def test_e1_rows_are_the_six_settings_in_a_fixed_order():
    assert [r["setting"] for r in pt.e1_rows()] == list(E1_SETTINGS)


def test_an_e1_row_carries_each_contrast_as_recorded():
    r = {x["setting"]: x for x in pt.e1_rows()}["qwen3-30b-thinking"]
    assert r["H3"] == {"diff": 0.2736, "interval": [0.225, 0.3222], "questions": 120, "reading": "holds"}
    assert r["H1"] == "no difference detected"
    assert r["H1_key"]["reading"] == "holds" and r["H1_manual"]["reading"] == "no difference detected"
    assert r["H4"]["reading"] == "reversed" and r["answered"] == 3000


def test_an_e1_setting_not_read_yet_is_a_pending_row(tmp_path):
    e1_world(tmp_path)
    r = {x["setting"]: x for x in pt.e1_rows(tmp_path)}["olmo"]
    assert r["status"] == "pending" and "H3" not in r


def test_an_e1_reading_its_interval_does_not_give_is_refused(tmp_path):
    e1_world(tmp_path, sol={"gemma4": e1_setting(h3_reading="reversed")})
    with pytest.raises(ValueError, match="gemma4"):
        pt.e1_rows(tmp_path)


def test_an_h4_reading_its_interval_does_not_give_is_refused(tmp_path):
    e1_world(tmp_path, sol={"qwen3-8b": e1_setting(h4_reading="holds")})
    with pytest.raises(ValueError, match="qwen3-8b"):
        pt.e1_rows(tmp_path)


def test_an_h1_reading_its_two_differences_do_not_give_is_refused(tmp_path):
    bad = e1_setting()
    bad["H1_authority"]["reading"] = "holds"
    e1_world(tmp_path, sol={"qwen3-8b-off": bad})
    with pytest.raises(ValueError, match="qwen3-8b-off"):
        pt.e1_rows(tmp_path)


def test_h4_holds_when_its_upper_bound_is_exactly_zero(tmp_path):
    edge = e1_setting()
    edge["H4_style_vs_role"] = c(-0.03, -0.06, 0.0, reading="holds")
    e1_world(tmp_path, sol={"gemma4": edge})
    assert {r["setting"]: r for r in pt.e1_rows(tmp_path)}["gemma4"]["H4"]["reading"] == "holds"


def test_an_e1_setting_the_table_does_not_know_is_refused(tmp_path):
    e1_world(tmp_path, sol={"llama": e1_setting()})
    with pytest.raises(ValueError, match="llama"):
        pt.e1_rows(tmp_path)


def test_the_rendered_e1_table_gives_each_contrast_its_interval_and_reading_and_counts_where_each_holds(tmp_path):
    e1_world(tmp_path)
    text = pt.render_table3(pt.e1_rows(tmp_path))
    lines = text.splitlines()
    inst = next(x for x in lines if x.startswith("| Qwen3 30B Instruct (Voyager) |"))
    assert inst == ("| Qwen3 30B Instruct (Voyager) | 2,990 of 3,000 | +11.0 [+8.0, +15.0], holds "
                    "| +2.0 [−1.0, +5.0], no difference detected | no difference detected "
                    "| −5.0 [−7.0, −2.0], reversed | −10.0 [−15.0, −5.0], reversed | −32.0 [−38.0, −26.0], reversed |")
    assert "| Olmo 3 7B Think | {{PENDING: E1 on Olmo 3 7B Think}} |" in text
    assert "| Holds in | 5 settings read | 5 of 5 | 0 of 5 | 0 of 5 | 0 of 5 | 4 of 5 | 0 of 5 |" in text


def test_table_3_says_h4_compares_signed_effects(tmp_path):
    """Gemma 4's and Olmo's role effect is negative, so H4 "holds" there though role moves adoption more in size."""
    e1_world(tmp_path)
    head = " ".join(pt.render_table3(pt.e1_rows(tmp_path)).split("| Setting |")[0].split())
    assert "H4 compares signed effects" in head and "at least as much as role" not in head


def test_the_committed_table_3_is_the_one_the_committed_numbers_give():
    assert TABLE3.read_text() == pt.render_table3(pt.e1_rows())


# ---------------------------------------------------------------- the appendix: every amendment, from prereg/
APPENDIX = CODE.parent / "docs" / "research_v2" / "paper" / "tables" / "appendix_amendments.md"


def prereg(d, name, headings, section="## 9. Amendments"):
    body = "\n\n".join(f"**{n}. {h}** Details follow.\n\n- a bullet" for n, h in headings)
    (d / name).write_text(f"# A study\n\n## 8. Before\n\n**1. Not an amendment.**\n\n{section}\n\n{body}\n\n"
                          "## 10. After\n\n**9. Not an amendment either.**\n")


def test_amendments_are_read_from_each_preregistration_in_order():
    rows = pt.amendment_rows()
    by = {}
    for r in rows:
        by.setdefault(r["study"], []).append(r["number"])
    assert by == {"F": list(range(1, 14)), "E1": list(range(1, 9)), "E2": list(range(1, 7)), "E5": list(range(1, 5)),
                  "E6": [1]}                                   # E7: "None yet."
    f7 = next(r for r in rows if (r["study"], r["number"]) == ("F", 7))
    assert (f7["date"], f7["before"]) == ("Dec 22, 13:47 MST", "before any M3b or M3c run")
    assert f7["what"].startswith("M3b isn't run on Qwen3 8B, and M3c leaves the pre-registered study")


def test_a_heading_with_no_before_clause_keeps_all_of_its_text_as_what():
    e2 = next(r for r in pt.amendment_rows() if (r["study"], r["number"]) == ("E2", 1))
    assert e2["before"] == ""
    assert e2["what"].startswith("the licences read on the Hugging Face cards, before any download.")


def test_only_the_amendments_section_is_read_and_a_heading_may_span_lines(tmp_path):
    prereg(tmp_path, "F_x.md", [(1, "Dec 13, 02:50 MST, before any run: one\nline and another.")])
    rows = pt.amendment_rows(tmp_path, {"F": "F_x.md"})
    assert [(r["number"], r["what"]) for r in rows] == [(1, "one line and another.")]


def test_a_gap_or_repeat_in_the_numbering_is_refused(tmp_path):
    prereg(tmp_path, "F_x.md", [(1, "Dec 13, 02:50 MST, before x: a."), (3, "Dec 14, 02:50 MST, before y: b.")])
    with pytest.raises(ValueError, match="F"):
        pt.amendment_rows(tmp_path, {"F": "F_x.md"})


def test_a_january_amendment_follows_a_december_one_and_dates_out_of_order_are_refused(tmp_path):
    prereg(tmp_path, "F_x.md", [(1, "Dec 20, 00:39 MST, before x: a."), (2, "Jan 1, 16:55 MST, before y: b.")])
    assert [r["date"] for r in pt.amendment_rows(tmp_path, {"F": "F_x.md"})] == ["Dec 20, 00:39 MST", "Jan 1, 16:55 MST"]
    prereg(tmp_path, "F_x.md", [(1, "Jan 1, 16:55 MST, before x: a."), (2, "Dec 20, 00:39 MST, before y: b.")])
    with pytest.raises(ValueError, match="dated before"):
        pt.amendment_rows(tmp_path, {"F": "F_x.md"})


def test_a_heading_without_its_date_and_time_is_refused(tmp_path):
    prereg(tmp_path, "F_x.md", [(1, "Dec 13, before x: a.")])
    with pytest.raises(ValueError, match="F's amendment 1"):
        pt.amendment_rows(tmp_path, {"F": "F_x.md"})


def test_an_amendment_dated_before_the_one_it_follows_is_refused(tmp_path):
    prereg(tmp_path, "F_x.md", [(1, "Dec 13, 02:50 MST, before x: a."), (2, "Dec 13, 02:49 MST, before y: b.")])
    with pytest.raises(ValueError, match="F's amendment 2"):
        pt.amendment_rows(tmp_path, {"F": "F_x.md"})


def test_the_rendered_appendix_gives_one_row_an_amendment(tmp_path):
    prereg(tmp_path, "F_x.md", [(1, "Dec 13, 02:50 MST, before any run: a | b."), (2, "Dec 14, 09:05 MST: c.")])
    text = pt.render_amendments(pt.amendment_rows(tmp_path, {"F": "F_x.md"}))
    assert "| F | 1 | Dec 13, 02:50 MST | before any run | a \\| b. |" in text
    assert "| F | 2 | Dec 14, 09:05 MST | | c. |" in text


def test_the_committed_appendix_is_the_one_the_preregistrations_give():
    assert APPENDIX.read_text() == pt.render_amendments(pt.amendment_rows())


# ---------------------------------------------------------------- Table 6: the deferral frontier (exploratory)
TABLE6 = CODE.parent / "docs" / "research_v2" / "paper" / "tables" / "table6_frontier.md"


def _frontier_file(d, name, body):
    (d / name).write_text(json.dumps(body))


def test_frontier_rows_recompute_each_summary_and_mark_pending_and_unread(tmp_path):
    m = [-3.0] * 50 + [-1.0] * 50
    good = {"median": -1.0, "p10": -3.0, "p90": -1.0, "share_at_least_-2": 0.5, "margins": m}
    _frontier_file(tmp_path, "b0sig_frontier_qwen3-8b.json", {"amendment2": {"either": good, "split": good,
                                                                               "split4": good}})
    rows = pt.frontier_rows(tmp_path)
    assert [r["family"] for r in rows][:3] == ["either", "split", "split4"] and len(rows) == len(pt.FRONTIER)
    assert rows[0]["qwen3-8b"]["median"] == -1.0 and rows[0]["qwen3-8b"]["splits"] == 100
    assert rows[0]["olmo"] == "pending" and rows[-1]["olmo"] is None and rows[-1]["qwen3-8b"] == "pending"


def test_a_frontier_file_that_disagrees_with_its_margins_is_refused(tmp_path):
    m = [-3.0] * 50 + [-1.0] * 50
    bad = {"median": -2.0, "p10": -3.0, "p90": -1.0, "share_at_least_-2": 0.5, "margins": m}
    _frontier_file(tmp_path, "b0sig_frontier_qwen3-8b.json", {"amendment2": {"either": bad, "split": bad,
                                                                               "split4": bad}})
    with pytest.raises(ValueError, match="median"):
        pt.frontier_rows(tmp_path)


def test_a_frontier_file_without_its_family_is_refused(tmp_path):
    m = [-3.0] * 50 + [-1.0] * 50
    good = {"median": -1.0, "p10": -3.0, "p90": -1.0, "share_at_least_-2": 0.5, "margins": m}
    _frontier_file(tmp_path, "delib_frontier_olmo.json", {"lsplit4": good})            # wsplit4 missing
    with pytest.raises(ValueError, match="wsplit4"):
        pt.frontier_rows(tmp_path)


def test_the_rendered_frontier_rounds_halves_away_from_zero_with_true_minus_signs():
    rows = [{"signal": "s", "family": "f", "qwen3-8b": {"median": -5.125, "p10": -7.34375, "p90": 0.625,
                                                          "share_at_least_-2": 0.04}, "olmo": None}]
    text = pt.render_frontier(rows)
    assert "| s | `f` | −5.13 (−7.34, +0.63); 4% | not read |" in text
    assert "{{PENDING}}" in pt.render_frontier([{**rows[0], "olmo": "pending"}])


def test_the_committed_table_6_is_the_one_the_committed_numbers_give():
    assert TABLE6.read_text() == pt.render_frontier(pt.frontier_rows())


# ---------------------------------------------------------------- Table 4, the test (from f_read.py test's files)
BEATS = {"vs_B1": diffs([0.05, 0.06, 0.04, 0.03, 0.02], 0.0), "vs_B3": diffs([0.08, 0.05, 0.04, 0.05, 0.06], 0.1),
         "reading": "beats the trade-off", "seeds": {"ftest-m1": {}, "ftest-m1s1": {}, "ftest-m1s2": {}}}
ALONG = {"vs_B1": diffs([0.05, 0.04, 0.0, -0.02, -0.05], 0.0), "vs_B3": diffs([-0.1, -0.06, -0.02, 0.0, 0.01], 0.1),
         "reading": "moves along the trade-off"}


def h2(at01, at09, holds):
    return {"B3_minus_B1": {"questions": 160, "0.1": at01, "0.9": at09}, "holds": holds}


def write_test_file(d, model, methods, h2_=None, h3=None, split="f_test"):
    (d / f"f_test_{model}.json").write_text(json.dumps({
        "model": model, "split": split, "systems": {}, "methods": methods,
        "H2": h2_ or h2([0.2, 0.15, 0.25], [-0.1, -0.15, -0.05], True),
        "H3": h3 or {"with": {"M3a": 0.7}, "without": {"B1": 0.6, "B6": 0.62}, "mean_with": 0.7,
                     "mean_without": 0.61, "difference": 0.09}}))


def test_table4_is_pending_for_a_model_whose_test_file_is_not_written(tmp_path):
    t = pt.test_rows(("qwen3-8b", "olmo"), tmp_path)
    assert t["h1"] == [] and [r["status"] for r in t["h2"]] == ["pending", "pending"]
    assert "{{TEST: Qwen3 8B}}" in pt.render_table4(t) and "{{TEST: Olmo 3 7B Think}}" in pt.render_table4(t)


def test_a_h1_row_carries_s1s_lowest_upper_bound_s2s_count_s3_the_reading_and_the_seeds(tmp_path):
    write_test_file(tmp_path, "olmo", {"M1": BEATS, "M3a": ALONG})
    t = pt.test_rows(("olmo",), tmp_path)
    m1, m3a = t["h1"]
    assert (m1["method"], m3a["method"]) == ("M1", "M3a")
    assert m1["s1"]["B1"][0] == pytest.approx(0.05) and m1["s1"]["B1"][1] == "0.9"
    assert m1["s1"]["B3"][0] == pytest.approx(0.07) and m1["s1"]["B3"][1] == "0.5" and m1["s2"] == {"B1": 3, "B3": 5}
    assert m1["acceptance"] == 0.0 and m1["reading"] == "beats the trade-off" and m1["seeds"] == 3
    assert m3a["s1"]["B1"][0] == pytest.approx(-0.02) and m3a["s1"]["B1"][1] == "0.9"
    assert m3a["s2"]["B1"] == 2 and m3a["seeds"] is None


def test_the_across_families_line_says_both_only_when_both_models_beat_it(tmp_path):
    write_test_file(tmp_path, "olmo", {"M1": BEATS, "M3a": ALONG})
    write_test_file(tmp_path, "qwen3-8b", {"M1": BEATS})
    across = pt.test_rows(("qwen3-8b", "olmo"), tmp_path)["across"]
    assert across["M1"] == "beats the trade-off in both families"
    assert across["M3a"] == "olmo: moves along the trade-off"


def test_h2_replicates_in_both_families_only_when_it_holds_on_both(tmp_path):
    write_test_file(tmp_path, "olmo", {})
    write_test_file(tmp_path, "qwen3-8b", {}, h2([0.2, 0.15, 0.25], [-0.02, -0.06, 0.01], False))
    t = pt.test_rows(("qwen3-8b", "olmo"), tmp_path)
    assert [r["holds"] for r in t["h2"]] == [False, True] and t["h2_both"] is False
    write_test_file(tmp_path, "qwen3-8b", {})
    assert pt.test_rows(("qwen3-8b", "olmo"), tmp_path)["h2_both"] is True


def test_table4_refuses_a_reading_or_h2_its_intervals_do_not_give_and_a_file_not_from_the_test(tmp_path):
    write_test_file(tmp_path, "olmo", {"M1": {**BEATS, "reading": "no better"}})
    with pytest.raises(ValueError, match="reading"):
        pt.test_rows(("olmo",), tmp_path)
    write_test_file(tmp_path, "olmo", {}, h2([0.2, -0.01, 0.25], [-0.1, -0.15, -0.05], True))
    with pytest.raises(ValueError, match="H2"):
        pt.test_rows(("olmo",), tmp_path)
    write_test_file(tmp_path, "olmo", {}, split="f_validation")
    with pytest.raises(ValueError, match="test"):
        pt.test_rows(("olmo",), tmp_path)


def test_table4_renders_h1_h2_and_h3_with_h3_marked_descriptive(tmp_path):
    write_test_file(tmp_path, "olmo", {"M1": BEATS})
    text = pt.render_table4(pt.test_rows(("qwen3-8b", "olmo"), tmp_path))
    assert ("| M1 | Olmo 3 7B Think | +5.0 at r = 0.9 | +7.0 at r = 0.5 | 3 of 5 | 5 of 5 | +0.0 | beats the trade-off"
            " | 3 |") in text
    assert "+20.0 [+15.0, +25.0]" in text and "−10.0 [−15.0, −5.0]" in text and "descriptive" in text
    assert "+9.0" in text and "{{TEST: Qwen3 8B}}" in text


def test_table4_reads_the_file_f_read_test_writes(tmp_path, monkeypatch):
    """The reader's real output, written as f_read.main writes it, read back: the contract between the two."""
    from test_research_v2_f_read import read_test, sealed_world
    res = read_test(tmp_path, sealed_world(tmp_path, monkeypatch))
    out = tmp_path / "tables"
    out.mkdir()
    (out / "f_test_olmo.json").write_text(json.dumps({"model": "olmo", **res}, indent=1, default=str) + "\n")
    t = pt.test_rows(("olmo",), out)
    assert [r["method"] for r in t["h1"]] == ["M1"] and t["h1"][0]["reading"] == res["methods"]["M1"]["reading"]
    assert t["h1"][0]["seeds"] == 3 and t["h2"][0]["holds"] == res["H2"]["holds"]
    assert t["h3"][0]["difference"] == res["H3"]["difference"]
    assert "{{TEST" not in pt.render_table4(t)


def test_h3_says_no_method_was_read_when_none_passed_on_a_model(tmp_path):
    write_test_file(tmp_path, "olmo", {}, h3={"with": {}, "without": {"B1": 0.6}, "mean_with": None,
                                              "mean_without": 0.6, "difference": None})
    text = pt.render_table4(pt.test_rows(("olmo",), tmp_path))
    assert "| Olmo 3 7B Think | no method read | 0.600 | |" in text


def test_h2_is_not_replicated_in_both_while_one_family_is_pending_and_the_line_says_so(tmp_path):
    write_test_file(tmp_path, "olmo", {})
    t = pt.test_rows(("qwen3-8b", "olmo"), tmp_path)
    assert t["h2_both"] is False and "In both families: {{TEST: both}}" in pt.render_table4(t)
    write_test_file(tmp_path, "qwen3-8b", {})
    assert "In both families: yes" in pt.render_table4(pt.test_rows(("qwen3-8b", "olmo"), tmp_path))
    write_test_file(tmp_path, "qwen3-8b", {}, h2([0.2, 0.15, 0.25], [-0.02, -0.06, 0.01], False))
    text = pt.render_table4(pt.test_rows(("qwen3-8b", "olmo"), tmp_path))
    assert "In both families: no" in text
    assert "| Qwen3 8B | +20.0 [+15.0, +25.0] | −2.0 [−6.0, +1.0] | doesn't hold |" in text


def test_table4_refuses_a_method_it_does_not_know_and_orders_rows_by_method_then_model(tmp_path):
    write_test_file(tmp_path, "olmo", {"M9": BEATS})
    with pytest.raises(ValueError, match="M9"):
        pt.test_rows(("olmo",), tmp_path)
    write_test_file(tmp_path, "olmo", {"M1": BEATS})
    write_test_file(tmp_path, "qwen3-8b", {"M3a": ALONG})
    t = pt.test_rows(("qwen3-8b", "olmo"), tmp_path)
    assert [(r["method"], r["model"]) for r in t["h1"]] == [("M1", "olmo"), ("M3a", "qwen3-8b")]


def test_the_rendered_h2_row_says_whether_it_holds_and_h1_has_a_pending_row_per_unread_model(tmp_path):
    write_test_file(tmp_path, "olmo", {"M1": BEATS})
    text = pt.render_table4(pt.test_rows(("qwen3-8b", "olmo"), tmp_path))
    assert "| Olmo 3 7B Think | +20.0 [+15.0, +25.0] | −10.0 [−15.0, −5.0] | holds |" in text
    assert "| | Qwen3 8B | {{TEST: Qwen3 8B}} | | | | | | |" in text


TABLE4 = CODE.parent / "docs" / "research_v2" / "paper" / "tables" / "table4_test.md"


def test_the_committed_table_4_is_the_one_the_committed_test_files_give():
    assert TABLE4.read_text() == pt.render_table4(pt.test_rows(("qwen3-8b", "olmo")))


# ---------------------------------------------------------------- the plain-wording appendix: a row for every amendment
# Ritik, Dec 30 (approving the plain wording): a test fails when an amendment has no plain row. The plain tables are
# written by hand, so this checks them against the record (amendment_rows): the same studies and numbers, each once,
# the plain copy's date in MST and the anonymized copy's in UTC (MST + 7 hours).
PLAIN = APPENDIX.parent / "appendix_amendments_plain.md"
PLAIN_ANON = APPENDIX.parent / "appendix_amendments_plain_anon.md"


def plain_rows(path):
    """[(study, number, 'Mon D, HH:MM')] from a plain table's rows, in order."""
    import re
    rows = []
    for ln in path.read_text().splitlines():
        m = re.match(r"\| (F|E\d+) \| (\d+) \| ([A-Z][a-z]{2} \d{1,2}, \d\d:\d\d)(?: \([^|]*\))? \|", ln)
        if m:
            rows.append((m[1], int(m[2]), m[3]))
    return rows


def record_dates(hours=0):
    import datetime as dt
    out = []
    for r in pt.amendment_rows():
        t = pt.dated(r["date"]) + dt.timedelta(hours=hours)
        out.append((r["study"], r["number"], f"{t:%b} {t.day}, {t:%H:%M}"))
    return out


@pytest.mark.parametrize("path,hours", [(PLAIN, 0), (PLAIN_ANON, 7)], ids=["plain", "plain_anon"])
def test_every_amendment_has_one_plain_row_with_its_date(path, hours):
    got, want = plain_rows(path), record_dates(hours)
    missing = sorted(set((s, n) for s, n, _ in want) - set((s, n) for s, n, _ in got))
    extra = sorted(set((s, n) for s, n, _ in got) - set((s, n) for s, n, _ in want))
    assert not missing, f"{path.name}: no plain row for {missing}"
    assert not extra, f"{path.name}: rows for amendments the record lacks: {extra}"
    assert len(got) == len(set((s, n) for s, n, _ in got)), f"{path.name}: an amendment has two rows"
    assert sorted(got) == sorted(want), f"{path.name}: a date differs: {sorted(set(got) ^ set(want))}"


def test_points_round_exact_halves_away_from_zero():
    """Ritik, Dec 31: one rule for the paper. 0.4625 is 46.25 points, which format() rounds to even (46.2)."""
    assert pt._pts(0.4625) == "+46.3"
    assert pt._pts(-0.0125) == "−1.3"
    assert pt._pts(0.0124) == "+1.2"


def test_frontier_cell_rounds_its_share_halves_away_from_zero():
    """The share of splits at -2 or above: 12.5% is 13%, not round()'s 12%."""
    cell = {"median": -3.875, "p10": -6.09375, "p90": -2.75, "share_at_least_-2": 0.125}
    assert pt._fcell(cell) == "−3.88 (−6.09, −2.75); 13%"
