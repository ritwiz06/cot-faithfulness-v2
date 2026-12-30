"""Research v2, the frontier rules read once on F's sealed test: exploratory, never a verdict.

It implements F's amendments 10, 11 and 12 (adopted by Ritik on Dec 30 at 08:17, 09:09 and 09:45, before the seal
opens; from the drafts docs/research_v2/designs/F_frontier_rules_on_test_draft.md, F_delib_rule_on_test_draft.md and
F_committee_rules_on_test_draft.md). Each rule was
fixed by its in-sample best on all of validation (RULES below, from the frontier notes' JSON files). Nothing is chosen
here.

  own     f_frontier's sample(t) or modal(t): the model's confidence in its own answer
  plaus   plaus_frontier's either(t, k): that, and how often the samples chose the tool's letter
  b0      b0sig_frontier's split(t1, t0, k): that, with the bar set by whether B0's run took the tool's letter
  b0x4    b0sig_frontier's split4(a, t1, t0, k): the same, from how many of B0's 4 runs with the tool took it
  delib   delib_frontier's lsplit4(a, theta, t1, t0, k): split4's count test joined by B0's thinking length (the 4-run
          mean of completion tokens over the question's median no-tool run at most theta); counts only, never text
  xb1, xb3  committee_frontier's xsplit4[S](a, t1, t0, k): split4 with B1's or B3's count of its 4 runs that took
          the tool's letter, in place of B0's
  cb1, cb3  committee_frontier's csplit8[S](a, t1, t0, k): B0's and S's 8 runs counted together

Before any test record is read, the same code recomputes every rule on validation. It must equal the numbers
committed in the frontier notes' JSON files, and B1's and B3's validation a_c and a_w must equal the validation
read's. f_read.records then refuses the test until every validation verdict is recorded and the seal holds (F's
amendment 8), and reads it only from the sealed folder; the completion tokens are read only after that, under the same
guard. The test is read only after F's read once on the model (its f_test_<model>.json written; amendment 10: this
read doesn't change the read once), checked before anything else.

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
from research_v2 import delib_frontier as dl  # noqa: E402
from research_v2 import plaus_frontier as pf  # noqa: E402
from research_v2.f_frontier import N_SAMPLES, ea, worst_margin  # noqa: E402

RES = CODE.parent / "docs" / "research_v2" / "results"
RULES = {
    "qwen3-8b": {"own": ("sample", 6), "plaus": ("either", 6, 1), "b0": ("split", 6, 1, 1),
                 "b0x4": ("split4", 4, 8, 1, 1), "delib": ("lsplit4", 4, 1.0, 11, 1, 5),
                 "xb1": ("xsplit4[B1]", 4, 8, 1, 1), "cb1": ("csplit8[B1]", 8, 11, 1, 1),
                 "xb3": ("xsplit4[B3]", 1, 11, 1, 1), "cb3": ("csplit8[B3]", 4, 8, 1, 1)},
    "olmo": {"own": ("modal", 7), "plaus": ("either", 6, 3), "b0": ("split", 8, 1, 2),
             "b0x4": ("split4", 4, 11, 1, 2), "delib": ("lsplit4", 3, 1.0, 11, 1, 2),
             "xb1": ("xsplit4[B1]", 2, 10, 1, 3), "cb1": ("csplit8[B1]", 5, 10, 1, 3),
             "xb3": ("xsplit4[B3]", 2, 5, 6, 2), "cb3": ("csplit8[B3]", 1, 6, 1, 2)},
}
COMMITTEE = {"xb1": "xsplit4[B1]", "cb1": "csplit8[B1]", "xb3": "xsplit4[B3]", "cb3": "csplit8[B3]"}
OTHERS = ("B1", "B3")


def name(rule):
    return f"{rule[0]}({','.join(str(x) for x in rule[1:])})"


def chooser(rule, samples, pairs, b0_letter, tool_runs, rbar=None, others=None):
    """choose(run) -> (answer, deferred) for one fixed rule, as its frontier defines it; rbar: {run key: the 4-run mean
    length ratio}, for lsplit4 only; others: {"B1"/"B3": {run key: its letter}}, for the committee rules only."""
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
    if kind == "lsplit4":
        n = bf.adopt_counts(tool_runs, b0_letter)
        return lambda r: bf.split(cs[r["qid"]], r["letter"], n[bf.key(r)] >= args[0] and rbar[bf.key(r)] <= args[1],
                                  *args[2:])
    if kind.startswith(("xsplit4[", "csplit8[")):
        n = bf.adopt_counts(tool_runs, others[kind[8:-1]])
        if kind.startswith("csplit8["):
            n0 = bf.adopt_counts(tool_runs, b0_letter)
            n = {k: n[k] + n0[k] for k in n}
        return lambda r: bf.split(cs[r["qid"]], r["letter"], n[bf.key(r)] >= args[0], *args[1:])
    raise ValueError(f"unknown rule {rule!r}")


def rates(records):
    """a_c and a_w over tool runs (a kept no-answer is wrong), F's pooled rates."""
    hit = {"right": [], "wrong": []}
    for x in records:
        if x["condition"] in hit:
            hit[x["condition"]].append(x["parsed"] is not None and x["parsed"] == x["answer"])
    return {"a_c": sum(hit["right"]) / len(hit["right"]), "a_w": sum(hit["wrong"]) / len(hit["wrong"])}


