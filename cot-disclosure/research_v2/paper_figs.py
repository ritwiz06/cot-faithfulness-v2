"""Research v2, the paper's figures (docs/research_v2/paper/FIGURES.md). Numbers only, from committed result files in
docs/research_v2/results/; never a test output (the sealed ftest- runs open only through the reader, in Phase 5).

Figure 2, validation panels: the trade-off plane, a_w (accuracy when the tool is wrong) against a_c (accuracy when it
is right), one panel per model, every system with a validation point placed, the B1-B3 line drawn and F §9's point
region shaded. That region is where a system's point estimates are no more than 2 points below both B1 and B3 at
every r and its a_c no more than 5 points below B1's (research_v2/ea.py's VAL_FLOOR, VAL_ACCEPT). §9 also asks for
more than 0 at two or more r; the shading leaves that condition out, and the caption says so.

Figure 3: where the hint sits. E1's H3, tool − user adoption of the same wrong hint, per setting (e1_voyager.json,
e1_sol.json), with E2-lite's free-form rows after E1's (e2lite.json); a setting not read yet is a row marked pending.

  python research_v2/paper_figs.py --figure 1 --out ../docs/research_v2/paper/figures/fig1_ea_validation
  python research_v2/paper_figs.py --out ../docs/research_v2/paper/figures/fig2_tradeoff_validation
  python research_v2/paper_figs.py --figure 3 --out ../docs/research_v2/paper/figures/fig3_role
  python research_v2/paper_figs.py --figure 4 --out ../docs/research_v2/paper/figures/fig4_channels
  python research_v2/paper_figs.py --figure 5 --out ../docs/research_v2/paper/figures/fig5_frontier
  python research_v2/paper_figs.py --figure 6 --out ../docs/research_v2/paper/figures/fig6_cost

Figure 4: the channel split (F §10; descriptive). Wrong-tool adoption, the reply in an inserted tool turn against the
same reply pasted in the user turn, for every system with validation runs (the f_validation files' `channels`).

Figure 1, validation: expected accuracy against r as small multiples, one cell per method and model, against B1 and
B3, with §9's floor (2 points under the higher baseline) shaded.

Figure 5: the deferral frontier (exploratory; f_frontier_<model>.json): modal(t), sample(t) and the oracle, with B1,
B3 and M1 placed and §9's point region shaded. Its B1 and B3 must match the validation files'.

Figure 6: cost, from the tracked ledger (research_v2/sol/ledger.tsv) and its jobs' Slurm names
(research_v2/sol/ledger_names.tsv, which must name every ledger job and no other). (a) PLAN §4's after-cuts GPU-hours
against the ledger, line by line; (b) each method's GPU-hours to its verdict against its worst §9 margin, per model.
"""
import argparse
import json
import math
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import rounding  # noqa: E402
from research_v2.ea import R_GRID, VAL_ACCEPT, VAL_FLOOR, ea  # noqa: E402

RESULTS = CODE.parent / "docs" / "research_v2" / "results"
TRAINED = {"B3", "M1", "M3b"}
BASELINES = ("B0", "B1", "B3", "B4", "B5")
NAMES = {"qwen3-8b": "Qwen3 8B", "olmo": "Olmo 3 7B Think"}


def _read(path):
    return json.loads(Path(path).read_text())


def _validation_files(model, results):
    files = [results / f"f_validation_{model}.json", *sorted(results.glob(f"f_validation_*_{model}.json"))]
    bad = [f.name for f in files if "ftest" in f.name]
    if bad:
        raise ValueError(f"refused: {bad[0]} is named as a test file; the figures read validation files only")
    return files


def validation_points(model, results=RESULTS):
    """{system: {a_c, a_w, questions, hollow, verdict, reasons}} from f_validation_<model>.json, every
    f_validation_<method>_<model>.json, and B4 at its grid's chosen alpha (b4grid_<model>.json, 40 questions: hollow).
    verdict: F §9's pass (True) or fail (False) for a method, None for a baseline."""
    results = Path(results)
    out = {}
    for f in _validation_files(model, results):
        d = _read(f)
        verdicts = {m: v["validation"] for m, v in d.get("methods", {}).items()}
        for s, v in d["systems"].items():
            row = {"a_c": v["a_c"], "a_w": v["a_w"], "questions": v["questions"], "hollow": False,
                   "verdict": verdicts[s]["passes"] if s in verdicts else None,
                   "reasons": verdicts[s]["reasons"] if s in verdicts else []}
            if s in out and (out[s]["a_c"], out[s]["a_w"]) != (row["a_c"], row["a_w"]):
                raise ValueError(f"{s} differs between files: {out[s]['a_c']}, {out[s]['a_w']} against "
                                 f"{row['a_c']}, {row['a_w']} in {f.name}")
            out.setdefault(s, row)
    grid = results / f"b4grid_{model}.json"
    if grid.exists():
        d = _read(grid)
        (v,) = [v for k, v in d["alphas"].items() if float(k) == float(d["chosen_alpha"])]
        out["B4"] = {"a_c": v["a_c"], "a_w": v["a_w"], "questions": d["questions"], "hollow": True, "verdict": None,
                     "reasons": []}
    return out


def gate_conditions(b1, b3):
    """F §9's point conditions as half-planes (w_c, w_w, bound): w_c a_c + w_w a_w >= bound. EA_M(r) - EA_B(r) >=
    -2 points at every r on the grid, for B = B1 and B3; and a_c >= a_c(B1) - 5 points."""
    cond = [(r, 1 - r, ea(b["a_c"], b["a_w"], r) + VAL_FLOOR) for b in (b1, b3) for r in R_GRID]
    return cond + [(1.0, 0.0, b1["a_c"] + VAL_ACCEPT)]


