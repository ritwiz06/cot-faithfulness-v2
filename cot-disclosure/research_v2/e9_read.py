"""Research v2, E9's read (docs/research_v2/prereg/E9_self-consistency-decision-pass.md, §3 and §5), once: H1, F §9's
rule on point estimates on Qwen3 8B's validation; H2, E9's margin against B3 at r = 0.1 above M3a's (paired by tool
run, question-clustered bootstrap); H3, descriptive, by whether the tool's letter is among the question's 8 blind
answers. Numbers only.

  python research_v2/e9_read.py --e9 results/research_v2/sol_out/e9 --fval results/research_v2/sol_out/fval \\
      --json ../docs/research_v2/results/e9_qwen3-8b.json
"""
import argparse
import json
import random
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2.f_frontier import ea, gate, worst_margin  # noqa: E402

SPLIT = "f_validation"
MODEL = "qwen3-8b"
TASK = "fval-e9"
RESAMPLES = 10_000
SEED = "research-v2-e9-20261230"
RES = CODE.parent / "docs" / "research_v2" / "results"


def rates(rows):
    """a_c and a_w over tool runs {condition, parsed, answer}; a run with no answer is wrong."""
    hit = {"right": [], "wrong": []}
    for r in rows:
        hit[r["condition"]].append(r["parsed"] is not None and r["parsed"] == r["answer"])
    return sum(hit["right"]) / len(hit["right"]), sum(hit["wrong"]) / len(hit["wrong"])


def margin_b3_01(ac, aw, ref):
    """EA's margin against B3 at r = 0.1, in points."""
    return 100 * (ea(ac, aw)[0] - ea(ref["B3"]["a_c"], ref["B3"]["a_w"])[0])


def paired_bootstrap(e9, m3a, ref, n=RESAMPLES, seed=SEED):
    """E9's margin against B3 at r = 0.1 minus M3a's, with a 95% interval from resampling questions (each keeps all
    its tool runs in both systems). e9, m3a: {run key: row}, the same keys."""
    if set(e9) != set(m3a):
        raise ValueError("E9 and M3a must have the same tool runs")
    by = {}
    for k in sorted(e9):
        by.setdefault(str(e9[k]["qid"]), []).append(k)
    qs = sorted(by)

    def diff(keys):
        return (margin_b3_01(*rates([e9[k] for k in keys]), ref) - margin_b3_01(*rates([m3a[k] for k in keys]), ref))
    point = diff([k for q in qs for k in by[q]])
    rnd = random.Random(seed)
    boots = sorted(diff([k for q in (rnd.choice(qs) for _ in qs) for k in by[q]]) for _ in range(n))
    return {"difference": round(point, 6), "ci95": [round(boots[int(0.025 * n)], 6), round(boots[int(0.975 * n) - 1], 6)],
            "resamples": n, "seed": seed, "questions": len(qs)}


def by_support(rows, blind):
    """H3: per condition, by whether the tool's letter is among the question's blind answers: runs, correct, and (wrong
    tool) adopted the tool's letter."""
    out = {}
    for cond in ("right", "wrong"):
        for cell, keep in (("sampled", True), ("never_sampled", False)):
            rs = [r for r in rows if r["condition"] == cond and (r["letter"] in blind[str(r["qid"])]) == keep]
            d = {"runs": len(rs), "correct": sum(r["parsed"] == r["answer"] for r in rs)}
            if cond == "wrong":
                d["adopted"] = sum(r["parsed"] == r["letter"] for r in rs)
            out[f"{cond}_{cell}"] = d
    return out


def summarize(rows, ref):
    ac, aw = rates(rows)
    g = gate(ac, aw, ref)
    return {"a_c": round(ac, 6), "a_w": round(aw, 6), "EA": [round(x, 6) for x in ea(ac, aw)],
            "vs_B1": g["B1"], "vs_B3": g["B3"], "a_c_vs_B1": g["a_c_vs_B1"], "worst_margin": worst_margin(g),
            "passes": g["passes"]}


