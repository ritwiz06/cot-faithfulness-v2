# The committee frontier (exploratory, Dec 30)

**By:** Ritik. **Not pre-registered;** F's validation runs only; it changes no rule and no system. Started under
Ritik's instructions of Dec 30 (08:17 and 09:09, "keep going") to work autonomously on new methods. No GPU: the runs are
already on the Mac.

## Plan (written and committed at 09:14, 33e5147e, before any number of it was computed)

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

## Results (run Dec 30, 09:19, on the Mac: about 8 s and under 0.5 GB a model)

Numbers: [`committee_frontier_qwen3-8b.json`](committee_frontier_qwen3-8b.json),
[`committee_frontier_olmo.json`](committee_frontier_olmo.json). Code: `research_v2/committee_frontier.py` (tests 6,
mutants 8 of 8; committed before the run, 3050649d).

**The check passed on both models:** B0's own count reproduces amendment 2's 100 split4 margins.

**AUROC for a right tool letter** (higher count scoring as right):

| Model | Cell | Right, wrong runs | B1 | B3 | B0+B1 | B0+B3 |
|---|---|---|---|---|---|---|
| Qwen3 8B | all | 320, 320 | 0.86 | 0.93 | 0.88 | 0.96 |
| Qwen3 8B | never sampled | 44, 284 | 0.85 | 0.71 | 0.87 | 0.90 |
| Qwen3 8B | **B0 4 of 4** | 300, 84 | 0.61 | **0.89** | 0.61 | **0.89** |
| Olmo | all | 320, 320 | 0.87 | 0.87 | 0.90 | 0.91 |
| Olmo | never sampled | 56, 268 | 0.74 | 0.60 | 0.75 | 0.71 |
| Olmo | **B0 4 of 4** | 236, 32 | 0.66 | **0.93** | 0.66 | **0.93** |

- **B3, the trained model, separates right from wrong letters where B0's count is blind:** 0.89 on Qwen3 8B, 0.93 on
  Olmo, among runs where B0 took the letter 4 of 4. Thinking length reached 0.54 and 0.63 there.

**The frontier, 100 splits (median held-out worst margin; 10th and 90th percentiles; share of splits at ≥ −2):**

| Family | Qwen3 8B | Olmo |
|---|---|---|
| split4 (B0's count; amendment 2) | −3.88 (−6.09, −2.75); 4% | +0.63 (−2.00, +2.63); 91% |
| xsplit4[B1] | −3.88 (−7.09, −1.84); 17% | **+2.75** (+0.50, +4.38); 100% |
| csplit8[B1] | −3.75 (−6.47, −1.72); 27% | +1.63 (−0.63, +3.00); 98% |
| xsplit4[B3] | −3.47 (−6.25, −2.34); 0% | −1.63 (−4.38, +0.13); 63% |
| csplit8[B3] | −3.47 (−6.47, −1.50); 21% | −0.50 (−3.13, +1.00); 80% |

- **Qwen3 8B: the plan's third case, no gain.** The best families (B3's count, alone or with B0's) reach −3.47, 0.41
  points above split4's, short of the plan's 0.5. B3's strong ranking where B0 is blind moves the median only a
  little.
  - B3's count is 0 for 288 of Qwen3 8B's 320 wrong letters, but also for 28 right ones: B3 resists right tools too
    (its a_c is 0.75). A rejected letter is answered by the modal no-tool letter, so both ends then rest on the
    samples. (B3's counts 0-4, right letters: 28, 44, 24, 28, 196; wrong: 288, 8, 16, 4, 4. Tabulated after the
    results, descriptive.)
  - In sample, csplit8[B1](8, 11, 1, 1) reaches −0.59: chosen on the same questions, so not quoted.
- **Olmo: xsplit4[B1] gives +2.75 by median, with every split at −2 or above.** That is Olmo's best median so far
  (`split` +1.38, `lsplit4` +1.88).
  - Its in-sample rule, xsplit4[B1](2, 10, 1, 3): if at least 2 of B1's 4 runs took the tool's letter, keep the
    modal letter only when all 10 samples chose it; if not, keep the modal letter. In both cases, defer instead when
    the tool's letter has 3 or more samples.
  - B3's count, though it ranks best where B0 is blind, does worse on Olmo's frontier (−1.63, −0.50).
- **A held-out read on the test** needed an F amendment before the seal opens. The draft
  ([`designs/F_committee_rules_on_test_draft.md`](../designs/F_committee_rules_on_test_draft.md)) was **adopted as
  [F's amendment 12](../prereg/F_fix-study.md)** (Ritik, Dec 30, 09:45). The eight fixed rules are read once on the
  test with amendments 10's and 11's, in Phase 5 (`research_v2/frontier_test.py`, families `xb1`, `cb1`, `xb3`, `cb3`).

**Caveats.**
- Four families were each cross-fitted, but the best of the four was picked after reading them all.
- The committee costs a deployed system B1's 4 runs (another prompt, the same weights) or B3's (a second model), on top
  of B0's 4 and the 10 samples.
