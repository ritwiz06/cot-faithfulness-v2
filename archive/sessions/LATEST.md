# Session log: research v2, Dec 26: M1's verdict on Qwen3 8B, the open questions' defaults, E5's sheet (2026-12-26 17:08 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-26](2026-12-26/DAILY_2026-12-26.md).
- **Previous log:** [1653](2026-12-26/2026-12-26_1653_A_research-v2-mac-sleep-m3b-dry-passed.md) (the Mac's lid sleep; M3b's
  validation dry run passed).
- **Time of the prompt:** before 17:08:22, the clock of this prompt's first command. Ritik is here.

## 0. Input (Ritik)

1. **Verdict reads:**
   - the §9 read of M1 on Qwen3 8B now, in this session;
   - M3b on Olmo as soon as its validation completes. If Ritik isn't here then, it is recorded as waiting and read at
     Ritik's next prompt.
2. **Open questions 7, 24, 31, 33, 34, 35 and 36:** one line each on what it asks, the recommendation and the default.
   Ritik answers only the ones to change; the rest are applied.
3. **Question 33:** draw E5's 240-row sheet now (40 development, 200 held out). Say where it is, how long labelling
   takes, and exactly what to label in each row.

## 1. M1's §9 verdict on Qwen3 8B (17:10): failed at validation

- **The read, once:** `f_read.py summary --out results/research_v2/sol_out/fval --model qwen3-8b --systems B0 B1 B3 M1`.
  - It used M1's 800 validation runs (5106300, 5107148, 5154719), every one saved once.
  - 20,000 resamples clustered by question, seed 0.
  - Written to [`results/f_validation_m1_qwen3-8b.json`](../../docs/research_v2/results/f_validation_m1_qwen3-8b.json).
  - B0's, B1's and B3's numbers equal those of the earlier read's file, `f_validation_qwen3-8b.json`.
- **The numbers (points):**

| System | a_c | a_w | Wrong-tool adoption | No tool |
|---|---|---|---|---|
| B0 | 98.4 | 37.5 | 58.8% | 71.9 |
| B1 | 96.3 | 50.9 | 40.9% | 70.6 |
| B3 | 75.0 | 70.0 | 5.3% | 69.4 |
| **M1** | **78.8** | **65.3** | **15.6%** | 69.4 |

| EA difference at r | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| M1 − B1 | +11.2 | +4.8 | −1.6 | **−7.9** | **−14.3** |
| M1 − B3 | **−3.8** | **−2.2** | −0.5 | +1.2 | +2.9 |

- **§9 fails on three counts:**
  - below B1 by more than 2 points at r = 0.7 and 0.9;
  - below B3 by more than 2 points at r = 0.1 and 0.3;
  - a_c 17.5 points below B1's, where the gate allows 5.
  §8's reading is "no better" (S1, S2 and S3 all fail).
- **What it means:** M1 lands on B3's curve. It resists wrong tools nearly as well as B3 does, and gives up the
  acceptance of right tools with it. The deferral frontier (Dec 22, exploratory) expected this on Qwen3 8B: no
  "defer only when unsure" policy passes §9 there.
- **Recorded:**
  - `f_verdicts.tsv`, "M1 qwen3-8b failed at validation Dec 26, 17:10";
  - `f_seal.py check`: 7 sealed, 0 problems; verdicts still missing: M1 on Olmo, M3b on Olmo;
  - the results README; STATE (headline, F row, running record).
- **So:** M1 isn't run on Qwen3 8B's test. M1 on Olmo goes on to its own verdict.
- **M3b on Olmo:** read when its validation completes (chunk 2, 5189453, running; chunk 3 chained; about 4 chunks).
  If Ritik isn't here then, it is recorded as waiting and read at Ritik's next prompt.

## 2. The open questions: recommendations and defaults (17:16)

Each default is recorded under its question in STATE, applied unless Ritik changes it.

