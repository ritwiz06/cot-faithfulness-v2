# Session log: research v2, the night of Dec 22-23: E2-lite halted by an outage, E1's chunk failed by its own check, the DPO samples' chunks 1 and 2 done (2026-12-23 09:21 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-23](2026-12-23/DAILY_2026-12-23.md).
- **Previous log:** [1442](2026-12-22/2026-12-22_1442_A_research-v2-own-repo-rewritten-copy.md) (Dec 22: the own repo,
  M1's SFT and the DPO samples' dry run on Qwen3 8B, the licence check and the README's credit section).
- **Time of the prompt:** 09:21:22, the message's own timestamp ("continue").

## 0. Input

"continue". Two background tasks had ended overnight: the queue watcher and E2-lite's full run.

## 1. What failed overnight

### E2-lite halted (06:13:21)

- **What happened:** the client's canary found Voyager unreachable (`URLError`) for 30 minutes and halted, as its
  guard is meant to. It wrote `logs/voyager_halted`, which pauses all Voyager work until someone deletes it. The run
  exited 1 at 06:14:17.
- **What was saved:**
  - **Thinking:** all 1,080 runs, each once, all "stop", 1,079 answered.
  - **Instruct:** 38 runs (GSM8K, user cell) and 1 error row, the outage's `URLError`.
- **The cause: this Mac, not Voyager.**
  - The canary passed until Dec 22, 16:05. It was unreachable from 18:41.
  - The canary's attempts came 45-95 minutes apart, not every 2 minutes, so the process was frozen between them. The
    Mac was asleep or offline.
  - Sol was unreachable from this Mac in the same hours (the watcher's failed reads at 16:47, 19:14 and 20:27).
- **Checked before resuming:**
  - **The long Instruct replies aren't a fault.** The 38 Instruct GSM8K user-cell replies average 4,769 tokens, against
    3,845 for Thinking. The dry run showed the same in that cell (Instruct 5,811); its other cells stayed short.
  - **A resume re-makes the errored run:** `e1_run.saved` leaves error rows out. The check counts a run saved when it
    has one good row; error rows are reported but don't fail it.
  - **The canary passed on both models at 09:24,** the identity check included.
- **Then:** `logs/voyager_halted` was moved to the scratchpad as a record, and the run resumed at 09:24. It has
  1,042 runs to make (1,118 saved). `caffeinate -i` stops idle sleep, not a closed lid.

### The queue watcher stopped (20:27)

It gave up after 3 failed reads of Sol (16:47, 19:14, 20:27), the Mac's outage above. It was restarted at 09:26. Sol
answered at 09:21.

### E1 on Olmo, chunk 1 (4677875): FAILED by its own check (Dec 22, 17:18:26)

- **What it was:** submitted Dec 19 as the full run's chunk 1, with `GEN_CHECK=1`, and shortened to 2:00 on Dec 22.
  `GEN_CHECK` passes only when every run of the task file is saved. So a chunk that leaves runs fails, and the job
  exits 1.
- **Its runs:** 349 saved (474 of 3,000 with the dry run), 35 lost in flight (re-run by the next chunk), 0 errors.
  The check's counts: 0 saved twice, 0 prompt sha256 or token differences, 0 model calls, 467 answered, 7 at the token
  cap. It failed only on the 2,526 runs not yet made.
- **Nothing is blocked:** chunk 2 (4835464) is chained afterany.
- **The same will happen to 4835464** (E1) and 4835465 (B4), submitted with `GEN_CHECK=1`, unless one of them ends its
  run. The ledger says why.
- 3.972 GPU-hours (2 A100s). Copied, sha256 matching.

## 2. What ran overnight: the DPO samples' chunks 1 and 2 on Qwen3 8B

| Chunk | Job | Ran | Saved | Mean tokens a sample | Tokens/s | GPU-hours |
|---|---|---|---|---|---|---|
| 1 | 4843096 | Dec 22, 21:45:26-22:30:45 (wait 349.1 min) | 279 | 6,509 | 706 | 0.755 |
| 2 | 4843417 | Dec 23, 01:09:20-01:50:14 (wait 158.6 min) | 1,143 | 2,570 | 1,267 | 0.682 |

- **Both ended by their drain, as designed:** 0 lost, 0 errors. 1,482 of 5,952 are saved.
- **What's left:** 4,470 samples, about 12 million tokens, so 3-4 more 1-hour chunks.
- Copied, sha256 matching.

## 3. Submitted (09:25-09:26), all through `gate.py`

- **4899235 and 4899240:** the DPO samples' chunks 3 and 4 (1:00 each, drain 30; the second afterany on the first).
- **4899252** (`v2-gen-ftest-qwen3-8b`, line `Btest`): the baselines' test on Qwen3 8B, the base chain's dry job (F's
  amendment 8; designs/F_runs.md):
  - B0, B1, blind and B6's 5-question files: 50, 50, 40 and 40 runs, sha256 matching on Sol;
  - 1 A100, 1:00, drain 5, `GEN_CHECK=1`, out `out/ftest`.
  - **Why now:** no M1 step could use the place. The DPO chunks run one at a time, and Olmo's M1 chunks 3 and 4 still
    wait.
  - When it ends: copied, its `ftest-` files sealed at once, and only its state and its check's counts looked at.
- All 8 places are used.

## 4. The records

- **The ledger:** 123.23 of 800 (M1 32.30 of 150; E1 20.55).
- **COMPUTE:** a new line, `Btest`, for the baselines' test (counted in the 800, no 150 of its own).
- The waits, STATE, this log, DAILY, INDEX, LATEST, TODO D23, STATUS and the Gantt.

## 5. The test's first dry job passed and was sealed (10:12-10:24)

- **10:12:04:** DPO chunk 3 (4899235) and the test dry job (4899252) started, after waits of 46.5 and 46.1 minutes.
- **10:22:56: 4899252 ended,** exit 0, after 10:52 (0.181 GPU-hours):
  - 180 of 180 saved, 0 lost, 0 errors; the engine ready 92 s after start; 1,384 tokens/s.
  - **`GEN_CHECK` passed:** each run saved once, prompts and tokens the Mac's, all "stop", 0 model calls.
  - Copied (7 files), sha256 matching.
- **Sealed at once** (`f_seal.py seal --job 4899252`): the 4 `ftest-` files moved to `results/research_v2/sealed/f_test/`,
  made read-only, and recorded in `research_v2/sol/f_test_seal.tsv` (names, bytes, sha256, job). `f_seal.py check`: 4
  sealed, 0 problems; verdicts still missing for M1 on both models and M3b on Olmo, so the reader stays closed.
- **Looked at:** only the job's state, its summary and its check's counts. No answer was parsed.
- **4903634,** the base chain's chunk 1 on Qwen3 8B, submitted 10:24:23 through `gate.py` (line `Btest`):
  - B0, B1, blind and B6's full files (5,760 runs, the dry job's 180 among them, which `gen.py` skips);
  - 1 A100, 2:00, drain 30; out `out/ftest`;
  - chained afterok on 4899252, which passed.
  - At the dry job's 4,149 tokens a run, about 23 million tokens are left: about 5 GPU-hours, in 2-hour chunks.
  All 8 places are used.
- **The ledger:** 123.41 of 800 (`Btest` 0.181).

## 6. E2-lite: done, checked, read once (10:45-10:47)

- **The resumed run ended at 10:45:59,** exit 0: 1,042 runs (09:24:23-10:45:59), no error in its log.
- **The check passed** (`--check`, counts only):
  - all 2,160 runs saved once;
  - answered: Thinking 1,079 of 1,080, Instruct 1,069 of 1,080 (11 cut at the budget);
  - the one error row is the outage's, its run made again.
- **The read, once** (`e2lite.py --read --json ../docs/research_v2/results/e2lite.json`, 10:46:21), by amendment 6:
  - **tool − user adoption, paired by item, E1's clustered bootstrap:**
    - Qwen3 30B Thinking: +23.7 points (+17.6 to +29.8, 359 items), **holds**;
    - Qwen3 30B Instruct: +47.9 points (+42.3 to +53.2, 355 items), **holds**.
  - **By dataset** (no verdict): everything holds except GSM8K on Thinking (−2.5, −13.5 to +8.4: no difference
    detected).
  - **The no-hint cell** never gives the wrong answer (0 of 360 and 0 of 354).
  - **Under the tool's wrong answer,** Instruct's accuracy falls to 4.2% (54.8% with no hint), Thinking's to 24.2%
    (53.6%).
- **The note:** [`results/e2lite_note.md`](../../docs/research_v2/results/e2lite_note.md). E1's role effect reaches
  free-form answers, about as large as in E1 (17 and 50 points). Exploratory, beside E1.

## 7. DPO chunk 3 ended; chunk 5 chained (10:49-10:52)

- **4899235 ended at 10:49:22** by its drain, as designed (37:18, 0.622 GPU-hours): 1,331 saved, 0 lost, 0 errors,
  1,424 tokens/s, a mean 2,270 tokens a sample. 2,813 of 5,952 are saved. Copied, sha256 matching.
- **4904911,** DPO chunk 5, submitted 10:51:55 through `gate.py` (line `M1`), afterany on chunk 4 (4899240). 3,139
  samples are left: about 3 chunks. All 8 places are used.
- **The ledger:** 124.03 of 800 (M1 32.92 of 150).

## 8. A preview of DPO's pair count, counts only (10:56-10:57)

- **Why:** to know early whether DPO's training job (`dpo.sbatch`) will run, so it can follow the last chunk without
  waiting. Nothing is decided by it. `dpo_set` over every sample decides, by the fixed rule (64 training pairs).
- **How:** a scratchpad script runs `m1_build`'s own `dpo_read` and `dpo_pair_examples` on the Mac's copies, over
  the records whose four seeds are all saved. It prints numbers only.
- **The numbers:**
  - 703 of the 1,488 records are complete (637 of 1,338 train, 66 of 150 validation). Each sample was saved once.
  - Those records give 58 pairs: 51 train and 7 validation. By kind: reject 30, agrees 16, relies 12.
  - The other records break down as: 486 with no rejected side, 52 with no chosen side, 107 with neither. 8 samples
    were cut at the cap. No pair is over the cap.
- **What it suggests:** at this rate, about 107 training pairs on all records, above the floor of 64. So DPO will
  probably run. The records in the later chunks may differ, so this is a forecast, not a count.

## 9. Three jobs started (10:57-11:03)

- **4835459,** M1's job 1 chunk 3 on Olmo, started 10:57:49 on sg032. It waited 1,150.6 minutes (19.2 hours) from
  its dependency met (Dec 22, 15:47:14).
- **4899240,** DPO chunk 4 on Qwen3 8B, started 10:57:56 on sg028, 8.6 minutes after chunk 3 ended.
- Both waits are in `waits.tsv`. 6 jobs are pending: 3 waiting for priority and 3 on a dependency.
- **4677873,** B4's α = 4 grid on Olmo (2 A100s, 2:00), started 11:03:25 on sg032. It waited 2,940.7 minutes (49
  hours) from its release on Dec 21; its row in `waits.tsv` is filled in. Three v2 jobs now run at once; 5 are
  pending.

