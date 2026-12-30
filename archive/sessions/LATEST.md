# Session log: research v2, Dec 30 morning: Sol back; F's amendment 10 adopted; three new methods (2026-12-30 08:16 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-30](2026-12-30/DAILY_2026-12-30.md).
- **Previous log:** [0221](2026-12-30/2026-12-30_0221_A_research-v2-overnight-combo-frontier.md) (overnight).
- **Time of the prompt:** about 08:16; the watcher was restarted at 08:17.

## 0. Input (Ritik)

> Sol reconnected, restart the watcher and adopt the test-read draft Now you can continue working auotnomously, and
> improve, and find stragies to implement , find new methods.

## 1. The watcher and F's amendment 10 (08:17-08:18)

- **The watcher restarted at 08:17** (`watch_v2.sh`, background). It watches the 6 v2 jobs queued then, and it exits
  when any v2 job starts running.
- **F's amendment 10, adopted by Ritik at 08:17** (9e542ad7, 08:18:39), before the seal opens and before any test
  output is read.
  - The deferral rules fixed on validation are read once on the test in Phase 5 (`research_v2/frontier_test.py`).
    The reading is exploratory, never a verdict, and costs no GPU-hours.
  - The amendments table was regenerated (F 1-10).
  - Paper §6 got a `{{TEST}}` placeholder, §7 an exploratory line.

## 2. What this session chose, and why

- **Every deferral family on Qwen3 8B stops short of −2.** The best held-out median over 100 splits is −3.88
  (`split4`); the oracle is +5.9. The limit is the signal, so the new methods are new signals or more of one:
  - **the tool-conditioned confidence** (B0's own probability for the tool's letter; one forward pass, no generation);
  - **the continuous plausibility** at bf16 on Sol (its two Mac attempts were stopped overnight for memory);
  - **E9, the self-consistency decision pass:** M3a's pass shown the model's own 8 blind answers. This is the first
    method that changes the system, not only the deferral rule;
  - **the sample-count sweep:** would more blind samples help? No GPU.
- **Sol has room.** The gate allows 8 submitted v2 jobs (Ritik, Dec 22); 6 were queued. Both new jobs are 1 A100 for
  1 hour on a new budget line, Explore (cap 10 GPU-hours, COMPUTE.md).

## 3. The tool-conditioned confidence and the continuous plausibility (08:22-08:26; one Sol job)

- **Plan before any probability:** ae51b330 (08:22:33).
  - [`tconf_frontier_note.md`](../../docs/research_v2/results/tconf_frontier_note.md): families `tsplit`, `tsplit1`
    and `tq`; a 95% top-letter agreement check; what each outcome would mean.
  - The continuous plausibility note's amendment 2: bf16, all 10 runs, the 100-split cross-fit.
  - `cplaus_sol.py --set tool` scores B0's 639 tool runs (the rows M4's features read).
- **Reader:** `tconf_frontier.py`, 9 tests, 16 of 16 mutants caught; `cplaus_frontier.py --repeat` (636145a1,
  08:26:28).
- **Job 5536667, v2-cplaus-qwen3-8b,** submitted 08:23:28 through gate.py (class_cse59888883fall2026, line Explore).
  Pending on priority at 08:35; Slurm gives no start estimate.

## 4. E9, the self-consistency decision pass (08:29-08:35; one Sol job)

- **Pre-registration before any E9 model call:** 63f2b4e3 (08:31:39),
  [`E9_self-consistency-decision-pass.md`](../../docs/research_v2/prereg/E9_self-consistency-decision-pass.md).
  - M3a's decision pass, with its note giving the distribution of the question's 8 blind answers.
  - H1: §9's rule on point estimates on Qwen3 8B's validation.
  - H2: the margin against B3 at r = 0.1 above M3a's (paired, question-clustered bootstrap).
  - H3: descriptive, split by whether the tool letter is among the blind answers.
- **Task writer:** `e9_tasks.py`, 4 tests, 8 of 8 mutants caught. 640 runs; seeds equal M3a's; copied to Sol and its
  sha256 checked there.
