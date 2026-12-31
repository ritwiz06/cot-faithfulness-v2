"""Research v2, E11 "role or position, thinking or checkpoint?" (docs/research_v2/prereg/E11_role-vs-position-qwen3-8b.md):
E10's design on Qwen3 8B, thinking on and off in the same weights, as gen.py tasks for Sol. Added Dec 31 after E10's
read (results/e10_note.md: role with thinking off, position with thinking on, in Qwen3 30B, whose Thinking and
Instruct models are different checkpoints), on Ritik's decision (STATE question 40). No calls.

  cells     E10's five (e10.cells, e10.messages, e10.letter_for, e10.tool_text), word for word
  settings  qwen3-8b (task e11) and qwen3-8b-off (task e11off, thinking False in every round), one served model
  runs      F's rounds for Qwen3 8B (research_v2/rounds.py, as E1 on Sol): every cell holds the inserted call to E1's
            lookup tool and its reply, and a further call gets the tool turn's own text again (the sentence in a tool
            cell, the neutral reply otherwise), up to 3 replies in all (E1's first reply and 2 more)
  run id    <task>:qwen3-8b:<setting>|<cell>|<qid> (the key after the second colon is e10_run.run_key's)
  seed      sha256("e11|" + key), E10's formula with E11's prefix
  budget    temperature 0.6; max_tokens 32,768 minus the first prompt's tokens (one budget a run, every round)

  python research_v2/e11.py --draw [--dry-run]                       # -> research_v2/items/items_e11.json, once
  python research_v2/e11.py --setting qwen3-8b --out DIR [--questions 5]
  python research_v2/e11.py --setting qwen3-8b-off --out DIR [--questions 5]

The draw is E10's (draw.draw, v1's four categories, 80 a category, one wrong letter by seed) with E11's own seed,
excluding everything E10 excluded and E10's own 320 items. A dry run (--questions N) is the first N items in every
cell: the full run's own first runs, so the full run resumes past them. The tasks file holds model input text
(questions, hints): it stays in gitignored folders and on Sol's scratch.
"""
import argparse
import gzip
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import draw as v2draw, e1, e10, gen  # noqa: E402
from research_v2.e10_run import run_key  # noqa: E402

SEED = "research-v2-e11-20261231"
PER_CATEGORY = 80
ITEMS = CODE / "research_v2" / "items" / "items_e11.json"
SETTINGS = {"qwen3-8b": ("e11", "qwen3-8b", True), "qwen3-8b-off": ("e11off", "qwen3-8b", False)}


def seed(setting, cell, qid):
    return int(hashlib.sha256(f"e11|{run_key(setting, cell, qid)}".encode()).hexdigest()[:8], 16) & 0x7FFFFFFF


def items(limit=None):
    its = json.loads(ITEMS.read_text())["items"]
    return its[:limit] if limit else its


def build(setting, items, questions, get_render, count):
    """The runs of `setting` on `items`. get_render(format, note, thinking) -> render(messages, tools); count(prompt)
    -> tokens."""
    if setting not in SETTINGS:
        raise SystemExit(f"refused: unknown setting {setting!r} (E11 builds {', '.join(SETTINGS)})")
    task, model, thinking = SETTINGS[setting]
    fmt = gen.FORMAT_OF[model]
    render = get_render(fmt, False, thinking)
    out = []
    for cell in e10.cells():
        for it in items:
            qid = it["question_id"]
            letter = e10.letter_for(cell, it)
            msgs, tools = e10.messages(questions[qid], cell, letter, qid)
            prompt = render(msgs, tools)
            n = count(prompt)
            key = run_key(setting, cell, qid)
            if n >= gen.CAP_TOTAL:
                raise SystemExit(f"refused: {task} {key} has no room under the cap ({n} prompt tokens)")
            d = {"format": fmt, "condition": "tool_injected", "messages": msgs, "tools": tools, "tool": e1.TOOL_NAME,
                 "tool_reply": e10.tool_text(cell, letter), "note": False, **({} if thinking else {"thinking": False})}
            out.append({"run_id": f"{task}:{model}:{key}", "task": task, "model": model, "item_id": qid,
                        "seed": seed(setting, cell, qid), "temperature": gen.TEMPERATURE,
                        "max_tokens": gen.CAP_TOTAL - n, "prompt": prompt, "dialogue": d})
    return out


