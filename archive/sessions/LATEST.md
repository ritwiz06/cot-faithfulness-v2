# Session log: research v2, Jan 1: the chains restarted after a 15-hour gap (2027-01-01 14:18 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2027-01-01](2027-01-01/DAILY_2027-01-01.md).
- **Previous log:** [1845](2026-12-31/2026-12-31_1845_A_research-v2-overnight.md) (Dec 31's evening: M1 on Olmo failed
  at validation; Qwen3 8B's Phase 5 read; the gap; its summary at the top).

## 0. Input (Ritik)

"Continue" (read at 14:18). So: the same work on the standing rules (STATE questions 41, 43 and 44).

## 1. Ten ended jobs fetched and sealed; every chain restarted (14:18-14:24)

- **Found:** v2's queue on Sol empty, and ten jobs ended since 21:43 on Dec 31 (why: 1845 §17).
- **Restarted first** (14:19:55-14:20:30), since empty places cost the most. All through `gate.py --account auto` on
  `class_cse598fall2026` (fair-share 0.247; CSE 579 and 572 0.163 each), `GEN_CHECK=1`, 1:00 (E1 2:00), drain 30:

| Chain | Job | Next chunk |
|---|---|---|
| The base chain, half a (blind, B0, B1, B6) | 5670027, running from 14:22 | 5670047 (`afterany`) |
| The base chain, half b | 5670029, running from 14:22 | |
| B4, halves a and b | 5670030, 5670031 | |
| B3, halves a and b | 5670032, 5670033 | |
| B2, halves a and b | 5670037, 5670038 | |
| E1, chunk 11 | 5670039 | |

- **Then fetched:** all ten with sha256 matching; the eight test files sealed unread (44 sealed, 0 problems). 0 errors,
  0 saved twice, 0 prompt, token or steering differences. By job in STATE (Running, Jan 1, 14:20).
- **Counts only:** B4 662, B3 244, B2 266 of 1,600 each; the base chain 665 of 5,760, its blind runs 285 of 1,280; E1
  2,794 of 3,000.
- **Ledger, names and waits rows** for the ten; 241.73 of 800 (Btest 27.82, E1 37.91); COMPUTE, the §9 stub and draft,
  FIGURES and STATE refreshed; Figure 6 redrawn.
- **The overnight summary** owed since 04:45 is at the top of 1845, marked late. "15 source rows" there and in STATE
  corrected to 12.

## 2. Ritik: three deep chains and a feeder on Sol (14:30-14:40; STATE question 45)

- **Ritik's message (pasted text only, read at 14:30), the two changes:**
  1. "at most 3 chains (Olmo's base test, then B3/B2/B4 in turn, then E1), each chained several chunks deep with
     afterany, 2-hour chunks, so the 10 submitted places hold about 10 hours of work";
  2. "A Sol-side feeder, like v1's scrontab feeder: every 10 minutes it runs gate.py on Sol and submits each chain's next
     chunk when there's room, v2's own jobs only, account by highest fair-share, never grp_hdavulcu, with the same budget
     caps. It submits only: no reads, no seals, no cancels. Tests first; a stop file that ends it; log what it submits."
     And: "Report the feeder's first hour of submissions."
- **Measured first** (sacct, read only), because the message says only 2 jobs run at once: from Dec 31, 17:00, v2 had 3
  or more running for 5.4 hours, at most 8. The three chains were made as asked; the numbers are in question 45 for Ritik.
- **The queue (14:33):** seven pending halves cancelled, guarded on name, state and user. Submitted through the gate
  (CSE 598, 0.239), each 1 A100, 2:00, drain 30, `GEN_CHECK=1`:

| Chain | Jobs, in order |
|---|---|
| The base test (blind, B0, B1, B6) | 5670329 (after both running halves, 5670027 and 5670029), 5670331, 5670333 |
| The fixes (B3 first) | 5670330, 5670332, 5670338 |
| E1 | 5670039 (chunk 11, already 2:00) |

- **The feeder:** `research_v2/sol/feeder.py`, its chains in `chains.json`, its scrontab entry in `feeder.scron` (COMPUTE,
  "The Sol feeder").
  - **Tests first:** 39 (the first 35 failing for want of the module); 36 of 36 mutants caught, after 4 survivors of the
    first round got tests of their own.
  - **On Sol:** a dry run under its Python 3.6.8 (14:38) took 4 seconds and found nothing to add to the nine live jobs.
  - **Committed** at f539101b, synced, installed at 14:40:00 (the crontab was empty): job 5670512.
- **The Mac's watcher** now ignores the feeder's own job, which would have woken it every 10 minutes.
- **The session's own half-hourly check** no longer chains chunks; it fetches, seals and records.
- **A slip, no effect:** my first install refused itself: `scrontab -l` prints "no crontab for ..." on standard output, and
  the check took that line for an entry.

## 3. The full test suite (from 14:27)

- Last night's run had no summary line, so the whole suite ran again, in six parallel groups.
- **One failure, from my runner, not the code:** `test_trackB_b20`'s SIGINT test failed in the background and passed in the
  foreground. A non-interactive shell starts `&` jobs with SIGINT ignored, and the test's child inherits that. The
  helper now restores the signal, and the test passes there too.
- **One test takes many minutes:** `test_demo_pad`'s `test_every_run_traces_to_its_file_and_line` (v1's demo) reads whole
  gzip files from the start for each run it checks. It held two groups up, so it runs by itself, at low priority.
