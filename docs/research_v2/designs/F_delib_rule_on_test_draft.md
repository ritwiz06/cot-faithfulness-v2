# Draft: the deliberation rule read once on F's sealed test (for Ritik; not adopted)

**By:** Ritik. **Written:** Dec 30, 08:48. **Status: a draft, for Ritik's decision.** It would become an F amendment
(the next number when adopted) and must be committed before the seal opens, i.e. before M1 on Olmo's validation
verdict is recorded.

## Why

- The [deliberation frontier](../results/delib_frontier_note.md) (exploratory, Dec 30) added B0's thinking length
  to the B0-signal note's 4-run count.
  - On Olmo it lifts the median held-out worst margin over 100 splits from +0.63 (`split4`) to **+1.88** (`lsplit4`;
    97% of splits at −2 or above). That is Olmo's highest median so far.
  - On Qwen3 8B it adds nothing (−3.84 against −3.88).
- F's amendment 10 already reads the other frontier rules, fixed on validation, once on the test. This draft adds one
  more rule per model, read the same way: exploratory, never a verdict, no GPU-hours.

## What would be adopted

- **The rules, fixed by their in-sample best on all of validation** (worst margin, EA points):

| Model | Rule | val. in sample | val. median over 100 splits |
|---|---|---|---|
| Qwen3 8B | `lsplit4(4, 1.0, 11, 1, 5)` | −1.38 | −3.84 |
| Olmo | `lsplit4(3, 1.0, 11, 1, 2)` | +6.38 | +1.88 |

  `lsplit4(a, θ, t1, t0, k)`: B0 "took the letter" when at least a of its 4 runs took it and their mean completion
  tokens, over the question's median no-tool run, is at most θ. Then `split`'s rule, with bar t1 if it took the letter
  and t0 if not, and k for the tool letter's sample count.
- **What is read:** as amendment 10: each rule's a_c, a_w, EA on the grid, and §9's point rule against B1 and B3 on
  the test.
- **Expectation, written now:** Qwen3 8B fails on the test. Olmo's rule passes (validation median +1.88, 97% of
  splits at −2 or above).

## Cost and what it needs

- **GPU-hours:** none.
- **Code, written only if adopted:** an addition to `research_v2/frontier_test.py`.
  - It reads completion-token counts from the sealed `ftest-b0` and `ftest-blind` records through `gen.saved`, only
    after `f_seal.require_open()` and only from the sealed folder, as `f_read.records` does.
  - It first reproduces the two rules' validation numbers from the committed JSONs.
  - It reads no model text.
- **Order:** adopted and committed before M1 on Olmo's validation verdict is recorded. Sol's estimates put that
  verdict on Jan 1-2 at the earliest.