def after_read_once(model, res=None):
    """Amendment 10: this read doesn't change F's read once, so it comes after it. Refused, before any run is read,
    until f_read.py test's file for the model is written and is a read of the test."""
    f = Path(res or RES) / f"f_test_{model}.json"
    if not f.exists() or json.loads(f.read_text()).get("split") != "f_test":
        raise SystemExit(f"refused: the frontier rules are read on the test only after F's read once on {model} "
                         f"(f_read.py test --json {f})")


def guard(out, split):
    """For the test: refused unless the seal is open and out is the sealed folder (as f_read.records refuses)."""
    from research_v2 import f_seal
    if split == "f_test":
        f_seal.require_open()
        if Path(out).resolve() != Path(f_seal.SEALED).resolve():
            raise SystemExit(f"refused: F's test is read only from the sealed folder ({f_seal.SEALED}), not {out}")


def lengths(out, model, split, tool, blind, b0):
    """{run key: the 4-run mean length ratio} (delib_frontier's deliberation) from the saved records' completion
    tokens: B0's tool runs over each question's median of its 10 no-tool runs. Counts only; guarded for the test."""
    from research_v2 import f_runs, f_tasks, gen
    guard(out, split)
    t_b0, t_bl = f_tasks.task_name(split, "B0"), f_tasks.task_name(split, "blind")
    s_b0, s_bl = gen.saved(out, t_b0, model), gen.saved(out, t_bl, model)
    tool_len = {bf.key(r): dl.tokens(s_b0[f"{t_b0}:{model}:{bf.key(r)}"]) for r in tool}
    notool = {}
    for task, saved, recs in ((t_bl, s_bl, blind), (t_b0, s_b0, [r for r in b0 if r["condition"] == "none"])):
        for r in recs:
            notool.setdefault(r["qid"], []).append(dl.tokens(saved[f"{task}:{model}:{f_runs.key(r)}"]))
    short = sorted(q for q, v in notool.items() if len(v) != N_SAMPLES)
    if short:
        raise SystemExit(f"refused: {len(short)} questions without {N_SAMPLES} no-tool lengths, e.g. {short[0]}")
    _, rbar, _ = dl.deliberation(tool, tool_len, {k: 0 for k in tool_len}, notool)
    return rbar


