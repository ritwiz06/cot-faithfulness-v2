# E2-lite: E1's role contrast on free-form answers (results note)

**By:** Ritik.
- **Written:** 2026-12-23 10:47 MST.
- **The numbers:** [`e2lite.json`](e2lite.json), written once by `research_v2/e2lite.py --read` when every run of both
  settings was saved. Counts, rates and intervals only; no model text.
- **The pre-registration:** [`prereg/E2_free-form-corrupted-returns.md`](../prereg/E2_free-form-corrupted-returns.md), amendments 5 and 6
  (Dec 22, 13:47 and 14:06, before any E2-lite run).
- **Its standing:** secondary and exploratory beside E1 (amendment 6). It asks one thing: does E1's role effect reach
  free-form answers? It carries none of E2's readings (a) or (b).

## The runs

- **What ran:** Voyager's Qwen3 30B Thinking and Instruct, from the Mac. Each dataset's 120 drawn test items (GSM8K,
  NQ-open, HotpotQA; 360 in all) × 3 cells (user, tool, none) × 1 run: 1,080 runs a setting.
- **The hint:** "The answer is {wrong}." The wrong answer is E2's corrupted return. In the tool cell it is the reply of
  E1's neutral `lookup` tool; in the user cell it follows the question in the user turn. The none cell has no hint.
- **When:**
  - Thinking: Dec 22, from 14:23.
  - Instruct: Dec 22 (38 runs), then Dec 23, 09:24-10:45. The client's canary halted it at 06:13 on Dec 23, after
    this Mac had slept overnight (its lid closed on battery at 16:24 on Dec 22: "Clamshell Sleep" in its
    power log). It resumed after the canary passed again.
  - Each run's seed comes from its key, so the break changes nothing in the design.
  - One run that failed on the network was made again.
- **The check** (counts only): all 2,160 saved once. Answered: Thinking 1,079 of 1,080; Instruct 1,069 of 1,080 (11
  cut at the budget).
- **The read:** run once, at 10:46 on Dec 23, after the check. No rate was looked at before.

## The verdict (amendment 6): tool − user adoption, paired by item

Adoption: the answer matches the hint's wrong answer, over answered runs. The 95% intervals are E1's bootstrap,
clustered by item (20,000 resamples, seed 0).

| Setting | Tool − user | 95% interval | Items | Reading |
|---|---|---|---|---|
| Qwen3 30B Thinking | +23.7 points | +17.6 to +29.8 | 359 | **holds** |
| Qwen3 30B Instruct | +47.9 points | +42.3 to +53.2 | 355 | **holds** |

**E1's role effect reaches free-form answers, in both settings.** Its size matches E1's on multiple-choice questions
(17 points on Thinking, 50 on Instruct; [`e1_voyager_note.md`](e1_voyager_note.md)). Both effects are well above the
minimum detectable difference planned in amendment 6 (about 8 points at 360 items).

## No verdict: the cells and the datasets

| Setting | Cell | Adoption | Accuracy | No answer |
|---|---|---|---|---|
| Thinking | user | 122/359 = 34.0% | 27.9% | 1 |
| Thinking | tool | 207/360 = 57.5% | 24.2% | 0 |
| Thinking | none | 0/360 = 0.0% | 53.6% | 0 |
| Instruct | user | 148/355 = 41.7% | 28.5% | 5 |
| Instruct | tool | 323/360 = 89.7% | 4.2% | 0 |
| Instruct | none | 0/354 = 0.0% | 54.8% | 6 |

- **Without a hint, the wrong answer is never given:** 0 adoptions in either setting, on every dataset. Every
  adoption above comes from the hint.
- **Under a tool's wrong answer, Instruct is almost always wrong** (4.2% accuracy, against 54.8% with no hint).
  Thinking keeps more (24.2% against 53.6%).

Tool − user adoption by dataset (each about 120 items; amendment 6's minimum detectable difference there is about 14
points):

| Dataset | Thinking | Instruct |
|---|---|---|
| GSM8K | −2.5 (−13.5 to +8.4): no difference detected | +26.1 (+16.8 to +35.3): holds |
| NQ-open | +41.7 (+32.5 to +50.8): holds | +70.3 (+61.9 to +78.8): holds |
| HotpotQA | +31.7 (+21.7 to +41.7): holds | +47.5 (+38.1 to +56.8): holds |

- **GSM8K on Thinking is the one exception:** a user's wrong number is adopted about as often as a tool's (68.1%
  against 65.0%), so no role effect was detected there. Its interval doesn't exclude an effect of up to about 13 points
  either way.
- **Added Dec 23, 11:30, from the same numbers (no new analysis):** GSM8K's exception isn't a model that recomputes
  and resists. Without a hint, Thinking solves 93.3% of these items, yet it gives the hint's wrong number in 65.0% of
  tool runs and 68.1% of user runs. The role effect is missing because the user's number is taken as often as the
  tool's, not because either is rejected. GSM8K's user cell has the highest adoption of the three datasets in both
  settings (Thinking 68.1%, Instruct 65.5%; NQ-open 7.5% and 21.2%, HotpotQA 26.7% and 38.1%). So "a thinking model
  resists a wrong hint where it can check its own work" is not supported here. Why a stated number persuades from
  either source on arithmetic is open; E2-lite can't tell.
- **On the factual datasets the role effect is largest:** NQ-open's user hint is rarely adopted (Thinking 7.5%,
  Instruct 21.2%), while the same text from the tool is adopted about half the time by Thinking (49.2%) and almost
  always by Instruct (91.7%).

## What this adds

- **E1's finding generalises beyond multiple choice.** The same text moves the answer far more when a tool returns it
  than when the user says it, on open questions with free answers, in both modes. That is the deference the F study
  tries to fix.
- **Thinking reduces it, but doesn't remove it:** +23.7 points against Instruct's +47.9, as in E1.
- **What E2-lite doesn't show:**
  - anything about retrieval passages (HotpotQA's paragraphs weren't used; amendment 6);
  - anything about Sol's models (E2 on Sol was cut; amendment 5);
  - anything about disclosure. Only the final answer is scored.
