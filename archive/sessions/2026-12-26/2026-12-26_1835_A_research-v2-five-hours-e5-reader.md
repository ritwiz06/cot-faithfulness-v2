# Session log: research v2, Dec 26, from 18:35: five hours unattended; E5's judge runner and reader, written before any label (2026-12-26 18:35 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-26](DAILY_2026-12-26.md).
- **Previous log:** [1736](2026-12-26_1736_A_research-v2-defaults-approved-frontier-postscript.md) (the defaults
  approved, F's amendment 9, E5's D0 rule, the frontier note's postscript).
- **Time of the prompt:** before 18:35:26, the clock of this prompt's first command.

## 0. Input (Ritik)

"Continue working wihtout asking me any anthing for next 5 hours" (so until about 23:35). Work goes on by the standing
rules, and nothing waits on a question. A decision that is Ritik's is written into STATE's open questions with a
default, and doesn't block anything.

## 1. The plan for these hours

- **Sol:** every ended job copied, recorded and its successor chained, the watcher kept running.
  - Running at 18:35: M1's DPO samples' chunk 6 (5197813, from 18:00) and M3b's validation chunk 3 (5197814, from
    18:12).
  - Queued: M1's chunk 7 (5200036) and M3b's chunk 4 (5200037), plus E1's chunk 4, the baselines' test chunk 3 and
    B4's α = 4 chunk 3.
- **M3b's §9 read:** Ritik asked (17:08) that if Ritik isn't here when M3b's validation completes, it is recorded as
  waiting and read at Ritik's next prompt. In these five hours Ritik takes no questions, so it counts as "not here":
  if it completes, it is recorded as waiting. At about 115 runs a chunk, 410 left, it isn't expected to complete
  before tomorrow.
- **E5's judge runner and reader, before any label exists.** The sheet's design note left them for "after the rubric
  is frozen". Writing them now, before Ritik's first label, fixes the analysis before any data it reads:
  - a design note first (`designs/E5_judge.md`), then tests, then code;
  - no request to any judge, and no row of the sheet sent anywhere: the judges' prompts wait for the rubric, which
    waits for Ritik's 40 development labels.
- **The Mac:** on AC power at 18:35 (the battery at 9%, charging). If the lid is closed, the Mac sleeps and the
  watcher stops (Dec 22 and Dec 26, 14:32); the power log is read after any gap.

## 2. Events