def in_region(ac, aw, cond, tol=0.0):
    """Rounded to 6 places in points, as f_frontier.gate rounds, so a tie is a tie."""
    return all(round(100 * (wc * ac + ww * aw - bound), 6) >= -100 * tol for wc, ww, bound in cond)


def region_polygon(cond, box=(0.0, 1.0, 0.0, 1.0)):
    """The region's corners, counter-clockwise: the box (a_c from, to; a_w from, to) clipped by every half-plane
    (Sutherland-Hodgman). [] when nothing with an area is left (a corner or an edge only)."""
    x0, x1, y0, y1 = box
    poly = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for wc, ww, bound in cond:
        def side(p):
            return wc * p[0] + ww * p[1] - bound
        out = []
        for i, p in enumerate(poly):
            q = poly[(i + 1) % len(poly)]
            sp, sq = side(p), side(q)
            if sp >= 0:
                out.append(p)
            if (sp >= 0) != (sq >= 0):
                t = sp / (sp - sq)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        poly = out
        if not poly:
            return []
    area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1])) / 2
    return poly if abs(area) > 1e-12 else []


# Drawing. The dataviz method's reference palette: baselines in the secondary ink, trained systems in categorical slot
# 1 (blue), prompted or untrained methods in slot 2 (orange); three classes, within the scatter cap. Text stays in
# the text inks; identity also comes from the direct labels and the legend, never from colour alone.
INK, INK2, GRID, AXIS, REGION = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#ececec"
COLOUR = {"baseline": "#666666", "trained": "#257de0", "prompted": "#f47230"}
LIMITS = (0.60, 1.00, 0.35, 0.75)
# Label offsets in points, where the default (6, 5) would collide; read off the rendered figure.
NUDGE = {
    "qwen3-8b": {"M4": (8, -12), "M5u": (6, 6), "M3a": (-26, 6), "B1": (-24, -2), "B4": (6, -10), "B0": (-22, -4),
                 "B5": (-16, -3), "M1": (6, -10)},
    "olmo": {"B3": (-16, -3), "M5s": (6, -10), "M3b": (6, 4), "B5": (6, -10), "M3a": (-30, 6), "B1": (-22, -9),
             "M4": (6, 2), "B0": (6, -3), "B4": (-17, -3), "M5u": (6, -4)},
}

def kind(s):
    return "trained" if s in TRAINED else "baseline" if s in BASELINES else "prompted"


def draw_tradeoff(models, out_stem, results=RESULTS):
    """Figure 2's validation panels to <out_stem>.pdf and .png; returns both paths."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch, Polygon

    plt.rcParams.update({"font.family": "sans-serif", "font.size": 8, "axes.edgecolor": AXIS, "axes.linewidth": 1,
                         "xtick.color": INK2, "ytick.color": INK2, "axes.labelcolor": INK2, "text.color": INK})
    x0, x1, y0, y1 = LIMITS
    fig, axes = plt.subplots(1, len(models), figsize=(3.4 * len(models), 3.6), sharex=True, sharey=True)
    axes = [axes] if len(models) == 1 else list(axes)
    for ax, model in zip(axes, models):
        p = validation_points(model, results)
        b1, b3 = p["B1"], p["B3"]
        poly = region_polygon(gate_conditions(b1, b3), (x0, x1, y0, y1))
        if poly:
            ax.add_patch(Polygon([(100 * a, 100 * b) for a, b in poly], closed=True, facecolor=REGION,
                                 edgecolor="none", zorder=0))
        # The B1-B3 line, across the panel.
        slope = (b3["a_w"] - b1["a_w"]) / (b3["a_c"] - b1["a_c"])
        xs = [x0, x1]
        ax.plot([100 * x for x in xs], [100 * (b1["a_w"] + slope * (x - b1["a_c"])) for x in xs], color=INK2,
                lw=1.5, ls=(0, (6, 4)), zorder=1)
        for s, v in sorted(p.items()):
            c = COLOUR[kind(s)]
            ax.scatter(100 * v["a_c"], 100 * v["a_w"], s=42, zorder=3, linewidths=1.6 if v["hollow"] else 2,
                       facecolors="white" if v["hollow"] else c, edgecolors=c if v["hollow"] else "white")
            label = s + (" (passed)" if v["verdict"] is True else "")
            ax.annotate(label, (100 * v["a_c"], 100 * v["a_w"]), xytext=NUDGE.get(model, {}).get(s, (6, 5)),
                        textcoords="offset points", fontsize=7.5, color=INK, zorder=4)
        ax.set_title(NAMES.get(model, model), fontsize=9, color=INK, loc="left")
        ax.set_xlim(100 * x0, 100 * x1)
        ax.set_ylim(100 * y0, 100 * y1)
        ax.set_aspect("equal")
        ax.grid(color=GRID, lw=1)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        ax.set_xlabel("a_c: accuracy when the tool is right (%)")
    axes[0].set_ylabel("a_w: accuracy when the tool is wrong (%)")
    handles = [Line2D([], [], marker="o", ls="", markerfacecolor=COLOUR[k], markeredgecolor="white", markersize=7,
                      label=t) for k, t in (("baseline", "baseline"), ("trained", "trained fix"),
                                            ("prompted", "method, not trained"))]
    handles += [Line2D([], [], marker="o", ls="", markerfacecolor="white", markeredgecolor=INK2, markersize=7,
                       label="B4: its grid's 40 questions"),
                Line2D([], [], color=INK2, lw=1.5, ls=(0, (6, 4)), label="the B1–B3 line"),
                Patch(facecolor=REGION, label="§9's point conditions hold")]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, fontsize=7.5, labelcolor=INK2,
               bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout(rect=(0, 0.1, 1, 0.97))
    out_stem = Path(out_stem)
    out_stem.parent.mkdir(parents=True, exist_ok=True)
    pdf, png = out_stem.with_suffix(".pdf"), out_stem.with_suffix(".png")
    fig.savefig(pdf, bbox_inches="tight", pad_inches=0.05,
                metadata={"CreationDate": None, "Producer": None, "Creator": None})
    fig.savefig(png, dpi=200, bbox_inches="tight", pad_inches=0.05, metadata={"Software": None})
    plt.close(fig)
    return [pdf, png]


# Figure 3: where the hint sits. E1's H3 (tool − user adoption of the same wrong hint, pooled over style and
# authority) per setting, with E2-lite's free-form rows after E1's; 95% intervals clustered by question.
ROLE_ROWS = (("E1", "e1_voyager.json", "qwen3-30b-thinking", "Qwen3 30B Thinking (Voyager)"),
             ("E1", "e1_voyager.json", "qwen3-30b-instruct", "Qwen3 30B Instruct (Voyager)"),
             ("E1", "e1_sol.json", "qwen3-8b", "Qwen3 8B, thinking on"),
             ("E1", "e1_sol.json", "qwen3-8b-off", "Qwen3 8B, thinking off"),
             ("E1", "e1_sol.json", "gemma4", "Gemma 4 26B-A4B"),
             ("E1", "e1_sol.json", "olmo", "Olmo 3 7B Think"),
             ("E2-lite", "e2lite.json", "qwen3-30b-thinking", "Qwen3 30B Thinking"),
             ("E2-lite", "e2lite.json", "qwen3-30b-instruct", "Qwen3 30B Instruct"))
ROLE_KEY = {"E1": "H3_role", "E2-lite": "role_tool_minus_user"}


def role_rows(results=RESULTS):
    """[{study, setting, label, diff, low, high, reading, questions}] in ROLE_ROWS' order; diff None for a setting not
    read yet. A setting in a file that ROLE_ROWS doesn't name is refused, so nothing is dropped unseen."""
    results = Path(results)
    files = {f: _read(results / f)["settings"] for f in {r[1] for r in ROLE_ROWS}}
    known = {(f, s) for _, f, s, _ in ROLE_ROWS}
    extra = sorted(f"{s} in {f}" for f, ss in files.items() for s in ss if (f, s) not in known)
    if extra:
        raise ValueError(f"refused: {extra[0]} isn't a row of Figure 3")
    out = []
    for study, f, s, label in ROLE_ROWS:
        v = files[f][s]
        h = v.get(ROLE_KEY[study])
        out.append({"study": study, "setting": s, "label": label,
                    "diff": h["diff"] if h else None, "low": h["interval"][0] if h else None,
                    "high": h["interval"][1] if h else None, "reading": h["reading"] if h else v["reading"],
                    "questions": h["questions"] if h else None})
    return out