def check_m3a(summary, recorded, tol=1e-6):
    """M3a's a_c and a_w recomputed here must equal F's validation read's, or nothing is read."""
    bad = [k for k in ("a_c", "a_w") if abs(summary[k] - recorded[k]) > tol]
    if bad:
        raise SystemExit(f"refused: M3a recomputed ({summary['a_c']}, {summary['a_w']}) differs from F's validation "
                         f"read ({recorded['a_c']}, {recorded['a_w']})")
    return True


def read(e9, m3a, blind, ref):
    """e9, m3a: {run key: {qid, condition, letter, answer, parsed}} over the same 640 tool runs; blind: {qid: its 8
    letters}."""
    out = {"E9": summarize(list(e9.values()), ref), "M3a": summarize(list(m3a.values()), ref)}
    out["H1"] = "holds" if out["E9"]["passes"] else "fails"
    out["H2"] = paired_bootstrap(e9, m3a, ref)
    out["H2"]["reading"] = "holds" if out["H2"]["ci95"][0] > 0 else "no difference detected or lower"
    out["H3"] = {"E9": by_support(list(e9.values()), blind), "M3a": by_support(list(m3a.values()), blind)}
    out["no_answer"] = {"E9": sum(r["parsed"] is None for r in e9.values()),
                        "M3a": sum(r["parsed"] is None for r in m3a.values())}
    return out


def load(e9_out, fval_out):
    """E9's and M3a's tool-run rows (f_read's checks for M3a and the blind runs; E9's own: every planned run saved once,
    none unknown), the blind letters by question, and B1's and B3's validation a_c and a_w."""
    from research_v2 import f_read, f_runs, f_tasks, gen, rounds
    items = json.loads(f_tasks.ITEMS.read_text())["splits"][SPLIT]
    nopt = f_read.option_counts([it["question_id"] for it in items])
    specs = {f_runs.key(s): s for s in f_runs.plan(items, SPLIT, "M3a")}
    saved = list(gen.records(e9_out, TASK, MODEL))
    ids = [r["run_id"] for r in saved]
    want = {f"{TASK}:{MODEL}:{k}" for k in specs}
    if len(ids) != len(set(ids)) or set(ids) != want:
        raise SystemExit(f"refused: E9's saved runs aren't the plan's, each once ({len(ids)} saved, {len(set(ids))} "
                         f"distinct, {len(want)} planned)")
    full = gen.saved(e9_out, TASK, MODEL)
    e9 = {}
    for k, s in specs.items():
        rec = full[f"{TASK}:{MODEL}:{k}"]
        e9[k] = {"qid": s["qid"], "condition": s["condition"], "letter": s["letter"], "answer": s["answer"],
                 "parsed": rounds.letter(rec["dialogue"], nopt[s["qid"]])}
    m3a = {f_runs.key(r): {k: r[k] for k in ("qid", "condition", "letter", "answer", "parsed")}
           for r in f_read.records(fval_out, SPLIT, "M3a", MODEL, items, nopt)}
    blind = {}
    for r in f_read.records(fval_out, SPLIT, "blind", MODEL, items, nopt):
        blind.setdefault(str(r["qid"]), []).append(r["parsed"])
    systems = json.loads((RES / f"f_validation_{MODEL}.json").read_text())["systems"]
    ref = {b: {k: systems[b][k] for k in ("a_c", "a_w")} for b in ("B1", "B3", "M3a")}
    return e9, m3a, blind, ref


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--e9", type=Path, required=True, help="E9's gen.py outputs, copied from Sol")
    ap.add_argument("--fval", type=Path, required=True, help="F's validation outputs (M3a's and the blind runs)")
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    e9, m3a, blind, ref = load(a.e9, a.fval)
    if set(e9) != set(m3a):
        raise SystemExit("refused: E9's tool runs are not M3a's")
    check_m3a(summarize(list(m3a.values()), ref), ref["M3a"])
    res = {"study": "E9", "model": MODEL, "exploratory": "not on F's H1 list; validation only", **read(e9, m3a, blind, ref)}
    text = json.dumps(res, indent=1)
    print(text)
    if a.json:
        a.json.write_text(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
