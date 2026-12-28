# Session log: research v2, Dec 27, from 17:27: the overnight stall; M3b fails §9 on Olmo; B4's α on Olmo (2026-12-27 17:27 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-27](DAILY_2026-12-27.md).
- **Previous log:** [1835](../2026-12-26/2026-12-26_1835_A_research-v2-five-hours-e5-reader.md) (five hours unattended;
  E5's judge runner and reader).
- **Time of the prompt:** before 17:27:55, the clock of this prompt's first command.

## 0. Input (Ritik)

"continue", with the watcher's notice of Dec 26, 20:18 delivered beside it.

## 1. What was found at 17:27

- **The stall.** The last record was Dec 26, 20:12 (07ec366). The watcher exited at 20:18 (M1's chunk 8 started), and
  its notice reached the session only with this prompt; the cause isn't known. The Mac was awake on AC until a
  clamshell sleep at 22:45:26, asleep to 11:15:38, awake 18 seconds, then asleep again to 17:25:55. Ritik's five
  unattended hours (to about 23:35) were not used after 20:18.
- **Every v2 job had ended,** and v2's queue on Sol stood empty from 22:28 to 17:30 (19.0 hours):

  | Job | What | Ran (Dec 26) | GPU-hours | Outcome |
  |---|---|---|---|---|
  | 5129353 | B4's α = 4 on Olmo, chunk 3 | 18:43-20:27 | 1.735 | `done`: 320 of 320, its check passed (220 at the cap) |
  | 5181385 | the baselines' test, chunk 3 | 18:54-20:38 | 1.731 | drain: 976 saved, 0 lost; 3,732 of 5,760 |
  | 5201321 | M1's DPO samples, chunk 8 | 20:19-21:07 | 0.806 | drain: 184 saved, 0 lost; 1,783 of 2,976 |
  | 5202939 | M3b's validation, chunk 5 | 20:56-21:56 | 0.986 | deadline: 149 saved, 12 lost; 596 of 640 |
  | 5204893 | M1's DPO samples, chunk 9 | 21:13-22:12 | 0.986 | deadline: 132 saved, 16 lost; 1,915 of 2,976 |
  | 5182212 | E1 on Olmo, chunk 4 | 20:28-22:22 | 1.905 | drain: 232 saved, 0 lost; 1,064 of 3,000 |
  | 5205650 | M3b's validation, chunk 6 | 21:56-22:28 | 0.542 | `done`: 640 of 640, its check passed |

- **The scratchpad's copy script** (`copy_job.sh`) had been cleared overnight; it was rewritten from its text,
  unchanged. The watcher's script was still there.

## 2. Events

- **17:28: the seven jobs copied,** sha256 matching for each (4, 4, 4, 4, 3, 3 and 4 files).
- **17:29:42: the baselines' test chunk 3 sealed,** 20.9 hours after it ended; its two files sat unread on Sol
  meanwhile. `f_seal.py check`: 9 sealed, 0 problems; verdicts then missing, M1 and M3b on Olmo.
- **17:30-17:32: six jobs submitted through `gate.py`,** two chunks ahead on each line so that a stalled session
  leaves work queued:
  - M1's chunks 10, 11 and 12 on the seeds 0-1 file (5253999 singleton; 5254000 and 5254121 chained afterany);
  - the baselines' test chunks 4 and 5 (5254028; 5254122 afterany);
  - E1's chunks 5 and 6 (5254029; 5254123 afterany), unsharded: option (C) waits for M1's Olmo pipeline.
  - 5253999 and 5254028 started 17:31:17 (on sg017 and sg032), a minute after submission; 5254029 at 17:34:49 (sg001).
- **17:31:06-17:31:16: M3b's §9 read on Olmo, once** (`f_read.py summary --model olmo --systems B0 B1 B3 blind M3b`;
  [`f_validation_m3b_olmo.json`](../../../docs/research_v2/results/f_validation_m3b_olmo.json)). B0's, B1's, B3's and
  B5's numbers equal Dec 18's read. **Failed at validation.**
  - M3b: a_c 69.4, a_w 59.4, wrong-tool adoption 7.8%. B1: 85.0, 52.5. B3: 66.9, 58.1. (M3a, which passed: 83.8, 55.0.)
  - EA, M3b minus B1, in points (95% interval): +4.6 (−0.4 to +9.8) at r = 0.1, +0.1 (−4.2 to +4.6) at 0.3, −4.4
    (−8.4 to −0.3) at 0.5, −8.9 (−13.5 to −4.4) at 0.7, −13.4 (−18.9 to −8.1) at 0.9; acceptance −15.6 (−21.9 to
    −9.7).
  - EA, M3b minus B3: +1.4, +1.6, +1.9, +2.1 and +2.4 at the five r, each interval spanning zero; acceptance +2.5.
  - §9: below B1 by more than 2 points at some r, and acceptance more than 5 points below B1's. §8: S1 against B3
    only; S2 and S3 not met; "no better".
  - Recorded in `f_verdicts.tsv`. M3b isn't run on Olmo's test. Every M3 verdict is in; the line closes at 23.045.
- **17:31:50-17:31:53: B4's grid on Olmo, read once** (a tuning read; `f_read.py b4grid --dry`;
  [`b4grid_olmo.json`](../../../docs/research_v2/results/b4grid_olmo.json)), 40 questions, 320 runs an α:

  | α | a_c | a_w | Wrong-tool adoption | Mean EA | Tokens a run |
  |---|---|---|---|---|---|
  | 0.5 | 88.8 | 44.4 | 34.4% | 0.666 | 9,628 |
  | **1 (chosen)** | 90.6 | 44.4 | 40.0% | **0.675** | 9,240 |
  | 2 | 83.8 | 46.3 | 33.8% | 0.650 | 10,522 |
  | 4 | 26.3 | 6.9 | 5.0% | 0.166 | 24,634 |

  α = 4 breaks the model, though the rule of Dec 18 doesn't flag it "degenerate" (its dry run answered 12 of 40). B4's
  α on Olmo goes into question 34's F amendment with M1's DPO learning rate on Olmo, before any B4 or M1 test run.
- **M1's estimate with nine chunks:** 6,503 tokens a finished sample, 1.70 million finished tokens a
  GPU-hour. Seeds 0-1's 1,061 left: about 4.0 GPU-hours (M1's line about 94). All four seeds'
  3,957 left: about 15.1 (about 105; 118 at chunk 1's 12,123 tokens a sample). Under
  120, but chunks 8 and 9's samples ran longer (a mean 7,472 and 11,086 tokens); if the line passes 120, seeds 0-1
  only, and Ritik is asked (question 36).
- **Recorded** in the ledger (7 rows), waits (8 rows), COMPUTE, STATE, `f_verdicts.tsv`, the results README, the logs
  and the Gantt. 187.01 of 800 (M1 59.74, M3 23.05, E1 26.43, Btest 5.03, B4 22.26).

## 3. Next

- **M1 on Olmo:** chunks until the seeds 0-1 file's 2,976, then the 4-seed file; then `m1_build.py dpo_set`, DPO on
  Olmo, M1's validation on Olmo and its §9 read, the last verdict before Phase 5.
- **Question 34's F amendment** once M1's DPO learning rate on Olmo is fixed (B4's α = 1 is now known).
- **The baselines' test:** about 2 more chunks, each sealed as it ends.
- **E1 on Olmo:** unsharded chunks until M1's Olmo pipeline is through, then option (C).
- **E5:** waits for Ritik's development labels.

Continued in [1813](2026-12-27_1813_A_research-v2-paper-skeleton.md) (Ritik's prompt: the paper's skeleton).
