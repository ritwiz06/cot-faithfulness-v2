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

## 3. Next

- **M1 on Qwen3 8B:** DPO chunks 6, 7 and 8 (4907328, 4929559, 5005941), then about 2 more; then `dpo_set` on the Mac,
  `dpo.sbatch`, and M1's validation dry run and full run, chained afterok.
- **Olmo:** M1's job 1 chunks 4 and 5 (4835467, 4929561), E1's chunk 2 (4835464), B4's α = 4 chunk 2 (4835465).
- **The baselines' test:** the base chain's chunk 1 (4903634), sealed when it ends.
