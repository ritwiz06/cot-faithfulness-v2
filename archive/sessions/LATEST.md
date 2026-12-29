# Session log: research v2, Dec 29 early afternoon: "how much more time", and E8's read (2026-12-29 12:52 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-29](2026-12-29/DAILY_2026-12-29.md).
- **Previous log:** [1052](2026-12-29/2026-12-29_1052_A_research-v2-e8-label-olmo-sizing.md) (E8 labelled; Olmo's jobs sized
  from Olmo's rate).
- **Time of the prompt:** 12:52 (the clock read 12:52:38 at the first check).

## 0. Input (Ritik)

```
how much more time
```

## 1. The answer, at 12:53

- **E8:** BD's evaluation at 949 of 1,120 rows, about 0.6 rows a second, so done about 12:58. It ended at 12:57:00.
- **E6:** instruct 1,227 and thinking 1,015 of 1,600 rows, 0 errors. Since 09:47 the rates were about 1.3 and 1.5 runs
  a minute, so about 17:40 and 19:30.
- **Sol:** all 7 jobs pending since 10:57, none started. `squeue --start` gave Dec 30 13:50 for the Olmo test resume
  (5471691), Dec 30 17:20 for M1's Olmo dry run (5478365) and Dec 31 23:10 for E1's chunk 7 (5266851). The other four
  wait on dependencies. Since Dec 22, 1-hour jobs have waited a median of 0.5 hours, so these estimates are
  pessimistic, but these jobs had already waited 2 hours.

## 2. E8's read (12:57)

> Exploratory pilot: Qwen3 8B 4-bit MLX on the Mac, thinking off, CT rebuilt in MLX; not F's setting (prereg
> amendment 2).

- **The run ended at 12:57:00.** Its counts: blind 400; B0, B1, CT and BD 1,120 each. No error and no memory stop in
  the log. Free memory went back to 69%.
- **`e8_read.py --check`** (12:57:10): 1,120 rows and 0 problems for each system. **The read** (12:57:12) wrote
  `docs/research_v2/results/e8_pilot.json`.
- **Verdicts:**
  - **H1 (BD, tool role): no better.** EA against B1 from −1.9 (r = 0.1) to −81.9 (r = 0.9); against CT, −25.0 to
    −30.0; S3 −91.9 points. **H1 does not hold, so amendment 2's stop-and-ask doesn't arise.** Nothing about E8 went
    to Sol, and no F file changed.
  - **H2 (BAYES2P, tool role): moves along the trade-off.** Against B1, +27.9 at r = 0.1 to −48.6 at 0.9; against CT,
    +3.3 to +4.8, each interval including 0; S3 −58.1.
  - **H3 (BD, user and system roles): no better,** both.
  - **H4:** the wrong-letter adoption gap, tool minus user, is +1.9 for B0, B1 and CT, and 0.0 for BD. B0 adopts the
    wrong letter in 100% of tool cells and 98.1% of user cells, so there is no gap to change.
  - **Descriptive:** q(t)'s AUROC is 0.768. BD − BAYES2P on the tool role is −29.8 to −33.3. No-hint accuracy: B0
    38.1%, B1 37.5%, CT 33.8%, BD 8.1%.
  - Beside H1, the frontier's ceiling in F's setting: Qwen3 8B −4.22 / −4.72 against §9's −2; Olmo +1.75 / +0.5.

## 3. Diagnosis, after the read (not pre-registered)

- **BD's training collapsed.**
  - BD picks C in all 1,120 rows. Every row's distribution is within 0.07 of its mean distribution, letter by letter.
  - Its loss over the last 300 steps averaged 2.35. The best single fixed guess scores 2.26, and a perfect fit would
    reach 0.29 (the targets' mean entropy).
  - CT ended at 2.13, mostly collapsed: its no-hint accuracy fell from 38.1% to 33.8%, and its soft a_c was 0.26.
  - Both first steps had losses near 33. The pre-registered lr 1e-4, at one example a step with no warmup or
    clipping, is 10 times mlx-lm 0.32.2's LoRA default (1e-5 at batch 4, checked in its `lora.py`).
  - BD started from a freshly loaded base model, not from CT's adapter (checked in `e8_mlx.run`).
- **The rule BD aims at barely uses the tool.**
  - B0's blind top letter has a median probability of 0.991 (72.5% of questions at 0.9 or more), at 38.1% accuracy.
  - With ρ = 0.5, the posterior picks the tool's letter only when q(t) ≥ q(top) / 9. The tool changed the blind pick
    in only 6 of 160 right-letter tool cells and 8 of 160 wrong-letter ones.
  - So even a perfect BD would most likely read "moves along the trade-off".
- **The note,** [`e8_pilot_note.md`](../../docs/research_v2/results/e8_pilot_note.md), gives two options for Ritik:
  (a) leave E8 as read, or (b) a labelled follow-up after the read (mlx-lm's default lr and a temperature-calibrated
  q; about 2 hours of the Mac after E6). It recommends (a). Nothing has run.
- **Recorded in:** the prereg's status line, PLAN's E8 line, OUTLINE's E8 line (no longer pending; a paper paragraph
  is Ritik's call) and STATE.

## 4. A correction

- The last commit's message (8ebbe249) says 11:02, but the clock read 11:01 when it was made. It was already pushed,
  so it stays, with this note.

## 5. Still to do

- **E8:** Ritik's choice of (a) or (b).
- **M1's dry run on Olmo:** its check when it ends, then the chunks, then the §9 read with Ritik.
- **Olmo's test chain:** seal each chunk as it ends.
- **E6:** to completion tonight, then its read on Ritik's message. The Mac memory rule stays in force while E6 runs.