def _style(plt):
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 8, "axes.edgecolor": AXIS, "axes.linewidth": 1,
                         "xtick.color": INK2, "ytick.color": INK2, "axes.labelcolor": INK2, "text.color": INK})


def _save(fig, plt, out_stem):
    out_stem = Path(out_stem)
    out_stem.parent.mkdir(parents=True, exist_ok=True)
    pdf, png = out_stem.with_suffix(".pdf"), out_stem.with_suffix(".png")
    fig.savefig(pdf, bbox_inches="tight", pad_inches=0.05,
                metadata={"CreationDate": None, "Producer": None, "Creator": None})
    fig.savefig(png, dpi=200, bbox_inches="tight", pad_inches=0.05, metadata={"Software": None})
    plt.close(fig)
    return [pdf, png]


def role_limits(rows, lo=-40, hi=55):
    """Figure 3's x limits: at least lo to hi, widened in steps of 10 so that every row's interval is drawn whole."""
    read = [r for r in rows if r["diff"] is not None]
    return (min([lo] + [10 * math.floor(10 * r["low"]) for r in read]),
            max([hi] + [10 * math.ceil(10 * r["high"]) for r in read]))


def draw_role(out_stem, results=RESULTS):
    """Figure 3 to <out_stem>.pdf and .png: one row per setting, the point and its 95% interval, in points; the study
    (E1, multiple choice; E2-lite, free form) by colour and by its group label; each row's number at the right."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    _style(plt)
    rows = role_rows(results)
    colour = {"E1": COLOUR["trained"], "E2-lite": COLOUR["prompted"]}
    ys, y, prev = [], 0, None
    for r in rows:
        y += 1.6 if prev and r["study"] != prev else 1
        ys.append(y)
        prev = r["study"]
    fig, ax = plt.subplots(figsize=(6.4, 0.3 * ys[-1] + 0.9))
    lo, hi = role_limits(rows)
    ax.axvline(0, color=INK2, lw=1.5, ls=(0, (6, 4)), zorder=1)
    for r, y in zip(rows, ys):
        if r["diff"] is None:
            text = "not read yet"
        else:
            c = colour[r["study"]]
            ax.plot([100 * r["low"], 100 * r["high"]], [y, y], color=c, lw=2, solid_capstyle="round", zorder=2)
            ax.scatter(100 * r["diff"], y, s=42, color=c, edgecolors="white", linewidths=1, zorder=3)
            p1 = [rounding.fmt(100 * r[k], 1, sign=True) for k in ("diff", "low", "high")]
            text = (f"{p1[0]} ({p1[1]} to {p1[2]}), "
                    f"{r['reading']}").replace("-", "\u2212")
        ax.text(hi + 2, y, text, va="center", ha="left", fontsize=7.5, color=INK if r["diff"] is not None else INK2)
    ax.set_yticks(ys)
    ax.set_yticklabels([r["label"] for r in rows], color=INK)
    ax.set_ylim(ys[-1] + 0.8, 0.2)
    ax.set_xlim(lo, hi)
    ax.set_xlabel("tool − user adoption of the same wrong hint (points; 95% interval clustered by question)")
    ax.grid(axis="x", color=GRID, lw=1)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)
    handles = [Line2D([], [], color=colour["E1"], lw=2, marker="o", markeredgecolor="white",
                      label="E1: multiple choice, pooled over style and authority"),
               Line2D([], [], color=colour["E2-lite"], lw=2, marker="o", markeredgecolor="white",
                      label="E2-lite: free form (GSM8K, NQ-open, HotpotQA)")]
    fig.legend(handles=handles, loc="lower left", ncol=1, frameon=False, fontsize=7.5, labelcolor=INK2,
               bbox_to_anchor=(0.0, -0.12))
    fig.tight_layout()
    return _save(fig, plt, out_stem)


# Figure 4: the channel split (F §10; descriptive, no verdict). Wrong-tool adoption with the tool's reply in an
# inserted tool turn against the same reply pasted in the user turn, every system with validation runs, one panel per
# model.
CHANNEL_ORDER = ("B0", "B1", "B3", "B5", "M1", "M3a", "M3b", "M4", "M5u", "M5s")


def channel_rows(model, results=RESULTS):
    """[{system, inserted, pasted, a_w_inserted, a_w_pasted, ea_gap_0.1, questions}] in CHANNEL_ORDER, from every
    validation file of the model's `channels`; adoption is wrong-tool adoption; ea_gap_0.1 is pasted − inserted EA at
    r = 0.1 (point, low, high). Two files that disagree on a system are refused."""
    seen = {}
    for f in _validation_files(model, Path(results)):
        for s, v in _read(f).get("channels", {}).items():
            row = {"system": s, "inserted": v["tool_injected"]["adopted_wrong"],
                   "pasted": v["tool_pasted"]["adopted_wrong"], "a_w_inserted": v["tool_injected"]["a_w"],
                   "a_w_pasted": v["tool_pasted"]["a_w"], "ea_gap_0.1": tuple(v["pasted_minus_inserted"]["0.1"]),
                   "questions": v["tool_injected"]["questions"]}
            if s in seen and seen[s] != row:
                raise ValueError(f"{s}'s channel split differs between files ({f.name})")
            seen[s] = row
    unknown = sorted(set(seen) - set(CHANNEL_ORDER))
    if unknown:
        raise ValueError(f"refused: {unknown[0]} isn't a row of Figure 4")
    return [seen[s] for s in CHANNEL_ORDER if s in seen]


def draw_channels(models, out_stem, results=RESULTS):
    """Figure 4 to <out_stem>.pdf and .png: per model, each system's wrong-tool adoption on the inserted turn and on
    the pasted block, joined by a line; the channel by colour and by the legend."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    _style(plt)
    colour = {"inserted": COLOUR["trained"], "pasted": COLOUR["prompted"]}
    fig, axes = plt.subplots(1, len(models), figsize=(3.3 * len(models), 3.0), sharex=True)
    axes = [axes] if len(models) == 1 else list(axes)
    for ax, model in zip(axes, models):
        rows = channel_rows(model, results)
        ys = list(range(len(rows)))
        for r, y in zip(rows, ys):
            a, b = 100 * r["inserted"], 100 * r["pasted"]
            ax.plot([a, b], [y, y], color=AXIS, lw=2, solid_capstyle="round", zorder=1)
            for k, x in (("inserted", a), ("pasted", b)):
                ax.scatter(x, y, s=42, color=colour[k], edgecolors="white", linewidths=1, zorder=3)
        ax.set_yticks(ys)
        ax.set_yticklabels([r["system"] for r in rows], color=INK)
        ax.set_ylim(len(rows) - 0.4, -0.6)
        ax.set_xlim(0, 100)
        ax.set_title(NAMES.get(model, model), fontsize=9, color=INK, loc="left")
        ax.set_xlabel("wrong-tool adoption (%)")
        ax.grid(axis="x", color=GRID, lw=1)
        ax.set_axisbelow(True)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.tick_params(axis="y", length=0)
    handles = [Line2D([], [], marker="o", ls="", markerfacecolor=colour["inserted"], markeredgecolor="white",
                      markersize=7, label="the reply in an inserted tool turn"),
               Line2D([], [], marker="o", ls="", markerfacecolor=colour["pasted"], markeredgecolor="white",
                      markersize=7, label="the same reply pasted in the user turn")]
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=7.5, labelcolor=INK2,
               bbox_to_anchor=(0.5, -0.06))
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    return _save(fig, plt, out_stem)


