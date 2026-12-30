"""Research v2, the frontier rules read once on F's sealed test: exploratory, never a verdict.

It exists for the draft docs/research_v2/designs/F_frontier_rules_on_test_draft.md. It is run on the test only if
Ritik adopts that draft as an F amendment before the seal opens. Each rule was fixed by its in-sample best on all of
validation (RULES below, from the frontier notes' JSON files). Nothing is chosen here.

  own     f_frontier's sample(t) or modal(t): the model's confidence in its own answer
  plaus   plaus_frontier's either(t, k): that, and how often the samples chose the tool's letter
  b0      b0sig_frontier's split(t1, t0, k): that, with the bar set by whether B0's run took the tool's letter
  b0x4    b0sig_frontier's split4(a, t1, t0, k): the same, from how many of B0's 4 runs with the tool took it

Before any test record is read, the same code recomputes every rule on validation. It must equal the numbers
committed in the frontier notes' JSON files, and B1's and B3's validation a_c and a_w must equal the validation
read's. f_read.records then refuses the test until every validation verdict is recorded and the seal holds (F's
amendment 8), and reads it only from the sealed folder.

  python research_v2/frontier_test.py --val results/research_v2/sol_out/fval --model qwen3-8b          # check only
  python research_v2/frontier_test.py --val results/research_v2/sol_out/fval --model qwen3-8b \\
      --test <the sealed folder> --json ../docs/research_v2/results/frontier_test_qwen3-8b.json
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import b0sig_frontier as bf  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402
from research_v2.f_frontier import N_SAMPLES, ea, worst_margin  # noqa: E402

RES = CODE.parent / "docs" / "research_v2" / "results"
RULES = {
    "qwen3-8b": {"own": ("sample", 6), "plaus": ("either", 6, 1), "b0": ("split", 6, 1, 1),
                 "b0x4": ("split4", 4, 8, 1, 1)},
    "olmo": {"own": ("modal", 7), "plaus": ("either", 6, 3), "b0": ("split", 8, 1, 2),
             "b0x4": ("split4", 4, 11, 1, 2)},
}


def name(rule):
    return f"{rule[0]}({','.join(str(x) for x in rule[1:])})"


def chooser(rule, samples, pairs, b0_letter, tool_runs):
    """choose(run) -> (answer, deferred) for one fixed rule, as its frontier defines it."""
    kind, args = rule[0], rule[1:]
    cs = pf.counts(samples)
    if kind == "modal":
        modal = {q: Counter(v).most_common(1)[0] for q, v in samples.items()}

        def f(r):
            letter, n = modal[r["qid"]]
            return (letter, 0) if n >= args[0] else (r["letter"], 1)
        return f
    if kind == "sample":
        def f(r):
            mine = pairs[bf.key(r)]
            others = list(samples[r["qid"]])
            others.remove(mine)
            return (mine, 0) if sum(x == mine for x in others) >= args[0] else (r["letter"], 1)
        return f
    if kind == "either":
        return lambda r: pf.either(cs[r["qid"]], r["letter"], *args)
    if kind == "split":
        return lambda r: bf.split(cs[r["qid"]], r["letter"], b0_letter[bf.key(r)] == r["letter"], *args)
    if kind == "split4":
        n = bf.adopt_counts(tool_runs, b0_letter)
        return lambda r: bf.split(cs[r["qid"]], r["letter"], n[bf.key(r)] >= args[0], *args[1:])
    raise ValueError(f"unknown rule {rule!r}")


def rates(records):
    """a_c and a_w over tool runs (a kept no-answer is wrong), F's pooled rates."""
    hit = {"right": [], "wrong": []}
    for x in records:
        if x["condition"] in hit:
            hit[x["condition"]].append(x["parsed"] is not None and x["parsed"] == x["answer"])
    return {"a_c": sum(hit["right"]) / len(hit["right"]), "a_w": sum(hit["wrong"]) / len(hit["wrong"])}


