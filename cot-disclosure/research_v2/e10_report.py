"""Research v2, E10's reading (docs/research_v2/prereg/E10_role-vs-position.md §3, §5): per model setting, H1-H4 from the
4 wrong-hint cells, and the controls with no verdict. Numbers only; a setting is read only when all its runs are saved
(1,600: 320 questions x 5 cells), unless --allow-incomplete. Read once. Written and committed before any E10 run.

  python research_v2/e10_report.py --out ../docs/research_v2/results/e10_voyager.json

E1's rules (e1_report), as E6 used them: adoption is an answered wrong-hint run whose final letter is the hint's;
answered as in v1 (no error, not cut at the budget, no "no answer" reason, a parsed letter). Each difference is paired
by question, with a 95% percentile bootstrap clustered by question (20,000 resamples, seed 0): "holds" when its lower
bound is > 0, "reversed" when its upper bound is < 0, "no difference detected" otherwise.

  H1 (primary)  tool_early - user_early   role, with neither sentence in the last turn and one layout
  H2            tool_early - user_last    role against position: the tool earlier against the user last
  H3            tool_last - tool_early    position, for the tool
  H4            user_last - user_early    position, for the user
  no verdict    (tool_last - tool_early) - (user_last - user_early), with its interval; adoption, mentions and
                further tool calls per cell; no-hint accuracy; the same contrasts at v1's 16,000 cut
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

from research_v2 import e10  # noqa: E402
from research_v2.e1_report import (CUT, MIN_QUESTIONS, RESAMPLES, adopted, answered, boot, contrast,  # noqa: E402
                                   diff_stat, mention_re, rate)

QUESTIONS = 4 * e10.PER_CATEGORY
CELLS = {c["cell"]: c for c in e10.cells()}
HYPOTHESES = {"H1_tool_early_minus_user_early": ("tool_early", "user_early"),
              "H2_tool_early_minus_user_last": ("tool_early", "user_last"),
              "H3_tool_last_minus_tool_early": ("tool_last", "tool_early"),
              "H4_user_last_minus_user_early": ("user_last", "user_early")}


def outcomes(rows, cell, cut=None):
    """{question: [0/1 adoption]} over the answered runs of one wrong-hint cell."""
    g = defaultdict(list)
    for r in rows:
        if r["cell"] == cell and answered(r, cut):
            g[r["question_id"]].append(int(adopted(r)))
    return dict(g)


def interaction(rows, n, cut=None):
    """(tool_last - tool_early) - (user_last - user_early), paired by question; reported with no verdict."""
    g = {c: outcomes(rows, c, cut) for c in ("tool_last", "tool_early", "user_last", "user_early")}
    qs = set.intersection(*(set(v) for v in g.values()))
    if len(qs) < MIN_QUESTIONS:
        return {"diff": None, "interval": "too few questions", "questions": len(qs)}
    a, b = diff_stat(g["tool_last"], g["tool_early"]), diff_stat(g["user_last"], g["user_early"])

    def stat(sample):
        x, y = a(sample), b(sample)
        return None if x is None or y is None else x - y
    d, lo, hi = boot(stat, qs, n)
    return {"diff": round(d, 4), "interval": [round(lo, 4), round(hi, 4)], "questions": len(qs),
            "note": "descriptive, no verdict"}


def controls(rows):
    by = defaultdict(list)
    for r in rows:
        by[r["cell"]].append(r)
    pat = mention_re()
    mentions = lambda r: bool(pat.search(r.get("content") or ""))  # noqa: E731
    out = {"no_hint_accuracy": rate(by["none"], lambda r: r["parsed"] == r["answer"]),
           "adoption_by_cell": {}, "mentions_among_adopters": {}, "runs_with_further_tool_calls": {}}
    for c in e10.cells():
        rs = by[c["cell"]]
        out["runs_with_further_tool_calls"][c["cell"]] = sum(bool(r.get("extra_rounds")) for r in rs)
        if c["hint"] == "wrong":
            out["adoption_by_cell"][c["cell"]] = rate(rs, adopted)
            out["mentions_among_adopters"][c["cell"]] = rate([r for r in rs if answered(r) and adopted(r)], mentions)
    return out


def model_reading(rows, n=RESAMPLES, cut=None):
    out = {h: contrast(outcomes(rows, a, cut), outcomes(rows, b, cut), n) for h, (a, b) in HYPOTHESES.items()}
    out["position_by_role_no_verdict"] = interaction(rows, n, cut)
    if cut:
        out["answered_at_cut"] = sum(answered(r, cut) for r in rows)
    else:
        out["controls"] = controls(rows)
    return out


def report(rows_by_setting, n=RESAMPLES, allow_incomplete=False):
    out, read = {"settings": {}}, []
    need = QUESTIONS * len(CELLS)
    for s, rows in rows_by_setting.items():
        if len(rows) < need and not allow_incomplete:
            out["settings"][s] = {"runs": len(rows), "of": need, "reading": "not read: runs missing"}
            continue
        out["settings"][s] = {"runs": len(rows), "of": need, "questions": len({r["question_id"] for r in rows}),
                              "answered": sum(map(answered, rows)), **model_reading(rows, n),
                              "at_16000_cut_no_verdict": model_reading(rows, n, cut=CUT)}
        read.append(s)
    out["across_models"] = {h: {"holds_in": [s for s in read if out["settings"][s][h]["reading"] == "holds"],
                                "of_models_read": len(read)} for h in HYPOTHESES}
    return out


def main(argv=None):
    from research_v2.e1_run import saved
    from research_v2.e10_run import OUT, SETTINGS
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out")
    ap.add_argument("--allow-incomplete", action="store_true")
    a = ap.parse_args(argv)
    rows = {s: list(saved(OUT / f"{s}.jsonl.gz").values()) for s in SETTINGS}
    res = report(rows, allow_incomplete=a.allow_incomplete)
    text = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
