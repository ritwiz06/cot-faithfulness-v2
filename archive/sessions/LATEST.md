# Session log: research v2, Jan 2: E1's patching on Qwen3 8B, and Olmo's test waiting on Sol (2027-01-02 00:19 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2027-01-02](2027-01-02/DAILY_2027-01-02.md).
- **Previous log:** [1418](2027-01-01/2027-01-01_1418_A_research-v2-continue.md) (Jan 1: E1 on Olmo read, H3 reversed;
  the Sol feeder; the lead claim and title decided; v2 stays on the course accounts).

## 0. Input (Ritik)

No new message. The work goes on under "stay on the course accounts and keep going" (read Jan 1, 21:13; STATE question 47).

## 1. The patching trial passed; the full Qwen3 8B run submitted (00:19-00:20)

- **5674662,** the dry run, waited 7.3 hours and ran 00:10:29-00:17:56 on sg008 (0.124 GPU-hours). Slurm had estimated
  starts from Jan 1, 21:36 to Jan 2, 10:05.
- **Its own check passed:** 3 of 3 runs saved, 3 cuts, 0 left out; 6 probe checks against a fresh forward, largest difference
  0.0; 13.1 s a run. H5 was not read: the job prints only times, cut counts and takeover points.
- **5684535,** the full run, submitted 00:20:27 through `gate.py` on CSE 598 (0.194): 1 A100, 1:00, 45 runs left, with the
  check over all 48. It took the place the dry run left, before the feeder's 00:20 tick.
- **Next, when it ends:** copy the 48 files, check them on the Mac, read H5 once (`e1_patch.py report`).
- **The test chunks:** 8 pending; the four first ones estimated for Jan 4, 00:15-00:25 at 00:20.
- **Ledger, names and waits rows** for 5674662; 245.28 of 800; COMPUTE, section 9 and FIGURES refreshed; Figure 6 redrawn.
- **A slip, no effect:** the watcher's first restart ran in the wrong folder and stopped at once; restarted from the root.

## 2. Olmo's patching trial queued beside it (00:22)

- **5684628,** Olmo's dry run (3 runs with their own check, 1:00), submitted 00:22:54 through `gate.py` on CSE 598 (0.194). Its
  rules and its 12 questions are fixed, so it doesn't wait for Qwen3 8B's result. The cases file's sha256 matches on Sol.
- **The place:** 5671643, the base test's half b, second chunk, cancelled while pending (guarded; it never ran). It waited on a
  chunk estimated for Jan 4, 00:40, so nothing is delayed if the feeder adds it again before then.
- **Slurm's estimate** for Qwen3 8B's full run: 02:43 on Jan 2.
- **The watcher restarted** to follow both.

## 3. The lid closed and the VPN dropped (00:32-00:33)

- **The scheduled check at 00:33** couldn't resolve Sol's name. The Mac's sleep log shows the lid closed at 00:32:19 (on AC);
  the internet still works, so it is the VPN, not Sol.
- **By the standing rule** (STATE question 41) every call to Sol stopped, the watcher too. No Duo prompt was met.
- **Nothing is lost:** the feeder and the two patching jobs don't need the Mac. Nothing had started or ended by 00:23.
- **After the VPN is back:** sync, fetch and check what ended, restart the watcher.
