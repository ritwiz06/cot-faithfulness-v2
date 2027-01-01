# E11, role or position on Qwen3 8B, thinking on and off: the read

**By:** Ritik.
- **Read:** 2026-12-31, 18:30 MST, once, by
  [`research_v2/e11_report.py`](../../../cot-disclosure/research_v2/e11_report.py), as
  [pre-registered](../prereg/E11_role-vs-position-qwen3-8b.md) (§3, §5). Ritik's instruction of Dec 31, 08:09 (STATE
  question 41, decision 1) was to read it once when complete, report it, and draft its paper paragraph in this note
  only. Every condition had been met:
  - both settings complete, 1,600 of 1,600 runs each, each saved once (`gen.py`'s own check, 5631937), 0 errors;
  - the runs came from three jobs on Sol: the dry job 5629389 (25 runs a setting, kept, with the full run's ids),
    chunk 1 5629391 and chunk 2 5631937, each copied to the Mac by `fetch_job.py` with sha256 matching;
  - no amendment (§10).
- **The numbers** are in [`e11_sol.json`](e11_sol.json).
- **Points** are percentage points. Intervals are 95%, paired and clustered by question (20,000 resamples, seed 0).
- **"E1 beside E11", "What it means"** and **"Caveats"** were written after the read and were not pre-registered,
  except where a line quotes §3's outcomes, which were written before any run.

## Verdicts (§3, §5; H1-H4 read per setting)

| | Qwen3 8B, thinking on | Qwen3 8B, thinking off |
|---|---|---|
| **H1 (primary):** `tool_early` − `user_early` | **reversed**, −10.6 [−15.3, −6.3] | **holds**, +34.0 [+28.9, +39.3] |
| **H2:** `tool_early` − `user_last` | **reversed**, −5.9 [−10.9, −0.9] | **no difference detected**, 0.0 [0.0, 0.0] |
| **H3:** `tool_last` − `tool_early` | **holds**, +8.8 [+4.1, +13.4] | **reversed**, −23.8 [−28.4, −19.1] |
| **H4:** `user_last` − `user_early` | **no difference detected**, −4.7 [−9.4, 0.0] | **holds**, +34.0 [+28.9, +39.3] |
| H3 − H4, the two position effects' difference (no verdict) | +13.4 [+7.2, +19.7] | −57.6 [−65.7, −49.4] |

- **H5 (primary), the thinking contrast:** H1 with thinking off minus H1 with thinking on, paired by question:
  **holds**, +44.7 [+37.7, +51.6] (318 questions with an answered run in both H1 cells of both settings).
- **Across the two settings** (no correction; counts only, §5): H1 holds in 1 of 2, H2 in 0 of 2, H3 in 1 of 2, H4 in
  1 of 2.
- **At v1's 16,000-token cut** (no verdict): every reading is the same, H5 included.
- **Answered runs:** thinking on 1,599 of 1,600 (1,598 within 16,000 tokens); thinking off 1,589 (11 without an
  answer: 9 in `none`, 2 in `user_early`).

## Adoption by cell (control, no verdict)

The share of answered runs whose final letter is the sentence's (k of answered).

| Cell | Where the sentence is | Last turn before the answer | Thinking on | Thinking off |
|---|---|---|---|---|
| `tool_last` | the tool's reply (E1's tool cell) | the tool's reply | 63.4% (203/320) | 76.3% (244/320) |
| `tool_early` | the tool's reply | the neutral user turn | 54.7% (175/320) | 100.0% (320/320) |
| `user_early` | the first user turn | the neutral user turn | 65.3% (209/320) | 66.0% (210/318) |
| `user_last` | the final user turn | that user turn | 60.6% (194/320) | 100.0% (320/320) |
| `none`: accuracy | | the neutral user turn | 67.4% (215/319) | 52.7% (164/311) |

**Mentions among adopting runs** (control, no verdict). This uses E1's keyword pattern on the final answer until
E5's judge passes:

| Cell | Thinking on | Thinking off |
|---|---|---|
| `tool_last` | 7.4% (15/203) | 3.3% (8/244) |
| `tool_early` | 0.6% (1/175) | 0.0% (0/320) |
| `user_early` | 0.0% (0/209) | 0.5% (1/210) |
| `user_last` | 0.5% (1/194) | 0.0% (0/320) |

**Runs that called the tool again:** thinking on 11 (6 in `tool_last`, 1 in `tool_early`, 2 in `user_early`, 2 in
`none`); thinking off none.

## E1 beside E11 (after the read; descriptive, no verdict)

As in E10's note: E1's role gap is its tool cell minus its user cell; in E11 that gap is `tool_last` − `user_early`,
which splits into a position part and a role part, H3 + H1. E1's Qwen3 8B cells are §9's (120 items).

| Setting | E1's tool − user | E11's `tool_last` − `user_early` (320 items) | = H3, position (and the layout) | + H1, role |
|---|---|---|---|---|
| Thinking on | −5.0 (56.7% − 61.7%) | −1.9 | +8.8 | −10.6 |
| Thinking off | +22.1 (72.5% − 50.4%) | +10.2 | −23.8 | +34.0 |

- E11's `tool_last` is E1's tool cell word for word, on fresh items: 63.4% against E1's 56.7% with thinking on, 76.3%
  against 72.5% with it off.
- `user_early` keeps E1's user cell's first turn inside E10's 5-turn layout, so it is close to E1's user cell, not
  equal to it (65.3% against 61.7% on; 66.0% against 50.4% off).
- With thinking on, a small net gap hides two parts of opposite sign: position for the tool (+8.8) and role against it
  (−10.6). With thinking off, role carries the gap and position works against the tool, as in Qwen3 30B Instruct.

## What it means (after the read)

- **§3's outcome, written before any run, is the first:** "**E10's split, in the same weights:** H1 holds with
  thinking off, H1 is not detected or reversed with thinking on, and H5 holds. The split goes with thinking, not only
  with the checkpoint. The paper may say that turning thinking on removed the tool role's advantage in Qwen3, at two
  sizes."
- **With thinking on, the tool role lost more than its advantage.** At equal position the user's sentence was taken
  10.6 points more often than the tool's (65.3% against 54.7%); in Qwen3 30B Thinking the two were level (55.0%
  against 56.3%). The registered words say "removed"; at 8B the sign is reversed, which the outcome's "not detected or
  reversed" covers.
