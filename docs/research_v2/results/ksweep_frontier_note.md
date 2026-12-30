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

## Results

PENDING.