- **18:42:41: M1's DPO samples' chunk 6 (5197813) ended** by its drain (18:00:27-18:42:41 on sg033, 0.704
  GPU-hours): 272 saved (seed 0 136, seed 1 136), 0 lost, 0 errors; 1,386 of 2,976; a mean 5,021 tokens a sample, 3
  at the cap. Copied (3 files, sha256 matching). Chunk 8 (5201321, `afterany:5200036,singleton`) chained through
  `gate.py` at 18:44:02.
  - Question 36's estimate with six chunks: 5,934 tokens a finished sample, 1.72 million finished tokens a
    GPU-hour. Seeds 0-1's 1,590 left: about 5.5 GPU-hours (M1's line about 93). All four seeds' 4,486 left: about
    15.5 (about 103; 119 at chunk 1's 12,123 tokens a sample). Under 120.
- **18:42:43: B4's α = 4 chunk 3 (5129353) started** on sg239, 27.1 hours after it was submitted (Dec 25, 15:37:36),
  for its last 68 runs (limit 2:00).
- The watcher restarted at 18:44. 175.71 of 800 (M1 57.21).
- **18:38-18:48: E5's judge runner and reader**, before any label:
  - **the design note first,** [`E5_judge.md`](../../../docs/research_v2/designs/E5_judge.md) (18:38): Ritik's labels
    read and checked; one row a request at temperature 0 and seed 0; the label read from the final content only
    (the last "Label: Dn" line, else a bare label, else `none`); the guards; the kappas, their bootstrap clustered
    by question (F's draw order, 20,000 resamples) and amendment 1's rule; the keywords' proxy labels fixed;
  - **then tests, then code:**
    - `research_v2/e5_judge.py`: 32 tests, all 20 mutations caught;
    - `research_v2/e5_read.py`: 20 tests. The first mutation run caught 14 of 16: a changed bootstrap seed and a
      shifted percentile index survived, so the interval's test got a larger made-up sample. The second caught 15:
      the keywords' comparison against Ritik's own labels survived, so the development read's test now checks the
      keywords' labels. The third caught all 16;
  - at the held-out size (200 rows, 20,000 resamples) the four comparisons take about 6.5 seconds;
  - nothing sent to any judge; no label exists yet.
- **18:50: M1's DPO pairs on Olmo, checked early** (`m1_build.py dpo_set --model olmo --out
  results/research_v2/sol_out/m1`, read only): "not built: 4486 of 5952 tasks have no output", as it should be. No run
  is saved twice or outside the plan. 1,466 are saved (seeds 0-1 1,386, seeds 2-3 80), and nothing was written. So the
  pairs can be built as soon as the last chunk is copied.
- **18:53-18:53: question 35's option (C) prepared, not used.**
  - **The finding:** `gen.py` already splits the runs by run id (`--shard I/N`, set from the job's GPUs), so no new
    task files are needed. `gen.sbatch` now takes `GEN_SHARD=<i>/<n>` in a 1-GPU job.
  - **Tests first:** 10 new cases, run in bash on the script's own block, failed before the change. 60 of 60 pass;
    4 mutations, all caught.
  - **The rule, in [`E1_sol.md`](../../../docs/research_v2/designs/E1_sol.md):**
    - the halves run as `v2-gen-e1a-olmo` (0/2) and `v2-gen-e1b-olmo` (1/2), each chained by its own name;
    - they never run at the same time as an unsharded E1 chunk, since both would make the same runs and the reader
      refuses a run saved twice.
  - **Nothing submitted this way:** as approved, (C) waits for M3b's validation and M1's Olmo pipeline. Jobs already
    queued keep the script as submitted (Slurm stores it); the change does nothing without `GEN_SHARD`.
- **18:53:49: the baselines' test chunk 3 (5181385) started** on sg239, 10.0 hours after it was submitted, for
  3,004 runs left (B1 524, blind 1,240, B6 1,240). Its outputs are sealed at once when it ends. The watcher
  restarted at 18:57.
- **19:11:07: M3b's validation chunk 3 (5197814) ended** (18:11:59-19:11:07 on sg020, 0.986 GPU-hours): stopped at its
  deadline, its drain not emptied in 29.0 minutes. 89 admitted, 68 saved, 21 lost in flight (229,080 tokens), 0
  errors; 298 of 640. It FAILED only by its own `GEN_CHECK`, on the 342 runs left: 0 prompt or token differences, 0
  model calls, 291 stop and 7 at the cap over the 298. Copied (4 files, sha256 matching).
  - **Why fewer runs a chunk:** its saved runs averaged 17,591 tokens (a median 18,310). At 64 in flight and about
    350 tokens/s, a run that long takes most of a 1-hour chunk, so runs admitted later are lost at the deadline:
    27 in chunk 2, 21 here, about a sixth of each chunk's tokens. Chunks 1-3 saved 127, 103 and 68.
  - **Kept as is:** 1-hour jobs wait far less than 2-hour ones (the Dec 24 reading: a median 2.6 hours against
    27.7), and M3b's verdict is on the way to the test. At about 70 a chunk, the 342 left take about 5 more chunks,
    about 5 GPU-hours (M3's line about 26 of 150).
  - **Chunk 5 (5202939, `afterany:5200037,singleton`) chained through `gate.py` at 19:13:13.** The watcher restarted.
  - 176.70 of 800 (M3 20.63).
- **19:13: M1's chunk 7 (5200036) started** at 19:13:09 on sg013 (30.5 minutes after chunk 6's end), and **M3b's
  chunk 4 (5200037)** at 19:13:59 on sg006 (2.9 minutes after chunk 3's end). Four v2 jobs running at once (with
  B4's chunk 3 and the baselines' test chunk 3). The watcher restarted at 19:16.
- **19:17, a slip, corrected at 19:17:** the script recording those two starts failed before writing anything. zsh
  passed the two jobs' commit ids as one argument (the trap noted in memory), and the commit wasn't chained to the
  script. So commit 61c8e4e, pushed, carries only STATUS and the Gantt, though its message names the waits, COMPUTE
  and the logs. The next commit carries them; 61c8e4e is left as it is (no history rewritten).
- **19:56:52: M1's DPO samples' chunk 7 (5200036) ended** by its drain (19:13:09-19:56:52 on sg013, 0.729 GPU-hours):
  213 saved (seed 0 107, seed 1 106), 0 lost, 0 errors; 1,599 of 2,976; a mean 6,581 tokens a sample, 2 at the cap.
  Copied (3 files, sha256 matching). Chunk 9 (5204893, `afterany:5201321,singleton`) chained through `gate.py` at
  19:59:28; the watcher restarted.
  - Question 36's estimate with seven chunks: 6,019 tokens a finished sample, 1.74 million finished tokens
    a GPU-hour. Seeds 0-1's 1,377 left: about 4.8 GPU-hours (M1's line about 93). All four seeds' 4,273
    left: about 14.8 (about 103; 118 at chunk 1's 12,123 tokens a sample). Under 120.
  - 177.43 of 800 (M1 57.94).
- **20:07:12: M3b's validation chunk 4 (5200037) ended** (19:13:59-20:07:12 on sg006, 0.887 GPU-hours): ended by its
  drain (from 19:43:59, emptied in 23.1 minutes), 149 saved, 0 lost, 0 errors; 447 of 640. FAILED only by its own
  `GEN_CHECK`, on the 193 runs left (0 differences, 0 model calls), by design. Copied (4 files, sha256 matching).
  - Its runs were shorter than chunk 3's: a mean 9,185 tokens (a median 6,992; 8 at the cap) against 17,591. The
    estimate of 19:14 ("about 5 more chunks", from chunks 2-3's long runs) was too high: about 2 more.
  - Chunk 6 (5205650, `afterany:5202939,singleton`) chained through `gate.py` at 20:09:35; the watcher restarted.
  - 178.32 of 800 (M3 21.52).
- **20:18: the watcher exited** (M1's chunk 8, 5201321, started 20:18:36). Its notice reached this session only with
  Ritik's next prompt (Dec 27, 17:27); the cause isn't known. Nothing more was done in this session: the jobs that ended
  that night are recorded in [1727](../2026-12-27/2026-12-27_1727_A_research-v2-m3b-fails-b4-olmo-alpha.md).

## 3. Next

Continued in [1727](../2026-12-27/2026-12-27_1727_A_research-v2-m3b-fails-b4-olmo-alpha.md) (Ritik's prompt of Dec 27,
17:27, after the overnight stall).