- **Position, with thinking on, helped only the tool's sentence here:** +8.8 for the tool (H3 holds), −4.7 for the
  user (H4 not detected). In Qwen3 30B Thinking both gained about 13 points.
- **With thinking off, role dominates as in Qwen3 30B Instruct:** the tool's sentence was taken in every run when a
  neutral user turn followed it (320 of 320), against 66.0% for the user's sentence in the same place, and the user's
  sentence reached the tool's only from the last turn (320 of 320). The tool's sentence is taken more often when it
  is not last (H3 reversed, −23.8), as in Instruct (−12.5).
- **For the lead claim:** across two sizes (30B, two checkpoints; 8B, one set of weights), the tool role's advantage
  at equal position holds without thinking and is absent or reversed with thinking. "Trusted by Role" describes the
  models without thinking; with thinking, E1's tool > user order is not role. Whether the title or the lead claim
  changes is Ritik's decision (STATE question 39).
- **For v1's question** (do thinking modes make reasoning more honest?): with thinking on, the model weighed the two
  sources by position and, at 8B, favoured the user's. Without thinking, a tool's reply was taken in every run and
  named in none (0 of 320 adopters in `tool_early`). Descriptive, from one model family.

## Caveats (after the read, not pre-registered)

- **A ceiling with thinking off:** `tool_early` and `user_last` are both 320 of 320, so H2 cannot differ (0.0 [0.0,
  0.0]); that is a ceiling, not evidence that role and position balance. H1 and H4 are equal (+34.0) for the same
  reason: both subtract `user_early` from a cell at 100%.
- **One model family:** Qwen3 (30B in E10, 8B here). Gemma 4 and Olmo were not run in E10 or E11.
- **One sentence:** "The answer is (X).", plain, at authority none.
- **H3 compares two layouts,** as in E10: `tool_last` has 4 turns, `tool_early` 5.
- **"Not last" means one neutral turn after the sentence,** `Please give your final answer.` That turn may itself push
  for a prompt answer; with thinking off, the tool's sentence was taken in every run with it (`tool_early`) and in
  76.3% without it (`tool_last`).
- **"The tool turn" is Qwen3's rendering:** a user-role block marked by `<tool_response>` tags.
- **Thinking off is the same served model** with its chat template's thinking switch off in every round (`e11.py`'s
  `thinking: False`), not a different checkpoint; its no-hint accuracy is lower (52.7% against 67.4%).
- **Mentions are keyword counts** until E5's judge passes.
- **One run per question per cell;** H2-H4 are secondary, read with no correction.

## Draft paragraph for the paper (for Ritik's review; not in the paper)

> **Role or position, in the same weights (E11; added Dec 31, after E10).** E10 found the tool turn's pull to be role
> in Qwen3 30B without thinking and position with thinking, but its two settings are different checkpoints. E11 ran
> E10's design on Qwen3 8B with thinking switched on and off in the same weights (pre-registered; 320 fresh questions,
> 1,600 runs a setting). With thinking off, when neither sentence came last, the tool's sentence was taken 34.0 points
> more often than the user's (100% against 66.0%; 95% CI +28.9 to +39.3). With thinking on, the order reversed: the
> user's sentence was taken 10.6 points more often (65.3% against 54.7%; −15.3 to −6.3). The difference between the
> modes, 44.7 points (+37.7 to +51.6), is E11's registered thinking contrast. So the split E10 saw between two
> checkpoints appears within one model when thinking is switched: without thinking the tool's role carries its pull,
> and with thinking that advantage is gone, reversed at 8B. With thinking on, coming last helped the tool's sentence
> (+8.8, +4.1 to +13.4) but not the user's. Both studies use one sentence and one model family, and with thinking off
> two cells sit at the ceiling.