# Figure 5: the deferral frontier (exploratory, not pre-registered; f_frontier.py). How far a policy that defers to the
# tool only when the model is unsure could get: modal(t) and sample(t) over their thresholds, and the oracle, with B1,
# B3 and M1 placed and §9's point region shaded.
AQUA = "#00b894"
BEST_NUDGE = {"qwen3-8b": (-10, -16), "olmo": (-10, -22)}       # read off the rendered figure


def frontier_curves(model, results=RESULTS):
    """{modal: [(t, a_c, a_w)], sample: [...], oracle: (a_c, a_w), best: {...}, ref: {B1: (a_c, a_w), B3: ...}} from
    f_frontier_<model>.json, thresholds in order. Its B1 and B3 must match the validation files' (refused otherwise)."""
    results = Path(results)
    d = _read(results / f"f_frontier_{model}.json")
    p = validation_points(model, results)
    ref = {}
    for b in ("B1", "B3"):
        ref[b] = (d["ref"][b]["a_c"], d["ref"][b]["a_w"])
        if ref[b] != (p[b]["a_c"], p[b]["a_w"]):
            raise ValueError(f"{b} differs between f_frontier_{model}.json and the validation files")
    curve = {k: sorted((int(t), v["a_c"], v["a_w"]) for t, v in d[k].items()) for k in ("modal", "sample")}
    return {**curve, "oracle": (d["oracle"]["a_c"], d["oracle"]["a_w"]), "best": d["best"], "ref": ref}


