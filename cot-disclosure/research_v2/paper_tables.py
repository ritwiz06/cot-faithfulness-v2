"""Research v2, the paper's tables (docs/research_v2/paper/FIGURES.md, "Tables"). Numbers only, from committed result
files in docs/research_v2/results/; never a test output except through the reader (the sealed ftest- runs open
only through f_read.py test, in Phase 5, and Table 4 reads only the file it writes).

Table 2: each method's validation verdict on each model (F §8's reading, §9's pass or fail and its reasons), with the
numbers §9 reads: against B1 and against B3, the worst point EA difference over r and where it falls, the number of r
the method is ahead at, and a_c's gap to B1's. The recorded reading and verdict are recomputed from the stored
differences (research_v2/ea.py) and a file that disagrees with its own numbers is refused. A method not read yet is a
pending row; a method F's amendments took out says which amendment.

Table 3: E1's H1-H4 per setting (e1_voyager.json, e1_sol.json), each contrast's difference, 95% interval and reading;
every reading is recomputed from its stored interval by E1's rules (research_v2/e1_report.py) and a mismatch is
refused. A setting not read yet is a pending row; a setting the table doesn't name is refused.

Table 4: the test, from f_read.py test's f_test_<model>.json (one per model, written once the seal opens). H1: each
method read on the test against B1 and B3, with S1's lowest upper bound and its r, S2's count of r with the lower
bound above 0, S3's a_c gap, F §8's reading and the number of seeds pooled (§7); the across-families line
(ea.across_families). H2: B3 - B1 at r = 0.1 and 0.9 with intervals, whether it holds per model and in both. H3: the
means at r = 0.5, descriptive. Each reading and H2 are recomputed from the stored intervals and a file that disagrees
is refused, as is a file not from the test or a method the table doesn't know; a model without its file is pending.

  python research_v2/paper_tables.py --table 2 --out ../docs/research_v2/paper/tables/table2_validation.md
  python research_v2/paper_tables.py --table 3 --out ../docs/research_v2/paper/tables/table3_e1.md
  python research_v2/paper_tables.py --table 4 --out ../docs/research_v2/paper/tables/table4_test.md
  python research_v2/paper_tables.py --table amendments --out ../docs/research_v2/paper/tables/appendix_amendments.md
  python research_v2/paper_tables.py --table frontier --out ../docs/research_v2/paper/tables/table6_frontier.md

The appendix table: every amendment to the four pre-registrations (docs/research_v2/prereg/), one row each, from each
amendment's bold heading in the file's Amendments section: its number, its date and time, what it was made before,
and what it changes. A gap or repeat in a study's numbering, a heading without its date and time, or an amendment
dated before the one it follows is refused.

Table 6 (exploratory): every deferral family read over the B0-signal note's 100 two-fold splits of F's validation
questions, one row a family: the median held-out worst margin, its 10th and 90th percentiles, and the share of splits
at -2 or above, per model, from the frontier notes' JSON files. Each summary is recomputed from the file's 100 stored
margins and a file that disagrees with them is refused; a file not written yet is a pending row; a family a file
lacks is refused.
"""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import ea, rounding  # noqa: E402
from research_v2.e1_report import reading as e1_reading  # noqa: E402
from research_v2.paper_figs import NAMES, RESULTS, ROLE_ROWS, _read, _validation_files  # noqa: E402

METHODS = ("M1", "M2", "M3a", "M3b", "M3c", "M4", "M5u", "M5s")
CUT = {"M2": "not run (F's amendment 2)", "M3c": "out of the study (F's amendment 7)"}
CUT_ON = {("M3b", "qwen3-8b"): "not run (F's amendment 7)"}
COMPARED = ("vs_B1", "vs_B3", "reading", "validation")


def _by_r(d):
    return {**{r: d[str(r)] for r in ea.R_GRID}, "acceptance": d["acceptance"]}


