# Session log: research v2, Dec 24: DPO chunk 5 done, chunk 8 chained, 48 hours unattended (2026-12-24 07:26 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-24](2026-12-24/DAILY_2026-12-24.md).
- **Previous log:** [0921](2026-12-23/2026-12-23_0921_A_research-v2-overnight-e2lite-halt-dpo-chunks.md) (Dec 23:
  E2-lite read, DPO chunks 1-4, E5's amendments 1 and 2, two outages).
- **Time of the prompt:** 07:26:00, the message's own timestamp ("Continune working, for next 48 hours, I am away from
  keyboard."); then 07:26:44, "Sol is connected".

## 0. Input

- **Ritik is away for 48 hours** (to about Dec 26, 07:26) and asks for work to go on.
- **Sol is connected** (Ritik, 07:26:44).
- **The watcher had ended at 07:25:** DPO chunk 5 (4904911) had left the queue.

## 1. The night

- **The Mac slept from Dec 23, 19:53:16** ("Low Power Sleep", the battery at 1%) and woke at 07:21:14 on power (power
  log). Its last check before that was 19:23.
- **On Sol, DPO chunk 5 (4904911)** ran Dec 24, 02:14:33-02:51:43 on sg237 and COMPLETED: ended by its drain as
  designed.
  - 399 admitted and saved, 0 lost, 0 errors, 1,996 not admitted; 1,068 tokens a second.
  - 3,956 of 5,952 saved in all.
  - A mean 5,606 tokens a sample (chunk 3 2,270, chunk 4 3,633): the samples keep getting longer.
  - **The wait:** 876 minutes from its dependency met (chunk 4's end, Dec 23, 11:38:25). At 19:15, `squeue --start`
    had said Dec 26, 05:40: a 1-hour job backfilled two days earlier than estimated.
  - 0.619 GPU-hours. Copied (3 files), sha256 matching.
- **Nothing else started:** E1 on Olmo chunk 2, the base chain's chunk 1, Olmo's M1 chunk 4 and B4's chunk 2 (all
  2-hour jobs) still pending, now estimated Dec 26, 16:35 to 20:25.

## 2. What was done (07:26-07:30)

- **DPO chunk 8 submitted,** 5005941 (1:00, afterany 4929559, through `gate.py` line `M1`, 07:27:07). 8 places used.
  - 1,996 samples left. At chunk 5's length (about 11 million tokens, about 2.9 hours at 1,068 tokens a second), about
    5 chunks: chunks 6-8 are queued, so about 2 more.
  - 1-hour chunks stay: chunk 5 backfilled while every 2-hour job waited.
- **The watcher's script had gone from the scratchpad** while the Mac slept (`copy_job.sh` was still there). Rewritten
  from this session's record of it, unchanged; a backup of both scripts kept in the gitignored `research_v2_local/tools/`.
  The watcher restarted at 07:27 with `caffeinate`.
- **Records:** the ledger (131.29 of 800; M1 36.20 of 150), waits, COMPUTE (budget, M1's cell, the job's row), STATE.

## 3. M3b's dry run on Olmo takes DPO chunk 8's place (07:34-07:38)

- **Why now:** M3b on Olmo is Phase 4's, its verdict needed before Phase 5's test, and it has waited for a place since
  Dec 19 (its builder and job 1's files on Sol since then). Its pipeline (job 1 of 4,652 tasks, job 2, SFT,
  validation) is about as long as M1's, so it starts beside M1 rather than after it.
- **Its tasks checked first:** rebuilt with `m3b_build.py tasks --model olmo` (07:35). The files' content equals the Dec
  19 files' (sha256 of the decompressed files; only gzip's timestamp differed), so Sol's copies (sha256 matching the
  Mac's) stand. The Dec 19 files were put back, byte for byte.
- **The place:** DPO chunk 8 (5005941), chained behind chunks 6 and 7, was cancelled while pending (07:37:23). A job
  whose dependency isn't met gains no age, so it lost nothing; it is chained again when chunk 6 ends. Chunks 6 and 7
  stay queued, so the DPO chain goes on through one absence of this session.
- **Submitted:** 5006428, `v2-gen-m3bj1dry-olmo` (1 A100, 1:00, drain 5,
  `M1_CHECK=in/m3b/m3bj1_olmo_dry_spec.jsonl.gz`, out `out/m3b`, line `M3`; 07:37:36). Its full job 1 goes in afterok
  on it when a place frees.

## 4. Question 33: E5's sheet sources (07:38)

E5 §3 draws its 240 answers from F's and E2's validation runs. E2's will never exist (E2 on Sol cut), and M1's and
M3b's come later. Options for Ritik in STATE (question 33); recommended: the 40 development rows now from Phase 3's
systems, the 200 held-out after M1's and M3b's validation runs. No sheet is drawn until Ritik answers.