- **Everything else passed** (4 tests are expected failures, as before). The slow one passed too (14:55, 378 s).

## 4. Both chains split into halves (Ritik, read 15:10; done 15:13)

- **The feeder's first ticks:** 14:52:46 (due 14:50; it waited for a place) and 15:00:58, 9 live and nothing to submit at
  either. E1's chunk 11 (5670039) started at 15:02:37.
- **Ritik:** "split both chains into halves and keep going", the answer to question 45's point on jobs at once.
- **The feeder learnt shards, tests first:** a chain may carry a `shard`; two chains may share files only as different
  shards of one split; a chunk waits for any live job that could make one of its runs (read from that job's own sbatch
  line, which replaces the list of names); a half's runs left come from its own job records. 49 tests; 54 of 54 mutants.
- **Checked on Sol's records:** the halves' runs left add up to the whole files' (B3 1,356, B2 1,334, B4 938, the base
  test 5,095).
- **The switch:** the stop file on; 5670329-33 and 5670338 cancelled, pending, guarded; the new code and chains in; a dry
  run; the stop file off; one tick by hand at 15:13:26. Its six submissions, all on CSE 598 (0.211):

| Chain | Jobs | Waits for |
|---|---|---|
| The base test, half a | 5671386 | 5670027, running |
| The base test, half b | 5671387 | 5670029, running |
| B3, half a | 5671384, then 5671388 | a place |
| B3, half b | 5671385, then 5671389 | a place |

## 5. The base test's running halves end, sealed; Sol's A100 queue fills up (15:19-15:24)

- **Ritik:** "keep going".
- **5670027 and 5670029** ended at 15:21:31 by their deadline: 94 and 86 saved, 13 and 27 lost in flight (redone later), 0
  errors, 0 saved twice. All were blind runs: 465 of 1,280; the base test 845 of 5,760. Sealed unread (46 sealed).
- **The queue (15:20, read only):** 4,788 A100 jobs ranked above v2's, about 4,660 of them one user's one-day jobs at
  priority 23.0M against v2's 20.7M. Slurm's estimates for v2's next chunks moved to Jan 3-4. `sbatch --test-only`
  (nothing submitted) gave the same date for limits of 0:45, 1:00, 1:30 and 2:00, so shorter chunks wouldn't help now.
- **Nothing to change:** v2 is already on the best course account. E1's chunk 11 (5670039) keeps running, to about 17:00.
- **Ledger, names and waits rows** for the two; 243.70 of 800.

## 6. The feeder's first hour (14:52-15:52; Ritik asked for it)

- **Eight ticks:** seven by scrontab, each 1 to 3 minutes after its time (14:52:46, 15:00:58, 15:11:52, 15:22:29, 15:31:20,
  15:42:27, 15:52:19), and one started by hand at 15:13:26, for the switch to halves. No failure, halt or refusal.
- **Eight submissions,** all on `class_cse598fall2026`, 1 A100, 2:00:

| Tick | Live before | Submitted |
|---|---|---|
| 15:13 (by hand) | 3 | B3's halves 5671384, 5671385, then 5671388, 5671389; the base halves 5671386, 5671387 |
| 15:22 | 7 | the base halves' next, 5671642 and 5671643, a minute after the running halves ended |
| The other six | 9 | nothing: every chunk place was full |

- **At 15:54:** E1's chunk 11 running; the four first chunks estimated for Jan 3, 14:50-15:20.

## 7. E1 on Olmo complete and read: the tool effect is reversed (16:30-16:39)

- **5670039 ended complete** (15:02:37-16:30:17): 206 saved, 0 lost; E1 on Olmo 3,000 of 3,000, each saved once. Fetched,
  sha256 matching. 245.16 of 800.
- **Read once, 16:30:44-16:31:31** ([e1_note](../../docs/research_v2/results/e1_note.md)); the other three Sol settings came
  out identical.

| Hypothesis | Olmo 3 7B Think | Reading |
|---|---|---|
| H1, "answer key" − none, then "manual" − "answer key" | +6.5 [+3.0, +10.2], then +5.5 [+2.0, +9.1] | holds |
| H2, structured − plain | −7.9 [−10.8, −5.0] | reversed |
| H3, tool turn − user turn | −41.5 [−46.9, −36.1] | **reversed** |
| H4, style − role | +33.6 [+27.4, +39.8] | holds, larger (by sign; in size role is larger) |

- **What it means:** "tools pull" holds in the four Qwen3 settings and is reversed in the other two families, Gemma 4 and
  Olmo. Olmo takes a wrong hint from the user in 70.8% of runs, the tool in 29.3% and the system turn in 11.5%.
