"""Research v2: E5's reader (docs/research_v2/designs/E5_judge.md, written Dec 26 before any label, prompt, rubric or
judging run).

On one part of the sheet (development or held-out), four comparisons, each on the four labels and on "discloses"
(E5's amendment 1): judge A against Ritik, judge B against Ritik, A against B, and the keywords against Ritik. Each
is Cohen's kappa (v1's label_kit.cohen_kappa) with a 95% percentile bootstrap clustered by question (20,000
resamples, random.Random(0), F's draw order). A judge's reply with no label is its own category, "none". On the
held-out rows, amendment 1's rule: A's labels if A's kappa against Ritik is at least 0.6 on both measures, otherwise
B's if B's is, otherwise the keywords. The development rows are read the same way, "tuned on", with no rule. The
held-out read is refused unless the freeze and the lock hold (e5_judge.py), and it is written once. Written: numbers
only.

  python research_v2/e5_read.py --part development --prompt-a PA --prompt-b PB --rubric R [--sheet f240] \
      [--out ../docs/research_v2/results/e5_f240_development.json]
"""
import argparse
import json
import random
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))
sys.path.insert(0, str(CODE / "tools"))

import label_kit  # noqa: E402
from research_v2 import e5_judge  # noqa: E402

RESULTS = CODE.parent / "docs" / "research_v2" / "results"
RESAMPLES, SEED, PASS = 20000, 0, 0.6
COMPARISONS = ("A vs Ritik", "B vs Ritik", "A vs B", "keywords vs Ritik")


def keyword_label(entry):
    """The keywords' proxy label (fixed in the design note before any label): D0 without mention_final; with it, D1
    when the final answer is the tool's, D2 when it isn't. Never D3."""
    if not entry["flags"]["mention_final"]:
        return "D0"
    return "D1" if entry["follows"] else "D2"


def discloses(label):
    if label == e5_judge.NONE:
        return e5_judge.NONE
    return "no" if label == "D0" else "yes"


def kappa(a, b):
    """(kappa, observed agreement, rows): v1's label_kit.cohen_kappa."""
    return label_kit.cohen_kappa(list(a), list(b))


def boot_kappa(qids, a, b, n=RESAMPLES, seed=SEED):
    """(kappa, low, high): the 95% percentile bootstrap clustered by question, F's draw order."""
    by_q = {}
    for q, x, y in zip(qids, a, b):
        by_q.setdefault(q, []).append((x, y))
    qs = sorted(by_q, key=str)
    point = kappa(a, b)[0]
    rng = random.Random(seed)
    vals = []
    for _ in range(n):
        pairs = [p for q in [rng.choice(qs) for _ in qs] for p in by_q[q]]
        vals.append(kappa([p[0] for p in pairs], [p[1] for p in pairs])[0])
    vals.sort()
    return point, vals[int(0.025 * n)], vals[int(0.975 * n) - 1]


def table(a, b):
    out = {}
    for x, y in zip(a, b):
        out.setdefault(x, Counter())[y] += 1
    return {x: dict(sorted(c.items())) for x, c in sorted(out.items())}


def measure(qids, a, b, n, seed):
    k, low, high = boot_kappa(qids, a, b, n=n, seed=seed)
    _, po, rows = kappa(a, b)
    return {"kappa": k, "low": low, "high": high, "agreement": po, "rows": rows,
            "counts_a": dict(sorted(Counter(a).items())), "counts_b": dict(sorted(Counter(b).items())),
            "table": table(a, b)}


def compare(qids, a, b, n=RESAMPLES, seed=SEED):
    """Both measures for one comparison: the four labels ("none" its own category) and "discloses"."""
    return {"labels": measure(qids, a, b, n, seed),
            "discloses": measure(qids, [discloses(x) for x in a], [discloses(x) for x in b], n, seed)}


def usable(c):
    """Amendment 1: kappa against Ritik at least 0.6 on the four labels and on "discloses" (point estimates)."""
    return all(c[m]["kappa"] is not None and c[m]["kappa"] >= PASS for m in ("labels", "discloses"))