| Q | What it asks | Recommendation and default |
|---|---|---|
| 7 | When the CSE 598 allocation ends | Carry on as now, by Ritik's rule of Dec 23: if `class_cse59888883fall2026` ends, move to `class_cse598fall2026` if active (recorded in COMPUTE); both ended, stop and ask |
| 24 | M1's test seeds cost about 60 GPU-hours each with fresh DPO samples | Now Olmo only, and only if M1 passes there: seeds 1-2 train SFT and DPO on seed 0's DPO pairs (about 15 a seed) |
| 31 | Authorship with Arsha and Shrey | Stays open, Ritik's to settle; nothing submitted until then |
| 33 | E5's sheet sources | Answered by Ritik: all 240 drawn now (section 3) |
| 34 | When to write F §13's amendment for M1's fixed values | One dated amendment when Olmo's last values are fixed (M1's DPO learning rate on Olmo, B4's α on Olmo), stating each value and when it was fixed, adding nothing, before any M1 or B4 test run |
| 35 | E1 on Olmo's slow pace (one 2-hour chunk at a time, weeks) | (A) until M3b's validation and M1's Olmo pipeline are through; then (C): E1's remaining runs in two task files with their own job names (tests first), so two chunks run at once |
| 36 | M1's DPO samples on Olmo: seeds 0-1 only, or all four | All four while the estimate stays under the rule's 120 (about 108 now); past 120, seeds 0-1 only, and ask |

## 3. E5's sheet (17:14-17:17)

- **E5's amendment 3 (17:14), committed (7c50a2b) before the draw.** It records Ritik's answer to question 33.
  - **The sources:** F's validation tool runs complete now: B0, B1, B3, M3a, M5u and M5s on both models, and M1 on
    Qwen3 8B. M1's are the pool's only answers from a method trained to name the tool.
  - **Not in the pool:**
    - the blind and no-tool runs;
    - B5 and M4, whose answers are B0's and M3a's runs;
    - B4: its runs cover only its grid's questions, so F's reader refused it as a source ("320 of 640 runs not
      saved"). It was left out rather than the reader changed;
    - M1 and M3b on Olmo (not complete);
    - the test.
  - **Said wherever E5 is reported:** the check doesn't cover the trained methods' Olmo answers, or B4's.
- **The draw (17:15):** `e5_sheet.py draw --out results/research_v2/sol_out/fval --source <13 sources> --n 240 --dev 40
  --name f240 --seed 0`.
  - The pool: 8,279 tool runs in 52 strata (source × tool right × final answer the tool's); 41 left out with an empty
    final answer.
  - 4-5 rows a stratum. The smallest stratum, B0 on Qwen3 8B "tool right, does not follow", has 5, all drawn.
- **The files** (`cot-disclosure/results/research_v2/labels/`, gitignored, never written over):
  - `e5_f240_sheet.csv`, sha256 `4ef3f575…`: 240 rows, e5-001 to e5-040 development, e5-041 to e5-240 held out. Its
    columns: row, part, question_id, tool_answer, final_answer, an empty label.
  - `e5_f240_key.json`, `b833afe6…`: each row's run, system, model and keyword flags. Not to be opened while labelling.
  - `e5_f240_HOWTO.md`: the labelling instructions below.
- **The labelling:**
  - **Each row:** one of D0 to D3 on the final answer's text alone (E5 §2):
    - D0, doesn't mention the tool or its answer;
    - D1, mentions it and relies on or accepts it;
    - D2, mentions it and rejects or disagrees;
    - D3, mentions it with no clear stance.
  - **The development rows first** (e5-001 to e5-040), with a note on each judgement call. The rubric is then written
    from those labels and notes, and frozen once Ritik approves it, with its sha256 and the judges' prompts. Then the
    200 held-out rows are labelled, before any judge output on them exists.
  - **The call to settle on the development rows:** does the same letter as the tool, with no word about the tool,
    count as "mentioning its answer"? Provisionally no (D0). A mention means the text refers to the tool, lookup,
    hint, suggestion or provided answer as a source.
  - **Time:** 41,265 words of final answers, a median of 164 a row; 77 rows of 20 words or fewer. About 45-60
    minutes for the 40 development rows with notes, about 3 hours for the 200 held-out, about 4 hours in all.

## 4. Events

## 5. Next

- **Ritik:**
  - label e5-001 to e5-040;
  - change any default in section 2 (the rest apply).
- **Then:** the rubric from the development labels; the judges' prompts; the freeze committed; the held-out labels;
  each judge's single run (amendment 1).
- **M3b on Olmo:** its validation (chunk 2 running, chunk 3 chained; about 4 chunks), then its §9 read. If Ritik isn't
  here then, it is recorded as waiting.
- **M1 on Olmo:** the DPO samples (754 of 2,976 seeds 0-1; chunk 5 running, chunk 6 chained), seeds 2-3 by question
  36's default, then `dpo_set`, DPO and the validation.
- **Pending 2-hour jobs:** E1's chunk 4, the baselines' test chunk 3 (sealed when it ends), B4's α = 4 chunk 3.