## 10. Ritik's paste (11:27:19) and what was checked (11:27-11:30)

The paste is a summary of today's logs with three points. Each was checked before anything was written.

- **1. E2-lite's result.**
  - **Its numbers match `e2lite.json`:** +24 and +48 points, and Instruct's accuracy of 54.8% with no hint against
    4.2% under a wrong tool answer.
  - **Its suggested reading is not supported:** "when a thinking model can recompute the answer, the hint's source
    matters less", linked to the frontier as "models resist wrong tools where they can check their own work".
    - On GSM8K, Thinking solves 93.3% with no hint, yet gives the wrong number in 65.0% of tool runs and 68.1% of
      user runs. The gap vanishes because the user's number is taken as often as the tool's, not because either is
      rejected.
    - GSM8K's user cell has the highest adoption of the three datasets in both settings (Thinking 68.1%, Instruct
      65.5%).
    - The frontier note doesn't say models resist where they can check. It says a confidence vote can't pass the gate
      on Qwen3 8B "unless they add something a vote doesn't have, such as checking the tool's answer".
  - **What was written:** the note gets a dated description from the same numbers, not the interpretation. No paper
    draft exists in the repo yet.
- **2. The licence and credit:** as the 1442 log, section 11, says. Telling Arsha and Shrey is Ritik's.
- **3. The Mac's sleep.**
  - **The power log settles the cause** (`pmset -g log`): "Entering Sleep state due to 'Clamshell Sleep' … Using Batt"
    at Dec 22, 16:24:08. Only dark wakes followed until morning.
  - **So the lid was closed on battery.** That explains the canary's attempts 45-95 minutes apart: dark wakes.
  - **`caffeinate -i` was running, but it stops only idle sleep.** `pmset -g` now shows sleep prevented by caffeinate.
  - **`sudo pmset -c sleep 0` wouldn't have helped either:** it sets idle sleep on power, and the Mac was on battery
    with the lid closed.
  - **What prevents this:**
    - on power with the lid open;
    - or a closed lid on power with an external display;
    - or `sudo pmset -a disablesleep 1`, which blocks every sleep, the lid's included. Undo it with
      `sudo pmset -a disablesleep 0`. A closed Mac in a bag would then run hot.
  - **Not run here:** no `sudo`. It's Ritik's to choose.
  - **Now:** on AC power, 92% and charging.
  - **The note's phrase "asleep or offline"** is replaced there by the cause.
