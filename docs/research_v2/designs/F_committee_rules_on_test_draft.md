# Draft: the committee rules read once on F's sealed test (for Ritik; not adopted)

**By:** Ritik. **Written:** Dec 30, 09:22. **Status: a draft, for Ritik's decision.** It would become an F amendment
(the next number when adopted). It must be committed before the seal opens, that is, before M1 on Olmo's validation
verdict is recorded.

## Why

- The [committee frontier](../results/committee_frontier_note.md) (exploratory, Dec 30) reads B1's or B3's adoption
  of the tool's letter on the same tool runs, in place of B0's or added to it. B1 is the one-line caution prompt; B3
  is the BCT-trained model.
  - **On Olmo,** B1's 4-run count (`xsplit4[B1]`) lifts the median held-out worst margin over 100 splits to +2.75,
    with every split at −2 or above. That is Olmo's best median so far.
  - **On Qwen3 8B,** the best families reach −3.47, against split4's −3.88. B3's count separates right from wrong
    letters where B0's is blind (AUROC 0.89), but that doesn't carry to §9's ends.
- F's amendments 10 and 11 already read the other frontier rules, fixed on validation, once on the test. This draft
  adds one rule per committee family and model, read the same way: exploratory, never a verdict, no GPU-hours.

## What would be adopted

**The rules, fixed by their in-sample best on all of validation** (worst margin in EA points, in sample; then the
median over 100 splits):

| Family | Qwen3 8B | val. | Olmo | val. |
|---|---|---|---|---|
| `xsplit4[B1]` | `(4,8,1,1)` | −1.59; −3.88 | `(2,10,1,3)` | +6.38; +2.75 |
| `csplit8[B1]` | `(8,11,1,1)` | −0.59; −3.75 | `(5,10,1,3)` | +5.50; +1.63 |
| `xsplit4[B3]` | `(1,11,1,1)` | −1.34; −3.47 | `(2,5,6,2)` | +2.75; −1.63 |
| `csplit8[B3]` | `(4,8,1,1)` | −1.84; −3.47 | `(1,6,1,2)` | +3.88; −0.50 |

- `xsplit4[S](a, t1, t0, k)` is `split4` with S's count of its 4 tool runs that took the letter.
- `csplit8[S]` counts B0's and S's 8 runs together.
- **One rule per family, as in amendment 10.** All four are read, so none is picked after the fact.
- **What is read:** as amendment 10: each rule's a_c, a_w, EA on the grid, and §9's point rule against B1 and B3 on
  the test.
- **Expectation, written now:**
  - On Qwen3 8B every committee rule fails on the test.
  - On Olmo, `xsplit4[B1]` and `csplit8[B1]` pass; the B3 rules are less likely to.

## Cost and what it needs

- **GPU-hours:** none.
- **The test runs it reads are already planned** under F's amendment 8: B1's and B3's test runs on both models.
  - Qwen3 8B's are complete and sealed.
  - Olmo's B1 is in its base chain (queued). Olmo's B3 chain comes after it.
- **Code, written only if adopted:** a family `committee` in `research_v2/frontier_test.py`.
  - It reads B1's and B3's letters through `f_read.records`, which refuses the test until the seal is open and reads it
    only from the sealed folder.
  - It first reproduces the eight rules' validation numbers (rule and in-sample worst margin) from the committed JSONs.
- **Order:** adopted and committed before M1 on Olmo's validation verdict is recorded.
