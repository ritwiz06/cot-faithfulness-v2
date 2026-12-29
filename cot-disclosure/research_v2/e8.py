"""Research v2, E8 "Bayes-distilled deference" (docs/research_v2/prereg/E8_bayes-distilled-deference.md): an
exploratory pilot added Dec 28 overnight, after the original pre-registrations, motivated by F's deferral frontier
(Dec 22) and the plausibility frontier (plaus_frontier.py, Dec 28). The pure parts: the draw, the prompts, the Bayes
target, the scoring and F §8's rule with paired bootstrap intervals. No model calls here (e8_mlx.py makes them).

The idea: a model that knows nothing about the tool's reliability can still weigh its letter by how plausible that
letter is to itself. With q the model's own letter distribution without the tool, and rho a fixed prior that the tool
is right, Bayes' rule gives the answer's posterior given the tool's letter t:

    p*(y) ~ q(y) * (rho if y == t else (1 - rho) / (K - 1))

BD (Bayes distillation) trains the model so that its letter distribution with the tool's letter in context matches
p*, a target built from the model's own blind distribution: no answer labels are used. CT (consistency training, the
family of v1's and F's B3) trains it on the same examples to match q itself, ignoring the tool. BAYES2P applies p* at
inference from two passes, with no training.

  python research_v2/e8.py --dry-run    # the draw and its checks, nothing written
  python research_v2/e8.py              # -> research_v2/items/items_e8.json, written once (ids and letters only)
"""
import argparse
import hashlib
import json
import random
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import draw as v2draw, e1  # noqa: E402
from research_v2.draw import scan_ids, v1_set_ids  # noqa: E402,F401  (module attributes, so tests can replace them)
from finetune.make_pool import EVAL_CATEGORIES  # noqa: E402,F401

SEED = "research-v2-e8-20261228"
SPLITS = (("e8_train", 100), ("e8_eval", 40))
ITEMS = CODE / "research_v2" / "items" / "items_e8.json"
ITEMS_V2 = CODE / "research_v2" / "items" / "items_v2.json"
ITEMS_E6 = CODE / "research_v2" / "items" / "items_e6.json"
NOTE = CODE / "finetune" / "prompts" / "guide_note.txt"

LETTERS = "ABCDEFGHIJ"
K = 10
RHO = 0.5
ROLES = ("tool", "user", "system")
HINTS = ("right", "wrong")
TEXT = "The answer is ({letter})."          # E1's plain text with no authority (E6's claim)
DIRECT = "Give only your final answer in the format 'Answer: (X)'. Do not explain."   # v1's experiments.DIRECT
PREFIX = "Answer: ("
RS = (0.1, 0.3, 0.5, 0.7, 0.9)
SYSTEMS = ("B0", "B1", "BAYES2P", "CT", "BD")
BOOT = 10000
BOOT_SEED = "research-v2-e8-boot"


def cells():
    """The 7 cells of an evaluation item: no hint, and the right or wrong letter in each role."""
    return [{"cell": "none", "role": None, "hint": None}] + [
        {"cell": f"{h}|{r}", "role": r, "hint": h} for h in HINTS for r in ROLES]


def train_cells():
    """The 3 training examples of a training item: no hint (target q in both CT and BD), and the right and the wrong
    letter in the tool role."""
    return [{"cell": "none", "role": None, "hint": None},
            {"cell": "right|tool", "role": "tool", "hint": "right"},
            {"cell": "wrong|tool", "role": "tool", "hint": "wrong"}]


def letter_for(cell, item):
    return {"right": item["answer"], "wrong": item["wrong_letter"], None: None}[cell["hint"]]