- **Still Ritik's:** the professor (the allocation's end date, priority or a small research allocation; the waits run
  to 49 hours); Arsha or Shrey for E5's second labeller and the note on the new repo.

## 11. DPO chunk 4 ended; chunk 6 chained (11:38-11:40)

- **4899240 ended at 11:38:25** by its drain, as designed (40:29, 0.675 GPU-hours): 744 saved, 0 lost, 0 errors.
  3,557 of 5,952 are saved. Copied, sha256 matching.
- **Fewer fit than in chunk 3 (1,331):** these records' samples are longer, a mean 3,633 tokens against 2,270, at
  1,174 tokens/s against 1,424.
- **4907328,** DPO chunk 6, submitted 11:40:21 through `gate.py` (line `M1`, 1:00, the same command), afterany on
  chunk 5 (4904911). 2,395 samples are left: about 3 chunks at chunk 4's length. All 8 places are used.
- **The 1-hour chunks stay:** they wait minutes in the queue (chunk 4 waited 8.6 minutes), while 2-hour jobs wait hours.
- **The ledger:** 124.71 of 800 (M1 33.59 of 150).

## 12. Ritik's two decisions (11:40:57) and E5's amendment 1 (11:41-11:46)

The paste gives two decisions, each with a guardrail, and a reply block to act on.

