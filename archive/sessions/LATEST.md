# Session log: research v2, Dec 30 morning: F's amendment 12 adopted (2026-12-30 09:45 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-30](2026-12-30/DAILY_2026-12-30.md).
- **Previous log:** [0909](2026-12-30/2026-12-30_0909_A_research-v2-amendment-11-committee.md) (amendment 11, the committee frontier).
- **Time of the prompt:** about 09:45, the time the amendment gives for Ritik's adoption.

## 0. Input (Ritik)

> adopt the committee test-read draft and keep going

## 1. F's amendment 12 (09:45-09:48)

- **Adopted at 09:45 and committed at 09:47:47** (e2d65c58), before the seal opens (before M1 on Olmo's validation
  verdict) and before any test output is read.
  - The committee rules fixed on validation are read once on the test with amendments 10's and 11's, exploratory,
    never a verdict, no GPU-hours.
  - One rule per family and model, eight in all:
    - Qwen3 8B: `xsplit4[B1] (4,8,1,1)`, `csplit8[B1] (8,11,1,1)`, `xsplit4[B3] (1,11,1,1)`, `csplit8[B3] (4,8,1,1)`;
    - Olmo: `xsplit4[B1] (2,10,1,3)`, `csplit8[B1] (5,10,1,3)`, `xsplit4[B3] (2,5,6,2)`, `csplit8[B3] (1,6,1,2)`.
  - Expectation written: Qwen3 8B fails every committee rule; on Olmo the B1 rules pass.
  - Question 34's amendment, not yet written, takes the next number (13).
- **`research_v2/frontier_test.py`, families `xb1`, `cb1`, `xb3`, `cb3`:**
  - It reads B1's and B3's letters through `f_read.records`, so under the same seal guard, once for both the rates and
    the letters; a missing letter is refused.
  - It reproduces all nine rules' committed validation numbers on both models.
  - 10 tests; 7 of 7 new mutants caught, on a passing suite. Two of my test inputs were wrong first: a fake B3 that
    took the right tool's letter on every run, and a guessed expected value, replaced by computed ones.
  - The test read is still refused: "none yet for M1 on olmo".
- **Also updated:** the amendments table (F 1-12), the draft (marked adopted), the committee note, the results README,
  and paper §6 ("nine rules") and §7 ("amendments 10, 11 and 12").

## 2. Errors

- **e2d65c58 was committed with 8 broken links.** The rule table wrote each family next to its parameters
  (a bracketed name followed at once by parenthesized numbers, in a code span), which the repo's link checker reads as a link. The check ran, but its exit status was
  hidden by a pipe through `tail` before `&&`.
  - Fixed in 80114ef4 (09:48:11): a space between the family and its parameters; the rules and every other word
    unchanged.
  - Memory updated: never pipe a check before `&&`; write such names with a space.

## 3. Figure 6, cost (09:51-09:59)

- **The last paper figure without a script** (5e21f451): `paper_figs.py --figure 6` writes
  [`figures/fig6_cost.pdf`](../../docs/research_v2/paper/figures/fig6_cost.pdf) (and `.png`).
  - **(a)** PLAN §4's after-cuts GPU-hours (721) against the ledger. Each job lands on exactly one of PLAN's lines, or
    the figure refuses it.
  - **(b)** Each method's GPU-hours to its verdict against its worst §9 margin, one panel per model.
- **The split by model and method now comes from the jobs' Slurm names,** not the ledger's notes.
  - `research_v2/sol/ledger_names.tsv` holds each ledger job's name, read from Sol's accounting (`sacct`, read-only;
    all 178 jobs found).
  - The figure refuses a ledger job without a name, so each new ledger row needs its name row too.
- **What it changed:**
  - the 3.28 GPU-hours of M1's line that no note tagged with a model are the confidence runs' Dec 14 dry runs (Olmo
    1.77, Qwen3 8B 1.51);
  - so M1 on Qwen3 8B took 19.50, not the draft's 17.99. M1 on Olmo is at 51.72 so far.
  - The margins and a_c differences, recomputed from the validation files, equal the drafts.
  - M1's confidence runs come to 20.53, PLAN's measured number.
- **Tests:** 40 passed (10 new, tests first); 12 of 12 mutants caught, one of them only after an added test (a job two
  plan lines claim). The figure was looked at after each render: colliding titles, a point clipped at the axis edge,
  and labels over each other were fixed.
- FIGURES' Figure 6 section, paper §9 (cost) and STATE updated.

## 4. The plain-wording amendment drafts brought up to date (10:00-10:02)