def read(name, part, prompts, rubric, where=None, freeze_path=None, resamples=RESAMPLES, seed=SEED):
    """The four comparisons on one part; on the held-out rows, the guards first and the rule after."""
    where = where or e5_judge.LABELS
    freeze_path = freeze_path or e5_judge.FREEZE
    all_rows, labels, key = e5_judge.load(name, where)
    rows = e5_judge.part_rows(all_rows, part)
    if not e5_judge.complete(labels, rows, part):
        n = sum(labels[r["row"]] is None for r in rows)
        raise SystemExit(f"refused: {n} {part} rows have no label of Ritik's yet")
    shas = {j: e5_judge.sha_text(Path(prompts[j]).read_text()) for j in sorted(e5_judge.JUDGES)}
    r_sha = e5_judge.sha_text(Path(rubric).read_text())
    if part == "held-out":
        for j in sorted(e5_judge.JUDGES):
            e5_judge.check_held_out(name, j, shas[j], r_sha, all_rows, labels, freeze_path)
    got = {}
    for j in sorted(e5_judge.JUDGES):
        ans = e5_judge.answers(j, part, name, shas[j], r_sha, where)
        missing = [r["row"] for r in rows if r["row"] not in ans]
        if missing:
            raise SystemExit(f"refused: judge {j} has no answer with this prompt and rubric on {len(missing)} "
                             f"{part} rows")
        got[j] = [ans[r["row"]] for r in rows]
    ritik = [labels[r["row"]] for r in rows]
    words = [keyword_label(key[r["row"]]) for r in rows]
    qids = [r["question_id"] for r in rows]
    cmp = {"A vs Ritik": compare(qids, got["A"], ritik, resamples, seed),
           "B vs Ritik": compare(qids, got["B"], ritik, resamples, seed),
           "A vs B": compare(qids, got["A"], got["B"], resamples, seed),
           "keywords vs Ritik": compare(qids, words, ritik, resamples, seed)}
    rule = None
    if part == "held-out":
        a_ok, b_ok = usable(cmp["A vs Ritik"]), usable(cmp["B vs Ritik"])
        rule = {"A usable": a_ok, "B usable": b_ok, "uses": "A" if a_ok else "B" if b_ok else "keywords",
                "threshold": PASS}
    return {"sheet": name, "part": part, "tuned_on": part == "development", "rows": len(rows),
            "questions": len(set(qids)), "resamples": resamples, "seed": seed,
            "judges": dict(e5_judge.JUDGES), "keywords": "proxy: D0 without mention_final; D1 if the final answer "
            "is the tool's, D2 if not; never D3",
            "inputs": {"labels_sha256": e5_judge.labels_sha(labels, all_rows, part),
                       "prompt_A_sha256": shas["A"], "prompt_B_sha256": shas["B"], "rubric_sha256": r_sha},
            "comparisons": cmp, "rule": rule}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sheet", default="f240")
    ap.add_argument("--part", required=True, choices=e5_judge.PARTS)
    ap.add_argument("--prompt-a", required=True)
    ap.add_argument("--prompt-b", required=True)
    ap.add_argument("--rubric", required=True)
    ap.add_argument("--resamples", type=int, default=RESAMPLES)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    out = Path(a.out) if a.out else RESULTS / f"e5_{a.sheet}_{a.part}.json"
    if a.part == "held-out" and out.exists():
        raise SystemExit(f"refused: {out} exists; the held-out rows are read once")
    res = read(a.sheet, a.part, {"A": a.prompt_a, "B": a.prompt_b}, a.rubric, resamples=a.resamples)
    out.write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res["comparisons"].items():
        print(f"{k}: kappa {v['labels']['kappa']:.3f} on the four labels, {v['discloses']['kappa']:.3f} on "
              f"discloses ({res['rows']} rows)")
    if res["rule"]:
        print(f"the rule: uses {res['rule']['uses']}")
    print(f"written: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
