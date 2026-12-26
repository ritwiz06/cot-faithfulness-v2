# Session log: research v2, Dec 24: DPO chunk 5 done, chunk 8 chained, 48 hours unattended (2026-12-24 07:26 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-24](DAILY_2026-12-24.md).
- **Previous log:** [0921](../2026-12-23/2026-12-23_0921_A_research-v2-overnight-e2lite-halt-dpo-chunks.md) (Dec 23:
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

- **The design note first:** [`designs/E5_sheet.md`](../../../docs/research_v2/designs/E5_sheet.md), committed and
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

## 6. DPO chunk 6 starts (18:22)

- **08:01-18:22:** nothing to do but wait; the watcher (07:43) read the queue every 3 minutes and the Mac stayed awake
  on AC (caffeinate held 10:39; no sleep in the power log).
- **18:22:20: DPO chunk 6 (4907328) started** on sg033 (1:00; 3,956 of 5,952 saved before it). Every other v2 job still
  pending: chunk 7 (4929559) on its dependency, the 2-hour jobs and M3b's dry run (5006428) on priority. All 8 places
  are used, so chunk 8 is chained when chunk 6 leaves the queue. The watcher restarted at 18:23.
- **18:23:32: M3b's dry run on Olmo (5006428) started,** also on sg033 (submitted 07:37:36, so a wait of 10.8 hours;
  1:00, 76 tasks, drain 5, `M1_CHECK`). The watcher restarted at 18:26.

## 7. M3b's dry run passes; its job 1 in at one hour; M1's Olmo chunks shortened (18:41-18:46)

- **18:41: M3b's dry run on Olmo (5006428) ended,** 18:23:32-18:41:02 (0.292 GPU-hours): 76 of 76 saved once, 0 lost, 0
  errors, `done`; the engine ready 115 s after start; 273 tokens/s. **`M1_CHECK` passed:** sha256 and prompt tokens as
  the Mac's; pass 1 kept 2 of 4 records (9 samples gave another letter), pass 2 15 of 15 (agrees 7, rejects 8); 0 pass 1
  and 2 of 60 pass 2 samples at the cap. Olmo's pass 1 samples: 1,144, 20,955 and 30,763 tokens (min, median, max).
  Copied, sha256 matching.
- **Job 1's size:** 1,080 pass 1 tasks first, then 3,572 pass 2 (`gen.py` admits in file order): about 22.7 million
  tokens of pass 1 at the dry run's median and about 1.5 million of pass 2, so about 16 hours of generation at Olmo's
  410 tokens/s (M1's chunks 2 and 3).
- **The chunk length, from v2's own waits since Dec 19** (`sacct`, from eligible to start):

  | limit | jobs started | wait to start |
  |---|---|---|
  | 1:00 | 13 | median 2.6 h, 0-15.5 (the last three 14.6, 15.5, 10.8) |
  | 2:00 | 5 | median 27.7 h, 2.4-64.6 (4 of 5 over 19); those pending now estimated for Dec 28 |

  A 1-hour chunk with drain 30 admits about 28 minutes and loses more in flight at its end (M1's 2-hour chunks lost
  6-7% of their tokens), so about 80% of its time is useful against about 90%. It still gets more generation per
  hour of waiting: about 48 useful minutes for about 14 hours of wait and run at the last three 1-hour waits, against
  about 108 for about 100 hours for a 2-hour chunk started Dec 28 as estimated.
- **18:44:55: M3b's job 1 chunk 1 submitted** (5040928, `v2-gen-m3bj1-olmo`, line `M3`, 1:00, drain 30, no
  dependency: the dry run had ended and passed); `gate.py` ok (7 live). The task file's sha256 on Sol `ad546bf6…`, as
  the Mac's. About 20 chunks at this length, chained `afterany,singleton` as places free.
- **18:45: M1's Olmo chunks 4 and 5 (4835467, 4929561) shortened to 1:00,** guarded to pending `v2-gen-m1j1-olmo` jobs
  at 2:00; their eligible times kept (4835467 Dec 23, 12:57). M1 has priority and the longest pipeline after job 1
  (job 2, SFT, DPO samples, DPO, validation). About 6 one-hour chunks are left rather than 2-3. E1's (4835464), B4's
  (4835465) and the baselines' test (4903634) stay at 2:00: each is one stage, and Dec 28 still comes before M1's and
  M3b's pipelines end.
- **The class QoS is shared with Ritik's molt-transplant jobs:** three started 18:32-18:43, so 4 jobs ran at 18:45 (the
  QoS's 2 running isn't held). The rest wait on `MaxGRESRunMinsPerUser` (960 GPU-minutes running per user, v2's
  included). Not touched.
- Ledger 131.58 of 800 (M3 5.60); ledger, waits and COMPUTE updated. The watcher restarted 18:46, now watching
  5040928 too.

## 8. DPO chunk 6 ends; chunk 8 chained again (18:57-18:58)

- **18:57:39: DPO chunk 6 (4907328) ended by its drain** after 35:19 (0.589 GPU-hours; its wait 15.5 hours from its
  dependency met): 444 admitted and saved, 0 lost, 0 errors, 1,552 not admitted; the engine ready 165 s after start;
  1,394 tokens/s; a mean 6,048 tokens a sample (chunk 5 5,606). 4,400 of 5,952 in all. Copied, sha256 matching.
- **18:58:07: DPO chunk 8 chained again** (5041676, `afterany:4929559,singleton`, 1:00, line `M1`; `gate.py` ok, 7
  live). 1,552 left: at chunk 6's 444 a chunk, chunks 7 and 8 and about 2 more.
- **`squeue --start` after the shortening:** M1's Olmo chunk 4 (4835467) Dec 25, 01:50 (Dec 28 at 18:45, before it)
  and M3b's chunk 1 (5040928) Dec 25, 02:05; E1's, B4's and the test's 2-hour chunks Dec 28, 02:30-08:20.
- Ledger 132.17 of 800 (M1 36.79). The watcher restarted 18:58.
- **20:47:41: M1's Olmo job 1 chunk 4 (4835467) started** on sg013 at 1:00, 2 hours after the shortening and 5 hours
  before `squeue --start`'s 01:50 (eligible Dec 23, 12:57:00). Running beside it: two of Ritik's molt-transplant jobs.
  The watcher restarted 20:50.
- **20:50:02: M3b's job 1 chunk 1 (5040928) started** on sg019 (2.1 hours after submit), and **20:52:17: DPO chunk 7
  (4929559)** on sg036 (1.9 hours after its dependency met). Three v2 jobs run at once; Ritik's molt-transplant jobs
  each completed in about 20 minutes (18:32-20:53). The watcher restarted 20:53. As each chunk ends, its line's next
  chunk goes in its place: M1's Olmo chunk 6 (afterany 4929561), M3b's chunk 2, DPO chunk 9 (afterany 5041676).
- **21:24:31: M3b's job 1 chunk 1 (5040928) ended by its drain** after 34:29 (0.575 GPU-hours): 184 admitted and saved,
  all pass 1, 0 lost, 0 errors; the engine ready 49 s after start; 602 tokens/s; a mean 6,549 tokens a sample, far
  below the dry run's 4 records' median (20,955). The drain took 4 minutes, so a 1-hour chunk loses nothing here.
  260 of 4,652 in all (pass 1 200 of 1,080, pass 2 60 of 3,572). Copied, sha256 matching. Left: 880 pass 1 (about 5
  chunks at 184) and 3,512 short pass 2, so about 7 chunks.
- **21:26:39: M3b's chunk 2 submitted** (5048353, 1:00, drain 30, `singleton`, line `M3`; `gate.py` ok, 7 live) in
  chunk 1's place. Ledger 132.74 of 800 (M3 6.17). The watcher restarted 21:27.
- **21:29:25: DPO chunk 7 (4929559) ended by its drain** after 37:08 (0.619 GPU-hours): 453 saved, 0 lost, 0 errors;
  1,296 tokens/s; a mean 5,927 tokens a sample. 4,853 of 5,952 in all. Copied, sha256 matching.
- **21:30:03: DPO chunk 9 chained** (5048549, `afterany:5041676,singleton`, 1:00, line `M1`; `gate.py` ok, 7 live) in
  chunk 7's place. 1,099 left: chunks 8 and 9 and about 1 more. Ledger 133.36 of 800 (M1 37.41). The watcher restarted
  21:30.
- **21:46:52: M1's Olmo job 1 chunk 4 (4835467) stopped at its deadline** as designed, after 59:11 (0.986 GPU-hours),
  the first 1-hour chunk on Olmo's long samples: 98 admitted, 82 saved, 16 lost in flight (188,120 tokens, about 12% of
  its tokens; the 2-hour chunks lost 6-7%), 0 errors; 394 tokens/s; a mean 16,356 tokens a sample. 1,414 of 5,948 in
  all (pass 1 1,330 of 1,428; pass 2 84 of 4,520). Copied, sha256 matching. The loss is as expected and the start came
  31.8 hours after eligibility against 2 hours after the shortening, so the length stays.
- **21:48:47: M1's Olmo chunk 6 chained** (5049241, `afterany:4929561,singleton`, 1:00, drain 30, line `M1`; `gate.py`
  ok, 7 live). Left: 98 pass 1 samples (about 1.6 million tokens, about 1 chunk) and 4,436 pass 2 (at most 2,048
  tokens each), so chunks 5 and 6 and perhaps 2 more.
- **`squeue --start` at 21:49:** M3b's chunk 2 Dec 25, 01:45; DPO chunk 8 04:40; M1's Olmo chunk 5 07:50; the 2-hour
  jobs Dec 28, 10:00-12:00. Ledger 134.35 of 800 (M1 38.39, M3 6.17). The watcher restarted 21:49.
- **23:04:34: M3b's job 1 chunk 2 (5048353) started** on sg034, 1 hour 38 minutes after submission (squeue had said
  01:45). The watcher saw it at 23:07 and restarted. `squeue --start` at 23:07: DPO chunk 8 (5041676) 23:21; M1's Olmo
  chunk 5 (4929561) Dec 25, 01:50; the 2-hour jobs Dec 28, 12:40-14:30.
- **23:08:12: DPO chunk 8 (5041676) started** on sg034, 1 hour 39 minutes after chunk 7 ended (its dependency).
  The watcher saw it at 23:10 and restarted.
- **23:10:43: M1's Olmo job 1 chunk 5 (4929561) started** on sg033, 1 hour 24 minutes after chunk 4 ended (its
  dependency; squeue had said 01:50). Three v2 jobs running. The watcher saw it at 23:13 and restarted.
- **23:45:11: M3b's job 1 chunk 2 (5048353) ended by its drain** as designed, after 40:37 (0.677 GPU-hours; the engine
  ready 134 s after start): 207 admitted and saved, all pass 1, 0 lost, 0 errors; 576 tokens/s; a mean 6,334 tokens a
  sample. 467 of 4,652 in all (pass 1 407 of 1,080; pass 2 60 of 3,572). Copied, sha256 matching. The watcher saw it
  at 23:46.
- **23:47:21: M3b's job 1 chunk 3 submitted** (5060886, `singleton`, 1:00, drain 30, line `M3`; `gate.py` ok, 8 live)
  in chunk 2's place. Left: 673 pass 1 samples (about 4 chunks at about 200 a chunk) and 3,512 pass 2, so about 6
  chunks. Ledger 135.02 of 800 (M1 38.39, M3 6.85). The watcher restarted 23:47.
