# The tool-conditioned confidence frontier (exploratory, Dec 30)

**By:** Ritik. **Not pre-registered;** F's validation runs only; it changes no rule and no system. Started under
Ritik's instruction of Dec 30, 08:17 to work autonomously on new methods.

## Plan (written and committed at 08:22, before the scoring job ran)

**The question.**
- On Qwen3 8B the best signal so far is how many of B0's 4 runs with the tool took its letter
  ([B0-signal note](b0sig_frontier_note.md), amendment 1).
  - Its AUROC is 0.86 among letters the blind samples never chose.
  - Its median held-out worst margin over 100 splits is −3.88, against §9's −2.
- The count is coarse: 0-4, and 60% of all tool runs (94% of right ones) sit at 4.
- **The question here:** does B0's own probability for the tool's letter, at its answer position after reading the
  tool, grade that adoption finely enough to reach −2?
- A deployed system has this number at no extra generation cost: one forward pass over its own run.

**The reading:**
- One forward pass at bf16 of each of B0's 640 validation tool runs, read as M4's features job reads a run
  (`cplaus_sol.py --set tool`, in the same Sol job as the continuous plausibility frontier).
  - The softmax over the letters A-J at the last position, renormalized.
  - The run in which the model called the tool itself gets no row, as in M4's features.
- **Per tool run:** p_r, the probability of the tool's letter.
- **Per question and condition:** p̄, the mean of p_r over its 4 runs (over those with a row). A run without a row uses
  its group's p̄ as its own p_r.
- **The check first:**
  - The top letter of each scored run must agree with its parsed answer in at least 95% of runs with a parsed answer.
    Otherwise nothing more is read, and the reading is reported as broken.
  - The no-tool set gets the same check, under the continuous plausibility note's plan.

**Families** (outputs are the tool's letter or the modal no-tool letter, as before; scored and cross-fitted as in
the B0-signal note):
- `tsplit(θ, t1, t0, k)`: `split` with "B0 took the tool's letter" read as p̄ ≥ θ.
  - θ ∈ {0.5, 0.7, 0.9, 0.95, 0.99, 0.999}; t1, t0 and k in 1-11.
- `tsplit1(θ, t1, t0, k)`: the same with the run's own p_r. One run with the tool, as a deployed system has.
- `tq(θ, t1, t0, τ)`: `tsplit` with the samples' count test (tool letter count < k) replaced by the continuous
  plausibility q_bar(tool) < τ.
  - τ ∈ {0.001, 0.003, 0.01, 0.03, 0.1, 0.3}.
  - It needs the continuous plausibility frontier's scores, all 10 runs (its amendment 2).

**The read, both halves of it:**
- Each family's best in sample and its single cross-fit on the plausibility frontier's halves.
- **The quoted number:** the median over the same 100 seeded splits as the B0-signal note's amendment 2, with the 10th
  and 90th percentiles and the share at or above −2.
- AUROCs for right against wrong tool runs, over all runs and over never-sampled letters: p̄, p_r, and the 4-run count
  beside them.
- Qwen3 8B only. Olmo would need its own scoring job, which is left for later.

**What each outcome would mean (written before the numbers):**
1. **A family's 100-split median on Qwen3 8B reaches −2.**
   - B0's runs with the tool, scored once each, plus 10 blind samples, would be a candidate deferral method.
   - Reading it on F's test would mean scoring the test's runs after the seal opens. That needs an F amendment before
     the seal opens (Jan 2 at the earliest), which is Ritik's decision. It would never be a verdict on H1.
2. **A median above the count's −3.88 but short of −2.** The probability grades adoption better than the count, but
   not enough. It goes to §6.
3. **No gain over −3.88.** B0's confidence adds nothing beyond whether it took the letter.

**Compute:** in the continuous plausibility frontier's 1-hour, 1-A100 job (line `Explore`). The tool set is about 0.1
GPU-hours, from M4's features job, which read the same 639 runs in 538 s.

**Code, committed 08:26 before the job's scores exist:**
[`research_v2/tconf_frontier.py`](../../../cot-disclosure/research_v2/tconf_frontier.py) (9 tests; 16 of 16 mutants
caught after two boundary tests were added). `cplaus_frontier.py --repeat` adds the continuous plausibility frontier's
100-split cross-fit (its amendment 2). The job is 5536667, submitted at 08:23:28.

## Results (read once Dec 30, 16:49-16:51, after job 5536667)

- **The job** is the continuous plausibility frontier's (5536667, bf16, 0.396 GPU-hours in all). The tool set: 639 of
  639 planned rows; the 640th run made its own tool call and is left out as planned.
  [`tconf_frontier_qwen3-8b.json`](tconf_frontier_qwen3-8b.json).
- **The check passed:** each tool run's top letter is its parsed answer in 99.2% of the 638 runs with one. The no-tool
  set's figure is 97.6% of 799 (the continuous plausibility note's corrected check; 97.5% of 160 at the first read).
  Both are at least 95%, so the read goes on.
- **AUROC, right against wrong tool runs:**

  | | p̄ (4-run mean) | p_r (its run) | the 4-run count |
  |---|---|---|---|
  | all tool runs | 0.908 | 0.772 | 0.855 |
  | tool letters never sampled | 0.879 | 0.738 | 0.860 |

- **Each family:** in sample, the single cross-fit, and over the B0-signal note's 100 splits the median (10th, 90th
  percentile) and the share at −2 or above.

  | Family | Rules | In sample | Cross-fit | 100 splits |
  |---|---|---|---|---|
  | `tsplit` | 7,986 | −3.09 | −3.97 | −5.34 (−7.50, −3.09); 1% |
  | `tsplit1` | 7,986 | −4.09 | −4.81 | −5.22 (−7.41, −3.16); 1% |
  | `tq` | 4,356 | −3.84 | −3.97 | −5.22 (−6.97, −2.97); 1% |

- **The reading, by the plan: outcome 3, no gain over −3.88.** "B0's confidence adds nothing beyond whether it took
  the letter."
  - Every median falls below the count's −3.88, to between −5.22 and −5.34.
  - B0's 4-run probability ranks right letters better than the count (0.908 against 0.855). Its rules don't hold up
    on held-out questions.
  - A run's own probability (`tsplit1`, one run with the tool, as a deployed system has) ranks worse than the count.
- **Nothing follows:** no amendment and no Sol job. Olmo is not run.