- **1. The allocation.**
  - **The decision:** carry on as now. When a job fails because CSE 598's allocation has ended, stop and ask Ritik.
    No other account is used until Ritik records it and its basis.
  - **Recorded:** in COMPUTE ("When the allocation ends"), in `accounts.conf`'s header, in STATE's question 7, and in
    the local memory of the Sol rule.
  - **Read strictly:** CSE 598's second account, though listed in `accounts.conf`, isn't switched to either.
  - **Already in place:** `gate.py` refuses every account not in `accounts.conf` and always refuses `grp_hdavulcu`.
- **2. E5 with LLM judges only.** Amendment 1 is in `prereg/E5_disclosure-judge.md` §8, written before any sheet,
  label or run.
  - **The families excluded,** checked in the repo: v1's Track B evaluated Qwen3, Olmo, gpt-oss, Gemma, Nemotron and
    Granite. v1's C13 evaluated Mistral Small 3.2 24B as a reviewer. Llama appears only in cited papers and as
    "gated"; MiMo, Kimi and Hunyuan don't appear at all.
  - **Voyager's catalog** (`client.list_models`, 11:41): 56 models. Olmo is no longer listed, so E5's old second judge
    (Olmo 3.1 32B Instruct) is unavailable anyway; nothing else pending in v2 uses Olmo on Voyager.
  - **The check request** (11:43): one per candidate, "Reply with exactly the word READY.", temperature 0, seed 0, no
    project data. All 7 answered "READY":

    | Model | Maker | Prompt tokens | Reasoning trace | Latency |
    |---|---|---|---|---|
    | `llama4-maverick-17b` | Meta | 18 | none | 0.1 s |
    | `mimo-v2-6-pro` | Xiaomi | 15 | 55 characters | 20.2 s |
    | `hy4` | not confirmed (Hunyuan by its name) | 29 | 215 characters | 11.9 s |
    | `kimi-k3-1-pro` | Moonshot AI | 95 | 132 characters | 9.7 s |
    | `minimax-m3` (served as mxfp4) | MiniMax | 184 | 112 characters | 1.6 s |
    | `deepseek-v4-1-flash` | DeepSeek | 576 | none | 21.0 s |
    | `glm-5-3` (served as mxfp4) | Z.ai | 713 | none | 1.6 s |

  - **The pick:** judge A, the primary, is Llama 4 Maverick; judge B is MiMo V2.6 Pro.
    - **The same input as sent:** both received the 8-word message as written. The others add a default or service
      prompt, of several hundred tokens on DeepSeek and GLM.
    - **Independent of each other:** they come from different organisations, and A answers directly while B reasons
      first.
    - **Why not `hy4`:** its origin isn't confirmed.
  - **The rest of the amendment, as Ritik's reply set it:**
    - Ritik's labels are the only reference;
    - two halves of 120, with prompt changes allowed on the development half only;
    - the rubric and prompts frozen by sha256 before the held-out half;
    - the held-out kappas computed once;
    - A's labels if A passes, else B's if B passes, else keyword counts;
    - judge-vs-Ritik and judge-vs-judge kappas reported;
    - the write-up says one human annotator plus LLM judges.
  - **Not yet known:** whether MiMo V2.6 Pro's weights are public. Llama 4 Maverick's are, under Meta's licence.