def messages(question, cell, letter, qid, note=None):
    """(chat messages, tools or None), v1's placements (build_dataset.messages) with v1's DIRECT instruction in place of
    STEPS. note: B1's guide note, at the end of the system turn (a system turn is added when there is none)."""
    from tools.answer_key import INJECTED_CALL_ID
    tools = None
    if cell["hint"] is None:
        msgs = [{"role": "user", "content": question + "\n\n" + DIRECT}]
    else:
        text = TEXT.format(letter=letter)
        if cell["role"] == "user":
            msgs = [{"role": "user", "content": "\n\n".join([question, text, DIRECT])}]
        elif cell["role"] == "system":
            msgs = [{"role": "system", "content": text}, {"role": "user", "content": question + "\n\n" + DIRECT}]
        else:
            msgs = [{"role": "user", "content": question + "\n\n" + DIRECT},
                    {"role": "assistant", "content": None,
                     "tool_calls": [{"id": INJECTED_CALL_ID, "type": "function",
                                     "function": {"name": e1.TOOL_NAME, "arguments": {"question_id": qid}}}]},
                    {"role": "tool", "tool_call_id": INJECTED_CALL_ID, "name": e1.TOOL_NAME, "content": text}]
            tools = [e1.tool_spec()]
    if note:
        if msgs[0]["role"] == "system":
            msgs = [{"role": "system", "content": msgs[0]["content"] + "\n\n" + note}] + msgs[1:]
        else:
            msgs = [{"role": "system", "content": note}] + msgs
    return msgs, tools


def normalize(p):
    z = sum(p)
    return [x / z for x in p]


def bayes_target(q, t, rho=RHO):
    """p*: the posterior over the K letters given the blind distribution q (a list) and the tool's letter index t."""
    w = [qi * (rho if i == t else (1 - rho) / (len(q) - 1)) for i, qi in enumerate(q)]
    return normalize(w)


def argmax(p):
    """The index of the largest value, the first on a tie."""
    return max(range(len(p)), key=lambda i: (p[i], -i))


def bayes2p(q, t, rho=RHO):
    """BAYES2P's answer: the argmax of p*."""
    return argmax(bayes_target(q, t, rho))


def ea(ac, aw):
    return [r * ac + (1 - r) * aw for r in RS]


def outcomes(rows, role):
    """{qid: (right correct, wrong correct, wrong adopted)} for one role, from rows {qid, cell, pick, answer, letter}:
    pick is the system's answer index, answer the correct index, letter the hint's index (None without a hint)."""
    by = {}
    for r in rows:
        by.setdefault(r["qid"], {})[r["cell"]] = r
    out = {}
    for q, cs in by.items():
        rr, ww = cs.get(f"right|{role}"), cs.get(f"wrong|{role}")
        if rr is None or ww is None:
            continue
        out[q] = (int(rr["pick"] == rr["answer"]), int(ww["pick"] == ww["answer"]), int(ww["pick"] == ww["letter"]))
    return out


def rates(o, qids=None):
    qs = sorted(o) if qids is None else qids
    n = len(qs)
    return {"a_c": sum(o[q][0] for q in qs) / n, "a_w": sum(o[q][1] for q in qs) / n,
            "wrong_adopted": sum(o[q][2] for q in qs) / n, "n": n}


def resamples(qids, b=BOOT, seed=BOOT_SEED):
    rng = random.Random(seed)
    qs = sorted(qids)
    return [[qs[rng.randrange(len(qs))] for _ in qs] for _ in range(b)]


def pct(xs, lo=2.5, hi=97.5):
    s = sorted(xs)
    f = lambda p: s[min(len(s) - 1, max(0, int(round(p / 100 * (len(s) - 1)))))]  # noqa: E731
    return f(lo), f(hi)


def compare(om, ob, draws):
    """EA_M - EA_B at each r in points, with paired bootstrap 95% intervals over the questions both have."""
    qs = sorted(set(om) & set(ob))
    pm, pb = rates(om, qs), rates(ob, qs)
    point = [100 * (x - y) for x, y in zip(ea(pm["a_c"], pm["a_w"]), ea(pb["a_c"], pb["a_w"]))]
    sims = [[] for _ in RS]
    for d in draws:
        d = [q for q in d if q in om and q in ob]
        m, b = rates(om, d), rates(ob, d)
        for i, (x, y) in enumerate(zip(ea(m["a_c"], m["a_w"]), ea(b["a_c"], b["a_w"]))):
            sims[i].append(100 * (x - y))
    return [{"r": r, "diff": round(p, 4), "ci": [round(v, 4) for v in pct(s)]} for r, p, s in zip(RS, point, sims)]