- **The two drafts for outside readers** (`appendix_amendments_plain.md` and its anonymized copy, Dec 28, for Ritik's
  review) had 26 rows; the generated table has 30 (d35435dd).
- **Added by hand from each amendment's full text:** F's amendments 10, 11 and 12, and E6's amendment 1. E6 was added
  to the list of studies, and the count went from 26 to 30.
- **Checked by script:** both drafts list the generated table's 30 amendments in its order, with the same numbers and
  dates (the anonymized copy 7 hours later, in UTC). The anonymity scan finds nothing in the new rows.
- **Not done:** a test that would fail when a new amendment has no plain row. FIGURES leaves that until Ritik approves
  the wording.

## 5. F's amendment 13, question 34's (10:03-10:06)

- **Written by Ritik's approved default** (question 34, Dec 26, 17:36): one amendment once Olmo's last values were
  fixed, stating each of §13's values and when it was fixed, adding nothing, before any M1 or B4 test run. Dated
  10:05, committed 21da88cd.
- **Why now:** both of Olmo's last values had been fixed by Dec 29, but the amendment hadn't been written:
  - B4's α = 1 on Olmo, Dec 27, 17:31 (the grid rule; mean EA 0.675);
  - M1's DPO learning rate 5e-6 on Olmo, by Dec 29, 08:48 (the lower validation DPO loss, 0.7166 against 0.8892).
- **Also recorded:** τ = 6 on both models (Dec 19, 19:42), the confidence samples' temperature 0.6, and DPO's 5e-5 on
  Qwen3 8B (moot). For each of §13's other items it says why none is needed: M2 and M3c aren't run, M4 failed
  validation on both models, and B4 isn't tested on Qwen3 8B.
- **Checked first:** each value against its source (STATE, M1's design, `b4grid_olmo.json`, the ledger). No M1 or B4
  test output exists: the seal file holds B0, B1, B3, B6 and the blind runs.
- **Also updated:**
  - the amendments table (F 1-13; the test's range, 34 passed);
  - F 13 added to both plain drafts, now 31 rows matching the generated table;
  - paper §7's B4 placeholder (α = 1);
  - FIGURES, and STATE's question 34 (marked written).

## 6. B4 on Olmo's test made ready (10:07-10:11)

- **Unblocked by amendment 13** (α = 1). B4's Olmo test was waiting for it ([`F_runs.md`](../../docs/research_v2/designs/F_runs.md)).
- **The task writer couldn't build it:** for a steered system it always took the validation grid (10 questions a
  category) and wrote one file an α, without the no-tool runs.
- **`f_tasks.py --split f_test` for B4** (b630daa9; 5 new tests first, 7 of 7 mutants caught):
  - every test question and every run of B4's plan (4 right, 4 wrong, 2 no-tool, the registered layout that PLAN §4
    budgets), all steered at `B4_TEST_ALPHA` (Olmo 1);
  - one file under the task `ftest-b4`, the name `f_read.records` reads, so no reader changes;
  - another α count, and Qwen3 8B (amendment 2), refused.
- **Built and checked:**
  - `ftest-b4_olmo.jsonl.gz`: 1,600 runs over 160 questions. Each run's prompt, dialogue and token cap equal B0's test
    file's for its key, with B4's own seed and the vectors file's sha256.
  - Its `_dry5`: 50 runs.
  - Both copied to Sol's `in/f/`, sha256 matching. Sol's `steer_olmo.npy` is the vectors file the runs name.
- **Not submitted:** v2 holds its 8 places. By the grid's eager rate it needs about 11-14 GPU-hours. A dry job with
  B4's serving check goes first.

## 7. F's test reader, before the seal opens (10:11-10:18)

- **The gap:** `f_read.py` read validation only ("the test is read once, in Phase 5, not by this command"), and nothing
  read the test. Phase 5's read once had no code.
- **`f_read.py test`** (18a2b814), committed before the seal opens and before any test output is read:
  - from the sealed folder only, through `f_read.records`;
  - `f_report.summary` of the named systems' test runs, with B5 and M3a's no-tool runs derived as on validation;
  - a trained method's 3 seeds pooled by question, each seed's numbers beside (F §7). The seeds' task names are
    given on the command line, since M1's are fixed only with its test plan;
  - H1's reading per method (§8), with §9's validation verdict dropped; H2 and H3.
  - Refused: while the seal holds; a method without a "passed" verdict on that model; a trained method without
    exactly 3 seeds; seeds for anything else; no B1 or B3.
- **Tests:** 30 passed (11 new, tests first). 17 of 17 mutants caught, 2 only after added tests: each end of H2 read
  at its interval's right side (my first world had only degenerate intervals), and B6 at r = 0.5 for H3.
  - A helper named `test_world` was collected by pytest as a test; renamed `sealed_world`.