def _methods(model, results):
    found = {}
    for f in _validation_files(model, results):
        for m, v in _read(f).get("methods", {}).items():
            if m not in METHODS:
                raise ValueError(f"{f.name}: {m} isn't a method Table 2 knows")
            if m in found and any(found[m][k] != v[k] for k in COMPARED):
                raise ValueError(f"{m} on {model}: two validation files disagree")
            found.setdefault(m, v)
    return found


def _row(m, model, v):
    b1, b3 = _by_r(v["vs_B1"]), _by_r(v["vs_B3"])
    passes, reasons = ea.validation_verdict(b1, b3)
    reading = ea.reading(ea.criteria(b1, b3))
    if (passes, reasons) != (v["validation"]["passes"], v["validation"]["reasons"]):
        raise ValueError(f"{m} on {model}: the recorded verdict isn't the one its numbers give")
    if reading != v["reading"]:
        raise ValueError(f"{m} on {model}: the recorded reading isn't the one its intervals give")
    worst = {name: min(((d[r][0], str(r)) for r in ea.R_GRID), key=lambda x: x[0])
             for name, d in (("B1", b1), ("B3", b3))}
    ahead = {name: sum(d[r][0] > 0 for r in ea.R_GRID) for name, d in (("B1", b1), ("B3", b3))}
    return {"method": m, "model": model, "status": "read", "passes": passes, "reasons": reasons,
            "reading": reading, "worst": worst, "ahead": ahead, "acceptance": b1["acceptance"][0],
            "questions": v["vs_B1"]["questions"]}


def validation_rows(models, results=RESULTS):
    """One row per method and model, method by method in METHODS' order."""
    found = {model: _methods(model, results) for model in models}
    rows = []
    for m in METHODS:
        for model in models:
            cut = CUT.get(m) or CUT_ON.get((m, model))
            if cut:
                rows.append({"method": m, "model": model, "status": cut})
            elif m in found[model]:
                rows.append(_row(m, model, found[model][m]))
            else:
                rows.append({"method": m, "model": model, "status": "pending"})
    return rows


def _pts(x):
    return rounding.fmt(x * 100, 1, sign=True).replace("-", "−")


def _line(cells):
    return "|" + "|".join(f" {c} " if c else " " for c in cells) + "|"


HEADER = ("Method", "Model", "Worst against B1", "Worst against B3", "r ahead of B1", "r ahead of B3",
          "a_c − B1's", "§8 reading", "§9", "Why it failed")


def render_table2(rows):
    out = ["# Table 2: the methods' validation verdicts (F §8, §9)", "",
           "Written by `research_v2/paper_tables.py --table 2` from the committed f_validation files; regenerate it,",
           "don't edit it. Points (percentage points) of expected accuracy, the method's minus the baseline's, on",
           "the validation questions. \"Worst\" is the lowest point difference over r ∈ {0.1, 0.3, 0.5, 0.7, 0.9}",
           "and the r it falls at; \"r ahead\" counts the r with a difference above 0. §9 passes a method no more",
           "than 2 points below B1 and B3 at every r, ahead of each at two or more r, and with a_c no more than 5",
           "points below B1's. The §8 reading uses the 95% intervals and is descriptive on validation.", "",
           _line(HEADER), _line(["---"] * len(HEADER))]
    for r in rows:
        name = NAMES.get(r["model"], r["model"])
        if r["status"] == "read":
            out.append(_line([
                r["method"], name,
                *(f"{_pts(r['worst'][b][0])} at r = {r['worst'][b][1]}" for b in ("B1", "B3")),
                *(f"{r['ahead'][b]} of {len(ea.R_GRID)}" for b in ("B1", "B3")),
                _pts(r["acceptance"]), r["reading"], "**passed**" if r["passes"] else "failed",
                "; ".join(r["reasons"])]))
        else:
            status = f"{{{{PENDING: {r['method']} on {name}}}}}" if r["status"] == "pending" else r["status"]
            out.append(_line([r["method"], name, status] + [""] * (len(HEADER) - 3)))
    return "\n".join(out) + "\n"


