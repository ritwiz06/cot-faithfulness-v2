# Session log: research v2, Dec 29 late morning: E8 labelled and its ceiling recorded, the memory rule, Olmo's jobs sized from Olmo's rate (2026-12-29 10:52 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-29](2026-12-29/DAILY_2026-12-29.md).
- **Previous log:** [0933](2026-12-29/2026-12-29_0933_A_research-v2-e8-run-m1-olmo-validation.md) (E8 started; M1's validation on
  Olmo submitted).
- **Time of the prompt:** 10:52:47.

## 0. Input (Ritik)

Pasted advice and a reply. The reply, word for word:

```
Three things:
1. E8 is an exploratory pilot (4-bit MLX, thinking off, CT rebuilt in MLX); say so beside every E8 number,
   and record next to H1 what the plausibility frontier predicts as this signal's ceiling in F's setting. If
   H1 holds, stop and ask me before any Sol work on it: I'll decide whether it joins F's test before the read
   (labelled as added after validation) or gets its own fresh test set afterwards.
2. Memory: while E6 or E8 runs on the Mac, no other heavy job runs on it (the other chat's numpy scripts,
   Docker trials). Tell the disk session. Keep E8's guard at 15%.
3. Olmo's job limits: size every Olmo job from Olmo's own measured rate (480 tokens/s, mean 9,878, max 26,327
   tokens a run), never Qwen3 8B's. Give dry jobs, whose check needs every run, enough margin that a timeout
   can't break their chain.
Continue from STATE.md.
```

## 1. E8: the label and the ceiling (amendment 2, 10:59)

- **Prereg amendment 2,** written during the run and before any evaluation row was looked at (only row counts were):
  - **The label.** Every E8 number sits beside "exploratory pilot (Qwen3 8B 4-bit MLX on the Mac, thinking off, CT
    rebuilt in MLX; not F's setting)".
  - **Beside H1: the frontier's ceiling in F's setting.** Qwen3 8B reaches −4.22 in sample and −4.72 cross-fitted,
    against §9's −2, so it fails. Olmo reaches +1.75 and +0.5, so it passes.
    - A trained version of such a rule isn't expected to beat it. The one route above the ceiling is the finer,
      continuous q(t), which could recover some of the 13.8% of right tool letters never sampled.
    - An H1 pass is a reason to test in F's setting, not evidence about F's §9.
  - **If H1 holds: stop and ask Ritik before any Sol work on E8.** Ritik chooses between F's test before the read
    ("added after validation") and a fresh test set afterwards.
  - **Memory, as observed:** CT's training peaked at 11.07 GB. MLX's 6 GB limit is a guideline, not a hard cap. The
    evaluation phases stay near 5 GB.
- **`e8_read.py`** now writes the label and the ceiling into `e8_pilot.json`. The ceiling numbers are copied from the
  committed `plaus_frontier_{model}.json`, not retyped. 9 tests (a new one checks the copied numbers); E8's 16 still
  pass.
- **E8 at 10:58:** B0 and B1 have 1,120 rows each. CT's training is at 700 of 1,200 steps, about 2.6 s a step. The run
  should end about 12:50.

## 2. Memory rule

- The disk session was told at 10:58: while E6 or E8 runs, no numpy scripts and no Docker trials. It agreed and
  relayed the rule to the one other open chat.
  - The chats that run those jobs (Name that LLM, plebench) aren't open. It will tell them when they reopen.
  - Neither job is running, and Docker is off. Free memory was 41% at 10:58.
- A correction was sent after it: E8's training phases peak at about 11 GB, not 6.
- The memory note (`mac-memory-panic-docker`) carries the rule. E8's guard stays at 15%.

## 3. Olmo's jobs sized from Olmo's rate

- **The measurements,** from Olmo's job summaries on Sol (numbers only):
  - base Olmo: 480 tokens/s at 64 in flight, a mean of 9,878 tokens a run, at most 26,327;
  - with a LoRA: 327-465 tokens/s across M3b's chunks;
  - M3b's last chunk ran 44 runs, averaging 13.3k tokens, in 32.1 minutes;
  - M3a's dry run on Olmo ran 40 runs in 20.5 minutes.
- **Queue waits since Dec 22** (eligible to start): 1-hour jobs a median of 0.52 hours (86 jobs); 2-hour jobs 19.8
  (16 jobs). So a longer limit would cost about a day, and **the margin comes from a smaller dry job instead.**
- **M1's dry run on Olmo** with 5 questions (50 runs) needed about 43 of its 60 minutes at a pessimistic 16k tokens a
  run.
  - At 10:56:58, 5471505 and its chunk 1, 5471514, were cancelled while pending (guarded); neither had started.
  - The dry run was rebuilt with 2 questions (`fval-m1_olmo_dry2.jsonl.gz`: 20 runs, identical to the full file's
    first 20; sha256 833daa25…, copied, matching), which takes about 24 minutes. `lora_check.py` refuses fewer than 5
    questions, but its 10 runs are their own tasks, so the 5-question check file is kept.
  - Resubmitted: dry run 5478365 (10:57:11); chunk 1, 5478405, afterok on it (10:57:24); chunk 2, 5478411, afterok on
    the dry run and afterany on chunk 1 (10:57:37).
- **The test dry resume** (5471691: 13 runs, about 27 minutes at worst) keeps its hour.
- **Where the rule is written:** COMPUTE.md's rules, F_runs.md (beside "A dry run"), and a memory note
  (`olmo-job-sizing`).
- **The watcher** exited on the cancelled jobs and was restarted.

## 4. Still to do

- **E8's read,** when BD's evaluation is saved (about 12:50). If H1 holds, stop and ask Ritik.
- **M1's dry run on Olmo:** its check, then the chunks, then the §9 read with Ritik.
- **Olmo's test chain:** seal each chunk as it ends.
- **E6:** to completion tonight, then its read on Ritik's message.