- **Job 5537102, v2-gen-e9-qwen3-8b,** submitted 08:32:07 with GEN_CHECK (1 A100, 1 hour, line Explore). Pending on
  priority.
- **Reader before any output:** `e9_read.py` (c3d4a3a1, 08:35:18). It first reproduces M3a's rates (on the Mac: 640
  runs, worst margin −10.0, check passed). 5 tests; 8 of 8 mutants caught, the last after a test for "a positive
  difference whose interval reaches 0 does not hold" was added.

## 5. The sample-count sweep (08:37-08:41; no GPU)

- **Plan before any number:** 40d204b0 (08:37:32). Code: f81ee856 (08:39:29), with a873434f (08:39:39; see §7).
  - `ksweep_frontier.py`: 7 tests, 12 of 12 mutants caught. The vectorized policies equal the Python ones, and the
    cross-fit equals b0sig's.
- **Run 08:39-08:40, 7 s and 0.3 GB a model.** The check passed on both models: at k = 10 the sweep reproduces
  amendment 2's 100 margins exactly.
- **Qwen3 8B: the plan's case (c), no sampling job.**
  - `split4`'s held-out median, by k = 2, 4, 6, 8, 10: −5.38, −4.85, −4.43, −4.28, −3.88. That is 0.62 points per
    doubling; a crude line reaches −2 only near k = 90.
  - The samples alone are flat from k = 4 to 10.
  - The in-sample best runs 2.0 points above the held-out median at k = 8 and 10: choosing among more rules costs
    more.
- **Olmo:** `split4` passes by median from k = 8 (+0.53, +0.63) and sits near 0 at k = 4 and 6.
- **Written** (cba5341e, 08:41:19):
  [`ksweep_frontier_note.md`](../../docs/research_v2/results/ksweep_frontier_note.md), the two JSONs, the results
  README, paper §6 ("More samples?").

## 6. The deliberation frontier (08:44-08:49; no GPU)

- **Plan before any number:** 089aedc4 (08:44:58). Code: 1f600113 (08:47:18).
  - `delib_frontier.py`: 9 tests, 13 of 13 mutants caught, 5 of them after added tests.
  - The signal is B0's thinking length: completion tokens over the question's median no-tool run, and its "wait"
    count. Both are counts only; no model text leaves the script.
- **Run 08:47, about 16 s and under 1 GB a model.** The check passed: each family's bar-at-infinity slice reproduces
  amendment 2's split4 margins.
- **Qwen3 8B: no gain.** The length separates right from wrong overall (AUROC 0.82), but where all 4 runs took the
  letter it is near chance (0.54). Median held out −3.84 against −3.88.
- **Olmo: +1.88 against +0.63,** its best median so far (97% of splits at −2 or above).
- **A draft for Ritik** ([`F_delib_rule_on_test_draft.md`](../../docs/research_v2/designs/F_delib_rule_on_test_draft.md)):
  read the two fixed `lsplit4` rules once on F's sealed test, like amendment 10. Not adopted; it would have to be
  committed before the seal opens.
- **Written** (b723aa20, 08:49:19): the note, the JSONs, the results README, paper §6 ("A fifth signal").

## 7. Errors

- **f81ee856's message says it holds the plan's heading correction (08:40 to 08:37); it doesn't.** The edit was run
  with `../.venv/bin/python` from the repo root, failed, and the commit went through without it. Its message also says
  08:43, while it was made at 08:39. Fixed in a873434f, whose message says so.
  - Since then, an edit and its commit run chained with `&&`.
- **The plan's heading first said 08:40,** written before the clock was checked; corrected to 08:37.

## 8. Sol at 08:49, and what's next

- **8 v2 jobs listed by squeue, all pending** (the gate's limit), none running; unchanged from 08:35.
  - M1 on Olmo's chain is first by priority; the two new ones are last.
  - None has a start estimate.
- **Next:**
  - when 5536667 ends: score the tool-conditioned confidence and the continuous plausibility by their notes;
  - when 5537102 ends: E9's read, once, by its pre-registration;
  - M1 on Olmo's §9 read when its validation completes (Ritik's standing instruction), then the seal opens and
    amendment 10's test read runs in Phase 5.
