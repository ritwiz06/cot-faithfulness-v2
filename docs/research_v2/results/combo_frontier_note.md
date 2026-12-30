# The combined-signal frontier (exploratory, Dec 30 overnight)

**By:** Ritik.
- **Not pre-registered.** It uses F's validation runs only, and changes no rule and no system.
- **The plan below was committed before any number was computed.** The validation runs, M4's probe result and the
  plausibility frontier had all been read before. So this is an exploratory bound, not a test.

## Plan (written Dec 30 and committed at 02:23, before any number)

**The question.** The plausibility frontier ([note](plaus_frontier_note.md)) found no policy that passes §9 on Qwen3
8B: its best was −4.22 in sample and −4.72 cross-fitted, against §9's −2. It used the model's 10 no-tool samples
only. M4's probe ([design](../designs/M4_probe-gate.md)) reads a second, independent signal from the tool run's own
hidden state. Its held-out AUROC for a wrong tool was 0.892 on Qwen3 8B and 0.805 on Olmo. The plan asks whether the
two signals together leave room for a method that passes §9 in F's setting.

**Data** (all already on the Mac; no GPU, no Sol, no test run):
- B0's 640 validation tool runs per model;
- each question's 10 no-tool samples (`f_frontier.load`);
- M4's features (`sol_out/m4feat/feats_<model>.npy`; 639 rows on Qwen3 8B).

**The probe score.** Each run gets a held-out P(tool wrong) from `probe.cv_auroc` (5 folds grouped by question, seed
0, λ chosen inside each fold), as M4 computed it. A run without features (its own tool call) gets 0.5.

**Families,** each scored by f_frontier's EA and §9's point-estimate gate against B1 and B3. "Own" is the modal
no-tool letter, as in the plausibility frontier's families:
1. `probe(c)`: answer the tool's letter unless the probe's P(tool wrong) is at least c, then answer own. The grid is
   c from 0.05 to 0.95 in steps of 0.05.
2. `bayesprobe(a, b)`: the plausibility frontier's Bayes rule, with a per-run prior from the probe:
   - the rule: p(y) ∝ q(y)·(ρᵢ if y is the tool's letter, else (1 − ρᵢ)/9), and answer its argmax (the tool's letter
     on a tie);
   - the prior: logit ρᵢ = a + b·logit(1 − sᵢ);
   - the grid: a from −3 to 3 in steps of 0.5, b in {0, 0.5, 1, 1.5, 2};
   - b = 0 is `bayes(ρ)` again.
3. `stack(θ)`: answer the tool's letter when a held-out logistic P(tool right) is at least θ, otherwise own.
   - Its inputs: logit(1 − sᵢ), log((n_tool + 0.5)/10.5), the modal count / 10, and whether own is the tool's letter.
   - It is fitted in 5 folds grouped by question, seed 0.
   - The grid is θ from 0.05 to 0.95 in steps of 0.05.

**Cross-fitting:** the best policy of each family is chosen on one half of the questions and scored on the other,
both ways, pooled. This uses the plausibility frontier's own split (`halves`, its seed).

**The training check** (PLAN §2, applied here though it is not a method run): the stacker's held-out log loss must be
at most 90% of the base rate's (half the runs have the tool right, so ln 2). If not, `stack` is reported as a failed
fit.

**What each result would mean** (written now):
- **If the best cross-fitted worst margin on Qwen3 8B is at least −2:** the two signals together leave room in F's
  setting. A method that pairs M4's probe with blind sampling becomes a candidate for Ritik to decide on (a new
  pre-registration). It is not a verdict on any method.
- **If it is below −2:** Qwen3 8B's ceiling stays below §9 with every signal available on validation. That bound goes
  beside the plausibility frontier in the paper's §6.
- **Olmo** is reported the same way.
- **Reported in every case:**
  - each family's best in sample and cross-fitted;
  - the AUROCs of the probe, of the tool letter's sample share, and of the stack;
  - the oracle (defer exactly when the tool is right; otherwise own) as the ceiling.