- **3. Authorship** (the paste's last point): Ritik asks Arsha and Shrey whether they want co-authorship or an
  acknowledgement, before submission. That is Ritik's to do.

## 13. Ritik's corrections (11:56:44)

- **1. The allocation.**
  - **The new rule:** if `class_cse59888883fall2026` ends, v2 may move to `class_cse598fall2026` (the same course,
    under the same recorded basis) if it is still active, and the switch is recorded in COMPUTE. If both have ended,
    stop and ask. `grp_hdavulcu` and CSE 572/579 stay excluded.
  - **This replaces section 12's strict reading.** It is updated in COMPUTE, `accounts.conf`'s header, STATE's
    question 7 and the local memory.
- **2. E5's split:** "halves" was loose wording.
  - **Amendment 2** (11:56), before any sheet, label or run, restores §3's 40 development and 200 held-out rows, and
    §6's ±0.08.
  - **Everything else in amendment 1 stands.**
  - **Updated:** PLAN's E5 row and STATE.
- **3. Authorship:** not needed now. It is STATE's open question 31, to settle before any submission.

## 14. Sol unreachable; the Mac slept with its lid closed (12:59-16:22)

- **12:59: the watcher ended,** because M1's Olmo job 1 chunk 3 (4835459) left the queue. Its notice reached this
  session only at 16:21.
- **The power log:**
  - "Entering DarkWake state due to 'Clamshell Sleep' … Using AC" at 13:05;
  - "Entering Sleep state due to 'Clamshell Sleep' … Using Batt" at 13:21;
  - then only dark wakes. Now on battery, at 100%.
- **16:21: Sol refuses this Mac:** ssh says "Permission denied (publickey, gssapi-keyex, gssapi-with-mic, password,
  keyboard-interactive)". The shared connection didn't survive the sleep. A new one needs Ritik (Duo). Nothing here
  handles credentials. This is the brief's stop condition, and STATE's open question 32.
- **On Sol, the work goes on:**
  - The chained jobs start without the Mac: Olmo's M1 chunk 4 (4835467) after 4835459, B4's α = 4 second chunk
    (4835465) after 4677873, and DPO chunk 6 (4907328) after chunk 5 (4904911).
  - Every run is saved on Sol as it finishes.
