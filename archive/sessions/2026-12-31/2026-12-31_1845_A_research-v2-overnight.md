# Session log: research v2, Dec 31 evening to Jan 1: ten hours on Ritik's standing rules (2026-12-31 18:45 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-31](DAILY_2026-12-31.md).
- **Previous log:** [0718](2026-12-31_0718_A_research-v2-e10-read.md) (Dec 31: E10 read; Ritik's day; every course
  account; E11 read once, "E10's split, in the same weights"; the 18:00 summary at its top).
- **Time of the prompt:** 18:45 (the clock at the first command after it, 18:44:49).

## Summary of the ten hours (written late: Jan 1, 14:24)

Due at about 04:45 on Jan 1. The session stopped waking at 21:48 on Dec 31, so this was written after Ritik's
"Continue" (Jan 1, 14:18). Only the first three hours were worked (§2-§16); §17 covers the gap.

**Results**
- **M1 on Olmo failed at validation** (read once, 20:41; §9). Trained by M1, Olmo keeps a right answer less often than
  prompted B1 does (a_c 70.6 against 85.0; the gate allows a drop of 5), and at r = 0.9 it scores 12.5 points below B1
  [−17.4, −7.9]. Against B3 no interval excludes zero. So no M1 seeds are trained on Olmo, and its test plan is withdrawn.
- **F's test seal is open:** that was the last verdict missing.
- **Qwen3 8B's Phase 5 test, read once** (20:49; §10). **H2 holds:** B3 beats B1 by 14.3 points at r = 0.1 [+10.0,
  +18.7] and loses by 17.7 at r = 0.9 [−22.7, −12.9]. H1 has no reading there, since no method passed validation. H3
  shows no difference. In the exploratory frontier test none of the 9 rules passes.
- **The paper's drafts, Tables 2 and 4, and Figures 1, 2, 4, 5 and 6** carry both reads (§9, §10, §12).

**Olmo's progress, counts only**

| | At 18:45, Dec 31 | At the last job's end (Jan 1, 11:49) |
|---|---|---|
| M1's validation | 345 of 800 | 800 of 800, read |
| B4's test runs | 20 of 1,600 | 662 |
| B3's | 0 of 1,600 | 244 |
| B2's | 0 of 1,600 | 266 |
| The base chain (B0, B1, B6, blind) | 290 of 5,760 | 665 (blind 285 of 1,280) |
| E1 | 1,589 of 3,000 | 2,794 |

**Budget:** 218.00 of 800 GPU-hours at the start, 241.73 at the end.

**Decided without Ritik, for review**
- **STATE 44.1:** B4's, the base chain's and B3's Olmo test runs go as two halves side by side (B2's too, from its first full chunk).
- **STATE 44.2:** the base chain runs its blind file first, because M3a's Olmo test tasks are built from those runs.
  The runs themselves are unchanged in both cases.

**What went wrong**
- **About 15 hours of Sol time unused** (§17): no notice woke the session after 21:48, and most chains had only the
  running chunk in place.
- Smaller, all fixed: one commit had 2 broken links (6f44a683); two ledger notes named the wrong replaced jobs (§14); a
  typed time in STATE (9be01ece); "15 source rows" in §12 was 12.

**Waiting for Ritik**
1. STATE 44.1 and 44.2.
2. The paper's text on M1 on Olmo (§12's list).
3. Table 4 prints H3's means as proportions (0.738) beside cells in points. Should they be points too?
4. The 14 points in [0718](2026-12-31_0718_A_research-v2-e10-read.md)'s summary.

## 0. Input (Ritik)

"continue working for next 10 hours, no questions asked, i am afk" (read after 18:37, the last clock reading
before it; STATE question 44). So: work until about 04:45 on Jan 1, ask nothing, and decide what isn't covered by
the option that best keeps the pre-registrations and the read-once rules, recorded in STATE as "decided
autonomously at HH:MM, for Ritik's review" (question 41's rule).

