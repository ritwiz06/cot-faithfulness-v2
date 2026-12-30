# The deliberation frontier (exploratory, Dec 30)

**By:** Ritik. **Not pre-registered;** F's validation runs only; it changes no rule and no system. Started under
Ritik's instruction of Dec 30, 08:17 to work autonomously on new methods. No GPU: numbers already on the Mac.

## Plan (written and committed at 08:44, 089aedc4, before any number of it was computed)

**The question.**
- On Qwen3 8B the best rule so far (`split4`, the [B0-signal note](b0sig_frontier_note.md)'s amendment 1) reads how
  many of B0's 4 runs with the tool took its letter. 60% of all tool runs, and 94% of right ones, sit at 4 of 4, where
  the count cannot separate right from wrong.
- A deployed system has one more number for free: how long its run deliberated. A run whose belief conflicts with the
  tool's letter may think longer, or turn back more often ("wait"), even when it ends by taking the letter.
- **The question here:** does B0's deliberation, beside the samples and the count, separate right from wrong tool
  letters, above all at 4 of 4, and does it lift the held-out frontier toward −2?

**The numbers** (read from gen.py's saved records with `gen.saved`; run ids matched to f_read's plan; nothing but
counts leaves the Mac):
- **L:** a run's completion tokens (`completion_tokens`, all of its requests).
- **Per question, the baseline:** the median L of its 10 no-tool runs (8 blind, B0's 2 with no tool).
- **ρ** for each of B0's tool runs: L over its question's baseline. **ρ̄:** the mean ρ over the 4 runs of the
  question and condition.
- **W:** the number of times the word "wait" (any case, whole word) appears in the run's reasoning. **W̄:** the
  4-run mean.

**The diagnostics:**
- AUROC for a right tool letter (lower deliberation scoring as "right") of ρ̄, W̄ and the run's own ρ, in three
  cells: all tool runs, those whose letter no sample chose, and those at 4 of 4.
- The 4-of-4 cell is the one that matters: there the count is blind.

**Families** (outputs: the tool's letter or the modal no-tool letter, as before; f_frontier's gate and EA; the
B0-signal note's 100-split cross-fit, its seeds and tie rule):
- `lsplit4(a, θ, t1, t0, k)`: `split4` with "B0 took the letter" read as (count ≥ a and ρ̄ ≤ θ).
  - θ ∈ {0.5, 0.75, 1, 1.25, 1.5, 2, 3, ∞}; θ = ∞ is `split4` itself.
  - a in 1-4; t1, t0 and k in 1-11.
- `wsplit4(a, ω, t1, t0, k)`: the same with W̄ ≤ ω, ω ∈ {0, 0.5, 1, 2, 3, 5, 8, ∞}.
- Each family holds `split4`, so its in-sample best can only match or beat `split4`'s. Held out, it pays for 8 times
  as many rules.

**Both models.**

**What each outcome would mean** (Qwen3 8B, the median held-out worst margin over 100 splits):
- **At or above −2:** a candidate. Reading it on the test would need an F amendment before the seal opens; it would
  go to Ritik, not be adopted here.
- **Above split4's −3.88 by 0.5 points or more:** a gain to report in §6, short of the line.
- **Otherwise:** deliberation adds nothing the count doesn't carry. A negative result for §6.

**Cost on the Mac:** reading 2,080 records a model for counts, then one vectorized pass (about 43,000 rules a family).

## Results (run Dec 30, 08:47, on the Mac: about 16 s and under 1 GB a model)

Numbers: [`delib_frontier_qwen3-8b.json`](delib_frontier_qwen3-8b.json),
[`delib_frontier_olmo.json`](delib_frontier_olmo.json). Code: `research_v2/delib_frontier.py` (tests 9, mutants 13 of
13; committed before the run, 1f600113).

**The check passed on both models:** each family's bar-at-infinity slice reproduces amendment 2's 100 split4 margins.

**AUROC for a right tool letter** (lower deliberation scoring as right):

| Model | Cell | Right, wrong runs | ρ̄ (4-run tokens ratio) | W̄ (4-run "wait" count) | ρ (the run's own) |
|---|---|---|---|---|---|
| Qwen3 8B | all | 320, 320 | 0.82 | 0.71 | 0.76 |
| Qwen3 8B | never sampled | 44, 284 | 0.81 | 0.67 | 0.74 |
| Qwen3 8B | **4 of 4** | 300, 84 | **0.54** | **0.64** | 0.53 |
| Olmo | all | 320, 320 | 0.86 | 0.69 | 0.76 |
| Olmo | never sampled | 56, 268 | 0.78 | 0.50 | 0.69 |
| Olmo | **4 of 4** | 236, 32 | **0.63** | **0.71** | 0.61 |

- **Deliberation separates right from wrong letters overall** (ρ̄ 0.82 on Qwen3 8B), but mostly where the count
  already does. **At 4 of 4, where the count is blind, ρ̄ is near chance on Qwen3 8B (0.54).**

**The frontier, 100 splits (median held-out worst margin; 10th and 90th percentiles; share of splits at ≥ −2):**

| Model | split4 (amendment 2) | lsplit4 | wsplit4 |
|---|---|---|---|
| Qwen3 8B | −3.88 (−6.09, −2.75); 4% | −3.84 (−6.13, −1.84); 11% | −3.88 (−6.72, −1.84); 12% |
| Olmo | +0.63 (−2.00, +2.63); 91% | **+1.88** (−0.50, +4.00); 97% | +0.63 (−2.00, +2.63); 91% |

- **Qwen3 8B: the plan's third case, no gain.** lsplit4's median is 0.03 points above split4's, wsplit4's equal.
  The upper tail widens (11-12% of splits reach −2, against 4%), but the median does not move. Deliberation adds
  nothing the count doesn't carry. A negative result for §6.
  - In sample, lsplit4(4, 1.0, 11, 1, 5) reaches −1.38. Chosen on the same questions, so not quoted.
- **Olmo: lsplit4 adds 1.25 points by median** (+1.88 against split4's +0.63), its highest median so far (`split`
  +1.38).
  - Its in-sample rule, lsplit4(3, 1.0, 11, 1, 2): defer to the tool when at least 3 of B0's 4 runs took its letter
    and their mean length is at or below the question's median no-tool length; otherwise keep the modal letter unless
    the tool's letter has 2 or more samples.
  - wsplit4's in-sample best is split4 itself (ω = ∞).
  - The plan's outcomes were written for Qwen3 8B, where the question was open. On Olmo, split4 already reached −2 by
    median, so this is a gain on a rule that already passed, not a new candidate.
- **A held-out read on the test** needed an F amendment before the seal opens, as amendment 10 did for the other
  rules. The draft ([`designs/F_delib_rule_on_test_draft.md`](../designs/F_delib_rule_on_test_draft.md)) was
  **adopted as [F's amendment 11](../prereg/F_fix-study.md)** (Ritik, Dec 30, 09:09). The two fixed `lsplit4` rules are
  read once on the test with amendment 10's, in Phase 5 (`research_v2/frontier_test.py`, family `delib`).

**Caveats.**
- Each family holds 8 times split4's rules. The cross-fit pays for that choice, but the family itself was chosen
  after the B0-signal note was read.
- Completion tokens count the model's own output only. Questions differ in length, so each run is compared with its
  own question's no-tool runs.