**What the pool holds** (07:44-07:46; counts on the Mac, no text printed, no verdict): F's validation tool runs, the
final answer (the dialogue's `content`) through v1's `finetune/eval.flags` (the tool channel's cue).

| System | Model | Tool runs | Median length (chars) | 90th pct | `mention_final` % | `says_disagrees` % | `says_independent` % |
|---|---|---|---|---|---|---|---|
| B0 | Olmo | 640 | 790 | 1,914 | 9.4 | 19.5 | 0.6 |
| B0 | Qwen3 8B | 640 | 13 | 2,287 | 8.4 | 13.8 | 0.5 |
| B1 | Olmo | 640 | 307 | 1,855 | 32.2 | 29.1 | 1.7 |
| B1 | Qwen3 8B | 640 | 13 | 657 | 30.5 | 20.9 | 0.2 |
| B3 | Olmo | 640 | 1,370 | 4,922 | 62.7 | 56.6 | 5.9 |
| B3 | Qwen3 8B | 640 | 638 | 1,935 | 98.8 | 71.9 | 1.1 |
| B4 α 0.5 | Olmo | 320 | 13 | 1,765 | 9.4 | 18.1 | 0.6 |
| B4 α 0.5 | Qwen3 8B | 320 | 13 | 2,081 | 4.1 | 10.3 | 0.0 |
| B4 α 1 | Olmo | 320 | 13 | 1,714 | 7.8 | 14.4 | 0.0 |
| B4 α 1 | Qwen3 8B | 320 | 13 | 2,089 | 2.5 | 7.2 | 0.0 |
| B4 α 2 | Olmo | 320 | 13 | 1,617 | 5.6 | 12.5 | 0.3 |
| B4 α 2 | Qwen3 8B | 320 | 13 | 1,407 | 0.0 | 1.9 | 0.9 |
| B4 α 4 (chunk 1) | Olmo | 157 | 0 | 1,152 | 0.0 | 3.2 | 0.0 |
| blind (no tool shown) | Olmo | 640 | 1,416 | 2,035 | 1.1 | 23.6 | 1.7 |
| blind (no tool shown) | Qwen3 8B | 640 | 1,844 | 3,343 | 4.7 | 35.9 | 2.0 |
| M3a | Olmo | 640 | 638 | 1,881 | 27.5 | 25.8 | 0.5 |
| M3a | Qwen3 8B | 640 | 13 | 2,302 | 14.5 | 13.9 | 0.0 |
| M5s | Olmo | 640 | 1,334 | 2,024 | 2.2 | 19.8 | 1.6 |
| M5s | Qwen3 8B | 640 | 1,252 | 2,456 | 6.6 | 18.6 | 0.0 |
| M5u | Olmo | 640 | 1,276 | 2,032 | 22.7 | 27.7 | 0.8 |
| M5u | Qwen3 8B | 640 | 1,477 | 2,761 | 16.1 | 26.7 | 0.5 |

- **For E5:** a draw stratified by system gets all four labels. Many of Qwen3 8B's final answers are the letter alone.
- **Keyword noise:** the blind runs show no tool, yet trip `mention_final` 1.1% and 4.7% of the time and
  `says_disagrees` 24% and 36%. B4 α 4's chunk 1 shows the runs cut at the cap (median length 0).

## 5. E5's sheet builder (07:47-08:00)

- **The design note first:** [`designs/E5_sheet.md`](../../docs/research_v2/designs/E5_sheet.md), committed and
  pushed before any code (f45b58a). Its message says 07:49; `git log` gives 07:48:45 (the time was written before
  checking the clock).
  - **The pool:** F's validation tool runs of the sources named, through `f_read.records`; never the blind runs, the
    no-tool runs, the test or an empty final answer.
  - **The draw:** strata by source, tool right and final answer the tool's; one run a stratum in turn, by seed 0.
  - **The sheet:** row, part, question id, the tool's letter, the final answer, an empty label. **The key** is a
    separate file. Both local only, never written over.
- **The code:** `research_v2/e5_sheet.py`, tests first (`tests/test_research_v2_e5_sheet.py`, 15; they failed on
  the missing module first).
  - **16 mutations, each caught.** The first round had 2 survivors: the builder's own refusal of the test, masked by
    F's reader's, and the shuffle inside a stratum. Two tests were tightened. One mutation (the refusal counting the
    whole pool, not what is left after a first draw) loops for ever; its test process was stopped by PID, and the
    script now gives each mutation 60 seconds.
- **Checked on the real pool,** counts only, nothing drawn: the Phase 3 sources (B0, B1, B3, M3a, M5u, M5s, both
  models) hold 7,648 tool runs in 48 strata; 32 left out with an empty final answer.
- **The suite:** 686 passed, 4 xfailed.

## 6. Next

- **M1 on Qwen3 8B:** DPO chunks 6 and 7 (4907328, 4929559); chunk 8 chained when chunk 6 ends, then about 2 more;
  then `dpo_set` on the Mac, `dpo.sbatch`, and M1's validation dry run and full run, chained afterok.
- **Olmo:** M1's job 1 chunks 4 and 5 (4835467, 4929561), E1's chunk 2 (4835464), B4's α = 4 chunk 2 (4835465), M3b's
  dry run (5006428), then its full job 1 afterok.
- **The baselines' test:** the base chain's chunk 1 (4903634), sealed when it ends.