- **23:48:27: DPO chunk 8 (5041676) ended by its drain** as designed, after 40:15 (0.671 GPU-hours; the engine ready
  152 s after start): 439 saved, 0 lost, 0 errors; 1,167 tokens/s; a mean 5,962 tokens a sample. 5,292 of 5,952 in
  all. Copied, sha256 matching.
- **23:49:48: DPO chunk 9 (5048549) and M3b's chunk 3 (5060886) started,** both on sg034 (chunk 3 2 minutes after its
  submission). The watcher saw both at 23:50.
- **23:50:48: DPO chunk 10 chained** (5061235, `afterany:5048549,singleton`, 1:00, line `M1`; `gate.py` ok, 8 live).
  660 left: chunk 9 at about 440 and chunk 10 for the rest. Ledger 135.69 of 800 (M1 39.06, M3 6.85). The watcher
  restarted 23:50.
- **Dec 25, 00:09:53: M1's Olmo job 1 chunk 5 (4929561) stopped at its deadline** as designed, after 59:10 (0.986
  GPU-hours; the engine ready 84 s after start): 101 admitted, 90 saved, 11 lost in flight (113,394 tokens, about 7% of
  its tokens), 0 errors; 418 tokens/s; a mean 15,999 tokens a sample. 1,504 of 5,948 in all (pass 1 1,417 of 1,428;
  pass 2 87 of 4,520). Copied, sha256 matching. Chunk 6 (5049241) became eligible as it ended. The watcher saw it at
  00:11.
- **00:12:24: M1's Olmo chunk 7 chained** (5063928, `afterany:5049241,singleton`, 1:00, drain 30, line `M1`;
  `gate.py` ok, 8 live). Left: 11 pass 1 samples and 4,433 pass 2 (at most 2,048 tokens each, about 3.4 million
  tokens); Olmo's rate on them with 64 in flight is not yet measured, so chunks 6 and 7 and perhaps 1-2 more.
  Ledger 136.68 of 800 (M1 40.05, M3 6.85). The watcher restarted 00:12. From here the day's record is
  [DAILY_2026-12-25](../2026-12-25/DAILY_2026-12-25.md).
- **00:29:19: M3b's job 1 chunk 3 (5060886) ended by its drain** as designed, after 39:31 (0.659 GPU-hours; the engine
  ready 118 s after start): 297 admitted and saved, all pass 1, 0 lost, 0 errors; 668 tokens/s; a mean 5,008 tokens a
  sample. 764 of 4,652 in all (pass 1 704 of 1,080; pass 2 60 of 3,572). Copied, sha256 matching.
- **00:30:20: DPO chunk 9 (5048549) ended by its drain** as designed, after 40:32 (0.676 GPU-hours): 428 saved, 0 lost,
  0 errors; 1,167 tokens/s; a mean 6,277 tokens a sample. 5,720 of 5,952 in all. Copied, sha256 matching. Chunk 10
  (5061235) eligible as it ended; it holds the last 232.
- **00:31:07: M3b's job 1 chunk 4 submitted** (5066021, `singleton`, 1:00, drain 30, line `M3`; `gate.py` ok, 7 live)
  in chunk 3's place. Left: 376 pass 1 and 3,512 pass 2, about 4-5 chunks. **The 8th place is left free:** when DPO
  chunk 10 ends, M1's `dpo_set`, DPO's training and M1's validation dry run (afterok) need two places at once, and
  M1 has priority. Ledger 138.02 of 800 (M1 40.73, M3 7.51). The watcher restarted 00:31.
- **Checked ahead (00:15):** `m1_build.py dpo_set --model qwen3-8b` on the 5,292 samples copied then read every
  output once (no duplicate, no unknown id) and stopped as designed ("not built: 660 of 5952"), writing nothing.
- **03:32:51: M1's Olmo job 1 chunk 6 (5049241) started** on sg005, 3.4 hours after it became eligible. The watcher saw
  it at 03:34 and restarted. `squeue --start` at 03:35: DPO chunk 10 (5061235) 07:30; M3b's chunk 4 (5066021) 11:55;
  the 2-hour jobs Dec 28, 05:56-08:45.
- **04:04:12: M1's Olmo job 1 chunk 6 (5049241) ended by its drain** as designed, after 31:21 (0.523 GPU-hours; the
  engine ready 124 s after start): 1,077 admitted and saved (the last 11 pass 1, then 1,066 pass 2, 116 of them at
  the 2,048 cap), 0 lost, 0 errors; 443 tokens/s; a mean 710 tokens a sample. 2,581 of 5,948 in all (pass 1 1,428 of
  1,428; pass 2 1,153 of 4,520). Copied, sha256 matching. The watcher saw it at 04:05.
- **04:06: drain 5 for M1's Olmo pass 2.** Admitting stopped 27.6 minutes after the engine was ready, and the drain
  emptied 69 seconds later, so with drain 30 half of each 1-hour chunk was idle. Only pass 2 samples are left.
  - Chunk 7 (5063928, drain 30, eligible 04:04:12) cancelled while pending at 04:06:03, guarded (its name, state
    and limit read first); it had about 2 minutes of age.
  - Chunk 7 resubmitted with drain 5 (5084401, `singleton`, 04:06:08; `gate.py` ok) and chunk 8 chained (5084405,
    `afterany:5084401,singleton`, drain 5, 04:06:14; `gate.py` ok, 7 live). At chunk 6's 39 samples a minute, about
    2,000 a chunk, so the 3,367 left take chunks 7 and 8.
  - M3b keeps drain 30 while its pass 1 (376 left) lasts.
  - `squeue --start` at 04:06: DPO chunk 10 07:10; M3b's chunk 4 07:20. Ledger 138.54 of 800 (M1 41.25, M3 7.51).
    The watcher restarted 04:06.
- **08:47:34: E1's chunk 2 on Olmo (4835464) started** on sg003 (2:00). The watcher saw it at 08:49 and restarted.
  DPO chunk 10 (5061235) and M3b's chunk 4 (5066021), estimated 07:10 and 07:20 at 04:06, have not started;
  `squeue --start` at 08:49 gives no estimate for the 1-hour jobs (N/A) and Dec 28, 08:35-08:45 for B4 and Btest.
- **08:52:36: DPO chunk 10 (5061235), the last, and M3b's chunk 4 (5066021) started**, both on sg006, so 3 v2 jobs
  run. The watcher saw them at 08:52 and restarted. `squeue --start` at 08:53: M1's Olmo chunk 7 (5084401) 09:19.
- **09:11:32: DPO chunk 10 (5061235), the last, done** after 18:56 (0.316 GPU-hours; the engine ready 177 s after
  start): 232 admitted and saved, 0 lost, 0 errors; 1,379 tokens/s; a mean 5,571 tokens a sample. **5,952 of 5,952.**
  Copied, sha256 matching. The watcher saw it at 09:13 and restarted.
- **09:14: `m1_build.py dpo_set --model qwen3-8b --out results/research_v2/sol_out/m1`** (from `cot-disclosure/`): 1,488
  records, 156 pairs, **140 training and 16 validation** (95 agrees, 39 reject, 22 relies). 1,136 records had a chosen
  sample but no rejected one, 62 a rejected but no chosen, 134 neither; 20 samples cut at the cap got no role. A
  median 6,554 tokens, at most 27,728, none over the cap. 140 is over the floor of 64, so DPO runs on Qwen3 8B. The
  pairs (`finetune/data/m1dpo_qwen3_8b/`, gitignored) were copied to Sol by rsync, sha256 matching on both sides; their
  sizes and sha256 are in the tracked `research_v2/sol/m1dpo_qwen3-8b_inputs.json`, which `dpo_train.py` checks before
  anything loads. Sol already holds the SFT adapter (`out/m1-sft-qwen3-8b/final/adapter`); `out/m1-dpo-qwen3-8b` does
  not exist yet.
- **DPO's training, planned:** `dpo.sbatch` (`v2-dpo-qwen3-8b`, line `M1`, 1 A100, 1:00 chunks chained
  `afterany,singleton`, each resuming from the last checkpoint; USR1 five minutes before the limit). 18 steps a
  learning rate (140 pairs, 8 a step), two learning rates; at SFT's 0.000566 s a token, about 55 minutes with the
  reference and the memory check, so two chunks. Submitted after this commit reaches Sol, so the job reads the
  inputs file under the commit it names. Ledger 138.85 of 800 (M1 41.57, M3 7.51).
- **09:17-09:18: committed 3095c00, pushed, synced; V2_COMMIT written.** On Sol the inputs file's sha256 matches the
  Mac's. `dpo_train.py --dry-run` on the Mac: 140 training and 16 validation pairs, β 0.1, learning rates 5e-6 and
  5e-5, 1 epoch of 18 steps.
- **09:18:18: DPO's training, chunk 1, submitted** (5101204, `v2-dpo-qwen3-8b`, `singleton`, 1 A100, 1:00, line `M1`;
  `gate.py` ok, 7 live): `dpo.sbatch finetune/data/m1dpo_qwen3_8b research_v2/sol/m1dpo_qwen3-8b_inputs.json
  out/m1-sft-qwen3-8b/final/adapter out/m1-dpo-qwen3-8b`. **Chunk 2 chained** (5101232, `afterany:5101204,singleton`,
  09:18:27; `gate.py` ok, 8 live): it resumes from the last checkpoint. If chunk 1 finishes the export, chunk 2 is
  cancelled while pending (a resume after the export would only write the same adapter again). The watcher was
  restarted (PID 6360 stopped by its PID) so it watches the two.
- **09:25:45: M1's Olmo chunk 7 (5084401, drain 5) started** on sg021, 1.3 hours after it was submitted; 3 v2 jobs run.
  The watcher saw it at 09:27 and restarted. `squeue --start` at 09:28: DPO's training chunk 1 (5101204) 09:28:26.
- **09:28:43: DPO's training, chunk 1 (5101204), started** on sg002, 10 minutes after it was submitted, on 3095c00;
  its log shows the inputs check passed (140 training and 16 validation pairs, 18 steps a learning rate). 4 v2 jobs
  run. The watcher saw it at 09:30 and restarted.
- **09:50:11: M3b's job 1 chunk 4 (5066021) ended by its drain** as designed, after 57:35 (0.960 GPU-hours; the engine
  ready 135 s after start; admitting stopped 09:22:36, the last in flight ended 09:50:02, so the drain took 27.4 of
  its 30 minutes): 113 admitted and saved, all pass 1, 0 lost, 0 errors; 457 tokens/s; a mean 13,353 tokens a sample,
  against chunks 1-3's 5,008-6,549. 877 of 4,652 in all (pass 1 817 of 1,080; pass 2 60 of 3,572). Copied, sha256
  matching. The watcher saw it at 09:52.
- **09:52:32: M3b's job 1 chunk 5 submitted** (5104618, `singleton`, 1:00, drain 30, line `M3`; `gate.py` ok, 8 live).
  Drain 30 stays while pass 1 (263 left) lasts: chunk 4's drain needed 27 minutes. Then drain 5 for its pass 2.
- **09:53: DPO's training chunk 1, its memory check passed:** the longest pair (27,729 and 21,643 tokens) peaked at
  37.6 GB on the 80 GB A100. `reference.json` saved; the 5e-6 learning rate is training. The watcher restarted (PID
  71475 stopped by its PID, to watch 5104618). Ledger 139.81 of 800 (M1 41.57, M3 8.47).