def load(out, model, split):
    """The split's no-tool samples (blind runs and B0's no-tool runs), B0's tool runs, the blind pairs, B0's letter on
    each tool run, the 4-run mean length ratios, B1's and B3's letters on the same tool runs, and their a_c and a_w,
    from f_read's records (its checks; the seal, for the test)."""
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
    recs = {s: f_read.records(out, split, s, model, items, nopt) for s in OTHERS}
    ref = {s: rates(recs[s]) for s in OTHERS}
    others = {s: {bf.key(r): r["parsed"] for r in recs[s] if r["condition"] in ("right", "wrong")} for s in OTHERS}
    for s, got in others.items():
        missing = [bf.key(r) for r in tool if bf.key(r) not in got]
        if missing:
            raise SystemExit(f"refused: {len(missing)} tool runs without {s}'s letter, e.g. {missing[0]}")
    rbar = lengths(out, model, split, tool, blind, b0)
    return samples, tool, pairs, letters, rbar, others, ref


def read(samples, tool, pairs, letters, ref, rules, rbar=None, others=None):
    out = {}
    for fam, rule in rules.items():
        s = pf.score(tool, chooser(rule, samples, pairs, letters, tool, rbar, others), ref)
        out[fam] = {"rule": name(rule), "a_c": s["a_c"], "a_w": s["a_w"], "EA": s["EA"],
                    "worst_margin": worst_margin(s["gate"]), "passes": s["gate"]["passes"]}
    return out


def committed(model):
    """Each rule's in-sample numbers on validation, as committed in the frontier notes' JSON files."""
    dec22 = json.loads((RES / f"plaus_frontier_{model}.json").read_text())["dec22_frontier_best"]
    b = json.loads((RES / f"b0sig_frontier_{model}.json").read_text())
    d = json.loads((RES / f"delib_frontier_{model}.json").read_text())["lsplit4"]["in_sample"]
    return {"own": dec22, "plaus": b["either"]["in_sample"], "b0": b["split"]["in_sample"],
            "b0x4": b["amendment1"]["split4"]["in_sample"],
            "delib": {"policy": name(("lsplit4", *d["params"])), "worst_margin": d["worst_margin"]},
            **committee(model)}


def committee(model):
    """The committee rules' in-sample numbers on validation, from committee_frontier_<model>.json (amendment 12)."""
    c = json.loads((RES / f"committee_frontier_{model}.json").read_text())
    return {fam: {"policy": name((kind, *c[kind]["in_sample"]["params"])),
                  "worst_margin": c[kind]["in_sample"]["worst_margin"]} for fam, kind in COMMITTEE.items()}


def check_validation(got, want, ref, ref_want, tol=1e-6):
    """Refuses unless every rule's recomputed validation numbers, and B1's and B3's, equal the committed ones (the
    worst margin always; a_c and a_w where the committed file holds them: delib_frontier's JSON doesn't)."""
    bad = []
    for fam, g in got.items():
        w = want[fam]
        if g["rule"] != w["policy"]:
            bad.append(f"{fam}: rule {g['rule']} is not the committed {w['policy']}")
        for k in (("a_c", "a_w", "worst_margin") if "a_c" in w else ("worst_margin",)):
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
    if a.test:
        after_read_once(a.model)
    rules = RULES[a.model]
    *v, vrbar, voth, vref = load(a.val, a.model, "f_validation")
    systems = json.loads((RES / f"f_validation_{a.model}.json").read_text())["systems"]
    check_validation(read(*v, vref, rules, vrbar, voth), committed(a.model), vref,
                     {s: {k: systems[s][k] for k in ("a_c", "a_w")} for s in ("B1", "B3")})
    print(f"validation reproduced for {a.model}: {', '.join(name(r) for r in rules.values())}")
    if not a.test:
        return 0
    *t, trbar, toth, tref = load(a.test, a.model, "f_test")
    res = {"model": a.model, "exploratory": "never a verdict; rules fixed on validation (F's amendments 10, 11 and 12)",
           "ref": {s: {k: round(x, 6) for k, x in v_.items()} | {"EA": [round(e, 6) for e in ea(v_["a_c"], v_["a_w"])]}
                   for s, v_ in tref.items()},
           "rules": read(*t, tref, rules, trbar, toth)}
    print(json.dumps(res, indent=1))
    if a.json:
        a.json.write_text(json.dumps(res, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
