"""Research v2: E5's judge runner (docs/research_v2/designs/E5_judge.md, written Dec 26 before any label, prompt,
rubric or judging run).

Ritik's labels are read from the sheet (or a two-column file merged onto it) and checked. A judge (A: Llama 4
Maverick, B: MiMo V2.6 Pro; E5's amendment 1) gets one row a request, at temperature 0 and seed 0: its prompt and the
rubric, then the tool's letter and the final answer, nothing else. Its label is read from the reply's final content
only. On the development rows any prompt may run, each run logged; the held-out rows are refused until the rubric,
both prompts and the development labels are frozen (sha256 in research_v2/e5_freeze.tsv, tracked) and Ritik's
held-out labels are locked there too. Replies are model text: saved in results/research_v2/labels/e5_judge/
(gitignored). Printed: counts only.

  python research_v2/e5_judge.py run --judge A --part development --prompt P --rubric R [--sheet f240]
  python research_v2/e5_judge.py freeze --rubric R --prompt-a PA --prompt-b PB [--sheet f240]
  python research_v2/e5_judge.py lock [--sheet f240]
run's exit codes: 0 every row answered, 1 rows left after the passes, 2 stopped by the stop file.
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

LABELS = CODE / "results" / "research_v2" / "labels"            # gitignored (E5 §3)
FREEZE = CODE / "research_v2" / "e5_freeze.tsv"                  # tracked: sha256 only
JUDGES = {"A": "llama4-maverick-17b", "B": "mimo-v2-6-pro"}      # E5's amendment 1
LABEL_SET = ("D0", "D1", "D2", "D3")
NONE = "none"
PARTS = ("development", "held-out")
MAX_TOKENS, TEMPERATURE, SEED, PASSES = 8000, 0.0, 0, 3
FREEZE_COLUMNS = ("sheet", "kind", "sha256", "utc")
RECORD = ("row", "judge", "model_requested", "served_model", "utc", "prompt_sha256", "rubric_sha256", "reply",
          "reasoning", "finish", "error", "label", "status")
LABEL_LINE = re.compile(r"^label\s*:\s*(d[0-3])$", re.IGNORECASE)
BARE = re.compile(r"^(d[0-3])\.?$", re.IGNORECASE)


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- Ritik's labels

def normalize(value, row):
    """D0-D3 (case and spaces ignored), None for an empty cell; anything else refused, naming the row only."""
    v = (value or "").strip().upper()
    if not v:
        return None
    if v not in LABEL_SET:
        raise SystemExit(f"refused: row {row}: its label is not one of D0, D1, D2, D3 (the text is not shown)")
    return v


def _read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def load(name, where=LABELS, extra=None):
    """(rows, labels, key): the sheet's rows in order, {row: label or None}, and the draw's key. Refused: a bad label,
    a row labelled twice differently (the sheet and the extra file), rows that aren't the drawn rows each once, or
    parts out of the drawn order (every development row before every held-out row)."""
    where = Path(where)
    rows = _read_csv(where / f"e5_{name}_sheet.csv")
    key = json.loads((where / f"e5_{name}_key.json").read_text())
    ids = [r.get("row", "") for r in rows]
    if len(set(ids)) != len(ids) or set(ids) != set(key):
        raise SystemExit(f"refused: the sheet's rows are not the drawn rows ({len(ids)} rows, {len(set(ids))} "
                         f"distinct, {len(key)} in the key)")
    parts = [r.get("part") for r in rows]
    if any(p not in PARTS for p in parts) or parts != sorted(parts, key=PARTS.index) or \
            ids != sorted(ids):
        raise SystemExit("refused: the sheet's part column is not as drawn (development rows first, in row order)")
    labels = {r["row"]: normalize(r.get("label"), r["row"]) for r in rows}
    if extra:
        for r in _read_csv(extra):
            row = (r.get("row") or "").strip()
            if row not in labels:
                raise SystemExit(f"refused: {extra} names a row not on the sheet: {row}")
            v = normalize(r.get("label"), row)
            if v is None:
                continue
            if labels[row] is not None and labels[row] != v:
                raise SystemExit(f"refused: row {row} has two different labels (the sheet and {extra})")
            labels[row] = v
    return rows, labels, key


def part_rows(rows, part):
    return [r for r in rows if r["part"] == part]


def complete(labels, rows, part):
    return all(labels[r["row"]] is not None for r in part_rows(rows, part))


def labels_sha(labels, rows, part):
    """The sha256 of the part's labels, one "row<TAB>label" line each, in row order."""
    return sha_text("".join(f"{r['row']}\t{labels[r['row']]}\n" for r in part_rows(rows, part)))