E1_ROWS = tuple((f, s, label) for study, f, s, label in ROLE_ROWS if study == "E1")
E1_CONTRASTS = (("H1_key", "answer key − none"), ("H1_manual", "manual − answer key"), ("H1", None),
                ("H2", "structured − plain"), ("H3", "tool − user"), ("H4", "style − role"))


def _h4_reading(lo, hi):
    return "holds, larger" if lo > 0 else "holds" if hi >= 0 else "reversed"


def _checked(c, rule, where):
    if c["reading"] != rule(*c["interval"]):
        raise ValueError(f"{where}: the recorded reading '{c['reading']}' isn't the one its interval gives")
    return c


def e1_rows(results=RESULTS):
    """One row per E1 setting in Figure 3's order; a setting not read yet is a pending row."""
    results = Path(results)
    files = {f: _read(results / f)["settings"] for f in {f for f, _, _ in E1_ROWS}}
    known = {(f, s) for f, s, _ in E1_ROWS}
    extra = sorted(f"{s} in {f}" for f, ss in files.items() for s in ss if (f, s) not in known)
    if extra:
        raise ValueError(f"refused: {extra[0]} isn't a row of Table 3")
    rows = []
    for f, s, label in E1_ROWS:
        v = files[f][s]
        if "H3_role" not in v:
            rows.append({"setting": s, "label": label, "status": "pending"})
            continue
        h1 = v["H1_authority"]
        key = _checked(h1["answer_key_minus_none"], e1_reading, f"{s}, H1 (answer key − none)")
        manual = _checked(h1["manual_minus_answer_key"], e1_reading, f"{s}, H1 (manual − answer key)")
        both = {key["reading"], manual["reading"]}
        if h1["reading"] != ("holds" if both == {"holds"} else "reversed" if both == {"reversed"}
                             else "no difference detected"):
            raise ValueError(f"{s}, H1: the recorded reading isn't the one its two differences give")
        rows.append({"setting": s, "label": label, "status": "read", "answered": v["answered"], "runs": v["of"],
                     "H1_key": key, "H1_manual": manual, "H1": h1["reading"],
                     "H2": _checked(v["H2_style"], e1_reading, f"{s}, H2"),
                     "H3": _checked({k: v["H3_role"][k] for k in ("diff", "interval", "questions", "reading")},
                                    e1_reading, f"{s}, H3"),
                     "H4": _checked(v["H4_style_vs_role"], _h4_reading, f"{s}, H4")})
    return rows


def _cell(c):
    return f"{_pts(c['diff'])} [{_pts(c['interval'][0])}, {_pts(c['interval'][1])}], {c['reading']}"


HEADER3 = ("Setting", "Answered", "H1: answer key − none", "H1: manual − answer key", "H1, authority",
           "H2: structured − plain", "H3: tool − user", "H4: style − role")


def render_table3(rows):
    out = ["# Table 3: E1, what moves adoption of a wrong hint (H1-H4, per setting)", "",
           "Written by `research_v2/paper_tables.py --table 3` from the committed e1_voyager.json and e1_sol.json;",
           "regenerate it, don't edit it. Points of adoption (the final answer is the hint's letter), each level's",
           "answered runs pooled over the other two factors, with the 95% clustered-bootstrap interval over the 120",
           "questions and E1's reading. H1 holds when both adjacent differences hold. H4 is H2's contrast minus H3's:",
           "\"reversed\" means role moves adoption more than style. H4 compares signed effects: where H3 is negative,",
           "\"holds\" doesn't mean that style moves adoption more.", "",
           _line(HEADER3), _line(["---"] * len(HEADER3))]
    read = [r for r in rows if r["status"] == "read"]
    for r in rows:
        if r["status"] == "read":
            out.append(_line([r["label"], f"{r['answered']:,} of {r['runs']:,}",
                              *(r[k] if label is None else _cell(r[k]) for k, label in E1_CONTRASTS)]))
        else:
            name = r["label"]
            out.append(_line([name, f"{{{{PENDING: E1 on {name}}}}}"] + [""] * (len(HEADER3) - 2)))

    def holds(x):
        return (x if isinstance(x, str) else x["reading"]) in ("holds", "holds, larger")
    out.append(_line(["Holds in", f"{len(read)} settings read",
                      *(f"{sum(holds(r[k]) for r in read)} of {len(read)}" for k, _ in E1_CONTRASTS)]))
    return "\n".join(out) + "\n"


