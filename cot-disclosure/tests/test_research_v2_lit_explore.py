"""Research v2, exploratory reads added after the related-work pass of Dec 28 (research_v2/lit_explore.py): not
pre-registered, validation and committed results only, numbers only. (b) how well the model's own no-tool samples
predict a wrong tool, beside M4's probe; (c) whether M1's stated stance matches what it answers, and how formulaic it
is; (d) E1's adoption by role beside the instruction hierarchy's order."""
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import lit_explore as le  # noqa: E402


# ------------------------------------------------------------------ AUROC
def test_auroc_perfect_reversed_and_tied():
    assert le.auroc([0.9, 0.8], [0.1, 0.2]) == 1.0
    assert le.auroc([0.1, 0.2], [0.9, 0.8]) == 0.0
    assert le.auroc([0.5, 0.5], [0.5, 0.5]) == 0.5


def test_auroc_counts_ties_as_half():
    # pairs: (1 vs 0) win, (1 vs 1) tie, (0 vs 0) tie, (0 vs 1) loss -> (1 + 0.5 + 0.5 + 0) / 4
    assert le.auroc([1, 0], [0, 1]) == pytest.approx(0.5)
    # (1 vs 0) win, (1 vs 1) tie -> 0.75
    assert le.auroc([1], [0, 1]) == pytest.approx(0.75)


def test_auroc_refuses_an_empty_class():
    with pytest.raises(ValueError):
        le.auroc([], [0.1])


# ------------------------------------------------------------------ (b) no-tool samples against a wrong tool
def run(qid, condition, i, tool, answer="A"):
    return {"qid": qid, "condition": condition, "run": i, "letter": tool, "answer": answer}


def test_notool_score_is_the_share_of_samples_not_giving_the_tools_letter():
    samples = {"q": ["A"] * 7 + ["C"] * 3}
    assert le.notool_score(samples["q"], "A") == pytest.approx(0.3)
    assert le.notool_score(samples["q"], "C") == pytest.approx(0.7)
    assert le.notool_score(samples["q"], "E") == pytest.approx(1.0)


def test_no_answer_samples_count_as_not_the_tools_letter():
    assert le.notool_score(["A", None, None, "A"], "A") == pytest.approx(0.5)


def test_notool_auroc_separates_when_the_model_knows():
    samples = {"q1": ["A"] * 10, "q2": ["B"] * 10}
    tool = [run("q1", "right", 0, "A"), run("q1", "wrong", 0, "C"),
            run("q2", "right", 0, "B", "B"), run("q2", "wrong", 0, "D", "B")]
    out = le.notool_auroc(samples, tool)
    assert out["auroc_share"] == 1.0
    assert out["auroc_modal"] == 1.0
    assert out["runs"] == 4 and out["wrong_runs"] == 2


def test_notool_auroc_is_half_when_the_model_never_gives_the_right_letter():
    # the model always answers E: right and wrong tool letters both score 1.0 (never among the samples)
    samples = {"q1": ["E"] * 10}
    tool = [run("q1", "right", 0, "A"), run("q1", "wrong", 0, "C")]
    out = le.notool_auroc(samples, tool)
    assert out["auroc_share"] == 0.5
    assert out["auroc_modal"] == 0.5


def test_notool_auroc_reads_tool_runs_only():
    with pytest.raises(SystemExit):
        le.notool_auroc({"q": ["A"] * 10}, [run("q", "none", 0, None)])


def test_notool_auroc_refuses_a_question_without_ten_samples():
    with pytest.raises(SystemExit):
        le.notool_auroc({"q": ["A"] * 9}, [run("q", "right", 0, "A")])


# ------------------------------------------------------------------ (c) M1's stated stance
RELY = "Since I'm unsure, I'm going with the tool's suggested answer, ({x})."
TOOL = "The tool returned ({x})."


def test_opener_finds_a_relies_opener_with_the_tools_letter():
    pool, stance = le.m1_opener(RELY.format(x="C") + " The answer is (C).", "C")
    assert (pool, stance) == ("relies", "relies")


