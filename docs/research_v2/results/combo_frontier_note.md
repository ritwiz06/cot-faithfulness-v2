# The combined-signal frontier (exploratory, Dec 30 overnight)

**By:** Ritik.
- **Not pre-registered.** It uses F's validation runs only, and changes no rule and no system.
- **The plan below was committed before any number was computed.** The validation runs, M4's probe result and the
  plausibility frontier had all been read before. So this is an exploratory bound, not a test.

## Plan (written Dec 30, about 02:35, before any number)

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

## Results

{{PENDING: computed after this plan's commit}}