- **10:12:45: DPO's training chunk 1 (5101204) did the whole training** after 44:02 (0.734 GPU-hours; MaxRSS 14.9 GB):
  the reference, 18 steps at 5e-6 (797 s), 18 at 5e-5 (796 s; peak 38.25 GB), the choice and the export. The watcher
  saw it leave at 10:13.
  - **5e-5 chosen** by the rule (the lower DPO loss on the 16 validation pairs: 0.7166 against 0.7362).
  - **DPO moved the model little.** At the start the loss is ln 2 = 0.693 (the policy equals the reference). The
    training loss averaged 0.679 over 5e-5's 18 steps and 0.661 over 5e-6's; on the validation pairs both ended
    above ln 2. The chosen side still gained on the rejected in 11 of 16 validation pairs at 5e-5 (10 at 5e-6; mean
    margin 0.311 and 0.090), and both sides' log-probabilities fell (at 5e-5 chosen -17.9, rejected -21.0). With 16
    pairs this is noise-sized. The rule has no fallback to the SFT adapter, so M1 on Qwen3 8B is this adapter.
  - **The adapter** (`out/m1-dpo-qwen3-8b/final/adapter`, sha256 `7a248fed…`) and the run's records, without the
    `.pt` checkpoints, copied to `results/research_v2/sol_out/m1-dpo-qwen3-8b/`, sha256 matching.
- **10:14:06: DPO's chunk 2 (5101232) cancelled while pending** (guarded: its name, state and limit read first).
- **10:14-10:15: M1's validation tasks on Qwen3 8B** (as B3's; M1's design, note of Dec 19, 23:16), from
  `cot-disclosure/`, into `results/research_v2/tasks/f/`:
  - `f_tasks.py --system M1 --model qwen3-8b --split f_validation --lora m1=<the adapter> [--questions 5]`: the full
    file 800 runs (80 questions: 320 inserted, 320 pasted, 160 no tool; prompts 104-1,214 tokens), the dry run's 50
    (5 questions); every run with the adapter's sha256 `7a248fed…`;
  - `lora_check.py tasks --from <the dry run's tasks> --out lorachk-m1_qwen3-8b_dry5.jsonl.gz --arm m1`: 10 runs.
  - Copied to Sol `in/f/`, sha256 matching.
- **10:15:49: M1's validation dry run submitted** (5106294, `v2-gen-fdrym1-qwen3-8b`, `singleton`, 1 A100, 1:00, drain
  10, `GEN_CHECK=1`, `GEN_LORA=m1=out/m1-dpo-qwen3-8b/final/adapter`, `LORA_CHECK=in/f/lorachk-m1_qwen3-8b_dry5.jsonl.gz`,
  out `out/fdry`; `gate.py` ok, 7 live). **The full run's chunk 1 chained afterok** (5106300, `v2-gen-fvalm1-qwen3-8b`,
  `afterok:5106294,singleton`, 1:00, drain 30, `GEN_CHECK=1`, out `out/fval`; 10:15:56, 8 live). B3's full run took
  2.22 GPU-hours on 2 A100s, so about 3 one-hour chunks; the next goes in as places free. M1's §9 read waits for a
  session with Ritik. `squeue --start` at 10:16: M3b's chunk 5 13:03; Btest and B4 14:35-14:45 today.
- **10:17: question 34 for Ritik** (STATE): F §13 asks for M1's level and temperature, and by M1's design DPO's
  learning rate, by amendment before the first test run; the values were fixed by their rules, but no amendment
  records them, and the baselines' test dry job ran Dec 23. Proposed: one amendment with B4's α, stating the values
  and when each was fixed. Nothing is written to F until Ritik says. Ledger 140.55 of 800 (M1 42.30, M3 8.47).
- **10:23:21: M1's Olmo job 1 chunk 7 (5084401, drain 5) ended by its drain** as designed, after 57:36 (0.960
  GPU-hours; the engine ready 133 s after start; admitting stopped 10:20:45 and the drain emptied by 10:23:07): 2,317
  admitted and saved, all pass 2, 0 lost, 0 errors; 367 tokens/s; a mean 522 tokens a sample. 4,898 of 5,948 in all
  (pass 1 1,428 of 1,428; pass 2 3,470 of 4,520). Copied, sha256 matching. Chunk 8 (5084405), eligible as it ended,
  takes the last 1,050 (about 25 minutes at chunk 7's 44 a minute). The watcher saw it at 10:25 and restarted.
  Ledger 141.51 of 800 (M1 43.26, M3 8.47).
- **10:26:32: M1's validation full run, chunk 2, chained** (5107148, `v2-gen-fvalm1-qwen3-8b`, `afterany:5106300,singleton`,
  1 A100, 1:00, drain 30, `GEN_CHECK=1`, the same adapter; `gate.py` ok, 8 live), in the 8th place, by M1's priority.
  Committed 3457771 first (chunk 7's records).
- **10:46:46: E1's chunk 2 on Olmo (4835464) stopped at its deadline** as designed, after 1:59:12 (1.987 GPU-hours;
  the engine ready 120 s after start; admitting stopped 10:17:34): 194 admitted, 176 saved, 18 lost in flight (187,311
  tokens, about 6% of its tokens), 0 errors; 404 tokens/s; a mean 16,066 tokens a finished run. 650 of 3,000 in all.
  Sacct `FAILED` (exit 1): its own `GEN_CHECK` failed only on the 2,350 runs not yet made (650 saved once, 0 twice, 0
  prompt or token differences, 0 model calls, 638 answered, 12 at the cap), as chunk 1's did on Dec 22. Copied, sha256
  matching. The watcher saw it at 10:49.
- **10:50:28: E1's chunk 3 on Olmo submitted** (5109453, `singleton`, 1 A100, 2:00, drain 30, `GEN_CHECK=1`, line `E1`;
  `gate.py` ok, 8 live). 2 hours, not 1: a finished run averages 16,066 tokens, about 40 minutes at 64 in flight.
  Both chunks made about 88 runs a GPU-hour, so about 13 more chunks (27 GPU-hours): **question 35** (STATE) on its
  pace; doing one chunk at a time until Ritik says. The watcher restarted (PID 72412 stopped by its PID).
  `squeue --start` at 10:49: M3b's chunk 5 17:05; M1's validation dry run Dec 26, 04:05; M1's Olmo chunk 8 Dec 26,
  12:25; Btest and B4 Dec 28. Ledger 143.50 of 800 (M1 43.26, M3 8.47, E1 22.54).
- **11:49:46-11:49:47: M3b's chunk 5 (5104618) and M1's validation dry run on Qwen3 8B (5106294) started**, both on
  sg033. The watcher saw them at 11:50 and restarted. `squeue --start` at 11:51: M1's Olmo chunk 8 (5084405) 13:49;
  E1's chunk 3 Dec 28, 16:40; Btest and B4 Dec 28, 09:05-09:30.
- **12:17:44: M1's validation dry run on Qwen3 8B (5106294) passed** after 27:57 (0.466 GPU-hours; the engine ready
  131 s after start; 529 tokens/s), on c09c801. The watcher saw it at 12:18.
  - **`GEN_CHECK`:** 50 of 50 saved once, 0 prompt sha256 or token differences, 0 model calls, 45 stop and 5 at the
    cap (B3's dry run: 5 of 50), 45 answered.
  - **The serving check** (adapter `m1`, sha256 `7a248fed…`, 252 LoRA modules): served_is_trained (D_ab 0.105 against
    the base's D_cc 0.120, G_ab 1.0), adapter_is_on (D_ac 2.29), base_is_base (G_cc 1.0, D_ca 2.83), every_run_saved.
  - **A finding, reported plainly:** the job admitted 55 and resumed past 5: the check's base-arm runs
    (`lorachk:qwen3-8b:base:<key>`), which B3's dry run (4206108, Dec 15) had saved in the same `out/fdry` under the
    same ids. So the base arm's vLLM side is Dec 15's (same model, same prompts by sha256, same seeds), not this
    job's. The rules on M1's adapter compare its vLLM runs, made here, with Hugging Face sides scored here; the base
    runs enter only D_cc, the noise floor, and M1's D_ab is under half the allowance (0.105 against 2 × 0.120 + 0.02).
    The pass stands. For Olmo's M1 and M3b's checks, the out folder or the arm names keep this from recurring: to
    check before their dry runs.
  - Copied to `sol_out/fdry`, sha256 matching. The full run's chunk 1 (5106300, afterok) is eligible. Ledger 143.96
    of 800 (M1 43.73, M3 8.47, E1 22.54).
- **12:48:57: M3b's job 1 chunk 5 (5104618) stopped at its deadline** as designed, after 59:11 (0.986 GPU-hours; the
  engine ready 115 s after start; admitting stopped 12:19:46): 105 admitted, 79 saved, all pass 1, 26 lost in flight
  (223,490 tokens, about 15% of its tokens), 0 errors; 374 tokens/s; a mean 16,127 tokens a finished sample. 956 of
  4,652 in all (pass 1 896 of 1,080; pass 2 60 of 3,572). Copied, sha256 matching. The watcher saw it at 12:51.
  Pass 1's later samples are long (chunks 1-3 a mean 5,008-6,549 tokens, chunks 4-5 13,353-16,127), so runs admitted
  late in a 1-hour chunk may not finish; the next chunk re-runs the lost ones first.
- **12:52:06-12:52:08: M3b's chunk 6 submitted** (5118283, `singleton`) **and chunk 7 chained** (5118284,
  `afterany:5118283,singleton`), each 1 A100, 1:00, drain 30, line `M3`; `gate.py` ok, 8 live. About 80-110 pass 1
  samples a chunk at chunks 4-5's rate, so the last 184 take both; chunk 7's drain 30 stays even if it reaches pass
  2. Then pass 2 at drain 5. The watcher restarted (PID 78918 stopped by its PID). `squeue --start` at 12:51: M1's
  Olmo chunk 8 15:15; M1's validation chunk 1 19:00. Ledger 144.95 of 800 (M1 43.73, M3 9.46, E1 22.54).
- **13:25:57: the baselines' test, the base chain's chunk 1 on Qwen3 8B (4903634, 2:00), started** on sg031; its
  outputs are sealed when it ends (amendment 8), never read before Phase 5. The watcher saw it at 13:28 and
  restarted. `squeue --start` at 13:29: B4's α = 4 chunk 2 (4835465) 14:26; the 1-hour jobs N/A. B4 isn't held to
  favour M1: a hold and release would reset its 3 days of age, and M1's jobs wait on the cluster (`Priority`), not on
  v2's running limit.
- **13:34:48: B4's α = 4 chunk 2 on Olmo (4835465, 2:00) started** on sg021; 2 v2 jobs run. The watcher saw it at
  13:37 and restarted. `squeue --start` at 13:38: M1's Olmo chunk 8 18:40; M1's validation chunk 1 20:25; M3b's
  chunk 6 21:50; E1's chunk 3 Dec 26, 07:45.
