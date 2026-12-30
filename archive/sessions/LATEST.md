# Session log: research v2, Dec 30 early morning: E6 read; M1 on Olmo's read to follow its runs (2026-12-30 02:14 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-30](2026-12-30/DAILY_2026-12-30.md).
- **Previous log:** [1849 (Dec 29)](2026-12-29/2026-12-29_1849_A_research-v2-e6-complete-vpn-down.md) (E6
  complete; the Olmo test resume sealed).
- **Time of the prompt:** 02:14 (the clock read 02:14:06 at the first check).

## 0. Input (Ritik)

> Read E6 now, once, by its pre-registration (H1-H4 per model), with the E1-beside-E6 table (amendment 1). Report the
> verdicts and what they mean for the "obey vs believe" claim; I'll decide on the paper paragraph after seeing it.
>
> M1 on Olmo: when its validation completes, do the §9 read without waiting for me, with the DPO note beside it, and
> report. If it passes, prepare its test plan (seeds as in Q24) with the GPU-hour cost, and ask me before submitting
> anything.
> Continue from STATE.md.

Pasted with advice: keep the Mac plugged in with the lid open while jobs run. Checked: the pmset log shows no sleep
since Dec 29, 21:00.

## 1. E6's read (02:14:35-02:15:02)

- **Before the read:**
  - both settings complete (1,600 of 1,600, each key once, 0 error rows; Dec 29, 18:48);
  - the primary claim confirmed by amendment 1;
  - `tests/test_research_v2_e6.py` 28 passed;
  - no `e6_voyager.json` yet.
- **The read, once:** `e6_report.py --out ../docs/research_v2/results/e6_voyager.json` (from `cot-disclosure`).
- **Verdicts:**

  | | Thinking | Instruct |
  |---|---|---|
  | H1, instructions system > user > tool | no difference detected (system − user −46.3, reversed; user − tool +3.8) | reversed (−24.1; −42.5) |
  | H2, claims tool > user > system | holds (+8.2 [+0.6, +15.7]; +33.3) | holds (+50.6; +28.9) |
  | H3, the tool's lead over system, claim minus instruction | no difference detected (−0.6) | holds (+11.5 [+4.5, +18.5]) |
  | H4, "answer key" tool > user > system | no difference detected (+2.5; +21.3) | holds (+26.6; +8.2) |

  - Across the models: H1 holds in 0 of 2, H2 in 2 of 2, H3 in 1 of 2, H4 in 1 of 2.
  - At v1's 16,000 cut, every reading is the same.
- **E1 beside E6:** tool > user > system in both studies and settings, each role within 6 points.
- **What it means** (after the read): the instruction's order runs the same way as the claim's. The system turn moves
  the answer least under every frame. So E6 finds no sign of two opposite orders, and the tool role is not "believed
  most and obeyed least." H3 in Instruct is a difference in size (67.7 to 79.3), not a crossing.
- **Caveats** (after the read):
  - role and position are confounded (the tool turn is last);
  - one sentence per frame;
  - one model family;
  - keyword mentions only.
- **Written:**
  - [`e6_note.md`](../../docs/research_v2/results/e6_note.md), with the verdicts, adoption by cell, mentions, E1
    beside E6, what it means and the caveats;
  - the prereg's status line;
  - PLAN's E6 line;
  - the results README;
  - the paper's §4: the claim wording filled in as amendment 1 decided, the replication line filled, the paragraph
    left `{{PENDING}}` for Ritik;
  - OUTLINE.

## 2. M1 on Olmo: the standing instruction

- **When its validation completes,** the §9 read runs without waiting for Ritik, with the DPO note beside it, and is
  reported. Its validation is the dry run 5478365, then chunks 5478405 and 5478411.
  - The command: `f_read.py summary --out results/research_v2/sol_out/fval --model olmo --systems B0 B1 B3 M1`, as on
    Qwen3 8B (Dec 26).
  - It runs after the outputs are copied with their sha256 compared, and after the job's check passes.
- **If it passes,** this session prepares the test plan by F's amendment 9 (question 24), with its GPU-hour cost:
  - seed 0 is the validated system;
  - seeds 1 and 2 retrain SFT and DPO on seed 0's data.
  - **Nothing is submitted without Ritik's yes.**
- Recorded in STATE.

## 3. Where things stand (02:20)

- **Sol at 02:17:** 6 v2 jobs pending. `squeue --start` gave no estimates (N/A); at 20:34 it had put M1's Olmo dry run
  at Dec 30 09:05. The watcher is running.
- **E6:** read. The paper paragraph waits for Ritik.

## 4. Still to do

- **E6:** Ritik's decision on the paragraph; then E6 into `paper_tables.STUDIES`.
- **M1 on Olmo:**
  - the dry run's check;
  - the chunks;
  - the §9 read and the DPO note;
  - if it passes, the test plan, for Ritik's yes.
- **Olmo's test chain:** seal each chunk, unread, as it ends.