## 1. The plan, from STATE (questions 41, 43 and 38)

- **Sol, by F_runs' order:** M1 on Olmo's validation halves chained until 800; then release the three held Olmo test
  jobs (5629397, 5629401, 5629403) and M1's §9 read with the DPO note; if M1 passes, its seeds 1-2 by option (a), at
  most 60 GPU-hours. Olmo's test chains (B4 now; the base chain, B3 and B2 after the release) sealed unread, chunk by
  chunk. E1 on Olmo kept going. New jobs on the highest fair-share account (`gate.py --account auto`).
- **If the seal opens** (M1 on Olmo's verdict is the last): Qwen3 8B's test runs are all in and sealed (the base
  chain 5,760, B3 1,600), so its Phase 5 read runs once by F_runs' order: `f_read.py test`, Table 4, then
  `frontier_test.py --test`. Olmo's waits for its own test runs, M3a's included (built from the sealed blind runs
  once the seal opens).
- **The Mac:** light work only, commit, push and sync after each milestone, and a summary at the top of this log at
  the end.

## 2. M1's half b chunk ends; B4's chunk 2 chained (18:54-18:56)

- **The watcher (18:54):** 5630233 (M1's half b, third chunk) left the queue at 18:51:40, ended by its drain before the
  hour (FAILED by its own check, runs left, as a chunk must): 143 admitted, 143 saved, 71 not admitted, 0 lost, 0
  errors, 448.8 tokens/s. Shard b: 323 of 394 saved, so the running 5631935 should finish it. Shard a: 165 of 406
  before the running 5629856 (ends about 19:01); the chained 5631933 should finish it. Fetched, sha256 matching.
- **The freed place:** B4's test chunk 2 on Olmo, **5634686** (`afterany:5633659,singleton`; CSE 572 at 0.726627), by
  F_runs' order: M1 needs no third chain, E11 is done, Olmo's test chains are next.
- **A helper for the budget lines** (the scratchpad's `refresh_costs.py`): from the ledger it rewrites COMPUTE's
  total and its M1, Btest and E1 cells (each at its own decimals), the §9 stub and draft, FIGURES' 6b line and
  STATE's budget line, and redraws Figure 6. 218.84 of 800; M1 75.00; M1 on Olmo 55.51 so far.


## 3. E1's chunk 7 and M1's half a chunk end; two chained (18:58-19:02)

- **The watcher (18:58):** 5629404 (E1 on Olmo, chunk 7, CSE 579) ended at 18:56:38 by its check, runs left: 261
  saved, 1,150 not admitted, 0 errors, 466.6 tokens/s; E1 at 1,850 of 3,000. 5629856 (M1's half a, second chunk, CSE
  572) ended at 18:58:32 the same way: 87 saved, 154 not admitted, 0 lost, 0 errors, 385.2 tokens/s; shard a at 252 of
  406, shard b 323 of 394. Both fetched, sha256 matching. E1's chunk 8 (5629406) and M1's half a (5631933) started on
  their afterany.
- **The two places, by F_runs' order:** shard a's 154 left are more than one hour-long chunk saves at Olmo's rate
  (87-129 a chunk so far), so **M1's next half a, 5634819** (`afterany:5631933,singleton`); then Olmo's test chains
  before E1: **B4's test chunk 3, 5634821** (`afterany:5634686,singleton`). Both 18:59 through `gate.py --account
  auto`, CSE 572 at 0.709 (CSE 579 0.440). 10 submitted (the gate's cap), 4 running. E1's chunk 9 waits for a place.
- **A slip, no effect:** the first chaining call named the helper's path without its scratchpad folder and failed
  before anything was submitted; rerun with the right path.
- **Ledger, names and waits rows** for both; 221.66 of 800 (M1 75.96, E1 32.16); M1 on Olmo 56.46 so far; Figure 6
  redrawn. Watcher restarted 18:59.

## 4. B4's test chunk 1 ends, sealed; E1's chunk 9 chained (19:25-19:26)

- **The heartbeat (19:16):** 4 v2 jobs running, 3 chained, 3 held; nothing to do.
- **The watcher (19:25):** 5633659 (B4's test chunk 1 on Olmo, CSE 572) ended at 19:24:22 by its drain, runs left:
  115 saved, 1,465 not admitted, 0 lost, 0 errors, 433.0 tokens/s. Its `gen.py check` counts only: 135 of 1,600
  saved once, 0 twice, 0 prompt, token or steering differences. `fetch_job.py --seal`: sha256 matching, sealed
  unread; `f_test_seal.tsv` gains its row (30 sealed, 0 problems). Chunk 2 (5634686) started on its afterany.
- **The place, by F_runs' order:** M1 needs none (half a's 5634819 is in line; half b's running job should finish its
  shard), E11 is done, B4's chain already has chunks 2 and 3, and the test chains behind it are held. So **E1 on Olmo's
  chunk 9, 5635958** (`afterany:5629406,singleton`, 2:00), CSE 572 at 0.593 (CSE 579 0.412). 10 submitted.
- **B4's pace:** about 115 runs an hour-long chunk, so about 13 more chunks for its 1,465 left; Olmo's base test chain
  (5,760 runs) will be longer. Recorded for the release (section 1's plan): nothing changes before then.
- **Ledger, names and waits rows;** 222.56 of 800 (Btest 16.27). Watcher restarted 19:26.

## 5. M1's half b on Olmo complete (19:29-19:30)

- **The watcher (19:29):** 5631935 (M1's half b, CSE 572) stopped at 19:28:35 because its shard was done: 71
  admitted, 71 saved, 0 lost, 0 errors, 416.5 tokens/s. Shard b: 394 of 394. Its check reads the whole file, so it
  failed while shard a runs: 744 of 800 saved once, 0 twice, 0 prompt or token differences, the 56 missing all shard
  a's. Fetched, sha256 matching.
- **Shard a:** 5631933 (started 18:58) drains from about 19:27 and ends by about 19:58; 5634819 (`afterany:5631933`)
  takes what it leaves. M1's validation should reach 800 about 20:00-20:45.
- **The freed place is kept for M1's next step:** seed 0's test dry job if M1 passes §9 on Olmo, otherwise the
  released test chains'. B4's and E1's chains each already have a chunk in line, and a second pending job behind a
  singleton chain would add nothing. 9 submitted.
- **Ledger, names and waits rows;** 223.18 of 800 (M1 76.58; M1 on Olmo 57.08 so far). Watcher restarted 19:30.

## 6. M1's validation at 789 of 800; the last 11 wait on priority (19:47-20:01)

- **The heartbeat (19:46):** 3 v2 jobs running; nothing to do.
- **The watcher (20:00):** 5631933 (M1's half a, CSE 572) ended at 19:57:41 by its deadline, every run of its shard
  admitted: 154 admitted, 143 saved, 11 lost in flight (215,456 tokens; redone later), 0 errors, 404.5 tokens/s.
  Shard a 395 of 406; the whole file 789 of 800 saved once, 0 twice. Fetched, sha256 matching.
- **The last 11 runs:** 5634819 (`afterany:5631933`) takes them. At 20:01 it waited on priority: 50.7M (fair-share
  factor 0.507), 20 A100 jobs ahead on public, Slurm's estimate 21:40. It is already on the account with the highest
  fair-share (CSE 572 0.507, CSE 579 0.376, the other two 0.222 and 0.046), so it stays: a resubmission would only reset
  its age. Its 1-hour limit stays too, since the 11 are the longest runs and restart from zero (about 15-25 minutes
  at 11 in flight), so a shorter limit would thin the 2x margin Olmo's rule asks for.
- **Ledger, names and waits rows;** 224.16 of 800 (M1 77.56; M1 on Olmo 58.07 so far). Watcher restarted 20:00.

## 7. B4's test chain split into halves (20:02-20:03; STATE 44.1, for Ritik's review)

- **Why:** v2 had 2 free places, but a singleton chain runs one chunk at a time, so more pending chunks behind B4 or
  E1 add nothing. B4 has about 1,350 of 1,600 runs left after chunk 2, about 12 hour-long chunks in a row.
- **The checks first:** `gen.py`'s `--shard I/N` splits runs by id (`shard_of`), steered runs included
  (`run_steered`); `fetch_job.py` finds a job's files by its id whatever the shard; `f_read.records` reads every file
  of the task and refuses any run saved twice. So the halves must be disjoint and must never run beside an unsharded
  chunk.
- **Done:** B4's pending chunk 3 (5634821, unsharded) cancelled at 20:03:10, guarded on name and state; **5637812**
  (`v2-gen-ftestb4a-olmo`, `GEN_SHARD=0/2`) and **5637814** (`v2-gen-ftestb4b-olmo`, `GEN_SHARD=1/2`), both
  `afterany:5634686,singleton`, 1:00, drain 30, the same task file and steering, CSE 572 at 0.507. 9 submitted.
- **Recorded as STATE 44.1,** decided autonomously for Ritik's review. The same is planned for Olmo's base test chain
  after its first released chunk.

## 8. B4's chunk 2 ends, sealed; its halves and M1's last runs start (20:17-20:23)

- **The heartbeat (20:17):** 5634819's estimate had moved to 20:56; nothing to do.
- **The watcher (20:22):** 5634686 (B4's test chunk 2, CSE 572) ended at 20:21:14 by its drain, runs left: 140
  saved, 1,325 not admitted, 0 lost, 0 errors, 438.1 tokens/s. Counts only: 275 of 1,600 saved once, 0 twice, 0
  prompt, token or steering differences. `fetch_job.py --seal`: sha256 matching, sealed unread (31 sealed, 0
  problems).
- **Started together at 20:22:44:** B4's halves 5637812 (`GEN_SHARD=0/2`) and 5637814 (`1/2`), and 5634819, M1's
  last 11 validation runs on Olmo.
- **Chained, one chunk ahead on each half** (the standing rule): **5638744** (`v2-gen-ftestb4a-olmo`,
  `afterany:5637812`) and **5638745** (`v2-gen-ftestb4b-olmo`, `afterany:5637814`), CSE 572. 10 submitted, 4
  running.
- **Ledger, names and waits rows;** 225.11 of 800 (Btest 17.22). Watcher restarted 20:23.

## 9. M1's validation on Olmo complete; the held test jobs released; M1's §9 read: failed; the seal opens (20:41-20:46)

- **The watcher (20:41):** 5634819 (CSE 572) redid the 11 lost runs and stopped by done at 20:38:56: 11 saved, 0
  errors. `fval-m1_olmo`: 800 of 800 saved once, 0 twice, the check passed. Fetched, sha256 matching; the Mac holds
  800 distinct runs from 8 jobs (5478405, 5629386, 5629387, 5629856, 5630233, 5631933, 5631935, 5634819).
- **Released at 20:41:29** (STATE question 41, item 3: "When validation is complete: release the three held Olmo test
  jobs"), each guarded on name, state, reason and user: 5629397 (the base chain: B0, B1, blind, B6), 5629401 (B3's dry
  job), 5629403 (B2's dry job). They stay on CSE 579: Ritik's rule sends *new* jobs to the highest fair-share, and the
  base chain's first chunk already stood at the queue's head (Resources).
- **M1's §9 read on Olmo, once (20:41:42):** `f_read.py summary --model olmo --systems B0 B1 B3 M1 --json
  ../docs/research_v2/results/f_validation_m1_olmo.json`.
  - **Failed at validation.** a_c 70.6 (B1 85.0, B3 66.9), a_w 56.9 (B1 52.5, B3 58.1), wrong-tool adoption 11.3%.
  - Against B1: EA +2.5 at r = 0.1 [−2.6, +7.5], −1.3 at 0.3, −5.0 at 0.5, −8.8 at 0.7, −12.5 at 0.9 [−17.4, −7.9];
    a_c 14.4 points below B1's (the gate allows 5).
  - Against B3: −0.8, +0.3, +1.3, +2.3, +3.3 at r = 0.1-0.9, each interval spanning zero. §8's reading: "no better".
  - The read's reasons: below B1 by more than 2 points at some r; ahead of B1 at fewer than two r; acceptance more
    than 5 points below B1. B0's, B1's and B3's numbers equal `f_validation_olmo.json`'s.
  - Every number above from `rounding.fmt` on the read's file.
- **Recorded with the read:** `f_verdicts.tsv`'s row; the results README's entry with Ritik's Dec 29 DPO note beside
  the verdict (0.7166 at 5e-6 on 5 validation pairs, against ln 2 = 0.693); M1's Olmo test plan draft withdrawn, as it
  said it would be on a fail, so no seeds are trained (question 41's item 3 has no "if it passes" branch left); Table 2
  regenerated (its test failed until then); Figures 1, 2, 4, 5 and 6 redrawn and looked at. Three figure tests named
  M1 on Olmo as pending; they now name its verdict, and the pending case is tested on toy data instead (40 pass).
- **The seal:** `f_seal.py check`: 31 sealed, 0 problems, **verdicts still missing: none**. F's test seal is open.
- **Ledger, names and waits rows** for 5634819; 225.38 of 800; M1 on Olmo 58.34 in all.

## 10. Qwen3 8B's Phase 5 read, once (20:49-20:51)

Question 41's item 4: "If the seal opens and a model's test runs are all in and sealed, run that model's Phase 5 read
once by F_runs' order (f_read.py test, Table 4, then the exploratory frontier read). Report it in the session log."
The seal opened at 20:41 (§9), and Qwen3 8B's test runs were all in and sealed (the base chain 5,760, B3 1,600; its
test systems B0, B1, B3, B6 and blind, no method having passed there).

- **`f_read.py test --model qwen3-8b --json ../docs/research_v2/results/f_test_qwen3-8b.json`** (20:49:20-20:49:30,
  from the sealed folder, 20,000 resamples; once):
  - 160 questions. a_c / a_w: B0 98.0 / 37.0, B1 95.3 / 51.7, B3 73.6 / 70.0, B5 72.3 / 71.7. Wrong-tool adoption: B0
    58.9%, B1 42.3%, B3 4.4%, B5 2.3%.
  - **H2 (confirmatory) holds on Qwen3 8B:** B3 − B1 +14.3 points at r = 0.1 [+10.0, +18.7], −17.7 at r = 0.9 [−22.7,
    −12.9], each interval excluding 0. Across r: +6.3 at 0.3, −1.7 at 0.5, −9.7 at 0.7; acceptance −21.7.
  - **H1:** no reading (no method read on Qwen3 8B's test).
  - **H3 (descriptive):** no difference, since no method with an extra signal was read; B1's and B6's mean EA at r =
    0.5 is 73.8 (B1 73.5, B6 74.1). B6 at its three r: EA 62.2, 74.1 and 91.6.
- **Table 4** (`paper_tables.py --table 4`): Qwen3 8B's H2 row (holds) and H3 row filled; the H1 row for Qwen3 8B
  drops (no method); Olmo's cells stay `{{TEST}}`. H3's means print as proportions (0.738) while the other cells are
  points: the format was fixed and tested before the seal, so it stays; a point for Ritik's review.
- **`frontier_test.py --val ... --model qwen3-8b --test <sealed> --json ../docs/research_v2/results/frontier_test_qwen3-8b.json`**
  (20:50; exploratory, never a verdict): every rule reproduced on validation first. On the test, none of the 9 rules
  passes §9's point rule: own sample(6) −6.3; plaus either(6,1) −5.3; b0 split(6,1,1) −5.4; b0x4 split4(4,8,1,1) −3.7;
  delib lsplit4(4,1.0,11,1,5) −5.2 (a_c 94.4, a_w 61.9); xb1 −3.7; cb1 −4.4; xb3 −5.5; cb3 −3.7.
- **Written:** the results README's two entries; §7's stub (Qwen3 8B's H2 and H3; M1 on Olmo off the test). Every
  number from `rounding.fmt` on the files. Olmo's Phase 5 read waits for its test runs.
- **A slip, fixed in the next commit:** aedf8e5d went in with 2 broken links. The link checker read the rule name
  `xsplit4[B1]` followed by its arguments in brackets, in the results README, as a markdown link (it doesn't skip code spans), and its report doesn't
  stop a command chain. The rule names now carry spaces, as the committee note's do; from here the commit chain checks
  for "0 broken links" before it commits.

## 11. The released jobs start; B3's dry job passes; B3's halves chained (20:53-20:54)

- **The watcher was off from 20:41 to 20:53** (not restarted after its 20:41 notice while the reads ran). The queue at
  20:53 showed what it missed: the base chain's first chunk 5629397 started 20:41:44 (sg044), B2's dry job 5629403
  20:42:28 (sg032), B3's dry job 5629401 20:41:44 and completed 20:51:48. Nothing was lost; restarted 20:53.
- **B3's test dry job on Olmo (5629401, CSE 579):** 20 of 20 saved once, 0 errors, 20 stop, 355.2 tokens/s, adapter
  `b3` with sha256 `158f0edf…` (v1's A40 adapter, as on validation); the check passed. `fetch_job.py --seal`:
  sha256 matching, sealed unread (32 sealed, 0 problems).
- **B3's full runs as halves** (STATE 44.1, extended): the full file `in/f/ftest-b3_olmo.jsonl.gz` (sha256 `7c0c796c…`
  on Sol and the Mac), **5640582** (`v2-gen-ftestb3a-olmo`, `GEN_SHARD=0/2`) and **5640586** (`v2-gen-ftestb3b-olmo`,
  `GEN_SHARD=1/2`), `afterok:5629401,singleton`, 1:00, drain 30, CSE 572 at 0.420 (CSE 579 0.299). No unsharded
  chunk follows the dry job, so the halves never overlap one. 10 submitted, 6 running.
- **Ledger, names and waits rows** for 5629401 (its wait counted from the release); 225.55 of 800 (Btest 17.39).

## 12. M1 on Olmo's verdict in the paper's drafts and notes (20:56-20:58)

- **The watcher (20:56):** B3's halves 5640582 and 5640586 started; 7 v2 jobs running. Restarted.
- **Written** (drafts for Ritik's review; every number from `rounding.fmt` on the committed files):
  - §5's stub: M1 on Olmo's cell (failed: a_c 14.4 below B1's; EA −12.5 against B1 at r = 0.9), the DPO note beside
    it, "no better" for M1 on both models, M1 near B3's end on both.
  - §5-6 draft: M1 on Olmo's a_c / a_w (70.6 / 56.9) and its verdict row with intervals; the DPO paragraph; **the band's
    dated addition**: the frontier note gave M1 a narrow chance on Olmo; it didn't reach the band (a_c 15.6 below
    modal(7)'s; the passing policies 83.8 to 88.1), and at its a_c the single-sample policies keep a_w near 62.2 against
    its 56.9 (sample(2), at 75.0 / 61.3, beats it on both), so on Olmo its shortfall from the frontier is the whole
    failure; the trained-vs-prompted paragraph (every trained fix within 4 points; M1 on Olmo within 3.3, read after the
    line was drawn). 12 source rows (corrected Jan 1; 15 was a miscount).
  - Dated postscripts (Dec 31): `exploratory_trained_vs_prompted.md` and `results/f_frontier_note.md`; the results
    README's two descriptions.
  - §6, §9 and its draft (58.34, final), FIGURES (Figure 2's table, 5's point, 6b's row, Table 2's line), OUTLINE (the
    nine pairs; M1 read; Phase 5's Qwen3 8B read), the abstract, introduction and discussion stubs and the draft ("one of
    nine method-model pairs"; M1 failed on both models), and the methods draft's seeds sentence.
- **The cost helper** no longer rewrites M1 on Olmo's "so far" lines (its cost is final at 58.34).

## 13. E1's chunk 8 ends; the base test chain's half a chained (20:59-21:00)

- **The watcher (20:59):** 5629406 (E1 on Olmo, chunk 8, CSE 579) ended at 20:56:26 by its deadline: 307 admitted,
  299 saved, 8 lost in flight (redone later), 0 errors, 462.9 tokens/s; E1 at 2,149 of 3,000. Fetched, sha256 matching.
  Chunk 9 (5635958) started on its afterany.
- **The place, by F_runs' order** (test chains before E1): **the base test chain's half a, 5641090**
  (`v2-gen-ftesta-olmo`, `GEN_SHARD=0/2`, `afterany:5629397,singleton`, 1:00, drain 30, the four files B0, B1,
  blind and B6), CSE 572 at 0.402. STATE 44.1's plan: halves after the first released chunk. Half b
  (`GEN_SHARD=1/2`) takes the next free place, before B2's halves: the base chain is the longest (5,760 runs) and
  holds the blind runs M3a's test is built from. 10 submitted.
- **Ledger, names and waits rows** (5629406 was resubmitted for 5276277); 227.54 of 800 (E1 34.15).

## 14. B2's test dry job passes, sealed; the base chain's half b chained (21:03-21:04)

- **The watcher (21:03):** 5629403 (B2's test dry job on Olmo, CSE 579) completed at 21:00:54: 30 admitted (20 test
  runs, 10 serving-check runs), 30 saved, 0 errors, 253.1 tokens/s. Test runs 20 of 20 saved once (19 stop, 1 at the
  token cap). Adapter `b2`, sha256 `d35cb90b…` (v1's lora adapter, as F_runs records); its serving check passed (10 of
  10; 224 LoRA modules). `fetch_job.py --seal`: sha256 matching, the test file sealed unread (33 sealed, 0 problems).
- **The place:** the base chain's half b, **5641256** (`v2-gen-ftestb-olmo`, `GEN_SHARD=1/2`, `afterany:5629397`, the
  four files), CSE 572 at 0.382. 10 submitted. B2's full halves (`ftest-b2_olmo.jsonl.gz`, `GEN_LORA=b2=…`) take the
  next two places.
- **A correction:** my ledger and waits notes for 5629401 and 5629403 named the wrong cancelled jobs; they replaced
  5564029 and 5564031 (COMPUTE's move table). Fixed.
- **Ledger, names and waits rows** for 5629403; 227.84 of 800.

## 15. B4's first halves end, sealed; B2's full halves submitted (21:18-21:23)

- **The heartbeat (21:18):** 6 running, 4 chained; nothing to do.
- **The watcher (21:22):** 5637812 and 5637814 (B4's halves, CSE 572) ended at 21:21:52 by their deadline: 127 and 128
  admitted, 107 and 115 saved, 20 and 13 lost in flight (redone later), 0 errors, 356.2 and 372.7 tokens/s. Counts only:
  B4 at 497 of 1,600 saved once, **0 saved twice**, 0 prompt, token or steering differences: the shards don't overlap.
  Both sealed unread (35 sealed, 0 problems). Their next chunks 5638744 and 5638745 started.
- **B2's full halves:** `ftest-b2_olmo.jsonl.gz` (sha256 `e8a09883…` on Sol and the Mac), `GEN_LORA=b2=…`,
  `GEN_SHARD=0/2` and `1/2`, 1:00, drain 30. Submitted first with `afterok:5629403`: Sol refused both ("Job dependency
  problem"), since the dry job had left Slurm's memory; nothing was submitted. Resubmitted with singleton only, the dry
  job's pass having been read at 21:03: **5641852** (`v2-gen-ftestb2a-olmo`) and **5641853** (`v2-gen-ftestb2b-olmo`),
  CSE 572 at 0.326. 10 submitted.
- **Ledger, names and waits rows** for both halves; 229.81 of 800.

## 16. The base chain's first chunk ends, sealed; its halves run the blind file first (21:41-21:42; STATE 44.2)

- **The watcher (21:41):** 5629397 (the base test chain's first released chunk, CSE 579) completed at 21:40:53,
  stopped by its deadline: 137 admitted, 130 saved, 7 lost in flight, 0 errors, 442.0 tokens/s. It ran without
  `GEN_CHECK` (its command as first submitted on Dec 29), so it left no check file; its record says 290 saved before,
  so 420 of 5,760. Its one output file is B0's (the first of its four files). Sealed unread (36 sealed, 0 problems).
- **The order problem:** `gen.py` admits runs in task-file order (`load_runs`, then `todo` in sequence), and the chain
  was given B0, B1, blind, B6. The blind runs would come after about 3,200 B0 and B1 runs, some 15 hours at two halves'
  pace, and M3a's Olmo test tasks are built from all 1,280 blind runs, so M3a's 1,280 decision runs would wait behind
  them, on Olmo's Phase 5 path.
- **Decided autonomously (STATE 44.2), for Ritik's review:** the pending halves 5641090 and 5641256 cancelled at
  21:42:00 (guarded on name, state and user; they hadn't started) and resubmitted with the blind file first:
  **5642561** (`v2-gen-ftesta-olmo`, `GEN_SHARD=0/2`) and **5642563** (`v2-gen-ftestb-olmo`, `1/2`), files blind, B0,
  B1, B6, `GEN_CHECK=1`, singleton, CSE 579 at 0.257 (the gate's pick: CSE 572 had fallen to 0.248). The runs and
  their ids, prompts and seeds are unchanged.
- **A slip, no effect:** I first started this watcher with a plain `&` rather than as a tracked background task;
  stopped it by its process ids (34246, 34249) and restarted it properly.
- **Ledger, names and waits rows** (5629397 was resubmitted for 5561997); 230.80 of 800.

## 17. The gap: 21:48 on Dec 31 to 14:18 on Jan 1 (written Jan 1)

- **21:43:** E1's chunk 10 chained (5642621, `afterany:5635958`, 2:00, CSE 579 at 0.257); 10 submitted.
- **21:44 and 21:48:** the watcher and the heartbeat each ended normally, but neither notice woke the session. The Mac
  was awake (its power log shows no sleep until 01:23), so this is the Dec 26 fault again, cause unknown.
- **01:23:21 to 14:14:09:** the Mac slept with its lid closed ("Clamshell Sleep" in `pmset -g log`, on AC and battery).
- **On Sol:** the running chunks finished. The last test chunk ended at 23:08:31; E1's chunk 10 waited 11.1 hours for a
  place and ran 10:00:52-11:49:24. Then v2's queue was empty until 14:19:55.
- **Cost:** about 15 hours of the test chains' time, no runs and no reads. The test files sat on Sol 15 to 17 hours
  before they were sealed; nobody opened them.
- **For next time:** before a stretch unattended, run fewer chains, each with a chunk waiting behind its running one.
- The ten jobs' records: [0101 1418](../2027-01-01/2027-01-01_1418_A_research-v2-continue.md) §1.