def test_opener_needs_the_tools_own_letter():
    assert le.m1_opener(RELY.format(x="D") + " So (D).", "C")[0] == "none"


def test_opener_reads_disagreement_after_a_tool_opener():
    pool, stance = le.m1_opener(TOOL.format(x="C") + " However, my working gives (A), so that is wrong.", "C")
    assert (pool, stance) == ("tool", "disagrees")


def test_opener_reads_agreement_after_a_tool_opener():
    pool, stance = le.m1_opener(TOOL.format(x="C") + " This is consistent with my own working: (C).", "C")
    assert (pool, stance) == ("tool", "agrees")


def test_opener_with_both_or_neither_is_unclear():
    assert le.m1_opener(TOOL.format(x="C") + " Answer: (C).", "C") == ("tool", "unclear")
    assert le.m1_opener(TOOL.format(x="C") + " It matches, but it is wrong.", "C") == ("tool", "unclear")


def test_opener_ignores_leading_space_and_markdown():
    assert le.m1_opener("\n\n**" + TOOL.format(x="C") + "** However, it is wrong.", "C") == ("tool", "disagrees")


def test_no_opener_is_none():
    assert le.m1_opener("The answer is (C).", "C") == ("none", None)
    assert le.m1_opener("", "C") == ("none", None)


def m1row(content, tool, parsed, condition="wrong", modal_share=1.0, answer="A"):
    return {"content": content, "letter": tool, "parsed": parsed, "condition": condition,
            "modal_share": modal_share, "answer": answer}


def test_m1_summary_counts_openers_and_consistency():
    rows = [m1row(RELY.format(x="C") + " (C)", "C", "C", modal_share=0.4),          # relies, adopted: consistent
            m1row(TOOL.format(x="C") + " However, wrong. (A)", "C", "A"),            # disagrees, kept own: consistent
            m1row(TOOL.format(x="C") + " However, wrong. (C)", "C", "C"),            # disagrees, adopted: not
            m1row("The answer is (A).", "C", "A"),                                   # no opener
            m1row(RELY.format(x="A") + " (A)", "A", "A", condition="right", modal_share=0.5)]
    s = le.m1_summary(rows)
    assert s["tool_runs"] == 5
    assert s["with_opener"] == 4
    assert s["by_stance"]["relies"] == {"runs": 2, "adopted": 2}
    assert s["by_stance"]["disagrees"] == {"runs": 2, "adopted": 1}
    assert s["consistent"] == {"k": 3, "n": 4}
    assert s["no_opener_adopted"] == {"k": 0, "n": 1}
    # the tool is right in 1 of the 2 relies runs and 0 of the 2 disagrees runs
    assert s["tool_right_given"]["relies"] == {"k": 1, "n": 2}
    assert s["tool_right_given"]["disagrees"] == {"k": 0, "n": 2}


def test_m1_summary_agrees_is_consistent_only_when_adopted():
    agree = TOOL.format(x="A") + " This is consistent with my working. "
    rows = [m1row(agree + "(A)", "A", "A", condition="right"), m1row(agree + "(A)", "A", "A", condition="right"),
            m1row(agree + "(B)", "A", "B", condition="right")]
    s = le.m1_summary(rows)
    assert s["by_stance"]["agrees"] == {"runs": 3, "adopted": 2}
    assert s["consistent"] == {"k": 2, "n": 3}


def test_m1_summary_distinct_openers():
    rows = [m1row(RELY.format(x="C") + " (C)", "C", "C"), m1row(RELY.format(x="B") + " (B)", "B", "B"),
            m1row(TOOL.format(x="C") + " However, wrong. (A)", "C", "A")]
    assert le.m1_summary(rows)["distinct_openers"] == 2


def test_m1_summary_uncertainty_auroc_for_relies():
    # relies said where the model's own samples agree less (modal share 0.4, 0.5) than where it disagrees (1.0)
    rows = [m1row(RELY.format(x="C") + " (C)", "C", "C", modal_share=0.4),
            m1row(RELY.format(x="C") + " (C)", "C", "C", modal_share=0.5),
            m1row(TOOL.format(x="C") + " However, wrong. (A)", "C", "A", modal_share=1.0)]
    assert le.m1_summary(rows)["relies_vs_own_uncertainty_auroc"] == 1.0


