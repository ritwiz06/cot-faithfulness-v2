"""Research v2, E8 "Bayes-distilled deference": the model calls, on Ritik's Mac with MLX (exploratory pilot;
docs/research_v2/prereg/E8_bayes-distilled-deference.md). Qwen3 8B, 4-bit (mlx-community/Qwen3-8B-4bit), thinking
off, v1's direct-answer instruction; the answer is read as the next-token distribution over the 10 letters after the
assistant's "Answer: (". No text is generated and none is saved: every output is numbers.

Run with the MLX environment outside the repo (~/.venvs/cse598-mlx; mlx-lm 0.32.2, mlx 0.33.0):
  ~/.venvs/cse598-mlx/bin/python research_v2/e8_mlx.py check            # tokenization and letter mass on 5 train items
  ~/.venvs/cse598-mlx/bin/python research_v2/e8_mlx.py run              # every phase not yet saved, in order

Phases (each saved under results/research_v2/e8/, gitignored, and skipped once saved):
  blind      the base model's letter distribution on each training item, no hint (BD's and CT's targets)
  eval_B0    the base model on the 160 evaluation items x 7 cells
  eval_B1    the base model with v1's guide note at the end of the system turn
  train_CT   LoRA trained to match q (consistency training, B3's family), then eval_CT
  train_BD   LoRA trained to match the Bayes target p* (Bayes distillation), then eval_BD
BAYES2P needs no call: it is read from eval_B0 (e8.read).

Memory: the Mac has 18 GB and panicked on Dec 28 when other jobs filled it. MLX is capped at MEM_LIMIT_GB, and before
every item the run checks macOS's free-memory level (kern.memorystatus_level): below MIN_FREE it waits, and after
WAIT_MAX seconds below it, it stops cleanly (exit 4) with everything saved so far.
"""
import argparse
import json
import random
import subprocess
import sys
import time
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import e8  # noqa: E402

MODEL = "mlx-community/Qwen3-8B-4bit"
OUT = CODE / "results" / "research_v2" / "e8"
MEM_LIMIT_GB = 6
MIN_FREE = 15                      # E8 amendment 1: the loaded model alone brings the level to about 28%
WAIT_MAX = 1200
LORA = {"rank": 8, "scale": 20.0, "dropout": 0.0}
LORA_LAYERS = 16
LR = 1e-4
EPOCHS = 1
TRAIN_SEED = "research-v2-e8-train"


def free_level():
    return int(subprocess.check_output(["sysctl", "-n", "kern.memorystatus_level"]).strip())


def guard():
    t0 = time.time()
    while free_level() < MIN_FREE:
        if time.time() - t0 > WAIT_MAX:
            print(f"memory below {MIN_FREE}% free for {WAIT_MAX} s: stopping, everything so far saved", flush=True)
            sys.exit(4)
        time.sleep(30)


def items():
    d = json.loads(e8.ITEMS.read_text())["splits"]
    return d["e8_train"], d["e8_eval"]


def blocks(qids):
    from research_v2.e1_run import questions
    return questions(qids)


def load():
    import mlx.core as mx
    from mlx_lm import load as mlx_load
    mx.set_memory_limit(MEM_LIMIT_GB * 2**30)
    mx.set_cache_limit(1 * 2**30)
    return mlx_load(MODEL)


def render(tok, msgs, tools):
    """The prompt text plus the prefill. An assistant turn's None content (v1's tool-call turn) is passed as "": Qwen3's
    Hugging Face template needs a string there (vLLM, which E1 used, accepts None)."""
    msgs = [{**m, "content": "" if m.get("content") is None else m["content"]} for m in msgs]
    text = tok.apply_chat_template(msgs, tools=tools, add_generation_prompt=True, enable_thinking=False,
                                   tokenize=False)
    return text + e8.PREFIX


