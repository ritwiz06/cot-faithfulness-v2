# The sample-count sweep of the deferral frontier (exploratory, Dec 30)

**By:** Ritik. **Not pre-registered;** F's validation runs only; it changes no rule and no system. Started under
Ritik's instruction of Dec 30, 08:17 to work autonomously on new methods. No GPU: numbers already on the Mac.

## Plan (written and committed at 08:37, before any number of this sweep was computed)

*The heading said 08:40 until corrected: commit 40d204b0 is 08:37:32.*

**The question.**
- Every deferral family on Qwen3 8B stops short of §9's −2: the best held-out median over 100 splits is split4's
  −3.88 ([B0-signal note](b0sig_frontier_note.md), amendment 2), and the oracle is +5.91
  ([combined-signal note](combo_frontier_note.md)).
- The families read the 10 no-tool samples per question (8 blind and B0's 2 no-tool runs). One way to sharpen them
  costs only generation: more blind samples.
- **The question here:** does the frontier climb with the number of samples, fast enough that 20 or 40 samples would
  reach −2? Read by subsampling the 10 samples already there.

**The reading.**
- k ∈ {2, 4, 6, 8, 10} samples per question.
  - k < 10: 10 draws. In draw d, each question keeps the k of its 10 samples that
    `random.Random("research-v2-ksweep-20261230|<k>|<d>|<qid>").sample(range(10), k)` picks.
  - k = 10: the one draw that keeps all 10.
- **Families**, as already defined, with the bars scaled to k:
  - `either(t, k')` (samples only; [plausibility note](plaus_frontier_note.md)): t and k' in 1..k;
  - `split4(a, t1, t0, k')` (samples and B0's 4-run count; B0-signal note, amendment 1): a in 1..4; t1, t0 and k' in
    1..k+1.
- **Per draw:**
  - the in-sample best worst margin;
  - the 100-split cross-fit of amendment 2 (its seeds, its tie rule), with its median held-out worst margin.
- **Per k:** the mean, the lowest and the highest over draws of each.
- **Both models.** On Olmo the question is the other way round: how many samples its passing medians need.
- **The check first:** at k = 10 the sweep must reproduce amendment 2's 100 held-out margins for either and split4
  on both models exactly. Otherwise nothing more is read, and the sweep is reported as broken.
- **The extrapolation (crude, and labelled so):** a least-squares line of the per-k mean median against log2 k over
  the five k. Reported: its slope per doubling and its values at k = 20 and 40.

**What each outcome would mean** (Qwen3 8B, split4, the per-k mean median):
- **(a) A case for more samples:** the line reaches −2 by k = 40, its slope is at least 1 point per doubling, and the
  mean median rises from k = 8 to k = 10.
  - Then a sampling job is worth planning: 30 more blind samples on the 80 validation questions are 2,400 runs,
    about 3.75 GPU-hours at the 640 runs an hour E9's job is sized for, and as many again on the test.
  - Using them on the test would need an F amendment before the seal opens. The plan would be written, not submitted:
    v2 already has 8 jobs live, the gate's limit.
- **(b) No case:** the slope is below 0.5 points per doubling, or the mean median does not rise from k = 8 to k = 10.
  Then the limit is the signal, not the sample count. Recorded as a negative result in §6.
- **(c) Between:** reported as it is; no job.

**Cost on the Mac:** one vectorized pass per draw (numpy, a few MB), seconds per draw.

## Results (run Dec 30, 08:39-08:40, on the Mac: 7 s and 0.3 GB a model)

Numbers: [`ksweep_frontier_qwen3-8b.json`](ksweep_frontier_qwen3-8b.json),
[`ksweep_frontier_olmo.json`](ksweep_frontier_olmo.json). Code: `research_v2/ksweep_frontier.py` (tests 7, mutants
12 of 12, committed before the run: f81ee856, a873434f).

**The check passed on both models:** at k = 10 the sweep reproduces amendment 2's 100 held-out margins for either and
split4 exactly.

**Qwen3 8B: the plan's case (c), between. No job.**

| k | split4 held-out median: mean (lowest, highest) over draws | split4 in-sample best, mean | either held-out median, mean |
|---|---|---|---|
| 2 | −5.38 (−5.88, −3.50) | −4.70 | −9.64 |
| 4 | −4.85 (−7.25, −2.75) | −3.31 | −5.71 |
| 6 | −4.43 (−5.25, −3.75) | −2.77 | −5.42 |
| 8 | −4.28 (−5.00, −2.75) | −2.24 | −5.65 |
| 10 (one draw) | −3.88 | −1.84 | −5.13 |

- **split4 climbs at every step,** but slowly: 0.62 points per doubling of k. The line gives −3.36 at k = 20 and
  −2.74 at k = 40; it reaches −2 only near k = 90.
  - 90 samples on 80 questions would be about 6,400 more runs on validation and as many on the test. That is beyond
    what one exploratory line can justify, and the extrapolation is crude.
- **either (the samples alone) is flat from k = 4 to 10** (−5.7 to −5.1). Its line's slope (1.81 per doubling)
  comes from k = 2 alone (−9.6), so its extrapolation is not read.
- **The cost of choosing grows with k.** The gap between the in-sample best and the held-out median widens from 0.7
  points at k = 2 to 2.0 at k = 8 and 10: split4's grid grows with k (4 (k+1)³ policies, 5,324 at k = 10), and 40
  questions per half pay for the choice.
  - Part of what more samples buy is lost to choosing among more rules. F's amendment 10 already reads the rule fixed
    on validation (split4(4,8,1,1)) once on the test, with no choice left to pay for.

**Olmo: split4 passes by median from k = 8; at 4 and 6 it sits near 0.**

| k | split4 held-out median: mean (lowest, highest) | share of splits at ≥ −2 | either held-out median, mean |
|---|---|---|---|
| 2 | −2.30 (−4.50, +0.38) | 44% | −2.18 |
| 4 | −0.13 (−2.13, +1.88) | 81% | −0.44 |
| 6 | −0.21 (−2.25, +1.38) | 81% | −0.53 |
| 8 | +0.53 (+0.25, +1.38) | 89% | −0.08 |
| 10 (one draw) | +0.63 | 91% | −0.63 |

- By the plan's numbers Olmo would be case (a) (1.22 points per doubling), but the plan's cases were written for
  Qwen3 8B, where the question is open; Olmo's split4 already passes by median at k = 10.
- **Read the other way round:** Olmo's deferral rule needs about 8 samples per question; at 2 it loses its margin.

**Caveats.**
- k = 10 is one draw. The draws at k = 8 share 8 of 10 samples each and understate how much a fresh set of 8 would
  vary.
- The line is fitted to five points, and its form is assumed.

**What it means for the paper:** on Qwen3 8B, more samples are a slow lever (0.6 points per doubling), not the missing
signal. This is a negative result for §6, beside the B0-signal frontier's.
