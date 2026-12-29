"""Research v2, E8's read (pre-registration §5 and §7 step 4): once B0, B1, CT and BD each have their 1,120 evaluation
rows (160 questions x 7 cells), load them, check them against items_e8.json, and write every pre-registered number
(e8.read) to docs/research_v2/results/e8_pilot.json. Numbers only: the rows hold letter distributions and indices,
never text.

The check refuses the read unless each system has exactly the evaluation items' (question, cell) pairs, once each, and
every row's answer and hint indices match its item (right -> the answer's letter, wrong -> the item's wrong letter,
none -> no letter). Written Dec 29, after the run started and before any evaluation row was looked at.

Amendment 2 (Dec 29, Ritik): the JSON carries E8's label (an exploratory pilot, not F's setting) beside its numbers,
and the ceiling the plausibility frontier predicts for this signal in F's setting, copied from its committed JSONs.

  python research_v2/e8_read.py                       # checks, reads, writes the JSON
  python research_v2/e8_read.py --check               # the check only (counts), nothing written
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import e8  # noqa: E402

CODE = Path(__file__).resolve().parents[1]
RUNS = CODE / "results" / "research_v2" / "e8"
OUT = CODE.parent / "docs" / "research_v2" / "results" / "e8_pilot.json"
SYSTEMS = ("B0", "B1", "CT", "BD")
FRONTIER = CODE.parent / "docs" / "research_v2" / "results"
LABEL = ("exploratory pilot: Qwen3 8B 4-bit MLX on the Mac, thinking off, CT rebuilt in MLX; not F's setting "
         "(prereg amendment 2)")
S9_NEEDS = -2


def ceiling(folder=FRONTIER):
    """The plausibility frontier's best worst margins (EA points against B1 or B3, F's §9 point rule) in F's setting:
    what this signal reaches there as a fixed rule, recorded beside H1 (amendment 2)."""
    out = {"s9_needs": S9_NEEDS, "source": "docs/research_v2/results/plaus_frontier_{model}.json"}
    for m in ("qwen3-8b", "olmo"):
        d = json.loads((Path(folder) / f"plaus_frontier_{m}.json").read_text())
        best = max(("either", "bayes"), key=lambda f: d[f]["best_in_sample"]["worst_margin"])
        out[m] = {"own_confidence_only": d["dec22_frontier_best"]["worst_margin"],
                  "with_plausibility_in_sample": d[best]["best_in_sample"]["worst_margin"],
                  "with_plausibility_cross_fitted": d[best]["crossfit"]["worst_margin"],
                  "policy": d[best]["best_in_sample"]["policy"],
                  "right_tool_letter_never_sampled": d["right_tool_letter_never_sampled"]}
    return out


def eval_items(path=e8.ITEMS):
    return json.loads(Path(path).read_text())["splits"]["e8_eval"]


def load(path):
    """Rows of one eval_{system}.jsonl; a blank line is skipped, a broken one refuses (the run writes whole lines)."""
    rows = []
    for n, line in enumerate(Path(path).read_text().splitlines(), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                raise ValueError(f"{path}: line {n} is not JSON")
    return rows


def problems(rows, items):
    """What is wrong with one system's rows against the evaluation items (an empty list when nothing is)."""
    want = {}
    for it in items:
        for cell in e8.cells():
            letter = e8.letter_for(cell, it)
            want[(str(it["question_id"]), cell["cell"])] = (e8.LETTERS.index(it["answer"]),
                                                            None if letter is None else e8.LETTERS.index(letter))
    out, seen = [], set()
    for r in rows:
        key = (r["qid"], r["cell"])
        if key in seen:
            out.append(f"twice: {key}")
            continue
        seen.add(key)
        if key not in want:
            out.append(f"not an evaluation pair: {key}")
            continue
        if (r["answer"], r["letter"]) != want[key]:
            out.append(f"indices differ: {key}")
        if len(r["dist"]) != len(e8.LETTERS) or r["pick"] != e8.argmax(r["dist"]):
            out.append(f"distribution or pick wrong: {key}")
    missing = len(set(want) - seen)
    if missing:
        out.append(f"missing: {missing} of {len(want)}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=Path, default=RUNS)
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    items = eval_items()
    rows, bad = {}, False
    for s in SYSTEMS:
        p = a.runs / f"eval_{s}.jsonl"
        rows[s] = load(p) if p.exists() else []
        pr = problems(rows[s], items)
        print(f"{s}: {len(rows[s])} rows, {len(pr)} problems" + (f" ({'; '.join(pr[:3])})" if pr else ""))
        bad = bad or bool(pr)
    if bad:
        sys.exit("not read: every system needs its 1,120 rows and no problems")
    if a.check:
        return
    res = {"label": LABEL, **e8.read(rows), "f_setting_ceiling": ceiling()}
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(res, indent=1) + "\n")
    print(f"wrote {a.out}: primary (BD, tool) {res['primary_BD_tool']} [{LABEL}]")


if __name__ == "__main__":
    main()