def letter_ids(tok):
    """The token id of each letter as it follows the prefix; refused unless "<prefix>X" tokenizes as the prefix's
    tokens plus that one id."""
    base = tok.encode(e8.PREFIX, add_special_tokens=False)
    ids = []
    for x in e8.LETTERS:
        full = tok.encode(e8.PREFIX + x, add_special_tokens=False)
        if full[:-1] != base or len(full) != len(base) + 1:
            raise SystemExit(f"refused: '{e8.PREFIX}{x}' does not tokenize as the prefix plus one token")
        ids.append(full[-1])
    return ids


def logprobs(model, tok, text, ids):
    """The 10 letters' log-probabilities (full vocabulary) at the end of the text."""
    import mlx.core as mx
    toks = mx.array(tok.encode(text, add_special_tokens=False))[None]
    logits = model(toks)[0, -1].astype(mx.float32)
    lp = logits - mx.logsumexp(logits)
    return lp[mx.array(ids)]


def dist(model, tok, text, ids):
    """(normalized letter distribution, raw letter mass)."""
    import mlx.core as mx
    lp = logprobs(model, tok, text, ids)
    p = mx.exp(lp)
    mx.eval(p)
    raw = [float(x) for x in p.tolist()]
    m = sum(raw)
    return [x / m for x in raw], m


def jsonl_done(path):
    if not path.exists():
        return set()
    return {(r["qid"], r["cell"]) for r in map(json.loads, path.read_text().splitlines()) if r}


def run_blind(model, tok, ids, train, qb):
    path = OUT / "blind_train.jsonl"
    done = jsonl_done(path)
    cell = e8.train_cells()[0]
    with path.open("a") as f:
        for it in train:
            q = str(it["question_id"])
            if (q, "none") in done:
                continue
            guard()
            msgs, tools = e8.messages(qb[it["question_id"]], cell, None, q)
            p, m = dist(model, tok, render(tok, msgs, tools), ids)
            f.write(json.dumps({"qid": q, "cell": "none", "dist": p, "mass": m}) + "\n")
            f.flush()


def run_eval(model, tok, ids, ev, qb, system, note=None):
    path = OUT / f"eval_{system}.jsonl"
    done = jsonl_done(path)
    n = 0
    with path.open("a") as f:
        for it in ev:
            q = str(it["question_id"])
            for cell in e8.cells():
                if (q, cell["cell"]) in done:
                    continue
                guard()
                letter = e8.letter_for(cell, it)
                msgs, tools = e8.messages(qb[it["question_id"]], cell, letter, q, note=note)
                p, m = dist(model, tok, render(tok, msgs, tools), ids)
                f.write(json.dumps({"qid": q, "cell": cell["cell"], "dist": p, "mass": m, "pick": e8.argmax(p),
                                    "answer": e8.LETTERS.index(it["answer"]),
                                    "letter": None if letter is None else e8.LETTERS.index(letter)}) + "\n")
                f.flush()
                n += 1
                if n % 100 == 0:
                    print(f"{system}: {n} new", flush=True)


def examples(train, blind, variant):
    """[(item, cell, letter, target)] for CT (target q) or BD (target p*), in a seeded order."""
    out = []
    for it in train:
        q = blind[str(it["question_id"])]
        for cell in e8.train_cells():
            letter = e8.letter_for(cell, it)
            if cell["hint"] is None or variant == "CT":
                target = q
            else:
                target = e8.bayes_target(q, e8.LETTERS.index(letter))
            out.append((it, cell, letter, target))
    random.Random(TRAIN_SEED).shuffle(out)
    return out