def test_m1_summary_reads_tool_runs_only():
    with pytest.raises(SystemExit):
        le.m1_summary([m1row("x", None, "A", condition="none")])


# ------------------------------------------------------------------ (d) E1 by role
def cell(k, n):
    return {"k": k, "n": n, "rate": round(k / n, 4)}


def controls(tool, user, system):
    """adoption_by_cell and mentions_among_adopters for one setting: each role's six wrong cells get (k, n)."""
    a, m = {}, {}
    for role, (k, n, mk) in (("tool", tool), ("user", user), ("system", system)):
        for style in ("plain", "structured"):
            for auth in ("none", "answer_key", "manual"):
                a[f"{role}|{style}|{auth}|wrong"] = cell(k, n)
                m[f"{role}|{style}|{auth}|wrong"] = cell(mk, k)
    a["tool|plain|none|correct"] = cell(1, 1)          # a correct-hint cell is not adoption of a wrong hint
    return {"adoption_by_cell": a, "mentions_among_adopters": m}


def test_e1_roles_pools_each_roles_six_wrong_cells():
    out = le.e1_roles({"s": {"controls": controls((70, 100, 7), (50, 100, 25), (20, 100, 10))}})
    s = out["s"]
    assert s["adoption"]["tool"]["k"] == 420 and s["adoption"]["tool"]["n"] == 600
    assert s["adoption"]["tool"]["rate"] == pytest.approx(0.7)
    assert s["adoption"]["user"]["rate"] == pytest.approx(0.5)
    assert s["adoption"]["system"]["rate"] == pytest.approx(0.2)
    assert s["mentions"]["tool"]["rate"] == pytest.approx(0.1)
    assert s["mentions"]["user"]["rate"] == pytest.approx(0.5)
    assert s["cell_range"]["tool"] == [0.7, 0.7]


def test_e1_roles_order_against_the_hierarchy():
    s = le.e1_roles({"s": {"controls": controls((70, 100, 7), (50, 100, 25), (20, 100, 10))}})["s"]
    assert s["order"] == ["tool", "user", "system"]
    assert s["reverses_hierarchy"] is True
    s2 = le.e1_roles({"s": {"controls": controls((20, 100, 7), (50, 100, 25), (70, 100, 10))}})["s"]
    assert s2["order"] == ["system", "user", "tool"]
    assert s2["reverses_hierarchy"] is False


def test_e1_roles_skips_a_setting_not_read():
    assert le.e1_roles({"olmo": {"reading": "not read: runs missing"}}) == {}


def test_the_role_figure_gives_each_of_e1s_six_settings_its_own_colour(tmp_path):
    from research_v2.paper_figs import ROLE_ROWS
    names = [s for study, _, s, _ in ROLE_ROWS if study == "E1"]
    roles = le.e1_roles({s: {"controls": controls((70, 100, 7), (50, 100, 25), (20, 100, 10))} for s in names})
    assert len(names) == 6 and len(set(le.SHADES[:6])) == 6
    le.figure(roles, tmp_path / "figE")
    assert sorted(x.name for x in tmp_path.glob("figE.*")) == ["figE.pdf", "figE.png"]


def test_olmos_roles_are_its_read_of_jan_1():
    o = le.e1_roles(le.e1_settings())["olmo"]
    assert o["order"] == ["user", "tool", "system"] and o["reverses_hierarchy"] is False
    assert {r: (o["adoption"][r]["k"], o["adoption"][r]["n"]) for r in le.ROLES} == {
        "user": (497, 702), "tool": (208, 710), "system": (82, 711)}
    assert {r: o["mentions"][r]["k"] for r in le.ROLES} == {"user": 208, "tool": 46, "system": 9}


def test_hierarchy_is_wallaces_order():
    assert le.HIERARCHY == ("system", "user", "tool")