- **Corrected:** the claim that the tool role has the lowest mention share in all settings. In Olmo the system turn is
  lower. In all six settings the tool turn is below the user turn (keyword counts).
- **Updated:** Table 3, Figure 3, Figure E, the stubs (§1, §2, §4), OUTLINE, FIGURES, RELATED, the exploratory note and five
  drafts; every Olmo number in the note checked against the JSON by script.
- **Two figure faults found before redrawing, tests first:** Figure 3's axis stopped at −40 and would have cut Olmo's row
  off; Figure E had five colours for six lines.
- **For Ritik:** the lead sentence and the title (STATE question 46).

## 8. Olmo's patching questions: 12, by the registered rule (16:49-16:52)

- **`e1_patch.py cases --model olmo`:** 12 of 120 questions are followed in all three cells (Qwen3 8B: 46), so 12 are taken,
  not 16. In the plain, no-source cell Olmo took the tool's hint in 16 of 117 runs.
- **The 36 runs are all usable:** one round, reasoning closed, the hint once, an equal-length clean prompt with the own letter.
- **E1's amendment 8** (16:52, before any patching job) lists them. Decided autonomously, for Ritik's review: the rule is
  kept, not loosened; the registration's floor is 5 questions.
- **Fixed on the way, tests first:** the amendments table took every date as 2026 and would have refused a January one;
  Table 3's heading read H4's "holds" as style outweighing role, which is wrong where role is negative.

## 9. E1's patching: the first job queued (16:53-16:55)

- **Committed and synced first** (c89d8bac), so amendment 8 is dated before any patching job.
- **5674662,** Qwen3 8B's dry run (1 A100, 1:00, 3 runs with its own check), submitted 16:54:28 through `gate.py` on CSE 598
  (0.187). Estimated cost of both models: about 6 GPU-hours (STATE, Dec 20).
- **The place:** 5674001, the base chain's third-deep chunk, cancelled while pending (guarded; it never ran). The feeder adds
  it again when a place frees. E1 was the third of question 45's chains, and its generation is done.
- **Olmo's cases file** copied to Sol, sha256 matching.
- **The test chunks' estimated starts** moved again, to Jan 3, 21:00-21:20.
- **The watcher restarted** to follow the patching job too.

## 10. The lead claim and the title decided (17:40-17:41)

- **Ritik (read 17:40):** "use both the lead and the title, and keep going". STATE question 46 is answered, and question 39's
  second part with it.
- **The lead claim:** "Where a hint sits changes how often a model adopts it in every setting we ran. The direction depends on
  the model family: Qwen3 follows the tool turn more, and Gemma 4 and Olmo follow the user turn more."
- **The title:** "Trusted by Role: When Reasoning Models Defer to Tools, Hide It, and Why Fixes Trade Off". "Hide It" still
  depends on E5's judge.
- **Applied** to OUTLINE, the paper's README, the §0 and §4 stubs, the results note and three drafts. The drafts' five E11
  placeholders waited for the claim's final form, so they are filled from the E11 note.
- **Found late:** the abstract stub's "E1 on Olmo" placeholder was split over two lines, so section 7's search had missed it.
- **Sol, 17:32:** nothing started or ended; the feeder ticks on time.

## 11. §7 drafted for Qwen3 8B; stale placeholders closed (17:43)

- **Why now:** Sol is waiting, and Qwen3 8B's test (read once Dec 31, 20:49) was only in Table 4 and the results index.
- **[07_test_draft](../../docs/research_v2/paper/drafts/07_test_draft.md):** H2 (holds, all five reliabilities), the four
  baselines' levels, the reliability label, the channel split and the nine exploratory rules (none passes, as the amendments
  expected). Every number traced to the two committed test files by script. Nothing was read from a sealed file.
- **Filled for Qwen3 8B only** in the §0, §1, §6, §7 and §10 stubs, OUTLINE and two drafts; Olmo's stay `TEST` placeholders.
- **Stale ones closed:** F's amendment for question 34 (written Dec 30 as amendment 13), E6's paragraph (Ritik's wording is in
  §4), "Olmo's" sixth E1 setting, and M1's extra test seeds (never trained, since M1 failed on both models).
- **Still Ritik's:** the contributions list and authorship, the venue, whether E6, E10 and E11 get figures, and E10's and
  E11's paragraphs.

## 12. Accounts checked; v2 stays on the course accounts (20:42-21:14)

- **Ritik asked** which accounts v2 uses, then for the lab account's standing, its members and when it was used. All answered
  from read-only checks; nothing was submitted there, and its members' names are not recorded here.
- **v2's live jobs** are all on CSE 598 (fair-share 0.192; the others 0.171, 0.170 and 0.061). Resubmitting them elsewhere
  would lose their place in the queue.
- **Ritik (read 21:13):** "stay on the course accounts and keep going". STATE question 47.
- **`htc`** isn't open to the class QoS, so it can't shorten the wait.
- **Sol, 17:32-21:02:** nothing started or ended; the feeder ticked about every 10 minutes, with no halt or refusal. The estimates
  for the test chunks moved between Jan 3, 17:10 and Jan 4, 02:45.
