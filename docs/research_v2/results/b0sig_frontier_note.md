# The B0-signal frontier (exploratory, Dec 30 overnight)

**By:** Ritik. **Not pre-registered;** F's validation runs only; it changes no rule and no system. Code:
[`research_v2/b0sig_frontier.py`](../../../cot-disclosure/research_v2/b0sig_frontier.py) (7 tests, 8 of 8 mutants
caught).

## Plan (written and committed before any of its numbers)

**The question.**
- The [plausibility frontier](plaus_frontier_note.md) found where Qwen3 8B loses acceptance: the right tool letters the
  model never sampled (13.8% of right tool runs). A 10-sample count can't tell them from wrong letters, and 88.8% of
  wrong letters were never sampled either.
- [Combining the samples with M4's probe](combo_frontier_note.md) added ranking (AUROC 0.913 to 0.934) but no margin.
- One signal every deployed system already has is unused: **B0's own run with the tool**, the run each policy is scored
  on. Whether that run took the tool's letter is evidence the no-tool samples don't hold, because the model has read
  the tool's answer and reasoned about it.
- **Known before this plan:** B0's overall rates, from F's validation read (wrong-tool adoption 58.75% on Qwen3 8B).
  B0's adoption within the never-sampled cells has not been looked at.

**Families** (outputs are the tool's letter or the modal no-tool letter, as before; B0's letter is a signal, never an
answer):
- `split(t1, t0, k)`: plaus_frontier's `either(t, k)` with its confidence bar set by B0's run.
  - It keeps the modal letter when the tool's letter has fewer than k samples and the modal count is at least t1 (if
    B0's run took the tool's letter) or t0 (if it didn't). Otherwise it defers.
  - t1, t0 and k each range over 1-11 (1,331 policies). t1 = t0 is `either`.
- `bayes_b0(r1, r0)`: plaus_frontier's `bayes(ρ)`, with the prior that the tool is right set by B0's run: r1 if it took
  the tool's letter, r0 if not (361 policies). r1 = r0 is `bayes`.

**The read:**
- Each family's best policy in sample, and cross-fitted on plaus_frontier's halves (same seed): chosen on one half,
  scored on the other, both ways, pooled.
- `either` and `bayes` are recomputed beside them for reference (Dec 28: −4.22 in sample and −4.72 cross-fitted on
  Qwen3 8B; +1.75 and +0.50 on Olmo).
- B0's adoption in four cells: right and wrong tool runs, each all and never-sampled.
- **A check first:** B0's a_c and a_w, recomputed from these runs, must equal the validation read's, or the read stops.
- Both models, Qwen3 8B first. CPU only, seconds; no GPU-hours, no Sol job.

**What each outcome would mean (written before the numbers):**
1. **A family's cross-fitted worst margin on Qwen3 8B reaches −2.**
   - B0's run plus 10 blind samples would be a candidate deferral rule.
   - It costs no training, only the blind samples at test time.
   - It would be worth a pre-registered test, which is Ritik's decision. It is not a verdict, and F's rules are
     unchanged.
2. **Cross-fitted, it improves on the samples' −4.72 but stays below −2.** B0's adoption carries information the
   samples lack, but not enough to reach the line. §6 records it beside the other frontiers.
3. **No cross-fitted improvement.** B0's adoption adds nothing beyond the samples, which is one more negative for §6. A
   larger in-sample gain that vanishes cross-fitted is read as choice, not signal, as with `bayesprobe`.

## Results

{{PENDING: computed after this plan's commit}}