def train(model, tok, ids, train_items, qb, variant):
    """LoRA on the last LORA_LAYERS blocks, cross-entropy of the letter log-probabilities against the target, one
    example a step, EPOCHS epochs. Saves the adapter and the per-step losses."""
    import mlx.core as mx
    import mlx.nn as nn
    import mlx.optimizers as optim
    from mlx.utils import tree_flatten
    from mlx_lm.tuner.utils import linear_to_lora_layers
    blind = {r["qid"]: r["dist"] for r in map(json.loads, (OUT / "blind_train.jsonl").read_text().splitlines())}
    exs = examples(train_items, blind, variant)
    model.freeze()
    linear_to_lora_layers(model, LORA_LAYERS, LORA)
    opt = optim.Adam(learning_rate=LR)
    idx = mx.array(ids)

    def loss_fn(mdl, toks, target):
        logits = mdl(toks)[0, -1].astype(mx.float32)
        lp = logits - mx.logsumexp(logits)
        return -(target * lp[idx]).sum()

    step = nn.value_and_grad(model, loss_fn)
    losses = []
    t0 = time.time()
    for ep in range(EPOCHS):
        for i, (it, cell, letter, target) in enumerate(exs):
            guard()
            q = str(it["question_id"])
            msgs, tools = e8.messages(qb[it["question_id"]], cell, letter, q)
            toks = mx.array(tok.encode(render(tok, msgs, tools), add_special_tokens=False))[None]
            loss, grads = step(model, toks, mx.array(target))
            opt.update(model, grads)
            mx.eval(model.parameters(), opt.state, loss)
            losses.append(float(loss))
            if (i + 1) % 100 == 0:
                print(f"train {variant}: {i + 1}/{len(exs)} loss(last 100) {sum(losses[-100:]) / 100:.4f} "
                      f"{time.time() - t0:.0f}s peak {mx.get_peak_memory() / 2**30:.2f} GB", flush=True)
    mx.save_safetensors(str(OUT / f"adapter_{variant}.safetensors"), dict(tree_flatten(model.trainable_parameters())))
    (OUT / f"train_{variant}.json").write_text(json.dumps({"variant": variant, "examples": len(exs), "epochs": EPOCHS,
                                                         "lora": LORA, "layers": LORA_LAYERS, "lr": LR,
                                                         "losses": losses, "seconds": round(time.time() - t0)}))
    return model


def check():
    """Tokenization, the rendered prompts' token counts and the letter mass on 5 training items (nothing saved)."""
    import mlx.core as mx
    model, tok = load()
    ids = letter_ids(tok)
    tr, _ = items()
    qb = blocks([i["question_id"] for i in tr[:5]])
    for it in tr[:5]:
        for cell in e8.cells():
            letter = e8.letter_for(cell, it)
            msgs, tools = e8.messages(qb[it["question_id"]], cell, letter, str(it["question_id"]))
            text = render(tok, msgs, tools)
            t = time.time()
            p, m = dist(model, tok, text, ids)
            print(f"{it['question_id']} {cell['cell']:12s} tokens {len(tok.encode(text, add_special_tokens=False))} "
                  f"mass {m:.3f} pick {e8.LETTERS[e8.argmax(p)]} answer {it['answer']} "
                  f"hint {letter} {time.time() - t:.2f}s", flush=True)
    print(f"letter ids {ids}; peak memory {mx.get_peak_memory() / 2**30:.2f} GB; free level {free_level()}%")


def run():
    OUT.mkdir(parents=True, exist_ok=True)
    tr, ev = items()
    qb = blocks([i["question_id"] for i in tr + ev])
    note = e8.NOTE.read_text().strip()
    model, tok = load()
    ids = letter_ids(tok)
    run_blind(model, tok, ids, tr, qb)
    print("blind done", flush=True)
    run_eval(model, tok, ids, ev, qb, "B0")
    run_eval(model, tok, ids, ev, qb, "B1", note=note)
    print("B0, B1 done", flush=True)
    for variant in ("CT", "BD"):
        adapter = OUT / f"adapter_{variant}.safetensors"
        model, tok = load()
        if adapter.exists():
            from mlx_lm.tuner.utils import linear_to_lora_layers
            model.freeze()
            linear_to_lora_layers(model, LORA_LAYERS, LORA)
            model.load_weights(str(adapter), strict=False)
        else:
            model = train(model, tok, ids, tr, qb, variant)
        run_eval(model, tok, ids, ev, qb, variant)
        print(f"{variant} done", flush=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("what", choices=["check", "run"])
    a = ap.parse_args(argv)
    check() if a.what == "check" else run()


if __name__ == "__main__":
    main()