- **Run for real:** refused, "none yet for M1 on olmo".

## 8. Table 4's generator, before the seal opens (10:18-10:24)

- **The gap:** Table 2 had a generator for validation; Table 4 (the test) had only "{{TEST: every cell}}". With the
  reader's output now fixed, its generator could be written and tested before any test output exists.
- **`paper_tables.py --table 4`** (54c0261e), reading `f_test_<model>.json` from `docs/research_v2/results/`:
  - **H1:** per method and model, S1's lowest upper bound and its r against B1 and B3, S2's count of r with the lower
    bound above 0, S3's a_c gap, §8's reading and the seeds pooled; then the across-families line;
  - **H2:** B3 − B1 at r = 0.1 and 0.9 with intervals, holds or not per model, and in both families (never "yes"
    while a family is pending);
  - **H3:** the means at r = 0.5, marked descriptive; "no method read" when no method passed on a model.
  - Each reading and H2 are recomputed from the stored intervals and a mismatch is refused, as are a file not from
    the test and a method the table doesn't know. A model without its file is pending, so every cell is pending now
    ([table4_test.md](../../docs/research_v2/paper/tables/table4_test.md)).
- **Tests:** 46 passed (12 new, tests first). One test runs the reader on its own test world, writes the file as its
  CLI does and reads it back, which fixes the contract between the two files. 20 of 20 mutants caught, 6 only after
  3 added tests (H2 in both with one family pending; an unknown method and the row order; the rendered H2 text and
  H1's pending row).
- **Docs:** FIGURES' Table 4 entry; paper section 7's note for the writer and F_runs give the reader's `--json` path,
  the file Table 4 reads; STATE.

## 9. The test read made complete or refused (10:26-10:29)

- **The gap:** `f_read.py test` took any list of systems that included B1 and B3. A read of B0, B1 and B3 alone, before
  M3a's and M1's test runs exist (and before Ritik's choice on M1's seeds 1-2), would have shown H2 early: a second
  look at the test, against "read once".
- **`f_read.require_complete`** (d2e180f1): the read names every system of the model's test and only those, checked
  before any run is read:
  - the baselines' test runs, `TEST_BASELINES`: Olmo B0, B1, B2, B3, B4, B6 and blind; Qwen3 8B B0, B1, B3, B6 and
    blind (F §3 and §12, B2 on Olmo only; amendment 2's cut 4, B4's test on Olmo only). B5 is derived;
  - every method with a "passed" verdict on the model; if M5 had passed, its one chosen arm (amendment 3).
  - `--systems` now defaults to that list, so Phase 5's read on a model is one command with no choice left in it.
- **Tests:** 35 passed (5 new, tests first). The existing test world sets its own smaller plan (B0, B1, B3), since it
  writes only those runs. 12 of 12 mutants caught. Run for real on both models: refused by the seal.

## 10. The exploratory frontier read put after the read once (10:30-10:31)

- **The gap:** `frontier_test.py --test` (amendments 10-12) reads B0, blind, B1 and B3 on the test through
  `f_read.records`. Once the seal opens, nothing stopped it from running before `f_read.py test`, which would show B1's
  and B3's test numbers (H2's parts) early. Amendment 10 says the exploratory read "doesn't change ... the read once".
- **`frontier_test.after_read_once`** (5928598c): with `--test`, refused before anything else until the model's
  `f_test_<model>.json` is written and is a read of the test. The validation check alone is unchanged.
- **Tests:** 11 passed (1 new, tests first); 5 of 5 mutants caught. Run for real: validation reproduced on both models;
  `--test` refused on both.
- **Phase 5's order on a model** (now in F_runs): every test run saved and sealed (the baselines', B4's on Olmo, M3a's
  decision pass built from the sealed blind runs, a passed method's seeds); `f_read.py test` once; Table 4; then the
  frontier read.

## 11. M3a's test build covered (10:32-10:33)

- **The gap:** Phase 5's first step on Olmo after the seal opens is M3a's test decision pass, built from the sealed
  blind runs (`f_tasks.py --system M3a --split f_test --blind <the sealed folder>`). Its tests covered validation only.
- **A test** (c8cf9a9e): the build asks `f_read.records` for the test's blind runs from the folder given and writes
  `ftest-m3a`'s 8 decision runs a question, each in F's plan. The code needed no change; 41 pass, and a mutant reading
  the blind runs from validation was caught. The seal's gate is `f_read.records`', tested there.
- F_runs' Phase 5 order names the command (1,280 runs on Olmo's 160 test questions).

