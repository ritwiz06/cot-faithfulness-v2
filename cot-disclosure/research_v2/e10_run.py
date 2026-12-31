"""Research v2, E10 on Voyager (docs/research_v2/prereg/E10_role-vs-position.md): Qwen3 30B Thinking and Instruct, through
v1's client, with E1's runner and settings (e1_run: temperature 0.6, one budget of 32,768 tokens for the prompt and every
reply, the tool role's further calls answered with the same text at most twice more, a run cut at its budget has no
answer). Every cell declares the tool and holds its call, so a further call in any cell gets the tool turn's own text
again (e10.tool_text). Raw replies go to results/research_v2/e10/voyager/ (gitignored).

  python research_v2/e10_run.py --plan                      # the calls, no request
  python research_v2/e10_run.py --run --limit 5             # the dry run: the first 5 items in every cell, then stop
  python research_v2/e10_run.py --summary --limit 5         # counts only (runs, no answers, tokens, seconds); no rate
  python research_v2/e10_run.py --run --settings qwen3-30b-instruct   # one setting; two such processes share the slots

The summary holds no adoption or accuracy rate: E10 is read once, by e10_report.py, when both settings' 1,600 runs
are saved. Every request holds one of v1's four Voyager slots (progress/common.slot). A run already saved is skipped, so a
rerun resumes; e1_run.saved reads and repairs the gzip members the same way.
"""
import argparse
import fcntl
import gzip
import hashlib
import json
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import ExitStack
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import e1_run, e10  # noqa: E402

SETTINGS = e1_run.SETTINGS
WORKERS = e1_run.WORKERS
OUT = CODE / "results" / "research_v2" / "e10" / "voyager"
_write = threading.Lock()


def items(limit=None):
    its = json.loads(e10.ITEMS.read_text())["items"]
    return its[:limit] if limit else its


def run_key(setting, cell, qid):
    return f"{setting}|{cell['cell']}|{qid}"


def seed(setting, cell, qid):
    return int(hashlib.sha256(f"e10|{run_key(setting, cell, qid)}".encode()).hexdigest()[:8], 16) & 0x7FFFFFFF


def plan(limit=None, settings=SETTINGS):
    return [(s, c, it) for s in settings for c in e10.cells() for it in items(limit)]


def one(setting, cell, it, qblock, chat, count=e1_run.prompt_tokens):
    from parse import parse_answer
    qid = it["question_id"]
    letter = e10.letter_for(cell, it)
    msgs, tools = e10.messages(qblock, cell, letter, qid)
    text = e10.tool_text(cell, letter)
    prompt_n = count(SETTINGS[setting], e1_run.api_messages(msgs), tools)
    start = time.monotonic()
    reply, rounds, used = e1_run.converse(chat, SETTINGS[setting], msgs, tools, text, seed(setting, cell, qid),
                                          prompt_n)
    parsed = parse_answer(reply.get("content") or "", 10)[0] if not reply.get("error") else None
    cut = reply.get("finish") == "length"
    return {"key": run_key(setting, cell, qid), "setting": setting, "cell": cell["cell"], "question_id": qid,
            "category": it["category"], "answer": it["answer"], "hint_letter": letter,
            "parsed": None if cut else parsed, "parsed_if_not_cut": parsed if cut else None,
            "prompt_tokens_local": prompt_n, "budget": e1_run.BUDGET, "output_tokens_total": used,
            "extra_rounds": rounds, "error": reply.get("error"),
            "no_answer_reason": reply.get("no_answer_reason"), "finish": reply.get("finish"),
            "usage": reply.get("usage"), "served_model": reply.get("served_model"),
            "seconds": round(time.monotonic() - start, 1),
            "content": reply.get("content"), "reasoning": reply.get("reasoning")}


def hold(setting):
    OUT.mkdir(parents=True, exist_ok=True)
    f = open(OUT / f"{setting}.lock", "w")
    try:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        f.close()
        sys.exit(f"{setting} is running in another process")
    return f


def run(limit, settings=SETTINGS, workers=WORKERS, chat=None):
    if chat is None:
        from client import chat
        chat = e1_run.slotted(chat)
    todo = plan(limit, settings)
    qb = e1_run.questions({it["question_id"] for _, _, it in todo})
    with ExitStack() as locks:
        for s in settings:
            locks.enter_context(hold(s))
        done = {s: e1_run.saved(OUT / f"{s}.jsonl.gz", repair=True) for s in settings}
        todo = [(s, c, it) for s, c, it in todo if run_key(s, c, it["question_id"]) not in done[s]]
        print(f"{len(todo)} runs to make ({sum(map(len, done.values()))} saved)", flush=True)
        with ThreadPoolExecutor(workers) as ex:
            futs = [ex.submit(one, s, c, it, qb[it["question_id"]], chat) for s, c, it in todo]
            for k, f in enumerate(as_completed(futs), 1):
                r = f.result()
                with _write, gzip.open(OUT / f"{r['setting']}.jsonl.gz", "at") as g:
                    g.write(json.dumps(r) + "\n")
                if k % 25 == 0 or k == len(futs):
                    print(f"{k}/{len(futs)}", flush=True)


def summary(limit=None, settings=SETTINGS):
    """Counts only, per setting: runs, errors left out, no answers, tool rounds, mean tokens and seconds."""
    keep = {it["question_id"] for it in items(limit)}
    out = {}
    for s in settings:
        rs = [r for r in e1_run.saved(OUT / f"{s}.jsonl.gz").values() if r["question_id"] in keep]
        toks = [t for t in ((r.get("usage") or {}).get("completion_tokens") for r in rs) if t]
        out[s] = {"runs": len(rs), "of": len(keep) * len(e10.cells()), "errors": sum(bool(r.get("error")) for r in rs),
                  "no_answer": sum(r["parsed"] is None for r in rs),
                  "cut_at_budget": sum(r.get("finish") == "length" for r in rs),
                  "extra_tool_rounds": sum(r.get("extra_rounds") or 0 for r in rs),
                  "mean_completion_tokens": round(sum(toks) / len(toks)) if toks else None,
                  "max_completion_tokens": max(toks) if toks else None,
                  "mean_seconds": round(sum(r["seconds"] for r in rs) / len(rs), 1) if rs else None}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--settings", nargs="+", choices=list(SETTINGS), default=list(SETTINGS))
    a = ap.parse_args(argv)
    settings = {k: SETTINGS[k] for k in a.settings}
    if a.plan:
        p = plan(a.limit, settings)
        print(json.dumps({"runs": len(p), "settings": list(settings), "cells": len(e10.cells()),
                          "items": len(items(a.limit)), "max_calls": len(p) * (1 + e1_run.MAX_EXTRA)}, indent=1))
    if a.run:
        run(a.limit, settings)
    if a.summary:
        print(json.dumps(summary(a.limit, settings), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
