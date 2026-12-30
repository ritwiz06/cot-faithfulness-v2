# Session log: research v2, Dec 30 morning: F's amendment 11 adopted; the committee frontier (2026-12-30 09:09 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-30](2026-12-30/DAILY_2026-12-30.md).
- **Previous log:** [0816](2026-12-30/2026-12-30_0816_A_research-v2-new-methods.md) (new methods).
- **Time of the prompt:** before 09:09:39, the first clock check after it.

## 0. Input (Ritik)

> adopt the deliberation test-read draft and keep going

## 1. F's amendment 11 (09:09-09:13)

- **Adopted at 09:09 and committed at 09:13:28** (35db6a63), before the seal opens and before any test output is read.
  - The deliberation rules fixed on validation are read once on the test with amendment 10's, exploratory, never a
    verdict, no GPU-hours.
  - Qwen3 8B: `lsplit4(4,1.0,11,1,5)`. Olmo: `lsplit4(3,1.0,11,1,2)`.
  - Expectation written: Qwen3 8B fails, Olmo passes.
  - Question 34's amendment, not yet written, takes the next number (12).
- **`research_v2/frontier_test.py`, family `delib`:**
  - It reproduces both rules' committed validation numbers (the rule and its worst margin), with the other four, on
    both models.
  - It reads completion tokens only after `f_read.records` has read the split, and under the same seal guard. It reads
    counts only.
  - 8 tests; 10 of 10 new mutants caught, 2 of them after tightened tests.
  - The test read is still refused: "none yet for M1 on olmo".
- **Also updated:** the amendments table (F 1-11), the draft (marked adopted), the deliberation note, the results
  README, and paper §6 and §7.

## 2. The committee frontier (09:14-09:21; no GPU)

- **Plan before any number:** 33e5147e (09:14:15). Code: 3050649d (09:19:39).
  - `committee_frontier.py`: 6 tests; 8 of 8 mutants caught, on a passing suite.
  - Two of my tests were wrong before the count:
    - a dict keyed by `a` alone collapsed 10,648 rules into 8;
    - a "perfect" fake B1 matched B0's count, which already separated the fake data perfectly.
- **The signal:** whether B1 (the one-line caution prompt) or B3 (the BCT-trained model) took the tool's letter on the
  same tool runs, counted over 4 runs, in place of B0's count or added to it.
- **Run 09:19, about 8 s a model.** The check passed: B0's own count reproduces amendment 2's split4 margins.
- **Qwen3 8B: no gain by the plan's bar.**
  - B3's count separates right from wrong letters where B0's is blind: AUROC 0.89 among letters B0 took 4 of 4.
  - The best median is −3.47, against −3.88: 0.41 points better, short of the plan's 0.5.
  - B3's count is 0 for 288 of 320 wrong letters, but also for 28 right ones, and a rejected letter falls back on the
    samples. This histogram was tabulated after the results (descriptive). It replaced an unverified explanation I had
    first written into the note.
- **Olmo: `xsplit4[B1]` +2.75 by median, every split at −2 or above.** Olmo's best so far.
- **A draft for Ritik:** [`F_committee_rules_on_test_draft.md`](../../docs/research_v2/designs/F_committee_rules_on_test_draft.md).
  It reads the eight fixed committee rules (one per family and model) once on F's sealed test. Not adopted.
- **Written** (3fb60fd0, 09:21:52): the note, the JSONs, the results README, paper §6 ("A sixth signal").

## 3. Table 6, the deferral frontier over 100 splits (09:23-09:25)

- **`paper_tables.py --table frontier`** writes [`tables/table6_frontier.md`](../../docs/research_v2/paper/tables/table6_frontier.md)
  (b956289d, 09:25:15).
  - One row per frontier family, per model: the median held-out worst margin, its 10th and 90th percentiles, and
    the share of splits at −2 or above.
  - Each summary is recomputed from its file's 100 stored margins; a file that disagrees with them is refused.
  - The continuous plausibility and letter-probability rows stay pending until job 5536667 is read.
  - Halves are rounded away from zero, as the notes round. Python's `.2f` had first shown −5.12 for −5.125.
- **Tests:** 34 passed (5 new); 7 of 7 mutants caught.
- FIGURES.md and paper §6 point to it.

## 4. Seeds for M1 on Olmo's test, written ahead (09:26-09:29)

- **The code the test-plan draft needs before seeds 1 and 2 could train** (7a437b98, 09:29:52). It is used only if M1
  passes and Ritik approves the plan; nothing is submitted.
  - `train_lora.py --seed N`: v1's example order at seed N, and torch seeded before the model and LoRA are built.
  - `dpo_train.py --seed N --lr 5e-6`: seed 0's chosen rate only.
  - Seed 0, the default, changes nothing, and v1's `finetune/train.py` is not edited.
- **Tests:** 30 passed in the two files (5 new); 8 of 8 non-equivalent mutants caught. A ninth was equivalent, since a
  partial of a partial flattens; that code was simplified.

## 5. Errors

- **3fb60fd0's message** has a garbled phrase, "(0.41 short... above, under the 0.5 bar)". It means 0.41 points above
  split4's, under the plan's 0.5-point bar. Its time, 09:23, was typed before the clock was read; it was 09:21.
  - The committee draft's "Written: 09:22" was corrected to 09:21.
  - From now on, commit messages take their time from `date` at commit time, through a placeholder (memory updated).

## 6. Sol at 09:30, and what's next

- **All 8 v2 jobs still pending,** with no start estimate. The watcher has been running since 08:17.
- **Next:**
  - when 5536667 ends, the tool-conditioned confidence and the continuous plausibility;
  - when 5537102 ends, E9's read;
  - M1 on Olmo's §9 read when its validation completes; then the seal opens, and amendments 10 and 11 are read in
    Phase 5.
