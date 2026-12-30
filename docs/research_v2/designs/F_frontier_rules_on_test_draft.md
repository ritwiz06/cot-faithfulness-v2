# Draft: the frontier rules read once on F's sealed test (adopted as F's amendment 10, Dec 30)

**By:** Ritik. **Written:** Dec 30, 03:01, overnight. **Status: adopted** as [F's amendment 10](../prereg/F_fix-study.md) (Ritik, Dec 30, 08:17;
committed 08:17, before the seal opens). The amendment is the record, and this draft is kept as written.

## Why

- Four exploratory frontiers were each chosen on F's 80 validation questions: f_frontier (Dec 22), plausibility
  (Dec 28), combined (Dec 30) and B0-signal (Dec 30).
- Cross-fitting on halves of 40 questions is the only held-out check they have. It is noisy: one question moves a_w by
  1.25 points.
- On Qwen3 8B the best rule now passes §9 in sample (`split4(4,8,1,1)`), but not cross-fitted (−3.88).
- **F's sealed test holds the runs these rules need** on both models: B0's 4 tool runs per condition, the blind runs
  and B0's 2 no-tool runs, as in validation (`f_runs.plan`). Its sealed files include `ftest-b0` and
  `ftest-blind` for both.
- So each rule, fixed now, can be read once on test with no GPU-hours. That gives §6 a held-out number instead of a
  cross-fitted one.

## What would be adopted

- **Exploratory, never a verdict.** No H1 result, method or rule changes. The read happens only after the seal opens
  under F's amendment 8 (every validation verdict recorded). It is reported in §6 beside the validation numbers.
- **The rules, fixed by their in-sample best on all of validation** (worst margin, EA points):

| Rule | Qwen3 8B rule | val. in sample | val. cross-fitted | Olmo rule | val. in sample | val. cross-fitted |
|---|---|---|---|---|---|---|
| own confidence (f_frontier) | `sample(6)` | −6.06 | n/a | `modal(7)` | +0.25 | n/a |
| plausibility | `either(6,1)` | −4.22 | −4.72 | `either(6,3)` | +1.75 | +0.50 |
| B0's run | `split(6,1,1)` | −4.09 | −3.84 | `split(8,1,2)` | +3.25 | +0.06 |
| B0's 4 runs | `split4(4,8,1,1)` | −1.84 | −3.88 | `split4(4,11,1,2)` | +4.38 | −0.50 |

- **What is read:** each rule's a_c and a_w on test, EA on the grid, and §9's point rule against B1 and B3 on test. The
  same code applies, given test's records (`f_read.records` from the sealed folder only).
- **Validation medians over 100 random two-fold splits** (amendment 2 of the B0-signal note): Qwen3 8B `either`
  −5.13, `split` −4.94, `split4` −3.88; Olmo `either` −0.63, `split` +1.38, `split4` +0.63.
- **Expectation, written now:** on Qwen3 8B every rule fails §9 on test (validation medians −3.9 to −5.1). On Olmo,
  B0's-run rule `split(8,1,2)` is the most likely to pass (median +1.38). That is revised at 03:08 from "the
  plausibility rule", after amendment 2's medians.
- **Left out:** the combined frontier's probe families, since M4's features exist only for validation. Each frontier's
  other policies are left out too: one rule per family, fixed now.

## Cost and what it needs

- **GPU-hours:** none.
- **Code (written Dec 30, 03:04, ready if adopted):**
  [`research_v2/frontier_test.py`](../../../cot-disclosure/research_v2/frontier_test.py), with 4 tests and 7 of 7
  mutants caught. It holds the rules above as constants.
  - Before any test record, it recomputes every rule on validation and refuses unless the numbers equal the committed
    JSON files, and B1's and B3's rates equal the validation read's. Both models are reproduced.
  - It reads the test only through `f_read.records`. That refuses until every validation verdict is recorded, and
    refused at 03:04 ("none yet for M1 on olmo").
  - Committing the code adopts nothing. Running it on the test is what the amendment would allow.
- **Order:** adopted and committed before M1 on Olmo's validation verdict is recorded, since that verdict is the last
  one before the seal opens.