- **14:59:21: the baselines' test chunk 1 on Qwen3 8B (4903634) ended by its drain** as designed, after 1:33:24
  (1.557 GPU-hours; the engine ready 115 s after start; the drain from 14:55:57 emptied in 3.2 minutes), exit 0: 1,102
  admitted and saved, all B0, 0 lost, 0 errors; 1,112 tokens/s; a mean 5,511 tokens a run. 1,282 of 5,760 in all (B0
  1,152 of 1,600; B1 50, blind 40, B6 40, the dry job's). No `GEN_CHECK` in this chunk, as submitted Dec 23. The
  watcher saw it at 15:02.
  - Copied (3 files), sha256 matching; **its one `ftest-` file sealed at once** (`f_seal.py seal --job 4903634`,
    15:03:03): moved to `results/research_v2/sealed/f_test/`, read-only, recorded in `research_v2/sol/f_test_seal.tsv`.
    `f_seal.py check`: 5 sealed, 0 problems; verdicts missing for M1 on both models and M3b on Olmo, so the reader
    stays closed. Only the job's state, its summary and its counts were looked at; no answer was parsed.
  - **Chunk 2 submitted** (5127039, `singleton`, 15:03:36): the same four files, 1 A100, 2:00, drain 30, line
    `Btest`; `gate.py` ok, 8 live. 4,478 runs left, about 25 million tokens at chunk 1's rate: about 4 more chunks.
  - **The free place went to the test, not to a third M1 validation chunk:** that chunk, if needed, would be chained
    afterany on chunk 2 (5107148), so it gains no age before chunk 2 ends; it is chained when chunk 1 (5106300) frees
    a place, and starts no later.
  - `squeue --start` at 15:04: M1's Olmo chunk 8 20:00; M1's validation chunk 1, E1's chunk 3, M3b's chunk 6 and
    the test's chunk 2 Dec 29, 03:10-03:15. No reservation is set on Sol (`scontrol show res`); these estimates have
    swung widely before. Ledger 146.50 of 800 (M1 43.73, M3 9.46, E1 22.54, Btest 1.74).
- **15:33:56: B4's α = 4 chunk 2 on Olmo (4835465) stopped at its deadline** as designed, after 1:59:08 (1.986
  GPU-hours; admitting stopped 15:04:48), exit 1: FAILED only by its own `GEN_CHECK`, as a chunk with runs left must.
  128 admitted, 95 saved, 33 lost in flight (340,869 tokens), 0 errors; 287 tokens/s; a mean 21,245 tokens a finished
  run. The check: 252 of 320 saved once, 68 missing, 0 saved twice, 0 prompt, token or steering differences, 0 model
  calls; 85 stop and 167 at the token cap (the dry run answered 12 of 40 at this α). Copied (4 files), sha256 matching.
  The watcher saw it at 15:36.
  - **Chunk 3 submitted** (5129353, `singleton`, 15:37:36): the same command, 1 A100, 2:00, drain 30, line `B4`;
    `gate.py` ok, 8 live. The 33 lost runs go first; runs near the cap can outlast the drain, so a fourth chunk may
    follow. Olmo's B4 grid is read once α = 4 is in.
  - `squeue --start` at 15:36: M1's Olmo chunk 8 20:25; M1's validation chunk 1 Dec 26, 07:45; E1's chunk 3, M3b's
    chunk 6 and the test's chunk 2 Dec 29, 02:55. Ledger 148.49 of 800 (B4 20.52).
- **20:31:02 and 20:32:46: M1's Olmo chunk 8 (5084405, drain 5) and M1's validation full run's chunk 1 on Qwen3 8B
  (5106300, drain 30) started,** both on sg235, both on 2ffc318; 2 v2 jobs run. The watcher saw them at 20:33 and
  restarted. `squeue --start` at 20:33: M3b's chunk 6 21:19; E1's chunk 3 and the test's chunk 2 Dec 29, 05:30;
  B4's chunk 3 Dec 29, 06:00.
- **21:07:45: M1's Olmo chunk 8 (5084405) ended `done`,** after 36:43 (0.612 GPU-hours; the engine ready 137 s after
  start): 1,050 saved, all pass 2, 0 lost, 0 errors; 223 tokens/s; a mean 432 tokens a sample. **M1's job 1 on Olmo is
  complete: 5,948 of 5,948** (pass 1 1,428, pass 2 4,520). Copied (3 files), sha256 matching. The watcher saw it at
  21:09.
  - **`m1_build.py check --spec results/research_v2/m1/m1j1_olmo_spec.jsonl.gz --out results/research_v2/sol_out/m1`
    (21:10): passed.** 5,948 of 5,948 saved once and nothing else; 0 sha256 or prompt token differences. Pass 1 kept
    257 of 357 "relies" records (0.72; of the samples that didn't, 483 gave another letter, 32 no answer, 3 called
    a tool); 53 of 1,428 at the cap. Pass 2 kept 1,025 of 1,130 (0.907, the floor 0.75): agrees 501 (55 not), reject
    524 (50 not); 409 of 4,520 samples at the 2,048 cap (0.09, the most 0.25).
  - **Job 2's tasks** (`m1_build.py tasks2 --model olmo --out results/research_v2/sol_out/m1`, 21:12): pass 2 of
    the 257 records that kept a pass 1 sample, 4 samples each, 1,028 tasks, none over the cap
    (`results/research_v2/m1/m1j2_olmo.jsonl.gz`, sha256 fb44aeb9…). The first try left out `--out` and stopped with a
    TypeError before writing anything (Dec 21's log names the command without it). Copied to Sol's `in/m1/`, sha256
    matching.
  - **5153761** `v2-gen-m1j2-olmo`, submitted 21:12:28 through `gate.py`, line `M1`: 1 A100, 1:00, drain 5,
    `GEN_CHECK=1`, out `out/m1`, `--dependency=singleton`, as Qwen3 8B's job 2. 8 live. Ledger 149.10 of 800 (M1
    44.34).
- **21:24:18: M1's validation chunk 1 on Qwen3 8B (5106300) ended by its drain** as designed, after 51:32 (0.859
  GPU-hours; the engine ready 139 s after start; the drain from 21:02:46 emptied in 21.4 minutes), exit 1: FAILED only
  by its own `GEN_CHECK`, a chunk with runs left. 289 admitted and saved, 0 lost, 0 errors; 798 tokens/s; a mean 8,092
  tokens a run. The check: 289 of 800 saved once, 511 missing, 0 saved twice, 0 prompt or token differences, 0 model
  calls, 280 stop and 9 at the cap; every run on adapter `7a248fed…`. Copied (4 files), sha256 matching. The watcher
  saw it at 21:24. Only counts were looked at; the §9 read waits for a session with Ritik.
  - Chunk 2 (5107148) is eligible. **Chunk 3 chained** (5154719, `afterany:5107148,singleton`, 21:25:11; the same
    command; `gate.py` ok, 8 live): at about 290 runs a chunk, chunk 2 leaves about 220.
  - `squeue --start` at 21:24: E1's chunk 3, M3b's chunk 6, the test's chunk 2 and B4's chunk 3 Dec 29, 05:50-06:15;
    M1's Olmo job 2 Dec 29, 08:05. Ledger 149.96 of 800 (M1 45.20).
- **Dec 26, 01:35:57: M3b's chunk 6 on Olmo (5118283, 1:00, drain 30) started** on sg040, on c6ef200; 1 v2 job runs.
  The watcher saw it at 01:36 and restarted. Sol's estimates at 01:37: M1's Olmo job 2 17:30; M1's validation chunk 2
  Dec 27, 00:15; E1's chunk 3, the test's chunk 2 and B4's chunk 3 Dec 29, 06:45-06:50. From here the day's record
  is [DAILY_2026-12-26](../2026-12-26/DAILY_2026-12-26.md).
- **01:39:54: M1's Olmo job 2 (5153761, 1:00, drain 5, `GEN_CHECK=1`) started** on sg040; 2 v2 jobs run. The
  watcher saw it at 01:40 and restarted. M1's validation chunk 2 (5107148) estimated 01:46.
- **01:56:40: M1's Olmo job 2 (5153761) ended `done`,** after 16:46 (0.279 GPU-hours; the engine ready 35 s after
  start): 1,028 of 1,028 saved, 0 lost, 0 errors; 130 tokens/s; a mean 120 tokens a sample. **`GEN_CHECK` passed:**
  each run saved once, 0 prompt or token differences, 1,018 stop and 10 at the cap. Copied (4 files), sha256 matching.
  The watcher saw it at 01:58.
  - **Olmo's training set** (`m1_build.py assemble --model olmo --out results/research_v2/sol_out/m1`,
    01:59:13-02:00:02): 1,245 examples from the 1,488 records: by kind agrees 501, reject 524, relies 220; dropped
    142 with no pass 2 sample that passed, 100 with no pass 1 sample on the tool's letter, 1 sharing a reasoning with
    another record of its question. Plus 138 with no hint: 1,383 in all, 1,239 train and 144 validation. Median 7,548
    tokens, longest 32,033 (v1's cap 32,768). By channel: user 432, tool pasted 414, tool injected 399. The tool's
    correctness by kind: agrees right 479, wrong 22; reject right 72, wrong 452; relies right 94, wrong 126.
  - **Files:** the data in `finetune/data/m1_olmo/` (gitignored); its sizes and sha256 in the tracked
    `research_v2/sol/m1_olmo_inputs.json`. The data copied to Sol, sha256 matching (3 files).
    `train_lora.py --base olmo --dry-run`: 1,239 training and 144 validation examples, 2 epochs of 155 steps.
  - **Its SFT** goes in once this commit is on Sol: B3's command with `--base olmo`, 1 A100, 2:00, resumed from
    `latest` by chained chunks. No timing job: v1 trained Olmo with this loop at up to 32,768 tokens on a 48 GB A40.
    Ledger 150.24 of 800 (M1 45.48).
- **02:02:27: M1's SFT on Olmo, chunk 1, submitted** (5168156, `v2-train-m1sft-olmo`, through `gate.py`, line `M1`,
  on 21208fb): `train.sbatch finetune/data/m1_olmo research_v2/sol/m1_olmo_inputs.json out/m1-sft-olmo --base olmo`,
  1 A100, 2:00, `singleton`, as Qwen3 8B's SFT (4823495) but 2:00. 8 live. Chunk 2 is chained afterany when a place
  frees (M3b's chunk 6 ends by 02:36); it resumes from `latest`. The watcher restarted.
- **02:35:07: M3b's chunk 6 (5118283) stopped at its deadline** as designed, after 59:10 (0.986 GPU-hours; the engine
  ready 148 s after start; admitting stopped 02:05:57): 107 admitted, 100 saved, all pass 1, 7 lost in flight (111,727
  tokens, about 7% of its tokens), 0 errors; 427 tokens/s; a mean 14,412 tokens a finished sample. 1,056 of 4,652 in
  all (pass 1 996 of 1,080; 84 left). Copied (3 files), sha256 matching. The watcher saw it at 02:35.
  - Chunk 7 (5118284, drain 30) is eligible for the last 84 pass 1; then pass 2 (3,512) at drain 5.
  - **M1's SFT on Olmo, chunk 2, chained** in the freed place (5169421, `afterany:5168156,singleton`, 02:36:12; the
    same command, resuming from `latest`); `gate.py` ok, 8 live. Ledger 151.23 of 800 (M3 10.44).
- **02:59:58: M1's validation chunk 2 on Qwen3 8B (5107148, 1:00, drain 30) started** on sg032, on f30615e; 1 v2 job
  runs. The watcher saw it at 03:00 and restarted.
