# Session log: research v2, Dec 26: the Mac's lid sleep, M3b's validation dry run passed (2026-12-26 16:53 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-26](2026-12-26/DAILY_2026-12-26.md).
- **Previous log:** [0726](2026-12-24/2026-12-24_0726_A_research-v2-dpo-chunk5-unattended.md) (Dec 24-26, Ritik away
  48 hours: M1's SFT and DPO samples on Olmo, M3b's jobs, SFT and validation tasks on Olmo, questions 35 and 36).
- **Time of the prompt:** before 16:53:01, the clock of this session's first command ("Sol is reconnected, continue").

## 0. Input

- **Sol is reconnected** (Ritik). The last log had stopped work at 14:39 for Ritik to reconnect Sol.

## 1. The outage was this Mac's lid sleep, not Sol

- **The power log** (`pmset -g log`): "Clamshell Sleep" at 14:32:13 on battery (13%). After that, only dark wakes until
  the lid opened at 16:48:11 (battery 1%). The Mac is now charging.
- **So the 14:39 record was wrong about the cause.** Its one test ran during a dark wake, when the VPN's DNS was down:
  `login.sol.rc.asu.edu` got NXDOMAIN and the SSH master connection had gone. Sol ran on throughout. Corrected in
  STATE, the last log and DAILY.
- **Stopping was still right by the brief:** a new connection needed Ritik's login.
- The same failure as Dec 22, 16:24. `caffeinate -i` stops only idle sleep, not lid sleep. For unattended work the Mac
  needs power and an open lid (or an external display).

## 2. What ran on Sol meanwhile

- **M3b's validation dry run on Olmo** (5189438, 14:42:39-15:14:18 on sg031, after a 114-minute wait; 0.528 GPU-hours).
  **Both checks passed:**
  - `GEN_CHECK`: 40 of 40 runs saved once, 0 prompt or token differences, 0 model calls, 39 stop and 1 at the cap. The
    check's 10 runs were saved too.
  - **The serving check:**
    - the served adapter is the trained one: D_ab 0.051, greedy agreement 1.0;
    - it is on: D_ac 1.879 against the engines' noise floor D_cc 0.043;
    - the base is the base: D_ca 3.012;
    - 224 LoRA modules, 448 tensors, bf16.
    So the adapter changes the model's outputs, though the validation loss barely moved between SFT's epochs
    (0.21460, 0.21456).
- **Its full run's chunk 1** (5189443, 15:23:11-16:10:38, afterok on the dry run; 0.791 GPU-hours):
  - ended by its drain (from 15:53:11, emptied in 17.3 minutes);
  - 127 admitted, 127 saved, 0 lost, 0 errors, every run on `ee142320…`;
  - 127 of 640; 465 tokens/s;
  - **FAILED (exit 1) only by its own `GEN_CHECK`**, on the 513 runs left. That is by design for a chunk with runs left,
    as with M1's chunks on Qwen3 8B. Its check showed 0 prompt or token differences, 0 model calls, 125 stop and 2 at
    the cap.
- **M1's DPO samples on Olmo, chunk 4** (5188786, 15:23:11-16:12:07, after an 88.9-minute wait; 0.816 GPU-hours):
  - ended by its drain (emptied in 18.8 minutes);
  - 237 saved (seeds 0 and 1), 0 lost, 0 errors;
  - 754 of the seeds 0-1 file's 2,976;
  - a mean of 5,922 tokens a sample (a median of 3,186; 5 at the cap).
- **Started:**
  - M3b's chunk 2 (5189453) at 16:35:56 (afterany);
  - M1's chunk 5 (5192229) at 16:44:35.
  Both run on f7eb0f4. The 2-hour jobs (E1's chunk 4, the baselines' test chunk 3, B4's α = 4 chunk 3) are still pending.

## 3. What was done (16:53-16:58)

- **All three copied,** sha256 matching:
  - the dry run: 6 files, to `sol_out/fdry-m3b/`;
  - chunk 1: 4 files, to `sol_out/fval/`;
  - M1's chunk 4: 3 files, to `sol_out/m1/`.
- **Chained through `gate.py`:**
  - M1's chunk 6, 5197813 (`afterany:5192229,singleton`, 16:53:57, the seeds 0-1 file);
  - M3b's validation chunk 3, 5197814 (`afterany:5189453,singleton`, 16:54:00).
  7 live. The watcher restarted with `caffeinate`.
- **Question 36's estimate after four chunks:** 6,874 tokens a finished sample and 1.60 million finished tokens a
  GPU-hour.
  - Seeds 0-1's 2,222 left: about 9.5 GPU-hours, about 9 chunks; M1's line about 95.
  - All four seeds' 5,118 left: about 22 GPU-hours; M1's line about 108 (125 at chunk 1's length). That is under the
    rule's 120, so the default recorded at 13:56 stands: seeds 2-3 follow seeds 0-1 unless Ritik says otherwise.
- **M3b's validation pace:** 127 runs a chunk, so about 4 more chunks.
- **Records:**
  - the ledger and waits;
  - COMPUTE: the budget, the M1 and M3 cells, three job rows;
  - STATE: the correction, the results, and the F row;
  - DAILY, INDEX, TODO D23, LATEST, STATUS and the Gantt.
  - Ledger: 173.19 of 800 (M1 55.68, M3 18.66).

## 4. Events

## 5. Next

- **M1 on Olmo:** the DPO samples, seeds 0-1:
  - chunk 5 (5192229) running, chunk 6 (5197813) chained;
  - about 9 chunks left, then seeds 2-3 if the estimate stays under 120 (question 36);
  - then `dpo_set`, DPO, and the validation (a fresh out folder for its dry run).
- **M3b on Olmo:** the validation's chunk 2 (5189453) running, chunk 3 (5197814) chained; about 4 chunks in all. Then
  its §9 read in a session with Ritik.
- **M1 on Qwen3 8B:** validation complete; its §9 read in a session with Ritik.
- **Pending 2-hour jobs:**
  - E1's chunk 4 (5182212; 832 of 3,000; question 35);
  - the baselines' test chunk 3 (5181385), sealed when it ends;
  - B4's α = 4 chunk 3 (5129353).
- **Open for Ritik:** questions 7, 24, 31, 33, 34, 35 and 36.
