# Session log: research v2, Dec 28, from 12:10: "continue from STATE.md", M1's DPO on Olmo waiting for its start (2026-12-28 12:10 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-28](2026-12-28/DAILY_2026-12-28.md).
- **Previous log:** [1142](2026-12-28/2026-12-28_1142_A_research-v2-q36-repaste.md) (question 36's reply pasted again; already
  applied and carried through).
- **Time of the prompt:** before 12:10:31, the clock of this prompt's first command.

## 0. Input (Ritik)

"continue from STATE.md".

## 1. State at 12:10

- **Sol:** nothing has started since 11:32; nothing is running.
  - **M1's DPO on Olmo** (5357317) is pending on priority, with its resume chunk (5357318) behind it. Slurm's estimate
    is Dec 29, 06:26, but that is its worst case: v2's 1-hour jobs started 4 to 141 minutes after they were eligible
    today.
  - **Held so that M1 goes first** (Ritik, Dec 19): B3's test chunk 6 (5356073), Olmo's test dry job (5356161) and
    E1's chunk 7 (5266851). Behind them: Olmo's base test chunk 1 (5356438, afterok) and E1's chunk 8 (5276277).
  - The holds stay until the DPO job starts. Releasing them now would let the older test and E1 jobs take the next
    free place ahead of M1.
- **The Mac** has been awake on AC since 11:12, with no sleep since. The watcher has been running since 11:32.
- **No new work is open that doesn't wait on Sol or Ritik:**
  - M1's validation tasks on Olmo need the DPO adapter's sha256 (`f_tasks.py --system M1 --model olmo --split
    f_validation --lora m1=<adapter>`, with the 5-question dry file and the LoRA serving-check file, as on Qwen3 8B);
  - question 34's amendment needs DPO's chosen learning rate;
  - Figure 6 and Tables 4-5 need the test and E5;
  - the rest (E5's labels, Figure 1's layout, the amendments table's wording) is Ritik's.
- 208.68 of 800.

## 2. Sol (the watcher)

- (events from 12:10 go here)

## 3. Next

- **When M1's DPO starts:** release the three held jobs.
- **When it ends:** read its log (the learning rate chosen and both validation DPO losses), copy the adapter, build
  M1's validation tasks on Olmo, then run the dry job (with `LORA_CHECK`) and the full run, as on Qwen3 8B.
- **Then:** the §9 read with Ritik, the last verdict before the test's reader opens; question 34's amendment before
  any M1 or B4 test run.
