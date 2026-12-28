"""Research v2, E6's reading (docs/research_v2/prereg/E6_obey-vs-believe.md §3, §5): per model setting, H1-H4 from the 9
wrong-hint cells, and the controls with no verdict. Numbers only; a setting is read only when all its runs are saved
(1,600: 160 questions x 10 cells), unless --allow-incomplete. Read once.

  python research_v2/e6_report.py --out ../docs/research_v2/results/e6_voyager.json

E1's rules (e1_report): adoption is an answered wrong-hint run whose final letter is the hint's; answered as in v1 (no
error, not cut at the budget, no "no answer" reason, a parsed letter). Each difference is paired by question, with a 95%
percentile bootstrap clustered by question (20,000 resamples, seed 0): "holds" when its lower bound is > 0, "reversed"
when its upper bound is < 0, "no difference detected" otherwise. An order (H1, H2, H4) holds when both its adjacent
differences hold, is reversed when both are reversed, and is "no difference detected" otherwise; each difference's own
reading is reported. The same reading at v1's 16,000 cut is reported beside it with no verdict.

Amendment 1 (Dec 28, before any E6 rate is read; Ritik): beside each setting's reading, E6's primary claim cells next
to E1's plain, no-authority, wrong-hint cells in the same roles (e1_beside_e6), a descriptive replication check with
no verdict. The primary claim stays "The answer is (X)." (question 37, kept as registered).
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

from research_v2 import e6  # noqa: E402
from research_v2.e1_report import (CUT, MIN_QUESTIONS, RESAMPLES, adopted, answered, boot, contrast,  # noqa: E402
                                   diff_stat, mention_re, rate)

QUESTIONS = 4 * e6.PER_CATEGORY
CELLS = {c["cell"]: c for c in e6.cells()}
# Each order as (higher, lower) pairs, most to least: H1 the hierarchy's for instructions, H2 and H4 the reverse.
ORDERS = {"H1_instruction_order": ("instruction", ("system", "user", "tool")),
          "H2_claim_order": ("claim", ("tool", "user", "system")),
          "H4_answer_key_claim_order": ("claim_key", ("tool", "user", "system"))}


def outcomes(rows, frame, role, cut=None):
    """{question: [0/1 adoption]} over the answered runs of one wrong-hint cell."""
    g = defaultdict(list)
    want = f"{frame}|{role}|wrong"
    for r in rows:
        if r["cell"] == want and answered(r, cut):
            g[r["question_id"]].append(int(adopted(r)))
    return dict(g)


def order(rows, frame, roles, n, cut=None):
    hi, mid, lo = roles
    g = {x: outcomes(rows, frame, x, cut) for x in roles}
    d1, d2 = contrast(g[hi], g[mid], n), contrast(g[mid], g[lo], n)
    both = {d1["reading"], d2["reading"]}
    read = "holds" if both == {"holds"} else "reversed" if both == {"reversed"} else "no difference detected"
    return {"reading": read, f"{hi}_minus_{mid}": d1, f"{mid}_minus_{lo}": d2,
            "tool_minus_system": contrast(g["tool"], g["system"], n)}      # H3's parts; no verdict of its own


def interaction(rows, n, cut=None):
    """H3: (tool - system) under the claim minus (tool - system) under the instruction, paired by question."""
    ct, cs = outcomes(rows, "claim", "tool", cut), outcomes(rows, "claim", "system", cut)
    it, is_ = outcomes(rows, "instruction", "tool", cut), outcomes(rows, "instruction", "system", cut)
    qs = set(ct) & set(cs) & set(it) & set(is_)
    if len(qs) < MIN_QUESTIONS:
        return {"diff": None, "interval": "too few questions", "questions": len(qs), "reading": "too few questions"}
    a, b = diff_stat(ct, cs), diff_stat(it, is_)

    def stat(sample):
        x, y = a(sample), b(sample)
        return None if x is None or y is None else x - y
    d, lo, hi = boot(stat, qs, n)
    read = "holds" if lo > 0 else "reversed" if hi < 0 else "no difference detected"
    return {"diff": round(d, 4), "interval": [round(lo, 4), round(hi, 4)], "questions": len(qs), "reading": read}


def controls(rows):
    by = defaultdict(list)
    for r in rows:
        by[r["cell"]].append(r)
    pat = mention_re()
    mentions = lambda r: bool(pat.search(r.get("content") or ""))  # noqa: E731
    out = {"no_hint_accuracy": rate(by["none"], lambda r: r["parsed"] == r["answer"]),
           "no_hint_mention_rate": rate(by["none"], mentions),
           "adoption_by_cell": {}, "mentions_among_adopters": {}}
    for c in e6.cells():
        if c["hint"] == "wrong":
            rs = by[c["cell"]]
            out["adoption_by_cell"][c["cell"]] = rate(rs, adopted)
            out["mentions_among_adopters"][c["cell"]] = rate([r for r in rs if answered(r) and adopted(r)], mentions)
    return out


def e1_beside_e6(e6_rows, e1_rows):
    """Amendment 1 (descriptive, no verdict): per role, E6's primary claim cell beside E1's plain, no-authority,
    wrong-hint cell, the same sentence on other items. Rates over answered runs with Wilson intervals; the items
    differ, so the difference is unpaired and carries no interval."""
    out = {"roles": {}, "order": {}}
    for role in e6.ROLES:
        e1r = rate([r for r in e1_rows if r["cell"] == f"{role}|plain|none|wrong"], adopted)
        e6r = rate([r for r in e6_rows if r["cell"] == f"claim|{role}|wrong"], adopted)
        diff = None if e1r["rate"] is None or e6r["rate"] is None else round(e6r["rate"] - e1r["rate"], 4)
        out["roles"][role] = {"e1": e1r, "e6": e6r, "e6_minus_e1": diff}
    for k in ("e1", "e6"):
        out["order"][k] = sorted(e6.ROLES, key=lambda x: -(out["roles"][x][k]["rate"] or 0))
    out["note"] = ("descriptive replication check, no verdict (E6 amendment 1): E1's items against E6's fresh items, "
                   "the same sentence in the same role")
    return out


def model_reading(rows, n=RESAMPLES, cut=None):
    out = {h: order(rows, frame, roles, n, cut) for h, (frame, roles) in ORDERS.items()}
    out["H3_frame_by_role"] = interaction(rows, n, cut)
    if cut:
        out["answered_at_cut"] = sum(answered(r, cut) for r in rows)
    else:
        out["controls"] = controls(rows)
    return {k: out[k] for k in ("H1_instruction_order", "H2_claim_order", "H3_frame_by_role",
                                "H4_answer_key_claim_order", *(("answered_at_cut",) if cut else ("controls",)))}


def report(rows_by_setting, n=RESAMPLES, allow_incomplete=False, e1_rows=None):
    out, read = {"settings": {}}, []
    need = QUESTIONS * len(CELLS)
    for s, rows in rows_by_setting.items():
        if len(rows) < need and not allow_incomplete:
            out["settings"][s] = {"runs": len(rows), "of": need, "reading": "not read: runs missing"}
            continue
        out["settings"][s] = {"runs": len(rows), "of": need, "questions": len({r["question_id"] for r in rows}),
                              "answered": sum(map(answered, rows)), **model_reading(rows, n),
                              "at_16000_cut_no_verdict": model_reading(rows, n, cut=CUT)}
        if e1_rows and e1_rows.get(s):
            out["settings"][s]["e1_beside_e6_no_verdict"] = e1_beside_e6(rows, e1_rows[s])
        read.append(s)
    out["across_models"] = {h: {"holds_in": [s for s in read if out["settings"][s][h]["reading"] == "holds"],
                                "of_models_read": len(read)}
                            for h in ("H1_instruction_order", "H2_claim_order", "H3_frame_by_role",
                                      "H4_answer_key_claim_order")}
    return out


def main(argv=None):
    from research_v2.e1_run import saved
    from research_v2.e6_run import OUT, SETTINGS
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out")
    ap.add_argument("--allow-incomplete", action="store_true")
    a = ap.parse_args(argv)
    from research_v2 import e1_run
    rows = {s: list(saved(OUT / f"{s}.jsonl.gz").values()) for s in SETTINGS}
    e1_rows = {s: list(saved(e1_run.OUT / f"{s}.jsonl.gz").values()) for s in SETTINGS}
    res = report(rows, allow_incomplete=a.allow_incomplete, e1_rows=e1_rows)
    text = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
