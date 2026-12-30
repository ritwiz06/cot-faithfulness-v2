# The continuous plausibility frontier on Qwen3 8B (exploratory, Dec 30 overnight)

**By:** Ritik.
- **Not pre-registered.** It uses F's validation runs only, and changes no rule and no system.
- **The plan below was committed before any letter probability was computed.** A speed test on 3 runs printed only
  their top letters, timing and letter mass.

## Plan (written Dec 30 and committed at 02:34)

**The question.** The plausibility frontier ([note](plaus_frontier_note.md)) ended with "the limit on Qwen3 8B is
partly the coarseness of 10 samples ... A continuous plausibility (letter probabilities) might separate those cases."
- E8 tried a learned version on a 4-bit, thinking-off testbed and was uninformative.
- The combined-signal frontier ([note](combo_frontier_note.md)) found that M4's probe adds nothing to §9's margin.
- This asks the plausibility note's question directly, on F's own runs: does the probability Qwen3 8B gives the
  tool's letter, after its own no-tool reasoning, lift the frontier to −2?

**The signal:**
- **The text:** for each of the 80 validation questions, each of its 10 no-tool runs (8 blind, B0's 2 no-tool) is
  read once as M4's features read a run: `f_runs.answer_text` (the rendered prompt, the run's own reasoning, and v1's
  close ending "Answer: (").
- **The pass:** one forward pass in Qwen3 8B 4-bit (MLX, `mlx-community/Qwen3-8B-4bit`, as E8) on the Mac. The
  softmax at the last position is renormalised over the letter tokens A-J.
- **Per question:** q̄(y) is the mean over its 10 runs.
- **The caveat:** the reasoning is F's (bf16, thinking on); only the scoring pass is 4-bit. Before any policy is
  scored, check how often the top letter matches each run's parsed answer.

**Families,** scored by f_frontier's EA and §9's point-estimate gate. "Own" is the modal no-tool letter, as before:
1. `cplaus(τ)`: answer the tool's letter when q̄(t) ≥ τ, otherwise own. The grid is τ = 10^−k for k from 0.25 to 6 in
   steps of 0.25.
2. `cbayes(ρ)`: p(y) ∝ q̃(y)·(ρ if y = t, else (1 − ρ)/9), with q̃ = 0.999·q̄ + 0.0001 (a floor). Answer its argmax
   (the tool's letter on a tie); ρ from 0.05 to 0.95 in steps of 0.05.
3. `cboth(τ, k)`: keep own only when q̄(t) < τ and fewer than k of the 10 samples chose the tool's letter, otherwise
   the tool's letter; τ on cplaus's grid, k from 1 to 3.

**Cross-fitting:** each family's best is chosen on one half and scored on the other, both ways, on the plausibility
frontier's halves.

**Also reported:**
- the AUROC of q̄(t) for a right tool letter, against the sample share's 0.913;
- q̄(t) among the right tool letters never sampled (13.8% of them);
- the oracle.

**What each result would mean** (written now):
- **If the best cross-fitted worst margin is at least −2:** a continuous signal from one forward pass a run leaves
  room. Before any method is designed, the signal is checked at bf16 on Sol, as a small features-style job queued
  after M1's validation on Olmo, and only with Ritik's yes.
- **If it is below −2:** the coarseness of 10 samples was not the limit. The bound on Qwen3 8B stands with this
  signal too, and goes beside the others in §6.
- **Olmo is not run.** Its MLX model isn't on the Mac, and Olmo's frontier already passes.

## Amendment 1 (Dec 30, 02:43, before any letter probability was read)

- **What happened:** the first scoring attempt (02:35-02:40) fed each run whole.
  - Its long runs' attention drove the Mac to sustained warning pressure (level 2, 27-30% free), and the run stalled
    at 18 of 800. It was stopped at 02:40:04 (the disk session had warned at 02:38).
  - The script now feeds each text in 512-token steps with a KV cache, as mlx-lm prefills. On the 3 longest saved
    runs, it matches the whole-run values within 1.1e-7 (peak 6.8 GB, normal pressure). Only the differences were
    computed; no saved value was looked at.
  - It also guards the Mac:
    - it waits at warning pressure, and stops if the warning lasts two minutes;
    - it stops at critical pressure;
    - an outside watch every 3 s stops it at critical pressure or below 12% free.
- **The change:** at about 290 tokens/s, all 800 runs (6.25 million tokens) would take about 6 hours.
  - So **4 of each question's 10 no-tool runs are scored**: B0's two no-tool runs, and the blind runs paired with
    right-tool run 0 and wrong-tool run 0. That is 320 runs.
  - q̄ is their mean. The sample counts in `cboth`, and "never sampled", still use all 10 runs.
  - Nothing else in the plan changes. The 18 rows of the first attempt stay in the file; only the 4 chosen runs of a
    question are read.

## Status (Dec 30, 02:50): not computed on the Mac; a bf16 job on Sol is prepared

- **The second attempt** (02:44-02:47, stepped feeding, the 320 runs) **was stopped too.**
  - The Mac returned to warning pressure (level 2, 32% free) with only a 6-7 GB job.
  - It saved 2 rows in 3.5 minutes, as the model's own memory was paged out between runs. At that pace 320 runs
    would take about 9 hours.
  - The disk session's reading: about 26 GB of idle pages are compressed or in swap, the build-up before the Dec 28
    panic, and only a restart clears it.
- **Nothing was read.** 20 rows are in the gitignored file, and no letter probability has been looked at.
- **The better route, prepared for Ritik's decision:** the same reading at bf16 on Sol, on the model F ran, pinned as
  M4's features job pins it.
  - [`research_v2/cplaus_sol.py`](../../../cot-disclosure/research_v2/cplaus_sol.py): one forward pass a run, the head
    on the last position only. Its own check refuses rows that aren't the plan's, or values that aren't finite or
    don't sum to 1. Tests: `test_research_v2_cplaus_sol.py`.
  - [`research_v2/sol/cplaus.sbatch`](../../../cot-disclosure/research_v2/sol/cplaus.sbatch): a 5-run dry pass and its
    check, then all 800 runs and the check, in one 1-hour, 1-GPU job.
  - About 6.25 million tokens: roughly 0.3-0.5 GPU-hours.
  - It needs a budget line (`Explore`, to be added to COMPUTE.md) and a place in the queue. Six v2 jobs are live, so
    the gate refuses a seventh until one ends. It would go after M1's validation on Olmo.
- **With that job,** an amendment 2 is written before anything is read: bf16, all 10 runs a question (`--all-runs`).
  The families, cross-fitting and readings stay as planned.
- **Or, after a Mac restart:** the MLX run of the 320 runs (about 2.4 hours at the speed measured on a fresh Mac),
  read by the plan as amended.

## Amendment 2 (Dec 30, 08:22, before any letter probability was read): bf16 on Sol, all 10 runs

- **The route:** the bf16 job on Sol (`research_v2/cplaus_sol.py`, `sol/cplaus.sbatch`, line `Explore`). It is
  submitted under Ritik's instruction of Dec 30, 08:17 to work autonomously on new methods. The Mac's 4-bit file
  (20 rows) is not read.
- **All 10 no-tool runs a question are scored** (800), and read with `cplaus_frontier.py --all-runs`, so q_bar is the
  mean over 10. Amendment 1's subset of 4 was for the Mac's time only.
- **Added, as the B0-signal note's amendment 2:** each family's cross-fit is also repeated over the same 100 seeded
  splits (median, 10th and 90th percentiles, share at or above −2).
- **Unchanged:** the families, the plausibility frontier's halves, the agreement check and the readings, including
  what each outcome would mean.

## Results (read once Dec 30, 16:49, after job 5536667; the check corrected at 16:52)

- **The job:** 5536667, Qwen3 8B at bf16 (`b968826`), 1 A100, 16:22:53-16:46:39 (0.396 GPU-hours, line `Explore`).
  Both sets' own checks passed: 800 of 800 no-tool runs scored, and 639 of 639 tool runs (the 640th made its own tool
  call and is left out as planned). Copied to `results/research_v2/cplaus/`, sha256 matching.
  [`cplaus_frontier_qwen3-8b.json`](cplaus_frontier_qwen3-8b.json).