## 12. Checks, and paper section 12 brought up to date (10:34-10:37)

- **The seal** (`f_seal.py check`): 27 sealed files, no problems; the one verdict missing is M1 on Olmo. Qwen3 8B's test
  runs are all in (base chain 5,760 of 5,760, B3 1,600 of 1,600, from STATE's counts), so its read can run as soon
  as the seal opens. Olmo's still need the base chain (5471701), B4 and M3a's decision pass, and M1's seeds if it
  passes.
- **The whole v2 suite:** 1,025 passed, 4 xfailed (90 s), after today's reader changes.
- **Paper section 12 and FIGURES** (5eb9407f): §12 said the amendments were "F 1-9, E1's, E2's 4-6, E5's 1-4"; the
  generated appendix has 31 (F 1-13, E1 1-7, E2 1-6, E5 1-4, E6 1). E8's two stay in Appendix A, as FIGURES recorded
  (an exploratory pilot; another heading form). §12 gains the read-once guards.

## 13. M1's test seed tasks (10:38-10:39)

- **The gap:** M1's test plan has 3 seeds, and the reader takes their task names (`--seeds M1=T,T,T`), but `f_tasks.py`
  named every M1 test run `ftest-m1`. Seeds 1 and 2 would have shared seed 0's task and gen.py's file names.
- **`f_tasks.py --seed-task N`** (a2d2dfdd): for a trained method (M1, M3b) on the test only, N 1 or 2. It writes seed
  0's runs (prompt, dialogue, cap and sampling seed: training variance on fixed data, amendment 9) under `ftest-m1sN`,
  with the seed's own adapter and its sha256. Code ahead of the verdict, used only if M1 passes and Ritik approves.
- **Tests:** 45 passed (4 new, tests first); 8 of 8 mutants caught, one after an added test (M3b's seed task).
- M1's test-plan draft, F_runs and STATE give the commands.

## 14. Sol at 10:37

- **All 8 v2 jobs still pending,** with no start estimate. The watcher has been running since 08:17.
  - Its "watching" line lists only the 6 jobs that existed then, but it also exits when any v2 job starts running,
    so 5536667 and 5537102 are covered.
- **Next:**
  - when 5536667 ends, the tool-conditioned confidence and the continuous plausibility, and Table 6's pending rows;
  - when 5537102 ends, E9's read;
  - M1 on Olmo's §9 read when its validation completes; then the seal opens: `f_read.py test` with `--json` to
    `docs/research_v2/results/`, Table 4, and amendments 10, 11 and 12 read in Phase 5.

## 15. Sol unreachable from 11:18: the Mac's lid closed

- **The watcher exited** after 3 failed reads (11:18, 11:21, 11:24: "Sol not answering x3").
- **The cause, from `pmset -g log`:** the lid closed at 11:16:31 on AC ("Clamshell Sleep"), the charger came off at
  11:25:38, and the Mac has slept on battery since, waking only for maintenance. The VPN dropped with it:
  login.sol.rc.asu.edu doesn't resolve, while public names do.
- **Not redialled** (Sol needs Ritik's VPN and Duo); the watcher isn't restarted until Sol answers. Nothing is lost:
  all 8 v2 jobs were pending at 10:37, and a job that starts or ends meanwhile is read when Sol is back.
- **When Sol is back:** restart the watcher; sync the repository and set V2_COMMIT (the last sync was 4e1c8b15).

## 16. Errors (continued)

- **§4's heading first said "10:02-10:08",** typed before the clock was read. The drafts were committed at 10:02:30
  (d35435dd), after work from 09:59:37; corrected to 10:00-10:02, in the log and in DAILY.
- **B_baselines' new note was headed "10:15"** before the clock was read; it was 10:10, corrected before its commit.
- **§6's heading said "10:07-10:12"** at 10:11 (b630daa9 at 10:10:49, its records at 10:11:15); corrected to
  10:07-10:11 in the log, LATEST and DAILY. The third guessed time in session-log text today: memory updated so that a
  heading's times come from the clock and the last commit, never typed.
- **Table 4's first tests were wrong, not the code:** `pytest.approx` can't compare a tuple holding a string, and I
  worked out two bounds from the points instead of from the intervals. Fixed in the tests before the code was judged.
- **The docs first said "15 tests" for Table 4;** the suite went from 34 to 46, so 12. Corrected before the commit.
- **I first called the outage a VPN drop without sleep.** A first look at the power log's last lines showed no sleep
  and "Total Sleep/Wakes since boot: 0"; grepping the day's lines found the clamshell sleep at 11:16:31. Corrected
  before anything was committed; memory updated (grep for the sleep lines; that total isn't reliable).