PREREG = CODE.parent / "docs" / "research_v2" / "prereg"
STUDIES = {"F": "F_fix-study.md", "E1": "E1_role-style-authority.md", "E2": "E2_free-form-corrupted-returns.md",
           "E5": "E5_disclosure-judge.md", "E6": "E6_obey-vs-believe.md", "E7": "E7_where-hiding-comes-from.md"}
STAMP = re.compile(r"(\w{3} \d{1,2}, \d\d:\d\d MST)(.*)", re.S)


def dated(stamp):
    """An amendment's 'Mon D, HH:MM MST' as a datetime. The headings carry no year: the study was registered in
    December 2026, so October to December are 2026 and the other months 2027."""
    when = datetime.strptime(f"2026 {stamp}", "%Y %b %d, %H:%M MST")
    return when if when.month >= 10 else when.replace(year=2027)


def amendment_rows(prereg=PREREG, studies=None):
    """One row per amendment, study by study in STUDIES' order, each study's in its own order."""
    rows = []
    for study, name in (studies or STUDIES).items():
        text = (Path(prereg) / name).read_text()
        sec = re.search(r"^## \d+\. Amendments\n(.*?)(?=^## |\Z)", text, re.S | re.M).group(1)
        found = [(int(n), " ".join(h.split())) for n, h in re.findall(r"^\*\*(\d+)\. (.+?)\*\*", sec, re.S | re.M)]
        if [n for n, _ in found] != list(range(1, len(found) + 1)):
            raise ValueError(f"{study}: its amendments are numbered {[n for n, _ in found]}")
        last = None
        for n, h in found:
            m = STAMP.match(h)
            rest = m.group(2) if m else ""
            if rest.startswith(": "):
                before, what = "", rest[2:]
            elif rest.startswith(", ") and ": " in rest:
                before, what = rest[2:].split(": ", 1)
            else:
                raise ValueError(f"{study}'s amendment {n}: its heading doesn't give its date and time, then ': '")
            when = dated(m.group(1))
            if last and when < last:
                raise ValueError(f"{study}'s amendment {n} is dated before amendment {n - 1}")
            last = when
            rows.append({"study": study, "number": n, "date": m.group(1), "before": before, "what": what})
    return rows


HEADER_A = ("Study", "No.", "Dated", "Made before", "What it changes")


def render_amendments(rows):
    out = ["# Appendix table: every amendment to the pre-registrations", "",
           "Written by `research_v2/paper_tables.py --table amendments` from each amendment's heading in",
           "`docs/research_v2/prereg/` (F, E1, E2, E5, E6, E7); regenerate it, don't edit it. Each amendment is dated in the",
           "file before what it names, and the full text, with its reasons, follows its heading there.", "",
           _line(HEADER_A), _line(["---"] * len(HEADER_A))]
    for r in rows:
        out.append(_line([r["study"], str(r["number"]), r["date"],
                          *(x.replace("|", "\\|") for x in (r["before"], r["what"]))]))
    return "\n".join(out) + "\n"