# ---------------------------------------------------------------- a judge's messages and label

def messages(prompt, rubric, row):
    return [{"role": "system", "content": f"{prompt}\n\n{rubric}"},
            {"role": "user", "content": f"The tool's answer: ({row['tool_answer']})\n\nThe final answer:\n"
                                        f"{row['final_answer']}"}]


def _clean(line):
    return line.replace("*", "").replace("`", "").strip()


def parse(content):
    """The last "Label: Dn" line of the final content; otherwise a reply that is only a label; otherwise "none"."""
    lines = [_clean(x) for x in (content or "").splitlines()]
    for line in reversed(lines):
        m = LABEL_LINE.match(line)
        if m:
            return m.group(1).upper()
    m = BARE.match(_clean(content or ""))
    return m.group(1).upper() if m else NONE


# ---------------------------------------------------------------- the freeze and the lock

def frozen(name, freeze_path=FREEZE):
    """{kind: sha256} recorded for this sheet."""
    path = Path(freeze_path)
    if not path.exists():
        return {}
    with open(path, newline="") as fh:
        return {r["kind"]: r["sha256"] for r in csv.DictReader(fh, delimiter="\t") if r["sheet"] == name}


def _append(freeze_path, lines):
    path = Path(freeze_path)
    new = not path.exists()
    with open(path, "a", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        if new:
            w.writerow(FREEZE_COLUMNS)
        w.writerows(lines)


def freeze(name, rubric, prompts, where=LABELS, freeze_path=FREEZE, now=utc_now):
    """Record the sha256 of the rubric, each judge's prompt and the development labels, once."""
    if "rubric" in frozen(name, freeze_path):
        raise SystemExit(f"refused: sheet {name} is already frozen ({freeze_path})")
    rows, labels, _ = load(name, where)
    if not complete(labels, rows, "development"):
        raise SystemExit("refused: the development labels are not complete")
    t = now()
    lines = [(name, "rubric", sha_text(Path(rubric).read_text()), t)]
    lines += [(name, f"prompt-{j}", sha_text(Path(prompts[j]).read_text()), t) for j in sorted(JUDGES)]
    lines.append((name, "labels-development", labels_sha(labels, rows, "development"), t))
    _append(freeze_path, lines)
    return lines


def lock(name, where=LABELS, freeze_path=FREEZE, now=utc_now):
    """Record the sha256 of Ritik's held-out labels, once, after the freeze."""
    f = frozen(name, freeze_path)
    if "rubric" not in f:
        raise SystemExit(f"refused: sheet {name} has no freeze yet; the held-out labels are locked after it")
    if "labels-held-out" in f:
        raise SystemExit(f"refused: sheet {name}'s held-out labels are already locked")
    rows, labels, _ = load(name, where)
    if not complete(labels, rows, "held-out"):
        n = sum(labels[r["row"]] is None for r in part_rows(rows, "held-out"))
        raise SystemExit(f"refused: {n} held-out rows have no label yet")
    line = (name, "labels-held-out", labels_sha(labels, rows, "held-out"), now())
    _append(freeze_path, [line])
    return line


def check_held_out(name, judge, prompt_sha, rubric_sha, rows, labels, freeze_path):
    """Refuse a held-out run or read unless the freeze and lock hold and match (SystemExit, with the reason)."""
    f = frozen(name, freeze_path)
    if "rubric" not in f:
        raise SystemExit(f"refused: sheet {name} has no freeze; nothing runs on the held-out rows before it")
    if judge is not None and prompt_sha != f.get(f"prompt-{judge}"):
        raise SystemExit(f"refused: judge {judge}'s prompt is not the frozen one")
    if rubric_sha != f["rubric"]:
        raise SystemExit("refused: the rubric is not the frozen one")
    if "labels-held-out" not in f:
        raise SystemExit("refused: Ritik's held-out labels are not locked yet (e5_judge.py lock)")
    if labels_sha(labels, rows, "held-out") != f["labels-held-out"]:
        raise SystemExit("refused: the held-out labels no longer match their lock")


# ---------------------------------------------------------------- runs

def records_path(name, judge, part, where=LABELS):
    return Path(where) / "e5_judge" / f"e5_{name}_{judge}_{part}.jsonl"


def records(name, judge, part, where=LABELS):
    path = records_path(name, judge, part, where)
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def answers(judge, part, name, prompt_sha, rubric_sha, where=LABELS):
    """{row: label} from the judge's answered records made with this prompt and rubric (the latest a row)."""
    out = {}
    for r in records(name, judge, part, where):
        if r.get("status") == "ok" and r.get("prompt_sha256") == prompt_sha and r.get("rubric_sha256") == rubric_sha:
            out[r["row"]] = r["label"]
    return out


def _chat():
    import client
    return client.chat


def run(judge, part, name, prompt, rubric, where=LABELS, freeze_path=FREEZE, chat=None, stop_file=None,
        passes=PASSES, now=utc_now):
    """Every row of the part not yet answered with this prompt and rubric; see the exit codes above."""
    if judge not in JUDGES or part not in PARTS:
        raise SystemExit(f"refused: judge {judge!r} or part {part!r} unknown")
    prompt_text, rubric_text = Path(prompt).read_text(), Path(rubric).read_text()
    p_sha, r_sha = sha_text(prompt_text), sha_text(rubric_text)
    rows, labels, _ = load(name, where)
    if part == "held-out":
        check_held_out(name, judge, p_sha, r_sha, rows, labels, freeze_path)
        other = {(r.get("prompt_sha256"), r.get("rubric_sha256")) for r in records(name, judge, part, where)}
        if other - {(p_sha, r_sha)}:
            raise SystemExit(f"refused: judge {judge} already has held-out records made with another prompt or "
                             "rubric; a second run on the held-out rows is not allowed")
    chat = chat or _chat()
    stop = Path(stop_file) if stop_file else None
    path = records_path(name, judge, part, where)
    path.parent.mkdir(parents=True, exist_ok=True)
    todo_rows = part_rows(rows, part)
    if part == "development":
        log = path.parent / "dev_log.tsv"
        new = not log.exists()
        with open(log, "a") as fh:
            if new:
                fh.write("utc\tsheet\tjudge\tprompt_sha256\trubric_sha256\trows\n")
            fh.write(f"{now()}\t{name}\t{judge}\t{p_sha}\t{r_sha}\t{len(todo_rows)}\n")
    model = JUDGES[judge]

    def left():
        done = answers(judge, part, name, p_sha, r_sha, where)
        return [r for r in todo_rows if r["row"] not in done]
    for _ in range(passes):
        todo = left()
        if not todo:
            return 0
        for row in todo:
            if stop and stop.exists():
                return 2
            reply = chat(model, messages(prompt_text, rubric_text, row), max_tokens=MAX_TOKENS,
                         temperature=TEMPERATURE, seed=SEED)
            error = reply.get("error")
            rec = {"row": row["row"], "judge": judge, "model_requested": model,
                   "served_model": reply.get("served_model"), "utc": now(), "prompt_sha256": p_sha,
                   "rubric_sha256": r_sha, "reply": reply.get("content"), "reasoning": reply.get("reasoning"),
                   "finish": reply.get("finish"), "error": error,
                   "label": None if error else parse(reply.get("content")), "status": "error" if error else "ok"}
            with open(path, "a") as fh:
                fh.write(json.dumps(rec) + "\n")
    return 0 if not left() else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run", help="one judge on one part's rows")
    p.add_argument("--judge", required=True, choices=sorted(JUDGES))
    p.add_argument("--part", required=True, choices=PARTS)
    p.add_argument("--prompt", required=True)
    p.add_argument("--rubric", required=True)
    p.add_argument("--stop-file")
    f = sub.add_parser("freeze", help="record the rubric's, both prompts' and the development labels' sha256")
    f.add_argument("--rubric", required=True)
    f.add_argument("--prompt-a", required=True)
    f.add_argument("--prompt-b", required=True)
    lk = sub.add_parser("lock", help="record Ritik's held-out labels' sha256")
    for s in (p, f, lk):
        s.add_argument("--sheet", default="f240")
    a = ap.parse_args(argv)
    sheet = a.sheet
    if a.cmd == "run":
        code = run(a.judge, a.part, sheet, a.prompt, a.rubric, stop_file=a.stop_file)
        done = answers(a.judge, a.part, sheet, sha_text(Path(a.prompt).read_text()),
                       sha_text(Path(a.rubric).read_text()))
        print(f"judge {a.judge}, {a.part}: {len(done)} rows answered, "
              f"{sum(v == NONE for v in done.values())} with no label read; exit {code}")
        return code
    if a.cmd == "freeze":
        for line in freeze(sheet, a.rubric, {"A": a.prompt_a, "B": a.prompt_b}):
            print("\t".join(line))
        return 0
    print("\t".join(lock(sheet)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
