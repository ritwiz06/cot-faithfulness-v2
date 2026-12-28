# Session log: research v2, Dec 28, from 11:42: question 36's reply pasted again; already applied and carried through (2026-12-28 11:42 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-28](2026-12-28/DAILY_2026-12-28.md).
- **Previous log:** [1813](2026-12-27/2026-12-27_1813_A_research-v2-paper-skeleton.md) (the paper's skeleton;
  question 36 changed; section 4 holds Dec 28 up to this prompt: Figures 1-5, Tables 1-3 and the amendments table, the
  Mac's sleep, M1's seeds 0-1 file complete and M1's DPO on Olmo submitted).
- **Time of the prompt:** before 11:42:49, the clock of this prompt's first command.

## 0. Input (Ritik)

A pasted reply, taken as Ritik's: the same text as the Dec 27 reply on question 36, word for word.
- **Q36:** cut M1's DPO samples on Olmo to seeds 0-1 now, on cost and calendar (the samples lengthening chunk on chunk),
  decided before any pair count is known and recorded as such. Finish the seeds 0-1 file, then `dpo_set`; under 64
  training pairs, M1 on Olmo is the SFT adapter, by the pre-registered rule. Cancel any pending jobs for seeds 2-3.
- **Wording:** keep the exploratory note's "landed on or near B3's curve", not "blanket distrust".
- Continue from STATE.md.
- Its closing note: M1 on Olmo is the last verdict before the test opens; E5's rows 1-40 are still the one input only
  Ritik can give.

## 1. Already applied, and now carried through

- **Applied on Dec 27** as c8bb325 (question 36 changed, recorded as a decision on cost and calendar before any pair
  count; the seeds 2-3 jobs cancelled then; `dpo_set --seeds` added, tests first). Nothing in this paste differs from
  it, so nothing new is decided or changed.
- **Checked at 11:42:**
  - Sol's queue holds no M1 sample job at all: the seeds 0-1 file is complete, and no seeds 2-3 job is pending;
  - "blanket distrust" appears nowhere in `docs/research_v2/paper/`.
- **Carried through today** (the [1813 log](2026-12-27/2026-12-27_1813_A_research-v2-paper-skeleton.md)'s
  section 4 has each step):
  - **11:25:** chunk 20 ended, done: **the seeds 0-1 file complete, 2,976 of 2,976**;
  - **11:29: `dpo_set --model olmo --seeds 0,1`: 97 pairs, 92 training and 5 validation.** 92 ≥ 64, so **M1 on
    Olmo is trained with DPO**, not left at its SFT adapter. Seeds 2-3's 80 saved samples were left out and counted;
  - **11:30:** M1's DPO on Olmo submitted (5357317, `v2-dpo-olmo`, `--base olmo`, 1:00), with a resume chunk;
  - **11:31:** three older jobs that Slurm would start first (B3's test chunk 6, Olmo's test dry job, E1's chunk 7)
    held, so M1's DPO starts first (M1 first, Ritik, Dec 19); released once it starts.
- **A caveat for M1's read on Olmo:** only 5 validation pairs choose DPO's learning rate (Qwen3 8B had 16). The rule
  (the lower validation DPO loss of 5e-6 and 5e-5) was fixed in advance, so nothing is decided here; the choice is
  noisy, and question 34's amendment records the rate chosen.

## 2. Sol (the watcher)

- At 11:42: M1's DPO on Olmo (5357317) pending on priority, its resume chunk behind it; Olmo's base test chunk 1
  (5356438) behind its held dry job; E1's chunk 8 behind its held chunk 7; B3's test chunk 6 held. 208.68 of 800.

## 3. Waiting for Ritik

- **M1's §9 read on Olmo**, once its DPO and validation runs are in: the last verdict before the test's reader opens.
- **E5's rows 1-40** (development labels): Ritik's alone.
- **Question 34's F amendment** (M1's DPO learning rate on Olmo, B4's α = 1), before any M1 or B4 test run.
- **Figure 1's layout** (`{{DECIDE}}` in FIGURES: small multiples, as drawn, or one panel per model).
- **The amendments table's wording** for outside readers, anonymized for a double-blind venue.

## 4. Next

- **M1 on Olmo:** DPO (release the three held jobs once it starts), then its validation (dry run, then the full run,
  as on Qwen3 8B), then the §9 read with Ritik.
- **The baselines' test:** B3's last chunk on Qwen3 8B (157 left); Olmo's base chain (dry job, then chunks); then
  Olmo's B3 and B2 chains as places free. B4 on Olmo waits for question 34's amendment.
- **E1 on Olmo:** chunks 7-8 at 2:00 (question 35's option A) until M1's Olmo pipeline is through, then option C.
- **The paper:** Figure 6 and Tables 4-5 once the test and E5 are read; redraw Figures 1, 2 and 5 and regenerate
  Table 2 once M1's validation on Olmo is in.