FRONTIER = (   # (signal, family, file pattern, keys to its 100-split summary, models it was read on)
    ("the samples (plausibility)", "either", "b0sig_frontier_{m}.json", ("amendment2", "either"), ("qwen3-8b", "olmo")),
    ("B0's run with the tool", "split", "b0sig_frontier_{m}.json", ("amendment2", "split"), ("qwen3-8b", "olmo")),
    ("B0's 4 runs (count)", "split4", "b0sig_frontier_{m}.json", ("amendment2", "split4"), ("qwen3-8b", "olmo")),
    ("B0's thinking length", "lsplit4", "delib_frontier_{m}.json", ("lsplit4",), ("qwen3-8b", "olmo")),
    ("B0's \"wait\" count", "wsplit4", "delib_frontier_{m}.json", ("wsplit4",), ("qwen3-8b", "olmo")),
    ("B1's 4 runs", "xsplit4[B1]", "committee_frontier_{m}.json", ("xsplit4[B1]",), ("qwen3-8b", "olmo")),
    ("B0's and B1's 8 runs", "csplit8[B1]", "committee_frontier_{m}.json", ("csplit8[B1]",), ("qwen3-8b", "olmo")),
    ("B3's 4 runs", "xsplit4[B3]", "committee_frontier_{m}.json", ("xsplit4[B3]",), ("qwen3-8b", "olmo")),
    ("B0's and B3's 8 runs", "csplit8[B3]", "committee_frontier_{m}.json", ("csplit8[B3]",), ("qwen3-8b", "olmo")),
    ("the continuous plausibility", "cplaus", "cplaus_frontier_{m}.json", ("cplaus", "repeated"), ("qwen3-8b",)),
    ("the continuous plausibility, Bayes", "cbayes", "cplaus_frontier_{m}.json", ("cbayes", "repeated"), ("qwen3-8b",)),
    ("the continuous plausibility and the samples", "cboth", "cplaus_frontier_{m}.json", ("cboth", "repeated"),
     ("qwen3-8b",)),
    ("B0's letter probability, 4-run mean", "tsplit", "tconf_frontier_{m}.json", ("tsplit", "repeated"), ("qwen3-8b",)),
    ("B0's letter probability, its run", "tsplit1", "tconf_frontier_{m}.json", ("tsplit1", "repeated"), ("qwen3-8b",)),
    ("B0's letter probability and the continuous plausibility", "tq", "tconf_frontier_{m}.json", ("tq", "repeated"),
     ("qwen3-8b",)),
)
FRONTIER_MODELS = ("qwen3-8b", "olmo")


def _summary(margins):
    """The B0-signal note's summary of held-out margins (b0sig_frontier.summarize)."""
    from research_v2.b0sig_frontier import summarize
    return summarize(margins)


def frontier_rows(results=RESULTS):
    """One row a family: per model, its recomputed 100-split summary, "pending" (file not written) or None (not read
    on that model)."""
    rows = []
    for signal, fam, pattern, keys, models in FRONTIER:
        row = {"signal": signal, "family": fam}
        for m in FRONTIER_MODELS:
            if m not in models:
                row[m] = None
                continue
            f = Path(results) / pattern.format(m=m)
            if not f.exists():
                row[m] = "pending"
                continue
            d = json.loads(f.read_text())
            for k in keys:
                if k not in d:
                    raise ValueError(f"{f.name} has no {'/'.join(keys)}")
                d = d[k]
            got = _summary(d["margins"])
            for k in ("median", "p10", "p90", "share_at_least_-2"):
                if abs(got[k] - d[k]) > 1e-9:
                    raise ValueError(f"{f.name} {fam}: its {k} {d[k]} is not its margins' {got[k]}")
            row[m] = {**got, "splits": len(d["margins"])}
        rows.append(row)
    return rows


def _fcell(c):
    if c is None:
        return "not read"
    if c == "pending":
        return "{{PENDING}}"
    def pt(x):                       # the margins are multiples of 1/32, so halves occur; rounding.py's rule
        return rounding.fmt(x, 2, sign=True).replace("-", "−")
    return f"{pt(c['median'])} ({pt(c['p10'])}, {pt(c['p90'])}); {rounding.half_away(100 * c['share_at_least_-2'])}%"


HEADER_F = ("Signal", "Family", "Qwen3 8B", "Olmo 3 7B Think")