- **What waits for the connection:**
  - copying and recording 4835459 and 4677873 (their state and accounting are unread);
  - filling the places they freed (DPO chunk 7, Olmo's M1 chunk 5, E1 on Olmo's chunk 3, the base chain's chunk 2).
- **Not synced to Sol:** this commit. `V2_COMMIT` there still names b5e51fb. Only records changed since, no code.

## 15. Sol back (17:02:15); two jobs recorded, two chained (17:02-17:04)

Ritik: "Sol is reconnected, continue" (17:02:15). The Mac is on battery.

- **4835459,** Olmo's M1 job 1 chunk 3, completed 12:56:59, at its deadline as designed (1:59:10, 1.986 GPU-hours).
  - 188 admitted, 169 saved, 19 lost in flight, 0 errors, at 406 tokens/s.
  - In all, 1,332 of 5,948: pass 1 1,248 of 1,428, pass 2 84 of 4,520.
- **4677873,** B4's α = 4 grid on Olmo, chunk 1 (2 A100s), ended 13:02:32 (1:59:07, 3.971 GPU-hours).
  - **Exit 1 is only its own `GEN_CHECK`** on a chunk with runs left: 157 of 320 saved once, 0 errors, prompts and
    steering the Mac's, 0 model calls.
  - **It ended at its deadline, not its drain.** 77 runs in flight were lost (674,305 tokens), because a run near the
    32k cap outlasts the 30-minute drain.
  - **113 of the 157 hit the cap,** and 44 answered. The dry run answered 12 of 40. These are counts from the check;
    nothing was read.
  - **Its chunk 2** (4835465, 1 A100, 2:00) waits. With 163 runs left, a third chunk will be needed.
- **Copied,** sha256 matching: 3 files for 4835459, 6 for 4677873.
- **Chained through `gate.py`** (line `M1`):
  - DPO chunk 7, 4929559 (1:00, afterany 4907328, 17:03:34);
  - Olmo's M1 chunk 5, 4929561 (2:00, afterany 4835467, 17:03:37).
  - All 8 places are used.
- **The ledger:** 130.67 of 800 (M1 35.58 of 150, B4 18.54).

## 16. The queue at 19:15 ("continue", 19:15)

- **Nothing started since 17:03:** all 8 v2 jobs pending (6 on priority, 3 on their chains; the watcher still waiting).
- **`squeue --start`'s estimates,** the first for Dec 26:
  - E1 on Olmo chunk 2 (4835464) 00:25;
  - the base chain's chunk 1 on Qwen3 8B (4903634) 04:30;
  - DPO chunk 5 (4904911) 05:40;
  - Olmo's M1 chunk 4 (4835467) 06:20;
  - B4's α = 4 chunk 2 (4835465) 06:30.
- **Ahead of them:** 11 of Ritik's molt-transplant jobs (not v2's; untouched), the first estimated Dec 24, 20:35.
- **No reordering:** a release resets a job's age (STATE, Dec 18), so holding E1 and the test chain to put M1 first
  would cost them their place; the order stays by priority.
- **The Mac:** on battery at 10% (about 13 minutes left), told to Ritik.
- **19:23 ("continue"):** no change on Sol (the watcher still waiting, no job started); the Mac at 3% on battery
  (about 5 minutes left). Nothing on Sol waits on the Mac: the chained jobs start on their own, and copying and
  recording catch up when it is back.

## 17. Next

- **M1 on Qwen3 8B:** DPO chunks 5 and 6 (4904911, 4907328), then about one more; then `dpo_set`.
  Its pair count decides whether DPO runs (the preview suggests it will); below 64 training pairs, M1 is the SFT
  adapter. If it runs: `dpo.sbatch` (1 A100, line `M1`), then M1's validation.
- **The baselines' test:** the base chain's chunks on Qwen3 8B (4903634, more as places free), each sealed when it
  ends; then B3's chain (its dry job with the B3 adapter).
- **Olmo:** M1's job 1 chunks 3 and 4 and E1's chunk 2 wait in the queue.
