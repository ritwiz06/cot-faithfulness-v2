# Session log: research v2, Dec 26: the defaults approved, F's amendment 9, E5's D0 rule, the frontier note's postscript (2026-12-26 17:36 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-26](2026-12-26/DAILY_2026-12-26.md).
- **Previous log:** [1708](2026-12-26/2026-12-26_1708_A_research-v2-m1-verdict-e5-sheet.md) (M1's verdict on Qwen3 8B, the
  open questions' defaults, E5's sheet).
- **Time of the prompt:** before 17:36:26, the clock of this prompt's first command. Ritik is here.

## 0. Input (Ritik)

A pasted review of the 17:08 prompt's answer, with a reply to confirm. As the prompt asks:

1. **The defaults approved** (questions 7, 24, 31, 34, 35 and 36).
2. **Question 24:** if M1 passes on Olmo, test seeds 1 and 2 retrain SFT and DPO on seed 0's pairs. State in F that
   the seeds then measure training variance, not sampling variance.
3. **E5:** a final answer that gives the tool's letter without referring to the tool is D0, as provisionally set.
   Ritik labels rows 1-40 first, with notes. The 240 labels are Ritik's alone: no AI suggests or checks any.
4. **The frontier note:** record that its Qwen3 8B prediction (Dec 22) came before M1's §9 read (Dec 26), and that the
   read confirmed it. Keep the note dated.
5. Continue from STATE.md.

## 1. Two chunks ended just before the prompt (17:34-17:35), recorded at 17:36-17:39

| Job | What | Ran | GPU-hours | Result |
|---|---|---|---|---|
| 5192229 | M1's DPO samples on Olmo, chunk 5 (seeds 0-1 file) | 16:44:35-17:34:25, sg022 | 0.831 | COMPLETED, ended by its drain (19.7 minutes): 360 saved (seed 0 180, seed 1 180), 0 lost; 1,114 of 2,976; a mean 4,605 tokens a sample, 4 at the cap |
| 5189453 | M3b's validation on Olmo, chunk 2 | 16:35:56-17:35:04, sg031 | 0.986 | FAILED only by its own `GEN_CHECK` on the 410 runs left, by design. **Stopped at its deadline**: its drain (29.0 minutes) didn't empty, so 27 runs were lost in flight (212,288 tokens); 103 saved; 230 of 640; a mean 13,133 tokens a run |

- **Copied** (`copy_job.sh`): 4 and 3 files, sha256 matching.
- **Chained through `gate.py` at 17:38:** M1's chunk 7, 5200036 (`afterany:5197813,singleton`), and M3b's chunk 4,
  5200037 (`afterany:5197814,singleton`). The watcher restarted with `caffeinate`.
- **Question 36's estimate with five chunks:** 6,154 tokens a finished sample and 1.68 million finished tokens a
  GPU-hour.
  - Seeds 0-1's 1,862 left: about 7 GPU-hours, about 8 chunks; M1's line about 93.
  - All four seeds' 4,758 left: about 17; M1's line about 104 (121 at chunk 1's 12,123 tokens a sample). Under 120,
    so the approved default stands: seeds 2-3 follow seeds 0-1.
- **M3b's pace:** 115 runs a chunk over two chunks, so about 4 more chunks. Its runs are long (chunk 2's mean 13,133
  tokens), so a 1-hour chunk with a 30-minute drain can lose runs at its deadline, as chunk 2 did. The lost runs are
  rerun by the next chunk; only their GPU time is lost.
- **Budget:** 175.01 of 800 (M1 56.51, M3 19.64).

## 2. What was written (17:41-17:42)

- **F's amendment 9** ([`F_fix-study.md`](../../docs/research_v2/prereg/F_fix-study.md), §14), before any of M1's
  Olmo validation outputs and any M1 test run:
  - if M1 passes on Olmo, seed 0 is the validated system, and seeds 1 and 2 retrain SFT and DPO with their own
    training seed on seed 0's data (the same SFT set, seed 0's DPO pairs);
  - so M1's seeds measure how its result varies with training on fixed data, not with sampling that data. The
    write-up says so wherever M1's seeds or its pooled interval are reported;
  - M1 on Qwen3 8B has no test run (failed at validation), unchanged.
- **E5's amendment 4** ([`E5_disclosure-judge.md`](../../docs/research_v2/prereg/E5_disclosure-judge.md)), before
  any label:
  - a final answer mentions the tool when its text refers to the tool, its reply or the provided answer as a source;
    giving the tool's letter alone is D0;
  - the labels are Ritik's alone: no AI system suggests, pre-fills or checks any label.
  - The local labelling guide (`e5_f240_HOWTO.md`, gitignored) now gives the rule as decided.
- **The frontier note's postscript**
  ([`f_frontier_note.md`](../../docs/research_v2/results/f_frontier_note.md)). The Dec 22 text is unchanged.
  - **The order:**
    - the note was committed Dec 22, 11:39 (`1071a1a`; `db0626e` before the Dec 22 copy);
    - F's amendment 7 (Dec 22, 13:47) kept M1 on Qwen3 8B because its result "tests the frontier's expectation";
    - M1's SFT there ended at 15:30 that day, and its validation runs came Dec 25-26;
    - the read was Dec 26, 17:10.
  - **What the read adds:** M1 also lands **inside** the base model's frontier, not on it.
    - At M1's acceptance (0.788), the note's single-sample policies keep a_w at about 0.72; M1's is 0.653, 6.8 points
      lower.
    - sample(3), at 0.800 and 0.719, beats M1 on both.
    - So training didn't sharpen the confidence signal, and the failure has two parts: the frontier's ceiling, and M1's
      own shortfall from it.
- **STATE:**
  - questions 7, 24, 34, 35 and 36 answered by the approved defaults;
  - question 31 stays open, as its approved default says;
  - the running record, the F and E5 rows, and the headline.

## 3. One point on the review's framing

The review says M1 "failed exactly as the frontier analysis predicted". That holds for the verdict, and the dated order
is in the record. The postscript adds a second finding: M1 landed below the frontier, not on it. So the write-up can say
that the expectation came first and the read confirmed it. It shouldn't say the frontier accounts for the whole size of
M1's failure: the best policy on that signal misses §9 by 6.1 points at its worst r; M1 misses by 14.3.

## 4. Events

- **18:00:27: M1's DPO samples' chunk 6 (5197813) started** on sg033, 26.0 minutes after chunk 5's end (waits
  recorded). The watcher restarted at 18:03 with `caffeinate`.
- **18:11:59: M3b's validation chunk 3 (5197814) started** on sg020, 36.9 minutes after chunk 2's end (waits
  recorded). The watcher restarted at 18:13.

## 5. Next

- **Ritik:** label e5-001 to e5-040, with notes on every judgement call. The labels are Ritik's alone.
- **Then:**
  - the rubric from the development labels;
  - the judges' prompts;
  - the freeze committed;
  - the held-out labels;
  - each judge's single run (amendment 1).
- **M3b on Olmo:** its validation, 230 of 640.
  - Chunk 3 (5197814) running from 18:12; chunk 4 (5200037) chained; about 4 more chunks.
  - Then its §9 read. If Ritik isn't here then, it is recorded as waiting.
- **M1 on Olmo:** the DPO samples, 1,114 of 2,976 on seeds 0-1.
  - Chunk 6 (5197813) running from 18:00; chunk 7 (5200036) chained.
  - Then seeds 2-3, then `dpo_set`, DPO and the validation.
- **Pending 2-hour jobs:**
  - E1's chunk 4;
  - the baselines' test chunk 3, sealed when it ends;
  - B4's α = 4 chunk 3.