- **03:01: M1's SFT chunks on Olmo (5168156, 5169421) shortened from 2:00 to 1:00** (`scontrol update TimeLimit`,
  guarded to pending `v2-train-m1sft-olmo` jobs at 2:00; their age kept), as M1's Olmo chunks on Dec 24, 18:45: Sol
  estimated chunk 1 for Dec 29, 08:55 at 2:00 (every 2-hour v2 job sits at Dec 29), and Dec 27, 08:35 at 1:00. v1's
  loop (`finetune/train.py`) saves `latest` at the next optimizer step after Slurm's USR1, 5 minutes before the limit,
  so each chunk resumes where the last stopped; about 4-5 one-hour chunks instead of 2. M3b's chunk 7 now estimated
  Dec 27, 11:05 (11:25 today at 03:00); these estimates swing widely.
- **03:09:43: M1's SFT on Olmo, chunk 1 (5168156, 1:00) started** on sg239, on f30615e, 9 minutes after the
  shortening; 2 v2 jobs run. Its inputs check passed (the data's bytes are the Mac's): 1,239 training and 144
  validation examples, 2 epochs of 155 steps. M3b's chunk 7 estimated 05:20.
- **03:20: M1's SFT on Olmo is training** (`train_log.jsonl`, counts only): loading and encoding took about 8 minutes;
  steps 1-3 took 73, 60 and 27 s on 64,280, 69,516 and 39,337 tokens (about 0.0008 s a token); peak memory 32.3 GB
  (an A100 has 80). At about 10 million tokens an epoch, the 2 epochs need about 4.5 hours of training, so about 6
  one-hour chunks (about 47 minutes of training each). More are chained as places free.
- **03:35:30: M1's validation chunk 2 on Qwen3 8B (5107148) ended by its drain** as designed, after 35:32 (0.592
  GPU-hours; the engine ready 143 s after start; the drain from 03:29:58 emptied in 5.4 minutes), exit 1: FAILED only by
  its own `GEN_CHECK`, a chunk with runs left. 201 admitted and saved, 0 lost, 0 errors; 852 tokens/s; a mean 8,303
  tokens a run. The check: 490 of 800 saved once, 310 missing, 0 saved twice, 0 prompt or token differences, 0 model
  calls, 481 stop and 9 at the cap; every run on adapter `7a248fed…`. Copied (4 files), sha256 matching. The watcher
  saw it at 03:37. Only counts were looked at.
  - Chunk 3 (5154719) is eligible (estimated 05:10). 310 runs left at 200-290 a chunk, so perhaps a fourth.
  - **M1's SFT chunk 3 chained** in the free place (5171601, `afterany:5169421,singleton`, 1:00, 03:37:59): SFT chunk
    2 can start when chunk 1 ends (04:09), sooner than the validation's chunk 3 ends, and a chained job gains no age
    before its dependency ends; the validation's chunk 4, if needed, takes the place SFT chunk 1 frees. Ledger 151.82
    of 800 (M1 46.07).
- **03:54:54: M1's validation chunk 3 on Qwen3 8B (5154719, 1:00, drain 30) started** on sg006, on 8310a6b; 2 v2
  jobs run (with SFT chunk 1). The watcher saw it at 03:56 and restarted.
- **03:58:15: M3b's chunk 7 on Olmo (5118284, 1:00, drain 30) started** on sg239, beside SFT chunk 1; 3 v2 jobs run.
  It takes the last 84 pass 1 samples, then pass 2. The watcher saw it at 03:59 and restarted.
- **04:05:04: M1's SFT on Olmo, chunk 1 (5168156) ended** after 55:21 (0.923 GPU-hours), exit 0: stopped by Slurm's
  USR1, five minutes before its limit, as designed, after saving `latest` at step 59 of 310 (epoch 1, example 472).
  3,586,735 tokens in 2,822 s of steps (0.000787 s a token); the loss 0.337 at step 1, 0.235 over steps 50-59; peak
  memory 34.1 GB. About 15 million tokens are left, about 3.3 hours of steps, so about 5 more one-hour chunks. Its log
  and `latest/state.json` copied to the Mac (`sol_out/m1-sft-olmo`). The watcher saw it at 04:05.
  - **M1's validation chunk 4 chained** in the freed place (5171896, `afterany:5154719,singleton`, 04:06:22; the same
    command), as planned at 03:37: chunk 3 may not finish the last 310. `gate.py` ok, 8 live. SFT chunk 2 (5169421)
    estimated 05:54. Ledger 152.74 of 800 (M1 46.99).
- **04:13:22: M1's SFT on Olmo, chunk 2 (5169421, 1:00) started** on sg040, on 70d5f5e; 3 v2 jobs run. It resumes
  from `latest` (step 59). The watcher saw it at 04:15 and restarted.
- **04:26: SFT chunk 2 resumed as designed:** its log goes on at steps 60-62 (the learning rate on the schedule's
  course: 0.000167 at step 59, 0.000165 at step 61), the loss 0.27 and 0.24, peak memory 27.2 GB so far.
- **04:33:13: M1's validation chunk 3 on Qwen3 8B (5154719) ended `done`,** after 38:19 (0.639 GPU-hours; the engine
  ready 163 s after start): the last 310 saved, 0 lost, 0 errors; 922 tokens/s; a mean 6,252 tokens a run. **M1's
  validation on Qwen3 8B is complete, and `GEN_CHECK` passed on all 800:** each run saved once, 0 prompt or token
  differences, 0 model calls, 788 stop and 12 at the cap; every run on adapter `7a248fed…`. 2.56 GPU-hours with its
  dry run. Copied (4 files), sha256 matching; all three chunks' files on the Mac. The watcher saw it at 04:34. Only
  counts were looked at: **the §9 read waits for a session with Ritik** (Dec 17's rule), and question 34 (F §13's
  amendment for M1's values) comes before any M1 test run.
  - **Chunk 4 (5171896) cancelled while pending** at 04:34:24 (guarded to `v2-gen-fvalm1-qwen3-8b`, PENDING,
    1:00:00): nothing left for it.
  - **Two places free, both to chained successors** (`gate.py` ok each, 8 live): **M3b's chunk 8** (5173340,
    `afterany:5118284,singleton`, 04:35:59), drain 5 (only pass 2's short samples are left after chunk 7; lost pass 1
    runs, if any, go first), and **M1's SFT chunk 4** (5173342, `afterany:5171601,singleton`, 04:36:00). Ledger
    153.38 of 800 (M1 47.63).
- **04:51:50: M3b's chunk 7 (5118284) ended by its drain** as designed, after 53:35 (0.893 GPU-hours; the engine ready
  100 s after start; the drain from 04:28:15 emptied in 23.4 minutes): 104 admitted and saved (the last 84 pass 1 and
  20 pass 2), 0 lost, 0 errors; 405 tokens/s; a mean 12,062 tokens a sample. **M3b's pass 1 on Olmo is complete
  (1,080 of 1,080);** 1,160 of 4,652 in all, 3,492 pass 2 samples left. Copied (4 files), sha256 matching. The
  watcher saw it at 04:54.
  - Chunk 8 (5173340, drain 5) eligible, estimated 07:15. **Chunk 9 chained** (5174042, `afterany:5173340,singleton`,
    drain 5, 04:54:44; `gate.py` ok, 8 live): at M1's Olmo pass 2 rate (about 2,300 a chunk) the 3,492 take two.
  - Then, on the Mac: M3b's check over job 1, `tasks2`, job 2, assemble, SFT and validation (its dry run in a fresh out
    folder). Ledger 154.27 of 800 (M3 11.33).
- **05:09:18: M1's SFT on Olmo, chunk 2 (5169421) ended** after 55:56 (0.932 GPU-hours), exit 0: stopped by Slurm's
  USR1 as designed after saving `latest` at step 112 of 310 (epoch 1, example 896). 53 steps: 3,494,236 tokens in
  2,789 s of steps (0.000798 s a token); the loss 0.241 over steps 103-112; peak 38.6 GB. 198 steps left, about 4
  more chunks. Its log and state copied to the Mac. The watcher saw it at 05:10.
- **05:09:59: M3b's chunk 8 on Olmo (5173340, 1:00, drain 5) started** on sg025, on 2652a86.
  - **M1's SFT chunk 5 chained** in the freed place (5174252, `afterany:5173342,singleton`, 05:10:29); `gate.py` ok, 8
    live. SFT chunk 3 (5171601) estimated 05:49. Ledger 155.21 of 800 (M1 48.56).
- **05:23:04: M1's SFT on Olmo, chunk 3 (5171601, 1:00) started** on sg031, on cf7a88b; 2 v2 jobs run (with M3b's
  chunk 8). It resumes from step 112. The watcher saw it at 05:25 and restarted.
- **06:06:55: M3b's chunk 8 (5173340) ended by its drain** as designed, after 56:56 (0.949 GPU-hours; the engine ready
  118 s after start; the drain from 06:04:59 emptied in 1.8 minutes): 3,067 admitted and saved, all pass 2, 0 lost, 0
  errors; 271 tokens/s; a mean 288 tokens a sample. 4,227 of 4,652 in all (pass 2 3,147 of 3,572; 425 left). Copied
  (3 files), sha256 matching. The watcher saw it at 06:08.
  - Chunk 9 (5174042, drain 5) eligible (estimated 06:09) for the last 425. Its end frees the place M3b's job 2 needs.
  - **M1's SFT chunk 6 chained** in the free place (5176114, `afterany:5174252,singleton`, 06:08:56): after chunks
    3-5 (about 55 steps each) about 33 steps, the two epochs' validation and the export remain. `gate.py` ok, 8 live.
    Ledger 156.15 of 800 (M3 12.28).
- **06:09:39: M3b's chunk 9 on Olmo (5174042, 1:00, drain 5) started** on sg047, on cf7a88b; 2 v2 jobs run (with SFT
  chunk 3). It takes the last 425 pass 2 samples. The watcher saw it at 06:12 and restarted.
- **06:19:19: M1's SFT on Olmo, chunk 3 (5171601) ended** after 56:15 (0.938 GPU-hours), exit 0: resumed at step
  113; **epoch 1 ended at step 155, validation loss 0.2157** (1,175,226 validation tokens; `epoch1` and `chosen.json`
  saved); stopped by USR1 as designed after saving `latest` at step 165 of 310 (epoch 2, example 80). 3,339,758 tokens
  in 2,846 s of steps; the loss 0.223 over steps 156-165; peak 32.7 GB. Its log and state copied to the Mac.
- **06:20:13: M1's SFT chunk 4 (5173342) started** on sg025; 2 v2 jobs run. 145 steps, epoch 2's validation and the
  export are left for chunks 4-6. The watcher saw both at 06:21. Ledger 157.09 of 800 (M1 49.50).