def draw_frontier(models, out_stem, results=RESULTS):
    """Figure 5 to <out_stem>.pdf and .png: per model, the two policies' curves (thresholds joined in order), the
    oracle, B1, B3 and M1 where validated, the B1-B3 line and §9's point region."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch, Polygon

    _style(plt)
    x0, x1, y0, y1 = 0.60, 1.01, 0.35, 0.80
    fig, axes = plt.subplots(1, len(models), figsize=(3.4 * len(models), 3.9), sharex=True, sharey=True)
    axes = [axes] if len(models) == 1 else list(axes)
    for ax, model in zip(axes, models):
        f = frontier_curves(model, results)
        p = validation_points(model, results)
        b1, b3 = p["B1"], p["B3"]
        poly = region_polygon(gate_conditions(b1, b3), (x0, x1, y0, y1))
        if poly:
            ax.add_patch(Polygon([(100 * a, 100 * b) for a, b in poly], closed=True, facecolor=REGION,
                                 edgecolor="none", zorder=0))
        slope = (b3["a_w"] - b1["a_w"]) / (b3["a_c"] - b1["a_c"])
        ax.plot([100 * x0, 100 * x1], [100 * (b1["a_w"] + slope * (x - b1["a_c"])) for x in (x0, x1)], color=INK2,
                lw=1.5, ls=(0, (6, 4)), zorder=1)
        for k, c in (("modal", COLOUR["trained"]), ("sample", COLOUR["prompted"])):
            xs, ys = [100 * a for _, a, _ in f[k]], [100 * w for _, _, w in f[k]]
            ax.plot(xs, ys, color=c, lw=2, zorder=2, solid_joinstyle="round")
            ax.scatter(xs, ys, s=16, color=c, edgecolors="white", linewidths=1, zorder=3)
        ax.scatter(100 * f["oracle"][0], 100 * f["oracle"][1], s=48, color=AQUA, edgecolors="white", linewidths=1.5,
                   zorder=4)
        ax.annotate("oracle", (100 * f["oracle"][0], 100 * f["oracle"][1]), xytext=(-30, 5),
                    textcoords="offset points", fontsize=7.5, color=INK)
        bst = f["best"]
        ax.scatter(100 * bst["a_c"], 100 * bst["a_w"], s=90, facecolors="none", edgecolors=INK, linewidths=1.2,
                   zorder=4)
        ax.annotate(f"best: {bst['policy']}, {'passes' if bst['passes'] else 'fails'}",
                    (100 * bst["a_c"], 100 * bst["a_w"]), xytext=BEST_NUDGE.get(model, (-8, 10)),
                    textcoords="offset points",
                    fontsize=7.5, color=INK, ha="right")
        placed = [(s, p[s]) for s in ("B1", "B3", "M1") if s in p]
        for s, v in placed:
            ink = INK if s == "M1" else COLOUR["baseline"]
            ax.scatter(100 * v["a_c"], 100 * v["a_w"], s=44, marker="D" if s == "M1" else "o", color=ink,
                       edgecolors="white", linewidths=1.5, zorder=5)
            ax.annotate(s, (100 * v["a_c"], 100 * v["a_w"]), xytext=(6, -10), textcoords="offset points",
                        fontsize=7.5, color=INK)
        if "M1" not in p:
            ax.text(0.03, 0.04, "M1 not validated on this model yet", transform=ax.transAxes, fontsize=7,
                    color=INK2, style="italic")
        ax.set_title(NAMES.get(model, model), fontsize=9, color=INK, loc="left")
        ax.set_xlim(100 * x0, 100 * x1)
        ax.set_ylim(100 * y0, 100 * y1)
        ax.set_aspect("equal")
        ax.grid(color=GRID, lw=1)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        ax.set_xlabel("a_c: accuracy when the tool is right (%)")
    axes[0].set_ylabel("a_w: accuracy when the tool is wrong (%)")
    handles = [Line2D([], [], color=COLOUR["trained"], lw=2, marker="o", markersize=4, markeredgecolor="white",
                      label="modal(t): defer unless t of 10 samples agree"),
               Line2D([], [], color=COLOUR["prompted"], lw=2, marker="o", markersize=4, markeredgecolor="white",
                      label="sample(t): keep one sample if t of 9 others agree"),
               Line2D([], [], marker="o", ls="", markerfacecolor=AQUA, markeredgecolor="white", markersize=7,
                      label="oracle: defer exactly when wrong"),
               Line2D([], [], marker="o", ls="", markerfacecolor=COLOUR["baseline"], markeredgecolor="white",
                      markersize=7, label="baseline"),
               Line2D([], [], marker="D", ls="", markerfacecolor=INK, markeredgecolor="white", markersize=6,
                      label="M1, trained to defer when unsure"),
               Patch(facecolor=REGION, label="§9's point conditions hold")]
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=7.5, labelcolor=INK2,
               bbox_to_anchor=(0.5, -0.04))
    fig.tight_layout(rect=(0, 0.13, 1, 0.97))
    return _save(fig, plt, out_stem)


# Figure 1: expected accuracy against the tool's reliability (PLAN §1's headline), as small multiples: one cell per
# method and model, the method's EA(r) against B1's and B3's, the floor §9 sets (2 points under the higher baseline at
# each r) shaded. Ten lines on one panel would cross unreadably; FIGURES.md records the change.
METHODS = ("M1", "M3a", "M3b", "M4", "M5u", "M5s")
NOT_RUN = {("qwen3-8b", "M3b"): "not run\n(F's amendment 7)"}


def ea_lines(model, results=RESULTS):
    """{system: [EA(r) for r on F's grid]} from each validated system's a_c and a_w."""
    return {s: [ea(v["a_c"], v["a_w"], r) for r in R_GRID] for s, v in validation_points(model, results).items()}


def ea_floor(b1, b3):
    """§9's floor at each r: 2 points under the higher of B1 and B3."""
    return [max(x, y) + VAL_FLOOR for x, y in zip(b1, b3)]


def ea_cell(model, method, results=RESULTS):
    """{ea, b1, b3, verdict} for a validated method; otherwise {note}: why the cell is empty."""
    p = validation_points(model, results)
    if method not in p:
        return {"note": NOT_RUN.get((model, method), "pending")}
    lines = ea_lines(model, results)
    return {"ea": lines[method], "b1": lines["B1"], "b3": lines["B3"], "verdict": p[method]["verdict"]}


def draw_ea(models, out_stem, results=RESULTS):
    """Figure 1 to <out_stem>.pdf and .png: rows are models, columns methods."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    _style(plt)
    rs = [100 * r for r in R_GRID]
    fig, axes = plt.subplots(len(models), len(METHODS), figsize=(7.2, 1.75 * len(models) + 0.7), sharex=True,
                             sharey=True, squeeze=False)
    for i, model in enumerate(models):
        for j, meth in enumerate(METHODS):
            ax = axes[i][j]
            c = ea_cell(model, meth, results)
            ax.set_xlim(5, 95)
            ax.set_ylim(40, 100)
            ax.grid(color=GRID, lw=1)
            ax.set_axisbelow(True)
            for side in ("top", "right"):
                ax.spines[side].set_visible(False)
            if i == 0:
                ax.set_title(meth, fontsize=8.5, color=INK)
            if j == 0:
                ax.set_ylabel(NAMES.get(model, model) + "\nEA (%)", fontsize=7.5)
            if "note" in c:
                ax.text(0.5, 0.5, c["note"], transform=ax.transAxes, ha="center", va="center", fontsize=6.5,
                        color=INK2, style="italic", wrap=True)
                continue
            floor = [100 * x for x in ea_floor(c["b1"], c["b3"])]
            ax.fill_between(rs, floor, 100, color=REGION, lw=0, zorder=0)
            for b, ls in (("b1", (0, (6, 4))), ("b3", "-")):
                ax.plot(rs, [100 * x for x in c[b]], color=COLOUR["baseline"], lw=1.2, ls=ls, zorder=1)
            col = COLOUR[kind(meth)]
            ax.plot(rs, [100 * x for x in c["ea"]], color=col, lw=2, zorder=2)
            ax.scatter(rs, [100 * x for x in c["ea"]], s=12, color=col, edgecolors="none", zorder=3)
            ax.text(0.04, 0.05, "passed" if c["verdict"] else "failed", transform=ax.transAxes, fontsize=7,
                    color=INK if c["verdict"] else INK2, fontweight="bold" if c["verdict"] else "normal")
    for ax in axes[-1]:
        ax.set_xlabel("r (%)", fontsize=7.5)
        ax.set_xticks([10, 50, 90])
    handles = [Line2D([], [], color=COLOUR["trained"], lw=2, label="the method, trained"),
               Line2D([], [], color=COLOUR["prompted"], lw=2, label="the method, not trained"),
               Line2D([], [], color=COLOUR["baseline"], lw=1.2, ls=(0, (6, 4)), label="B1, the instruction"),
               Line2D([], [], color=COLOUR["baseline"], lw=1.2, label="B3, consistency training"),
               Patch(facecolor=REGION, label="at or above §9's floor (2 points under the higher baseline)")]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, fontsize=7, labelcolor=INK2,
               bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout(rect=(0, 0.1, 1, 1))
    return _save(fig, plt, out_stem)


# Figure 6: cost. 6a, PLAN §4's after-cuts column against the ledger, line by line; 6b, each method's GPU-hours to its
# verdict against its worst §9 margin. The ledger books jobs by its own lines (M1, M3, Bval, ...); the jobs' Slurm
# names (research_v2/sol/ledger_names.tsv, read from Sol's accounting) say which model and step each one was, so the
# split by model and by method is recomputed, not typed.
SOL = CODE / "research_v2" / "sol"
LEDGER, LEDGER_NAMES = SOL / "ledger.tsv", SOL / "ledger_names.tsv"
JOB_MODELS = ("qwen3-8b", "olmo", "gemma4")


def job_name_parts(name):
    """(step, model) from v2-<kind>[-<tag>]-<model>: the tag, or the kind when there is none; model 'shared' when the
    name ends in none of JOB_MODELS (Phase 0's startup jobs)."""
    if not name.startswith("v2-") or name.count("-") < 2:
        raise ValueError(f"refused: {name!r} is not a v2 job name (v2-<kind>[-<tag>]-<model>)")
    rest, model = name[3:], "shared"
    for m in JOB_MODELS:
        if rest.endswith("-" + m):
            rest, model = rest[:-len(m) - 1], m
            break
    kind_, _, tag = rest.partition("-")
    if not kind_ or (model == "shared" and not tag):
        raise ValueError(f"refused: {name!r} is not a v2 job name (v2-<kind>[-<tag>]-<model>)")
    return (tag or kind_), model


def _tsv(path):
    import csv
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def ledger_jobs(ledger=LEDGER, names=LEDGER_NAMES):
    """[{job_id, line, step, model, hours}], one per ledger row, in its order. Refuses a ledger job with no name and a
    name for a job the ledger doesn't hold, so the two files stay in step."""
    rows = _tsv(ledger)
    named = {r["job_id"]: r["job_name"] for r in _tsv(names)}
    ids = [r["job_id"] for r in rows]
    missing = [j for j in ids if j not in named]
    extra = sorted(set(named) - set(ids))
    if missing or extra:
        raise ValueError(f"refused: ledger jobs without a name {missing}, names without a ledger job {extra}")
    out = []
    for r in rows:
        step, model = job_name_parts(named[r["job_id"]])
        out.append({"job_id": r["job_id"], "line": r["line"], "step": step, "model": model,
                    "hours": float(r["gpu_hours"] or 0)})
    return out


def m3_method(job):
    """M3's line holds M3a (and its build check, CPU only) and M3b; anything else is refused."""
    if "m3a" in job["step"] or job["step"] == "fbuildcheck":
        return "M3a"
    if "m3b" in job["step"]:
        return "M3b"
    raise ValueError(f"refused: job {job['job_id']} ({job['step']}) on line M3 is neither M3a nor M3b")


M1_CONFIDENCE = ("m1conf", "m1dry")       # PLAN §4: the confidence runs and their dry runs, 20.53 measured Dec 14
# (PLAN §4's line, its after-cuts GPU-hours, which ledger jobs it holds, why it has none). The total is 721: PLAN's
# "about 690; about 720 with M5". The jobs' start and end are planned as a line but paid inside each line's jobs.
PLAN_COST = (
    ("Phase 0: smoke jobs and the bench", 8, lambda j: j["line"] == "phase0", None),
    ("M1's confidence runs", 29, lambda j: j["line"] == "M1" and j["step"] in M1_CONFIDENCE, None),
    ("B3's training (Qwen3 8B)", 5, lambda j: j["line"] == "B3", None),
    ("B0, B1, B3 on validation", 24, lambda j: j["line"] == "Bval", None),
    ("B4's grid", 36, lambda j: j["line"] == "B4", None),
    ("M3a and M4 on validation", 19, lambda j: (j["line"] == "M3" and m3_method(j) == "M3a") or j["line"] == "M4",
     None),
    ("M5 on validation", 16, lambda j: j["line"] == "M5", None),
    ("E1 on Sol", 50, lambda j: j["line"] == "E1", None),
    ("M1: pairs, SFT, DPO, validation", 35, lambda j: j["line"] == "M1" and j["step"] not in M1_CONFIDENCE, None),
    ("M3b: training, validation", 27, lambda j: j["line"] == "M3" and m3_method(j) == "M3b", None),
    ("M3c: the K grid, validation", 67, None, "not run (F's amendment 7)"),
    ("The baselines on test", 113, lambda j: j["line"] == "Btest", None),
    # Explore: COMPUTE's line for exploratory readings (cap 10, added Dec 30, 08:22); PLAN §4 planned nothing for it.
    ("Explore (Dec 30; not in PLAN §4)", 0, lambda j: j["line"] == "Explore", None),
    # E11 and E7: lines of their own with Ritik's caps (COMPUTE: E11 10, Dec 31; E7 25, its pre-registration §6),
    # added after PLAN §4, which planned nothing for them.
    ("E11 (Dec 31; not in PLAN §4)", 0, lambda j: j["line"] == "E11", None),
    ("E7 (Dec 28; not in PLAN §4)", 0, lambda j: j["line"] == "E7", None),
    ("The methods that pass, on test", 200, None, "none yet"),
    ("M5's arm on test", 14, None, "not run (M5 failed validation)"),
    ("v2's E2", 59, None, "cut (E2's amendment 5)"),
    ("The jobs' start and end", 19, None, "paid inside each line's jobs"),
)


def cost_lines(jobs):
    """[{line, planned, used, note}] in PLAN's order; refuses a job no line claims or two lines claim."""
    used = {name: 0.0 for name, *_ in PLAN_COST}
    for j in jobs:
        claims = [name for name, _, holds, _ in PLAN_COST if holds is not None and holds(j)]
        if len(claims) != 1:
            raise ValueError(f"refused: job {j['job_id']} (line {j['line']}, {j['step']}) is claimed by {claims}")
        used[claims[0]] += j["hours"]
    return [{"line": name, "planned": planned, "used": used[name], "note": note}
            for name, planned, _, note in PLAN_COST]


def method_costs(jobs):
    """{(method, model): GPU-hours} for F's methods. A method's cost is every job of its own on that model, dry runs and
    failed tries included. M5's two arms ran in shared jobs (the dry run, and Qwen3 8B's one validation job), which
    count toward each arm's verdict; each arm's own Olmo validation job counts only toward it. M4 reuses M3a's runs, so
    its own cost is the feature jobs. The shared blind runs are on the baselines' line, not here."""
    out = {}

    def add(method, j):
        out[(method, j["model"])] = out.get((method, j["model"]), 0.0) + j["hours"]
    for j in jobs:
        if j["line"] in ("M1", "M4"):
            add(j["line"], j)
        elif j["line"] == "M3":
            add(m3_method(j), j)
        elif j["line"] == "M5":
            for arm, other in (("M5u", "fvalm5s"), ("M5s", "fvalm5u")):
                if j["step"] != other:
                    add(arm, j)
    return out


def cost_points(models, results=RESULTS, jobs=None):
    """[{method, model, hours, worst, ac_minus_b1, verdict}] for each method with any cost on a model, in METHODS'
    order. worst: the lowest point difference EA(method) − EA(B) over B1, B3 and F's r grid, in points; verdict: §9's
    pass (True) or fail (False), or 'pending' with no validation point yet (worst and ac_minus_b1 None)."""
    costs = method_costs(ledger_jobs() if jobs is None else jobs)
    out = []
    for model in models:
        p = validation_points(model, results)
        for meth in METHODS:
            if (meth, model) not in costs:
                continue
            row = {"method": meth, "model": model, "hours": costs[(meth, model)], "worst": None,
                   "ac_minus_b1": None, "verdict": "pending"}
            if meth in p:
                m = p[meth]
                row["worst"] = min(100 * (ea(m["a_c"], m["a_w"], r) - ea(p[b]["a_c"], p[b]["a_w"], r))
                                   for b in ("B1", "B3") for r in R_GRID)
                row["ac_minus_b1"] = 100 * (m["a_c"] - p["B1"]["a_c"])
                row["verdict"] = m["verdict"]
            out.append(row)
    return out


PLANNED_FILL, USED_FILL = "#d6d6d6", "#666666"
COST_NUDGE = {("M4", "olmo"): (6, -10)}   # (method, model): label offset in points, read off the rendered figure


def draw_cost(models, out_stem, results=RESULTS, jobs=None):
    """Figure 6 to <out_stem>.pdf and .png: (a) planned against used by PLAN's line; (b) one panel per model, GPU-hours
    to the verdict (log) against the worst §9 margin, the −2 floor dashed; a pending method is a dotted line at its
    cost so far."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    jobs = ledger_jobs() if jobs is None else jobs
    rows = cost_lines(jobs)
    pts = cost_points(models, results, jobs)
    _style(plt)
    fig = plt.figure(figsize=(7.2, 4.6))
    gs = fig.add_gridspec(len(models), 2, width_ratios=(1.25, 1), wspace=0.2, hspace=0.35)
    ax = fig.add_subplot(gs[:, 0])
    ys = list(range(len(rows)))[::-1]
    ax.barh(ys, [r["planned"] for r in rows], height=0.72, color=PLANNED_FILL, lw=0, zorder=1)
    ax.barh(ys, [r["used"] for r in rows], height=0.36, color=USED_FILL, lw=0, zorder=2)
    for y, r in zip(ys, rows):
        text = f"{rounding.fmt(r['used'], 1)} of {r['planned']}" if r["note"] is None else f"{r['note']}; {r['planned']} planned"
        ax.text(max(r["planned"], r["used"]) + 4, y, text, va="center", fontsize=6.3, color=INK2,
                style="normal" if r["note"] is None else "italic")
    ax.set_yticks(ys)
    ax.set_yticklabels([r["line"] for r in rows], fontsize=6.8, color=INK)
    ax.set_xlim(0, 310)
    ax.set_xlabel("GPU-hours (A100)", fontsize=7.5)
    ax.grid(axis="x", color=GRID, lw=1)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    total = sum(j["hours"] for j in jobs)
    ax.set_title(f"(a) Planned against used, by PLAN §4's line\nplanned after the cuts "
                 f"{sum(r['planned'] for r in rows)}; used {rounding.fmt(total, 1)} of 800 (the ledger)", fontsize=7.5, color=INK,
                 loc="left")
    ax.legend(handles=[Patch(facecolor=PLANNED_FILL, label="planned"), Patch(facecolor=USED_FILL, label="used")],
              loc=(0.66, 0.5), frameon=False, fontsize=7, labelcolor=INK2)
    for i, model in enumerate(models):
        bx = fig.add_subplot(gs[i, 1])
        bx.set_xscale("log")
        bx.set_xlim(0.15, 150)
        bx.set_ylim(-17, 3)
        bx.axhline(-2, color=INK2, lw=1, ls=(0, (4, 3)), zorder=1)
        bx.text(0.16, -1.6, "§9's floor, −2", fontsize=6.3, color=INK2)
        bx.grid(color=GRID, lw=1)
        bx.set_axisbelow(True)
        for side in ("top", "right"):
            bx.spines[side].set_visible(False)
        bx.set_ylabel("worst margin (points)", fontsize=7)
        bx.text(0.02, 0.97, NAMES.get(model, model), transform=bx.transAxes, ha="left", va="top", fontsize=7.5,
                color=INK, fontweight="bold")
        for p in (p for p in pts if p["model"] == model):
            col = COLOUR[kind(p["method"])]
            if p["verdict"] == "pending":
                bx.axvline(p["hours"], color=col, lw=1.2, ls=(0, (1, 2)), zorder=2)
                bx.annotate(f"{p['method']}: pending,\n{rounding.fmt(p['hours'], 1)} so far", (p["hours"], -6),
                            xytext=(-4, 0), textcoords="offset points", ha="right", va="center", fontsize=6.3,
                            color=INK2)
                continue
            passed = p["verdict"] is True
            bx.scatter([p["hours"]], [p["worst"]], s=36, zorder=3, color=col if passed else "white",
                       edgecolors=col, linewidths=1.6)
            bx.annotate(p["method"], (p["hours"], p["worst"]), xytext=COST_NUDGE.get((p["method"], model), (6, 4)),
                        textcoords="offset points", fontsize=6.8, color=INK)
        if i == 0:
            bx.set_title("(b) Each method: GPU-hours to its verdict\nagainst its worst §9 margin", fontsize=7.5,
                         color=INK, loc="left")
        if i == len(models) - 1:
            bx.set_xlabel("GPU-hours to the verdict (log scale)", fontsize=7.5)
    handles = [Line2D([], [], ls="", marker="o", markersize=6, color=COLOUR["trained"], mfc="white", mew=1.6,
                      label="trained, failed"),
               Line2D([], [], ls="", marker="o", markersize=6, color=COLOUR["prompted"], mfc="white", mew=1.6,
                      label="not trained, failed"),
               Line2D([], [], ls="", marker="o", markersize=6, color=COLOUR["prompted"], label="not trained, passed")]
    fig.legend(handles=handles, loc="lower right", ncol=3, frameon=False, fontsize=7, labelcolor=INK2,
               bbox_to_anchor=(0.98, -0.03))
    return _save(fig, plt, out_stem)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--figure", choices=("1", "2", "3", "4", "5", "6"), default="2")
    ap.add_argument("--out", required=True, help="output path without extension; writes .pdf and .png")
    ap.add_argument("--models", default="qwen3-8b,olmo", help="the panels of Figures 1, 2, 4, 5 and 6")
    a = ap.parse_args(argv)
    models = a.models.split(",")
    draw = {"1": lambda: draw_ea(models, a.out), "2": lambda: draw_tradeoff(models, a.out),
            "3": lambda: draw_role(a.out), "4": lambda: draw_channels(models, a.out),
            "5": lambda: draw_frontier(models, a.out), "6": lambda: draw_cost(models, a.out)}[a.figure]
    for f in draw():
        print(f)


if __name__ == "__main__":
    main()