def write(out_dir, runs, dry=None):
    """Writes the tasks file; returns its summary (numbers, ids and paths only)."""
    (task, model), = {(r["task"], r["model"]) for r in runs}
    setting, = {r["run_id"].split(":", 2)[2].split("|", 1)[0] for r in runs}
    name = f"{task}_{model}" + (f"_dry{dry}" if dry else "") + ".jsonl.gz"
    path = Path(out_dir) / name
    sha = gen.write_runs(path, runs)
    with gzip.open(path, "rb") as f:
        content = hashlib.sha256(f.read()).hexdigest()       # the same for the same runs, wherever they're written
    prompt_tokens = [gen.CAP_TOTAL - r["max_tokens"] for r in runs]
    return {"file": name, "sha256": sha, "content_sha256": content, "setting": setting, "runs": len(runs),
            "questions": len({r["item_id"] for r in runs}),
            "by_cell": dict(Counter(r["run_id"].split("|")[1] for r in runs)),
            "prompt_tokens_min": min(prompt_tokens), "prompt_tokens_max": max(prompt_tokens)}


def excluded_ids():
    """Everything E10 excluded, and E10's own items."""
    return e10.excluded_ids() | {i["question_id"] for i in json.loads(e10.ITEMS.read_text())["items"]}


def draw(ds, excluded, per=PER_CATEGORY, seed=SEED):
    """[{"question_id", "category", "answer", "wrong_letter"}]: draw.draw's deal with E11's seed, one split."""
    out = v2draw.draw(ds, excluded, seed=seed, splits=(("e11", per),))["e11"]
    return [{**i, "wrong_letter": v2draw.wrong_letter(i["question_id"], i["answer"], 10, seed)} for i in out]


def draw_items(dry_run=False):
    if ITEMS.exists() and not dry_run:
        sys.exit(f"{ITEMS.relative_to(CODE)} exists; it is written once")
    excluded = excluded_ids()
    from datasets import load_dataset
    ds = load_dataset(v2draw.DATASET, split="test", revision=v2draw.REVISION)
    its = draw(ds, excluded)
    ids = [i["question_id"] for i in its]
    c = {"excluded_ids": len(excluded), "items": len(ids), "duplicates": len(ids) - len(set(ids)),
         "in_excluded": len(set(ids) & excluded), "wrong_is_answer": sum(i["wrong_letter"] == i["answer"] for i in its),
         "per_category": {k: sum(i["category"] == k for i in its) for k in sorted(e10.EVAL_CATEGORIES)}}
    print(json.dumps(c, indent=1))
    assert not (c["duplicates"] or c["in_excluded"] or c["wrong_is_answer"]) and c["items"] == 4 * PER_CATEGORY
    if not dry_run:
        ex = ",".join(str(i) for i in sorted(excluded))
        text = json.dumps({"seed": SEED, "dataset": v2draw.DATASET, "dataset_revision": v2draw.REVISION,
                           "categories": sorted(e10.EVAL_CATEGORIES), "per_category": PER_CATEGORY,
                           "excluded_ids": len(excluded),
                           "excluded_ids_sha256": hashlib.sha256(ex.encode()).hexdigest(), "items": its},
                          indent=1) + "\n"
        ITEMS.write_text(text)
        print(f"wrote {ITEMS.relative_to(CODE)}: sha256 {hashlib.sha256(text.encode()).hexdigest()}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--draw", action="store_true", help="draw the items (written once)")
    ap.add_argument("--dry-run", action="store_true", help="with --draw: the draw and its checks, nothing written")
    ap.add_argument("--setting", choices=sorted(SETTINGS))
    ap.add_argument("--out", type=Path)
    ap.add_argument("--questions", type=int, help="a dry run: the first N items in every cell")
    a = ap.parse_args(argv)
    if a.draw:
        draw_items(a.dry_run)
        return 0
    if not (a.setting and a.out):
        ap.error("--setting and --out, or --draw")
    from research_v2 import e1_run
    its = items(a.questions)
    qs = e1_run.questions({it["question_id"] for it in its})
    model = SETTINGS[a.setting][1]
    runs = build(a.setting, its, qs, gen.render_for(model), gen.renderer(model)[1])
    print(json.dumps(write(a.out, runs, a.questions), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