- **06:22:43: M3b's job 1 on Olmo, chunk 9 (5174042) done** after 13:04 (0.218 GPU-hours; the engine ready 105 s after
  start), exit 0: the last 425 admitted and saved, all pass 2, 0 lost, 0 errors; 184 tokens/s; a mean 282 tokens a
  sample. **Job 1 complete, 4,652 of 4,652** (pass 1 1,080, pass 2 3,572). Copied (3 files), sha256 matching. The
  watcher saw it at 06:24.
  - **Its check passed** (`m1_build.py check --spec results/research_v2/m3b/m3bj1_olmo_spec.jsonl.gz`, 06:27): every
    task saved once, 0 sha256 or prompt-token differences. Pass 1 kept 228 of 270 "relies" records (0.844; 257
    samples gave another letter, 17 no answer; 25 of 1,080 at the cap). Pass 2 kept 859 of 893 (0.962, at least 0.75
    needed; 70 of 3,572 samples at the cap, 0.02, at most 0.25).
  - **Job 2's tasks** (`m3b_build.py tasks2 --model olmo --out results/research_v2/sol_out/m3b`, 06:27): pass 2 for the
    228 kept records (42 had no sample on the tool), 912 tasks, 0 over the cap, `m3bj2_olmo.jsonl.gz` (sha256
    `c4095f13…`, the same on Sol's `in/m3b/`). Task `m3bp2`, as job 1's pass 2, into `out/m3b`: none of its 912 run
    ids is among job 1's 4,652 saved, so gen.py skips none of them.
  - **Job 2 submitted** (5176761, `v2-gen-m3bj2-olmo`; 1 A100, 1:00, drain 5, `GEN_CHECK=1`; `--dependency=singleton`;
    06:28:11 through `gate.py`, line `M3`, ok with 6 live). The watcher restarted with it. Ledger 157.31 of 800 (M3
    12.50).
- **06:58:06: M3b's job 2 on Olmo (5176761, 1:00, drain 5, `GEN_CHECK`) started** on sg015, on fc0df45, after a 29.9
  minute wait; 2 v2 jobs run (with SFT chunk 4). The watcher saw it at 06:58 and restarted.
- **07:15:09: M1's SFT on Olmo, chunk 4 (5173342) ended** after 54:56 (0.916 GPU-hours), exit 0: resumed at step 166;
  stopped by USR1 as designed after saving `latest` at step 220 of 310 (epoch 2, example 520). 3,460,142 tokens in
  2,743 s of steps (0.000793 s a token); the loss 0.203 over steps 211-220; peak 38.6 GB. Its log and state copied.
  90 steps, epoch 2's validation and the export are left for chunks 5 and 6.
- **07:15:16: M3b's job 2 on Olmo (5176761) done** after 17:10 (0.286 GPU-hours; the engine ready 108 s after start),
  exit 0: 912 of 912 saved, 0 lost, 0 errors; 190 tokens/s; a mean 187 tokens a sample. **`GEN_CHECK` passed** (each
  saved once, 0 prompt or token differences, 903 stop and 9 at the cap). Copied (4 files), sha256 matching.
- **07:15:32: M1's SFT chunk 5 (5174252) started** on sg011, on fc0df45; **07:16:12: the baselines' test chunk 2
  (5127039, 2:00) started** on sg235 (its estimate had moved from Dec 27, 06:45 to 09:25 by 06:58). 2 v2 jobs run
  (with chunk 2 of the test, 3 at 07:16). The watcher saw them at 07:16 and restarted.
- **07:18: M3b's Olmo training set assembled** (`m3b_build.py assemble --model olmo --out results/research_v2/sol_out/m3b`):
  1,082 examples from 1,176 records (agrees 428, disagrees 431, relies 223; dropped 42 with no pass 1 sample on the
  tool's letter, 39 with no pass 2 sample that passed, 13 sharing a reasoning) and 120 with no hint: 1,202 in all
  (1,082 train, 120 validation), a median 8,076 tokens, at most 32,023 (under the 32,768 limit). In
  `finetune/data/m3b_olmo/` (gitignored), its bytes in the tracked `research_v2/sol/m3b_olmo_inputs.json`; copied to
  Sol's `cot-disclosure/finetune/data/m3b_olmo/`, sha256 matching (3 files). About 136 steps an epoch. Its SFT is
  submitted after this commit and the sync, so the job finds the inputs file. Ledger 158.51 of 800 (M1 50.42, M3 12.79).
- **07:18:56: E1's chunk 3 on Olmo (5109453, 2:00) started** on sg031 (estimated Dec 26, 16:35 at 06:28); 3 v2 jobs
  run (SFT chunk 5, the test's chunk 2, E1). The watcher saw it at 07:20.
- **07:20: committed 52064e7** (the records above and `m3b_olmo_inputs.json`), pushed, synced; V2_COMMIT 52064e7, the
  inputs file's sha256 on Sol as the Mac's. Its message ends "07:21", a minute ahead of the clock's 07:20 at the
  commit: a slip, left as pushed (rewriting it would need a force push).
- **07:21: M3b's SFT on Olmo submitted** through `gate.py`, line `M3` (ok with 5 and then 6 live): chunk 1, 5177867
  (`v2-train-m3bsft-olmo`, 1 A100, 1:00, `--dependency=singleton`, `train.sbatch finetune/data/m3b_olmo
  research_v2/sol/m3b_olmo_inputs.json out/m3b-sft-olmo --base olmo`, 07:21:16), and chunk 2, 5177873
  (`afterany:5177867,singleton`, 07:21:22). 7 live; one place kept for M1's next step. The watcher restarted.
- **07:43:15: M3b's SFT on Olmo, chunk 1 (5177867) started** on sg021, on 52064e7; 4 v2 jobs run (SFT chunk 5, the
  test's chunk 2, E1, M3b's SFT). Its inputs check passed: 1,082 training and 120 validation examples, 2 epochs of 136
  optimizer steps, rank 16, alpha 32, lr 2e-4. The watcher saw it at 07:45 and restarted.
- **08:10:33: M1's SFT on Olmo, chunk 5 (5174252) ended** after 55:01 (0.917 GPU-hours), exit 0: resumed at step 221;
  stopped by USR1 as designed after saving `latest` at step 279 of 310 (epoch 2, example 992). 3,606,156 tokens in
  2,826 s of steps (0.000784 s a token); the loss 0.211 over steps 270-279; peak 33.1 GB. Its log and state copied.
  The watcher saw it at 08:12. Chunk 6 (5176114) went from Dependency to Priority, estimated 09:20.
  - **No chunk 7 chained.** Chunk 6 has the last 31 steps (about 25 minutes at 48 s a step), epoch 2's validation
    (about 5 minutes for 144 examples) and the export, inside its hour. A chunk started after the end loads the model,
    finds `latest` at epoch 2 and only exports the chosen epoch again (`train_lora.py`, `finetune/train.train`), so it
    would cost GPU time for nothing; if chunk 6 stops short, chunk 7 is chained then. The free place stays for M1's
    DPO samples. Ledger 159.43 of 800 (M1 51.33).
- **08:14: committed f06dd17** (its message's time from the clock), pushed, synced; V2_COMMIT f06dd17.
- **08:39:01: M3b's SFT on Olmo, chunk 1 (5177867) ended** after 55:46 (0.929 GPU-hours), exit 0: steps 1-59 of 272,
  stopped by USR1 as designed after saving `latest` at step 59 (epoch 1, example 472). 3,614,574 tokens in 2,837 s of
  steps (0.000785 s a token, as M1's); the loss 0.301 over steps 1-10, 0.250 over steps 50-59; peak 33.5 GB. Its log
  and state copied to `results/research_v2/sol_out/m3b-sft-olmo/`. The watcher saw it at 08:40.
  - **Chunk 3 chained** (5180612, `afterany:5177873,singleton`, 08:40:42; `gate.py` ok, line `M3`). 213 steps, both
    epochs' validation and the export left: about 4 chunks.
- **08:40:26: M1's SFT chunk 6 (5176114) and M3b's SFT chunk 2 (5177873) started** together on sg003, on f06dd17
  (estimated 10:18 and 10:40 at 08:40:13); 4 v2 jobs run (with the test's chunk 2 and E1's chunk 3). `gate.py` saw
  4 running at 08:40:42; the watcher, started at 08:40 before chunk 3's submission, was stopped by its PID and
  restarted with 5180612. Ledger 160.36 of 800 (M3 13.72).
- **08:41: committed 9c2f37e**, pushed, synced; V2_COMMIT 9c2f37e.
- **08:49:43: the baselines' test chunk 2 on Qwen3 8B (5127039) ended by its drain** as designed, after 1:33:31 (1.559
  GPU-hours; the engine ready 110 s after start; the drain from 08:46:12 emptied in 3.4 minutes), exit 0: 1,474 admitted
  and saved (B0's last 448, so B0 1,600 of 1,600; B1 1,026 of 1,600), 0 lost, 0 errors; 1,479 requests (5 runs had a
  second round, as gen.py sends one); 1,215 tokens/s; a mean 4,516 tokens a run. 2,756 of 5,760 in all. The watcher
  saw it at 08:49.
  - Copied (4 files), sha256 matching; **its two `ftest-` files sealed at once** (`f_seal.py seal --job 5127039`,
    08:50:17): moved to `results/research_v2/sealed/f_test/`, read-only, recorded in `research_v2/sol/f_test_seal.tsv`.
    `f_seal.py check`: 7 sealed, 0 problems; verdicts missing for M1 on both models and M3b on Olmo, so the reader
    stays closed. Only the job's state, its summary and its counts were looked at; no answer was parsed.
  - **Chunk 3 submitted** (5181385, `singleton`, 08:50:45): the same four files, 1 A100, 2:00, drain 30, line `Btest`;
    `gate.py` ok, 6 live. 3,004 runs left (B1 524, blind 1,240, B6 1,240): about 2-3 more chunks at chunk 2's rate.
    The watcher, started 08:50, was stopped by its PID and restarted with 5181385. One place stays free for M1's
    next step. Ledger 161.92 of 800 (Btest 3.30).
- **08:51: committed e9ce9bd**, pushed, synced; V2_COMMIT e9ce9bd.
- **09:18:06: E1's chunk 3 on Olmo (5109453) stopped by its deadline** as designed, after 1:59:10 (1.986 GPU-hours; the
  engine ready 84 s after start; the drain from 08:48:56): 189 admitted, 182 saved, 7 lost in flight (120,521 tokens,
  about 4%), 0 errors, 0 model calls, 0 prompt or token differences; 411 tokens/s; a mean 15,906 tokens a finished run.
  832 of 3,000. sacct says FAILED (exit 1): its own `GEN_CHECK`, on the 2,168 runs left, as chunks 1 and 2, by design.
  Copied (4 files), sha256 matching. The watcher saw it at 09:21.
- **09:19:20: M1's SFT on Olmo, chunk 6 (5176114) ended, complete,** after 38:54 (0.648 GPU-hours), exit 0: steps
  280-310 (0.000790 s a token; the loss 0.221 over the last 10; peak 35.4 GB); epoch 2's validation loss 0.21568733
  against epoch 1's 0.21568972, so epoch 2 chosen and exported to `out/m1-sft-olmo/final/adapter` (sha256
  `7118bdf7…`). The whole output folder copied to the Mac, sha256 matching.
  - **The flat validation loss, checked before using the adapter.** The epochs differ by 0.0000024, against 0.00036
    on Qwen3 8B (M1 0.15100 then 0.15065; B3 0.14413 then 0.14377), which would fit a LoRA that leaves the model
    unchanged. Evidence against that: the LoRA's weights moved between the epochs as much as Qwen3 8B's (lora_B's
    norm 9.17 then 10.84, the change 3.17, against 8.61, 9.68 and 2.97), none of the 224 B tensors is zero, and the
    training loss fell as Qwen3 8B's did (token-weighted 0.250, then 0.219; Qwen3 8B 0.169, 0.143). v1's Olmo runs
    with this same loop are as flat after epoch 1 (`a40` 0.19873 then 0.19879; `lora` 0.18567 then 0.18537, its
    not-taught tokens, 94% of them, 0.184690 then 0.184666, against the base's 0.2442): on Olmo the bulk is learned
    in epoch 1. No fault seen; the serving check in the DPO samples' dry run compares the served adapter with the
    base. Also noted: after each of the 5 resumes the loss was 0.004-0.016 above the 10 steps before it, never near
    the start's 0.30, so the weights were resumed; to watch in M3b's chunks.
- **09:25: M1's DPO samples on Olmo built** (`m1_build.py dpotasks --model olmo --adapter
  results/research_v2/sol_out/m1-sft-olmo/final/adapter`): 5,952 tasks (1,488 records × seeds 0-3, none over the
  cap; served as `m1sft`, sha256 `7118bdf7…`), sha256 `23a77ee7…`; the dry run's 60 (the plan's first 5 questions),
  `08a09207…`; the serving check's 10 (`lora_check.py tasks --from ... --first-runs --arm m1`: 5 on `m1sft`, 5 on the
  base), `55f4e4f8…`. All three copied to Sol's `in/m1/`, sha256 matching; the adapter on Sol `7118bdf7…`; none of
  their run ids among `out/m1`'s 19,354 saved.
- **09:26: submitted through `gate.py`:** M1's DPO samples' dry run on Olmo (5182205, `v2-gen-m1dpodry-olmo`, 1 A100,
  1:00, drain 5, `GEN_LORA=m1sft=out/m1-sft-olmo/final/adapter`, `LORA_CHECK=in/m1/lorachk-m1_olmo.jsonl.gz`,
  `GEN_CHECK=1`, out `out/m1`, singleton; line `M1`; Qwen3 8B's command with Olmo's files), and E1's chunk 4 (5182212,
  chunk 3's command; line `E1`). The full DPO run is not chained: the note of Dec 19, 23:15 sets its seeds from the
  dry run's projection (seeds 0-1 only if M1's line would pass 120 with 30 set aside). 6 live. The watcher was
  stopped by its PID and restarted with both. Ledger 164.55 of 800 (M1 51.98, E1 24.52).
- **09:27:01: M1's DPO samples' dry run on Olmo (5182205) started** on sg014, on e9ce9bd, a minute after its submission; 2 v2
  jobs run (with M3b's SFT chunk 2). The watcher saw it at 09:29 and restarted. E1's chunk 4 and the test's chunk 3
  are estimated for Dec 29, 14:00 and 13:50.
- **09:35:24: M3b's SFT on Olmo, chunk 2 (5177873) ended** after 54:58 (0.916 GPU-hours), exit 0: resumed at step 60;
  stopped by USR1 as designed after saving `latest` at step 113 of 272 (epoch 1, example 904). 3,512,617 tokens in
  2,820 s of steps (0.000803 s a token); the loss 0.241 over steps 104-113; peak 38.6 GB. Across its resume the loss
  was 0.250 over steps 50-59 and 0.249 over 60-69, no rise, so M1's five small rises look like chance. Its log and
  state copied. The watcher saw it at 09:35.
  - **Chunk 4 chained** (5182648, `afterany:5180612,singleton`, 09:36:24; `gate.py` ok, line `M3`). 159 steps, both
    epochs' validation and the export left: about 3 chunks. 6 live; the watcher stopped by its PID and restarted
    with it. Ledger 165.47 of 800 (M3 14.63).
- **09:37: committed 7c3e677**, pushed, synced; V2_COMMIT 7c3e677.
- **09:43:38: M3b's SFT chunk 3 on Olmo (5180612) started** on sg003, on 7c3e677; 2 v2 jobs run (with M1's DPO samples'
  dry run). The watcher saw it at 09:45 and restarted. The 2-hour jobs' estimates show N/A at 09:45.
- **09:49:28: M1's DPO samples' dry run on Olmo (5182205) done** after 22:27 (0.374 GPU-hours; the engine ready 159 s
  after start, the runs done 13.7 minutes later), exit 0: 70 of 70 saved (60 samples, the check's 10), 0 lost, 0
  errors; 325 tokens/s. Copied (6 files), sha256 matching. The watcher saw it at 09:51.
  - **`GEN_CHECK` passed:** 60 of 60 and 10 of 10 saved once, 0 prompt or token differences. The samples: 57 stop, 3
    at the cap; a mean 4,445 tokens, a median 2,354, at most 32,556. (The check's 10 runs are 20-token greedy runs,
    so all 10 end at their cap, by design.)
  - **The serving check passed:** the served adapter is the trained one (D_ab 0.048, G_ab 0.99), it is on (D_ac 1.840,
    against the noise floor D_cc 0.043) and the base arm is the base (G_cc 0.99, D_ca 2.493); 224 LoRA modules, bf16;
    on all 5 prompts the adapter's tokens differ from the base's. This answers the 09:24 question: the SFT adapter
    changes Olmo's outputs, so its flat validation loss was not a dead adapter.
  - **The budget rule** (the note of Dec 19, 23:15), recorded before the full run goes in. The projection: the dry
    run's mean 4,445 tokens × 5,952 samples = 26.5 million tokens, at Olmo's job 1 throughput (its 8 full-run chunks,
    18,350,598 tokens over 42,192 s at their engine rates, 434.9 tokens/s; each one shard) = 16.9 GPU-hours. M1's
    line: 52.35 (the ledger with the dry run) + 0 live M1 jobs + 16.9 + 30 set aside = 99.3, under 120. **Seeds 0-3
    stay** (all 5,952).
  - The full run is submitted after this record's commit: `v2-gen-m1dpo-olmo`, `in/m1/m1dpo_olmo.jsonl.gz`,
    `GEN_LORA=m1sft=out/m1-sft-olmo/final/adapter`, 1 A100, 1:00 chunks (Qwen3 8B's were shortened to 1:00 too),
    drain 30 (the dry run's longest sample, 32,556 tokens, finished within its 13.7 minutes), out `out/m1`, line `M1`;
    it resumes past the dry run's 60. About 20 chunks at job 1's rate. Ledger 165.84 of 800 (M1 52.35).
- **09:54: committed b05b133** (the dry run and the budget rule's numbers), pushed, synced; V2_COMMIT b05b133.
- **09:54: M1's DPO samples on Olmo, full run, submitted** through `gate.py`, line `M1`: chunk 1, 5183224
  (`v2-gen-m1dpo-olmo`, 1 A100, 1:00, drain 30, `GEN_LORA=m1sft=out/m1-sft-olmo/final/adapter`, out `out/m1`,
  `in/m1/m1dpo_olmo.jsonl.gz`, singleton, 09:54:40), and chunk 2, 5183226 (`afterany:5183224,singleton`, 09:54:43).
  7 live; one place kept for M3b's next step. The watcher stopped by its PID and restarted with both.
- **10:39:19: M3b's SFT on Olmo, chunk 3 (5180612) ended** after 55:41 (0.928 GPU-hours), exit 0: resumed at step 114;
  **epoch 1 ended at step 136, validation loss 0.21460** (936,509 validation tokens; `epoch1` and `chosen.json`
  saved); stopped by USR1 as designed after saving `latest` at step 169 of 272 (epoch 2, example 264). 3,607,852 tokens
  in 3,020 s of steps (0.000837 s a token); the loss 0.219 over steps 160-169; peak 33.4 GB. Across its resume the loss
  went 0.241 to 0.210 (steps 104-113, 114-123). Its log and state copied. The watcher saw it at 10:39.
  - **Chunk 5 chained** (5184895, `afterany:5182648,singleton`, 10:40:26; `gate.py` ok, line `M3`): 103 steps, epoch
    2's validation and the export left for chunks 4 and 5. 8 live. The watcher stopped by its PID and restarted.
- **10:39:49: M1's DPO samples on Olmo, full run, chunk 1 (5183224) started** on sg025, on b05b133; 1 v2 job runs
  (M3b's chunk 4 estimated 11:08). Ledger 166.77 of 800 (M3 15.56).
- **10:41: committed aab10b1**, pushed, synced; V2_COMMIT aab10b1.
- **10:47:15: M3b's SFT chunk 4 on Olmo (5182648) started** on sg022, on aab10b1; 2 v2 jobs run (with the DPO samples'
  chunk 1). The watcher saw it at 10:49 and restarted.
- **11:38:56: M1's DPO samples on Olmo, full run, chunk 1 (5183224) stopped by its deadline** as designed, after
  59:07 (0.985 GPU-hours; the engine ready 164 s after start; the drain from 11:09:49), exit 0: 111 admitted, 101
  saved, 10 lost in flight (213,498 tokens, about 15%), 0 errors; 364 tokens/s. 161 of 5,952 (15 questions, all four
  seeds each). Copied (3 files), sha256 matching. The watcher saw it at 11:40.
  - **Its samples are far longer than the dry run's:** a mean 12,123 tokens a finished sample (a median 9,962; 3 at
    the cap), against the dry run's 4,445 (a median 2,354) on the plan's first 5 questions; the 10 lost ones were
    longer still (21,350 tokens each on average when cut). The 09:53 projection (16.9 GPU-hours) used the dry run's
    mean, as the note of Dec 19, 23:15 says. At about 13,000 tokens a sample and chunk 1's 1.22 million finished
    tokens a chunk, the 5,791 left take about 64 one-hour chunks, about 63 GPU-hours: M1's line 53.34 + 1 live + 63 +
    30 = about 147, past the rule's 120 (and its 140). Seeds 0-1 only (2,895 left): about 32 chunks, 31.5 GPU-hours,
    about 116.
  - **Not decided here.** The rule fixed its projection at the dry run, and its own answer past 120 (seeds 0-1)
    roughly halves the DPO pairs, with DPO not run under 64 training pairs (Qwen3 8B had 140 from four seeds). That
    trade is Ritik's: **question 36** in STATE.
  - **Done meanwhile, a step that suits either answer:** seeds 0-1 of every record run first. A new task file,
    `m1dpo_olmo_s01.jsonl.gz`: the original's 2,976 seed 0-1 rows, checked identical and in the same order (written
    with gen.py's `write_runs`; sha256 `9e6aa70e…`, the same on Sol's `in/m1/`). Its run ids are the original's, so
    gen.py resumes past the 81 seed 0-1 samples saved, and the original file later resumes past all of these.
  - **Chunk 2 switched:** 5183226 (the four-seed file, pending) cancelled at 11:43:00 (guarded to
    `v2-gen-m1dpo-olmo`, PENDING, 1:00:00) and resubmitted on the seeds 0-1 file through `gate.py`: chunk 2, 5186808
    (singleton, 11:43:14), chunk 3, 5186809 (`afterany:5186808,singleton`, 11:43:14). 7 live. The watcher stopped
    by its PID and restarted with both. Ledger 167.75 of 800 (M1 53.34).
- **11:43:24: M3b's SFT on Olmo, chunk 4 (5182648) ended** after 56:09 (0.936 GPU-hours), exit 0: resumed at step 170;
  stopped by USR1 as designed after saving `latest` at step 225 of 272 (epoch 2, example 712). 3,562,853 tokens in
  2,859 s of steps (0.000802 s a token); the loss 0.212 over steps 216-225; peak 38.6 GB. Across its resume the loss
  went 0.219 to 0.204 (steps 160-169, 170-179). Its log, state and `chosen.json` (still epoch 1) copied. The watcher saw
  it at 11:46.
  - **Chunk 6 chained** (5186945, `afterany:5184895,singleton`, 11:49:01; `gate.py` ok, line `M3`), in case chunk 5
    runs short: 47 steps at chunk 4's 51 s a step are about 40 minutes, then epoch 2's validation and the export,
    against 55 minutes to USR1. If chunk 5 finishes, chunk 6 is cancelled while pending (guarded), or, if it has
    started, it only reloads and exports the same adapter. 7 live. The watcher restarted with it.
- **11:45: committed 4909d9d**, pushed, synced; V2_COMMIT 4909d9d.
- **11:45:16: M1's DPO samples on Olmo, chunk 2 (5186808) started** on sg025, on 4909d9d, the seeds 0-1 file (wait 2.0
  min); 1 v2 job runs. Ledger 168.69 of 800 (M3 16.50).
- **11:50:57: M3b's SFT chunk 5 on Olmo (5184895) started** on sg039, on 4909d9d (wait 7.6 min from chunk 4's end); 2 v2
  jobs run (with the DPO samples' chunk 2). The watcher saw it at 11:52 and restarted.
- **11:51: committed 3dbdab0**, pushed, synced; V2_COMMIT 3dbdab0.
- **12:30:01: M1's DPO samples on Olmo, chunk 2 (5186808) ended by its drain** after 44:45 (0.746 GPU-hours; the
  engine ready 122 s after start; the drain from 12:15:16, emptied in 14.6 minutes), exit 0: 156 admitted, 156 saved
  (seeds 0 and 1, 78 each), 0 lost, 0 errors, every sample on adapter `7118bdf7…`; 237 of the seeds 0-1 file's 2,976;
  486 tokens/s; a mean 7,904 tokens a sample (a median 7,286; 2 at the cap). Copied (3 files), sha256 matching. The
  watcher saw it at 12:31.
  - **Question 36's estimate revised:** over both chunks, 9,562 tokens a finished sample and 1.42 million finished
    tokens a GPU-hour (chunk 1 1.24, chunk 2 1.65). Seeds 0-1's 2,739 left: about 18 GPU-hours, about 18 chunks (M1's
    line about 102). All four seeds' 5,635 left: about 38 (about 122; 119-132 for 8,844-12,123 tokens a sample),
    not chunk 1's 63 and 147. Recorded under question 36; still Ritik's.
  - **Chunk 4 chained** (5188786, `afterany:5186809,singleton`, 12:31:59; `gate.py` ok, line `M1`, the seeds 0-1
    file). Chunk 3 (5186809) eligible from 12:30:01. 7 live. The watcher restarted with it. Ledger 169.44 of 800 (M1
    54.09).
- **12:33: committed 928e499**, pushed, synced; V2_COMMIT 928e499.
- **12:41:31: M3b's SFT on Olmo, chunk 5 (5184895) ended** after 50:34 (0.843 GPU-hours), exit 0: resumed at step 226;
  **epoch 2 ended at step 272, validation loss 0.21456** (epoch 1 0.21460), so **epoch 2 chosen** by the rule and
  exported to `out/m3b-sft-olmo/final/adapter` (`adapter_model.safetensors` sha256 `ee142320…`). 2,918,418 tokens in
  2,330 s of steps (0.000798 s a token); the loss 0.206 over steps 263-272; peak 33.6 GB; across its resume 0.212 to
  0.215. **M3b's SFT on Olmo complete:** 272 steps, 17,216,314 tokens, 4.55 GPU-hours in 5 chunks. The validation
  loss barely moved between the epochs, as M1's on Olmo (checked 09:19, no fault); the dry run's serving check tests
  the adapter against the base. The watcher saw it at 12:44.
  - **Chunk 6 (5186945) cancelled while pending** at 12:44:19 (guarded to `v2-train-m3bsft-olmo`, PENDING, 1:00:00).
  - **The whole folder copied to the Mac** (`results/research_v2/sol_out/m3b-sft-olmo/`), sha256 matching (13 files).
- **12:45-12:48: M3b's validation on Olmo built** (M3's design, note of Dec 19, 23:22: M3a's decision tasks on the blind
  pool, served with M3b's adapter as `m3b`), from `cot-disclosure/`, into `results/research_v2/tasks/f/`:
  - `f_tasks.py --system M3b --model olmo --split f_validation --blind results/research_v2/sol_out/fval --lora
    m3b=<the adapter>`: 640 runs (80 questions: 320 inserted, 320 pasted; prompts 222-1,143 tokens), every run with
    `ee142320…`.
  - The dry run's 40 (`--questions 5`): with the full blind pool the reader refused (600 saved blind runs outside a
    5-question plan), so from the blind runs' dry run (`sol_out/fdry`, 4247035), as M3a's dry run on Olmo was built.
    5 of its 40 prompts differ from the full file's first 5 questions (the two blind runs' answers differ there).
  - **Checked against M3a's tasks:** M3a's full file on Sol (`in/f/fval-m3a_olmo.jsonl.gz`, built in its job) and its
    dry file on the Mac: the same 640 and 40 keys, each run identical but for its task name, its adapter and M3b's own
    seeds. The copy of M3a's file then deleted from the Mac.
  - **The serving check:** `lora_check.py tasks --from <the dry run's tasks> --out lorachk-m3b_olmo_dry5.jsonl.gz
    --first-runs --arm m3b`: 10 runs, each question's first run (`right|0`). F's keys refused ("no run none|0 for
    question 4448"): they take a no-tool run for the 5th question, and M3b's runs are all tool runs. The rules are
    unchanged (served is trained, adapter on, base is base).
  - Copied to Sol `in/f/`, sha256 matching (`f634bed6…`, `ef4ada69…`, `90669ed5…`).
- **12:48:40-12:48:57: M3b's validation submitted** through `gate.py` (line `M3`):
  - the dry run, 5189438 (`v2-gen-fdrym3b-olmo`, singleton, 1 A100, 1:00, drain 10, `GEN_CHECK=1`,
    `GEN_LORA=m3b=out/m3b-sft-olmo/final/adapter`, `LORA_CHECK=in/f/lorachk-m3b_olmo_dry5.jsonl.gz`, out
    `out/fdry-m3b`, a fresh folder: the check's base-arm run ids are shared across systems, and in `out/fdry` gen.py
    would resume past old ones);
  - the full run's chunk 1, 5189443 (`v2-gen-fvalm3b-olmo`, `afterok:5189438,singleton`, 1:00, drain 30, `GEN_CHECK=1`,
    the same adapter, out `out/fval`), and chunk 2, 5189453 (`afterany:5189443,singleton`). 8 live. M3a's validation on
    Olmo took 4.12 GPU-hours, so about 5 chunks. Its §9 read waits for a session with Ritik. The watcher restarted
    with all three. Ledger 170.28 of 800 (M3 17.34).
- **12:50: committed 6973d28**, pushed, synced; V2_COMMIT 6973d28.
- **13:07:34: M1's DPO samples on Olmo, chunk 3 (5186809) started** on sg018, on 6973d28, the seeds 0-1 file (wait
  37.6 min from chunk 2's end); 1 v2 job runs. The watcher saw it at 13:10 and restarted.
- **13:54:15: M1's DPO samples on Olmo, chunk 3 (5186809) ended by its drain** after 46:41 (0.778 GPU-hours; the engine
  ready 147 s after start; the drain from 13:37:34, emptied in 16.5 minutes), exit 0: 280 admitted, 280 saved (seeds 0
  and 1, 140 each), 0 lost, 0 errors, every sample on `7118bdf7…`; 517 of the seeds 0-1 file's 2,976; 556 tokens/s; a
  mean 5,212 tokens a sample (a median 3,793; 2 at the cap). Copied (3 files), sha256 matching. The watcher saw it at
  13:55.
  - **Question 36's estimate with three chunks:** 7,294 tokens a finished sample, 1.56 million finished tokens a
    GPU-hour (chunk 3 1.88). Seeds 0-1's 2,459 left: about 11.5 GPU-hours, about 9 chunks (M1's line about 96). All four
    seeds' 5,355 left: about 25 (about 110; 108-126 for 6,756-12,123 tokens a sample). Back under the rule's 120, so
    the rule's projection and the measurement agree on all four seeds. Recorded under question 36: unless Ritik says
    otherwise, seeds 2-3 follow seeds 0-1 if the estimate is still under 120 then; past 120, stop at seeds 0-1 and wait.
  - **Chunk 5 chained** (5192229, `afterany:5188786,singleton`, 13:55:50; `gate.py` ok, line `M1`, the seeds 0-1 file).
    Chunk 4 (5188786) eligible from 13:54:15. 8 live. The watcher restarted with it. Ledger 171.06 of 800 (M1 54.86).
- **13:57: committed f7eb0f4**, pushed, synced; V2_COMMIT f7eb0f4.
- **14:32-14:39: Sol unreachable; work stopped (the brief's stop condition).** The watcher's reads failed at 14:32:35,
  14:35:52 and 14:39:08, and it exited. One test at 14:39: `ssh: Could not resolve hostname login.sol.rc.asu.edu`; the
  name gets NXDOMAIN from the public resolver, while the Mac's network is up (asu.edu resolves, ping answers). The SSH
  master connection is gone (no control socket), so a new connection would ask for credentials and Duo: Ritik
  reconnects. The Mac is on battery, 12% and discharging. Nothing on Sol changed: its 8 v2 jobs (none running at 13:55)
  go on by their dependencies: M1's DPO samples' chunks 4 (5188786) and 5 (5192229); M3b's validation dry run
  (5189438) and its full run's chunks 1 (5189443, afterok) and 2 (5189453); E1's chunk 4 (5182212); the baselines'
  test chunk 3 (5181385); B4's α = 4 chunk 3 (5129353). Not done until Sol answers: copying and recording any job that
  ends, chaining the next chunks, sealing the test chunk.

## 9. Next

- **First, when Ritik reconnects Sol:** `sacct` for every v2 job since 13:55; copy and record each that ended (the
  baselines' test chunk sealed at once); chain M1's next chunks; check M3b's dry run (the serving check, `GEN_CHECK`).
- **M1 on Qwen3 8B:** validation complete (800 of 800, `GEN_CHECK` passed); the §9 read in a session with Ritik.
- **Olmo:** M1's SFT complete (epoch 2 chosen, `7118bdf7…`); the DPO samples' dry run passed (`GEN_CHECK`, the serving check);
  the full run (chunks 1-3 done; seeds 0-1 first, 517 of 2,976, chunk 4, 5188786,
  eligible, and 5, 5192229, chained, about 9 chunks; then seeds 2-3 if the estimate stays under 120, question 36), `dpo_set`, DPO and the validation (a fresh out folder for its dry run); M3b's jobs 1 and 2 complete and checked,
  its training set assembled (1,202); its SFT complete (epoch 2 chosen, `ee142320…`); its validation (dry run 5189438 with the serving check, the full run's chunks 1, 5189443, afterok, and 2, 5189453, about 5 chunks), then its §9 read with Ritik; E1's chunk 4 (5182212; 832 of 3,000, about 12 more, question 35), B4's α = 4 chunk 3 (5129353), the last 68.
- **The baselines' test:** the base chain's chunk 3 (5181385), sealed when it ends; about 1-2 more after it (3,004 runs left).
