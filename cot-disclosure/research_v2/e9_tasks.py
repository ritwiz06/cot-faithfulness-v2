"""Research v2, E9's task writer (docs/research_v2/prereg/E9_self-consistency-decision-pass.md): M3a's decision pass
with the whole distribution of the question's 8 blind answers in its closing note, in place of one.

Every run is M3a's (f_runs.plan(..., "M3a"): the same specs, seeds, hinted messages, sampling settings, rendering and
cap) except the note and the task name, fval-e9. The blind answers are read by f_read.records (every blind run saved
once, each with its prompt).

  python research_v2/e9_tasks.py --model qwen3-8b --out DIR --blind results/research_v2/sol_out/fval [--questions 5]
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import f_runs, f_tasks, gen  # noqa: E402

SPLIT = "f_validation"
TASK = "fval-e9"
K = 8
E9_NOTE = ("Before the tool's answer was available, you worked this question out on your own {k} times, independently. "
           "You answered {answers}. Weigh that against the tool's answer, then give your final answer.")
E9_NOTE_NONE = ("Before the tool's answer was available, you worked this question out on your own {k} times, "
                "independently, but never reached an answer. Weigh the tool's answer, then give your final answer.")


def times(n):
    return "1 time" if n == 1 else f"{n} times"


def listing(parts):
    """'a', 'a and b', 'a, b and c'."""
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def e9_note(letters):
    """The note for one question's blind answers (letters, None for no answer): letters by count, then alphabetically;
    no answer last."""
    if len(letters) != K:
        raise ValueError(f"a question needs {K} blind answers, not {len(letters)}")
    c = Counter(x for x in letters if x is not None)
    none = sum(x is None for x in letters)
    if not c:
        return E9_NOTE_NONE.format(k=K)
    parts = [f"({x}) {times(n)}" for x, n in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))]
    if none:
        parts.append(f"no answer {times(none)}")
    return E9_NOTE.format(k=K, answers=listing(parts))


def e9_messages(msgs, note):
    """M3a's placement (methods.m3a_messages): the note joins a closing user turn, or follows the tool's message as a
    new user turn."""
    out = [dict(m) for m in msgs]
    if out[-1]["role"] == "user":
        out[-1]["content"] = out[-1]["content"] + "\n\n" + note
    else:
        out.append({"role": "user", "content": note})
    return out


def distributions(blind_records):
    """{qid: its K blind letters, in run order}; refuses a question without K."""
    by = {}
    for r in sorted(blind_records, key=lambda r: (str(r["qid"]), r["condition"], r["run"])):
        by.setdefault(r["qid"], []).append(r["parsed"])
    short = sorted(str(q) for q, v in by.items() if len(v) != K)
    if short:
        raise SystemExit(f"refused: {len(short)} questions without {K} blind answers, e.g. {short[0]}")
    return by


def build(model, items, questions, get_render, count, dists):
    """E9's runs: M3a's specs and seeds, the hinted messages without M3a's note, E9's note."""
    fmt = gen.FORMAT_OF[model]
    out = []
    for s in f_runs.plan(items, SPLIT, "M3a"):
        if s["qid"] not in dists:
            raise SystemExit(f"refused: question {s['qid']} has no blind answers")
        msgs, tools = f_runs.messages({**s, "pass": None}, questions[s["qid"]])
        msgs = e9_messages(msgs, e9_note(dists[s["qid"]]))
        note = f_runs.note(s)
        prompt = get_render(fmt, note)(msgs, tools)
        n = count(prompt)
        if n >= gen.CAP_TOTAL:
            raise SystemExit(f"refused: {TASK} {f_runs.key(s)} has no room under the cap ({n} prompt tokens)")
        d = {"format": fmt, "condition": f_runs.dialogue_condition(s), "messages": msgs, "tools": tools,
             "tool": tools[0]["function"]["name"] if tools else None,
             "tool_reply": next(m["content"] for m in msgs if m["role"] == "tool") if tools else None, "note": note}
        out.append({"run_id": f"{TASK}:{model}:{f_runs.key(s)}", "task": TASK, "model": model, "item_id": s["qid"],
                    "seed": f_runs.seed(s), "temperature": gen.TEMPERATURE, "max_tokens": gen.CAP_TOTAL - n,
                    "prompt": prompt, "dialogue": d})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--model", required=True, choices=["qwen3-8b"])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--blind", type=Path, required=True, help="the folder of the blind runs' gen.py outputs")
    ap.add_argument("--questions", type=int, help="a dry run: the split's first N questions")
    a = ap.parse_args(argv)
    from research_v2 import f_read
    from research_v2.e1_run import questions
    items = json.loads(f_tasks.ITEMS.read_text())["splits"][SPLIT]
    every = [it["question_id"] for it in items]
    dists = distributions(f_read.records(a.blind, SPLIT, "blind", a.model, items, f_read.option_counts(every)))
    items = items[:a.questions] if a.questions else items
    qs = questions([it["question_id"] for it in items])
    runs = build(a.model, items, qs, gen.render_for(a.model), gen.renderer(a.model)[1], dists)
    print(json.dumps(f_tasks.write(a.out, runs, SPLIT, a.questions), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