- **The agreement check passed:** each run's top letter is its parsed answer in 97.6% of the 799 runs with one (mean
  letter mass 0.99998).
  - **Corrected after the first read:** that read's check covered only B0's 160 no-tool runs (97.5%). The blind
    runs' records carry the condition of the tool run they pair with, and the check kept condition "none" only, so
    it dropped the 640 blind runs.
  - The filter was fixed (`parsed_by_run`; one test, 3 of 3 mutants caught) and the read rerun at 16:52. Only the
    check's two numbers changed.
- **Each family:** in sample, the single cross-fit, and over the 100 splits the median (10th, 90th percentile) and
  the share at −2 or above. The in-sample rules are not quoted as results.

  | Family | In sample | Cross-fit | 100 splits |
  |---|---|---|---|
  | `cplaus` | −2.97 | −5.47 | −3.84 (−5.09, −1.84); 12% |
  | `cbayes` | −6.72 | −7.84 | −8.97 (−10.09, −7.84); 0% |
  | `cboth` | −2.97 | −5.47 | −3.84 (−5.09, −1.84); 12% |

  - `cboth`'s best rules are `cplaus`'s with k = 1, so the sample count adds nothing to the probability.
- **The AUROC of q̄(t) for a right tool letter is 0.947,** against the sample share's 0.913. Among tool letters never
  sampled (44 right, 284 wrong), it is 0.761. The median q̄ is 3.8e-6 for the right ones and 3.7e-8 for the wrong ones.
- **The oracle:** +5.91 (a_c 1.000, a_w 0.763).
- **The reading, by the plan: below −2.** "The coarseness of 10 samples was not the limit. The bound on Qwen3 8B
  stands with this signal too, and goes beside the others in §6."
  - Beside the samples' own family (`either`, median −5.13 in [Table 6](../paper/tables/table6_frontier.md)), the
    continuous signal moves the median to −3.84.
  - That is level with B0's 4-run count (−3.88) and its thinking length (−3.84), and short of B3's committee
    (−3.47). The signal is finer than 10 samples, but it doesn't reach −2 held out.
- **Nothing follows on Sol.** The plan's bf16 check is this job itself. Olmo is not run.

