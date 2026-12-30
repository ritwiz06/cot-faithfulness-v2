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

## Results

PENDING.
