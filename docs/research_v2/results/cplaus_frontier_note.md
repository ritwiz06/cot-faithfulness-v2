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

## Results

{{PENDING: computed after this plan's commit}}