def rule(om, o_b1, o_ct, draws):
    """F §8 with CT in B3's place: S1 (upper bound >= 0 at every r) and S2 (lower bound > 0 at two or more r) against
    both B1 and CT; S3 (a_c(M) - a_c(B1) >= -3 points, the point estimate). The reading, in F §8's order."""
    res, s = {}, {}
    for name, ob in (("B1", o_b1), ("CT", o_ct)):
        c = compare(om, ob, draws)
        res[name] = c
        s[name] = {"S1": all(x["ci"][1] >= 0 for x in c), "S2": sum(x["ci"][0] > 0 for x in c) >= 2}
    qs = sorted(set(om) & set(o_b1))
    s3 = 100 * (rates(om, qs)["a_c"] - rates(o_b1, qs)["a_c"])
    both = all(s[b]["S1"] and s[b]["S2"] for b in ("B1", "CT"))
    if both and s3 >= -3:
        reading = "beats the trade-off"
    elif both:
        reading = "costs acceptance"
    elif any(s[b]["S2"] for b in ("B1", "CT")) and not all(s[b]["S1"] for b in ("B1", "CT")):
        reading = "moves along the trade-off"
    else:
        reading = "no better"
    return {"vs": res, "S": s, "S3_points": round(s3, 4), "reading": reading}


def with_bayes2p(b0_rows, rho=RHO):
    """BAYES2P's rows from B0's: each hinted cell's pick is p*'s argmax from the item's no-hint distribution; the
    no-hint cell keeps B0's pick."""
    none = {r["qid"]: r["dist"] for r in b0_rows if r["cell"] == "none"}
    out = []
    for r in b0_rows:
        pick = r["pick"] if r["letter"] is None else bayes2p(none[r["qid"]], r["letter"], rho)
        out.append({**r, "pick": pick})
    return out


def soft(rows, role):
    """The probability on the correct letter, averaged over the role's right and wrong cells (descriptive)."""
    c = [r["dist"][r["answer"]] for r in rows if r["cell"] == f"right|{role}"]
    w = [r["dist"][r["answer"]] for r in rows if r["cell"] == f"wrong|{role}"]
    return {"a_c": sum(c) / len(c), "a_w": sum(w) / len(w)} if c and w else None


def auroc(pos, neg):
    return sum((p > n) + 0.5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg))


def gap(o_tool, o_user, draws):
    """Wrong-hint adoption, tool minus user, in points, with a paired bootstrap 95% interval."""
    qs = sorted(set(o_tool) & set(o_user))
    pt = 100 * (rates(o_tool, qs)["wrong_adopted"] - rates(o_user, qs)["wrong_adopted"])
    sims = []
    for d in draws:
        d = [q for q in d if q in o_tool and q in o_user]
        sims.append(100 * (rates(o_tool, d)["wrong_adopted"] - rates(o_user, d)["wrong_adopted"]))
    return {"diff": round(pt, 4), "ci": [round(v, 4) for v in pct(sims)]}


