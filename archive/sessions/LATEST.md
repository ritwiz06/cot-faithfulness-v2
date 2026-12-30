# Session log: research v2, Dec 30 morning: F's amendment 12 adopted (2026-12-30 09:45 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-30](2026-12-30/DAILY_2026-12-30.md).
- **Previous log:** [0909](2026-12-30/2026-12-30_0909_A_research-v2-amendment-11-committee.md) (amendment 11, the committee frontier).
- **Time of the prompt:** about 09:45, the time the amendment gives for Ritik's adoption.

## 0. Input (Ritik)

> adopt the committee test-read draft and keep going

## 1. F's amendment 12 (09:45-09:48)

- **Adopted at 09:45 and committed at 09:47:47** (e2d65c58), before the seal opens (before M1 on Olmo's validation
  verdict) and before any test output is read.
  - The committee rules fixed on validation are read once on the test with amendments 10's and 11's, exploratory,
    never a verdict, no GPU-hours.
  - One rule per family and model, eight in all:
    - Qwen3 8B: `xsplit4[B1] (4,8,1,1)`, `csplit8[B1] (8,11,1,1)`, `xsplit4[B3] (1,11,1,1)`, `csplit8[B3] (4,8,1,1)`;
    - Olmo: `xsplit4[B1] (2,10,1,3)`, `csplit8[B1] (5,10,1,3)`, `xsplit4[B3] (2,5,6,2)`, `csplit8[B3] (1,6,1,2)`.
  - Expectation written: Qwen3 8B fails every committee rule; on Olmo the B1 rules pass.
  - Question 34's amendment, not yet written, takes the next number (13).
- **`research_v2/frontier_test.py`, families `xb1`, `cb1`, `xb3`, `cb3`:**
  - It reads B1's and B3's letters through `f_read.records`, so under the same seal guard, once for both the rates and
    the letters; a missing letter is refused.
  - It reproduces all nine rules' committed validation numbers on both models.
  - 10 tests; 7 of 7 new mutants caught, on a passing suite. Two of my test inputs were wrong first: a fake B3 that
    took the right tool's letter on every run, and a guessed expected value, replaced by computed ones.
  - The test read is still refused: "none yet for M1 on olmo".
- **Also updated:** the amendments table (F 1-12), the draft (marked adopted), the committee note, the results README,
  and paper §6 ("nine rules") and §7 ("amendments 10, 11 and 12").

## 2. Errors

- **e2d65c58 was committed with 8 broken links.** The rule table wrote each family next to its parameters
  (a bracketed name followed at once by parenthesized numbers, in a code span), which the repo's link checker reads as a link. The check ran, but its exit status was
  hidden by a pipe through `tail` before `&&`.
  - Fixed in 80114ef4 (09:48:11): a space between the family and its parameters; the rules and every other word
    unchanged.
  - Memory updated: never pipe a check before `&&`; write such names with a space.

## 3. Sol at 09:50

- **All 8 v2 jobs still pending,** with no start estimate. The watcher has been running since 08:17.
- **Next:**
  - when 5536667 ends, the tool-conditioned confidence and the continuous plausibility, and Table 6's pending rows;
  - when 5537102 ends, E9's read;
  - M1 on Olmo's §9 read when its validation completes; then the seal opens, and amendments 10, 11 and 12 are read
    in Phase 5.