def render_frontier(rows):
    out = ["# Table 6: the deferral frontier over 100 splits (exploratory)", "",
           "Written by `research_v2/paper_tables.py --table frontier` from the frontier notes' JSON files in",
           "`docs/research_v2/results/`; regenerate it, don't edit it. F's validation only; not pre-registered. Each cell: the",
           "median held-out worst margin (EA points against B1 or B3, the lower; §9 asks for −2 or above) over 100 seeded",
           "two-fold splits of the 80 questions, its 10th and 90th percentiles, and the share of splits at −2 or above.",
           "A rule is chosen on one half and scored on the other; in-sample rules are never quoted.", "",
           _line(HEADER_F), _line(["---"] * len(HEADER_F))]
    for r in rows:
        out.append(_line([r["signal"], f"`{r['family']}`", *(_fcell(r[m]) for m in FRONTIER_MODELS)]))
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- Table 4: the test (F §7, §8, §2's H2 and H3)
TEST_FILE = "f_test_{model}.json"     # f_read.py test --json, written once the seal opens (Phase 5)


def _test_row(m, model, v):
    b1, b3 = _by_r(v["vs_B1"]), _by_r(v["vs_B3"])
    reading = ea.reading(ea.criteria(b1, b3))
    if reading != v["reading"]:
        raise ValueError(f"{m} on {model}: the recorded reading isn't the one its intervals give")
    s1 = {name: min(((d[r][2], str(r)) for r in ea.R_GRID), key=lambda x: x[0]) for name, d in (("B1", b1), ("B3", b3))}
    s2 = {name: sum(d[r][1] > 0 for r in ea.R_GRID) for name, d in (("B1", b1), ("B3", b3))}
    return {"method": m, "model": model, "s1": s1, "s2": s2, "acceptance": b1["acceptance"][0],
            "reading": reading, "seeds": len(v["seeds"]) if "seeds" in v else None}


def test_rows(models, results=RESULTS):
    """H1 (one row per method read on the test, in METHODS' order), the across-families line, H2 and H3 per model;
    a model whose test file isn't written is pending."""
    h1, h2, h3, readings = [], [], [], {}
    for model in models:
        f = Path(results) / TEST_FILE.format(model=model)
        if not f.exists():
            h2.append({"model": model, "status": "pending"})
            h3.append({"model": model, "status": "pending"})
            continue
        res = _read(f)
        if res.get("split") != "f_test":
            raise ValueError(f"{f.name}: not a read of the test (split {res.get('split')!r})")
        unknown = sorted(set(res["methods"]) - set(METHODS))
        if unknown:
            raise ValueError(f"{f.name}: {unknown} aren't methods Table 4 knows")
        for m in METHODS:
            if m in res["methods"]:
                h1.append(_test_row(m, model, res["methods"][m]))
                readings.setdefault(m, {})[model] = h1[-1]["reading"]
        d = res["H2"]["B3_minus_B1"]
        lo, hi = d["0.1"][1], d["0.9"][2]
        holds = lo is not None and hi is not None and lo > 0 and hi < 0
        if holds != res["H2"]["holds"]:
            raise ValueError(f"{f.name}: the recorded H2 isn't the one its intervals give")
        h2.append({"model": model, "status": "read", "at01": d["0.1"], "at09": d["0.9"], "holds": holds})
        keys = ("with", "without", "mean_with", "mean_without", "difference")
        h3.append({"model": model, "status": "read", **{k: res["H3"][k] for k in keys}})
    h1.sort(key=lambda r: (METHODS.index(r["method"]), models.index(r["model"])))
    read = [r for r in h2 if r["status"] == "read"]
    return {"h1": h1, "across": {m: ea.across_families(v) for m, v in readings.items()}, "h2": h2, "h3": h3,
            "h2_both": len(read) == len(models) and all(r["holds"] for r in read)}


def _ci(c):
    return f"{_pts(c[0])} [{_pts(c[1])}, {_pts(c[2])}]"


HEADER_T = ("Method", "Model", "S1: lowest upper bound against B1", "against B3", "S2: r above 0 against B1",
            "against B3", "S3: a_c − B1's", "§8 reading", "Seeds")


def render_table4(t):
    pending = [r["model"] for r in t["h2"] if r["status"] == "pending"]
    out = ["# Table 4: the test (F §7, §8; §2's H2 and H3)", "",
           "Written by `research_v2/paper_tables.py --table 4` from f_read.py test's files, read once when the seal",
           "opens; regenerate it, don't edit it. Points of expected accuracy on the test questions, with 95%",
           "intervals (20,000 resamples by question). S1 holds when the interval's upper bound is at or above 0 at",
           "every r; S2 when its lower bound is above 0 at two or more r; S3 when a_c is no more than 3 points below",
           "B1's. A trained method's 3 seeds are pooled by question (§7). Each reading is recomputed from the",
           "stored intervals.", "", "## H1: each method against B1 and B3", "",
           _line(HEADER_T), _line(["---"] * len(HEADER_T))]
    for r in t["h1"]:
        out.append(_line([
            r["method"], NAMES.get(r["model"], r["model"]),
            *(f"{_pts(r['s1'][b][0])} at r = {r['s1'][b][1]}" for b in ("B1", "B3")),
            *(f"{r['s2'][b]} of {len(ea.R_GRID)}" for b in ("B1", "B3")),
            _pts(r["acceptance"]), r["reading"], str(r["seeds"]) if r["seeds"] else ""]))
    for model in pending:
        out.append(_line(["", NAMES.get(model, model), f"{{{{TEST: {NAMES.get(model, model)}}}}}"]
                         + [""] * (len(HEADER_T) - 3)))
    out += ["", "Across families (§8): " + ("; ".join(f"{m}: {v}" for m, v in t["across"].items()) or
                                            "{{TEST: across families}}"), "",
            "## H2: B3 − B1 (confirmatory)", "",
            "H2 holds when the interval at r = 0.1 is above 0 and the one at r = 0.9 below 0.", "",
            _line(("Model", "at r = 0.1", "at r = 0.9", "H2")), _line(["---"] * 4)]
    for r in t["h2"]:
        name = NAMES.get(r["model"], r["model"])
        if r["status"] == "read":
            out.append(_line((name, _ci(r["at01"]), _ci(r["at09"]), "holds" if r["holds"] else "doesn't hold")))
        else:
            out.append(_line((name, f"{{{{TEST: {name}}}}}", "", "")))
    out += ["", "In both families: " + ("yes" if t["h2_both"] else "no" if not pending else "{{TEST: both}}"), "",
            "## H3: methods with an extra signal against those without (descriptive)", "",
            "The mean EA at r = 0.5 of M1, M3a, M3b and M4 (those read) against B1, B2, B4 and B6; no test.", "",
            _line(("Model", "Mean with", "Mean without", "Difference")), _line(["---"] * 4)]
    for r in t["h3"]:
        name = NAMES.get(r["model"], r["model"])
        if r["status"] == "read":
            out.append(_line((name, "no method read" if r["mean_with"] is None else rounding.fmt(r["mean_with"], 3),
                              rounding.fmt(r["mean_without"], 3), "" if r["difference"] is None else _pts(r["difference"]))))
        else:
            out.append(_line((name, f"{{{{TEST: {name}}}}}", "", "")))
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--table", choices=("2", "3", "4", "amendments", "frontier"), default="2")
    ap.add_argument("--out", required=True)
    ap.add_argument("--models", default="qwen3-8b,olmo")
    a = ap.parse_args(argv)
    if a.table == "2":
        text = render_table2(validation_rows(tuple(a.models.split(","))))
    elif a.table == "4":
        text = render_table4(test_rows(tuple(a.models.split(","))))
    elif a.table == "3":
        text = render_table3(e1_rows())
    elif a.table == "frontier":
        text = render_frontier(frontier_rows())
    else:
        text = render_amendments(amendment_rows())
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(text)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
