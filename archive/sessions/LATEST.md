# Session log: research v2, Dec 29 morning: E8 started, M1's validation on Olmo submitted, Olmo's test dry job resubmitted (2026-12-29 09:33 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-29](2026-12-29/DAILY_2026-12-29.md).
- **Previous log:** [0838](2026-12-29/2026-12-29_0838_A_research-v2-crash-recovery-e8.md) (the overnight request, the crash, E8
  pre-registered).
- **Time of the prompt:** 09:33:58.

## 0. Input (Ritik)

- **09:33:58:** "Sol reconnected, memory is clear, start E8".
- **During the prompt,** the Dec 28 22:03 advice was pasted again, word for word (`pmset`; the morning E6 message;
  DPO estimated for Jan 2). It is out of date and was not acted on: E6 did not finish overnight (the crash), M1's
  DPO has already run, and the held jobs were released at 08:40.

## 1. E8 (09:34-09:37)

- **The check** (`e8_mlx.py check`, nothing saved): "Answer: (" plus each letter is the prefix plus one token (ids
  32-41); letter mass 1.000 on all 35 prompts; 0.6-1.5 s a pass; peak 4.92 GB.
- **Amendment 1** (09:36, 250c0e69, before any E8 run was saved; prereg §11):
  - the memory guard's floor goes from 30% to 15% free, because the loaded model brought macOS's free-memory level to
    28% and at 30% the run would have stopped itself; the 6 GB cap and the 20-minute stop are unchanged;
  - Qwen3's Hugging Face template refuses a tool-call turn whose content is None (vLLM accepts it), so the renderer
    passes an empty string;
  - the check also printed picks on its 5 training items; nothing was chosen from them.
- **The run** started at 09:36:30 on 250c0e69, detached (`nohup caffeinate -i`, pid 55657). The blind pass covers
  400 of 400; B0 was at 316 of 1,120 at 09:47:53. At about a row a second, each system takes about 19 minutes, and with
  the two trainings the run ends about 12:30-13:00. The free-memory level stayed at 24-30%.
- **The reader,** `research_v2/e8_read.py`, was written after the run started and before any evaluation row was
  looked at. It refuses the read unless each of B0, B1, CT and BD has exactly the 160 × 7 (question, cell) pairs, each
  once, with the answer and hint indices matching `items_e8.json` and each pick the argmax. Then it writes `e8.read`'s
  numbers to `docs/research_v2/results/e8_pilot.json`. It has 8 tests and catches 8 of 8 mutants (bytecode caching
  off).

## 2. Sol (09:34-09:46)

- **Ritik reopened the shared connection** (master pid 51105).
- **Recorded first (0069db23, 09:41):**
  - M1's DPO on Olmo is done (5357317 and 5357318, both COMPLETED). The rule chose 5e-6 (validation DPO loss 0.7166
    against 0.8892). The adapter (sha256 286c404e…) was copied, with matching sha256.
  - B3's test chunk 6 on Qwen3 8B (5356073) finished, so B3's chain stands at 1,600 of 1,600. It was sealed at
    09:38:36, unread.
  - The commit message says 09:42; the clock read 09:41.
- **M1's validation on Olmo submitted,** through `gate.py` (line M1), with Qwen3 8B's commands (5106294 and 5106300,
  read from `sacct`) and Olmo's files. The task files (800 runs, the dry run's 50 and the LoRA check's 10) were built
  on the Mac and copied to Sol, with matching sha256.
  - Dry run: 5471505, at 09:43:49.
  - Chunk 1: 5471514, at 09:43:59, afterok on the dry run.
- **Olmo's base test dry job, 5356161, FAILED at 09:41:21 because it hit its deadline** (it ran 08:42:13-09:41:21 on
  sg237, 0.986 GPU-hours).
  - 167 of 180 runs were saved and 13 were lost in flight, with 0 errors.
  - It ran at 480 tokens/s, a mean of 9,878 tokens a run and at most 26,327. Its 1-hour limit had been set from Qwen3
    8B's 0.18-hour dry job.
  - `GEN_CHECK` refused only on the 13 missing runs, with no prompt, steer or finish problem. Slurm then cancelled its
    afterok chunk 1, 5356438.
- **Sealed at once:** its four files were copied, with matching sha256, and sealed at 09:45:42, unread (`f_seal.py
  check`: 25 sealed, 0 problems; the only verdict still missing is M1 on Olmo).
- **The same dry command was resubmitted** as 5471691 (09:45:54), and chunk 1 was rechained as 5471701 (09:46:06,
  afterok on 5471691).
  - `gen.py` resumes, so only the 13 missing runs run, and the check covers the whole file.
  - The design is unchanged: this is the same job finishing.
- **No hold.** Three jobs are eligible, and the QoS runs 2 at a time. By eligible age Slurm takes E1's chunk 7
  (5266851), then M1's dry run, then the test resume. M1's chunk 1 becomes eligible only when its dry run ends, so it
  may wait behind the short test resume, about 20 minutes. That cost was accepted.
- **The watcher was restarted** (`research_v2/sol/watch_v2.sh`).
- **Ledger:** 211.23 of 800 (M1 71.21, Btest 13.90). COMPUTE.md was brought up to date.

## 3. E6

- At 09:47: Instruct 984 and Thinking 736 of 1,600 rows, with 0 errors. Instruct gains about 175 rows an hour and
  Thinking about 75, so Instruct should end this afternoon and Thinking tonight (sooner once Instruct frees its slots).

## 4. Still to do

- **E8:** the read, when all four systems have their 1,120 rows (`e8_read.py`), then a note and H1-H4.
- **M1's validation on Olmo:** the dry run's `GEN_CHECK`, then the chunks, then the §9 read with Ritik.
- **Olmo's test chain:** seal each chunk as it ends.
- **E6:** to completion, then its read on Ritik's message.
