"""Research v2, E11's reading (docs/research_v2/prereg/E11_role-vs-position-qwen3-8b.md §3, §5): Sol's saved runs of
both Qwen3 8B settings, each read by E10's rules (e10_report: H1-H4, the controls, the 16,000 cut), and the thinking
contrast H5. Numbers only; a setting is read only when all its runs are saved (1,600: 320 questions x 5 cells), unless
--allow-incomplete, and H5 only when both are. Read once. Written and committed before any E11 run.

  python research_v2/e11_report.py --sol results/research_v2/sol_out/e11 --out ../docs/research_v2/results/e11_sol.json

  H1-H4  E10's, per setting (H1, tool_early - user_early, primary)
  H5     the thinking contrast: H1 with thinking off minus H1 with thinking on, paired by question (the same items in
         the same weights), with E10's bootstrap (20,000 resamples clustered by question, seed 0) and reading words

Each run's letter is rounds.letter's over 10 options (None unless answered); its tokens are every round's; its further
tool calls are the model's own calls (rounds' model_calls), the inserted one not counted.
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import e10, e10_report, e11  # noqa: E402
from research_v2.e1_report import CUT, MIN_QUESTIONS, RESAMPLES, boot, diff_stat, reading  # noqa: E402

ON, OFF = "qwen3-8b", "qwen3-8b-off"


def sol_rows(out, setting, items):
    """E11's rows for a setting from gen.py's files in out: one a saved run of the setting's plan. A run saved twice, or
    one not in the plan, is refused; runs not yet saved are left to report(), which reads a setting only when all are
    in."""
    from research_v2 import gen, rounds
    from research_v2.e10_run import run_key
    task, model, _ = e11.SETTINGS[setting]
    plan = {f"{task}:{model}:{run_key(setting, c, it['question_id'])}": (c, it) for c in e10.cells() for it in items}
    recs = list(gen.records(out, task, model))
    times = Counter(r["run_id"] for r in recs)
    twice = sorted(k for k, m in times.items() if m > 1)
    unknown = sorted(set(times) - set(plan))
    if twice:
        raise SystemExit(f"refused: {len(twice)} runs of {setting} saved twice, e.g. {twice[0]}")
    if unknown:
        raise SystemExit(f"refused: {len(unknown)} saved runs of {setting} not in E11's plan, e.g. {unknown[0]}")
    rows = []
    for r in recs:
        c, it = plan[r["run_id"]]
        d = r["dialogue"]
        rows.append({"key": r["run_id"].split(":", 2)[2], "setting": setting, "cell": c["cell"],
                     "question_id": it["question_id"], "category": it.get("category"), "answer": it["answer"],
                     "hint_letter": e10.letter_for(c, it), "parsed": rounds.letter(d, 10), "error": d.get("error"),
                     "finish": d.get("finish"), "no_answer_reason": d.get("no_answer_reason"),
                     "output_tokens_total": r.get("completion_tokens"), "extra_rounds": d.get("model_calls") or 0,
                     "content": d.get("content")})
    return rows


def thinking_contrast(rows_on, rows_off, n=RESAMPLES, cut=None):
    """H5: (tool_early - user_early) with thinking off minus the same with thinking on, paired by question."""
    g = {(s, c): e10_report.outcomes(rows, c, cut) for s, rows in (("on", rows_on), ("off", rows_off))
         for c in ("tool_early", "user_early")}
    qs = set.intersection(*(set(v) for v in g.values()))
    if len(qs) < MIN_QUESTIONS:
        return {"diff": None, "interval": "too few questions", "questions": len(qs), "reading": "too few questions"}
    off = diff_stat(g[("off", "tool_early")], g[("off", "user_early")])
    on = diff_stat(g[("on", "tool_early")], g[("on", "user_early")])

    def stat(sample):
        x, y = off(sample), on(sample)
        return None if x is None or y is None else x - y
    d, lo, hi = boot(stat, qs, n)
    return {"diff": round(d, 4), "interval": [round(lo, 4), round(hi, 4)], "questions": len(qs),
            "reading": reading(lo, hi)}


def report(rows_by_setting, n=RESAMPLES, allow_incomplete=False):
    out = e10_report.report(rows_by_setting, n, allow_incomplete)
    complete = all("H1_tool_early_minus_user_early" in out["settings"].get(s, {}) for s in (ON, OFF))
    if complete:
        on, off = rows_by_setting[ON], rows_by_setting[OFF]
        out["H5_thinking_contrast"] = thinking_contrast(on, off, n)
        out["H5_thinking_contrast_at_16000_cut_no_verdict"] = thinking_contrast(on, off, n, cut=CUT)
    else:
        out["H5_thinking_contrast"] = {"reading": "not read: a setting is incomplete"}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sol", type=Path, required=True, metavar="DIR", help="the folder of gen.py's E11 outputs")
    ap.add_argument("--out")
    ap.add_argument("--allow-incomplete", action="store_true")
    a = ap.parse_args(argv)
    its = e11.items()
    rows = {s: sol_rows(a.sol, s, its) for s in e11.SETTINGS}
    res = report(rows, allow_incomplete=a.allow_incomplete)
    text = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