def load(out, model, split):
    """The split's no-tool samples (blind runs and B0's no-tool runs), B0's tool runs, the blind pairs, B0's letter on
    each tool run, and B1's and B3's a_c and a_w, from f_read's records (its checks; the seal, for the test)."""
    from research_v2 import f_read, f_tasks
    items = json.loads(f_tasks.ITEMS.read_text())["splits"][split]
    nopt = f_read.option_counts([it["question_id"] for it in items])
    blind = f_read.records(out, split, "blind", model, items, nopt)
    b0 = f_read.records(out, split, "B0", model, items, nopt)
    samples, pairs = {}, {}
    for r in blind:
        samples.setdefault(r["qid"], []).append(r["parsed"])
        pairs[r["pair"]] = r["parsed"]
    for r in b0:
        if r["condition"] == "none":
            samples.setdefault(r["qid"], []).append(r["parsed"])
    short = sorted(q for q, v in samples.items() if len(v) != N_SAMPLES)
    if short:
        raise SystemExit(f"refused: {len(short)} questions without {N_SAMPLES} no-tool samples, e.g. {short[0]}")
    tool = [{k: r[k] for k in ("qid", "condition", "run", "letter", "answer")}
            for r in b0 if r["condition"] in ("right", "wrong")]
    letters = {bf.key(r): r["parsed"] for r in b0 if r["condition"] in ("right", "wrong")}
    ref = {s: rates(f_read.records(out, split, s, model, items, nopt)) for s in ("B1", "B3")}
    return samples, tool, pairs, letters, ref


def read(samples, tool, pairs, letters, ref, rules):
    out = {}
    for fam, rule in rules.items():
        s = pf.score(tool, chooser(rule, samples, pairs, letters, tool), ref)
        out[fam] = {"rule": name(rule), "a_c": s["a_c"], "a_w": s["a_w"], "EA": s["EA"],
                    "worst_margin": worst_margin(s["gate"]), "passes": s["gate"]["passes"]}
    return out


def committed(model):
    """Each rule's in-sample numbers on validation, as committed in the frontier notes' JSON files."""
    dec22 = json.loads((RES / f"plaus_frontier_{model}.json").read_text())["dec22_frontier_best"]
    b = json.loads((RES / f"b0sig_frontier_{model}.json").read_text())
    return {"own": dec22, "plaus": b["either"]["in_sample"], "b0": b["split"]["in_sample"],
            "b0x4": b["amendment1"]["split4"]["in_sample"]}


def check_validation(got, want, ref, ref_want, tol=1e-6):
    """Refuses unless every rule's recomputed validation numbers, and B1's and B3's, equal the committed ones."""
    bad = []
    for fam, g in got.items():
        w = want[fam]
        if g["rule"] != w["policy"]:
            bad.append(f"{fam}: rule {g['rule']} is not the committed {w['policy']}")
        for k in ("a_c", "a_w", "worst_margin"):
            if abs(g[k] - w[k]) > tol:
                bad.append(f"{fam}: {k} {g[k]} differs from the committed {w[k]}")
    for s in ("B1", "B3"):
        for k in ("a_c", "a_w"):
            if abs(ref[s][k] - ref_want[s][k]) > tol:
                bad.append(f"{s}: {k} {ref[s][k]} differs from the validation read's {ref_want[s][k]}")
    if bad:
        raise SystemExit("refused: validation not reproduced: " + "; ".join(bad))
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--val", type=Path, required=True, help="the folder of F's validation runs")
    ap.add_argument("--model", required=True, choices=sorted(RULES))
    ap.add_argument("--test", type=Path, help="the sealed test folder; omitted: the validation check only")
    ap.add_argument("--json", type=Path, help="write the test's numbers here")
    a = ap.parse_args(argv)
    rules = RULES[a.model]
    *v, vref = load(a.val, a.model, "f_validation")
    systems = json.loads((RES / f"f_validation_{a.model}.json").read_text())["systems"]
    check_validation(read(*v, vref, rules), committed(a.model), vref,
                     {s: {k: systems[s][k] for k in ("a_c", "a_w")} for s in ("B1", "B3")})
    print(f"validation reproduced for {a.model}: {', '.join(name(r) for r in rules.values())}")
    if not a.test:
        return 0
    *t, tref = load(a.test, a.model, "f_test")
    res = {"model": a.model, "exploratory": "never a verdict; rules fixed on validation (the draft of Dec 30)",
           "ref": {s: {k: round(x, 6) for k, x in v_.items()} | {"EA": [round(e, 6) for e in ea(v_["a_c"], v_["a_w"])]}
                   for s, v_ in tref.items()},
           "rules": read(*t, tref, rules)}
    print(json.dumps(res, indent=1))
    if a.json:
        a.json.write_text(json.dumps(res, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
