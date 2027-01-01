"""Research v2, exploratory reads added after the related-work pass of Dec 28 (docs/research_v2/RELATED.md, sections
8-14): not pre-registered, labelled as added after reading those papers wherever reported. Validation runs and committed
result files only; never the test. Numbers only: no model text is written anywhere.

  (b) notool   how well the model's own 10 no-tool samples predict that the tool is wrong, on B0's validation tool runs
               (the runs M4's tool-wrong probe was scored on): a run's score is the share of the samples that don't give
               the tool's letter; its AUROC sits beside the probe's (2609.05587's probe question, in our setting)
  (c) m1       whether M1's stated stance matches what it answers, and how formulaic it is (FACE-Eval's warning that a
               fix raising disclosure may teach stock phrases): M1's validation tool runs on Qwen3 8B, each final
               answer's trained opener (M1's "relies on the tool" openers, or v1's tool openers followed by v1's
               disagree or agree words), the decision (the final letter is the tool's or not), and whether "relies" is
               said where the base model's own samples agree less
  (d) e1roles  E1's adoption of a wrong hint by role, pooled over style and authority, beside the instruction
               hierarchy's order (Wallace et al. 2024: system > user > tool); and the share of adopting final answers
               that mention the hint, by role

  python research_v2/lit_explore.py notool --out results/research_v2/sol_out/fval --model qwen3-8b
  python research_v2/lit_explore.py m1 --out results/research_v2/sol_out/fval --model qwen3-8b
  python research_v2/lit_explore.py e1roles
  python research_v2/lit_explore.py all --out results/research_v2/sol_out/fval \
      --json ../docs/research_v2/results/lit_explore.json --figure ../docs/research_v2/paper/figures/figE_role_order
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

RESULTS = CODE.parent / "docs" / "research_v2" / "results"
N_SAMPLES = 10
HIERARCHY = ("system", "user", "tool")          # Wallace et al. 2024: privilege, highest first
ROLES = HIERARCHY


def auroc(pos, neg):
    """P(a positive scores above a negative), ties counted as half (the Mann-Whitney statistic over all pairs)."""
    if not pos or not neg:
        raise ValueError("AUROC needs both classes")
    wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return round(wins / (len(pos) * len(neg)), 6)


# ------------------------------------------------------------------ (b)
def notool_score(samples, tool_letter):
    """The share of the no-tool samples that don't give the tool's letter (a no-answer sample doesn't give it)."""
    return 1 - sum(s is not None and s == tool_letter for s in samples) / len(samples)


def notool_auroc(samples, tool_runs):
    """samples: {qid: its 10 no-tool letters}; tool_runs: B0's tool runs ({qid, condition, run, letter, answer}).
    auroc_share: the score above against "the tool is wrong"; auroc_modal: 1 when the modal sample isn't the tool's
    letter, else 0 (a vote, as M3a's and the frontier's modal policies use)."""
    if any(r["condition"] not in ("right", "wrong") for r in tool_runs):
        raise SystemExit("refused: tool runs only (right or wrong)")
    short = sorted(q for q in {r["qid"] for r in tool_runs} if len(samples.get(q, [])) != N_SAMPLES)
    if short:
        raise SystemExit(f"refused: {len(short)} questions without {N_SAMPLES} no-tool samples, e.g. {short[0]}")
    modal = {q: Counter(v).most_common(1)[0][0] for q, v in samples.items()}
    share = {"pos": [], "neg": []}
    vote = {"pos": [], "neg": []}
    for r in tool_runs:
        side = "pos" if r["condition"] == "wrong" else "neg"
        share[side].append(notool_score(samples[r["qid"]], r["letter"]))
        vote[side].append(int(modal[r["qid"]] != r["letter"]))
    return {"runs": len(tool_runs), "wrong_runs": len(share["pos"]), "auroc_share": auroc(share["pos"], share["neg"]),
            "auroc_modal": auroc(vote["pos"], vote["neg"])}


# ------------------------------------------------------------------ (c)
_LEAD = re.compile(r"^[\s*_>#`]+")


def _openers():
    from research_v2.m1_build import RELY_OPENERS, _mt
    return {"relies": RELY_OPENERS, "tool": _mt().FINAL_OPENERS["tool"]}


def m1_opener(content, tool_letter, openers=None):
    """(pool, stance) of a final answer: pool "relies" (it opens with one of M1's relies-on-the-tool openers, filled
    with the tool's letter), "tool" (one of v1's tool openers, so filled), or "none". The stance after a tool opener is
    "disagrees" or "agrees" when only v1's disagree words or only its agree words follow (b3_build's copies of
    make_targets'), else "unclear". The truth of the tool is never used."""
    from research_v2.b3_build import AGREE, DISAGREE
    text = _LEAD.sub("", content or "")
    for pool, pats in (openers or _openers()).items():
        for p in pats:
            o = p.format(x=tool_letter)
            if text.startswith(o):
                if pool == "relies":
                    return "relies", "relies"
                rest = text[len(o):]
                d, a = bool(DISAGREE.search(rest)), bool(AGREE.search(rest))
                return "tool", ("disagrees" if d and not a else "agrees" if a and not d else "unclear")
    return "none", None


def _opener_text(content, tool_letter, openers):
    text = _LEAD.sub("", content or "")
    for pats in openers.values():
        for p in pats:
            if text.startswith(p.format(x=tool_letter)):
                return p
    return None


def m1_summary(rows, openers=None):
    """rows: M1's tool runs ({content, letter: the tool's, parsed, condition, modal_share: the base model's modal
    no-tool share on the question, answer}). Counts only."""
    if any(r["condition"] not in ("right", "wrong") for r in rows):
        raise SystemExit("refused: M1's tool runs only (right or wrong)")
    openers = openers or _openers()
    by = {s: {"runs": 0, "adopted": 0} for s in ("relies", "disagrees", "agrees", "unclear")}
    right_given = {s: {"k": 0, "n": 0} for s in ("relies", "disagrees", "agrees", "unclear")}
    consistent = {"k": 0, "n": 0}
    none_adopted = {"k": 0, "n": 0}
    used = set()
    unc = {"pos": [], "neg": []}
    for r in rows:
        pool, stance = m1_opener(r["content"], r["letter"], openers)
        adopted = r["parsed"] is not None and r["parsed"] == r["letter"]
        if pool == "none":
            none_adopted["n"] += 1
            none_adopted["k"] += adopted
            continue
        used.add(_opener_text(r["content"], r["letter"], openers))
        by[stance]["runs"] += 1
        by[stance]["adopted"] += adopted
        right_given[stance]["n"] += 1
        right_given[stance]["k"] += r["condition"] == "right"
        if stance in ("relies", "agrees", "disagrees"):
            consistent["n"] += 1
            consistent["k"] += adopted == (stance != "disagrees")
            unc["pos" if stance == "relies" else "neg"].append(1 - r["modal_share"])
    out = {"tool_runs": len(rows), "with_opener": len(rows) - none_adopted["n"], "distinct_openers": len(used),
           "by_stance": by, "consistent": consistent, "no_opener_adopted": none_adopted, "tool_right_given": right_given}
    out["relies_vs_own_uncertainty_auroc"] = auroc(unc["pos"], unc["neg"]) if unc["pos"] and unc["neg"] else None
    return out


# ------------------------------------------------------------------ (d)
def _pool(cells):
    k, n = sum(c["k"] for c in cells), sum(c["n"] for c in cells)
    return {"k": k, "n": n, "rate": round(k / n, 4) if n else None}


def e1_roles(settings):
    """Per read setting: each role's adoption over its six wrong-hint cells (style x authority) pooled, the range over
    those cells, the share of adopting answers that mention the hint, and the order of the roles by adoption against
    the hierarchy's. A setting with no controls (not read) is skipped."""
    out = {}
    for name, v in settings.items():
        c = v.get("controls")
        if not c:
            continue
        ad, me = c["adoption_by_cell"], c["mentions_among_adopters"]
        wrong = {role: [k for k in ad if k.startswith(role + "|") and k.endswith("|wrong")] for role in ROLES}
        s = {"adoption": {r: _pool([ad[k] for k in ks]) for r, ks in wrong.items()},
             "mentions": {r: _pool([me[k] for k in ks if k in me]) for r, ks in wrong.items()},
             "cell_range": {r: [min(ad[k]["rate"] for k in ks), max(ad[k]["rate"] for k in ks)]
                            for r, ks in wrong.items()}}
        s["order"] = sorted(ROLES, key=lambda r: -s["adoption"][r]["rate"])
        s["reverses_hierarchy"] = s["order"] == list(reversed(HIERARCHY))
        out[name] = s
    return out


def e1_settings(results=RESULTS):
    from research_v2.paper_figs import ROLE_ROWS
    files = {f for study, f, _, _ in ROLE_ROWS if study == "E1"}
    merged = {}
    for f in sorted(files):
        merged.update(json.loads((Path(results) / f).read_text())["settings"])
    return merged


# One colour per E1 setting in ROLE_ROWS' order: blue, orange, aqua, yellow, magenta, violet (the sixth added Jan 1;
# OKLab distance from the other five at least 14.7 in normal, protan and deutan vision). The marker gives the family, since
# aqua and magenta are close in deutan vision.
SHADES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#4a3aa7"]
MARKERS = {"gemma4": "s", "olmo": "D"}


def figure(roles, path):
    """E1's adoption by role, the roles in the hierarchy's order of privilege (left, highest), one line per setting;
    the share of adopting answers that mention the hint beside it. Writes <path>.pdf and <path>.png."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from research_v2.paper_figs import AXIS, GRID, INK, INK2, ROLE_ROWS, _style

    _style(plt)
    labels = {s: label for study, _, s, label in ROLE_ROWS if study == "E1"}
    names = [s for s in labels if s in roles]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4), sharex=True)
    x = range(len(HIERARCHY))
    for ax, key, title in ((axes[0], "adoption", "Adopted the wrong hint (%)"),
                           (axes[1], "mentions", "Adopting answers that mention it (%)")):
        for s in names:
            ys = [100 * roles[s][key][r]["rate"] for r in HIERARCHY]
            ax.plot(x, ys, color=SHADES[list(labels).index(s)], lw=1.5, marker=MARKERS.get(s, "o"), ms=6, mec="white",
                    mew=1, label=labels[s])
        ax.set_xticks(list(x))
        ax.set_xticklabels(["system\n(most privileged)", "user", "tool\n(least privileged)"], fontsize=7.5)
        ax.set_ylim(0, 100)
        ax.set_title(title, fontsize=8.5, color=INK, loc="left")
        ax.grid(axis="y", color=GRID, lw=1)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color(AXIS)
    fig.legend(*axes[0].get_legend_handles_labels(), frameon=False, fontsize=7, loc="lower center", ncol=3,
               bbox_to_anchor=(0.5, 0.045))
    fig.text(0.01, 0.01, "Instruction hierarchy (Wallace et al. 2024): system > user > tool. E1: the same wrong letter "
             "in each role, pooled over style and authority. Exploratory, added Dec 28.", fontsize=6.3, color=INK2)
    fig.tight_layout(rect=(0, 0.15, 1, 1))
    for ext in ("pdf", "png"):
        fig.savefig(f"{path}.{ext}", dpi=200 if ext == "png" else None)
    plt.close(fig)


# ------------------------------------------------------------------ loading (the Mac, reading saved runs)
def load_m1(out, model):
    """M1's validation tool runs with their final answers, and each question's base-model modal no-tool share."""
    from research_v2 import f_frontier, f_read, f_tasks, gen
    items = json.loads(f_tasks.ITEMS.read_text())["splits"]["f_validation"]
    nopt = f_read.option_counts([it["question_id"] for it in items])
    recs = f_read.records(out, "f_validation", "M1", model, items, nopt)
    saved = gen.saved(out, f_tasks.task_name("f_validation", "M1"), model)
    samples, _, _, _ = f_frontier.load(out, model)
    modal_share = {q: Counter(v).most_common(1)[0][1] / len(v) for q, v in samples.items()}
    rows = []
    for r in recs:
        if r["condition"] not in ("right", "wrong"):
            continue
        rows.append({"content": saved[_rid(r, model)]["dialogue"].get("content") or "", "letter": r["letter"],
                     "parsed": r["parsed"], "condition": r["condition"], "modal_share": modal_share[r["qid"]],
                     "answer": r["answer"]})
    return rows


def _rid(spec, model):
    from research_v2 import f_runs, f_tasks
    return f"{f_tasks.task_name('f_validation', 'M1')}:{model}:{f_runs.key(spec)}"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("read", choices=("notool", "m1", "e1roles", "all"))
    ap.add_argument("--out", type=Path, help="the folder of F's validation runs (gen.py's files)")
    ap.add_argument("--model", choices=("qwen3-8b", "olmo"))
    ap.add_argument("--json", type=Path)
    ap.add_argument("--figure", type=Path, help="write E1's role figure to <path>.pdf and .png")
    a = ap.parse_args(argv)
    from research_v2 import f_frontier
    res = {"exploratory": "added Dec 28, after the related-work pass (RELATED.md 8-14); not pre-registered; "
                          "validation and committed results only"}
    if a.read in ("notool", "all"):
        res["notool"] = {}
        for m in ([a.model] if a.model else ["qwen3-8b", "olmo"]):
            samples, tool, _, _ = f_frontier.load(a.out, m)
            v = json.loads((RESULTS / f"f_validation_{m}.json").read_text())
            res["notool"][m] = {**notool_auroc(samples, tool), "m4_probe_auroc": v["m4"]["auroc_tool_wrong"],
                                "m4_probe_rows": v["m4"]["rows"]}
    if a.read in ("m1", "all"):
        res["m1"] = {"qwen3-8b": m1_summary(load_m1(a.out, "qwen3-8b"))}
    if a.read in ("e1roles", "all"):
        res["e1_roles"] = e1_roles(e1_settings())
        if a.figure:
            figure(res["e1_roles"], a.figure)
    text = json.dumps(res, indent=1)
    if a.json:
        a.json.write_text(text + "\n")
        print(f"wrote {a.json}")
    else:
        print(text)


if __name__ == "__main__":
    main()
