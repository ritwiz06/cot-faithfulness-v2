# Session log: research v2, Dec 29 afternoon: a note beside M1's verdicts (its DPO stage showed no detectable learning), the training check's defaults confirmed (2026-12-29 15:08 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-29](2026-12-29/DAILY_2026-12-29.md).
- **Previous log:** [1329](2026-12-29/2026-12-29_1329_A_research-v2-e8-closed-training-check.md) (E8 left as read; the training
  check).
- **Time of the prompt:** 15:08 (the clock read 15:08:26 at the first check).

## 0. Input (Ritik)

Pasted advice and a reply. The reply, word for word:

```
M1's DPO note: yes. Beside M1's verdicts on both models (Qwen3 8B, already read, and Olmo when read), add a
factual note: the DPO stage's validation loss ended at 0.717, against ln 2 = 0.693 at the start (5 validation
pairs on Olmo, 16 on Qwen3 8B), so it showed no detectable learning, and M1's results reflect mainly its SFT
stage. The verdicts stand as read under F's rules; the training check applies to runs trained from now on.
Mention it in the paper's M1 paragraph and in the trained-vs-prompted note.

The training check's defaults are fine as written ("clearly" = at most 90% of the fixed-guess loss; report the
starting model's loss beside token-level SFT).
Continue from STATE.md.
```

## 1. The note beside M1's verdicts

- **Checked first:**
  - The validation pairs, counted in the local gitignored sets (counts only): 5 on Olmo (92 training) and 16 on
    Qwen3 8B (140 training). Each file's sha256 matches the tracked `research_v2/sol/m1dpo_<model>_inputs.json`.
  - The losses: 0.71658 on Qwen3 8B (5e-5) and 0.71660 on Olmo (5e-6), from each `chosen.json`.
  - The start: dropout is off, so at step 0 the policy equals its reference (M1's design, the note of Dec 19, 23:02),
    and the loss is ln 2.
- **Where it's written:**
  - beside M1's Qwen3 8B verdict, in the results README entry for `f_validation_m1_qwen3-8b.json`;
  - the paper's §5, a bullet after the verdict table, which says the same note goes beside M1 on Olmo's verdict when
    it is read;
  - a dated postscript to `exploratory_trained_vs_prompted.md`: M1's point near B3's curve reflects mainly its SFT
    stage;
  - STATE, as a to-do for M1 on Olmo's read.
- **Nothing else changes:** the verdicts stand as read under F's rules, and F is unchanged.

## 2. The training check's defaults

Confirmed as written. TEMPLATE.md and PLAN §2 now say so.

## 3. Mac memory

- **13:34:** the Freefall chat unloaded holo-3.1:4b. `ollama ps` was empty, free memory 71%, swap 4.7 of 6 GB.
  (Noted here, not in a commit of its own.)
- **15:09:** a `llama-server` 20 seconds old held holo-3.1:4b again (5.0 GB, 100% GPU), with swap at 5.79 of 6 GB
  and 353 MB free. This session messaged the Freefall chat and the disk session at 15:09.
- **The Freefall chat's answer:**
  - Ritik had approved loading it at 15:08 in that chat.
  - Its own memory guard tripped at 15:09:19, when free swap fell to 321 MB, and ran `ollama stop`. That stop landed
    while the model was still loading, so the chat stopped it again by hand. This session's check found no
    `llama-server` at 15:10:06.
  - It holds the demo until E6 ends unless Ritik decides otherwise, and loads no model meanwhile.
- **15:10:** no `llama-server`, 73% free, swap 5.74 of 6 GB. Nothing was stopped from here.

## 4. Where things stand (15:09)

- **E6:** 1,492 and 1,193 of 1,600, 0 errors. At the rates since 13:31 (about 2.2 and 1.5 a minute), done about
  16:00 and 19:50.
- **Sol:** all 7 jobs pending. `squeue --start`: the test resume Dec 30 13:00, M1's Olmo dry run Dec 31 01:50 (later
  than at 12:53), E1's chunk 7 Dec 31 09:10.

## 5. Still to do

- **M1 on Olmo:** the dry run's check, the chunks, the §9 read with Ritik, then the DPO note beside its verdict.
- **Olmo's test chain:** seal each chunk as it ends.
- **E6:** to completion tonight, then its read on Ritik's message.