## Results (computed 02:25-02:27, after the plan's commit)

- **Code:** [`research_v2/combo_frontier.py`](../../../cot-disclosure/research_v2/combo_frontier.py), with 10 tests;
  8 of 8 mutants were caught, with bytecode caching off.
- **Numbers:** [`combo_frontier_qwen3-8b.json`](combo_frontier_qwen3-8b.json),
  [`combo_frontier_olmo.json`](combo_frontier_olmo.json).
- **The probe's held-out AUROC reproduces M4's:** 0.892 on Qwen3 8B (639 of 640 runs scored) and 0.805 on Olmo (638
  of 640).

Worst margins in EA points against B1 or B3; §9 needs at least −2.

| | Qwen3 8B, in sample | Qwen3 8B, cross-fitted | Olmo, in sample | Olmo, cross-fitted |
|---|---|---|---|---|
| Plausibility frontier, best (samples only) | −4.22 | **−4.72** | +1.75 | **+0.50** |
| `probe(c)` | −4.97, probe(0.6) | −4.97 | −3.63, probe(0.45) | −3.63 |
| `bayesprobe(a, b)` | −3.59, (0.5, 0.5) | −6.41 | +1.13, (0, 0.5) | −2.88 |
| `stack(θ)` | −6.31, stack(0.25) | −6.34 | −1.00, stack(0.25) | −0.72 |
| Oracle (defer exactly when the tool is right) | +5.91 | | +11.75 | |

AUROC of each score for a right tool letter, against a wrong one:

| | Qwen3 8B | Olmo |
|---|---|---|
| the probe | 0.892 | 0.804 |
| the tool letter's sample share | 0.913 | 0.889 |
| the stack (both) | **0.934** | **0.900** |

- **The training check:** the stack passes on both models. Its held-out log loss is 0.319 on Qwen3 8B and 0.371 on
  Olmo, against ln 2 = 0.693: 46% and 54% of the base rate's.

## What it means (after the read)

- **This is the plan's second case.** On Qwen3 8B, no family's cross-fitted worst margin reaches −2. The best stays
  the samples-only −4.72, and the combined families do worse cross-fitted (−4.97 to −6.41).
  - Only `bayesprobe` beats the samples in sample: −3.59 against −4.22.
  - Its two halves chose different policies, and the pooled held-out score fell to −6.41. The 0.6 points it gained
    in sample were lost to the choice.
- **The probe adds separation but not margin.**
  - The stack's AUROC rises to 0.934 from the samples' 0.913.
  - §9's worst margin is set at the extremes: a_c near B1's at r = 0.9, and a_w near B3's at r = 0.1. An average
    gain in ranking doesn't move those ends.
  - On Qwen3 8B, a passing policy needs roughly a_c ≥ 0.92 together with a_w ≥ 0.66. The binding points are r = 0.9
    against B1 and r = 0.1 against B3.
  - Every family's best sits at a_c 0.88-0.91 with a_w 0.63-0.71, so one end or the other falls short.
- **Olmo:** the stack also passes cross-fitted (−0.72), but below the samples-only +0.50. Here too the probe adds
  nothing beyond the samples.
- **For the paper (§6, beside the plausibility frontier):** with every signal available on validation, the model's own
  samples and its hidden state at the answer, the bound on Qwen3 8B stays below §9's line. The room the oracle shows
  (+5.9) is not reachable from these signals. Labelled exploratory.
- **The plan's first case (a candidate method pairing M4's probe with blind sampling) does not arise.**

## Corrections

- **The plan's heading said "about 02:35".** It was written and committed by 02:23: the clock read 02:23:04 at its
  commit, aa912bae.
- **That commit's message dates Ritik's request "about 02:25".** It arrived before 02:21:22, the first clock check
  after it.