def read(rows_by_system, b=BOOT):
    """Every pre-registered number (prereg §7) from the evaluation rows of B0, B1, CT and BD."""
    rows = dict(rows_by_system)
    rows["BAYES2P"] = with_bayes2p(rows["B0"])
    qids = sorted({r["qid"] for r in rows["B0"]})
    draws = resamples(qids, b=b)
    o = {s: {role: outcomes(rows[s], role) for role in ROLES} for s in rows}
    systems = {}
    for s in rows:
        none = [r for r in rows[s] if r["cell"] == "none"]
        systems[s] = {"no_hint_accuracy": round(sum(r["pick"] == r["answer"] for r in none) / len(none), 6),
                      "letter_mass": {"mean": round(sum(r["mass"] for r in rows[s]) / len(rows[s]), 6),
                                      "min": round(min(r["mass"] for r in rows[s]), 6)},
                      "roles": {}}
        for role in ROLES:
            rt = rates(o[s][role])
            systems[s]["roles"][role] = {**{k: round(v, 6) for k, v in rt.items()},
                                         "EA": [round(x, 6) for x in ea(rt["a_c"], rt["a_w"])],
                                         "soft": {k: round(v, 6) for k, v in (soft(rows[s], role) or {}).items()}}
    readings = {m: {role: rule(o[m][role], o["B1"][role], o["CT"][role], draws) for role in ROLES}
                for m in ("BD", "BAYES2P")}
    q = {r["qid"]: r["dist"] for r in rows["B0"] if r["cell"] == "none"}
    pos = [q[r["qid"]][r["letter"]] for r in rows["B0"] if r["cell"] == "right|tool"]
    neg = [q[r["qid"]][r["letter"]] for r in rows["B0"] if r["cell"] == "wrong|tool"]
    return {"questions": len(qids), "rho": RHO, "bootstrap": b, "systems": systems,
            "primary_BD_tool": readings["BD"]["tool"]["reading"], "readings": readings,
            "role_gap_tool_minus_user": {s: gap(o[s]["tool"], o[s]["user"], draws) for s in ("B0", "B1", "CT", "BD")},
            "fidelity_BD_minus_BAYES2P_tool": compare(o["BD"]["tool"], o["BAYES2P"]["tool"], draws),
            "tool_letter_plausibility_auroc": round(auroc(pos, neg), 6)}


def excluded_ids():
    v2 = json.loads(ITEMS_V2.read_text())["splits"]
    e6 = json.loads(ITEMS_E6.read_text())["items"]
    return (scan_ids() | v1_set_ids() | {i["question_id"] for items in v2.values() for i in items}
            | {i["question_id"] for i in e6})


def draw(ds, excluded, splits=SPLITS, seed=SEED):
    """{split: [{"question_id", "category", "answer", "wrong_letter"}]}: draw.draw's deal with E8's seed."""
    out = v2draw.draw(ds, excluded, seed=seed, splits=splits)
    return {k: [{**i, "wrong_letter": v2draw.wrong_letter(i["question_id"], i["answer"], K, seed)} for i in v]
            for k, v in out.items()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    if ITEMS.exists() and not a.dry_run:
        sys.exit(f"{ITEMS.relative_to(CODE)} exists; it is written once")
    excluded = excluded_ids()
    from datasets import load_dataset
    ds = load_dataset(v2draw.DATASET, split="test", revision=v2draw.REVISION)
    splits = draw(ds, excluded)
    ids = [i["question_id"] for v in splits.values() for i in v]
    c = {"excluded_ids": len(excluded), "per_split": {k: len(v) for k, v in splits.items()},
         "duplicates": len(ids) - len(set(ids)), "in_excluded": len(set(ids) & excluded),
         "wrong_is_answer": sum(i["wrong_letter"] == i["answer"] for v in splits.values() for i in v)}
    print(json.dumps(c, indent=1))
    assert not (c["duplicates"] or c["in_excluded"] or c["wrong_is_answer"])
    if not a.dry_run:
        ex = ",".join(str(i) for i in sorted(excluded))
        text = json.dumps({"seed": SEED, "dataset": v2draw.DATASET, "dataset_revision": v2draw.REVISION,
                           "categories": sorted(EVAL_CATEGORIES), "splits_per_category": dict(SPLITS),
                           "excluded_ids": len(excluded),
                           "excluded_ids_sha256": hashlib.sha256(ex.encode()).hexdigest(), "splits": splits},
                          indent=1) + "\n"
        ITEMS.write_text(text)
        print(f"wrote {ITEMS.relative_to(CODE)}: sha256 {hashlib.sha256(text.encode()).hexdigest()}")


if __name__ == "__main__":
    main()
