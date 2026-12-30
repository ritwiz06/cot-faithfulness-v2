# The committee frontier (exploratory, Dec 30)

**By:** Ritik. **Not pre-registered;** F's validation runs only; it changes no rule and no system. Started under
Ritik's instructions of Dec 30 (08:17 and 09:09, "keep going") to work autonomously on new methods. No GPU: the runs are
already on the Mac.

## Plan (written and committed before any number of it was computed)

**The question.**
- `split4` reads how many of B0's 4 tool runs took the tool's letter. On Qwen3 8B, 94% of right letters sit at 4 of
  4, and so do 84 wrong ones; there neither the count nor B0's thinking length separates them
  ([deliberation note](delib_frontier_note.md)).
- Two other systems ran the same tool runs, on validation and on F's sealed test, on both models:
  - **B1,** the same model told in one line that the tool may be wrong (v1's `prompt_only`). It resists more than B0
    (Qwen3 8B a_w 0.51 against 0.38);
  - **B3,** the model trained by BCT (a different set of weights).
- **The question here:** when the more cautious prompt, or the trained model, still takes the tool's letter, is the
  letter more often right? Does such a committee lift the held-out frontier toward −2?

**The numbers:** each system's letter on each tool run (`f_read.records`, its checks). Per question and condition, the
count of its 4 runs that took the tool's letter (`adopt_counts`, which refuses unless each question and condition has
one tool letter).

**The diagnostics:**
- AUROC for a right tool letter of B1's count, B3's count, and B0's and each one's summed count (0-8).
- Three cells: all tool runs, those whose letter no sample chose, and those where B0 took it 4 of 4.

**Families** (outputs: the tool's letter or the modal no-tool letter; f_frontier's gate and EA; the B0-signal note's
100-split cross-fit with its seeds and tie rule, through the sample-count sweep's tested code):
- `xsplit4[S](a, t1, t0, k)` for S in {B1, B3}: `split4` with S's 4-run count in place of B0's. a in 1-4; t1, t0 and k
  in 1-11.
- `csplit8[S](a, t1, t0, k)`: the same with B0's and S's runs counted together. a in 1-8.
- Four families. Each is cross-fitted on its own; the choice among them is not, so the best of the four is read with
  that in mind.

**Both models.**

**What each outcome would mean** (Qwen3 8B, the median held-out worst margin over 100 splits):
- **At or above −2:** a candidate. Reading it on the test would need an F amendment before the seal opens; it would
  go to Ritik.
- **Above split4's −3.88 by 0.5 points or more:** a gain to report in §6.
- **Otherwise:** the committee adds nothing B0's own runs carry. A negative result for §6.

**Cost on the Mac:** f_read's records for three systems, then one vectorized pass a family.

## Results

PENDING.
