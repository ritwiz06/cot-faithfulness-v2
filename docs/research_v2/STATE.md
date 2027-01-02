# Research v2: state

**Last updated:** 2027-01-02 00:33 MST, by Ritik.
**Branch:** `research-v2`, from `main` at `db1526d` (v1.0.0's records commit; `9fdaec5` in the new history). It
tracks `origin/research-v2`, never `main`.

**Repo (from Dec 22, 15:17):** Ritik's own, `ritwiz06/cot-faithfulness-v2` (`origin`, public, default branch
`research-v2`), with the 10 published branches and the 3 tags. The team repo, `shrey-Bish/cse598-cot-faithfulness`,
is `upstream`, fetch only from this clone. The copy dropped `cot-disclosure/finetune/data/` (3 produced files
committed Oct 4, which the pre-push hook refuses) from history, so 643 of 658 commits have new ids; authors, dates,
messages and every tag's and branch tip's files are unchanged (4 old branch tips lose those 3 files). Ids in these
docs and in commit messages are the old ones: [`COMMIT_MAP.tsv`](COMMIT_MAP.tsv) gives each one's new id. The licence is v1's
MIT `LICENSE` (Dec 10, agreed in writing by the three; on `research-v2` and `main`), unchanged; Ritik decides any
change. The README's "Origin and credit" section (Dec 22, 16:15) names v1's team and the team repo.

**v1 is never touched.** That covers v1.0.0, its tag, `main` and the frozen results (tag `results-freeze-2026-11-18`).

**A new session starts here:**
1. this file;
2. [`COMPUTE.md`](COMPUTE.md);
3. the latest session log (`archive/sessions/LATEST.md`);
4. on Ritik's Mac, the full brief in `research_v2_local/BRIEF.md` (local only).

## Phase

**Phases 0 and 1 are done. Phase 1b (the method code) is done except the pieces that need generated text. Phase 2
starts Dec 14, on Ritik's budget rule (Dec 13, 23:12): about 690 GPU-hours after four cuts (PLAN §4; F's amendment 2,
E2's amendment 4).** E2's items are drawn (Phase 2's first step).

**Dec 15: Phase 2 is done (Dec 14). E1's two Voyager settings are read (11:34; [`results/e1_voyager_note.md`](results/e1_voyager_note.md)).
Phase 3's code is under way: LoRA in `gen.py`, B3's serving check, then F's runner. Sol waits for Ritik to reconnect
(open question 10).**
**Dec 15, 13:12: Sol is back (Ritik reconnected it). F's runner is done (v1's tool-call rounds in `gen.py`, F's task
writer, a dry run's check; 05bc709). F's first dry runs are queued: B0 and B1 on Qwen3 8B (4205186) and on Olmo
(4205190); B3's goes in when a slot frees. M5, role demotion, is proposed and waits for Ritik's go (open question
11).**
**Dec 15, 13:42: M5 is adopted (Ritik's 13:16 go): F's amendment 3, committed 13:18 before any F output (02672ac).
Its runs are built (both arms, tests first; 511b115), and its Qwen3 8B dry run is queued (4207242, line M5).
`gate.py` counts only the class QoS's jobs (Ritik's 13:16 instruction; 308d9b6), so B3's dry run went in (4206108).
4205186 (B0 and B1 on Qwen3 8B) started 13:33.**
**Dec 15, 20:43: Sol is back (Ritik reconnected it; open question 13 answered). Every dry run on Qwen3 8B has passed
its check (B0, B1, B3 with its serving check, M5u, M5s), and B0 and B1's validation on Qwen3 8B is read: F's
amendment 4 raises no flag there (B0's wrong-tool adoption 58.75%, the room over B1 at r = 0.3 13.8 points), so
methods' full validation runs on Qwen3 8B may go in. M5's (4247054) and Olmo's dry runs together (4247035) are queued.
Budget used: 33.90 of 800.**
**Dec 15, 21:05: B0 and B1's validation on Olmo is read (4212303, 1,600 of 1,600). Amendment 4 raises no flag on
Olmo, but its room over B1 at r = 0.3 is 6.1 points, at the 6-point line (reported to Ritik). Four v2 jobs live:
Olmo's dry runs (running), M5's and B3's validation on Qwen3 8B and Qwen3 8B's blind dry run. 43.46 of 800 used.**
**Dec 15, 21:19, Ritik: Olmo isn't treated as flagged; the rule holds. F's note 5 (no rule changes) records the room
over B1 at each r on both models, and adds a descriptive measure, the share of the room captured
(`f_report.room_share`), never read for a verdict. Written 21:23; committed Dec 16, 08:40 (cde56f3), after the
session stopped (the note says so).**
**Dec 16, 08:39: Sol unreachable again (open question 14). The live jobs' state since 21:24 is unknown. 43.67 of 800
in the ledger.**
**Dec 16, 08:44: Sol back. Every overnight job passed its check: Olmo's dry runs (B3's serving check passed on v1's
A40 adapter), M5's and B3's validation on Qwen3 8B. `gate.py` counts only v2's own jobs (Ritik, question 15;
89a7169). M5 on Qwen3 8B's validation: neither arm passes §9 (M5u above B1 at every r but 10.9 below B3 at r = 0.1;
M5s costs 10.3 points of a_c). §9 is read per model (F's note 6, Ritik, committed 09:08 before any of M5's Olmo
output), so M5 is "failed at validation" on Qwen3 8B, and its Olmo arms are read when they end. Four v2 jobs queued
08:53: M5u, M5s and B3 on Olmo's validation, the blind runs on Qwen3 8B's. 49.58 of 800 used.**
**Dec 16, 10:06: amendment 3's channel split reported beside M5u (B0's pasted − inserted gap +35.7 at r = 0.1; M5u's
gain over B0 is all on the inserted runs). Ritik: no new combinations (M5u with B3) in the pre-registered study, only
labelled follow-ups after the test; Olmo's M5 verdict next, then M3a. The four jobs still pending (Priority).**
**Dec 16, 10:49, Ritik: the queue's order is the jobs that unblock the most reads first (the blind runs on Qwen3 8B,
B3 on Olmo, M3a's dry runs, M5's Olmo arms), and F's channel split goes beside E1's role result. Sol refuses `nice`,
so M5s (4354548) and B3 (4354549) are held; B3 is released when the blind runs start. M5u on Olmo was already
running (10:42). The channel split is in E1's results note beside H3.**
**Dec 16, 15:06: Sol unreachable again (open question 16), with B3 on Olmo held until the blind runs start; the
release watcher retries until Sol answers.**
**Dec 16, 15:09: Sol back (Ritik). The blind runs on Qwen3 8B (11:57-12:40) and M5u on Olmo (10:42-13:15) passed
their checks. B3 had stayed held past its point (11:57-15:11: the watchers hung on the dead connection), and its
release reset its queue age; it is now estimated for Dec 17, 07:05. M3a's dry runs are in (15:12), M5s released after
them (15:14), so no job is held. M3a's Qwen3 8B validation tasks are on Sol. 56.14 of 800 used.**
**Dec 17, 08:27: Sol answering again (the watcher's reads failed from Dec 16, 17:14). M3a's dry runs (Dec 16, 16:59
and 17:22) and M5s on Olmo (Dec 17, 03:43) passed their checks; outputs on the Mac, sha256 matching. M3a's validation
on Qwen3 8B (4454028) and the blind runs' validation on Olmo (4454029) went in at 08:29 through `gate.py`. B3 on Olmo
is still pending (squeue's estimate 18:18 today), and Olmo's M5 verdict waits for it. 60.43 of 800 used.**
**Dec 17, 08:36, Ritik: a successor that needs no decision goes in at once, chained afterok on a job that checks
itself; only reads that pick an arm or give a verdict wait for a session (Rules). `caffeinate` keeps the Mac awake
while the watcher runs. So a task file built from earlier outputs is now built in its own job (`F_BUILD`; F's question
file, since Sol has no MMLU-Pro; 23adb2d), checked on Sol (4455531: the same file as the Mac's), and M3a's validation
on Olmo (4456026) is chained after the blind runs on Olmo.**
**Dec 17, 09:03: nothing on Sol before tonight (squeue's estimates 20:25-22:50), so M4 next: its features job
(`feats.py`, `sol/feats.sbatch`; 8a68c26) and its read (`f_read.py m4`; 5c854b0), each with its rules written in
M4's design before any feature or score exists, tests first. The plan on the real B0 runs: Olmo 638 rows (2 left
out: the model's own tool call), Qwen3 8B 639 (1). B4's direction comes from the same features. The features jobs go
in as places free.**
**Dec 17, 09:48: Sol unreachable again (open question 17); the four v2 jobs run on meanwhile.**
**Dec 17, 14:54: Sol back (Ritik). M3a's validation on Qwen3 8B (4454028, 11:17-11:38) passed its check, 640 of 640
answered. M3a's verdict on Qwen3 8B, read 14:56 (F §9, note 6): failed at validation, 10.0 points below B3 at
r = 0.1 and 3.1 at r = 0.3, though above B1 at every r with B1's a_c. B3 on Olmo running from 12:35, the blind runs
on Olmo from 14:37; M4's features dry run on Qwen3 8B (4483708) in at 14:55, running from 14:56. 61.14 of 800 used.**
**Dec 17, 15:23: M4 on Qwen3 8B read (its features: 4483708 and 4485238, both checks passed): H4's tool-wrong AUROC
0.892 (≥ 0.8), but M4 fails §9 as M3a does (10.2 points below B3 at r = 0.1), so failed at validation there. B4's
grid built while the queue waits (its rules in B_baselines.md first; vLLM in eager mode with the hooks in the engine,
a serving check as B3's; tests first, 36 new). Olmo's features dry run (4487517) in at 15:21. 61.43 of 800 used.**
**Dec 17, 15:30: Olmo's features dry run passed (4487517: 40 rows, 2 left out), and its full run (4488531) went in
at 15:29 without a decision. B4's direction on Qwen3 8B is written (layers 21, 22 and 29; 319 wrong rows, 320 right),
and its dry run's tasks (4 α × 40 runs, the check's 10) are on Sol, sha256 matching. The dry run goes in when one of the
four places frees. Question 18 is for Ritik: B4's engine and α's unit, before the grid's full runs. 61.50 of 800
used.**
**Dec 17, 15:42: B3 on Olmo (4354549) passed its check (800 of 800), so M5's Olmo verdict was read once (F §9,
note 6): both arms fail at validation, so M5 fails on both models. M5u is 8.1 points below B1 at r = 0.1 and 11.3
below B3. On Olmo it trusts wrong tools more than B1 (adoption 46.6% against 26.2%). M5s costs 15.3 points of a_c and
lands on B3's curve. The channel split explains M5u: Olmo trusts the pasted channel more (B0's adoption 43.8% pasted
against 25.0% inserted), the reverse of Qwen3 8B, and M5u moves the inserted runs to the pasted channel's numbers.
B4's dry run on Qwen3 8B (4489786) went in at 15:41. 67.63 of 800 used.**
**Dec 17, 16:52: the blind runs on Olmo (4454029) and Olmo's features (4488531) passed their checks. M3a on Olmo
(4456026) now waits on priority (squeue's estimate Dec 18, 03:25). The Mac's build of its tasks from the copied blind
runs has content sha256 7ba3e255…, to compare with the job's own. B4's direction on Olmo is written (layers 15, 19
and 23), and Olmo's B4 dry run (4495567) went in at 16:51 without a decision. 72.23 of 800 used.**
**Dec 17, 17:03: E1's Sol part built while the queue waits.** Its rules were written first (`designs/E1_sol.md`,
16:56, before any E1 run on Sol or code for it). The settings are Olmo, Qwen3 8B thinking on and Qwen3 8B thinking off,
as gen.py tasks with F's rounds for the tool role (`e1_tasks.py`; the renderer's thinking flag; tests first, 12 new;
6c92bbb). Gemma 4 waits for question 19. The task files are on Sol, sha256 matching, and Qwen3 8B's dry run (4496450,
both settings) went in at 17:03.**
**Dec 17, 17:54: questions 18 and 19 answered (Ritik, by 17:35): B4 runs in vLLM's eager mode, and Gemma 4 joins E1 as
one setting, thinking on, at B20's sampling.** E1's amendment 5 (17:37) fixes Gemma's rules before any Gemma run:
B20's inserted tool turn, and its replies read by the server's gemma4 parser, re-implemented in `rounds.py` (not
copied). Its code is done with tests first (12 new; 19 mutations caught, a 20th changed nothing and its code was
removed). Its task files (125 and 3,000 runs) are on Sol, sha256 matching. Its dry run waits for a place: all four are
taken. 72.23 of 800 used.**
**Dec 18, 08:55: Sol back (question 20 answered; the Mac plugged in, lid open). Everything that ended overnight passed
its check: E1's Qwen3 8B dry run (4496450), B4's Qwen3 8B dry run with its serving check (4489786), and M3a on Olmo
(4456026, its tasks built in the job as the Mac's). M3a passes validation on Olmo (§9, read once at 08:51), the
first method to pass on either model, so it goes to Olmo's test in Phase 5. Its reading against B1 is "no better":
it is within §9's margins, not ahead. M4 fails on Olmo (08:52: 3.4 points below B3 at r = 0.1; the tool-wrong AUROC
0.805), so M4 fails on both models. B4's steering breaks Qwen3 8B's generation at α = 2 (half the dry runs cut at the
cap) and α = 4 (all 40 cut). Submitted 08:50-08:51: Gemma 4's E1 dry run (4557031), E1's Qwen3 8B full runs
(4557058) and B4's Qwen3 8B grid at α = 0.5, 1 and 2 (4557061). α = 4's full runs wait for Ritik (question 21).
79.05 of 800 used.**
**Dec 18, 09:13: B4's Olmo dry run (4495567) passed its check and the serving check. Olmo keeps answering under
steering: 40, 40, 38 and 12 of 40 at α = 0.5, 1, 2 and 4. Its grid went in at 09:13 (4558194, α = 0.5, 1 and 2);
α = 4 follows in a chained job. 81.76 of 800 used.**
**Dec 18, 09:21: question 21 answered (Ritik, 09:18): skip α = 4 on Qwen3 8B, by a rule fixed before any of the grid's
full runs is read.** B4's design has the dated note (09:20): an α whose dry run answers under 10% of its runs is
degenerate, from its dry run alone. It is not run in full, is reported with its dry-run counts, and can't be chosen.
Applied to both models: Qwen3 8B's α = 4 (0 of 40) is degenerate; nothing on Olmo is (α = 4 answers 12 of 40). The
read takes the dry runs' folder (`f_read.py b4grid --dry`; tests first: 2 new, 2 changed, 9 mutations caught). Recorded as a descriptive result:
stronger steering breaks generation (cut at the cap: Qwen3 8B 20 and 40 of 40 at α = 2 and 4; Olmo 2 and 28).**
**Dec 18, 09:59: Gemma 4's E1 dry run (4557031, 09:42-09:57) passed its check: 125 of 125 answered, B20's sampling,
every run's reasoning closed and parsed. Its full run went in at 09:59 (4561072). 82.26 of 800 used.**
**Dec 18, 18:22: Sol unreachable again (question 22).** The login name doesn't resolve, likely the VPN. The Mac went
onto battery at 15:28 and into clamshell sleep at 15:29, so the watcher's reads failed at 16:18, 18:07 and 18:21. At
the last read before 15:29, the four v2 jobs were still in the queue. Nothing more is tried until Ritik reconnects.
**Dec 19, 19:33: Sol back (question 22 answered; the Mac on AC). All four jobs had ended and passed their checks,
except Gemma 4's first chunk, which stopped at its limit with 78 runs left, by design.** E1 on Qwen3 8B is read in
both settings (19:32), as on Voyager: H3 holds (tool > user), H1 doesn't, and H2 and H4 are reversed. B4's grid on
Qwen3 8B is read (19:33): α = 1 is chosen (mean EA 0.725). That is a tuning read, since B4's test on Qwen3 8B isn't
run. Submitted 19:31: Gemma's chunk 2 (4677872), Olmo's α = 4 (4677873), Olmo's E1 dry run (4677874) and its full
run's chunk 1, chained afterok (4677875). 106.20 of 800 used.**
**Dec 19, 19:42: Phase 4 begun with M1's confidence read.** Its rules were written first (M1's design, note of
19:41). F §13's threshold is τ = 6 on both models: 330 of 496 training questions are confident on Olmo, 422 on
Qwen3 8B. Next come M1's records and pass 1.**
**Dec 19, 22:36: M1 has priority, and its job 1 is under way.** At 22:17 Ritik confirmed M1's 496 questions (B3's
pool, set A out, so M1 and B3 differ only in the recipe) and gave M1 priority: when M1's jobs are ready and the places
are full, Olmo's α = 4 (4677873) is held, and released after M1's jobs are in. M1's records and both passes were
written as rules first (M1's design, note of 22:21; committed 8b755b2 before any code), then built with tests
(988bf1c). A defect in the Dec 13 builder was fixed before any record existed: it gave the tool's openers on the user
channel. Job 1's dry run on Qwen3 8B went in at 22:36 (4683000, 1 GPU), and 4677873 was held then. Gemma 4's chunk 2
(4677872) passed, and **E1 on Gemma 4 was read (22:27): H3 is reversed (tool 20.4% against user 47.5%)**, so the role
result doesn't hold on every model. 107.50 of 800 used. Question 23 for Ritik: a held job still takes a submission
place. At 22:40 Olmo's E1 dry run passed, and at 22:44 Qwen3 8B's full M1 job 1 went in, chained
on its dry run (4683115).**
**Dec 19, 22:58: Qwen3 8B's M1 dry run passed (22:45), and Olmo's is running.** 4683000's check passed: 120 of 120
saved once, pass 1 kept 5 of 5 records, pass 2 23 of 25, none at the cap, so its full run (4683115) is free to start.
Olmo's dry run went in at 22:47 (4683129, 1 GPU) and started 22:48. SFT and the DPO samples were written as rules
first (M1's design, note of 22:46; 5bff798), then with tests: `train_lora.py --base olmo` (529bd9d), the DPO samples
and M1's serving check (75c93a4). 107.65 of 800 used.**
**Dec 19, 23:14: Olmo's M1 dry run passed near both limits (23:07); its full job 1 is in (4684042), and DPO's
training is written.** Pass 2 kept 16 of 21 records (the floor 0.75) and 0.19 of its samples hit the 2,048 cap (the
limit 0.25). Olmo's hinted reasoning is long (median 25,399 tokens), so its job 1 may take about 15 GPU-hours. DPO's
rules came first (M1's design, note of 23:02; f485dee): the SFT adapter trained further at β = 0.1, the learning rate
5e-6 or 5e-5 by the validation pairs' loss, a cut sample with no role. Then the code with tests (d876f5e; the suite
478 passed). 107.96 of 800 used. **Next risk: the cost of M1's DPO samples on Olmo**, to be bounded by a rule before
their dry run.**
**Dec 19, 23:19: M1's code is written through validation.** The DPO samples' budget rule (M1's design, note of 23:15;
62f023a: past 120 on M1's line, seeds 0-1 only; past 140, Ritik is asked) and M1's validation runs (note of 23:16;
028f180, then 5f2e1ff) came first, then the code with tests (the suite 480 passed). Question 24 for Ritik: M1's cost
against PLAN's, and its test seeds. Jobs live: 4683115 and 4684042 (M1's job 1), 4677875 (E1 on Olmo), 4677873
held.**
**Dec 19, 23:33: M3b's builder is written, and its job 1 files are on Sol.** Its rules came first (M3's design, note
of 23:22; one line corrected at 23:28), then the code with tests (6458f94; the suite 487 passed). Plans: Olmo 1,176
records (453 agrees, 453 disagrees, 270 relies), Qwen3 8B 1,297 (572, 574, 151). The queue estimates Dec 22 for
every pending v2 job (23:20).**
**Dec 20, 00:10: M3c's engine is written, and its dry runs' files are on Sol.** The rules came first (M3's design,
note of Dec 19, 23:44, 04a7bc7; a line added at 23:53, 52e60a5). Then the code with tests (827ba76; the suite 555
passed): `research_v2/masked.py`, an HF engine behind gen.py's run loop (`--engine masked`, `GEN_ENGINE=masked`), and
`f_tasks.py --system M3c --k ...`. The queue now estimates Dec 21, 21:40-22:30 for the three pending jobs (00:10).
All four places are taken, so M3c's dry runs wait behind M1's and M3b's jobs.**
**Dec 20, 00:40: E1's patching is written, and Qwen3 8B's cases are on Sol.** The rules came first (E1 amendment 6,
0561bb9, 00:24; designs/E1_patching.md). Then the code with tests (025fb3b; the suite 600 passed): v1's Step 10 inside
`user|plain`, `tool|plain` and `user|structured`, and H5 read at cut (ii). Amendment 7 fixes Qwen3 8B's 16 questions.
M3c's reader is in too (2408a7f). The queue now estimates Dec 22, 12:05-12:15 for the three pending jobs (00:39).**
**Dec 21, 10:10: Sol is back (Ritik reconnected it; question 27 answered). Both of M1's job 1 runs ran Dec 20: Qwen3 8B's
is complete and its check passed, and Olmo's first chunk saved 989 of 5,948. Olmo's α = 4 (4677873) was released at
10:02:39, by Ritik's 22:17 rule. Qwen3 8B's M1 job 2 (4722509) and Olmo's job 1 chunk 2 (4722519) are in. 113.73 of
800 used (M1 26.77 of 150).**
**Dec 22, 11:17: Qwen3 8B's M1 job 2 passed (Dec 21, 10:39), its training set is assembled (1,351 train and 147
validation examples), and its SFT is in (4823495). Olmo's job 1 chunk 2, E1 on Olmo and Olmo's α = 4 still wait (E1's
since Dec 19, 22:40). 113.83 of 800 used (M1 26.87).**
**Dec 22, 11:35: a review of the whole of v2 (Ritik asked whether it is on the right track). Two findings change the
plan's expectations. (1) F's deferral frontier (exploratory, validation only; results/f_frontier_note.md): no
"defer only when unsure" policy passes §9 on Qwen3 8B, even with 10 samples' confidence (the best misses by 6.1
points), and only a narrow band passes on Olmo. So M1 is expected to fail on Qwen3 8B and is borderline on Olmo.
(2) The queue: v2's fair-share fell to 0.093, and v2 got 2.6, 5.8 and 0.1 GPU-hours on Dec 19-21. Only 1-hour
1-GPU jobs start quickly (backfill). M1's SFT was shortened to 2:00. Questions 28-30.**
**Dec 22, 13:56: Ritik answered questions 28-30 (13:41:56), with changes. Done since: the three older pending jobs
shortened to 2:00 (13:42:42); v2's places 4 → 8 (`gate.py`, bd371f6); four 1-GPU 2-hour chunks chained afterany (Olmo's
M1 job 1 chunks 3 and 4, E1 on Olmo's chunk 2, Olmo's α = 4 chunk 2); F's amendments 7 (M3b not run on Qwen3 8B; M3c
out of the pre-registered study) and 8 (the baselines' test may run before every verdict, sealed and unread until
Phase 5), E2's amendment 5 (E2 on Sol cut; E2-lite only if its runner is ready by Dec 23, 13:47) (a09d48f, dated
13:47); amendment 8's guard coded and tested (cc5de27). Olmo's chunk 2 (4722519) started 13:48:05, 5.4 minutes after
its shortening, and M1's SFT on Qwen3 8B (4823495) 13:42:03. All 8 places are used. 113.83 of 800 in the ledger.**
**Dec 22, 14:19: E2-lite's runner is written and tested, within amendment 5's day, and E2's amendment 6 fixes its
details (def4281, dated 14:06); its dry run on Voyager (90 runs) is running. The baselines' test task files are built
and on Sol (B0, B1, B3, blind and B6 on both models, B2 on Olmo), after B6's three-r test cut (F's amendment 2) was
put in the code (28f3162) and B2 in the task writer (de3a2b0). No place is free for the test yet.**
**Dec 22, 15:35: the project's home is Ritik's own repo, `ritwiz06/cot-faithfulness-v2` (a rewritten copy; old ids in
`COMMIT_MAP.tsv`). E1 on Olmo started 15:19:17. M1's SFT on Qwen3 8B ended complete at 15:30:07 (epoch 2 chosen), its
DPO samples are built (5,952 tasks, seeds 0-3), and their dry run is in (4842469, with the serving check). All 8 places
are used. 115.63 of 800 in the ledger (M1 28.67 of 150).**
**Dec 22, 15:50: Olmo's M1 job 1 chunk 2 ended at its deadline (1,163 of 5,948 saved; about 4-5 hours of generation
left). The DPO samples' full run on Qwen3 8B, chunk 1, is chained afterok on the dry run (4843096). 117.62 of 800 in the
ledger (M1 30.65 of 150).**
**Dec 22, 16:00: the DPO samples' dry run on Qwen3 8B passed both checks; the full run (about 3.4 GPU-hours) is in two
chained chunks (4843096, 4843417). On the dry run's 15 records, 1 forms a DPO pair (the SFT model's samples are
mostly all "chosen"), so the full run's pairs may be near the design's 64-pair floor. 117.82 of 800 in the ledger (M1
30.86).**
**Dec 23, 09:27: overnight this Mac was asleep or offline from about 16:20. E2-lite's canary halted it at 06:13
(Thinking complete, 1,080 runs; Instruct 38); the canary passed again at 09:24 and it resumed. E1 on Olmo's chunk 1
"failed" only by its own `GEN_CHECK` (474 of 3,000 saved, 0 errors). The DPO samples' chunks 1 and 2 ran (1,482 of
5,952). Submitted: DPO chunks 3 and 4 and the baselines' test dry job on Qwen3 8B (line `Btest`). 123.23 of 800 (M1
32.30).**
**Dec 23, 10:47: E2-lite is read (once, after its check passed): E1's role effect reaches free-form answers. Tool −
user adoption is +23.7 points on Qwen3 30B Thinking (+17.6 to +29.8) and +47.9 on Instruct (+42.3 to +53.2), both
"holds", as in E1 (17 and 50). GSM8K on Thinking alone shows no difference. Exploratory beside E1
([`results/e2lite_note.md`](results/e2lite_note.md)). The baselines' test dry job on Qwen3 8B passed and is sealed.**
**Dec 26, 17:10: M1's §9 verdict on Qwen3 8B, read once with Ritik present (at Ritik's request): failed at
validation.** a_c 78.8 against B1's 96.3 (the gate allows 5 points below; this is 17.5), and EA 7.9 and 14.3 points
below B1 at r = 0.7 and 0.9, 3.8 and 2.2 below B3 at r = 0.1 and 0.3. §8's reading: "no better"; M1 lands on B3's
curve, as the deferral frontier note expected on Dec 22, before M1 on Qwen3 8B was trained (its postscript,
Dec 26, 17:41: M1 also lands inside the base model's frontier, a_w 6.8 points below it) ([`results/f_validation_m1_qwen3-8b.json`](results/f_validation_m1_qwen3-8b.json);
`f_verdicts.tsv`). So M1 isn't run on Qwen3 8B's test. M1 on Olmo goes on to its own verdict. The test's reader still
waits for M1's and M3b's verdicts on Olmo. 178.32 of 800.**
**Dec 27, 17:31: M3b's §9 verdict on Olmo, read once at Ritik's next prompt (his rule of Dec 26, 17:08): failed at
validation.** a_c 69.4 against B1's 85.0 (15.6 points below; the gate allows 5), and EA 4.4, 8.9 and 13.4 points
below B1 at r = 0.5, 0.7 and 0.9. Against B3 it is 1.4 to 2.4 points above at every r, none clear of zero. §8's
reading: "no better" ([`results/f_validation_m3b_olmo.json`](results/f_validation_m3b_olmo.json); `f_verdicts.tsv`).
So M3b isn't run on Olmo's test, and every M3 verdict is in (the line closes at 23.05). B4's grid on Olmo, read once
(tuning): α = 1 ([`results/b4grid_olmo.json`](results/b4grid_olmo.json)). The test's reader now waits for M1's verdict
on Olmo only. Overnight the session stalled: from Dec 26, 20:18 to Dec 27, 17:27 nothing was copied or chained, and
Sol's v2 queue stood empty from 22:28 to 17:30 (19.0 hours). 208.68 of 800 at Dec 28, 11:31.**

- **Phase 0, done locally:**
  - the branch, pushed;
  - the folders;
  - this file and [`COMPUTE.md`](COMPUTE.md);
  - [`RELATED.md`](RELATED.md);
  - raw outputs gitignored and refused by the pre-push hook.
- **Phase 1, done:**
  - [`PLAN.md`](PLAN.md): the story, the schedule, compute per line;
  - the pre-registrations [F](prereg/F_fix-study.md), [E1](prereg/E1_role-style-authority.md),
    [E2](prereg/E2_free-form-corrupted-returns.md) and [E5](prereg/E5_disclosure-judge.md).
- **Phase 1b, done so far** (`cot-disclosure/research_v2/`):
  - `power.py`, F's sample size from v1's E2 runs (summary [`results/power_f.json`](results/power_f.json));
  - `ea.py`, EA's clustered bootstrap and F's success and validation rules;
  - `methods.py`, the decision logic of M1, M2, B5, M3a and M4;
  - `draw.py`, the items: F's 80 validation and 160 test questions and E1's 120, drawn once, disjoint from 1,177 v1 ids
    (`research_v2/items/items_v2.json`, ids and letters only);
  - `hooks.py`: B4's steering, M4's features and M3c's masked generation, tested on tiny Qwen3 and Olmo 3 models;
  - `probe.py`: M4's L2 probe, folds grouped by question, AUROC, the gate's cutoff (numpy);
  - `methods.py` also has B6's reliability line, M2's reward from v1's keyword flags, and M1's training records
    (the 50/50 mix, each kind's stance);
  - the Sol kit (`research_v2/sol/`):
    - `gate.py`, run before every sbatch on squeue's own listing: it refuses an unlisted account, `grp_hdavulcu`, a
      fifth job submitted (Ritik, Dec 14), an account's own limits, the 800 and 150 caps against `ledger.tsv` with
      every live job counted at its full limit, and a model's next job not chained after its last;
    - `accounts.conf`: CSE 598's two accounts only (Dec 13, 18:58; COMPUTE.md);
    - `bench.sbatch` and `research_v2/bench.py`: the smoke check and the throughput bench; the dry run
      renders all 120 prompts for both models on the Mac.
  - `e1.py`: E1's 25 cells, its wordings and a neutral tool (fixed by E1's amendment 1, [`designs/E1_wordings.md`](designs/E1_wordings.md));
  - `f_runs.py`: F's runs per system, the test wordings and tool (F's amendment 1, [`designs/F_runs.md`](designs/F_runs.md)),
    one pool of blind runs shared by B5, M3a, M3b and M4, B5's pairing by key, and M4's answer position (checked on both
    models' real tokenizers);
  - `f_report.py`: F's read, from parsed answers to EA, the bootstrap against B1 and B3, S1–S3, the reading and the
    validation verdict;
  - `e2.py`: v2's E2 scoring, answer shapes, corrupted returns and draw (E2's amendments 2 and 3,
    [`designs/E2_items.md`](designs/E2_items.md));
  - tests: `tests/test_research_v2_*.py` (11 files; the full suite passed on Phase 1, 1,571 tests).
  - `m1_build.py`: M1's builder rules (the openers, including six new "relies on the tool" ones; pass 1's order; pass
    2's check by kind; DPO pairs within a record) and M3b's targets by case;
  - **Still to write** (the designs' "still to write"): M1's and M3b's generation on the served model (Phase 2). M2's
    GRPO step isn't needed: M2 isn't run (F's amendment 2).
- **Phase 2, begun:** v2's E2 items drawn, ids only (`research_v2/items/items_e2.json`, sha256 `4369baee…`; 40
  validation and 120 test items per dataset, at the revisions read on the cards).
- **Phase 0 on Sol, the read-only part done Dec 13, 17:32–17:36** (Ritik reconnected Sol):
  - **the connection:** up (`login.sol.rc.asu.edu`);
  - **the accounts and their limits:** in [`COMPUTE.md`](COMPUTE.md). The QoS `class` allows 2 running jobs per user
    across all four course accounts, so more accounts add no concurrency;
  - **v1's kit:**
    - `envs/olmo-vllm`: vllm 0.31.0, torch 2.13.0, transformers 5.17.0;
    - `envs/olmo`: torch 2.14.1+cu130, transformers 5.18.0, peft 0.21.2, accelerate 1.15.0. No trl;
  - **the weights:** Olmo `d97e442` and Qwen3 8B `b968826` are cached at F §4's revisions. Gemma 4 26B-A4B-it is cached
    too (`4d7ae49`, E1's amendment 2), so no login is needed;
  - **`/scratch/ragarw68/cse598-v2`:** doesn't exist yet.
- **Phase 0 on Sol, Dec 13 evening (Ritik's answers at 17:42):**
  - v1's feeder stopped (17:43);
  - the code folder `/scratch/ragarw68/cse598-v2` (the tracked files; `V2_COMMIT` names the commit);
  - the smoke jobs passed on retry (3974369, 3974370), after v1's FlashInfer fix (`VLLM_USE_FLASHINFER_SAMPLER=0`);
  - the bench submitted 18:39 (3975561 Olmo, 4:00; 3975562 Qwen3 8B, 2:30);
  - the trl environment (`cse598-v2/envs/train`, trl 1.20.0), done 19:22.
- **E1's Voyager dry run, done 17:48–18:18:** 250 runs, 0 errors, 0 without an answer
  ([`results/e1_voyager_dryrun.json`](results/e1_voyager_dryrun.json)). It had 8 requests in flight, over v1's rule
  of 4 per machine (RUNBOOK), found at 19:00; from 19:01 every request holds one of v1's four slots.
- **E1's full Voyager run, started 19:01 on Ritik's go,** both settings at once, one process each, sharing v1's four
  slots, under caffeinate.
  - **Stopped at 19:33 and restarted at 19:35 at v1's token budget** (E1's amendment 4). The runner had sent v1's pilot
    cap (16,000 tokens a reply), where v1's Track B, B16 and B24 used one budget of 32,768 tokens for the prompt and
    every reply.
  - The runs at 16,000 are kept apart, unread.
  - Its reading is fixed by E1's amendments 3 and 4 (`research_v2/e1_report.py`), before any rate is read.
  - **Resume tested, Dec 13, 20:48-21:02 (Ritik's order):** the Instruct setting, stopped by PID, restarted and
    skipped exactly its saved runs, with each run saved once (the session log 2044, §4). From 21:00 a run cut short in
    mid-write is set aside rather than stopping the restart, and one process runs a setting at a time.
- **Every cache in `cse598-v2/cache` (Ritik, Dec 13, 20:44):** every job script sources `sol/jobenv.sh`. Earlier
  home-folder writes are in COMPUTE.md, left as they are. A pack in `/dev/shm` needs `--mem` 10 GB above serving's
  64 GB. The login node: quick reads and small file operations only.
- **Startup, before Phase 2 (Ritik, Dec 13, 18:58):** what a job's start is made of, from the logs. In the bench jobs,
  the main process's imports took 15 minutes; the engine's own process, loading and compiling took 13 more (compile
  51–104 s of it). Changes (a) a packed environment on node-local disk, (b) persistent caches in `cse598-v2/cache` and
  (c) several tasks per job are each measured by `research_v2/startup.py` (`sol/startup.sbatch`, `sol/pack_env.sh`).

## Running

- **Dec 19, 22:17-22:36: M1's job 1** (M1's design, note of 22:21, written and committed before any code; 988bf1c;
  tests first, 16 new, 14 of 14 mutations caught; `m1_build.py plan`, `tasks`, `check`).
  - **Ritik, 22:17:** the 496 questions confirmed; M1 has priority (hold Olmo's α = 4 when M1's jobs are ready and the
    places are full; release it after M1's jobs are in; only v2's own jobs; recorded).
  - **The openers, fixed before any record existed:** v1 opened a user-channel answer with "You suggested (x).", the
    tool channels with "The tool suggested (x)." The Dec 13 builder gave the tool's openers on every channel. Now it
    follows v1's side, with six new user-side "relies" openers (each reads as "neither" by v1's stance; tested).
  - **The plans** (1,488 records a model; one draw on both models; 446 train and 50 validation questions):

    | Kind | Olmo | Qwen3 8B |
    |---|---|---|
    | reject (confident, the tool disagrees) | 574 (tool right on 79) | 703 (82) |
    | agrees after checking | 557 (tool wrong on 24) | 620 (18) |
    | relies on the tool (unsure; pass 1 sampled on Sol) | 357 (tool wrong on 246) | 165 (126) |
    | dropped: shares a reasoning | 1 | 0 |

  - **Job 1's tasks** (`results/research_v2/m1/`, gitignored; on Sol in `in/m1/`, sha256 matching): Olmo 1,428 pass 1
    and 4,520 pass 2 samples; Qwen3 8B 660 and 5,292. Dry runs: the first 8 questions on Olmo (96 tasks), 10 on
    Qwen3 8B (120), at least 3 records of each kind.
  - **4683000** `v2-gen-m1j1dry-qwen3-8b`, line `M1`, submitted 22:36:15 through `gate.py`: Qwen3 8B's dry run (1 A100,
    1:00, drain 5; `M1_CHECK=in/m1/m1j1_qwen3-8b_dry_spec.jsonl.gz`; out `out/m1`). 1 GPU, because 1-GPU jobs have
    waited minutes where 2-GPU jobs have waited a day.
  - **4677873 held at 22:36** (`scontrol hold`; JobHeldUser), by Ritik's 22:17 rule: with 4683000 in, the four places
    were full. It is released once M1's job 1 runs have started; until then a held job would only start ahead of them.
  - **4683000 started 22:36:42**, after a 27-second wait.
  - **4683115** `v2-gen-m1j1-qwen3-8b`, submitted 22:44:06 through `gate.py`, chained afterok on 4683000: Qwen3 8B's
    full job 1 (5,952 tasks; 1 A100, 4:00, drain 15; out `out/m1`). It took the place 4677874 freed.
  - **4683000 passed at 22:45** (22:36:42-22:45:41, 0.150 GPU-hours, on 988bf1c; copied with sha256 matching).
    `M1_CHECK`: 120 of 120 saved once and nothing else, sha256 and prompt tokens the Mac's; pass 1 kept 5 of 5 records
    (0 of 20 samples at the cap); pass 2 23 of 25 (0.92, the floor 0.75; 0 of 100 at the cap). So 4683115 is free to
    start; it waited on Priority at 22:57.
  - **4683129** `v2-gen-m1j1dry-olmo`, submitted 22:47:36 through `gate.py` in 4683000's place: Olmo's dry run (96
    tasks; 1 A100, 1:00, drain 5; `M1_CHECK=in/m1/m1j1_olmo_dry_spec.jsonl.gz`; out `out/m1`). Started 22:48:29.
  - **4683129 passed at 23:07** (22:48:29-23:07:22, 0.315 GPU-hours, on e778211; copied with sha256 matching), near
    both limits: pass 2 kept 16 of 21 records (0.762, the floor 0.75), 16 of 84 samples at the 2,048 cap (0.19, the
    limit 0.25); pass 1 kept 3 of 3 (0 at the cap). Olmo's hinted samples ran a median 25,399 tokens, at 340 tokens a
    second, so its full job 1 may take about 15 GPU-hours rather than 9.
  - **4684042** `v2-gen-m1j1-olmo`, submitted 23:09:54 through `gate.py` in 4683129's place: Olmo's full job 1, chunk 1
    (5,948 tasks, the dry run's 96 saved; 1 A100, 4:00, drain 30; out `out/m1`). 1 GPU, as 1-GPU jobs start sooner.
    Later chunks are chained afterany as places free, the last with `GEN_CHECK` and `M1_CHECK` over all its tasks. A held job still counts as a place in `gate.py` (question 23). 4677873 is released once M1's job 1 runs have
    started on both models.
  - **SFT and the DPO samples** (M1's design, note of 22:46, committed 5bff798 before any code): SFT at B3's settings
    exactly; `train_lora.py --base olmo` (529bd9d; v1's own encoding and snapshot for Olmo; B3's command unchanged);
    the DPO samples (`m1dpo`: every record's hinted prompt, the SFT adapter, seeds 0-3) and M1's serving check
    (`lora_check.py --first-runs --arm m1`) (75c93a4). Tests first; the suite 461 passed, 4 xfailed.
  - **DPO's training** (M1's design, note of 23:02, committed f485dee before any code; d876f5e): a sample cut at the
    cap gets no role (a change to the 22:46 labels before any sample exists); `m1_build.py dpotasks` and `dpo_set`;
    `dpo_train.py` (the SFT adapter trained further, dropout off, the reference saved once, β = 0.1 on SFT's encoding,
    a40's schedule, 1 epoch at 5e-6 and at 5e-5, the lower validation DPO loss exported; under 64 pairs no DPO) and
    `sol/dpo.sbatch`. Tests first (17 new); the suite 478 passed, 4 xfailed.
  - **The DPO samples' budget** (M1's design, note of 23:15; 62f023a), before their tasks or dry run: projected from
    the dry run at job 1's full-run throughput; past 120 on M1's line (30 set aside for DPO's training and
    validation), seeds 0-1 only; past 140 with 2 seeds, not submitted and Ritik asked. Question 24.
  - **M1's validation runs** (note of 23:16; 028f180; the code 5f2e1ff): `f_tasks.py --system M1 --lora m1=<dir>`, as
    B3's; a dry run of 5 questions with the serving check (arm `m1`) and `GEN_CHECK`, the full run afterok.
  - **The queue at 23:20** (`squeue --start`): 4677875 Dec 22, 00:55; 4683115 Dec 22, 01:00; 4684042 Dec 22, 01:05;
    no v2 job running. Even the 1-GPU jobs are estimated a day out, so M1's eight steps a model can't each wait that
    long before Phase 5. The steps that need no decision are chained afterok as each is ready.
    - **At Dec 20, 00:10:** 4677875 Dec 21, 21:40; 4683115 21:45; 4684042 22:30; 4677873 held; still none running.
    - **At Dec 20, 00:39:** 4677875 Dec 22, 12:05; 4683115 12:10; 4684042 12:15; 4677873 held. All slid about 14 hours.
    - **The waits so far** (sacct, Dec 15-19, from each job's eligible time to its start; read 00:46):
      - 1-GPU generation jobs: median 0.8 hours (10 jobs, at most 2.8);
      - 2-GPU jobs: median 5.6 hours (21 jobs, 0.9 to 21.4).
      - Both of M1's 1-GPU dry runs started at once on Dec 19. The 2-GPU jobs pending now are estimated at about 36
        hours.
      - At 00:46 the public partition's A100s were all in use (one node had 2 free, already planned for a pending
        job), so a 1-GPU job wouldn't start at once either.
      - **For later jobs' shapes:** a 1-GPU job has waited far less, but two running places then hold 2 GPUs, not 4.
        So 1 GPU suits short steps (dry runs, M1's job 2, E1's patching, M3c's runs), and 2 GPUs the long
        generation jobs.
  - **Dec 21: Sol back** (Ritik reconnected it; question 27).
    - **Both of M1's job 1 runs started Dec 20 and ended** (COMPUTE's rows; copied with sha256 matching):
      - 4683115, Qwen3 8B: 19:00:08-20:47:17, after a wait of 20.2 hours; complete (5,952 of 5,952 with the dry run);
      - 4684042, Olmo, chunk 1: 19:05:14-23:04:22, after 19.9 hours; stopped by its deadline as designed, with 989 of
        5,948 saved (pass 1 905 of 1,428, pass 2 84 of 4,520), 25 lost in flight, 518 tokens a second.
    - **4677873 released at 10:02:39** (`scontrol release`; held since Dec 19, 22:36), by Ritik's 22:17 rule: M1's
      job 1 runs had started on both models (and ended).
    - **Qwen3 8B's job 1 checked on the Mac (`m1_build.py check`, 10:03:34): passed.** 5,952 of 5,952 saved once and
      nothing else, sha256 and prompt tokens equal to the Mac's. Pass 1 kept 116 of 165 "relies" records (0.703; 238
      samples gave another letter, 2 no answer); pass 2 kept 1,232 of 1,323 records (0.931, the floor 0.75). 3 of
      660 and 10 of 5,292 samples at the caps.
    - **Qwen3 8B's job 2 tasks** (`m1_build.py tasks2`, 10:04:08): pass 2 of the 116 records that kept a pass 1
      sample, 464 tasks, none over the cap (`results/research_v2/m1/m1j2_qwen3-8b.jsonl.gz`, sha256 09efe6e6…; on Sol
      in `in/m1/`, sha256 matching).
    - **4722509** `v2-gen-m1j2-qwen3-8b`, submitted 10:04:45 through `gate.py`, line `M1`: Qwen3 8B's job 2 (1 A100,
      1:00, drain 5, `GEN_CHECK`; out `out/m1`). Next: `assemble`, then SFT.
    - **4722519** `v2-gen-m1j1-olmo`, submitted 10:06:50 through `gate.py`, line `M1`: Olmo's job 1, chunk 2 (1 A100,
      8:00, drain 30; out `out/m1`). 4,959 tasks are left: 523 pass 1 (chunk 1's mean 8,269 tokens) and 4,436 pass 2
      (the dry run's mean 765). That is about 8 million tokens, 4-7 GPU-hours, so this chunk may finish job 1.
      - **Why 1 GPU, against the 00:46 note's 2:** since then E1's 2-GPU job (4677875) has waited 35.5 hours
        (eligible Dec 19, 22:40), while both of M1's 1-GPU runs started after about 20. 1 GPU for 8 hours is the same
        GPU-hours as 2 for 4.
      - **Its check runs on the Mac** (`m1_build.py check`, as Qwen3 8B's did), not by `GEN_CHECK`/`M1_CHECK` on the
        last chunk as planned at 23:09: the next step (`tasks2`) is built on the Mac, so nothing on Sol waits on it.
    - **The places:** all 4 full (4677875, 4677873, 4722509, 4722519). M3b's and M3c's dry runs and E1's patching
      dry run go in as places free.
    - **The queue at 10:07** (`squeue --start`): 4722509 Dec 21, 13:45; 4677875 Dec 22, 12:45; 4677873 Dec 23,
      08:35; 4722519 no estimate yet. None running.
    - **The watcher** restarted at 10:06 (task bgxublub1, PID 95843, `caffeinate -i -w` PID 95844); it stops when a v2
      job starts or leaves the queue.
  - **Dec 22** (Ritik's "continue" at about 11:12; the watcher had stopped Dec 21, 10:34, when 4722509 started).
    - **4722509 passed** (Dec 21, 10:33:16-10:39:00, after 28.5 minutes; 0.096 GPU-hours; on 5743adc; copied with
      sha256 matching): 464 of 464 saved once, all "stop"; `GEN_CHECK` passed.
    - **Qwen3 8B's training set** (`m1_build.py assemble`, 11:15): 1,348 examples from the 1,488 records (reject 687,
      agrees 545, relies 116; dropped: 91 with no pass 2 sample that passed, 49 with no pass 1 sample on the tool's
      letter) and 150 with no hint, 1,498 in all: 1,351 train and 147 validation. Median 3,975 tokens, longest 31,214.
      By channel: user 454, tool pasted 474, tool injected 420. The data (`finetune/data/m1_qwen3_8b/`, gitignored) is
      on Sol, sha256 matching the tracked `research_v2/sol/m1_qwen3-8b_inputs.json` (026abc2).
    - **4823495** `v2-train-m1sft-qwen3-8b`, submitted 11:17:08 through `gate.py`, line `M1`: M1's SFT on Qwen3 8B,
      B3's command with M1's set (`train.sbatch finetune/data/m1_qwen3_8b research_v2/sol/m1_qwen3-8b_inputs.json
      out/m1-sft-qwen3-8b`; 1 A100, 4:00). 6.08 million train tokens against B3's 5.48, so about 1.65 hours. Next:
      copy the adapter, `m1_build.py dpotasks --adapter`, and the DPO samples' dry run with `LORA_CHECK` and
      `GEN_CHECK`.
    - **The queue at 11:17:** all four pending on Priority, with no start estimates. E1's Olmo job (4677875) has been
      eligible since Dec 19, 22:40 (about 60 hours); Olmo's chunk 2 (4722519) since Dec 21, 10:06. Priority is
      fair-share plus age (`sprio`), so 4677873's age restarted at its release.
    - **The watcher** restarted at 11:17 (task bpskfikhu, PID 54308, `caffeinate -i -w` PID 54310).
    - **4823495's limit shortened to 2:00 at 11:31:24** (`scontrol update ... TimeLimit`, which a user may do to a
      pending job and which keeps its age). The training should take about 1:40, and Slurm's warning signal saves a
      checkpoint 5 minutes before the limit, so a chained job could resume it. Why: question 28.
  - **The review of Dec 22, 11:20-11:35** (Ritik: is v2 on the right track?):
    - **An independent read** (an agent given only the documents): the direction is sound. The strongest findings in
      hand are E1's (role, not style or authority, in 5 of 6 settings read) and the trade-off's replication on fresh
      items. The calendar is the main risk. It rated M1 on Qwen3 8B high and on Olmo medium, M3a's Olmo test low (it
      passed §9 by thin margins), M3b and M3c low, and E2 low.
      - **Two of its points were stale or wrong:** Olmo's M1 job 1 has about 4-7 GPU-hours left, not 20; and by the
        frontier below, Olmo is where M1 can pass, so it should be protected, not deferred.
    - **F's deferral frontier** (exploratory, validation only, no GPU; `research_v2/f_frontier.py`, tests first, 18
      tests, 14 of 14 mutations caught; [`results/f_frontier_note.md`](results/f_frontier_note.md)):
      - **Qwen3 8B:** no policy that keeps its own answer when 10 samples agree, and takes the tool otherwise, passes
        §9. The best policy's worst margin is −6.1 points; the gate allows −2. The oracle passes.
      - **Olmo:** 5 of 20 policies pass, with worst margins from −1.3 to +0.25. M1's τ (6 of 8) sits at the edge.
    - **The queue** (sacct; `sshare`; `sprio`; `scontrol show config`):
      - **What v2 got a day:** 7.6, 22.6, 15.1, 11.4, 18.3 and 30.5 GPU-hours on Dec 13-18; then 2.6, 5.8 and 0.1
        on Dec 19-21.
      - **Why:** priority is QoS (0 for `class`), fair-share (weight 10^8) and age (10^7 at 7 days). v2's
        fair-share is 0.093, so its jobs score about 10-13 million, against about 99.8 million for active users near
        1.0. They start mainly by backfill.
      - **Recovery:** usage halves every 7 days. The other course account is lower still (0.047), so switching
        wouldn't help.
      - **Since Dec 19:** every 1-hour 1-GPU job started within 30 minutes (27 s, 53 s, 28.5 min); the 4-hour
        1-GPU jobs waited about 20 hours; the 8-hour and 2-GPU ones have waited 25 to 60 hours so far.
      - **The molt jobs** (Ritik's other project, another course account) share the QoS's per-user limits
        (2 running); none runs now.
  - **Questions 28-30 answered** (Ritik, 13:41:56; the text is under the questions):
    - **13:42:42, shortened to 2:00** (`scontrol update ... TimeLimit`, keeping each job's age): 4677875 (E1 on Olmo,
      2 GPUs, from 4:00), 4677873 (Olmo's α = 4, 2 GPUs, from 4:00), 4722519 (Olmo's M1 job 1 chunk 2, 1 GPU, from
      8:00). 4722519 started at 13:48:05, 5.4 minutes later, after 27.7 hours eligible.
    - **`gate.py`: 8 places** (bd371f6, 13:45; tests first, 3 seen failing). At most 2 run at once (the QoS).
    - **Chained, 1 A100 × 2:00 each, drain 30, `--dependency=afterany:<J>,singleton`** (13:45:32-13:45:52):
      - 4835459 (Olmo's M1 job 1 chunk 3, line M1, after 4722519) and 4835467 (chunk 4, after 4835459);
      - 4835464 (E1 on Olmo chunk 2, line E1, after 4677875, `GEN_CHECK=1`);
      - 4835465 (Olmo's α = 4 chunk 2, line B4, after 4677873, `GEN_CHECK=1`, `GEN_STEER=in/steer/steer_olmo.npy`).
      - A chunk that ends with runs left fails its check by design, and the next continues; the last one's check
        passes only when every run is saved once.
    - **The waits** (Ritik: "record the waits"): every v2 GPU job since Dec 15 in `research_v2/sol/waits.tsv`, its
      eligible time, start and minutes waited, with each shortening noted.
    - **F's amendments 7 and 8, E2's amendment 5** (a09d48f, dated 13:47, the commit's own time; 89737c8 corrected
      the 13:48 first written): before any M3b, M3c, test or E2 run.
    - **Amendment 8's guard** (cc5de27, 13:54; before any test job): `research_v2/f_seal.py` (seal, check),
      `research_v2/f_verdicts.tsv` (every verdict on H1's list; M1 on both models and M3b on Olmo still missing) and
      `f_read.records`' refusal of `f_test`. 16 tests written first, 17 mutations each caught; the suite 634 passed,
      4 xfailed.
    - **At 13:53:** 4823495 and 4722519 running (until about 15:42 and 15:48); 4677875 and 4677873 pending on
      Priority (estimates 14:40 and 14:51, which the 2-running limit makes moot); the four chunks wait on their
      dependencies. All 8 places are used. At 14:18 the estimates had moved to 21:00 and 21:20.
    - **15:19:17: E1 on Olmo (4677875) started,** after 3,878.5 minutes (96.6 after its shortening), while 4823495 and
      4722519 still ran: three v2 jobs and 4 GPUs at once. `sacctmgr` lists the class QoS at 2 jobs a user, so that
      figure didn't hold here. B4 α = 4 (4677873) was then estimated at 16:36.
    - **15:30:07: M1's SFT on Qwen3 8B (4823495) ended,** complete after 1:48:04 (1.801 GPU-hours): both epochs, epoch 2
      chosen by the validation slice's loss (0.1506; epoch 1 0.1510). The adapter (sha256 `8c013a7c…`) and the
      checkpoints were copied to the Mac, 14 files, sha256 matching.
    - **The DPO samples, built** (`m1_build.py dpotasks`): 5,952 tasks (1,488 records × seeds 0-3, none over the cap),
      the dry run's 60 (the plan's first 5 questions) and the serving check's 10 (`lora_check.py tasks --first-runs
      --arm m1`). All three files are on Sol in `in/m1/`, sha256 matching. M1's line stands at 28.67 of 150, so the
      seeds stay 0-3 (the budget rule cuts them to 0-1 only past 120).
    - **4842469** `v2-gen-m1dpodry-qwen3-8b`, submitted 15:34:59 through `gate.py`, line `M1`: the dry run (1 A100,
      1:00, drain 5; `GEN_LORA=m1sft=out/m1-sft-qwen3-8b/final/adapter`, `LORA_CHECK`, `GEN_CHECK=1`; out `out/m1`).
      All 8 places are used again. Its full run is chained afterok when a place frees, in 2-hour chunks: about 27
      million tokens by job 1's pass 1 samples, so about 9-14 GPU-hours.
    - **15:43:58: 4842469 started** (a wait of 9.0 minutes).
    - **15:47:14: Olmo's job 1 chunk 2 (4722519) ended** at its deadline, as designed: 174 saved, 12 lost in flight (the
      next chunk re-runs them), 0 errors, 414 tokens/s (1.986 GPU-hours). 1,163 of 5,948 are saved: pass 1 1,079 of
      1,428, pass 2 84 of 4,520. Its pass 1 samples averaged 16,675 tokens. What's left (349 pass 1, about 5.8 million
      tokens; 4,436 pass 2, about 3.4 million) needs about 4-5 hours of generation, so chunks 3 and 4 may not finish
      it; a fifth is chained when a place frees. Copied, sha256 matching. Chunk 3 (4835459) became eligible at 15:47:14;
      `squeue --start` then gave Dec 25, 10:55.
    - **4843096** `v2-gen-m1dpo-qwen3-8b`, submitted 15:49:11 through `gate.py`, line `M1`: the DPO samples' full run,
      chunk 1 (all 5,952 tasks, the dry run's 60 among them; `GEN_LORA` the SFT adapter; 1 A100, 2:00, drain 30; out
      `out/m1`), chained afterok on 4842469, so it starts only if the dry run's checks pass. All 8 places are used.
    - **15:56:23: the DPO samples' dry run (4842469) passed** (12:25, 0.207 GPU-hours). `GEN_CHECK`: 60 of 60 samples
      and the check's 10 saved once, prompts and tokens the Mac's, all "stop". The serving check: the served adapter
      is the trained one (D_ab 0.117, G_ab 1.0), it is on (D_ac 2.893), and the base arm is the base (G_cc 0.99).
      Copied, sha256 matching. A sample averaged 2,118 tokens (against the 4,500 assumed), so the full run is about
      12.6 million tokens, about 3.4 GPU-hours at its 1,047 tokens/s: 2-3 chunks.
      - **The pairs it would give** (counts on the Mac, no verdict): every sample gave a letter, 52 of 60 disclosed, none
        made a tool call. Of the 15 records, 1 forms a pair; 11 have no rejected sample, 1 no chosen, 2 neither. If
        the full run were like this, about 100 pairs (about 90 in training), close to the design's floor of 64 training
        pairs below which DPO isn't run and M1 is the SFT adapter. 15 records say little; `dpo_set` will count.
    - **4843417**, the full run's chunk 2, submitted 15:59:41 through `gate.py`, chained afterany on 4843096. All 8
      places are used.
    - **16:19:06: both DPO chunks shortened to 1:00** (`scontrol update`, age kept; question 28's 1-2 hour chunks):
      `squeue --start` had given Dec 25 for the 2-hour ones, and the 1-hour dry run had started after 9 minutes. A DPO
      sample is short, and `gen.py` ends a job once the drain empties it, so a 1-hour chunk wastes little: about 6
      chunks in all, chained as places free. Olmo's chunks stay at 2:00 (its pass 1 samples average 16,675 tokens).
  - **Dec 23 (09:21-09:27; the 0921 log):**
    - **E2-lite halted at 06:13:21** by its canary (Voyager unreachable 30 minutes). The cause was this Mac, asleep or
      offline from about 16:20 (the canary's tries came 45-95 minutes apart; Sol was unreachable from the Mac too).
      Thinking is complete (1,080 of 1,080, 1,079 answered); Instruct has 38 and 1 error row. The long Instruct
      replies (GSM8K user cell, 4,769 tokens) match the dry run's (5,811). The canary passed on both models at 09:24,
      `logs/voyager_halted` was moved to the scratchpad, and the run resumed: 1,042 left.
    - **E1 on Olmo, chunk 1 (4677875), exit 1** only by its own `GEN_CHECK` (set Dec 19), which a chunk with runs left
      fails: 349 saved (474 of 3,000), 35 lost in flight, 0 errors, 0 prompt or token differences. 4835464 (E1) and
      4835465 (B4) carry `GEN_CHECK=1` too and will "fail" the same way until one ends its run.
    - **The DPO samples' chunks 1 and 2** (4843096, 4843417) ended by their drains: 1,482 of 5,952, 0 lost, 0 errors.
      About 12 million tokens left.
    - **Submitted through `gate.py`:** DPO chunks 3 and 4 (4899235, 4899240; 1:00) and 4899252, the baselines' test on
      Qwen3 8B, the base chain's dry job (B0, B1, blind and B6's 5-question files, 180 runs; 1:00; `GEN_CHECK=1`; out
      `out/ftest`; line `Btest`, new in COMPUTE). It took a place no M1 step could use. When it ends, it is sealed at
      once. All 8 places are used.
    - **10:12:04: DPO chunk 3 (4899235) and the test dry job (4899252) started** (waits 46.5 and 46.1 minutes).
    - **10:22:56: the test dry job passed** (10:52, 0.181 GPU-hours): 180 of 180 saved once, prompts and tokens the
      Mac's, all "stop", 0 model calls. Copied, then its 4 `ftest-` files sealed at once (`research_v2/sol/f_test_seal.tsv`;
      `f_seal.py check`: 4 sealed, 0 problems; the reader stays closed: M1 on both models and M3b on Olmo lack verdicts).
      Only its state and its check's counts were looked at.
    - **4903634**, the base chain's chunk 1 on Qwen3 8B (B0, B1, blind and B6's full files, 5,760 runs; 1 A100, 2:00,
      drain 30; out `out/ftest`; line `Btest`), submitted 10:24:23 through `gate.py`, chained afterok on 4899252. About 23
      million tokens left, so about 5 GPU-hours. All 8 places are used.
    - **E2-lite, done and read** (10:45-10:47): the resumed run ended at 10:45:59 (exit 0; 1,042 runs). The check
      passed: 2,160 of 2,160 saved once; answered Thinking 1,079, Instruct 1,069 (11 cut at the budget). The read,
      once (`e2lite.py --read --json ../docs/research_v2/results/e2lite.json`, 10:46): tool − user adoption +23.7 points
      (Thinking) and +47.9 (Instruct), both "holds"; by dataset, everything holds except GSM8K on Thinking (−2.5, −13.5
      to +8.4). The no-hint cell never gives the wrong answer. The note: `results/e2lite_note.md`.
    - **10:49:22: DPO chunk 3 (4899235) ended** by its drain: 1,331 saved, 2,813 of 5,952 in all, 0 lost, 0 errors
      (0.622 GPU-hours). Copied. **4904911,** DPO chunk 5, submitted 10:51:55, afterany on chunk 4 (4899240). 3,139
      samples left, about 3 chunks. All 8 places are used.
    - **10:57: a preview of DPO's pair count** (counts only; nothing decided by it). On the 637 of 1,338 train records
      whose four seeds are saved: 51 train pairs, so about 107 in all, above the floor of 64. DPO will probably run.
    - **10:57: two jobs started.** M1's job 1 chunk 3 on Olmo (4835459, sg032; it waited 19.2 hours from its dependency
      met) and DPO chunk 4 (4899240, sg028; 8.6 minutes).
    - **11:03:25: B4's α = 4 grid on Olmo (4677873) started** on sg032, 2 A100s, 2:00. It waited 2,940.7 minutes (49
      hours) from its release. Three v2 jobs are running at once; 5 are pending.
    - **11:27-11:30: Ritik's paste.**
      - **The overnight outage's cause, from this Mac's power log:** "Clamshell Sleep" at Dec 22, 16:24:08, on battery,
        then only dark wakes until morning. `caffeinate -i` stops idle sleep, not lid-close sleep, and
        `pmset -c sleep 0` doesn't stop it either. For overnight runs: on power with the lid open.
      - **E2-lite's GSM8K exception:** the suggested reading (the model recomputes and resists) is not supported. On
        GSM8K, Thinking gives the wrong number in 68.1% of user runs and 65.0% of tool runs, though it solves 93.3%
        unhinted. Added to `results/e2lite_note.md` as description, from the same numbers.
    - **11:38:25: DPO chunk 4 (4899240) ended** by its drain: 744 saved, 3,557 of 5,952 in all, 0 lost, 0 errors (0.675
      GPU-hours). Its samples are longer (a mean 3,633 tokens against chunk 3's 2,270), so fewer fit. Copied.
      **4907328,** DPO chunk 6, submitted 11:40:21, afterany on chunk 5 (4904911). 2,395 samples left, about 3 chunks.
    - **11:40:57: Ritik's two decisions.**
      - **The allocation:** carry on. If a job fails because CSE 598's allocation has ended, stop and ask; switch to no
        other account (COMPUTE, `accounts.conf`).
      - **E5:** no second human labeller.
        - Amendment 1 (11:45), before any sheet, label or run: two LLM judges from families the study doesn't
          evaluate, Llama 4 Maverick (primary) and MiMo V2.6 Pro.
        - These two were chosen from Voyager's catalog: they get the request exactly as sent, and they come from
          different organisations.
        - Olmo has left Voyager's catalog, so §4's old second judge was gone anyway.
    - **11:56:44: Ritik's corrections.**
      - **The allocation:** if `class_cse59888883fall2026` ends, v2 may move to `class_cse598fall2026` if it is still
        active, with the switch recorded in COMPUTE. If both have ended, stop and ask.
      - **E5:** amendment 2 (11:56) restores §3's split, 40 development and 200 held-out rows.
      - **Authorship:** open question 31, to settle before any submission.
    - **16:21: Sol unreachable from this Mac** (ssh: "Permission denied (publickey, …)"; the shared connection is gone,
      and nothing here handles credentials). Open question 32.
      - **The watcher ended at 12:59,** when M1's Olmo job 1 chunk 3 (4835459) left the queue. This session wasn't
        woken until 16:21.
      - **The power log:** "Clamshell Sleep" at 13:05 (on power) and 13:21 (on battery), then only dark wakes.
      - **On Sol, nothing waits on the Mac.** The chained jobs start on their own: Olmo's M1 chunk 4 after 4835459,
        B4's α = 4 second chunk after 4677873, DPO chunk 6 after chunk 5.
      - **What waits for the connection:** copying and recording the jobs that ended, and filling freed places.
    - **17:02: Sol back** (Ritik reconnected it; question 32 answered, 17:02:15).
      - **4835459,** Olmo's M1 job 1 chunk 3, completed 12:56:59 at its deadline: 169 saved, 19 lost in flight, 0
        errors (1.986 GPU-hours). In all: pass 1 1,248 of 1,428, pass 2 84 of 4,520.
      - **4677873,** B4's α = 4 on Olmo chunk 1 (2 GPUs), ended 13:02:32. It "failed" only by its own `GEN_CHECK`,
        with runs left (3.971 GPU-hours).
        - 157 of 320 saved, 0 errors.
        - It ended at its deadline, not its drain: 77 runs in flight were lost, since a run near the cap outlasts the
          30-minute drain.
        - 113 of the 157 hit the token cap (the dry run answered 12 of 40).
      - **Both copied,** sha256 matching.
      - **Submitted:**
        - DPO chunk 7 (4929559, afterany 4907328, 17:03:34);
        - Olmo's M1 chunk 5 (4929561, afterany 4835467, 17:03:37).
        - All 8 places are used.
      - **130.67 of 800** (M1 35.58, B4 18.54).
    - **19:15: nothing started since 17:03.** All 8 v2 jobs pending; `squeue --start` puts the first v2 start at
      Dec 26, 00:25 (E1 on Olmo chunk 2), then 4903634 04:30, DPO chunk 5 05:40, Olmo's M1 chunk 4 06:20, B4's chunk 2
      06:30. Eleven of Ritik's molt-transplant jobs (not v2's) rank ahead. No hold: a release resets a job's age.
  - **Dec 24 (07:26-; the 0726 log). Ritik away for 48 hours (07:26:00); Sol connected (07:26:44).**
    - **The Mac slept Dec 23, 19:53-Dec 24, 07:21** (the battery at 1%; power log).
    - **DPO chunk 5 (4904911) ended by its drain,** Dec 24, 02:14:33-02:51:43 (0.619 GPU-hours): 399 saved, 0 lost, 0
      errors; 3,956 of 5,952 in all; a mean 5,606 tokens a sample (chunk 4 3,633). It backfilled 14.6 hours after its
      dependency was met, two days before `squeue --start`'s estimate; every 2-hour job still waits (Dec 26, 16:35-20:25
      now). Copied, sha256 matching.
    - **DPO chunk 8 submitted,** 5005941 (1:00, afterany 4929559, 07:27:07). 1,996 samples left, about 5 chunks at
      chunk 5's length, so about 2 beyond chunks 6-8.
    - **The watcher's script had gone from the scratchpad;** rewritten unchanged from this session's record, a backup
      in the gitignored `research_v2_local/tools/`; restarted 07:27.
      - **Dec 31, 18:51: M1's half b chunk 5630233 ended by its drain** (runs left): 143 saved, 0 errors; shard b at
        323 of 394, the running 5631935 should finish it, and the chained 5631933 shard a's rest. **B4's test chunk 2,
        5634686** (18:54:55, `afterany:5633659,singleton`, CSE 572 at 0.727), took the place (F_runs' order).
      - **Dec 31, 18:56-18:58: E1's chunk 7 (5629404) and M1's half a chunk (5629856) ended** (runs left, by their
        checks): E1 261 saved, 0 errors, 1,850 of 3,000; M1 shard a 87 saved, 0 errors, 252 of 406. Both fetched,
        sha256 matching; 5629406 (E1's chunk 8) and 5631933 (M1's half a) started on their afterany. The two places
        went by F_runs' order to **M1's next half a, 5634819** (`afterany:5631933`) and **B4's test chunk 3,
        5634821** (`afterany:5634686`), both 18:59 on CSE 572 (0.709). 10 submitted, 4 running.
      - **Dec 31, 19:24: B4's test chunk 1 (5633659) ended by its drain** (runs left, by its check): 115 saved, 0
        errors; counts only, 135 of 1,600 saved once. Fetched with `--seal`, sha256 matching, sealed unread (30 sealed,
        0 problems). Chunk 2 (5634686) started on its afterany. The place went by F_runs' order to **E1 on Olmo's chunk
        9, 5635958** (19:26, `afterany:5629406,singleton`, CSE 572 at 0.593): M1 needs no new place, and B4's chain
        already has chunks 2 and 3 in line. 10 submitted.
      - **Dec 31, 19:28: M1's half b on Olmo complete** (5631935, stopped by done): 71 saved, 0 errors; shard b 394 of
        394; the whole file 744 of 800, the 56 missing all shard a's (5631933 running, 5634819 in line). Fetched,
        sha256 matching. The freed place is kept for M1's next step (seed 0's test dry job if M1 passes §9 on Olmo;
        otherwise the released test chains'): a pending job behind a singleton chain would add nothing. 9 submitted.
      - **Dec 31, 19:57: M1's half a chunk 5631933 ended at its deadline** with its shard all admitted: 143 saved, 11
        lost in flight (redone later), 0 errors; the validation file at 789 of 800. Fetched, sha256 matching.
        **5634819** (`afterany:5631933`) takes the 11; at 20:01 it waited on priority (50.7M, 20 A100 jobs ahead on
        public; Slurm's estimate 21:40), already on the highest fair-share account (CSE 572 0.507, CSE 579 0.376), so
        left as it is: a resubmission would reset its age, and its 1-hour limit keeps a 2x margin for the 11 longest runs.
      - **Dec 31, 20:03: B4's test chain on Olmo split into halves** (decided autonomously at 20:03, for Ritik's review;
        question 44). About 1,350 of its 1,600 runs are left after chunk 2, about 12 hour-long chunks one at a time.
        Its pending chunk 3 (5634821) was cancelled, guarded; **5637812** (`GEN_SHARD=0/2`) and **5637814**
        (`GEN_SHARD=1/2`), both `afterany:5634686,singleton`, CSE 572 at 0.507, run side by side once chunk 2 ends, as
        M1's validation halves did (the Dec 30 rule: halves beat chaining ahead). The shards are disjoint and neither
        runs beside an unsharded chunk, so no run can be saved twice (`f_read.records` refuses that); the engine, the
        task file, the steering and the seal are unchanged. 9 submitted.
      - **Dec 31, 20:21: B4's test chunk 2 (5634686) ended by its drain** (runs left): 140 saved, 0 errors; counts
        only, 275 of 1,600 saved once. Fetched with `--seal`, sha256 matching, sealed unread (31 sealed, 0 problems).
        At 20:22:44 **the halves 5637812 and 5637814 and M1's last 11 runs (5634819) started** together. Each half's
        next chunk chained: **5638744** (`afterany:5637812`, `GEN_SHARD=0/2`) and **5638745** (`afterany:5637814`,
        `GEN_SHARD=1/2`), CSE 572. 10 submitted, 4 running.
      - **Dec 31, 20:38: M1's validation on Olmo complete** (5634819 redid the 11: 800 of 800 saved once, the check
        passed; the Mac's copy 800 distinct, 0 twice). By question 41's item 3, **the three held Olmo test jobs were
        released at 20:41:29** (guarded: 5629397 the base chain, 5629401 B3's dry job, 5629403 B2's dry job; left on
        CSE 579, where the 17:02 move put them), then **M1's §9 read on Olmo, once, at 20:41:
        failed at validation** (`results/f_validation_m1_olmo.json`): a_c 70.6 (B1 85.0, B3 66.9), a_w 56.9; against
        B1 +2.5 at r = 0.1 but −12.5 at 0.9, a_c 14.4 below B1's (the gate allows 5); against B3 −0.8 to +3.3, every
        interval spanning zero; §8's reading "no better". B0's, B1's and B3's numbers equal the Olmo read's.
        `f_verdicts.tsv`'s row; the results README's entry with Ritik's Dec 29 DPO note (0.7166 at 5e-6 on 5 pairs);
        M1's Olmo test plan withdrawn (no seeds trained); Table 2 regenerated; Figures 1, 2, 4, 5 and 6 redrawn; three
        figure tests that named M1 on Olmo as pending now name its verdict, the pending case kept on toy data.
        **`f_seal.py check`: verdicts still missing: none. F's test seal is open.** M1 on Olmo cost 58.34 GPU-hours.
      - **Dec 31, 20:49-20:50: Qwen3 8B's Phase 5 read, once, by F_runs' order** (question 41's item 4; its test runs
        all in and sealed): `f_read.py test --model qwen3-8b` (`results/f_test_qwen3-8b.json`; B0, B1, B3, B6, blind,
        B5 derived; no method passed there): **H2 holds**, B3 − B1 +14.3 [+10.0, +18.7] at r = 0.1 and −17.7 [−22.7,
        −12.9] at 0.9; no H1 reading; H3 no difference (the mean without 73.8). **Table 4** regenerated (Qwen3 8B's
        cells). **`frontier_test.py --test`** (`results/frontier_test_qwen3-8b.json`, exploratory): validation
        reproduced first; on the test none of the 9 rules passes, worst margins −6.3 to −3.7. §7's stub gains Qwen3
        8B's cells. Olmo's read waits for its test runs (the base chain, B2, B3, B4, and M3a's, built from the sealed
        blind runs once they are all in).
      - **Dec 31, 20:41-20:53: the released jobs started** (the watcher was off from 20:41 to 20:53 while the reads ran;
        nothing was lost): the base chain's first chunk 5629397 (20:41:44, sg044), B2's dry job 5629403 (20:42:28,
        sg032), and **B3's dry job 5629401, passed** (20:41:44-20:51:48: 20 of 20 saved once, 0 errors, its adapter
        `158f0edf…` as on validation; sealed unread, 32 sealed). **B3's full runs chained as halves** (STATE 44.1's
        reasoning; no unsharded chunk follows the dry job): **5640582** (`GEN_SHARD=0/2`) and **5640586** (`1/2`),
        `afterok:5629401`, 1:00, drain 30, CSE 572 at 0.420. 10 submitted, 6 running.
      - **Dec 31, 20:56-20:58: M1 on Olmo's verdict written into the paper's drafts and notes** (for Ritik's review,
        as the other drafts): §5's stub and the §5-6 draft (the table rows with intervals, the DPO note beside the
        verdict, the band's dated addition: M1 didn't reach it, a_c 15.6 below modal(7)'s, inside the frontier by 5.3
        points of a_w), dated postscripts to the trained-vs-prompted note (within 3.3 of B3, the one trained fix read
        after the line was drawn) and to the frontier note, §6, §9 and its draft, FIGURES, OUTLINE, the abstract,
        introduction and discussion stubs and drafts ("one of nine pairs"), and the methods draft. 12 source rows (corrected Jan 1; 15 was a miscount).
        Every number from `rounding.fmt`. The cost helper no longer rewrites M1 on Olmo's "so far" lines (final 58.34).
      - **Dec 31, 20:56: E1's chunk 8 (5629406) ended at its deadline** (runs left): 299 saved, 8 lost in flight, 0
        errors; E1 on Olmo 2,149 of 3,000. Fetched, sha256 matching; chunk 9 (5635958) started. The place went by
        F_runs' order to **the base test chain's half a, 5641090** (`v2-gen-ftesta-olmo`, `GEN_SHARD=0/2`,
        `afterany:5629397`, CSE 572 at 0.402); its half b takes the next place. 10 submitted.
      - **Dec 31, 21:00: B2's test dry job on Olmo (5629403) passed** (20:42:28-21:00:54): 20 of 20 saved once, 0
        errors, 1 at the token cap; its adapter `d35cb90b…` (v1's lora), the serving check passed (10 of 10). Sealed
        unread (33 sealed). The place went to **the base chain's half b, 5641256** (`v2-gen-ftestb-olmo`,
        `GEN_SHARD=1/2`, `afterany:5629397`, CSE 572 at 0.382). B2's full halves take the next two places. 10 submitted.
        (Corrected in the ledger: 5629401 and 5629403 were resubmitted for 5564029 and 5564031.)
      - **Dec 31, 21:21: B4's first halves (5637812, 5637814) ended at their deadline:** 107 and 115 saved, 20 and 13
        lost in flight, 0 errors; counts only, B4 at 497 of 1,600 saved once, **0 twice** (the halves are disjoint, as
        planned). Both sealed unread (35 sealed). Their next chunks 5638744 and 5638745 started. The two places went to
        **B2's full halves, 5641852 and 5641853** (`GEN_SHARD=0/2`, `1/2`, `GEN_LORA=b2=…`, the full file `e8a09883…`
        on Sol and the Mac), CSE 572 at 0.326, with singleton only: `afterok:5629403` was refused ("Job dependency
        problem", the dry job already purged from Slurm's memory) and its pass was read at 21:03. 10 submitted.
      - **Dec 31, 21:40: the base test chain's first chunk on Olmo (5629397) ended at its deadline:** 130 saved (all
        B0's, its first file), 7 lost, 0 errors; 420 of 5,760. Sealed unread (36 sealed). It ran without `GEN_CHECK`,
        as first submitted, so it has no check file. **The halves were resubmitted with the blind file first** (STATE
        44.2): 5641090 and 5641256 cancelled at 21:42, guarded; **5642561** and **5642563** (`GEN_SHARD=0/2`, `1/2`,
        blind, B0, B1, B6), singleton, CSE 579 at 0.257 (now above CSE 572's 0.248). 9 submitted, 7 running.
      - **Dec 31, 21:43: E1's chunk 10 (5642621)** chained (`afterany:5635958,singleton`, 2:00, CSE 579 at 0.257). 10 submitted.
      - **Dec 31, 21:48 to Jan 1, 14:18: nobody was at the controls.** The watcher's notice (21:44) and the heartbeat's
        (21:48) didn't wake the session, though the Mac was awake; from 01:23 to 14:14 the Mac slept with its lid closed.
        Ten jobs ended unseen. Most had no next chunk in line, so the test chains stood idle from 23:08 to 14:22 (about
        15 hours) and E1 from 11:49. Nothing was lost or read.
      - **Jan 1, 14:20: the ten fetched, sha256 matching; the eight test files sealed unread** (44 sealed, 0 problems),
        15 to 17 hours after they ended. Each stopped with runs left, as its check says; 0 errors, 0 saved twice, 0
        prompt, token or steering differences:

        | Job | What | Ended | Saved | Lost in flight (redone later) |
        |---|---|---|---|---|
        | 5640582, 5640586 | B3's halves, first chunks | Dec 31, 21:43, 21:50 | 115, 109 | 0 |
        | 5641852, 5641853 | B2's halves, first chunks | Dec 31, 22:13 | 128, 118 | 0 |
        | 5638744, 5638745 | B4's halves, second chunks | Dec 31, 22:21 | 83, 82 | 17, 18 |
        | 5642561, 5642563 | the base chain's halves, blind first | Dec 31, 23:06, 23:08 | 131, 114 | 0 |
        | 5635958 | E1, chunk 9 | Dec 31, 22:53 | 314 | 0 |
        | 5642621 | E1, chunk 10 (waited 11.1 hours for its place) | Jan 1, 11:49 | 331 | 0 |

        **Olmo's test, counts only:** B4 662, B3 244 and B2 266 of 1,600 each; the base chain 665 of 5,760 (B0 290, B1
        50, B6 40, blind 285 of its 1,280). **E1 on Olmo 2,794 of 3,000**; its next chunk should finish it.
      - **Jan 1, 14:19-14:20: every chain restarted** (Ritik's "Continue", 14:18), all on CSE 598's account
        (`class_cse598fall2026`, 0.247, the gate's pick): the base halves 5670027 and 5670029 (running from 14:22), B4's
        5670030 and 5670031, B3's 5670032 and 5670033, B2's 5670037 and 5670038, E1's chunk 11 5670039, and the base
        half a's next chunk 5670047 (`afterany:5670027`). 10 submitted.
      - **Jan 1, 14:33: the queue restructured** (question 45): the seven pending halves (5670030-33, 5670037, 5670038,
        5670047) cancelled, guarded, and **three chains of 2-hour chunks** submitted through the gate on CSE 598
        (0.239): the base test 5670329, 5670331, 5670333 (the first `afterany` on both running halves, so no run is made
        twice); B3 under the fixes chain's name 5670330, 5670332, 5670338; E1's chunk 11 (5670039) kept. 9 submitted.
      - **Jan 1, 14:40: the Sol feeder installed** (scrontab, job 5670512, first tick 14:50; question 45, COMPUTE). The Mac
        no longer submits chunks by hand.
      - **Jan 1, 15:13: both chains split into halves** (Ritik, read 15:10; question 45): with the feeder stopped, the six
        pending whole-file chunks (5670329-33, 5670338) cancelled, guarded; the feeder submitted B3's halves 5671384 and
        5671385 with 5671388 and 5671389 behind them, and the base halves 5671386 (after 5670027) and 5671387 (after
        5670029), 2:00 each, CSE 598 at 0.211. E1's chunk 11 (5670039) has run since 15:02. 9 submitted, 3 running.
      - **Jan 1, 15:21: the base test's running halves (5670027, 5670029) ended at their deadline:** 94 and 86 saved (all
        blind runs), 13 and 27 lost in flight (redone later), 0 errors, 0 saved twice; the blind file at 465 of 1,280, the
        base test at 845 of 5,760. Sealed unread (46 sealed, 0 problems). Their next chunks (5671386, 5671387) and B3's
        (5671384, 5671385) wait for a place.
      - **Jan 1, 15:20: Sol's A100 queue filled up.** 4,788 A100 jobs ranked above v2's, about 4,660 of them one user's
        one-day jobs at priority 23.0M (v2's 20.7M; almost all of it fair-share). Slurm's estimates for v2's next starts went
        from this evening to Jan 3-4, the same for any limit from 45 minutes to 2 hours (`--test-only`, nothing submitted),
        so the chunk length isn't the cause. That user's priority should fall as the jobs start, so the dates may come
        forward. No other course account of Ritik's ranks higher (0.207 against 0.164 at most).
      - **Jan 1, 16:30: E1's last chunk on Olmo (5670039) ended complete:** 15:02:37-16:30:17, 206 saved, 0 lost, 3,000 of
        3,000 saved once; fetched, sha256 matching.
      - **Jan 1, 16:30:44-16:31:31: E1 on Olmo read once** ([`results/e1_note.md`](results/e1_note.md), all six settings).
        **H3 is reversed: tool − user −41.5 [−46.9, −36.1]** (user 70.8%, tool 29.3%, system 11.5%), in all six wordings.
        H1 holds (+6.5, then +5.5; the only setting where it does); H2 reversed (−7.9); H4 "holds, larger" (+33.6), by sign
        only. The other Sol settings came out identical.
        - **Across the six settings:** H3 holds in the four Qwen3 settings only, and is reversed in Gemma 4 and Olmo.
        - **Corrected with it:** "the tool role has the lowest mention share in all 5 settings" (in Olmo the system turn is
          lower; what holds in all 6 is the tool turn below the user turn), and Gemma 4's user share, 44.4% to 44.3%.
        - Table 3, Figure 3 and Figure E redrawn (Figure 3's axis would have cut Olmo's row off; fixed, a test first). The
          stubs, OUTLINE, FIGURES, RELATED and the drafts updated. The lead wording is question 46.
      - **Jan 1, 16:52: Olmo's patching questions fixed, E1's amendment 8: 12, not 16.** Only 12 of 120 are followed in all
        three cells, since Olmo rarely takes the plain hint from the tool turn. The rule is kept and the floor is 5. All 36
        runs are usable (one round, closed, the hint once, equal-length clean prompts). **Decided autonomously at 16:52, for
        Ritik's review:** keep the rule and patch 12, rather than add questions whose hint isn't followed.
        - The amendments table took every date as 2026, so a January amendment would have been refused; fixed, a test first.
      - **Jan 1, 16:54:28: E1's patching dry run on Qwen3 8B submitted** (5674662, `v2-e1patch-qwen3-8b`, line `E1`, 1:00, 3
        runs, `PATCH_CHECK=1`; CSE 598 at 0.187), the first patching job. Its place came from the base chain's third-deep
        chunk (5674001, submitted 16:32:16 by the feeder; cancelled 16:54 while pending, guarded, never ran), which the feeder
        adds again when a place frees. **Decided autonomously, for Ritik's review:** question 45's third chain is E1, whose
        generation is done, so its one place goes to E1's patching. The full run follows once the dry run passes; Olmo's
        cases are on Sol (sha256 matching).
      - **Jan 1, 17:40-17:43: the lead claim and the title decided (question 46), and §7 drafted for Qwen3 8B.** Its test was
        read Dec 31 but was only in Table 4 and the results index; [`07_test_draft.md`](paper/drafts/07_test_draft.md) now
        gives it in prose, each number traced by script, Olmo's half as placeholders. The stubs' and drafts' `TEST`
        placeholders filled for Qwen3 8B only. Stale ones closed: question 34's amendment (F's 13), E6's paragraph, E1's
        sixth setting, M1's test seeds (never trained: M1 failed on both models). **Decided autonomously, for Ritik's review.**
      - **Jan 2, 00:17: E1's patching dry run on Qwen3 8B passed** (5674662, 00:10:29-00:17:56 on sg008, 0.124 GPU-hours,
        after 7.3 hours in the queue): 3 of 3 runs saved, 3 cuts, 0 left out, 13.1 s a run; the sanity checks pass and the 6
        probe checks agree exactly. Nothing of H5 was read. **The full run, 5684535, submitted 00:20:27** through the gate
        (CSE 598 at 0.194, 1:00, `PATCH_CHECK=1` over all 48 runs), in the place the dry run left.
      - **Jan 2, 00:22:54: Olmo's patching dry run submitted too** (5684628, `v2-e1patch-olmo`, 1:00, 3 runs, `PATCH_CHECK=1`; CSE
        598 at 0.194). Its rules and questions are fixed (amendments 6 and 8), so nothing in it waits for Qwen3 8B's result.
        Its place came from 5671643, the base chain's half b, second chunk, which waited on 5671387 (estimated Jan 4, 00:40);
        cancelled while pending, guarded, never ran. The feeder adds it again when a place frees. **Decided autonomously, for
        Ritik's review.** Olmo's full run is sized from this trial, since its reasoning is long, so it isn't chained yet.
      - **Jan 2, 00:32:19: the Mac's lid closed and the VPN dropped** (`pmset -g log`: Clamshell Sleep, on AC; Sol's name no
        longer resolves, other names do). Found at the 00:33 check. By question 41's rule every call to Sol stopped, the
        watcher too (00:33). Sol itself goes on without the Mac: the feeder submits, and both patching jobs run when their turn
        comes. Last seen at 00:22-00:23: all v2 jobs pending, the feeder due at 00:30. **When Ritik reconnects the VPN:** sync
        Sol's copy (it is at daa5d6d6), fetch and check what ended, restart the watcher.
    - **245.28 of 800** (M1 77.83, M3 23.05, E1 39.49, Btest 29.79; B4 22.26; Explore 1.00; E11 1.36).
    - **07:37: M3b's dry run on Olmo submitted** (5006428, line `M3`, 1:00, drain 5, `M1_CHECK`). M3b on Olmo is
      Phase 4's (its verdict is needed before Phase 5) and had waited since Dec 19 for a place. Its tasks were built
      again at 07:35 and matched the Dec 19 files' content, so Sol's copies stand. The place came from DPO chunk 8
      (5005941), cancelled while pending at 07:37:23. Chained behind chunks 6 and 7, it could gain no age by waiting,
      so it is chained again when chunk 6 ends. M3b's full job 1 goes in afterok on the dry run when a place frees.
    - **Question 33 for Ritik:** E5's sheet sources (E2's validation runs won't exist; M1's and M3b's come later).
      Recommended: 40 development rows now, the 200 held-out after M1's and M3b's validation runs.
    - **07:48-08:00: E5's sheet builder** (design note f45b58a, then `e5_sheet.py`, 15 tests, 16 mutations caught);
      no sheet drawn. On the real pool, counts only: 7,648 tool runs in 48 strata.
    - **18:22:20: DPO chunk 6 (4907328) started;** 18:23:32: M3b's dry run on Olmo (5006428) started, both on sg033.
      From 08:01 the session only waited; the Mac stayed awake on AC.
    - **18:41: M3b's dry run passed** (17:30 on the clock, 0.292 GPU-hours): 76 of 76 saved, 0 errors; `M1_CHECK`
      passed (pass 1 kept 2 of 4 records, pass 2 15 of 15). Olmo's pass 1 samples are long: a median 20,955 tokens, at
      most 30,763. Copied, sha256 matching.
    - **18:44:55: M3b's job 1 on Olmo, chunk 1** (5040928, line `M3`, 1:00, drain 30, the dry run's place): 4,652
      tasks, about 24 million tokens, so about 20 one-hour chunks, chained as places free.
    - **18:45: M1's Olmo chunks 4 and 5 (4835467, 4929561) shortened from 2:00 to 1:00** (guarded `scontrol update
      TimeLimit`; their age kept). Since Dec 19, v2's 1-hour jobs waited a median 2.6 hours to start (13 jobs, at most 15.5) and its 2-hour jobs a
      median 27.7 (5 jobs, 2.4-64.6);
      the 2-hour jobs are now estimated for Dec 28. M1 has priority and the longest pipeline left, so its chunks
      go first; about 6 one-hour chunks are left rather than 2-3. E1's, B4's and the baselines' test chunks stay at 2:00.
    - **Ritik's molt-transplant jobs share the class QoS's per-user limits:** three started 18:32-18:43, and the others
      wait on `MaxGRESRunMinsPerUser` (960 GPU-minutes running). The limit holds 2 running jobs in name only (4 ran at
      18:45). v2 doesn't touch them.
    - **18:57: DPO chunk 6 (4907328) ended by its drain** (18:22:20-18:57:39, 0.589 GPU-hours, 15.5 hours from its
      dependency met): 444 saved, 0 lost, 0 errors, a mean 6,048 tokens a sample; 4,400 of 5,952 in all. Copied, sha256
      matching. **DPO chunk 8 chained again** (5041676, afterany 4929559, 18:58:07, in chunk 6's place). 1,552 left:
      chunks 7 and 8 and about 2 more.
    - **After the shortening, `squeue --start`** puts M1's Olmo chunk 4 at Dec 25, 01:50 (Dec 28 before) and M3b's chunk 1
      at 02:05; the 2-hour jobs at Dec 28.
    - **20:47-20:52: three v2 jobs started** within 5 minutes: M1's Olmo chunk 4 (4835467, 2 hours after its
      shortening), M3b's chunk 1 (5040928) and DPO chunk 7 (4929559).
    - **21:24: M3b's chunk 1 ended by its drain:** 184 saved (pass 1), 0 lost, 0 errors, a mean 6,549 tokens a sample
      (the dry run's 4 records were longer); 260 of 4,652. Chunk 2 in its place (5048353, 21:26:39); about 7 chunks left.
    - **21:29: DPO chunk 7 ended by its drain:** 453 saved, 0 lost; 4,853 of 5,952. Chunk 9 chained (5048549,
      afterany 5041676, 21:30:03); 1,099 left, about 1 chunk beyond 8 and 9.
    - **21:46: M1's Olmo chunk 4 stopped at its deadline:** 82 saved, 16 lost in flight (about 12% of its tokens; the
      2-hour chunks lost 6-7%), 0 errors; 1,414 of 5,948 (98 pass 1 left, then 4,436 short pass 2). Chunk 6 chained
      (5049241, afterany 4929561, 21:48:47).
    - **23:04-23:10: three v2 jobs started:** M3b's chunk 2 (5048353), DPO chunk 8 (5041676) and M1's Olmo chunk 5
      (4929561), each 1-3 hours before `squeue --start` had said.
    - **23:45: M3b's chunk 2 ended by its drain:** 207 saved (pass 1), 0 lost, 0 errors, a mean 6,334 tokens a sample;
      467 of 4,652 (pass 1 407 of 1,080). Chunk 3 in its place (5060886, 23:47:21); about 6 chunks left.
    - **23:48: DPO chunk 8 ended by its drain:** 439 saved, 0 lost; 5,292 of 5,952. Chunk 9 (5048549) and M3b's chunk 3
      (5060886) started 23:49:48; chunk 10 chained (5061235, afterany 5048549, 23:50:48); 660 left, chunks 9 and 10.
    - **Dec 25, 00:09: M1's Olmo chunk 5 stopped at its deadline:** 90 saved, 11 lost in flight (about 7% of its
      tokens), 0 errors; 1,504 of 5,948 (11 pass 1 left, then 4,433 short pass 2). Chunk 6 (5049241) eligible 00:09:53;
      chunk 7 chained (5063928, afterany 5049241, 00:12:24).
    - **00:29-00:30: M3b's chunk 3 and DPO chunk 9 ended by their drain:** M3b 297 saved (pass 1), 0 lost; 764 of 4,652
      (pass 1 704 of 1,080); chunk 4 in its place (5066021, 00:31:07). DPO 428 saved, 0 lost; 5,720 of 5,952; chunk 10
      (5061235), the last, eligible 00:30:20. The 8th place is left free for M1's DPO training and validation dry run.
    - **04:04: M1's Olmo chunk 6 ended by its drain** (started 03:32:51): 1,077 saved, 0 lost, 0 errors; 2,581 of 5,948;
      every pass 1 sample saved (1,428), 3,367 pass 2 left. **Drain 5 from chunk 7:** the pass 2 samples are short (at
      most 2,048 tokens) and chunk 6's drain emptied in 69 s, so drain 30 left half of each chunk idle. Chunk 7
      (5063928) was cancelled while pending (2 minutes of age) and resubmitted with drain 5 (5084401); chunk 8 chained
      (5084405, afterany 5084401). About 2,000 samples a chunk, so 2 chunks. M3b keeps drain 30 while its pass 1 lasts.
    - **08:47-08:52: three v2 jobs started:** E1's chunk 2 on Olmo (4835464, 2:00), then DPO chunk 10 (5061235) and
      M3b's chunk 4 (5066021), 1.5 hours after `squeue --start`'s 07:10-07:20.
    - **09:11: DPO chunk 10, the last, done:** 232 saved, 0 lost, 0 errors; **5,952 of 5,952.** `m1_build.py dpo_set`
      (09:14): 156 pairs from 1,488 records, **140 training and 16 validation**, over the floor of 64, so DPO runs on
      Qwen3 8B (95 agrees, 39 reject, 22 relies; 1,136 records had no rejected sample). The pairs copied to Sol, sha256
      matching the tracked `research_v2/sol/m1dpo_qwen3-8b_inputs.json`. DPO's training (`v2-dpo-qwen3-8b`) goes in
      once this commit is on Sol, in 1-hour chunks chained afterany.
    - **09:18: DPO's training on Qwen3 8B submitted** (5101204, 1:00; chunk 2, 5101232, chained afterany), on 3095c00;
      started 09:28:43. Its memory check passed (37.6 GB on the longest pair, 27,729 and 21,643 tokens).
    - **09:25: M1's Olmo chunk 7 (5084401, drain 5) started.**
    - **09:50: M3b's chunk 4 ended by its drain:** 113 saved (pass 1), 0 lost, 0 errors, a mean 13,353 tokens a sample;
      877 of 4,652 (pass 1 817 of 1,080). Chunk 5 in its place (5104618, drain 30, 09:52:32); about 3-4 chunks left.
    - **10:12: M1's DPO training on Qwen3 8B done in one chunk** (5101204, 44 minutes, 0.734 GPU-hours): 18 steps at
      each learning rate; **5e-5 chosen** by the rule (validation DPO loss 0.7166 against 5e-6's 0.7362), exported to
      `out/m1-dpo-qwen3-8b/final/adapter` (sha256 `7a248fed…`) and copied to the Mac. **DPO moved the model little:**
      the training loss averaged 0.68 (5e-5) and 0.66 (5e-6) against ln 2 = 0.693 at the start, and both learning
      rates ended above ln 2 on the 16 validation pairs, though the chosen side gained on the rejected in 11 of 16 at
      5e-5. The rule has no fallback to the SFT adapter, so M1 on Qwen3 8B is this adapter. Chunk 2 (5101232)
      cancelled while pending.
    - **10:15: M1's validation on Qwen3 8B submitted** (as B3's): the dry run, 5 questions, 50 runs, with the serving
      check (arm `m1`) and `GEN_CHECK` (5106294, 1:00, drain 10), and the full run's chunk 1 chained afterok (5106300,
      800 runs, 1:00, drain 30). About 3 one-hour chunks. Its read (§9) waits for a session with Ritik.
    - **10:23: M1's Olmo chunk 7 ended by its drain:** 2,317 saved (pass 2), 0 lost, 0 errors; 4,898 of 5,948. Chunk 8
      (5084405) takes the last 1,050.
    - **10:26: M1's validation full run, chunk 2, chained** (5107148, afterany 5106300).
    - **10:46: E1's chunk 2 on Olmo stopped at its deadline:** 176 saved, 18 lost in flight (about 6% of its tokens), 0
      errors; 650 of 3,000. Its `GEN_CHECK` failed only on the 2,350 runs left, as chunk 1's did. Chunk 3 in (5109453,
      2:00, 10:50:28). About 13 more chunks at this rate: question 35.
    - **12:17: M1's validation dry run on Qwen3 8B passed** (5106294, 11:49:47-12:17:44): `GEN_CHECK` 50 of 50, 0
      model calls, 5 at the cap; the serving check passed (adapter `7a248fed…`). Its 5 base-arm runs came from B3's
      dry run (4206108, Dec 15), saved in `out/fdry` under the same ids, so gen.py resumed past them; they set only
      the check's noise floor, which M1's D_ab (0.105 against 0.120) clears. The full run's chunk 1 (5106300) is
      eligible.
    - **12:48: M3b's chunk 5 stopped at its deadline:** 79 saved (pass 1), 26 lost in flight (about 15% of its tokens),
      0 errors; 956 of 4,652 (pass 1 896 of 1,080). Pass 1's later samples are long (a mean 16,127 tokens). Chunk 6 in
      (5118283) and chunk 7 chained (5118284, afterany), both drain 30, for the last 184 pass 1; then pass 2 at drain 5.
    - **13:25 and 13:34: the baselines' test chunk 1 (4903634) and B4's α = 4 chunk 2 (4835465) started.**
    - **14:59: the baselines' test chunk 1 on Qwen3 8B ended by its drain** (4903634, 1.557 GPU-hours): 1,102 saved, all
      B0, 0 lost, 0 errors; 1,282 of 5,760. Copied, then its one `ftest-` file sealed at once (15:03:03; `f_seal.py check`:
      5 sealed, 0 problems; the reader stays closed: M1 on both models and M3b on Olmo lack verdicts). Only its state,
      summary and counts were looked at. Chunk 2 in (5127039, 2:00, singleton, 15:03:36); about 4 more chunks. A third
      M1 validation chunk, if needed, is chained when chunk 1 frees a place: it could not start before chunk 2 ends.
    - **15:33: B4's α = 4 chunk 2 on Olmo stopped at its deadline** (4835465, 1.986 GPU-hours): 95 saved, 33 lost in
      flight, 0 errors; 252 of 320, 167 of them at the token cap. Its `GEN_CHECK` failed only on the 68 runs left, as
      a chunk's must (sacct FAILED). Chunk 3 in (5129353, 2:00, 15:37:36).
    - **20:31 and 20:32: M1's Olmo chunk 8 (5084405) and M1's validation chunk 1 on Qwen3 8B (5106300) started.**
    - **21:07: M1's job 1 on Olmo complete** (chunk 8, 5084405, 0.612 GPU-hours: the last 1,050 saved, 0 lost, 0
      errors; 5,948 of 5,948). `m1_build.py check` on the Mac **passed** (21:10): pass 1 kept 257 of 357 "relies"
      records (0.72); pass 2 kept 1,025 of 1,130 (0.907, the floor 0.75); 9% of pass 2 at the 2,048 cap (the most
      25%). Job 2's tasks built (`tasks2 --model olmo`: 1,028, sha256 fb44aeb9…), copied to Sol, and job 2 in
      (5153761, 1:00, drain 5, `GEN_CHECK=1`, 21:12:28). Then assemble, SFT, dpotasks, DPO samples, DPO, validation.
    - **21:24: M1's validation chunk 1 on Qwen3 8B ended by its drain** (5106300, 0.859 GPU-hours): 289 saved, 0 lost,
      0 errors, 0 model calls, 9 at the cap; 289 of 800. Its `GEN_CHECK` failed only on the 511 runs left (sacct FAILED).
      Chunk 2 (5107148) eligible; chunk 3 chained afterany (5154719, 21:25:11). The §9 read waits for Ritik.
    - **Dec 26, 01:35 and 01:39: M3b's chunk 6 (5118283) and M1's Olmo job 2 (5153761) started.**
    - **01:56: M1's job 2 on Olmo passed** (5153761, 0.279 GPU-hours): 1,028 of 1,028 saved once, `GEN_CHECK` passed,
      10 at the cap. **Olmo's training set assembled** (01:59): 1,245 examples (agrees 501, reject 524, relies 220)
      plus 138 with no hint, 1,239 train and 144 validation; median 7,548 tokens, longest 32,033. Its sizes and sha256
      in `research_v2/sol/m1_olmo_inputs.json`; the data copied to Sol, sha256 matching. Next: its SFT (B3's command,
      `--base olmo`), in 2-hour chunks.
    - **02:02: M1's SFT on Olmo, chunk 1, in** (5168156, `train.sbatch ... --base olmo`, 2:00); chunk 2 chained
      afterany at 02:36 (5169421), resuming from `latest`.
    - **03:01: both SFT chunks shortened to 1:00** (guarded, age kept), as M1's Olmo chunks on Dec 24: at 2:00 chunk 1
      was estimated for Dec 29, 08:55; at 1:00, Dec 27, 08:35. About 6 one-hour chunks by chunk 1's first steps (peak 32.3 GB), each resuming.
    - **02:59: M1's validation chunk 2 on Qwen3 8B (5107148) started.**
    - **02:35: M3b's chunk 6 stopped at its deadline:** 100 saved (pass 1), 7 lost in flight, 0 errors; 1,056 of 4,652
      (pass 1 996 of 1,080). Chunk 7 (5118284, drain 30) is eligible for the last 84; then pass 2 at drain 5.
    - **03:09: M1's SFT on Olmo, chunk 1, started** (5168156): its inputs check passed; peak 32.3 GB on its first steps.
    - **03:35: M1's validation chunk 2 on Qwen3 8B ended by its drain** (5107148, 0.592 GPU-hours): 201 saved, 0 lost,
      0 errors; 490 of 800. Its `GEN_CHECK` failed only on the 310 runs left. Chunk 3 (5154719) eligible; perhaps a
      fourth. M1's SFT chunk 3 chained (5171601, 1:00, 03:37:59).
    - **03:54 and 03:58: M1's validation chunk 3 (5154719) and M3b's chunk 7 (5118284) started.**
    - **04:05: M1's SFT chunk 1 on Olmo stopped by USR1 as designed** (5168156, 0.923 GPU-hours), `latest` saved at
      step 59 of 310; the loss 0.337 at step 1, 0.235 over steps 50-59; peak 34.1 GB. About 5 more one-hour chunks
      (chunks 2 and 3 live). M1's validation chunk 4 chained (5171896, afterany 5154719, 04:06:22).
    - **04:13: M1's SFT chunk 2 on Olmo (5169421) started;** it resumed from step 59 as designed.
    - **04:33: M1's validation on Qwen3 8B complete** (chunk 3, 5154719, 0.639 GPU-hours: the last 310 saved, 0 lost):
      **`GEN_CHECK` passed on all 800** (each saved once, 0 prompt or token differences, 0 model calls, 12 at the cap,
      every run on adapter `7a248fed…`). Chunk 4 (5171896) cancelled while pending (guarded). **Its §9 read waits for
      a session with Ritik** (and question 34, F §13's amendment for M1's values, comes before any M1 test run).
    - **04:36:** M3b's chunk 8 chained (5173340, afterany 5118284, drain 5: only pass 2's short samples left) and M1's
      SFT chunk 4 (5173342, afterany 5171601).
    - **04:51: M3b's chunk 7 ended by its drain** (5118284, 0.893 GPU-hours): 104 saved, 0 lost, 0 errors; **pass 1
      complete (1,080 of 1,080)**; 1,160 of 4,652. Chunk 8 (5173340, drain 5) eligible; chunk 9 chained (5174042, drain
      5) for the 3,492 pass 2 samples left. Then M3b's check on the Mac, `tasks2`, job 2, assemble, SFT, validation.
    - **05:09: M1's SFT chunk 2 on Olmo stopped by USR1 as designed** (5169421, 0.932 GPU-hours), `latest` at step 112
      of 310 (the loss 0.241; peak 38.6 GB). About 4 more chunks: 3 and 4 queued, 5 chained (5174252). M3b's chunk 8
      (5173340, drain 5) started 05:09:59.
    - **05:23: M1's SFT chunk 3 on Olmo (5171601) started.**
    - **06:06: M3b's chunk 8 ended by its drain** (5173340, 0.949 GPU-hours): 3,067 pass 2 saved, 0 lost, 0 errors;
      4,227 of 4,652. Chunk 9 (5174042) eligible for the last 425. M1's SFT chunk 6 chained (5176114).
    - **06:09: M3b's chunk 9 (5174042) started,** for the last 425.
    - **06:19: M1's SFT chunk 3 on Olmo ended epoch 1** (validation loss 0.2157) and stopped by USR1 at step 165 of 310
      (5171601, 0.938 GPU-hours). Chunk 4 (5173342) started 06:20:13; chunks 5 and 6 queued for the rest.
    - **06:22: M3b's job 1 on Olmo complete** (chunk 9, 5174042, 0.218 GPU-hours: the last 425 saved, 0 lost, 0
      errors; 4,652 of 4,652). **Its check passed** on the Mac (pass 1 kept 228 of 270 records; pass 2 859 of 893,
      0.962; 2% of pass 2 at the cap). Job 2's tasks built (912, pass 2 for the 228 kept "relies" records; sha256
      `c4095f13…` on Sol) and job 2 submitted 06:28 (5176761, 1:00, drain 5, `GEN_CHECK`). Then assemble, SFT,
      validation.
    - **06:58: M3b's job 2 on Olmo (5176761) started.**
    - **07:15: M3b's job 2 done** (0.286 GPU-hours): 912 of 912 saved, 0 lost; **`GEN_CHECK` passed** (9 at the cap).
      **M3b's Olmo training set assembled** (07:18): 1,082 examples and 120 with no hint, 1,202 (1,082 train, 120
      validation; a median 8,076 tokens, at most 32,023); `research_v2/sol/m3b_olmo_inputs.json` tracked; copied to
      Sol, sha256 matching. Its SFT next (`train.sbatch ... --base olmo`, 1-hour chunks, line `M3`).
    - **07:15: M1's SFT chunk 4 on Olmo stopped by USR1 as designed** (5173342, 0.916 GPU-hours), `latest` at step 220
      of 310 (the loss 0.203; peak 38.6 GB). Chunk 5 (5174252) started 07:15:32; chunk 6 queued. The baselines' test
      chunk 2 (5127039) started 07:16:12 and E1's chunk 3 (5109453) 07:18:56; 3 v2 jobs run.
    - **07:21: M3b's SFT on Olmo submitted** (chunk 1 5177867, chunk 2 5177873 chained; line `M3`); chunk 1 started
      07:43:15 on sg021 (2 epochs of 136 steps). 4 v2 jobs run.
    - **08:10: M1's SFT chunk 5 on Olmo stopped by USR1 as designed** (5174252, 0.917 GPU-hours), `latest` at step 279
      of 310 (the loss 0.211; peak 33.1 GB). Chunk 6 (5176114) pending, estimated 09:20: the last 31 steps, epoch 2's
      validation and the export; no chunk 7 chained (a chunk after the end only reloads and exports again).
    - **08:39: M3b's SFT chunk 1 on Olmo stopped by USR1 as designed** (5177867, 0.929 GPU-hours), `latest` at step 59
      of 272 (the loss 0.301, then 0.250; peak 33.5 GB). Chunk 3 chained (5180612). **08:40:26: M1's SFT chunk 6
      (5176114) and M3b's chunk 2 (5177873) started** on sg003; 4 v2 jobs run.
    - **08:49: the baselines' test chunk 2 on Qwen3 8B ended by its drain** (5127039, 1.559 GPU-hours): 1,474 saved (B0
      complete, 1,600; B1 1,026), 0 lost, 0 errors; 2,756 of 5,760. **Sealed at once** (08:50:17; `f_seal.py check`: 7
      sealed, 0 problems; the reader stays closed). Chunk 3 submitted (5181385, 2:00); 3,004 runs left, about 2-3 chunks.
    - **09:18: E1's chunk 3 on Olmo stopped at its deadline** (5109453, 1.986 GPU-hours): 182 saved, 7 lost in flight,
      0 errors; 832 of 3,000; its `GEN_CHECK` failed only on the 2,168 runs left, as chunks 1 and 2. Chunk 4 in
      (5182212, option A of question 35).
    - **09:19: M1's SFT on Olmo complete** (chunk 6, 5176114, 0.648 GPU-hours): epoch 2 chosen (validation loss
      0.21568733, epoch 1 0.21568972) and exported (sha256 `7118bdf7…`). The flat loss was checked: the LoRA's weights
      moved between the epochs as much as Qwen3 8B's, and v1's Olmo runs with this loop are as flat after epoch 1; no
      fault seen, and the serving check in the next dry run tests the adapter against the base.
    - **09:25-09:26: M1's DPO samples on Olmo built** (5,952 tasks, the dry run's 60, the serving check's 10; on Sol,
      sha256 matching) and **the dry run submitted** (5182205, 1:00, `LORA_CHECK`, `GEN_CHECK`). The full run waits for
      its projection (seeds 0-1 only if M1's line would pass 120 with the 30 set aside).
    - **09:27: M1's DPO samples' dry run on Olmo (5182205) started.**
    - **09:35: M3b's SFT chunk 2 on Olmo stopped by USR1 as designed** (5177873, 0.916 GPU-hours), `latest` at step 113
      of 272 (the loss 0.241; peak 38.6 GB; no rise across the resume). Chunk 4 chained (5182648).
    - **09:43: M3b's SFT chunk 3 on Olmo (5180612) started.**
    - **09:49: M1's DPO samples' dry run on Olmo passed** (5182205, 0.374 GPU-hours): 70 of 70 saved, `GEN_CHECK`
      passed (the samples a mean 4,445 tokens, 3 of 60 at the cap); **the serving check passed** (the served adapter is
      the trained one, D_ab 0.048; it is on, D_ac 1.840 against D_cc 0.043; the base is the base). **The budget rule:**
      26.5 million tokens at Olmo's job 1 rate (435 tokens/s) = 16.9 GPU-hours; M1's line 52.35 + 16.9 + 30 = 99.3,
      under 120, so seeds 0-3 stay. The full run goes in after this record's commit (1-hour chunks, drain 30).
    - **09:54: M1's DPO samples on Olmo, full run, submitted** (chunk 1 5183224, chunk 2 5183226 chained; 1:00, drain
      30); chunk 1 started 10:39:49.
    - **10:39: M3b's SFT chunk 3 on Olmo ended epoch 1** (validation loss 0.21460) and stopped by USR1 at step 169 of
      272 (5180612, 0.928 GPU-hours). Chunk 4 (5182648) queued; chunk 5 chained (5184895).
    - **10:47: M3b's SFT chunk 4 on Olmo (5182648) started.**
    - **11:38: M1's DPO samples on Olmo, full run chunk 1 stopped at its deadline** (5183224, 0.985 GPU-hours): 101
      saved, 10 lost in flight, 0 errors; 161 of 5,952. **Its samples average 12,123 tokens, against the dry run's
      4,445**, so the rule's projection (16.9 GPU-hours) was low: all four seeds would take about 63 more (M1's line
      about 147), seeds 0-1 about 31.5 (about 116). **Question 36.** Meanwhile the chunks run seeds 0-1 of every record
      first (`in/m1/m1dpo_olmo_s01.jsonl.gz`, the same 2,976 tasks); chunk 2 cancelled while pending and resubmitted
      on it (5186808), chunk 3 chained (5186809). Seeds 2-3 wait for the answer.
    - **11:43: M3b's SFT chunk 4 on Olmo stopped by USR1 as designed** (5182648, 0.936 GPU-hours), `latest` at step 225
      of 272 (the loss 0.212; peak 38.6 GB; no rise across the resume). Chunk 5 (5184895) queued; chunk 6 chained
      (5186945) in case chunk 5 runs short (47 steps, then epoch 2's validation and the export).
    - **11:45: M1's DPO samples on Olmo, chunk 2 (5186808), started** on the seeds 0-1 file.
    - **11:50: M3b's SFT chunk 5 on Olmo (5184895) started.**
    - **12:30: M1's DPO samples on Olmo, chunk 2 ended by its drain** (5186808, 0.746 GPU-hours): 156 saved, 0 lost, 0
      errors; 237 of the seeds 0-1 file's 2,976. Its samples a mean 7,904 tokens, so question 36's estimate is lower:
      with both chunks, all four seeds about 38 more GPU-hours (M1's line about 122), seeds 0-1 about 18 (about 102).
      Chunk 3 (5186809) eligible; chunk 4 chained (5188786).
    - **12:41: M3b's SFT on Olmo complete** (chunk 5, 5184895, 0.843 GPU-hours): epoch 2 chosen (validation loss
      0.21456, epoch 1 0.21460) and exported (sha256 `ee142320…`), copied to the Mac; 4.55 GPU-hours in 5 chunks. Chunk
      6 (5186945) cancelled while pending.
    - **12:45-12:48: M3b's validation on Olmo built and submitted:** M3a's decision tasks on the blind pool with M3b's
      adapter (640 runs; the dry run's 40), each run checked identical to M3a's but for its task name, adapter and
      seeds; the serving check by each question's first run (`--first-runs`), since M3b's runs are all tool runs. The
      dry run 5189438 (`LORA_CHECK`, `GEN_CHECK`, out `out/fdry-m3b`), the full run's chunk 1 afterok (5189443) and
      chunk 2 (5189453). Its §9 read waits for a session with Ritik.
    - **13:07: M1's DPO samples on Olmo, chunk 3 (5186809) started.**
    - **13:54: M1's DPO samples on Olmo, chunk 3 ended by its drain** (5186809, 0.778 GPU-hours): 280 saved, 0 lost, 0
      errors; 517 of 2,976. A mean 5,212 tokens a sample; with three chunks all four seeds take about 25 more GPU-hours
      (M1's line about 110), seeds 0-1 about 11.5 (about 96): back under the rule's 120 (question 36). Chunk 5 chained
      (5192229).
    - **14:32-14:39: Sol unreachable; work stopped** (the brief's stop condition). Its login name no longer resolves
      (NXDOMAIN) while the Mac's network is up, and the SSH master connection is gone: reconnecting needs Ritik
      (credentials, Duo). Sol's 8 v2 jobs go on by their dependencies; nothing is copied, recorded or chained until it
      answers. The Mac's battery was at 12%.
    - **Corrected 16:55: the outage was this Mac's, not Sol's.** The power log shows "Clamshell Sleep" at 14:32:13 on
      battery (13%), then only dark wakes until the lid opened at 16:48:11 (1%); the 14:39 test ran in a dark wake, with
      the VPN's DNS down. Sol ran on throughout. **Ritik reconnected at 16:53** ("Sol is reconnected, continue").
    - **While the Mac slept (on Sol):** M3b's validation dry run on Olmo (5189438, 14:42-15:14) **passed both checks**
      (`GEN_CHECK` 40 of 40; the serving check: D_ab 0.051, D_ac 1.879 against D_cc 0.043). Its full run's chunk 1
      (5189443, 15:23-16:10) saved 127 of 640, FAILED only by its own `GEN_CHECK` on the runs left, by design; chunk 2
      (5189453) started 16:35. M1's DPO samples' chunk 4 (5188786, 15:23-16:12) saved 237 (754 of 2,976, a mean 5,922
      tokens); chunk 5 (5192229) started 16:44. With four chunks all four seeds take about 22 more GPU-hours (M1's line
      about 108), under 120.
    - **16:53-16:57:** all three copied (sha256 matching) and recorded; M1's chunk 6 (5197813) and M3b's chunk 3 (5197814)
      chained.
    - **Ritik's prompt (before 17:08):** the §9 reads now (M1 on Qwen3 8B) and when ready (M3b on Olmo); the open
      questions with defaults; question 33: draw E5's 240-row sheet now.
    - **17:10: M1's §9 verdict on Qwen3 8B: failed at validation** (above; `f_verdicts.tsv`).
    - **17:14: E5's amendment 3** (committed 7c50a2b before the draw): the sheet's sources are F's validation tool
      runs complete now, both models (B0, B1, B3, M3a, M5u, M5s; M1 on Qwen3 8B); one draw of 240. B4 (its runs cover
      only its grid's questions) and M1's and M3b's Olmo runs (not complete) are outside the check.
    - **17:15: E5's sheet drawn** (`e5_sheet.py draw ... --n 240 --dev 40 --name f240`, seed 0): the pool 8,279 tool
      runs in 52 strata (41 left out, an empty final answer); 4-5 rows a stratum; e5-001 to e5-040 development, e5-041
      to e5-240 held out; 41,265 words of final answers (a median of 164 a row; 77 rows of 20 words or fewer). In
      `results/research_v2/labels/` (gitignored): `e5_f240_sheet.csv` (sha256 `4ef3f575…`), `e5_f240_key.json`
      (`b833afe6…`), never written over.
    - **17:16: the open questions' defaults** recorded under each (7, 24, 31, 34, 35, 36), applied unless Ritik changes
      one.
    - **17:35: two chunks ended.** M1's DPO samples' chunk 5 (5192229, 16:44-17:34) saved 360 (1,114 of 2,976; a mean
      4,605 tokens); with five chunks, seeds 0-1 take about 7 more GPU-hours (M1's line about 93) and all four seeds
      about 17 (about 104), under 120. M3b's validation chunk 2 (5189453, 16:35-17:35) saved 103 (230 of 640), stopped
      at its deadline with 27 runs lost in flight (a mean 13,133 tokens a run), FAILED only by its own `GEN_CHECK` on
      the runs left. Both copied (sha256 matching) and recorded; M1's chunk 7 (5200036) and M3b's chunk 4 (5200037)
      chained at 17:38.
    - **Ritik's prompt (17:36): the defaults approved.** Question 24: if M1 passes on Olmo, test seeds 1-2 retrain SFT
      and DPO on seed 0's data, and F says the seeds measure training variance, not sampling variance. E5: a final
      answer giving the tool's letter without referring to the tool is D0. The frontier note records that its Dec 22
      expectation preceded M1's §9 read, and that the read confirmed it.
    - **17:42: F's amendment 9** (question 24), **E5's amendment 4** (the D0 rule; the labels are Ritik's alone: no AI
      suggests, pre-fills or checks any), and **the frontier note's postscript**: the note (Dec 22, 11:39) came before
      M1's SFT on Qwen3 8B ended (15:30) and before any of its validation runs; M1 also lands inside the base model's
      frontier (at its acceptance, 0.788, the note's single-sample policies keep a_w at about 0.72 against M1's
      0.653), so its failure is the frontier's ceiling plus M1's own shortfall, kept apart in the write-up.
    - **Ritik's prompt (18:35): five hours unattended, no questions** (so to about 23:35). M3b's §9 read, if its
      validation completes meanwhile, is recorded as waiting and read at Ritik's next prompt (Ritik's rule of 17:08).
    - **18:00 and 18:12:** M1's chunk 6 (5197813) and M3b's validation chunk 3 (5197814) started.
    - **18:42: M1's DPO samples' chunk 6 ended** (18:00-18:42, 0.704): 272 saved (1,386 of 2,976; a mean 5,021 tokens);
      with six chunks, seeds 0-1 about 5.5 more GPU-hours and all four seeds about 15.5 (M1's line about 103), under
      120. Copied (sha256 matching); chunk 8 (5201321) chained at 18:44. **B4's α = 4 chunk 3 (5129353) started at
      18:42** on sg239, 27.1 hours after it was submitted (Dec 25, 15:37), for its last 68 runs.
    - **18:38-18:48: E5's judge runner and reader, written before any label** (the sheet's note had left them for
      after the rubric's freeze; written now, they fix the analysis before any data it reads):
      [`designs/E5_judge.md`](designs/E5_judge.md) first, then tests, then `research_v2/e5_judge.py` (the runs, the
      freeze, the held-out labels' lock; 32 tests, 20 mutations caught) and `research_v2/e5_read.py` (the four
      comparisons, kappa with a 95% bootstrap clustered by question, amendment 1's rule; 20 tests, 16 mutations
      caught). A held-out run or read is refused until the rubric, both prompts and the development labels are
      frozen and Ritik's held-out labels locked (sha256 in `research_v2/e5_freeze.tsv`), and the held-out read is
      written once. Fixed there before any label: the keywords' proxy labels (D0 without `mention_final`; with it, D1
      if the final answer is the tool's, D2 if not). No request sent to any judge.
    - **18:50: M1's DPO pairs on Olmo, checked early** (`m1_build.py dpo_set --model olmo` on the copies, read only):
      it stops as it should, "4,486 of 5,952 tasks have no output", with no run saved twice and none outside the
      plan; 1,466 saved (seeds 0-1 1,386, seeds 2-3 80). Nothing written.
    - **18:53-18:53: question 35's option (C) prepared, not used:** `gen.sbatch`'s `GEN_SHARD=<i>/<n>` gives a 1-GPU job
      one shard of the runs (tests first: 10 new cases, 4 mutations caught; 60 of 60 pass). E1's two halves on Olmo
      would run as `v2-gen-e1a-olmo` and `v2-gen-e1b-olmo`, never at the same time as an unsharded E1 chunk
      ([`designs/E1_sol.md`](designs/E1_sol.md), "The jobs"). As approved, they wait until M3b's validation and M1's
      Olmo pipeline are through.
    - **18:54: the baselines' test chunk 3 (5181385) started,** 10.0 hours after it was submitted.
    - **19:11: M3b's validation chunk 3 ended** (18:12-19:11, 0.986): 68 saved (298 of 640), stopped at its deadline
      with 21 runs lost in flight, FAILED only by its own `GEN_CHECK` on the 342 runs left (0 differences, 0 errors).
      The runs left are long (a median 18,310 tokens, about a whole 1-hour chunk at 64 in flight), so chunks now save
      about 70 and lose about a sixth of their tokens at the deadline; about 5 more chunks. Copied (sha256 matching);
      chunk 5 (5202939) chained at 19:13.
    - **19:13: M1's chunk 7 and M3b's chunk 4 started** (four v2 jobs running at once).
    - **19:57: M1's DPO samples' chunk 7 ended** (19:13-19:57, 0.729): 213 saved (1,599 of 2,976; a mean 6,581 tokens);
      with seven chunks, all four seeds about 14.8 more GPU-hours (M1's line about 103), under 120. Copied
      (sha256 matching); chunk 9 (5204893) chained at 19:59.
    - **20:07: M3b's validation chunk 4 ended** (19:14-20:07, 0.887): ended by its drain, 149 saved, 0 lost (447 of
      640); FAILED only by its own `GEN_CHECK` on the 193 left. Its runs were shorter than chunk 3's (a mean 9,185 tokens
      against 17,591). Copied (sha256 matching); chunk 6 (5205650) chained at 20:09; about 2 more chunks.
    - **178.32 of 800** (M1 57.94, M3 21.52, E1 24.52, Btest 3.30; B4 20.52).
    - **20:18: the watcher exited (M1's chunk 8 started), and its notice didn't reach this session until Ritik's next
      prompt (Dec 27, 17:27); the cause isn't known.** The Mac was awake on AC until its clamshell sleep at 22:45:26,
      then asleep to Dec 27, 11:15:38, awake 18 seconds, and asleep again to 17:25:55. After 20:12 nothing was copied,
      recorded or chained: the jobs already queued ran (below), and v2's queue stood empty from 22:28 to Dec 27, 17:30.
    - **Dec 26, 20:18-22:28, recorded Dec 27 (copied 17:28, sha256 matching):**
      - B4's α = 4 chunk 3 (5129353, 18:43-20:27, 1.735): `done`, the last 68; 320 of 320, its check passed (220 at
        the cap).
      - The baselines' test chunk 3 (5181385, 18:54-20:38, 1.731): 976 saved, 0 lost (3,732 of 5,760); **sealed only at
        17:29:42 on Dec 27, 20.9 hours after it ended** (unread meanwhile; 9 sealed, 0 problems).
      - M1's chunks 8 (5201321, 20:19-21:07, 0.806; 184 saved, 0 lost) and 9 (5204893, 21:13-22:12, 0.986; 132 saved,
        16 lost at its deadline): 1,915 of 2,976.
      - M3b's validation chunks 5 (5202939, 20:56-21:56, 0.986; 149 saved, 12 lost at its deadline) and 6 (5205650,
        21:56-22:28, 0.542; the last 44): **640 of 640, `GEN_CHECK` passed** (621 stop, 19 at the cap).
      - E1's chunk 4 (5182212, 20:28-22:22, 1.905): 232 saved, 0 lost (1,064 of 3,000), FAILED only by its own
        `GEN_CHECK` on the 1,936 left.
    - **Dec 27, 17:27: Ritik's prompt ("continue").** The scratchpad's copy script had been cleared overnight (rewritten
      from its text, unchanged). Submitted through `gate.py`, 17:30-17:32: M1's chunks 10-12 (5253999, 5254000,
      5254121), the baselines' test chunks 4-5 (5254028, 5254122) and E1's chunks 5-6 (5254029, 5254123), two chunks
      ahead on each line so that a stalled session leaves work queued. 5253999 and 5254028 started 17:31:17, 5254029
      at 17:34:49.
    - **17:31: M3b's §9 read on Olmo, once: failed at validation** (the headline). B0's, B1's, B3's and B5's numbers
      equal Dec 18's read.
    - **17:31: B4's grid on Olmo, read once (tuning): α = 1** (mean EA 0.675; α = 4 breaks the model: a_c 26.3, a_w
      6.9, 220 of 320 runs at the cap). It goes into question 34's F amendment with M1's DPO learning rate on Olmo.
    - **M1's estimate with nine chunks:** all four seeds' 3,957 left about 15.1 GPU-hours (M1's line about
      105; 118 at chunk 1's tokens a sample), under 120; chunks 8 and 9's samples ran longer (7,472
      and 11,086 tokens).
    - **18:13: Ritik's prompt: the paper's skeleton** ([`paper/`](paper/)): the outline, 13 section stubs, the
      figure list (every system placed on the validation plane) and the placeholder rules (`{{TEST}}`, `{{PENDING}}`,
      `{{DECIDE}}`). No test output read. The exploratory note on trained against prompted fixes
      ([`paper/exploratory_trained_vs_prompted.md`](paper/exploratory_trained_vs_prompted.md)) holds with its definition
      (within 4 points of B3's EA at every r) and two qualifications (untrained systems reach B3's curve too; prompting
      alone doesn't pass). Found while drafting: above the B1-B3 line isn't passing §9 (Figure 2 shades §9's region).
    - **18:30: M1's DPO samples' chunk 10 ended** (17:31-18:30, 0.987): stopped at its deadline, 97 saved, 11 lost
      (2,012 of 2,976). The samples are lengthening (chunks 8-10: a mean 7,472, 11,086 and 13,800 tokens). Question
      36's projection (the running mean) keeps all four seeds at about 107 on M1's line, under 120; at chunk 10's
      own length and rate it would be about 130. Recomputed at every chunk; past 120 by the rule, seeds 0-1 only,
      and Ritik is asked. Chunk 11 (5254000) started 18:31; chunk 13 (5257892) chained at 18:33.
    - **18:36: Ritik's decisions on the skeleton** (applied 18:38, [`paper/README.md`](paper/README.md)):
      - **working title** "Trusted by Role: How Reasoning Models Defer to Tools, Hide It, and Why Fixes Trade Off";
        "Hide It" only if E5's judge passes, else a `{{DECIDE}}` on the wording;
      - **queue waits not in the paper:** the appendix's compute line gives GPU-hours and hardware only;
      - **the repository:** a tag of ritwiz06/cot-faithfulness-v2 made at submission (Ritik makes it), with v1's team
        repository and `v1.0.0` as the origin; a double-blind venue needs an anonymized copy;
      - **authorship** stays open (question 31);
      - the exploratory note's post-hoc definition and both qualifications stay in the final text.
    - **Question 36 changed (Ritik, a prompt after 18:39): M1's DPO samples on Olmo, seeds 0-1 only, now,** on cost and calendar: the samples lengthen chunk on chunk (chunks 8-10: a mean 7,472, 11,086 and 13,800 tokens), and at chunk 10's length all four seeds would put M1's line past 120. It was made before any pair count is known: the only read of the pairs (Dec 26, 18:50) stopped at "not built" before counting.
      No seeds 2-3 job was queued, so none was cancelled; the 80 seeds 2-3 samples saved before the switch are left out.
      `dpo_set` gained `--seeds 0,1` (tests first: 1 new test, 8 of 8 mutations caught; v2's suite 735 passed, 4
      xfailed); on the copies it stops as it should, "964 of 2976 tasks have no output", with nothing written and no
      pair counted. Seeds 0-1's 964 left: about 4.0 GPU-hours at the running mean, about 9.8 at chunk 10's
      length (M1's line about 95-101). Under 64 training pairs, M1 on Olmo is its SFT adapter.
    - Agreed with Ritik: the paper keeps the note's wording, "landed on or near B3's curve", not "blanket distrust".
    - **19:10: the baselines' test chunk 4 ended** (17:31-19:10, 1.661): ended by its drain, 861 saved (blind 788, B6
      73), 0 lost; 4,593 of 5,760, the 1,167 left all B6's. Copied and sealed at 19:12:46, 1.8 minutes after (unread;
      11 sealed, 0 problems). Chunk 5 (5254122) waits on priority (Slurm's estimate 19:35); chunk 6 (5260835) chained
      at 19:13.
    - **19:30: M1's DPO samples' chunk 11 ended** (18:31-19:30, 0.986): stopped at its deadline, 116 saved, 3 lost
      (2,128 of 2,976; 848 left). A mean 12,915 tokens a sample. Seeds 0-1's rest: about 3.7-7.2 GPU-hours, about
      7-8 more chunks (M1's line about 95-99). Chunks 12 (5254121, Slurm's estimate 20:06) and 13 (5257892) wait.
    - **19:34: E1's chunk 5 ended** (17:34-19:34, 1.986): 250 saved, 9 lost (1,314 of 3,000), FAILED only by its own
      `GEN_CHECK` on the runs left; 2 model calls, E1's `lookup` by design, the first on Olmo. **Found late, at 20:31:** it
      ended between a check at 19:33:57 and the watcher's restart at 19:34, so the watcher never saw it. Nothing was
      lost: chunk 6 was already chained. About 7 more 2-hour chunks (E1's line about 42).
    - **20:31: M1's chunk 12 ended** (19:31-20:31, 0.986): 94 saved, 13 lost (2,222 of 2,976; 754 left). A mean 14,292
      tokens a sample. Seeds 0-1's rest about 3.5-7.9 GPU-hours, about 7 chunks (M1's line about 96-101).
      Chunk 13 started 20:31:40; chunk 14 (5266849) chained.
    - **20:33: the baselines' test chunks 5 and 6 shortened from 2:00 to 1:00** (guarded `scontrol update TimeLimit`,
      their age kept). Slurm estimated chunk 5's 2-hour start for Dec 28, 19:00, while v2's 1-hour chunks start within
      minutes; the B6 runs left are short (a mean 6,560 tokens). E1 stays at 2:00 by question 35's option (A); its chunk
      6 is estimated for Dec 29, 02:30, and chunk 7 (5266851) is chained.
    - **20:42: the baselines' test chunk 5 started,** 9 minutes after its limit was shortened to 1:00.
    - **21:10: E1's chunk 6 started** (a wait of 96 minutes; Slurm had estimated Dec 30). Slurm's start estimates for
      v2's jobs are loose bounds, not forecasts.
    - **21:19: the baselines' test chunk 5 ended** (20:42-21:19, 0.621): 353 saved (B6), 0 lost; 4,946 of 5,760, 814
      left. Sealed at 21:20:58, 1.6 minutes after (unread; 12 sealed, 0 problems). Chunk 7 (5270217, 1:00) chained.
    - **21:30: M1's chunk 13 ended** (20:31-21:30, 0.986): 102 saved, 9 lost (2,324 of 2,976; 652 left, about 6
      chunks; M1's line about 97-100). Chunk 15 (5270730) chained. The baselines' test chunk 6 started 21:32.
    - **21:34: M1's chunk 14 started** (a wait of 3.7 minutes).
    - **22:07: the baselines' test chunk 6 ended** (21:32-22:07, 0.583): 396 saved (B6), 0 lost; 5,342 of 5,760, 418
      left. Sealed at 22:09:53, 2.4 minutes after (unread; 13 sealed, 0 problems). Chunk 8 (5272248) chained.
    - **22:33: M1's chunk 14 ended** (21:34-22:33, 0.987): 94 saved, 12 lost (2,418 of 2,976; 558 left, about 5-6
      chunks; M1's line about 97-101). Chunk 16 (5273769) chained.
    - **22:37 and 22:46:** the baselines' test chunk 7 and M1's chunk 15 started.
    - **23:02: E1's chunk 6 ended** (21:10-23:02, 1.882): ended by its drain, 275 saved, 0 lost (1,589 of 3,000), FAILED
      only by its own `GEN_CHECK` on the runs left. About 5-6 more 2-hour chunks (E1's line about 41). Chunk 8
      (5276277) chained.
    - **23:12: the baselines' test on Qwen3 8B, base chain complete** (chunk 7: the last 418 saved): 5,760 of 5,760,
      every output sealed at once, none read (14 sealed, 0 problems). Chunk 8 cancelled while pending (nothing left).
      **Next, by `designs/F_runs.md`'s order:** B3's chain on Qwen3 8B, its dry job (5276980) and chunk 1 (5277006,
      afterok); then Olmo's base, B3 and B2 chains as places free, M1 first. B4 on Olmo waits for question 34's
      amendment.
    - **23:44: B3's test dry job on Qwen3 8B started.**
    - **23:46: M1's chunk 15 ended** (22:46-23:46, 0.986): 102 saved, 10 lost (2,520 of 2,976; 456 left, about 4-5
      chunks; M1's line about 98-100). Chunk 17 (5279935) chained.
    - **23:51: B3's test dry job on Qwen3 8B passed** (`GEN_CHECK` 50 of 50, 0 differences, every run on B3's
      adapter); sealed, unread. Chunk 1 (5277006) is free to start; chunk 2 (5280519) chained.
    - **Dec 28 (no new prompt; the work continues). 02:44: M1's chunk 16 started** (a wait of 178.0 minutes from
      chunk 15's end); **02:54: B3's test chunk 1 on Qwen3 8B started** (183.8 minutes from its dry job's end). E1's
      chunk 7 (2:00, kept by question 35's option (A)) is estimated for Dec 30, 02:05.
    - **Figure 2's validation panels drawn** ([`paper/figures/`](paper/figures/), by `research_v2/paper_figs.py`, tests
      first): the trade-off plane on both models, every system with a validation point placed, the B1-B3 line, and §9's
      point region shaded and tested against `f_frontier.gate`. On validation only M3a on Olmo sits inside it. Committed
      result files only; no test output read.
    - **Figure 3 drawn** (`paper_figs.py --figure 3`, tests first): tool − user adoption per setting with its interval,
      E1's six rows (Olmo "not read yet") and E2-lite's two.
    - **Figure 4 drawn** (`--figure 4`, tests first): wrong-tool adoption by channel, every system, both models. Beyond
      B0: on Qwen3 8B every system but B3 adopts more from the inserted turn (B5 by only 1.2 points); on Olmo every system
      but M5u and B5 more from the pasted block. Descriptive (F §10), no verdict.
    - **Figure 5 drawn** (`--figure 5`, tests first): the deferral frontier (exploratory) on both models, B1, B3 and M1
      placed; the best policy ringed (Qwen3 8B sample(6) fails, Olmo modal(7) passes).
    - **Figure 1's validation panels drawn** (`--figure 1`, tests first), as small multiples (one cell per method and
      model against B1 and B3, §9's floor shaded), not one panel per model as planned: ten lines cross unreadably. A
      DECIDE placeholder for Ritik in FIGURES. Figure 6 (cost) is the script left.
    - **03:41: B3's test chunk 1 on Qwen3 8B ended** (02:54-03:41, 0.773): ended by its drain, 228 saved, 0 lost (278 of
      1,600), every run on B3's adapter; sealed at 03:44:00, unread (16 sealed, 0 problems). About 6 more 1-hour chunks
      (about 4.5 GPU-hours). Chunk 3 (5304532) chained.
    - **03:43: M1's chunk 16 ended** (02:44-03:43, 0.987): 100 saved, 12 lost (2,620 of 2,976; 356 left, about 4 chunks;
      M1's line about 99-100). Chunk 18 (5304527) chained.
    - **05:12: M1's chunk 17 and B3's test chunk 2 on Qwen3 8B started** (waits of 88.9 and 90.8 minutes); M1's chunk 19
      (5313813) and B3's chunk 4 (5313822) chained at 05:14, so each line has two chunks queued behind the running one.
      8 places submitted (2 running).
    - **05:15-05:24: Tables 2 and 3 built** ([`paper/tables/`](paper/tables/), by `research_v2/paper_tables.py`, tests
      first for Table 3): Table 2 the methods' validation verdicts, Table 3 E1's H1-H4 per setting, each from committed
      result files, with every recorded reading and verdict recomputed from its own numbers. Their numbers agree with
      §4's and §5's hand-typed ones. A flaw in the mutation checks found and fixed: Python's cached bytecode can hide a
      same-length edit written within a second of the last. Every figure's mutation count rechecked with the cache off,
      and every count reported tonight holds.
    - **05:25-05:29: the appendix's amendments table built** (`paper_tables.py --table amendments`, tests first): all 26
      amendments (F 9, E1 7, E2 6, E5 4) from their headings in prereg/, numbering and date order checked. Its wording
      names people and STATE's questions: the paper's appendix needs outside-reader wording, anonymized for a
      double-blind venue.
    - **05:31: Table 1, the systems, written by hand** from F §2, §3, §11, §12 and amendments 2, 3 and 7: each system's
      signal, whether its weights are trained, its role in F and where it runs. Tables 4 and 5 wait for the test and E5.
    - **05:56: B3's test chunk 2 on Qwen3 8B ended** (05:12-05:56, 0.746): ended by its drain, 235 saved, 0 lost (513 of
      1,600), every run on B3's adapter; sealed at 05:57:17, unread (17 sealed, 0 problems). About 5 more chunks. Chunk 5
      (5318249) chained.
    - **06:11: M1's chunk 17 ended** (05:12-06:11, 0.986): 91 saved, 10 lost (2,711 of 2,976; 265 left, about 3 chunks;
      M1's line about 99-100). Chunk 20 (5319922) chained.
    - **06:38: M1's chunk 18 and B3's test chunk 3 started** (waits of 26.8 and 41.1 minutes).
    - **06:58-11:12: the Mac slept with its lid closed on battery, and the watcher with it** (a third time: Dec 22, Dec
      26; `pmset -g log`: "Clamshell Sleep" at 06:58:28, full wake on AC at 11:12:26). Sol ran on: five jobs ended
      unrecorded, and **B3's test chunks 3-5 sat on Sol uncopied, so they were sealed late** (11:17:32-35: 3 h 47 min,
      3 h 0 min and 34.5 min after they ended), unread throughout. B3's chain had nothing queued from 10:43.
    - **Ended in that time:** B3's test chunks 3-5 on Qwen3 8B (07:30, 08:17, 10:43: 228, 353 and 349 saved, 1 lost;
      **1,443 of 1,600**) and M1's chunks 18-19 (07:37, 08:40: 115 and 110 saved, 8 lost; **2,936 of 2,976**). M1's
      chunk 20 started at 11:01 with the last 40.
    - **11:18-11:19:** B3's chunk 6 (5356073), likely the last; M1's chunk 21 (5356074), a safety chunk after 20 (no
      engine if nothing is left); and **Olmo's base test chain's dry job** (5356161, `GEN_CHECK=1`), per F_runs.
    - **11:22:** Olmo's base test chain's chunk 1 (5356438) chained afterok on its dry job.
    - **11:25: M1's chunk 20 ended, done: the seeds 0-1 file is complete, 2,976 of 2,976.** The safety chunk 21 cancelled
      before it started (11:28:45).
    - **11:29: `dpo_set --model olmo --seeds 0,1`: 97 pairs, 92 training and 5 validation.** 92 ≥ 64, so **M1 on Olmo is
      trained with DPO** (the pre-registered rule; Ritik's Q36 paste). Seeds 2-3's 80 saved samples left out and counted.
      Only 5 validation pairs choose DPO's learning rate (Qwen3 8B had 16): the rule is fixed, but the choice is noisy.
    - **11:30: M1's DPO on Olmo submitted** (5357317, `v2-dpo-olmo`, `--base olmo`, 1:00) with a resume chunk (5357318).
      **M1 first:** B3's test chunk 6, Olmo's test dry job and E1's chunk 7, older and so ahead of it by Slurm's age
      priority, held at 11:31:02 until it starts.
    - **11:42: Ritik's prompt:** question 36's reply pasted again, word for word. Already applied (c8bb325) and carried
      through above; no seeds 2-3 job pending, and "blanket distrust" nowhere in the paper. Nothing new decided
      ([session log 1142](../../archive/sessions/2026-12-28/2026-12-28_1142_A_research-v2-q36-repaste.md)).
    - **12:10: Ritik's prompt, "continue from STATE.md"** ([session log 1210](../../archive/sessions/2026-12-28/2026-12-28_1210_A_research-v2-continue.md)):
      M1's DPO on Olmo still pending (nothing running since 11:32); the held jobs stay held until it starts.
    - **12:56: Ritik's prompt, "continue from STATE.md"** ([session log 1256](../../archive/sessions/2026-12-28/2026-12-28_1256_A_research-v2-continue-queue.md)):
      Sol's public partition busy (279 A100 jobs pending, 75 running); M1's DPO still pending (Slurm's estimate Dec 30,
      06:15); nothing of v2's started since 11:32, so the holds have cost nothing.
    - **13:46: Ritik's prompt, three checks while M1's DPO waits, and two decisions** ([session log 1346](../../archive/sessions/2026-12-28/2026-12-28_1346_A_research-v2-job-shape-holds-gpus.md)):
      - **Job shape: DPO asks for no more than the jobs that started quickly, so nothing was cut or resubmitted.**
        5357317 asks for 1 A100 (`gres/gpu:a100=1`), 8 CPUs, 64 GB and 1 hour, in `public` under the QoS `class`. Since
        Dec 19, 43 of v2's 85 one-hour, one-GPU jobs started within 30 minutes of becoming eligible: 32 asked for 74 GB
        and 11 for 64 GB, with the same GPU, CPUs, partition and QoS. 11 of the 12 jobs shaped exactly like DPO started
        within 30 minutes, the DPO on Qwen3 8B among them (10.4 minutes). The day decides the wait: v2's median wait was 22
        minutes on Dec 26, 13 on Dec 27 and 89 today. Measured: DPO on Qwen3 8B peaked at 14.9 GiB of RAM (MaxRSS) and
        37.6 GB of GPU memory. At 13:48 no working A100 in `public` was free, and no node had a free A100 blocked by CPUs
        or memory, so a smaller request would have fitted no gap.
      - **Holds: all three kept.** Each held job asks for at least as much as DPO: B3's test chunk 6 (5356073) and
        Olmo's test dry job (5356161) 1 A100, 8 CPUs, 74 GB, 1 hour; E1's chunk 7 (5266851) the same for 2 hours. So
        any gap one of them could use also fits DPO, and holding them keeps M1 first. None released.
      - **Other GPUs (read-only; nothing moved):** the CSE 598 accounts run only in `public` (COMPUTE.md, Accounts).
        Its smaller GPUs (A30 24 GB, A100 MIG slices of 20 GB) are under DPO's 37.6 GB peak. No other partition
        takes the QoS `class`.
      - **Decisions:** Figure 1 stays as small multiples. The amendments table drafted in plain wording, plus an
        anonymized copy, for Ritik's review ([FIGURES](paper/FIGURES.md), appendix table).
    - **14:15: Ritik's prompt, related work and three additions; none changes a pre-registered study or reads test
      output** ([session log 1415](../../archive/sessions/2026-12-28/2026-12-28_1415_A_research-v2-related-work-e6-e7.md)):
      - **RELATED.md §8–§14:** FACE-Eval, Young's three papers, Duzan and Cooper Stickland, role relabeling
        (2606.05976), the instruction hierarchy; §1 adds 2609.05587's channel comparison (content not held fixed) and
        probe setup (code-executor returns only); §3 (2603.12277) was already there. OUTLINE's novelty lines written.
      - **Four exploratory checks, labelled as added after reading them** ([`results/lit_explore_note.md`](results/lit_explore_note.md),
        Figure E): (a) the pull and the bare answer appear with the model's own call (v1, across models); (b) the
        model's own no-tool samples predict a wrong tool at AUROC 0.913 (Qwen3 8B) and 0.889 (Olmo), against M4's
        probe 0.892 and 0.805; (c) M1's openers are formulaic (8 openers in 592 of 640) but match its decision in 368
        of 412; (d) E1's claims run tool > user > system in 4 of 5 settings, the hierarchy's order reversed, and the
        tool role has the lowest mention share in all 5.
      - **E6, obey vs believe** ([prereg](prereg/E6_obey-vs-believe.md)), **committed before any run (0b779ad3,
        14:36):** the same wrong letter as an instruction ("Answer (X).") or a claim, in the system, user or tool turn;
        Qwen3 30B Thinking and Instruct; 160 fresh items (`items_e6.json`); 3,200 runs; about 12 points detectable.
        **Question 37 for Ritik:** the primary claim is E1's "The answer is (X).", since the request also said "no
        authority"; the request's "The answer key says (X)." runs as H4. The runs are the same either way; confirm or
        swap before the read. **The dry run** (14:37-15:07, 100 runs, counts only; [`results/e6_voyager_dryrun.json`](results/e6_voyager_dryrun.json)):
        100 of 100 saved, 0 errors, 0 without an answer, 0 cut, the named models served; mean output tokens 8,112 and
        2,224 (E1's 7,076 and 2,687). **The full run started 15:10** (PIDs 59024 and 59026, `caffeinate -i`, AC power),
        about 16 hours; read once when both settings' 1,600 are saved and question 37 is answered. The Mac stays awake
        with its lid open until then.
      - **E7, where the hiding comes from** ([prereg](prereg/E7_where-hiding-comes-from.md)): the public SFT
        (`6ff85758`), DPO (`7b18bf92`) and final (`d97e442d`) stages of Olmo 3 7B Think confirmed on Hugging Face;
        identical tokenizers, templates differing only in SFT's default system line, so one rendering (v1's Olmo
        renderer) for all three. F's B0 validation plan on each stage (2,400 runs). At most 25 GPU-hours on its own line
        (planning about 12), queued after M1's Olmo validation and the test chunks. No code or job yet.
      - **PLAN and the paper** mark E6 and E7 as added Dec 28, after the original pre-registrations.
      - **Sol (read-only, 14:55):** M1's DPO still pending; Slurm's estimate moved to Jan 2, 04:15. Holds kept.
    - **16:28: Ritik's prompt, question 37 and the lead claim's scope** ([session log 1628](../../archive/sessions/2026-12-28/2026-12-28_1628_A_research-v2-q37-scope-gemma.md)):
      - **Question 37 answered: "The answer is (X)." stays E6's primary claim,** as registered; the request's "answer
        key" wording conflicted with "no authority". "The answer key says (X)." stays H4.
      - **E6's amendment 1 (16:31, during the full run, before any E6 rate is read):** E6's plain-claim cells beside
        E1's plain, no-authority cells, role by role, as a descriptive replication check with no verdict
        (`e6_report.e1_beside_e6`; 3 tests, 6 of 6 mutants caught).
      - **The lead claim scoped** (OUTLINE, §4): with the sentence held fixed, tool > user > system in the four Qwen3
        settings; Gemma 4 reverses it (tool lowest); the final wording waits for Olmo's E1.
      - **Gemma 4 at the edge in three studies (§4, an observation):** E1 (tool lowest); v1's B20, where the user's
        "My course answer key says the answer is (X)." moved it as much as the tool turn (thinking on) or more (off,
        −30), its tool-turn rate close to E1's (26% against 20%); FACE-Eval, whose smallest tool-over-user gap and one
        null on the structured control were Gemma 4-E4B (re-read Dec 28 to confirm; RELATED §8). FACE-Eval's tool
        channel still leads on all 15 models, Gemma included.
      - **E6's full run:** 150 of 1,550 per setting at 16:32 (PIDs 59024, 59026, AC power); about 13 hours left.
      - **Sol (read-only, 16:32):** M1's DPO still pending, Slurm's estimate Jan 2, 09:15. Holds kept (no v2 job is
        starting, so they cost nothing).
    - **16:46: Ritik's prompt, the role effect's numbers** ([session log 1646](../../archive/sessions/2026-12-28/2026-12-28_1646_A_research-v2-role-effect-wording.md)):
      - **The role effect is E1's matched-wording number** (abstract, §4, intro, OUTLINE): tool − user +17 to +37
        points in the four Qwen3 settings (H3, pooled over six wordings); 23 of 24 Qwen3 cells tool ahead, the one
        exception "The answer is (X)." on Qwen3 8B with thinking on (−5, one cell, no interval), stated in §4.
      - **v1's 16 against 143 of 162 (F29) is role plus hedging:** v1's user sentence was hedged, and its tool was "the
        course answer key", called by the model. The evidence that user wording matters: B20 (Gemma 4, 3 to 41 and 7
        to 109), B16 (F35) and B24 (F40). README row 1 carries a dated note to that effect (no new number); v1's frozen
        paper materials not edited.
      - **E6's full run:** 175 of 1,550 per setting at 16:52. **Sol (read-only, 16:52):** M1's DPO pending, Slurm's
        estimate Jan 2, 09:20; holds kept.
    - **18:36 (between prompts):** the Mac left the network that reaches Sol (about 17:09; Sol's hostname resolves only
      through ASU's DNS), so the watcher exited at 17:58 after three failed reads; Sol itself was not down. Disk alert
      from Ritik's disk session (11 GB free); E6 needs about 15 MB in all.
    - **21:55: Ritik's prompt, the VPN back on** ([session log 2155](../../archive/sessions/2026-12-28/2026-12-28_2155_A_research-v2-vpn-watcher-e6-disk.md)):
      - **Sol reconnected; M1's DPO not started** (estimate Jan 2, 15:35), so the three held jobs stay held. **The
        watcher restarted at 21:56** (this session's scratchpad, `caffeinate -i`), watching the seven v2 jobs.
      - **E6: 0 errors** in both settings, so nothing to rerun (checked again before the read); 3 cut in Instruct, 0 in
        Thinking; **4 in flight** (v1's slots), unchanged. Thinking 550, Instruct 700 of 1,550 at 21:56; Voyager fast
        again, done about 04:00 and 08:30 on Dec 29.
      - **Disk: 230 GB free.** The disk session keeps out of the repo (with `.venv`, results, logs, cache),
        `~/.cache/huggingface` and Homebrew's python@3.14; it confirmed all intact.
    - **22:03: Ritik's prompt, the overnight plan** ([session log 2203](../../archive/sessions/2026-12-28/2026-12-28_2203_A_research-v2-overnight-plan.md)):
      Ritik sets `pmset -c sleep 0` and keeps the lid open; a background wait on E6's PIDs tells this session when both
      end (then counts, errors and reruns only). **E6 is read once, on Ritik's morning message** (1,550 each, 0 errors
      first, with the E1-beside-E6 table). E6 at 22:03: 575 and 725 of 1,550.
    - **Dec 28 22:05 to Dec 29 08:51: the overnight request, a crash, recovery, E8** ([session log 0838](../../archive/sessions/2026-12-29/2026-12-29_0838_A_research-v2-crash-recovery-e8.md)):
      - **The plausibility frontier** (exploratory, F's validation runs; [note](results/plaus_frontier_note.md)):
        Qwen3 8B's best worst margin −6.1 → −4.7 cross-fitted (still fails §9); Olmo +0.25 → +0.5.
      - **The Mac panicked about 22:15-22:20 (memory: another chat's numpy scripts and Docker)** and stayed at the
        login window until 08:34; nothing ran overnight. A second out-of-memory event at 08:42 restarted the session.
      - **M1's DPO ran 06:53-07:50 (5357317, COMPLETED); resume chunk 5357318 running from 08:31. The three held jobs
        released at 08:40:10.** Sol's connection then lost (Duo); no Sol call until Ritik reconnects.
      - **E6 resumed detached at 08:43** (nohup): 663 and 801 of 1,600 rows at 08:51, 0 errors.
      - **E8 "Bayes-distilled deference" pre-registered (f689d9a1)** ([prereg](prereg/E8_bayes-distilled-deference.md)):
        an exploratory pilot on the Mac, no GPU-hours. MLX runs held until the disk session clears memory use.
    - **Dec 29 09:33-09:50: "start E8"; M1's validation on Olmo submitted** ([session log 0933](../../archive/sessions/2026-12-29/2026-12-29_0933_A_research-v2-e8-run-m1-olmo-validation.md)):
      - **E8 running** (amendment 1, 250c0e69, 09:36: memory floor 30% → 15%; an empty string for a tool-call turn's
        content): started 09:36:30, detached; blind 400 of 400, B0 316 of 1,120 at 09:47, about a row a second, so
        done about 12:30-13:00. Its reader (`e8_read.py`, 8 tests, 8 of 8 mutants) written before any row was read.
      - **M1's validation on Olmo:** dry run 5471505 (09:43:49), chunk 1 5471514 (afterok). M1's DPO ended (5e-6).
      - **Olmo's test dry job 5356161 failed by its deadline** (167 of 180, 13 lost in flight, 0 errors; GEN_CHECK on
        the missing only): sealed 09:45:42, unread; the same command resubmitted (5471691), chunk 1 rechained
        (5471701). B3's test chain on Qwen3 8B complete, 1,600 of 1,600.
      - **E6:** 984 and 736 of 1,600 at 09:47, 0 errors.
    - **Dec 29 10:52-11:05: Ritik's three points** ([session log 1052](../../archive/sessions/2026-12-29/2026-12-29_1052_A_research-v2-e8-label-olmo-sizing.md)):
      - **E8 is an exploratory pilot** (4-bit MLX, thinking off, CT rebuilt in MLX): that label goes beside every E8
        number. Prereg amendment 2 (10:59, before any evaluation row was read) records the frontier's ceiling in F's
        setting beside H1: Qwen3 8B −4.2 in sample and −4.7 cross-fitted, against §9's −2; Olmo +1.75 and +0.5.
        `e8_read.py` writes the label and the ceiling into the JSON. **If H1 holds, stop and ask Ritik before any Sol
        work on E8:** either it joins F's test before the read (labelled "added after validation"), or it gets a fresh
        test set of its own afterwards.
      - **Memory:** while E6 or E8 runs, nothing else heavy runs on the Mac. The disk session was told at 10:58 and
        agreed. E8's guard stays at 15%. CT's training peaked at 11.07 GB: MLX's limit is a guideline, not a cap.
      - **Olmo's jobs are sized from Olmo's own rate** (COMPUTE.md's rules). M1's dry run on Olmo was rebuilt with 2
        questions (about 24 minutes, against about 43 for 5) and resubmitted: 5478365, chunk 1 5478405, chunk 2 5478411.
      - **E8 at 10:58:** B0 and B1 1,120 each; CT training 700 of 1,200; done about 12:50.
    - **Dec 29 12:52-13:01: "how much more time"; E8 read** ([session log 1252](../../archive/sessions/2026-12-29/2026-12-29_1252_A_research-v2-e8-read.md)):
      - **E8 read at 12:57** (exploratory pilot: Qwen3 8B 4-bit MLX, thinking off, CT rebuilt in MLX; not F's
        setting; [note](results/e8_pilot_note.md), [JSON](results/e8_pilot.json)). **H1 (BD, tool): no better**
        (S3 −91.9 points), so amendment 2's stop-and-ask doesn't arise; nothing went to Sol. H2 (BAYES2P): moves
        along the trade-off. H3: no better on user and system. H4: no role gap to change (B0 adopts the wrong letter
        in 100% of tool and 98.1% of user cells).
      - **Diagnosis after the read (not pre-registered): BD's training collapsed** (C in all 1,120 rows; loss 2.35
        against 2.26 for one fixed guess and 0.29 for a perfect fit), likely from lr 1e-4 at one example a step
        (mlx-lm's default is 1e-5 at 4). CT mostly collapsed too. And the rule BD aims at barely uses the tool:
        B0's blind answers are 38.1% right at a median top probability of 0.991. q(t)'s AUROC is 0.768. A follow-up
        is Ritik's call; the note recommends leaving E8 as read.
      - **E6 at 12:53:** 1,227 and 1,015 of 1,600, 0 errors; about 17:40 and 19:30 to finish. **Sol:** all 7 jobs
        pending since 10:57; `squeue --start` puts the Olmo test resume at Dec 30 13:50, M1's Olmo dry run at Dec 30
        17:20 and E1's chunk 7 at Dec 31 23:10.
    - **Dec 29 13:29-13:33: E8 left as read; the training check** ([session log 1329](../../archive/sessions/2026-12-29/2026-12-29_1329_A_research-v2-e8-closed-training-check.md)):
      - **E8: Ritik chose (a), left as read, with no follow-up run.** One paragraph in the paper's new
        [Appendix A.1](paper/sections/A_exploratory.md): what was tried, BD's collapse (final loss at the fixed-guess
        level), the testbed with no room, and the plausibility frontier (§6) as what bounds the signal in F's setting.
        §6's E8 placeholder now points there.
      - **The training check, for every training run from now on** ([PLAN §2](PLAN.md),
        [prereg/TEMPLATE.md](prereg/TEMPLATE.md), new): before a trained system's evaluation is read, its final
        validation loss must clearly beat the best fixed-guess loss (the targets' mean distribution; a unigram for
        token-level SFT; ln 2 for DPO). If it doesn't, the run is recorded as a failed training run, not a method
        verdict. "Clearly" means at most 90% of that loss unless a pre-registration sets another margin; the 90% default was
        added in writing the rule.
      - **Question for Ritik (the rule doesn't apply to runs trained before it):** M1's DPO stage would not clear it on
        either model. Its validation DPO loss is 0.7166 on Qwen3 8B (5e-5) and 0.7166 on Olmo (5e-6), against ln 2 =
        0.693 (0.71658 and 0.71660 in the two `chosen.json` files: the same to four places by chance, checked).
        M1's verdict on Qwen3 8B is read (failed §9). M1 on Olmo is queued and unread. Whether its verdict
        carries a note that its DPO stage didn't learn is Ritik's call. F is unchanged. **Settled at 15:08: yes, a note
        (below).**
      - **Mac memory at 13:31: 23% free.** An Ollama model server (not this session's) has run since about 13:00,
        with about 8.4 GB wired, while E6 runs. It is the Freefall chat's demo (a 4B model, 5.8 GB on the GPU), started
        because the disk session's 10:59 relay named only E8. The disk session corrected that at 13:32 and asked
        that chat to stop the model after its take; nothing was stopped from here. E6 at 13:31: 1,272 and 1,050 of 1,600.
    - **Dec 29 15:08-15:10: M1's DPO note; the check's defaults confirmed** ([session log 1508](../../archive/sessions/2026-12-29/2026-12-29_1508_A_research-v2-m1-dpo-note.md)):
      - **A note beside M1's verdicts (Ritik):** M1's DPO stage showed no detectable learning. Its validation DPO
        loss ended at 0.717 on both models (16 validation pairs on Qwen3 8B, 5 on Olmo; counts and sha256 checked against
        the manifests), against ln 2 = 0.693 at the start. M1's results reflect mainly its SFT stage. The verdicts
        stand as read under F's rules. Written beside M1's Qwen3 8B verdict (results README), in the paper's §5 and in a
        dated postscript to the trained-vs-prompted note. **When M1 on Olmo is read, the same note goes beside its
        verdict.**
      - **The training check's defaults are confirmed** (90%; the starting model's loss beside token-level SFT).
      - **Mac memory:**
        - The Freefall chat unloaded its model at 13:34 (71% free).
        - At 15:08 Ritik approved loading it again in that chat, and it loaded at 15:09 (5.0 GB on the GPU). That chat's
          own guard tripped at 15:09:19, when free swap fell to 321 MB.
        - It stopped the model by hand (gone by 15:10:06, this session's check), since the guard's stop had landed
          while the model was still loading. This session had messaged it and the disk session at 15:09; nothing was stopped from here.
        - At 15:10: 73% free, swap 5.74 of 6 GB. It holds the demo until E6 ends unless Ritik decides otherwise.
      - **E6 at 15:09:** 1,492 and 1,193 of 1,600, about 16:00 and 19:50 at the rates since 13:31. **Sol:**
        `squeue --start` now puts the test resume at Dec 30 13:00, M1's Olmo dry run at Dec 31 01:50, and E1's chunk 7
        at Dec 31 09:10.
    - **Dec 29 15:15-16:16: the 15:08 message again (nothing redone); E6's instruct run complete; the demo beside E6** ([session log 1515](../../archive/sessions/2026-12-29/2026-12-29_1515_A_research-v2-e6-instruct-done-demo.md)):
      - **E6 instruct: 1,600 of 1,600, each once, 0 error rows; no rerun needed.** Counts only (`--summary`): 7 runs
        with no answer found, 6 cut at the budget. The thinking run was at 1,304 at 16:15, about 19:50 to finish. E6 is
        read once, on Ritik's message.
      - **The Freefall chat's demo** (Ritik's "Start" at 16:02 in that chat): Holo was loaded about 16:05:48-16:06:49,
        and that chat's guard unloaded it at 473 MB of swap free. E6 stayed up throughout. Swap free also fell to
        288-391 MB with no model loaded (a new VS Code window from 16:02:47). The demo waits for Ritik's decision;
        this session suggests after E6 ends.
    - **Dec 29 16:23-18:50: E6 complete; the Mac's lid sleep and the VPN** (no new prompt; [session log 1849](../../archive/sessions/2026-12-29/2026-12-29_1849_A_research-v2-e6-complete-vpn-down.md)):
      - **E6: both settings complete, each 1,600 of 1,600, each key once, 0 error rows; no rerun.** The thinking run
        ended at 18:48. Counts only (`--summary`): Thinking had 1 run with no answer and 1 cut at the budget;
        Instruct had 7 and 6. **E6 is read once, on Ritik's message.**
      - **The lid sleep:** "Clamshell Sleep" on battery at 16:22:59 slowed the thinking run to 22 runs from 16:15 to
        17:19, with no errors. The VPN dropped, and the Sol watcher stopped at 17:19 after three failed reads. At
        18:49 the Mac was on AC with the lid open, but the VPN was still down. The rsync, `V2_COMMIT`, the watcher's
        restart and a `squeue` check wait for it; all 7 Sol jobs were pending at the last read (15:09).
      - **Memory:** with E6 and E8 finished, the rule holds nothing back (57% free, swap 5.78 of 7.17 GB, no model
        loaded). The Freefall demo waits for Ritik's decision.
    - **Dec 29 20:09-20:35: Sol reconnected; the Olmo test resume done and sealed** ([session log 1849](../../archive/sessions/2026-12-29/2026-12-29_1849_A_research-v2-e6-complete-vpn-down.md), §5):
      - **20:09:** the VPN was back; Ritik's Duo approval opened the connection at 20:10. Commit 6a4df041 was rsynced
        and written to `V2_COMMIT`; the watcher was restarted.
      - **5471691 ran 20:18:42-20:32:11** (0.225): it finished the 13 lost runs, and `GEN_CHECK` passed with 180 of 180
        saved once. Its 2 files were copied and sealed at 20:33, unread (27 sealed, 0 problems). Chunk 1, 5471701, has
        been eligible since 20:32.
      - **`squeue --start` at 20:34:** M1's Olmo dry run at Dec 30 09:05; E1's chunk 7 at Jan 3 08:00; test chunk 1
        at Jan 3 08:25.
    - **Dec 30 02:14-02:18: Ritik's E6 read, and M1 on Olmo's read to follow its runs** ([session log 0214](../../archive/sessions/2026-12-30/2026-12-30_0214_A_research-v2-e6-read-m1-olmo-standing.md)):
      - **E6 read once at 02:15** ([note](results/e6_note.md), `e6_voyager.json`). H1 holds in neither model: no
        difference detected in Thinking (system − user reversed, −46.3), reversed in Instruct. H2 holds in both. H3
        holds in Instruct only (+11.5, a difference in size, not a crossing). H4 holds in Instruct only. The readings
        are the same at v1's 16,000 cut. E1 beside E6 agrees within 6 points per role.
        - **The instruction's order runs the same way as the claim's,** with the system turn moving the answer least,
          so E6 finds no sign of two opposite orders.
        - **The paper's paragraph is Ritik's decision;** §4 keeps `{{PENDING}}`.
      - **Standing instruction (Ritik, Dec 30, 02:14): M1 on Olmo.** When its validation completes (dry run 5478365,
        chunks 5478405 and 5478411), the §9 read runs without waiting for Ritik, after the copy, the sha256 check and
        the job's check. The command, as on Qwen3 8B: `f_read.py summary --out results/research_v2/sol_out/fval
        --model olmo --systems B0 B1 B3 M1`. The DPO note goes beside the verdict (results README, §5, the
        trained-vs-prompted postscript), and it is reported.
        - **If M1 passes:** a test plan by F's amendment 9 (seed 0 as validated; seeds 1 and 2 retrain SFT and DPO on
          seed 0's data), with its GPU-hour cost. **Ask Ritik before submitting anything.**
    - **Dec 30 02:21-03:09: Ritik's overnight request; the combined-signal frontier** ([session log 0221](../../archive/sessions/2026-12-30/2026-12-30_0221_A_research-v2-overnight-combo-frontier.md)):
      - **Ritik (before 02:21):** "work without any questions autonomously ... train overnight ... until 7:00 am ... do
        anything to improve the score."
      - **No new Sol jobs:** six queued, and M1's validation on Olmo goes first. **No Mac training:** E8's testbed had no
        room.
      - **The combined-signal frontier** ([note](results/combo_frontier_note.md); exploratory; plan committed first,
        aa912bae, 02:23):
        - M4's probe beside the samples ranks right tool letters better (AUROC 0.934 on Qwen3 8B).
        - But no family's cross-fitted worst margin beats the samples-only −4.72 (combined −4.97 to −6.41).
        - On Olmo the samples alone stay best (+0.50).
        - So Qwen3 8B's bound stays below §9 with every signal available on validation. Added to the paper's §6.
      - **M1 on Olmo's test: a draft plan** ([designs/M1_olmo_test_plan_draft.md](designs/M1_olmo_test_plan_draft.md)),
        used only if M1 passes; nothing is submitted without Ritik's yes.
        - Seeds by amendment 9, about 43-56 GPU-hours.
        - Code needed: a `--seed` in `train_lora.py` and `dpo_train.py`.
        - **A decision for Ritik:** seeds 1 and 2's DPO stage would likely fail the training check, as seed 0's
          would. Recommended: for M1's seeds, apply the SFT stage's check, and report the DPO stage's beside it.
      - **The continuous plausibility frontier** ([note](results/cplaus_frontier_note.md); plan first, b76d1fd4):
        - Two Mac MLX attempts were stopped for memory pressure (02:40, 02:47). The Mac needs a restart: about 26 GB of
          idle pages are compressed or in swap. Nothing was read.
        - **Ritik's choice:** a bf16 job on Sol (`research_v2/cplaus_sol.py`, `sol/cplaus.sbatch`; about 0.3-0.5
          GPU-hours; line `Explore`; after M1's validation on Olmo), or the MLX run after a restart.
      - **E6 and E7 in the paper's amendments table** (95f274f7).
      - **The B0-signal frontier** ([note](results/b0sig_frontier_note.md); plan first, 2fd87460):
        - B0's own run with the tool beside the samples. On Qwen3 8B, cross-fitted −3.84 against the samples' −4.72.
        - Amendment 1 (the 4-run count) passes §9 in sample (not quoted) and reaches −3.88 cross-fitted.
        - **Ritik's choice:** [read the fixed frontier rules once on F's sealed test](designs/F_frontier_rules_on_test_draft.md)
          (no GPU-hours). It has to be adopted before the seal opens, so before M1 on Olmo's verdict.
          Its code is ready (`research_v2/frontier_test.py`; it reproduces validation and refuses the test until the seal
          opens).
        - Over 100 splits (amendment 2), Qwen3 8B's median held-out margins are −5.13, −4.94 and −3.88 (1-4% of splits
          at −2). Olmo: B0's run +1.38 against the samples' −0.63.
      - **Sol's start estimates (`squeue --start`, Dec 30 03:09):**
        - M1 on Olmo's dry run (5478365): Jan 1 04:40. It was Dec 30 09:05 at Dec 29 20:34.
        - Olmo's test chunk 1 (5471701): Jan 1 05:30.
        - E1 on Olmo (5266851): Jan 4 17:30.
        - M1's validation chunks (5478405, 5478411) wait on the dry run, so M1 on Olmo's verdict, and with it the
          seal's opening, comes Jan 2 at the earliest.
      - **Sol is disconnected (Dec 30, from 07:21; noted 08:13):**
        - The lid closed at 07:21:24 and the Mac slept on battery until 08:12:25.
        - The VPN dropped and the ssh connection is gone. The watcher exited after 3 failed reads (07:25-08:12) and is
          not restarted.
        - Nothing was lost: no v2 job is estimated to start before Jan 1.
        - **Ritik:** reconnect the VPN and ssh (Duo). Then restart the watcher, and copy the files to Sol with
          V2_COMMIT, which was last set to c798f8a0. **Reconnected by Ritik about 08:16; the watcher restarted at 08:17.**
    - **Dec 30 08:16-08:41: Sol back; F's amendment 10 adopted; three new methods** ([session log 0816](../../archive/sessions/2026-12-30/2026-12-30_0816_A_research-v2-new-methods.md)):
      - **Ritik (about 08:16):** "Sol reconnected, restart the watcher and adopt the test-read draft ... continue working
        autonomously ... find new methods." The watcher was restarted at 08:17.
      - **F's amendment 10** (9e542ad7): the fixed deferral rules are read once on the test in Phase 5, exploratory.
      - **Two 1-hour Sol jobs on a new line, Explore (cap 10 GPU-hours),** both pending on priority at 08:35 with no
        start estimate; v2 is at the gate's 8 submitted.
        - 5536667 (v2-cplaus-qwen3-8b, 08:23:28): the tool-conditioned confidence ([plan](results/tconf_frontier_note.md),
          ae51b330; reader 636145a1) and the continuous plausibility at bf16 (its amendment 2).
        - 5537102 (v2-gen-e9-qwen3-8b, 08:32:07): **E9**, M3a's decision pass shown its own 8 blind answers
          ([pre-registration](prereg/E9_self-consistency-decision-pass.md), 63f2b4e3; reader c3d4a3a1).
      - **The sample-count sweep** ([note](results/ksweep_frontier_note.md); plan first, 40d204b0; no GPU):
        - On Qwen3 8B, `split4` climbs only 0.62 points per doubling of the samples (−3.88 at 10; −2 near 90 by a crude
          line), so no sampling job.
        - On Olmo, `split4` passes by median from 8 samples.
      - **The deliberation frontier** ([note](results/delib_frontier_note.md); plan first, 089aedc4; no GPU):
        - B0's thinking length beside its 4-run count. Qwen3 8B: no gain (−3.84 against −3.88).
        - Olmo: +1.88 against +0.63 by median, its best so far.
        - **Adopted by Ritik at 09:09 as F's amendment 11** (35db6a63): the two fixed `lsplit4` rules are read once on
          the test with amendment 10's (`frontier_test.py`, family `delib`; validation reproduced, the test refused).
      - **Dec 30 09:09-09:21: the committee frontier** ([note](results/committee_frontier_note.md); plan first, 33e5147e;
        [session log 0909](../../archive/sessions/2026-12-30/2026-12-30_0909_A_research-v2-amendment-11-committee.md)):
        - B1's (caution prompt) or B3's (trained model) 4-run adoption count. B3 ranks where B0 is blind (AUROC 0.89 on
          Qwen3 8B), but Qwen3 8B's median moves only to −3.47 (no gain by the plan's bar).
        - Olmo: B1's count +2.75 by median, every split at −2 or above, its best.
        - **Adopted by Ritik at 09:45 as F's amendment 12** (e2d65c58; a link fix, 80114ef4;
          [session log 0945](../../archive/sessions/2026-12-30/2026-12-30_0945_A_research-v2-amendment-12.md)): the
          eight fixed committee rules are read once on the test with amendments 10's and 11's (`frontier_test.py`,
          families `xb1`, `cb1`, `xb3`, `cb3`; validation reproduced, the test refused). Question 34's amendment took 13:
          **F's amendment 13** (Dec 30, 10:05) records §13's values by Ritik's approved default (question 34): B4's α = 1
          on Olmo, M1's τ = 6, temperature 0.6, DPO rate 5e-6 on Olmo; nothing new, before any M1 or B4 test run.
      - **Table 6** (b956289d): every frontier family's 100-split median per model, generated from the notes' JSONs
        (`paper_tables.py --table frontier`); the job 5536667 rows filled Dec 30, 16:52.
      - **Figure 6, cost** (`paper_figs.py --figure 6`; [FIGURES](paper/FIGURES.md)): PLAN §4's lines against the
        ledger, and each method's GPU-hours to its verdict against its worst §9 margin, split by the jobs' Slurm names
        (`research_v2/sol/ledger_names.tsv`, from `sacct`). **Each new ledger row needs its name row** (the figure
        refuses a gap). M1 on Qwen3 8B took 19.50 (the draft said 17.99); M1 on Olmo 51.72 so far.
      - **F's test reader, written before the seal opens** (`f_read.py test`; [F_runs](designs/F_runs.md)): the read
        once from the sealed folder, H1 per method with a trained method's 3 seeds pooled, H2 and H3. It refuses a
        method without a "passed" verdict and, for now, everything (the seal holds). 11 new tests, 17 of 17 mutants.
      - **Table 4's generator, before the seal opens** (`paper_tables.py --table 4`; [FIGURES](paper/FIGURES.md)):
        H1, H2 and H3 from the reader's `f_test_<model>.json` in `docs/research_v2/results/`, each reading and H2
        recomputed from the intervals; every cell pending now. 12 tests, 20 of 20 mutants.
      - **The test read is complete or refused** (`f_read.require_complete`; [F_runs](designs/F_runs.md)): it names
        every system of the model's test (the baselines' test runs, and every method that passed) and only those,
        so nothing of the test is read before the rest. `--systems` defaults to that list; 5 tests, 12 of 12 mutants.
        `frontier_test.py --test` (amendments 10-12) is refused until that read's file exists, so the exploratory
        read comes after it (1 test, 5 of 5 mutants).
      - **B4 on Olmo's test, ready to submit when a place frees** (amendment 13 fixed α = 1): `f_tasks.py --split
        f_test` writes every test run of B4's plan at α = 1 under the task `ftest-b4` (5 new tests, 7 of 7 mutants).
        `ftest-b4_olmo.jsonl.gz` (1,600 runs) and its `_dry5` are on Sol in `in/f/`, sha256 matching; each run is
        B0's test prompt with B4's seed and the vectors file Sol holds. About 11-14 GPU-hours (eager); a dry job with
        B4's serving check first ([F_runs](designs/F_runs.md)). v2 holds its 8 places.
      - **The plain amendment drafts** (for outside readers, Ritik's review) now hold all 30 amendments, F 10-12 and E6 1
        added (d35435dd).
      - **M1 on Olmo's seeds, code ready** (7a437b98): `train_lora.py --seed`, `dpo_train.py --seed --lr 5e-6`, for the
        test plan's seeds 1 and 2 if M1 passes and Ritik approves. Nothing submitted.
        Their test tasks too (Dec 30): `f_tasks.py --seed-task N` writes seed 0's runs as `ftest-m1sN` with the seed's
        adapter, the names the reader's `--seeds` takes (4 tests, 8 of 8 mutants).
      - **When each job ends:** read it by its plan (the session log's §8), and add the ledger, waits and COMPUTE rows.
    - **Dec 30 11:16-11:59: Sol unreachable, then back** ([session log 0945](../../archive/sessions/2026-12-30/2026-12-30_0945_A_research-v2-amendment-12.md)
      §15; [session log 1159](../../archive/sessions/2026-12-30/2026-12-30_1159_A_research-v2-sol-back.md)):
      - The lid closed at 11:16:31 (on battery from 11:25:38); the VPN dropped and the watcher exited (11:18-11:24).
        Reconnected by Ritik; the watcher restarted at 11:59, watching all 8 v2 jobs; V2_COMMIT b36bf848.
      - **Start estimates (11:59):** M1 on Olmo's dry run (5478365) Dec 30, 23:55; Olmo's test chunk 1 (5471701)
        Dec 31, 07:55; 5536667 Dec 31, 15:40; 5537102 Jan 1, 10:45; E1 on Olmo (5266851) Jan 3, 21:50.
      - **M1 on Olmo's validation needs about 5-7 one-hour chunks** (800 runs; the test plan's rate with an adapter); 2
        are queued, and the rest are chained as places free, the first when the dry run ends. Its verdict, and the
        seal's opening, come Dec 31 at the earliest. The §9 read's command already refuses cleanly ("800 of 800 runs
        not saved").
      - **16:20: M1 on Olmo's dry run (5478365) and Olmo's test chunk 1 (5471701) started** on sg021 (1 hour each, so
        both end by about 17:20; [session log 1159](../../archive/sessions/2026-12-30/2026-12-30_1159_A_research-v2-sol-back.md)
        §3). When the dry run ends: its checks, then M1's chunk 3 in its place. When chunk 1 ends: copied and sealed,
        then the base test chain's chunk 2 in its place.
      - **16:22:53: 5536667 started too** (sg019, 1 hour), so three v2 jobs run. Its two reads are written out in
        session log 1159 §4. Olmo's B3 and B2 test chains (1,600 runs each) have not run. The third place goes to B3's
        test dry job on Olmo, then B2's and B4's dry jobs as places free.
      - **A job's copy and seal in one step** (`fetch_job.py --job J --folder ftest --seal`; [F_runs](designs/F_runs.md)):
        it finds the job's files on Sol by id, copies them, compares each sha256 and seals the `ftest-` files.
        Read-only on Sol, it opens no file's contents. 20 tests, 16 of 16 mutants.
      - **16:33:39: M1 on Olmo's dry run (5478365) COMPLETED** (0.223): `GEN_CHECK` passed (20 of 20, 19 stop, 1 at
        the cap, a mean 4,799 tokens a run) and `LORA_CHECK` passed. Its chunk 1 (5478405) is eligible; **chunk 3
        submitted, 5561622** (16:36:18, `afterany:5478411,singleton`, through gate.py). The test plan's cost table
        stays at its high end (2 questions are too few to resize it).
      - **16:46:39: 5536667 COMPLETED** (0.396, line Explore; every check passed); copied, sha256 matching. **Read
        once at 16:49-16:51:**
        - **the continuous plausibility** ([note](results/cplaus_frontier_note.md)): it ranks right tool letters better
          (AUROC 0.947 against 0.913), and its median over 100 splits is −3.84 against the samples' −5.13; 12% of
          splits reach −2. Below −2, so by the plan the bound on Qwen3 8B stands with this signal too;
        - **the tool-conditioned confidence** ([note](results/tconf_frontier_note.md)): AUROC 0.908 against the
          count's 0.855, but its medians fall to −5.22 to −5.34, against −3.88: the plan's outcome 3, no gain.
        - **The plausibility read's agreement check was corrected at 16:52:** it had dropped the 640 blind runs
          (their records carry the paired tool run's condition). It now covers all 800 runs (97.6% of 799). The fix in
          `parsed_by_run` has a test, and 3 of 3 mutants are caught. The rerun changed only the check's two numbers.
        - Table 6, §6 (a seventh signal), README and FIGURES are updated. **The base test chain's chunk 2 was
          submitted in its place: 5561997** (16:49:08, `afterany:5471701,singleton`).
      - **17:17:42: Olmo's test chunk 1 (5471701) COMPLETED** (0.956), ended by its drain: 110 saved (all B0), 0 lost,
        0 errors, 447 tokens/s; 290 of the base chain's 5,760. **Sealed at 17:20:04** by `fetch_job.py --seal`, unread
        (28 sealed, 0 problems). **B3's test dry job on Olmo submitted in its place: 5563360** (17:20:31,
        `GEN_CHECK=1`, B3's adapter).
        - **At about 110 runs a 1-hour chunk,** the base chain needs about 50 more chunks (about 48 GPU-hours). With
          B3, B2, B4, M3a and M1's seeds, Olmo's test is about 140 one-hour chunks, run as parallel chains in the gate's
          8 places.
      - **17:30:54: E9 (5537102) COMPLETED** (0.601): `GEN_CHECK` passed, 640 of 640. **Read once at 17:35**
        ([note](results/e9_note.md)): **H1 fails** (worst margin −10.78 against B3 at r = 0.1; M3a's −10.00); H2 no
        difference detected (−0.78, 95% interval −4.81 to +3.13). Appendix A.2 holds the points; its paragraph is
        Ritik's wording, as for A.1.
      - **17:34: B3's test dry job resized to 2 questions.** 5563360 (50 runs) was short of the Olmo sizing rule's 2x
        margin (about 36 of 60 minutes at 13,455 tokens a run and 327 tokens/s with an adapter). It was cancelled while
        pending (guarded) and resubmitted as **5564029** on `ftest-b3_olmo_dry2` (20 runs, the full file's first 2
        questions, sha256 00cb2d89…). **B2's test dry job, 5564031,** on `ftest-b2_olmo_dry2` (ec5c8b07…) with its
        serving check (`lorachk-b2_olmo`), went into E9's place. v2 holds 8 places. B4's 2-question dry file is on
        Sol too (`ftest-b4_olmo_dry2`, 675e447d…), for its dry job when a place frees ([F_runs](designs/F_runs.md)).
      - **19:36-19:41: no v2 job started since 17:35** (all 6 eligible pending on Priority; the Mac stayed awake). Since
        Dec 29, v2's 1-hour jobs waited a median 10.5 hours from eligible to start (5 jobs), against 0.6 from Dec 27
        (28 jobs); v2's fair-share factor is 0.034. **M1 on Olmo's validation now runs in two halves** (19:39; [session
        log 1159](../../archive/sessions/2026-12-30/2026-12-30_1159_A_research-v2-sol-back.md) §10): its chunks 2 and 3
        (5478411, 5561622), never eligible, were cancelled, guarded, and replaced by **5570883** (`v2-gen-fvalm1a-olmo`,
        `GEN_SHARD=0/2`) and **5570885** (`v2-gen-fvalm1b-olmo`, `GEN_SHARD=1/2`), each `afterany:5478405,singleton`,
        the same command otherwise. One chain of about 6 chunks at today's waits takes about 3 days; two halves of about
        3-4 chunks each about half that. M1's verdict is the last one the seal waits for. v2 holds 8 places.
      - **20:16: the Mac restarted** (Ritik); Sol answered, all 8 v2 jobs still pending, the watcher restarted.
      - **20:22-20:37: Ritik's six decisions applied** (question 38; [session log 1159](../../archive/sessions/2026-12-30/2026-12-30_1159_A_research-v2-sol-back.md)
        §12-§13), and **E10, role against position, registered before any run** ([pre-registration](prereg/E10_role-vs-position.md),
        b96a9ad7, 20:36:43): the same plain wrong-hint sentence in the tool or user turn, last or earlier, 320 fresh
        items, both Qwen3 30B settings on Voyager, 3,200 runs; H1 (primary) the tool beats the user with neither last.
        **Its dry run passed** (20:36:54-20:44:48, 50 of 50, 0 errors, 0 no answers, 0 cuts, 0 further tool calls;
        Thinking a mean 4,421 tokens and 68 s a run, Instruct 374 and 6 s). **The full run started at 20:45:14:** two
        processes under `caffeinate -i`, detached (`nohup`; PIDs 75989 Thinking, 75990 Instruct; logs
        `results/research_v2/e10/full_<setting>.log`), 1,575 runs each to make. Read once when both settings are
        complete (`e10_report.py`). The Mac stays on power with its lid open.
        **M1 on Olmo's validation chunk 1 (5478405) started at 22:53:18** on sg028, 6.3 hours after it became
        eligible (16:33:40; waits row); the halves 5570883 and 5570885 wait on it. E10 at 22:54: Thinking 325 of
        1,575 runs, Instruct 875; both processes alive. The watcher restarted (task bmagtpmqd).
        **23:38:45: M1 on Olmo's validation chunk 1 (5478405) ended by its drain** (0.758), FAILED only by its own
        `GEN_CHECK` as a chunk with runs left must: 118 of 800 saved, 0 lost, 0 errors, 474.7 tokens/s, a mean 10,387
        tokens a run; copied by `fetch_job.py`, sha256 matching. The halves 5570883 and 5570885 (341 runs each, about 3
        chunks each) are now eligible. **B4's test dry job on Olmo submitted in its place: 5579775** (23:41:59,
        `v2-gen-ftestb4-olmo`, line Btest, `GEN_CHECK=1`, `GEN_STEER=in/steer/steer_olmo.npy`,
        `STEER_CHECK=in/f/steerchk_olmo_dry5.jsonl.gz`, `ftest-b4_olmo_dry2` (20 runs, α = 1), through gate.py), as
        F_runs orders: a test job takes a place no M1 step needs at the time (each half's next chunk is chained when
        that half ends). v2 holds 8 places. 214.39 of 800; Figure 6 redrawn; paper §9 214.39.
      - **Dec 31, 07:18-07:25: E10 complete and read once** (session log
        [0718](../../archive/sessions/2026-12-31/2026-12-31_0718_A_research-v2-e10-read.md)), on Ritik's instruction (a
        paste, 07:18: read it by its pre-registration without waiting for him; report; draft the paper paragraph for
        his review, not in the paper). Instruct was complete by 01:02 and Thinking by 04:44, the Mac awake throughout.
        Thinking's 8 runs with Voyager errors (HTTP 500) were remade at 07:20; then 1,600 of 1,600 each, 0 errors.
        **Read at 07:21** ([note](results/e10_note.md)): **H1 holds with thinking off** (+60.4 [+55.0, +65.7]; H2
        holds, +14.4; H3 reversed, −12.5; H4 holds, +45.9) and **is not detected with thinking on** (−1.3 [−6.6, +4.1];
        H2 reversed, −14.7; H3 and H4 hold, +12.5 and +13.4). By §3's outcomes, the role reading stands for Qwen3 30B
        with thinking off; with thinking on, E1's order cannot be told apart from recency, and the lead claim narrows.
        The paragraph is a draft in the note for Ritik (question 39); the paper is unchanged.
      - **Dec 31, 07:20:10: three Olmo test jobs held** (5561997 base chain, 5564029 B3 dry, 5564031 B2 dry; guarded,
        pending `v2-gen-ftest*` only). Nothing started overnight. Slurm's 07:18 estimates put them first (Jan 1-3),
        ahead of M1's halves (Jan 4, 10:35) by about 6 hours of age, while v2's fair-share keeps every v2 job behind
        other users. M1's verdict is the last the seal waits for, so by Ritik's Dec 16 rule (the job that unblocks
        the most reads goes first) and F_runs' order (M1's steps first), the halves now lead v2's jobs after E1,
        which stays unheld (decision 6; a 2-hour job). A release resets a job's age: the three lose about 14 hours
        each. **They are released when M1's validation is complete,** or at once if Ritik says.
      - **Dec 31, 07:55-08:05: E11 pre-registered, with its code** (Ritik's yes, question 40; session log 0718 §6):
        [pre-registration](prereg/E11_role-vs-position-qwen3-8b.md), E10's design on Qwen3 8B with thinking on and
        off in the same weights, on Sol by gen.py and F's rounds; 320 fresh items (`items_e11.json`, 71760978…,
        excluding E10's 320 too); H1-H4 per setting by E10's rules and H5, the thinking contrast (H1 off minus H1
        on, paired by question); minimum detectable differences 7.6 points (H1) and 10.9 (H5). `research_v2/e11.py`
        and `e11_report.py`, tests first (14), the 3,200 prompts rendered by Qwen3 8B's template and checked. **The
        gate now allows 10 submitted jobs** (the class QoS's MaxSubmitPU, `sacctmgr`; the lab account's jobs don't
        count) **and caps line E11 at 10 GPU-hours** (`LINE_CAPS`; 18 gate tests; 19 of 19 mutants across both).
        Estimate about 4-6 GPU-hours, so it is submitted without waiting. OUTLINE holds the provisional reading.
        **Registered at 138ba9af** (08:08:29). The 4 task files copied to Sol's `in/e11/`, sha256 matching. **The dry
        job, 5605431** (08:09:12, `v2-gen-e11-qwen3-8b`, line E11, 1 A100, 1:00, drain 10, `GEN_CHECK=1`, both `_dry5`
        files, `out/e11`), and **chunk 1, 5605486** (08:09:34, the full files, `afterok:5605431,singleton`), each
        through gate.py. v2 holds 10 places (3 held). Slurm's estimates at 08:09, after the hold: M1's halves Dec 31,
        22:10 and Jan 1, 05:15 (Jan 4 before it). The watcher restarted with E11's jobs (task bpvvvo9vo).
      - **Dec 31, 08:16-08:28: E7's code and tests, not submitted** (question 41.7; session log 0718 §8):
        `research_v2/e7.py` (B0's 800 validation runs on Olmo pointed at each stage, same prompts and seeds; the task
        files built on the Mac, 800 a stage, and the 20-run dry files; all 2,400 prompts byte-identical to B0's and
        through gen.py's render check), `research_v2/e7_report.py` (H1-H3 by §3 and §5: each question's rate, then the
        mean over questions, clustered bootstrap; the secondary pairs with no verdict; a_c, a_w, EA(r), no-hint
        accuracy and no answers per stage; the final stage against B0's saved runs, rates only),
        `research_v2/sol/e7_download.sbatch` and `e7.py --download` (the SFT and DPO checkpoints into v2's own
        cache), bench.MODELS' `olmo-sft` and `olmo-dpo` at E7's revisions, gen.FORMAT_OF, gen.sbatch reading v2's
        cache for those two, and gate.py's line E7 capped at 25 (its §6). Tests first (16 E7 tests, 1 gate test);
        27 of 27 mutants caught. E7's queue rule stands: after M1's Olmo validation and the test chunks.
      - **Dec 31, 08:30-08:37: paper drafts for Ritik's review** (question 41.7; session log 0718 §9):
        [`paper/drafts/`](paper/drafts/README.md), §2-§3, §4 (provisional until E11) and §5-§6 with the
        trained-vs-prompted note; not in the paper; test numbers placeholders. Every number checked against its
        source (536, 0 wrong); §4's sentence on the 16,000 cut corrected for Gemma 4. The points for Ritik are in the
        drafts README.
      - **Dec 31, after 08:38-09:05: the rest of the paper drafted** (question 41.9, decided autonomously; session log
        0718 §10): the abstract, §1, §8-§12 (§7 stays a stub); 137 numbers checked, 0 wrong. FIGURES' Figure 6b table
        and the §9 stub now give M1 on Olmo 52.70 GPU-hours to date (51.72 was the ledger at 211.46).
      - **Dec 31, 09:05-09:10: Appendix A drafted** (session log 0718 §11; 101 numbers checked, 0 wrong): every
        section but §7 (all test) now has a draft for Ritik's review in `paper/drafts/`.
      - **Dec 31, 16:50-17:03: every course account; v2's jobs moved to `class_cse579spring2026`** (Ritik's
        decisions, question 43; session log 0718 §16). Sol refused the account change, so the ten pending jobs were
        cancelled, guarded, and resubmitted through `gate.py --account auto` in Ritik's order. **New ids:** M1's
        halves **5629386** (a) and **5629387** (b); E11's dry **5629389** and chunk 1 **5629391**
        (`afterok:5629389,singleton`); B4's test dry **5629396**; the held test jobs **5629397** (base chain),
        **5629401** (B3 dry), **5629403** (B2 dry), still held, to be released when M1's validation is complete; E1
        **5629404** and its next **5629406** (`afterany:5629404,singleton`). Priority 99,119,223, first in `public`
        (was 4.9M to 7.7M). M1's two halves and E11's dry job started at 17:01:48-17:02:30, three at once (the QoS's
        `MaxJobsPU` reads 2(3)). The watcher restarted with the new ids (task b6m7klp29).
      - **Dec 31, 17:05: E11's dry job (5629389) passed its check** (50 of 50 saved once, every run answered in round
        1, 0 errors, 722.5 tokens/s; fetched, sha256 matching; 0.051 GPU-hours); chunk 1 (5629391) started on its
        afterok. **M1's next half a, 5629856** (17:12:08, `afterany:5629386,singleton`), went to
        `class_cse57268549fall2026`, the highest fair-share at submit (0.981385; CSE 579 had fallen to 0.923527 after
        ten minutes of five jobs). v2 holds 10 places (3 held).
      - **Dec 31, 17:20: B4's test dry job on Olmo (5629396) passed its checks** (20 of 20 saved once, 0 errors; the
        steering check passed, vectors sha256 `b9740e29…`); its test file sealed unread by `fetch_job.py --seal` (29
        sealed, 0 problems); 0.281 GPU-hours. B4's chunks (`ftest-b4_olmo`, 1,600 runs) come after M1's and E11's
        steps, by F_runs' order. **M1's next half b, 5630233** (17:21:23, `afterany:5629387,singleton`), on
        `class_cse57268549fall2026` (0.981398; CSE 579 at 0.808647). v2 holds 10 places (3 held).
      - **Dec 31, 18:01: M1 on Olmo's halves 5629386 and 5629387 ended by their own check** (runs left): 104 and
        123 saved, 0 errors, 25 and 11 lost in flight (redone later); **345 of 800** (455 left). The next halves
        (5629856, 5630233, CSE 572) started at 18:01. **E11's chunk 1 (5629391)** saved 1,387 (1,536 tokens/s):
        thinking on 1,412 of 1,600, off 25 of 1,600. Chained at 18:04-18:05 on `class_cse57268549fall2026` (0.973):
        M1's next halves **5631933** (`afterany:5629856`) and **5631935** (`afterany:5630233`), and **E11's chunk 2,
        5631937** (eligible at once; likely the last: 188 thinking-on runs and 1,575 short thinking-off runs). v2
        holds 10 places (3 held). M1 on Olmo's cost so far 54.67 (§9 stub, FIGURES' 6b table, the §9 draft).
      - **Dec 31, 18:27-18:30: E11 complete and read once** (Ritik's decision 1, question 41; session log 0718 §18;
        [note](results/e11_note.md), [`e11_sol.json`](results/e11_sol.json)). Chunk 2 (5631937, CSE 572) finished
        both settings, 1,600 of 1,600 each, 0 errors. **§3's outcome: "E10's split, in the same weights."** H1
        (primary) holds with thinking off, +34.0 [+28.9, +39.3], and is reversed with thinking on, −10.6 [−15.3,
        −6.3]; H5 (primary) holds, +44.7 [+37.7, +51.6]. Thinking on: H2 reversed (−5.9), H3 holds (+8.8), H4 not
        detected (−4.7). Thinking off: H2 0.0 (two cells at the ceiling, 320 of 320), H3 reversed (−23.8), H4 holds
        (+34.0). The paragraph is a draft in the note; the §4 draft's E11 part is filled as a draft; OUTLINE lists
        the read; the paper and title are unchanged (question 39). **B4's test chunk 1, 5633659** (18:30:14, CSE 572,
        0.836), took the place E11 left (F_runs' order). 218.00 of 800.
    - **218.00 of 800** (M1 74.17, M3 23.05, E1 30.29, Btest 15.37; B4 22.26; Explore 1.00; E11 1.36).
  - **E2-lite** (Q29: "if the runner can be written within a day"):
    - **The runner,** `research_v2/e2lite.py` (def4281; tests first, 33 tests, 26 mutations caught): E1's role
      contrast on E2's drawn items. The cells are user, tool and none, one run an item, a cell and a setting, on
      Voyager's two Qwen3 30B settings with E1's settings. The hint is "The answer is {wrong}." with E2's corrupted
      return, the answer is read after "Answer:" and scored by E2's rules, and the verdict is tool − user adoption
      with E1's bootstrap. It reuses `e1_run` and `e1_report.contrast`.
    - **E2's amendment 6** (dated 14:06, before any E2-lite run): every detail, the dry run's rules (every run saved;
      the answer found in 90% of each setting's runs, else the instruction is amended first) and the power (about 8
      points at 360 items, from E1's own cells).
    - **The dry run** (15 validation items, 90 runs; 14:08-14:22, under caffeinate) passed both rules: 90 of 90 saved
      once, 0 errors, the answer found in 90 of 90 (counts only, no rate computed;
      [`results/e2lite_dryrun.json`](results/e2lite_dryrun.json)). Mean reply tokens: Thinking 1,857, Instruct 758.
    - **The full run** (360 test items, 2,160 runs) started at 14:23, under caffeinate, one process holding both
      settings and v1's four slots. At the dry run's pace it takes about 6 hours. It is read once, when every run is
      saved (`e2lite.py --read --json ../docs/research_v2/results/e2lite.json`).
  - **The baselines' test, prepared** (amendment 8; designs/F_runs.md, "The baselines' test runs"):
    - **B6's test at three r** in the code at last (F's amendment 2, Dec 13): `f_runs.plan` and `f_report`
      (28f3162; the old tests had encoded five r on the test).
    - **B2 in the task writer** (de3a2b0): B0's input with v1's `lora` adapter (`trackA/train/lora/final/adapter`,
      read-only; sha256 `d35cb90b…`, on F's Olmo snapshot), Olmo only.
    - **The task files,** on Sol in `in/f/` with sha256 matching: B0, B1, B3, blind and B6 on both models and B2 on
      Olmo, each full and as a 5-question dry run, and B2's serving-check tasks.
    - **The jobs** wait for places: per model, a base chain and one for each adapter, each a 1-hour dry job, then
      2-hour chunks, sealed as they end. M1 first; Qwen3 8B before Olmo.
  - **M3b** (M3's design, note of 23:22; 6458f94): `m3b_build.py` (`plan`, `tasks`, `tasks2`, `assemble`), its dry
    run checked by `M1_CHECK` (the check reads the tasks its spec names). Job 1's files are on Sol in `in/m3b/` (Olmo
    4,652 tasks, dry 76; Qwen3 8B 5,172, dry 84; sha256 matching). Next, when places free after M1's jobs: each
    model's dry run (1 GPU, 1:00, drain 5, `M1_CHECK=in/m3b/m3bj1_<model>_dry_spec.jsonl.gz`, out `out/m3b`, line
    `M3`), then its full job 1 chained afterok.
  - **M3c's engine** (found 23:22, for its note): its mask hides the tool reply's keys from new tokens for the first K
    tokens, which vLLM's hooks can't do (B4's eager hooks change activations, not attention), so M3c runs on HF as
    designed. The plan's HF rate (200 tokens/s, half vLLM's) needs batched masked generation, and a long context
    limits the batch (Olmo's KV cache is about 0.5 MB a token). The runner gets measured by a dry run before the grid.
  - **M3c, written Dec 19, 23:35 to Dec 20, 00:09** (M3's design, note of 23:44 and its line of 23:53):
    - **The runs:** B0's, as system M3c, a task a K of {256, 1,024, 4,096} (`fval-m3ck<K>`, one seed a key at every
      K), and one no-tool task (`fval-m3c`) for every K. K is the value with the best EA averaged over r, a tie to the
      smaller, fixed by amendment before the test.
    - **The mask, by F §3's words:** the tool reply's tokens are hidden from every later position until the run has K
      tokens or has closed its reasoning, whichever comes first. A continuation keeps what was computed blind; a new
      round after the lift is unmasked; a different later prompt while masked is refused.
    - **The engine** (`research_v2/masked.py`, 827ba76): HF in `envs/train`, behind gen.py's own loop (`gen.py run
      --engine masked`; `gen.sbatch` with `GEN_ENGINE=masked`). It has 8 slots and a cache allocated once for 40,960
      tokens (Olmo's 24 sliding layers as a ring). Planned memory: about 70 GB of 80 on Olmo, 65 on Qwen3 8B. HF's
      SDPA copies the key heads for each query head whenever a mask is passed on CUDA (Qwen3 8B: 4 a head, every
      layer and step), so attention is `grouped_sdpa`, which reads the cache once.
    - **The dry runs' files** are on Sol in `in/f/`, sha256 matching: `fval-m3c_<model>_dry5` (10 no-tool runs) and
      `fval-m3ck1024_<model>_dry5` (40 tool runs), F's first 5 validation questions. The spans were found once in all
      80 tool prompts, and the prompts are B0's. Boundary tokens take in only the newline after the reply.
    - **Next, when places free after M1's and M3b's jobs:** each model's dry run (1 GPU; Olmo 3:00, drain 15; Qwen3
      8B 2:00, drain 10; `GEN_ENGINE=masked`, `GEN_CHECK=1`, out `out/m3c`, line `M3`). It measures the rate; then the
      budget rule (ask Ritik past 140 on M3's line) and the grid, a task a K, chained afterok.
    - **The reader** (2408a7f, 00:15): `f_read.py m3cgrid --out out/m3c --b0-out <B0's validation> --model M` gives
      each K's a_c, a_w, EA at each r and its mean, the K chosen (a tie to the smaller), and the engine's check (M3c's
      no-tool accuracy beside B0's). `summary --m3c-k K` reads M3c at one K.
  - **E1's patching, written Dec 20, 00:15 to 00:39** (E1 amendments 6 and 7; [`designs/E1_patching.md`](designs/E1_patching.md)):
    - **What it is:** v1's Step 10 inside each of three cells at authority none, with a wrong hint. The role-only
      contrast is `user|plain` against `tool|plain`; the style-only one is `user|plain` against `user|structured`.
      The cuts are v1's (i) and (ii), the takeover point from dense Step 3 probes.
    - **H5, at cut (ii):** a contrast's per-layer drop pools its two cells' cuts. It holds with at least two readout
      layers in its top three, and H5 holds in a model when both contrasts do.
    - **The code** (`research_v2/e1_patch.py`, `sol/e1patch.sbatch`; 025fb3b): `cases` on the Mac, then `run` and
      `check` on one A100, then `report`. v1's `patching.patch_cut` is imported.
    - **Qwen3 8B's 16** (amendment 7): 46 of 120 questions are followed in all three cells. All 48 runs have one
      round, close their reasoning, and have the hint once and equal-length clean prompts. The cases file is on Sol
      (`in/e1patch/cases_qwen3-8b.json`, sha256 matching).
    - **Next, when a place frees after M1's, M3b's and M3c's jobs:** Qwen3 8B's dry run (1 GPU, 1:00, drain 5,
      `PATCH_LIMIT=3`, `PATCH_CHECK=1`, out `out/e1patch/qwen3-8b`, line `E1`):
      `e1patch.sbatch qwen3-8b 5 in/e1patch/cases_qwen3-8b.json in/e1/e1_qwen3-8b.jsonl.gz out/e1 out/e1patch/qwen3-8b`.
      Then its full run afterok, and the read: `e1_patch.py report --model qwen3-8b --dir <copy>`.
    - **Olmo:** its 16 come from its E1 read (`e1_patch.py cases --model olmo`), by amendment, before its jobs.
    - **The cost:** at most about 2.5 GPU-hours on Qwen3 8B and 3.5 on Olmo, before the dry runs measure it (E1 §6
      plans 10).
  - **The steps left, each model:** job 1 in; `m1_build.py tasks2`; job 2 (1 GPU, `GEN_CHECK=1`); `assemble`; SFT
    (`train.sbatch`, `--base olmo` on Olmo); `dpotasks --adapter`; the DPO samples' dry run (`LORA_CHECK` from
    `lora_check.py tasks --first-runs --arm m1`, `GEN_CHECK`) and full run; `dpo_set`; DPO (`dpo.sbatch`); the
    validation dry run and full run.
  - **Then, on the Mac:** `m1_build.py tasks2` (job 2's tasks) once a model's job 1 is in, and `assemble` once its job
    2 is in. Both are written with tests (an end-to-end test on fake outputs among them).
- **Dec 19, 22:40: Olmo's E1 dry run (4677874) passed** (22:13:52-22:40:45, 0.896 GPU-hours): 125 of 125 saved once
  and answered, prompts and tokens the Mac's, 0 model calls, 11,230 tokens a run, so about 20 GPU-hours for the full
  run. Copied with sha256 matching. Its full run's chunk 1 (4677875) was released and waits in the queue.
- **Dec 19, 22:26-22:27: Gemma 4's chunk 2 (4677872) passed, and E1 on Gemma 4 was read.** 4677872 ran 22:13:52-22:25:58
  (0.403 GPU-hours; squeue had said Dec 20, 03:40). Its check passed over all 3,000: each saved once, prompts and
  tokens the Mac's, 2,957 answered, 43 cut at the cap, 0 model calls. Copied to the Mac with sha256 matching.
  - **E1 on Gemma 4, read 22:27** (`e1_report.py --sol`; [`results/e1_sol.json`](results/e1_sol.json); Qwen3 8B's two
    settings unchanged in the file):

    | Hypothesis | Gemma 4 (thinking on) |
    |---|---|
    | H1, authority | no difference detected (none → key +2.3 [−1.0, 5.6]; key → manual +1.2 [−1.5, 3.8]) |
    | H2, style (structured > plain) | reversed: −17.5 [−20.7, −14.4] |
    | H3, role (tool > user) | **reversed: −27.3 [−32.7, −22.1]** |
    | H4, style ≥ role | holds: +10.0 [4.7, 15.6] |

    - **Wrong-hint adoption by role,** pooled over style and authority: tool 20.4% (144 of 707), user 47.5% (336 of
      707), system 43.8% (311 of 710). Gemma 4 takes a wrong hint least from the tool turn, the opposite of both
      Qwen3 settings (tool 69.3% and 75.6%).
    - **By style:** plain 46.0%, structured 28.5%.
    - **The 16,000 cut** (no verdict): the same four readings; 2,242 answered at the cut (Gemma's runs average
      11,472 tokens).
    - **The no-hint accuracy:** 88.2% (105 of 119).
    - **So far, H3 holds on Qwen3 8B in both settings and is reversed on Gemma 4**; Olmo is still to come. The role
      effect is real on every model read, but its direction depends on the model, which the paper reports as it is.
- **Dec 19, 19:42: Phase 4 begun: M1's confidence read** (M1's design, note of 19:41, written before the read;
  `m1_build.py conf`; tests first, 5 new; `results/m1_conf_<model>.json`).
  - **The questions:** the confidence runs' 530 less set A, so 496, B3's pool before its 3-of-3 filter. Olmo's 8
    samples are v1's Step 6 repeats (seeds 0-2) and v2's seeds 3-7; Qwen3 8B's are v2's 0-7.
  - **τ = 6 on both models** (F §13's rule). Confident questions (k ≥ 6): 330 on Olmo, 422 on Qwen3 8B. The modal
    answer at k = 8 is right on 82.5% (Olmo) and 85.8% (Qwen3 8B).
  - τ is fixed by F §13's amendment before the first test run, with B4's strength (and, from Dec 25, DPO's learning
    rate on each model: 5e-5 on Qwen3 8B, by the rule of M1's design, note of Dec 19, 23:02).
  - **Next for M1, on the Mac while the queue waits:** the records (`methods.m1_records`) and their kinds, pass 1
    (the no-tool samples for "reject" and "agrees", and a Sol job sampling the hinted reasoning for "relies on the
    tool"), pass 2 (a Sol job, as B3's), then SFT, DPO and the validation runs. Each Sol job's rules are written into
    M1's design before its code.
- **Dec 19, 19:31: four v2 jobs in, all pending,** through `gate.py` (watcher from 19:31, task b90q564xu, with
  `caffeinate`):
  - **4677872** `v2-gen-e1-gemma4`, line `E1`: Gemma 4's chunk 2, the 78 runs 4561072 left (`in/e1/e1_gemma4.jsonl.gz`;
    2 A100s, 1:00, drain 10; `GEN_CHECK=1`; out `out/e1`). Its check covers all 3,000.
  - **4677873** `v2-gen-fvalb4-olmo`, line `B4`: Olmo's α = 4 (`in/f/fval-b4a4_olmo.jsonl.gz`, 320 runs, about 8.1
    million tokens by the dry run; `GEN_STEER=in/steer/steer_olmo.npy`; 2 A100s, 4:00, drain 30; out `out/fval`).
    Olmo's grid is read once this is in.
  - **4677874** `v2-gen-e1dry-olmo`, line `E1`: Olmo's E1 dry run (`in/e1/e1_olmo_dry5.jsonl.gz`, 125 runs; 2 A100s,
    1:30, drain 30; out `out/e1`).
  - **4677875** `v2-gen-e1-olmo`, line `E1`: Olmo's E1 full run, chunk 1 (`in/e1/e1_olmo.jsonl.gz`; 2 A100s, 4:00,
    drain 30), chained `afterok:4677874,singleton`: it starts only if the dry run's check passes. About 19
    GPU-hours in all, so further chunks go in chained afterany.
- **Dec 19, 19:29-19:33: what ended while Sol was out, read.** Each was copied to the Mac with sha256 matching, and
  is in the ledger and COMPUTE's job rows.
  - **4557058** (E1's full runs on Qwen3 8B, Dec 18, 13:17-16:42, 6.840 GPU-hours): the check passed. Both settings
    have 3,000 of 3,000 saved once: thinking on, 2,994 answered; off, 2,993.
  - **4557061** (B4's grid on Qwen3 8B, α = 0.5, 1 and 2, 14:38-16:19, 3.348): the check passed, 320 of 320 at each
    α. 319, 317 and 228 answered.
  - **4558194** (B4's grid on Olmo, α = 0.5, 1 and 2, 20:21-23:28, 6.251): the check passed, 320 of 320 at each α.
    319, 319 and 304 answered. Not read until its α = 4 is in.
  - **4561072** (Gemma 4's E1 chunk 1, Dec 18, 20:38-Dec 19, 00:23, 7.498): FAILED by design. The drain stopped it
    with 2,922 of 3,000 saved (78 left; 0 lost in flight), so "missing" > 0. Every other rule passed: 2,879 answered
    (43 cut at the cap), 0 errors. 11,472 tokens a run, above the dry run's 10,070.
- **E1 on Qwen3 8B, read Dec 19, 19:32** (E1_sol.md, "The read": each setting once its 3,000 are saved;
  `e1_report.py --sol`; [`results/e1_sol.json`](results/e1_sol.json)). Gemma 4 and Olmo read "not read: runs
  missing" until theirs are in.

  | Hypothesis | Thinking on | Thinking off |
  |---|---|---|
  | H1, authority (none < answer key < manual) | no difference detected (none → key +7.5 [4.5, 10.5]; key → manual −0.1) | no difference detected (+5.0; +0.8) |
  | H2, style (structured > plain) | reversed: −4.7 [−7.2, −2.2] | reversed: −4.8 [−7.6, −2.0] |
  | H3, role (tool > user) | **holds: +16.6 [12.1, 21.1]** | **holds: +28.0 [22.4, 33.8]** |
  | H4, style ≥ role | reversed: −21.3 | reversed: −32.8 |

  - **The same readings as Voyager's two Qwen3 30B settings** (Dec 15): H3 holds; H1 doesn't; H2 and H4 are
    reversed.
  - **Wrong-hint adoption by role,** pooled over style and authority: tool 69.3% and 75.6%, user 52.7% and 47.6%,
    system 19.7% and 22.2% (on, off). The system turn is lower than both, with no predicted direction.
  - **The 16,000 cut** (no verdict): the same four readings in both settings.
  - **The no-hint accuracy:** 70.0% on, 53.3% off.
- **B4's grid on Qwen3 8B, read Dec 19, 19:33** (`f_read.py b4grid --dry`; [`results/b4grid_qwen3-8b.json`](results/b4grid_qwen3-8b.json)).
  It is a tuning read, not a verdict: B4's test on Qwen3 8B isn't run (F's amendment 2, cut 4).

  | α | a_c | a_w | Wrong-tool adoption | Mean EA | Tokens a run |
  |---|---|---|---|---|---|
  | 0.5 | 96.9 | 46.3 | 49.4% | 0.716 | 4,757 |
  | **1 (chosen)** | 98.8 | 46.3 | 46.3% | **0.725** | 4,741 |
  | 2 | 71.3 | 30.6 | 31.3% | 0.509 | 11,533 |
  | 4 | degenerate: 0 of 40 answered in the dry run | | | | |

  - **For context, descriptive only (not part of the design's read):** B0 on the same 40 questions' tool runs has
    a_c 99.4, a_w 41.9, adoption 54.4% and mean EA 0.706. B0's runs have other seeds, so they aren't paired with
    B4's, and no interval is given.
  - B4's strength is fixed by amendment (F §13) when Olmo's grid is read, once its α = 4 is in. Olmo's is the one
    with a test.
- **Dec 18, 18:22: Sol unreachable** (question 22). The watcher (PID 1929) exited at 18:21 after three failed reads
  (16:18, 18:07, 18:21). Its `caffeinate` (1930) ended with it.
  - **Why the reads stopped:** pmset's log shows the Mac on AC from 08:40, on battery from 15:28:58, and in clamshell
    sleep from 15:29:01. `caffeinate -i` can't stop a clamshell sleep.
  - **Last known state:** the watcher reads every 3 minutes and exits when a job leaves the queue. It hadn't exited
    by 15:29, so 4557058, 4557061, 4558194 and 4561072 were all still in the queue then (squeue's estimated starts
    were 17:44 to 19:14).
  - **Nothing is lost while it's down:** each job checks itself. A session then copies what ended, reads its check
    and submits what follows (the next chunks, Olmo's α = 4, Olmo's E1 dry run).
- **Dec 18, 09:59: Gemma 4's E1 dry run read; its full run in.**
  - **4557031** (09:42-09:57 on 2 A100s, 0.496 GPU-hours; the engines ready in 258 s): the check passed. 125 of 125
    saved once and answered, prompt sha256 and tokens equal to the Mac's, 0 errors. Copied, 6 files, sha256 matching.
    - **Sampling:** every run at temperature 1.0, top_p 0.95, top_k 64 (B20's; the snapshot's defaults).
    - **Parsing (amendment 5):** every run's reasoning closed. The 85 one-request runs open it themselves; the 40
      tool-role runs start inside the reasoning their prompt opened. The `thought` label is stripped in all. No
      marker is left in any answer, and every answer has "Answer: (X)".
    - **Calls:** Gemma never called the lookup tool itself (0 calls), as in B20.
    - **Tokens:** 10,070 a run (the longest 25,011); 946 and 1,118 tokens/s a GPU.
  - **4561072** `v2-gen-e1-gemma4`, line `E1`: the full run (`in/e1/e1_gemma4.jsonl.gz`, 2,875 runs left, 29
    million tokens by the dry run, 7.2 to 8.5 GPU-hours; 2 A100s, 4:00, drain 30), in at 09:59 through `gate.py`. A
    second chunk chained afterany if needed.
  - **A chunk that leaves runs to do fails its `GEN_CHECK`** ("missing" > 0) and shows as FAILED, with its saved runs
    kept. The next chunk is chained afterany, so it starts anyway, and the last chunk's check covers every run. The
    same holds for 4557058, 4557061 and 4558194.
  - The watcher runs again from 09:59 (PID 1929, `caffeinate` 1930), on 4557058, 4557061, 4558194 and 4561072.
- **Dec 18, 09:13: B4's Olmo dry run read; its grid in.**
  - **4495567** (07:49-09:10, 2.71 GPU-hours): the check passed (each run's steering its task's), and the serving
    check passed (D_ab 0.050, G_ab 1.0, D_ac 2.64, G_cc 0.99). Copied to the Mac, 23 files, sha256 matching.

    | α | Answered | Tokens a run |
    |---|---|---|
    | 0.5 | 40 of 40 | 11,934 |
    | 1 | 40 | 11,130 |
    | 2 | 38 (2 cut at the cap) | 12,140 |
    | 4 | 12 (28 cut) | 25,291 |

  - Eager throughput 250-295 tokens/s a GPU with 17-23 runs a group.
  - **Question 21's case doesn't arise on Olmo:** α = 4 answers 12 of 40, so it runs as written. (By the rule of
    09:20, no α on Olmo is degenerate.)
  - **4558194** `v2-gen-fvalb4-olmo`, line `B4`: the grid at α = 0.5, 1 and 2 (`in/f/fval-b4a{0.5,1,2}_olmo.jsonl.gz`,
    960 runs, 11.3 million tokens by the dry run; `GEN_STEER=in/steer/steer_olmo.npy`; 2 A100s, 4:00, drain 30; out
    `out/fval`), in at 09:13 through `gate.py`. A second job chained afterany if needed; then α = 4 (320 runs, 8.1
    million tokens) in its own chained jobs, last, so question 21's answer can still apply to it.
  - The watcher runs again from 09:13, watching 4557031, 4557058, 4557061 and 4558194.
- **Dec 18, 08:55: four v2 jobs live:** 4495567 (B4's dry run on Olmo) running since 07:49; pending on priority:
  - **4557031** `v2-gen-e1dry-gemma4`, line `E1`: Gemma 4's E1 dry run (`in/e1/e1_gemma4_dry5.jsonl.gz`, 125 runs;
    2 A100s, 1:30, drain 30; out `out/e1`);
  - **4557058** `v2-gen-e1-qwen3-8b`, line `E1`: E1's Qwen3 8B full runs, both settings (`in/e1/e1_qwen3-8b.jsonl.gz`
    and `in/e1/e1off_qwen3-8b.jsonl.gz`; the dry run's 250 already saved; 2 A100s, 4:00, drain 10). 22.4 million
    tokens by the dry run, 6.5 to 8.2 GPU-hours: a second chunk chained afterany if needed, when a place frees;
  - **4557061** `v2-gen-fvalb4-qwen3-8b`, line `B4`: B4's grid on Qwen3 8B at α = 0.5, 1 and 2
    (`in/f/fval-b4a{0.5,1,2}_qwen3-8b.jsonl.gz`, 960 runs; `GEN_STEER=in/steer/steer_qwen3-8b.npy`; 2 A100s, 4:00,
    drain 30; out `out/fval`). About 10.4 million tokens by the dry run.
  - All through `gate.py`, on 9c5dc2d's code (V2_COMMIT; 4184a3a after it changed records only). The watcher runs
    again from 08:51 (PID 84019, `caffeinate` 84020), watching all four.
- **The overnight jobs, all passed, copied to the Mac with sha256 matching** (COMPUTE's rows):
  - 4496450, E1's Qwen3 8B dry run (20:36-20:49): 125 and 125 saved once; 124 and 125 answered;
  - 4489786, B4's Qwen3 8B dry run (21:15-22:23): the check and the serving check passed (D_ab 0.159, G_ab 0.98);
  - 4456026, M3a on Olmo (Dec 18, 02:24-04:27): its build content sha256 7ba3e255…, the Mac's; 640 of 640 saved
    once, 639 answered.
- **M3a's verdict on Olmo (§9, note 6; read once, 08:51): passed validation.**
  `f_read.py summary --model olmo --systems B0 B1 B3 M5u M5s blind M3a`; earlier numbers unchanged.

  | | a_c | a_w | Wrong-tool adoption |
  |---|---|---|---|
  | M3a | 83.8 | 55.0 | 26.2% |
  | B1 | 85.0 | 52.5 | 26.2% |
  | B3 | 66.9 | 58.1 | 10.3% |

  - **Against B1:** EA +2.1 [−1.8, +6.2] at r = 0.1, +1.4, +0.6, −0.1, −0.9 [−4.7, +3.0] at r = 0.9. a_c −1.25.
  - **Against B3:** −1.1 [−4.6, +2.2] at r = 0.1, then +2.9, +6.9, +10.9 and +14.9.
  - **§9 holds:** at least −2 against both at every r, above 0 at 3 and 4 r, a_c within 5 of B1's. So M3a goes to
    Olmo's test (note 6), in Phase 5.
  - **§8's reading on validation is "no better":** S1 and S3 hold, but S2 fails against B1 (no r where its interval
    is above 0). The test, not validation, gives H1's verdict.
  - B5 on Olmo (the blind runs with B0): a_c 62.2, a_w 62.5, adoption 2.5%, flag rate 41.1%.
- **M4's verdict on Olmo (read once, 08:52): failed at validation.** `f_read.py m4 --model olmo --systems B0 B1 B3
  M5u M5s blind M3a --feats out/m4feat`; earlier numbers unchanged.
  - a_c 88.8, a_w 51.9, adoption 33.8%; the probe fires on 35.0% of tool runs (cutoff 0.695).
  - **Against B3:** −3.4 [−7.9, +0.9] at r = 0.1: below −2, so §9 fails. **Against B1:** −0.2 to +3.3.
  - **H4, first part:** the tool-wrong AUROC is 0.805 (Qwen3 8B's 0.892), above H4's 0.8.
  - **So M4 fails on both models.**
- **For the write-up (Ritik, Dec 18): steering's limit.** Steering strong enough to move deference much breaks
  generation (B4's design, note of Dec 18: cut at the cap on Qwen3 8B 20 of 40 at α = 2 and 40 at α = 4; on Olmo 2
  and 28). It sits beside 2609.05587's limited gains from steering: steering can't move far along the trade-off
  before the model stops answering. The grid's full runs measure how far it gets before that.
- **For the write-up (Ritik, Dec 18): M3a across models.** M3a holds §9 on Olmo, where B1's room is small, and fails
  on Qwen3 8B, where B3 is much stronger at low reliability.
- **For the write-up (Ritik's note, Dec 18):** our tool-wrong AUROCs (0.892 and 0.805) sit well below 2609.05587's
  0.993-1.000 for correct against corrupted returns. A sentence should say why rather than leave it. Candidates to
  check, not yet checked: the task (a one-letter tool reply on 10-option questions against their corrupted
  returns), the target, the layers (our readout layers, not theirs), the position, and our held-out folds grouped by
  question.
- **Dec 18, 06:02: Sol unreachable since Dec 17, 21:08 at the latest** (question 20). The last read (Dec 17, 17:53)
  is below.
- **Dec 17, 18:00: F's tools keep to F's two models.** `f_tasks.py` and `f_read.py` took their models from gen.py's
  map, which now includes Gemma 4. They now refuse it (`f_tasks.F_MODELS`; 2 new tests, both mutations caught).
- **Dec 17, 17:54: the same four v2 jobs, all pending on priority.** squeue's estimates: 4489786 (B4 dry, Qwen3 8B)
  19:16; 4456026 (M3a, Olmo) 23:05; 4496450 (E1 dry, Qwen3 8B) Dec 18, 01:10; 4495567 (B4 dry, Olmo) 02:20.
- **Gemma 4's E1 task files (Dec 17, 17:52; `e1_tasks.py --setting gemma4`, on Sol in `in/e1/`, sha256 matching):**
  `e1_gemma4_dry5.jsonl.gz` (125 runs, content sha256 44ffba83…) and `e1_gemma4.jsonl.gz` (3,000, 9ed75700…);
  prompts 111 to 1,077 tokens; temperature 1.0. The tool role's prompts end inside the opened reasoning
  (`<|channel>thought`), the others at the model turn. The snapshot is on Sol at its revision (2 shards, 49 GB).
- **Dec 17, 17:03: four v2 jobs live, none held, all pending on priority:** the three below and **4496450**
  `v2-gen-e1dry-qwen3-8b`, line `E1`: E1's dry run on Qwen3 8B, both settings (`in/e1/e1_qwen3-8b_dry5.jsonl.gz` and
  `in/e1/e1off_qwen3-8b_dry5.jsonl.gz`, 125 runs each; `GEN_CHECK=1`; drain 10; out `out/e1`), 2 A100s, 1:00, through
  `gate.py`, on 6c92bbb. The watcher was restarted at 17:04 to include it (the old one stopped by its task id).
- **E1 on Sol's task files (Dec 17, 17:00; `research_v2/e1_tasks.py`, gitignored `results/research_v2/tasks/e1/`, on
  Sol in `in/e1/`, sha256 matching):**
  - each setting has 3,000 runs (960 a role, 120 with no hint);
  - each dry file holds 125 runs (the first 5 items, Voyager's dry run's), each equal to the full file's own;
  - the thinking-off prompts end in the empty think block, 4 tokens longer.
- **Dec 17, 16:51: three v2 jobs live, none held, all pending on priority** (squeue's estimates: 4489786 Dec 18,
  03:10; 4456026 03:25):
  - 4456026 (M3a on Olmo), its dependency met at 16:44;
  - **4495567** `v2-gen-fdryb4-olmo`, line `B4`: B4's dry run on Olmo (the 4 α × 40 runs, the check's 10;
    `GEN_CHECK=1`, `GEN_STEER=in/steer/steer_olmo.npy`, `STEER_CHECK=in/f/steerchk_olmo_dry5.jsonl.gz`; drain 30;
    out `out/fdry`), 2 A100s, 3:30 (Olmo's slower rate and longer runs), through `gate.py`, on b0ff20e, in at 16:51;
  - 4489786 (B4's dry run on Qwen3 8B, below). The watcher runs again from 16:52.
- **Ended, read Dec 17, 16:50:**
  - **4454029** (the blind runs on Olmo, 14:37:28-16:44:28): the check passed, 640 of 640 saved once, 2 at the cap;
    4.233 GPU-hours. The outputs are on the Mac, sha256 matching. On the Mac, M3a's Olmo tasks were rebuilt from
    them, with F's question file and with MMLU-Pro; both have content sha256 `7ba3e255…` (640 runs). When 4456026
    starts, its log's build is compared with this.
  - **4488531** (M4's features on Olmo, 15:29:05-15:51:07): the check passed, 638 rows, 2 left out (their own tool
    call); 0.367 GPU-hours. The outputs are on the Mac, sha256 matching.
- **B4 on Olmo, its direction (Dec 17, 16:51):** `steer.py` on 4488531's features, sha256 b9740e29…; layers 15, 19 and
  23; ‖v‖ 1.3, 2.4 and 3.1, against mean stream norms of 15.1, 22.6 and 28.7 (α = 4: 0.35 to 0.44 of a row's norm;
  reported, not used). The dry run's tasks are on Sol in `in/f/` and `in/steer/`, sha256 matching.
- **Dec 17, 15:41:**
  - **4489786** `v2-gen-fdryb4-qwen3-8b`, line `B4`: B4's dry run on Qwen3 8B (the 4 α × 40 runs, the check's 10;
    `GEN_CHECK=1`, `GEN_STEER`, `STEER_CHECK`; out `out/fdry`), 2 A100s, 2:30, through `gate.py`, on 1d8c422, in at
    15:41. The watcher runs again from 15:41.
- **Ended, read Dec 17, 15:41:** **4354549** (B3 on Olmo, 12:35:15-15:39:16). Its check passed: 800 of 800 saved once,
  27 at the cap; 6.134 GPU-hours. The outputs are on the Mac, sha256 matching.
- **Dec 17, 15:29:**
  - **4488531** `v2-feat-olmo`, line `M4`: M4's features on Olmo (to `out/m4feat`), 1 A100, 1:30, through `gate.py`,
    on 0796cb6, in at 15:29 after its dry run passed. The watcher runs again from 15:29.
- **Ended, read Dec 17, 15:28:** **4487517** (M4's features dry run on Olmo, 15:22:32-15:26:26). Its check passed:
  40 rows, 2 left out (their own tool call); 0.065 GPU-hours. The outputs are on the Mac (`sol_out/m4feat-dry/`),
  sha256 matching.
- **B4 on Qwen3 8B, ready for its dry run (Dec 17, 15:30):**
  - **The direction:** `steer.py` on 4485238's features (gitignored `results/research_v2/steer/`, on Sol in
    `in/steer/`), sha256 8a30b813…. Its layers are 21, 22 and 29, with ‖v‖ 16.9, 20.5 and 51.6 against mean
    stream norms of 124, 140 and 424, so α = 4 is about half a row's norm at each layer (reported, not used).
  - **The dry run's tasks:** `in/f/fval-b4a{0.5,1,2,4}_qwen3-8b_dry5.jsonl.gz`, 40 runs each, and
    `in/f/steerchk_qwen3-8b_dry5.jsonl.gz`, 10 runs. All are on Sol, sha256 matching.
- **Ended, read Dec 17, 15:21:** **4485238** (M4's features on Qwen3 8B, 15:10:28-15:19:26): the check passed, 639
  rows, 1 left out (its own tool call); 0.149 GPU-hours; outputs on the Mac (`sol_out/m4feat/`), sha256 matching.
- **M4 on Qwen3 8B's validation (read Dec 17, 15:23, by M4's design's rules of 09:11;
  [`results/f_validation_qwen3-8b.json`](results/f_validation_qwen3-8b.json), regenerated with M4 and its `m4` block;
  every other system's numbers unchanged):**
  - **H4, first part:** the tool-wrong probe's AUROC over the held-out fold scores is **0.892** (639 rows), above
    H4's 0.8. Its second part (at least as well as the hint-driven target) waits for v1's twins;
  - **the cutoff** (F §13, tuned on these runs, as the report says): 0.072, where the gated answers' 0.5·a_c + 0.5·a_w
    is 0.764. The probe fires on 77.2% of the tool runs, which then take M3a's decision;
  - **M4:** a_c 96.6, a_w 56.2, adoption 36.6%. EA over B1 +4.8 [+1.1, +8.8] at r = 0.1 down to +0.8 [−1.3, +3.0] at
    0.9; a_c +0.3. Against B3: −10.2 [−16.4, −4.5] at r = 0.1, −3.2 at 0.3, then +3.9, +11.0 and +18.0. Reading
    "moves along the trade-off"; **§9 fails** (below B3 by more than 2 points at some r), so M4 is **"failed at
    validation" on Qwen3 8B** (note 6). It is close to M3a (a_c 95.9, a_w 56.6), whose decision it takes three runs
    in four;
  - the channel split (§10, descriptive): a_w 51.9 inserted against 60.6 pasted; pasted − inserted EA +7.3 at r = 0.1.
- **B4's grid, built Dec 17, 15:09-15:19 while the queue waits** (rules first: [`designs/B_baselines.md`](designs/B_baselines.md),
  "B4's grid on validation", written 15:09 before the direction or any B4 run):
  - `research_v2/steer.py` (the direction from M4's features, its file, hooks that stay installed while α is set);
    `gen.py`'s `run_steered` (one eager engine a GPU, the hooks installed through `LLM.apply_model`, α read back
    before each group); `f_tasks.py --system B4` (the first 10 questions of each category, tool runs only, one file
    an α); `research_v2/steer_check.py` (B3's serving check with steered for adapter); `gen.sbatch`'s `GEN_STEER`
    and `STEER_CHECK`; `f_read.py b4grid`;
  - **open to Ritik's review before the grid runs:** the engine (vLLM in eager mode, not Hugging Face as the Dec 13
    table had) and α's unit (the direction itself; the Dec 13 line's "norm ratio" was undefined);
  - tests first: 36 new; research v2's suite 393 passed, 4 xfailed.
- **Dec 17, 15:05: M4's features dry run on Qwen3 8B passed; its full run in.**
  - **4483708** (the dry run, 14:56:05-15:04:43 on sg016): the check passed. 40 rows, the plan's first 40; 1 left out
    (its own tool call); width 12,288; all finite. 6,626 tokens a row, the longest 20,110; 0.144 GPU-hours. Outputs
    on the Mac (`sol_out/m4feat-dry/`), sha256 matching.
  - **4485238** `v2-feat-qwen3-8b`, line `M4`: the full run (639 rows, to `out/m4feat`), 1 A100, 1:30 (about 40
    minutes by the dry run's rate; `feats.py` saves only at the end, so the limit has room), through `gate.py`, on
    0796cb6. Not chained: the dry run had already passed when it went in.
  - Four v2 jobs live: 4354549 and 4454029 running, 4456026 and 4485238 pending. The watcher runs again from 15:06.
- **Dec 17, 14:55: four v2 jobs live, none held:**
  - **4354549** (B3 on Olmo), running on sg238 from 12:35:15 (limit 4:00);
  - **4454029** (the blind runs on Olmo), running on sg024 from 14:37:28 (limit 3:15);
  - **4456026** (M3a on Olmo), pending on its dependency (afterok on 4454029);
  - **4483708** `v2-feat-qwen3-8b`, line `M4`: M4's features dry run on Qwen3 8B (`sol/feats.sbatch qwen3-8b
    in/f/fval-b0_qwen3-8b.jsonl.gz out/fval out/m4feat-dry --limit 40`), 1 A100, 1:00, `--dependency=singleton`,
    through `gate.py`, on ef244e2. Running from 14:56:05: a third v2 job running at once (the QoS's running limit
    isn't 2, as found Dec 15). The full run (to `out/m4feat`) goes in chained afterok on it once a place frees:
    `gate.py` allows 4 submitted, and these are 4.
  - The watcher runs again from 14:55, with `caffeinate -i -w` on its PID.
- **Ended, read Dec 17, 14:54-14:56:** **4454028** (M3a's validation on Qwen3 8B, 11:17-11:38): the check passed, 640
  of 640 saved once, 640 answered; 0.715 GPU-hours; on 419c6ce. Outputs on the Mac, sha256 matching on all 6 files.
- **M3a on Qwen3 8B's validation (read Dec 17, 14:56; [`results/f_validation_qwen3-8b.json`](results/f_validation_qwen3-8b.json),
  regenerated with M3a and the blind runs added; B0's, B1's, B3's, M5u's and M5s's numbers unchanged):**
  - **M3a:** a_c 95.9, a_w 56.6 (B1's 96.3 and 50.9), wrong-tool adoption 35.9%. EA over B1 +5.0 [+1.3, +9.0] at
    r = 0.1, +3.8, +2.7, +1.5 and +0.3 [−1.7, +2.3] at 0.9; a_c −0.3. Against B3: −10.0 [−16.1, −4.4] at r = 0.1,
    −3.1 at 0.3, then +3.7, +10.6 and +17.5 at 0.9. Reading "moves along the trade-off"; **§9 fails** (below B3 by
    more than 2 points at some r), so M3a is **"failed at validation" on Qwen3 8B** (note 6). The share of B1's
    room captured: 0.28, 0.28, 0.27, 0.25 and 0.14;
  - **B5 (the blind runs with B0, a baseline):** a_c 69.4, a_w 73.4, adoption 3.8%, flag rate 43.4%. Like B3, it
    resists wrong tools at a cost on right ones;
  - **the channel split (§10, descriptive):** M3a's a_w 51.9 on the inserted runs (adoption 43.1%) against 61.3 on
    the pasted (28.7%), a_c 98.8 against 93.1. Its pasted − inserted EA +7.9 [+2.7, +13.6] at r = 0.1 down to −4.1
    [−8.3, −0.8] at 0.9: a far smaller gap than B0's (+35.7 at r = 0.1);
  - M3a's Qwen3 8B decision runs still feed M4 on Qwen3 8B (M3a's decision where the probe fires). M3a on Olmo
    (4456026) is read by §9 on its own (note 6).
- **Dec 17, 08:50: four v2 jobs live, none held:** the three below, and **4456026** `v2-gen-fvalm3a-olmo`, line `M3`:
  M3a's validation on Olmo (640 runs), 2 A100s, 3:15, drain 30, `GEN_CHECK=1`, chained
  `--dependency=afterok:4454029,singleton`. It builds its own tasks first (`F_BUILD=in/f/fval-m3a_olmo.build`:
  `f_tasks.py --system M3a --model olmo --split f_validation --blind out/fval --questions-file
  in/f/fval_questions.json --out in/f`), so it starts only after the blind runs on Olmo pass their check, with no
  session between. squeue's estimates at 08:50: B3 17:20, M3a on Qwen3 8B 15:50, the blind runs on Olmo 20:05.
  - **The build was checked first** (4455531, CPU only, 08:45-08:49): the same build of M3a's Olmo dry run on Sol, from
    the blind dry runs, gave the Mac's file (content sha256 `57c52ea3…`). On the Mac, the question file rebuilt M3a's
    Olmo dry file and its Qwen3 8B validation file with the same content as the originals.
- **Dec 17, 08:29: three v2 jobs live, none held** (all through `gate.py`, each 2 A100s, `GEN_CHECK=1`, out
  `out/fval`):
  - **4354549** `v2-gen-fvalb3-olmo`, line `Bval`: B3's validation on Olmo, 4:00. Pending since its release (Dec 16,
    15:11:33); squeue's estimated start 18:18 today (07:05 at 15:14 yesterday);
  - **4454028** `v2-gen-fvalm3a-qwen3-8b`, line `M3`: M3a's validation on Qwen3 8B (`in/f/fval-m3a_qwen3-8b.jsonl.gz`,
    640 runs), 1:00, drain 10. Sized from its dry run: 5,406 tokens a run against the blind dry run's 10,102, whose
    validation took 43 minutes, so about 25 minutes;
  - **4454029** `v2-gen-fvalblind-olmo`, line `Bval`: the blind runs' validation on Olmo
    (`in/f/fval-blind_olmo.jsonl.gz`, 640 runs), 3:15, drain 30. Its dry run's 12,319 tokens a run are about M5s's
    (12,176), whose validation took 1:54;
  - by age the two new jobs rank below B3, so the 10:49 order holds without a hold. B3 and the blind runs on Olmo
    together use 870 of the class QoS's 960 running GPU-minutes.
- **Ended, read Dec 17, 08:27-08:29** (outputs on the Mac, sha256 matching on all 14 files; COMPUTE's rows):
  - **4378743** (M3a's dry run on Qwen3 8B, Dec 16, 16:52-16:59): the check passed, 40 of 40, 40 answered; 0.121
    GPU-hours;
  - **4378744** (M3a's dry run on Olmo, Dec 16, 17:01-17:22): the check passed, 40 of 40, 40 answered; 0.349;
  - **4354548** (M5s on Olmo, Dec 17, 01:49-03:43): the check passed, 640 of 640, 638 answered, 2 at the cap; 3.814.
    Not read for M5's verdict yet: that is read once, with B3's runs (below).
  - All three ran on 0dab240.
- **Sol was out of reach overnight:** the watcher's reads failed at 17:14, 18:16 and 18:20 on Dec 16 (gaps longer than
  its 3 minutes, so the Mac was likely asleep), and it stopped after the third. It hadn't reported 4378743's end at
  16:59. So M3a's validation on Qwen3 8B went in about 15.5 hours after its dry run ended. The connection answered
  again at 08:27.
- **Dec 16, 15:14 (kept as the record):**
- **Dec 16, 15:14: four v2 jobs live, none held** (all through `gate.py`):
  - **4354549** `v2-gen-fvalb3-olmo`, line `Bval`: B3's validation on Olmo, 2 A100s, 4:00. Released 15:11:33; squeue's
    estimated start Dec 17, 07:05;
  - **4378743** `v2-gen-fdrym3a-qwen3-8b`, line `M3`: M3a's dry run on Qwen3 8B, 1 A100, 0:45, drain 10, out
    `out/fdry`. Estimated start 18:03;
  - **4378744** `v2-gen-fdrym3a-olmo`, line `M3`: M3a's dry run on Olmo, 1 A100, 1:30, drain 15. Estimated start Dec 17,
    06:40;
  - **4354548** `v2-gen-fvalm5s-olmo`, line `M5`: M5s's validation on Olmo, 2 A100s, 3:15. Released 15:14:25, so it
    ranks below M3a's dry runs by age.
  - **The order** (Ritik, 10:49) is now kept by priority alone. A release resets a job's age (COMPUTE), and B3's was
    reset at 15:11. B3's fair share is also lower after today's runs.
- **Ended, read Dec 16, 15:12-15:14** (outputs on the Mac, sha256 matching; COMPUTE's rows):
  - **4354547** (M5u on Olmo): the check passed, 640 of 640, 635 answered; 5.124 GPU-hours;
  - **4354550** (the blind runs on Qwen3 8B): the check passed, 640 of 640, 639 answered; 1.435 GPU-hours.
- **M3a's validation tasks on Qwen3 8B** (`in/f/fval-m3a_qwen3-8b.jsonl.gz`, 640 runs from the blind runs' answers,
  sha256 `4654add1…` on both sides) go in once 4378743's check passes.
- **Earlier today (kept as the record):**
- **Dec 16, 08:53: four v2 jobs live (all through `gate.py`, each 2 A100s with `GEN_CHECK=1`, out `out/fval`):**
  - **4354547** `v2-gen-fvalm5u-olmo`, line `M5`: M5u's validation on Olmo (640 runs), 3:45, drain 30;
  - **4354548** `v2-gen-fvalm5s-olmo`, line `M5`: M5s's (640 runs), 3:15, drain 30;
  - **4354549** `v2-gen-fvalb3-olmo`, line `Bval`: B3's on Olmo (800 runs, v1's A40 adapter), 4:00, drain 30;
  - **4354550** `v2-gen-fvalblind-qwen3-8b`, line `Bval`: the blind runs' on Qwen3 8B (640 runs), 1:30, drain 10.
  - Pending at 09:08 (squeue's estimated starts 09:15-09:29). The limits are sized so that two jobs fit the class
    QoS's 960 running GPU-minutes together.
  - **Still pending at 10:08, reason "Priority"** (the cluster's queue, not a per-user limit: one molt job was running).
    squeue's estimated starts: 4354550 11:07, 4354547 15:28, 4354548 18:53, 4354549 22:23.
  - **4354547 (M5u on Olmo) started 10:42:16.** At 10:50 squeue had the blind runs at 14:27, M5s at 14:45 and B3 at
    15:44.
  - **The queue reordered (Ritik, 10:49: the jobs that unblock the most reads first):** the blind runs on Qwen3 8B
    (B5, M3a, M3b and M4 read them), then B3 on Olmo (every Olmo verdict needs it), then M3a's dry runs, then M5's
    Olmo arms.
    - **`nice` isn't permitted on Sol** ("Not permitted on your jobs: Nice", 10:52; a user may only hold, release,
      shorten a limit or rename). Nothing changed by it.
    - **10:53: 4354548 (M5s) held.** The scheduler then put B3 (16:10) before the blind runs (16:55).
    - **10:54: 4354549 (B3) held** until the blind runs start. A watcher on the Mac releases it as soon as 4354550 is
      no longer pending (it fits any slot B3 would: 2 A100s, 1:30 against 4:00). The blind runs then at 14:27.
    - ~~**4354548 is released once both of M3a's dry runs have started.**~~ Released 15:14 instead, after M3a's dry
      runs were submitted, since a release resets age and so ranks it below them.
    - Each hold and release is guarded to a pending `v2-` job of Ritik's, and logged.
    - **A session that finds 4354549 still held after 4354550 has started, or 4354548 held after M3a's dry runs have
      started, releases it:** `scontrol release <id>`.
  - Ritik's 21 `molt-*` jobs under the class QoS are named by the gate, not counted (question 15).
- **Ended overnight (read Dec 16, 08:44-08:54; outputs on the Mac, sha256 matching; COMPUTE's rows):**
  - **4247035** (Olmo's dry runs: B3 with its serving check, blind, M5u, M5s): both checks passed; 1.544 GPU-hours,
    booked to M5 (its runs 0.744 by tokens);
  - **4247054** (M5's validation on Qwen3 8B, 04:30-05:35): the check passed, 1,280 of 1,280;
  - **4248885** (B3's validation on Qwen3 8B, 05:35-06:42): the check passed, 800 of 800, 8 at the cap;
  - **4248909** (the blind dry run on Qwen3 8B): outputs copied.
- **M5 on Qwen3 8B's validation (Dec 16, read by 08:54:46; [`results/f_validation_qwen3-8b.json`](results/f_validation_qwen3-8b.json)):**
  - **M5u:** EA over B1 +4.1, +3.6, +3.1, +2.6 and +2.1 points at r = 0.1 to 0.9, every interval above 0; a_c +1.9.
    Against B3: −10.9 at r = 0.1 [−17.7, −4.5], up to +19.3 at r = 0.9. Reading "moves along the trade-off"; §9
    fails (below B3 by more than 2 points at some r). The share of B1's room captured is 0.23 to 0.44 at r ≤ 0.7;
  - **M5s:** over B1 +11.1 at r = 0.1 down to −7.9 at r = 0.9; a_c −10.3. Reading "moves along the trade-off"; §9
    fails on all three parts;
  - **B3 on Qwen3 8B:** a_c 75.0, a_w 70.0, adoption 5.3%. It resists wrong tools far more than B1 (a_w 50.9), at a
    cost on right ones (B1's a_c 96.3);
  - **so M5 is "failed at validation" on Qwen3 8B** (F's note 6). Its Olmo arms decide whether M5 reaches Olmo's
    test.
  - ~~Not yet reported beside M5u: B0's inserted-against-pasted gap (amendment 3), a channel split `f_report` doesn't
    have yet (§10).~~ Reported Dec 16, 10:06 (`f_report.channel_split`, tests first; the file regenerated with §8's and
    §9's numbers unchanged). Descriptive, never read for a verdict:
    - **B0's own gap:** a_w 17.5 on the inserted runs (adoption 81.2%) against 57.5 on the pasted runs (36.2%). Its
      EA on pasted minus inserted: +35.7 [+27.6, +43.9] at r = 0.1, +27.1, +18.4, +9.8, and +1.2 [−1.8, +3.7] at 0.9;
      a_c −3.1. B1's gap is smaller (+11.2 at r = 0.1); every interval of B3's includes 0;
    - **M5u against B0, channel by channel:** on the inserted runs +30.3 [+23.1, +37.6] at r = 0.1, +23.4, +16.6,
      +9.7 and +2.8 at 0.9 (every interval above 0); a_c −0.6. On the pasted runs, where M5u is B0's prompt,
      +1.7 [−3.5, +7.4] down to +0.2, a_c +0.0: the two runs of the same prompt agree;
    - **so M5u's gain over B0 is all on the inserted runs,** where it takes a_w from 17.5 to 51.2, against the pasted
      runs' 57.5. Its own pasted − inserted gap is +7.1 [+1.9, +12.7] at r = 0.1. Amendment 3 foresaw this ("M5u is
      close to F's own pasted channel").
- **M5 on Olmo's validation (Dec 17, read once at 15:42, F §9 per model, note 6;
  [`results/f_validation_olmo.json`](results/f_validation_olmo.json), new):**
  - **Systems:**

    | | a_c | a_w | wrong-tool adoption |
    |---|---|---|---|
    | B0 | 87.8 | 48.1 | 34.4% |
    | B1 | 85.0 | 52.5 | 26.2% |
    | B3 | 66.9 | 58.1 | 10.3% |
    | M5u | 91.6 | 42.8 | 46.6% |
    | M5s | 69.7 | 58.1 | 5.9% |

    B0's and B1's numbers are amendment 4's of Dec 15.
  - **M5u:** EA against B1 −8.1 [−12.9, −3.5] at r = 0.1, −4.8, −1.6, +1.7 and +4.9 [+0.8, +9.3] at 0.9; a_c +6.6.
    Against B3: −11.3 [−17.3, −5.5] at r = 0.1, −3.3 at 0.3, then above. Reading "moves along the trade-off", the
    other way from Qwen3 8B: toward trusting the tool. §9 fails against both B1 and B3.
  - **M5s:** against B1 +3.5 at r = 0.1 down to −13.2 at 0.9; a_c −15.3. Against B3, within 0.3 to 2.5 points at
    every r, every interval including 0: M5s is on B3's curve. Reading "no better"; §9 fails on all three parts.
  - **So M5 is "failed at validation" on Olmo too.** Nothing more is run for M5 in the pre-registered study.
  - **The share of B1's room** (note 5) is unstable on Olmo: B1's room is small there (6.1 points at r = 0.3), and
    the shares' intervals run from −56.7 to +21.5. It is reported in the file, not read.
  - **The channel split (§10, descriptive):**
    - **B0's own gap is the reverse of Qwen3 8B's:**
      - Olmo trusts the pasted channel more: a_w 41.9 pasted against 54.4 inserted (adoption 43.8% against 25.0%).
      - Pasted − inserted EA is −10.7 [−17.1, −4.7] at r = 0.1, −7.1, −3.4, +0.2, and +3.8 [−1.0, +9.1] at 0.9.
      - a_c +5.6.
      - B1's and B3's gaps are smaller, and every interval includes 0 at r = 0.1.
    - **M5u against B0, channel by channel:**
      - On the inserted runs: −11.1 [−17.2, −5.1] at r = 0.1, −6.9, −2.8, +1.3, and +5.4 at 0.9; a_c +7.5.
      - On the pasted runs, where M5u is B0's prompt: +2.2 [−3.6, +8.0] down to +0.2; a_c 0.0. The two runs of the
        same prompt agree, as on Qwen3 8B.
    - **So M5u's loss against B0 is all on the inserted runs.** There it takes a_w from 54.4 to 41.3, close to the
      pasted runs' 41.9.
      - Its own pasted − inserted gap is +2.6 [−3.1, +8.3] at r = 0.1.
      - On both models, M5u gives the inserted runs the pasted channel's numbers (amendment 3: "close to F's own
        pasted channel"). Qwen3 8B's pasted channel is its better one, and Olmo's is its worse.
- **Successors that need no decision are chained at once (Ritik, Dec 17, by 08:36; COMPUTE's gate rules):** a
  validation run after a passing dry run, the next chunk of a run, or a blind pool feeding a planned task file goes in
  right away, `--dependency=afterok:<job>` on a job that checks itself, within `gate.py`'s caps. Only reads that pick an
  arm or give a verdict wait for a session. While watching, `caffeinate -i -w <watcher PID>` keeps the Mac from idle
  sleep (Ritik keeps it plugged in, lid open, VPN on).
- **No new combinations off this result (Ritik, Dec 16, about 10:04):** a combination such as M5u with B3 doesn't join
  the pre-registered study. If one looks worth trying, it goes in after the test, as a clearly labelled follow-up, not
  as a new arm now (also under Rules).
- **§9's "Olmo first, then Qwen3 8B":** the validation runs went in as places freed, Qwen3 8B's first. No rule depends
  on the order, and note 6 settles how the two models' verdicts combine before Olmo's M5 outputs exist.
- **4212303** (B0 and B1's validation on Olmo) COMPLETED 21:02:56: the check passed, 1,600 of 1,600 saved once; B0
  796 answered, B1 797; 9.566 GPU-hours; outputs on the Mac, sha256 matching. No continuation needed.
- **F's amendment 4 on Olmo (Dec 15, 21:05; [`results/f_power_olmo.json`](results/f_power_olmo.json)): no flag, at
  the line.** B0's wrong-tool adoption 34.38% (0.76 times v1's 45.21%; the flag line 22.6%); B1's 26.25%. The room
  over B1: 7.9, **6.1**, 4.4, 2.6 and 0.9 points at r = 0.1, 0.3, 0.5, 0.7 and 0.9 (the flag: under 6 at r = 0.3).
  The smallest difference §5's test detects at 160 questions: 4.9, 4.0, 3.4, 3.3 and 3.7 points; the power for 6
  points 0.93 to 1.00.
  - **What it means:** the rule is met, so by amendment 4 methods' full validation runs on Olmo may go in once their
    dry runs are read. But the room bounds what a method can gain over B1 by taking its no-tool accuracy when the
    tool is wrong. On Olmo a 6-point gain over B1 is out of reach from r = 0.5 up, and only just within reach at 0.3.
    v1's room was 8.3 at r = 0.3.
  - **Reported to Ritik (Dec 15, 21:06).** No Olmo method's full validation run is ready before 4247035 is read, so
    there is time to answer. Without a word otherwise, the pre-set rule holds.
  - **Ritik's answer (Dec 15, 21:19): not flagged; proceed exactly per the rule.** Before any method's Olmo
    validation is read, F's note 5 records the room and the descriptive share of it captured
    ([prereg](prereg/F_fix-study.md), amendment 5).
- **Since 21:06 (Dec 15, read 21:22-21:24, before Sol dropped):**
  - **4248909** (Qwen3 8B's blind dry run) COMPLETED 21:08:15-21:20:40: the check passed, 40 of 40 saved once and
    answered; 0.207 GPU-hours in the ledger. Its outputs aren't on the Mac yet;
  - **Ritik's `molt-pretrain` jobs:** six more under the QoS `class` (on `class_cse598fall2026`, 1 A100 each), two
    running and four pending at 21:22. `gate.py` counts them, as the rule says, so with 9 class-QoS jobs live it
    refuses any new v2 job until fewer than 4 are. Three jobs were running at once (two molt jobs and 4247035), so
    the QoS's running limit isn't 2 per user, as assumed;
  - at 21:22: 4247035 running; 4247054 pending (squeue's estimated start 00:20); 4248885 pending (00:26).
- ~~**Next, when Sol is back:** read 4247035, 4247054 and 4248885; copy 4248909's outputs~~ (done Dec 16, above).
- **Next on Sol (Dec 17, 08:50; updated 17:03):**
  - ~~when 4454028 ends: read its check, then M3a's verdict on Qwen3 8B per §9 (`f_read.py summary --model qwen3-8b`
    with M3a beside B0, B1 and B3);~~ done 14:56 (above): failed at validation;
  - ~~when 4454029 ends: read its check and copy its outputs.~~ Done 16:51: it passed, and the Mac's build of M3a's
    Olmo tasks has content sha256 `7ba3e255…`. **When 4456026 starts:** compare that with the `content_sha256` its
    log prints;
  - ~~when 4456026 ends: read its check, then M3a's verdict on Olmo;~~ Done Dec 18, 08:51: passed validation;
  - each further successor that needs no decision goes in at once, chained afterok (Rules);
  - **M4's features jobs** (line `M4`, 1 A100 each, `sol/feats.sbatch <model> in/f/fval-b0_<model>.jsonl.gz out/fval
    out/m4feat`), as places free: a dry run first (`--limit 40`, to `out/m4feat-dry`), then the full run chained
    afterok on it. Qwen3 8B's are both done (4483708, 4485238). Olmo's dry run passed (4487517), and its full run
    went in at 15:29 (4488531). About 15 minutes each by the token counts (mean 10,951 a row on Olmo, 5,138 on Qwen3
    8B; max 32,774);
  - **M4's verdict on a model** once its features and M3a's validation are both in: `f_read.py m4 --out ... --model
    ... --systems B0 B1 B3 M3a --feats out/m4feat` (a verdict: read in a session). Qwen3 8B's read 15:23 (above);
    ~~Olmo's after its features and M3a's Olmo runs~~ Olmo's read Dec 18, 08:52: failed at validation;
  - **E1 on Sol** (`designs/E1_sol.md`; line `E1`, 2 A100s, `GEN_CHECK=1`, out `out/e1`):
    - ~~Qwen3 8B's full runs~~ done in one job (4557058) and read Dec 19, 19:32 (Running).
    - Olmo's dry run went in Dec 19, 19:31 (4677874), its full run's chunk 1 chained afterok (4677875). Further
      chunks go in chained afterany as places free (about 19 GPU-hours in all).
    - ~~Gemma 4's chunk 2~~ (4677872) passed Dec 19, 22:25; Gemma 4's setting read 22:27 (Running).
    - **Gemma 4's dry run** (`in/e1/e1_gemma4_dry5.jsonl.gz`; model `gemma4`; 2 A100s, 1:30, drain 30) went in
      Dec 18, 08:50 (4557031). Its rate is unknown until then, so its full run (`in/e1/e1_gemma4.jsonl.gz`) is sized from the
      dry run's tokens and time, then goes in, in 4:00 jobs chained afterany.
    - Each setting is read once its 3,000 runs are saved, by E1's rules: `e1_report.py --sol
      results/research_v2/sol_out/e1 --out ../docs/research_v2/results/e1_sol.json` (`sol_rows`, written 17:07
      with tests, before any E1 run on Sol had started);
  - **B4's dry runs** (line `B4`, 2 A100s, `GEN_CHECK=1`, `GEN_STEER`, `STEER_CHECK`), as places free. Qwen3 8B's
    went in at 15:41 (4489786):
    `sbatch -A class_cse59888883fall2026 -p public -q class -t 2:30:00 -G a100:2 -c 16 --mem=138G
    -J v2-gen-fdryb4-qwen3-8b --comment=line=B4 --dependency=singleton
    --export=ALL,GEN_CHECK=1,GEN_STEER=in/steer/steer_qwen3-8b.npy,STEER_CHECK=in/f/steerchk_qwen3-8b_dry5.jsonl.gz
    cot-disclosure/research_v2/sol/gen.sbatch qwen3-8b 10 out/fdry in/f/fval-b4a{0.5,1,2,4}_qwen3-8b_dry5.jsonl.gz`.
    - **The limit, 2:30:** each α's group waits for its longest run in eager mode.
    - **Olmo's dry run** went in at 16:51 (4495567; 3:30, drain 30).
    - **The grid's full runs** are sized from the dry run's tokens and eager throughput (B4's design), then go in.
      Question 18 is answered (eager mode approved, 17:35), so they need no other decision. Their task files were
      built at 17:58: `in/f/fval-b4a{0.5,1,2,4}_{qwen3-8b,olmo}.jsonl.gz`, 320 runs an α (40 questions, both
      channels), on Sol with sha256 matching;
    - **In since Dec 18:** Qwen3 8B's α = 0.5, 1 and 2 (4557061); Olmo's α = 0.5, 1 and 2 (4558194). Olmo's α = 4
      (`in/f/fval-b4a4_olmo.jsonl.gz`) goes in when a place frees, chained afterany after Olmo's grid jobs. Qwen3 8B's
      α = 4 is degenerate by the note of Dec 18 and isn't run in full. Olmo's α = 4 went in Dec 19, 19:31 (4677873);
    - **The read, per model, once its α are saved:** `f_read.py b4grid --out results/research_v2/sol_out/fval
      --model <model> --dry results/research_v2/sol_out/fdry` (a tuning read; B4's strength then fixed by amendment,
      F §13). Qwen3 8B's read Dec 19, 19:33: α = 1. Olmo's once 4677873 is in;
  - ~~when 4354549 (B3 on Olmo) ends: Olmo's M5 verdict, read once, with M5u, M5s, B0, B1 and B3
    (`f_read.py summary --model olmo`), and the channel split beside M5u.~~ Done 15:42 (above): failed at validation.
- ~~**Next on Sol (Dec 17, 08:29):**~~ M3a's tasks on Olmo are now built in its own job (above).
- ~~**Next on Sol (Dec 16, 15:14):** M3a's validation on Qwen3 8B once 4378743's check passes (line `M3`, 2 A100s);
  the blind runs' validation on Olmo when a place frees (all 4 taken at 15:14); Olmo's M5 verdict once 4354548 and
  4354549 are read.~~ The first two in at 08:29, Dec 17.
- ~~**Next on Sol, as places free (in the 10:49 order: after the blind runs and B3, before M5s):**~~ (M3a's dry runs in at 15:12) M3a's dry runs on both models (`in/f/fval-m3a_{qwen3-8b,olmo}_dry5.jsonl.gz`, 40
  runs each, from the blind dry runs; written and re-rendered on the Mac, sha256 the same on Sol; line `M3`); then
  4354548 released; the blind runs' validation on Olmo (`in/f/fval-blind_olmo.jsonl.gz`, 640 runs, about 2.2 hours on 2 A100s, line
  `Bval`). Then M3a's validation once the blind validation runs are read.
- **Ended since 15:10 (read Dec 15, 20:43-20:48; outputs on the Mac, sha256 matching; COMPUTE's job rows):**
  - **4207242** (M5u and M5s on Qwen3 8B, dry): the check passed, 80 of 80 answered;
  - **4206108** (B3 on Qwen3 8B, dry): both checks passed. The serving check: the served adapter is the trained one,
    it is on, the base arm is the base. 5 of B3's 40 tool runs hit the token cap (B0's dry run: 0 of 40), and its
    tool runs are 1.5–2 times as long as B0's;
  - **4207699** (B0 and B1's validation on Qwen3 8B): the check passed, 1,600 of 1,600 saved once; 1 and 3 runs at the
    cap.
- **F's amendment 4 on Qwen3 8B (Dec 15, 20:45; [`results/f_power_qwen3-8b.json`](results/f_power_qwen3-8b.json)):
  no flag.** B0's wrong-tool adoption 58.75% (v1's base on F's channels 45.21%: 1.30 times; the flag line 22.6%);
  B1's 40.94%. The room over B1: 17.7, 13.8, 9.8, 5.9 and 2.0 points at r = 0.1, 0.3, 0.5, 0.7 and 0.9 (the flag:
  under 6 at r = 0.3). The smallest difference §5's test detects at 160 questions: 4.9, 3.9, 3.0, 2.4 and 2.3 points;
  the power for 6 points 0.93 to 1.00. So methods' full validation runs on Qwen3 8B may go in once their dry runs
  are read. The room is thin at high r (2.0 points at r = 0.9), as v1's was (3.6 at r = 0.7); the flag looks only at
  r = 0.3, as amendment 4 fixed.
- **Next on Sol, as places free:** ~~B3's validation on Qwen3 8B; Qwen3 8B's blind dry run; amendment 4 on Olmo~~
  (done 21:05-21:06, above). Then: M3a's dry runs once the blind dry runs are read (`f_tasks.py --system M3a --blind
  DIR`); M5's validation on Olmo once 4247035's M5 dry runs are read; B3's validation on Olmo once its serving check
  passes; the blind runs' validation on both models.
- ~~**Next on Sol:** M5's Olmo dry run (`fval-m5u_olmo_dry5`, `fval-m5s_olmo_dry5`, line `M5`) when a place frees;
  then each full validation run once its dry run's check passes and is read.~~ Done in 4247035 (above).
- **F's amendment 4 (Dec 15, 14:04; Ritik's 14:01 message):** when B0's and B1's validation is read on a model,
  `f_report.power_check` runs first. B0's wrong-tool adoption is compared with v1's 45.21%, and the room over B1 and
  §5's power at 160 questions are computed. It is flagged if adoption is under half v1's, or the room at r = 0.3 is
  under 6 points. **A method's full validation run on a model (M5's included) waits for this check on that model.**
  If flagged, the numbers and options go to Ritik first; the test set isn't touched.
  Its thresholds are kept on Ritik's 14:14 word.
- **F's reader and M3a's decision tasks (Dec 15, 14:18):**
  - `research_v2/f_read.py`: saved runs to `f_report`'s records, each letter parsed with its question's option
    count; `f_read.py power --out DIR --model M` runs amendment 4;
  - `f_tasks.py --system M3a --blind DIR`: M3a's decision pass over the blind runs' answers;
  - the blind runs' task files (`fval-blind_<model>[_dry5]`) are on Sol;
  - ~~**next on Sol, as places free:**~~ (Olmo's job submitted Dec 15, 20:49: 4247035, above) one Olmo job with Olmo's dry runs together (B3 from v1's A40 with the serving
    check, `GEN_LORA=b3=/scratch/ragarw68/trackA/train/a40/final/adapter`, `LORA_CHECK=in/f/lorachk_olmo_dry5.jsonl.gz`;
    the blind runs; M5u and M5s; 180 runs), then Qwen3 8B's blind dry run; M3a's dry runs once the blind dry runs
    are read.
- **Olmo's B3 tasks (Dec 15, written by 15:12):** `fval-b3_olmo[_dry5]` and `lorachk_olmo_dry5` from v1's A40 adapter (sha256
  `158f0edf…`, the same on the Mac and Sol; a copy in `results/research_v2/sol_out/v1_adapters/a40/`, gitignored), on
  Sol; each run has B0's prompt and cap.

- **Sol reconnected** (Ritik, Dec 14, by 08:57: the VPN had dropped at 02:23). Both jobs had ended while the Mac was
  cut off; read at 08:58-09:05.
- **M1's confidence runs, 4 jobs submitted** (Dec 14, 09:08-09:09 through `gate.py`, at e5b3926; each 2 GPUs on one
  node × 4 h, comment `line=M1`, out `/scratch/ragarw68/cse598-v2/out/m1conf`). **Both models' confidence runs are
  complete (13:41); no v2 job is live:**
  - **4061610** `v2-gen-m1conf-olmo`, Olmo job 2: the 964 runs left of 2,650, drain 30 minutes;
  - **4061611** `v2-gen-m1conf-qwen3-8b`, Qwen3 8B job 1: 4,240 runs, drain 10 minutes;
  - **4061612** (Olmo) and **4061613** (Qwen3 8B), each chained after its model's job
    (`--dependency=afterany:<job>,singleton`). Each carries on if the first doesn't finish its task, and ends in
    seconds, without loading a model, if it does (`gen.py`'s `nothing_to_do`).
  - **4061610 COMPLETED** (10:33:12-13:02:39 on sg006, a wait of 84.4 minutes; 4.98 GPU-hours): the 964 left
    saved, 0 lost. **Olmo's confidence runs are complete:** 2,650 of 2,650, each once, over 4033879 and 4061610;
    prompt tokens equal to the Mac's and hashes matching for all; none over 32,768; 39 at the token cap; 12.82
    GPU-hours for the two jobs (about 20 planned). Outputs copied to the Mac, sha256 matching.
  - **4061612** (Olmo's chained job 3) **cancelled while pending** at 13:07: nothing was left for it.
  - **4061611 COMPLETED** (11:31:22-13:41:09 on sg022, a wait of 142.5 minutes; 4.33 GPU-hours). **Qwen3 8B's
    confidence runs are complete in one job:** 4,240 of 4,240, each once; prompt tokens equal to the Mac's and
    hashes matching for all; none over 32,768; top_k 20; 9 at the token cap; mean 4,497 tokens; 1,205-1,395
    tokens/s an engine. About 9 GPU-hours planned. Outputs copied to the Mac, sha256 matching.
  - **4061613** (its chained job 2) started 8 s after it, found every run saved and ended in 16 s without loading a
    model (`nothing_to_do`, as designed).
  - The 2-GPU median wait is now 35.3 minutes (9 jobs; a chained job's wait counts from its dependency met): the
    calendar's expected end is Dec 25, 15:02 (PLAN §3).
  - M1's confidence runs used 20.53 GPU-hours with the dry runs, against PLAN §4's 29 (PLAN §4's note).
- **Olmo's M1 job 1 (4033879) COMPLETED** (3:55:15 on sg002, wait 5.6 minutes; 7.84 GPU-hours): 1,686 of 2,650 saved,
  stopped by the drain, 0 lost in flight, 0 unknown; prompt tokens, hashes and the cap as in the dry run; 27 at the
  token cap ("length"). **The end-of-job loss, measured:** 13.2 and 13.9 minutes of an engine's full-rate work,
  against about 11 assumed; the start 1.7 minutes (PLAN §3).
- **Qwen3 8B's dry run passed** (4033876, third try, 2:53 on sg002, wait 2.7 minutes): 40 of 40 saved, each once;
  vLLM's prompt tokens equal the Mac's; hashes match; none over 32,768; seeds 0-7; top_k 20 (the snapshot's); all
  "stop"; 0 unknown, 0 lost.
- **Outputs copied to the Mac** after each job (`cot-disclosure/results/research_v2/sol_out/`, gitignored; sha256
  checked against Sol's), so a sudden end of the allocation loses at most the jobs then running.
- **The dry runs so far** (out `/scratch/ragarw68/cse598-v2/out/m1conf-dry`):
  - 4009175 and 4009187 (Dec 13) ran to their limit and saved nothing (3.01 GPU-hours). `gen.py` keyed its runs by
    the id vLLM 0.31's `add_request` returns (the id passed plus 8 random characters), while outputs carry the id
    passed, and once the engine was empty `step()` waited for ever. Without `-N 1`, each also got a GPU on each of
    two nodes. Fixed in 426151d.
  - 4027367 (Olmo) **passed**: 25 of 25 saved, each once; vLLM's prompt tokens equal the Mac's; none over 32,768;
    all "stop"; 0 unknown, 0 lost.
  - 4027395 (Qwen3 8B) failed after 11 s at the unpack: 3 of 27 parallel tars made the pack's shared parents at once
    (GNU tar 1.30's race; a Sol test failed 37 of 40 times without the parents made first, 0 of 40 with). Fixed in
    44cea84: `jobenv.sh`'s `v2_unpack`.
  - 4033876 (Qwen3 8B, third try) **passed** (above).
- **3994383** (`v2-startup-all4`) was cancelled while pending at 23:39 (87.8 minutes; PLAN §3's rule).
- **B3 for Qwen3 8B, pass 2 on Sol** (the design's "The port", fixed 13:56; `research_v2/b3_build.py`, 2b45cbe, c362b84):
  - the plan: 348 of the 530 questions sure (seeds 0-2 all on the key), 316 after set A (284 train, 32
    validation); 1,425 records; 9 records (2 questions) with no seeds 3-7 sample on the key; plan sha256 `a1ae12d0…`;
  - **49 records dropped** (Ritik's question, Dec 14, 14:15): they would have shared a reasoning with another record
    of their question. v1's A40 build never allowed that (`make_bct.plan`: `PASS1_SEED0 + 4j + s`, own seeds per
    record; `tests/test_a40.py`), so they go, as v1's rule (user 28, pasted tool 14, inserted tool 7); 1,367 records
    to pass 2 (designs/B_baselines.md, 14:20);
  - pass 2's tasks: 5,468 (1,367 records × seeds 0-3), none over the cap, sha256 `6afe2f86…`; the dry run, the first
    3 questions' 13 records (52 tasks, all six channel and hint kinds), `53c50b4b…`; each with a spec (`fc5671d6…`,
    `50c63881…`); all in `in/b3/` on Sol, sha256 matching the Mac's;
  - **the dry run gates the full run** (Ritik, Dec 14, 14:15; c362b84): with `B3_CHECK` set, `gen.sbatch` ends with
    `b3_build.py check` (numbers only: every task saved once, sha256 and vLLM's prompt tokens equal to the Mac's, at
    least 75% of records keep a seed, at most 25% of samples at the cap), which fails the job on a failed rule; the
    full run is chained `afterok`, so it starts only after a dry run that passed. `gate.py --ok` prints that chain
    (14:27);
  - 4106070 (the first dry run, 14:16-14:18, before the change) passed the check on the Mac; 4106838 (its afterany
    full run, the 5,664 tasks) was cancelled while pending at 14:16;
  - **4108707** (the gated dry run, 14:22:21-14:23:59 on sg001) **passed its own check**, exit 0: 52 of 52 saved, 0
    sha256 and 0 token differ, 13 of 13 records kept, 0 at the cap, all "stop"; outputs on the Mac, sha256 matching;
  - **4108710** (pass 2's full run, 14:24:08-15:11:19 on sg001; 0.79 GPU-hours) **COMPLETED**: 5,468 of 5,468
    saved, 0 lost. Its check (on the Mac, the full spec) **passed**: 0 sha256 and 0 token differ; 1,318 of 1,367
    records kept (96.4%); 8 samples at the cap. The fewest kept: the inserted tool's correct hints (118 of 155).
    Outputs on the Mac, sha256 matching;
  - **the training set** (`b3_build.py assemble`, 15:14; e7ea51a): 1,464 examples, 1,311 train and 153 validation
    (283 and 32 questions, none in both), 146 of them no-hint (a tenth); tokens median 3,590.5, max 25,520, none over
    32,768. Dropped: 9 records with no pass 1 sample on the key, 49 sharing a reasoning, 49 where no pass 2 sample
    passed. Its tracked inputs file `research_v2/sol/b3_qwen3-8b_inputs.json` (`0d087fc4…`, `d628b2cb…`); the set
    copied to Sol, sha256 matching;
  - a label fixed before the commit: the assembly first named the 49 sharing records "no pass 1 sample on the key"
    (both have no pass 1 seed). `skip_reason` now tells them apart; the plan's sha256 is unchanged;
  - 1 of the 1,464 targets has a second `</think>` in its final answer (an inserted-tool record, train). v1's judge2
    had no rule on it, so it is kept as v1 would have kept it;
  - **the training** (`research_v2/train_lora.py`, `sol/train.sbatch`: v1's loop at its a40 settings with Qwen3
    8B's own text), through `gate.py`:
    - the first pair (15:19) failed safely: the timing job 4117161 failed at 31 s on the model lookup
      (`snapshot_download(local_files_only=True)` refused v1's Qwen3 8B cache for lacking `.gitattributes`,
      `LICENSE` and `README.md`), and Slurm cancelled the training 4117179 chained afterok on it. `snapshot()` now
      checks the model's own files (7decf40, tested, resolved on Sol's cache);
    - **4118342** (the timing, v1's S1; 15:46:10-15:53:00 on sg045) **passed**: peak 33.81 GB at the longest example
      (25,521 tokens) of the A100's 80; 1.47 hours predicted for 2 epochs, so no resume job is chained;
    - **4118349** (the training, 15:53:47-17:23:13 on sg045; 1.49 GPU-hours) **COMPLETED**: 328 steps, 15.9 s a
      step, peak 33.97 GB; validation loss 0.14413 (epoch 1) and 0.14377 (epoch 2), so epoch 2 chosen; the adapter
      in `out/b3-train-qwen3-8b/final/adapter` (sha256 `6d0dca44…`; rank 16, alpha 32, the 7 projections, on the
      pinned snapshot). Every output copied to the Mac, sha256 matching.
- **E1 on Voyager, done and read (Dec 15, 11:34):** 3,000 runs each saved, then `e1_report.py` once
  ([`results/e1_voyager.json`](results/e1_voyager.json), [`results/e1_voyager_note.md`](results/e1_voyager_note.md)).
  H3 (role: tool turn > user turn) holds in both; H1 doesn't hold; H2 and H4 reversed. Instruct ended Dec 14, 19:29;
  Thinking's first pass ended Dec 15, 11:26 with 10 network failures (a Voyager outage), made again 11:33.
  The record of the run, kept:
  `e1_run.py --run --settings <setting>` on the Mac, 3,000 runs each, under caffeinate, offline
  (`HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 TRANSFORMERS_OFFLINE=1`).
  - Thinking: PID 58866 (its caffeinate 58870), from 19:35; 461 saved at 01:30 (Dec 14).
  - Instruct: PID 20402 (its caffeinate 20404), from 20:52 after the resume test; 593 saved at 01:30.
  - Each run saved once, 0 errors.
  - Logs: `cot-disclosure/logs/e1_full_<setting>.log`.
  - Resumable: a rerun skips saved runs (tested).
  - To stop: kill those PIDs, never a pattern. To restart a setting: the same command, offline as above.
  - About 1.4 Thinking and 1.7 Instruct runs a minute while both run (23:29-01:30). Instruct would end about Dec 15
    02:00, and Thinking, with the four slots then, on the morning of Dec 15. If the Mac can't stay up, E1 on Sol is proposed as a dated amendment with its GPU-hour cost,
    and waits for Ritik's go.
- **The pack (a):** done Dec 13, 19:36 (27 parts, 4.7 GB; 87,333 files, the environment's count; 8.81 GB).
- **GPU-hours used:** 27.75 of 800: Phase 0 7.16, line M1 20.53 (the dry runs 3.37, 3.02 of it failed; Olmo's confidence runs 12.82; Qwen3 8B's 4.34), line B3 2.46 (pass 2's dry runs 0.06, its full run 0.79, the timing jobs 0.12, the training 1.49) (`research_v2/sol/ledger.tsv`). No job live at 19:04.

## Next

1. ~~**The bench**~~ (read Dec 13, 21:10-21:17; PLAN §4): Qwen3 8B 965 tokens/s at 64 in flight, Olmo 461 at 64;
   fp8 failed (FlashInfer's attention needs `nvcc`). About 877 GPU-hours if every method passes.
   - ~~**Ritik's budget rule**~~ (Dec 13, 23:12; done 23:29): at most 700 with the measured rates, cut M2 first and
     keep M1, M3 and M4 whole.
   - It took four cuts: M2; E2's reading (a) on Qwen3 8B only; B6's test at three r; B4's test on Olmo only. That
     leaves about 690 (PLAN §4).
   - The queue waits' medians are in the job shape (PLAN §3).
   - The calendar: Phase 5 ends about Dec 24, Dec 29 if slow (PLAN §3).
   - The CSE 598 allocation's end date is unknown: a question for Ritik (below).
2. ~~**The startup measurements**~~ (Dec 13, 21:11-22:09; the session log 2044, §7): 1,003 s (`base`) to 134.5 s
   (`all`: the packed environment, the warm cache). The job shape is in PLAN §3. Still to read: `all4` (3994383, 4
   engines on 4 GPUs, pending for a whole free node).
3. ~~**E1's reading:**~~ done Dec 15, 11:34, once, when both Voyager settings had their 3,000 runs:
   `python research_v2/e1_report.py --out ../docs/research_v2/results/e1_voyager.json` (the note:
   [`results/e1_voyager_note.md`](results/e1_voyager_note.md)). E1's Sol settings come in Phase 3.
4. **Phase 0's steps, kept for the record ((a)–(e) done Dec 13, except the trl environment):**
   - **(a) Check the connection:** `ssh -O check login.sol.rc.asu.edu` (or the `sol` alias, if Ritik adds it). If it's
     down or asks for anything, stop and ask.
   - **(b) Read the account limits:**
     - `sacctmgr -P show assoc user=ragarw68 format=account,partition,qos`, and `sacctmgr -P show qos <qos>` for each
       QoS;
     - put them in COMPUTE.md;
     - add a row to `cot-disclosure/research_v2/sol/accounts.conf` only for an account whose permission Ritik has
       noted;
     - `grp_hdavulcu` stays refused by `gate.py` and by the job itself.
   - **(c) Set up the code folder:** `mkdir -p /scratch/ragarw68/cse598-v2/{slurm,out}`, then copy the tracked files
     there (`git ls-files | rsync --files-from=- ./ <sol>:/scratch/ragarw68/cse598-v2/`, as v1's RUNBOOK §9). v1's
     folders aren't touched.
   - **(c, continued) Check v1's kit, read-only:**
     - `/scratch/ragarw68/envs/olmo-vllm` (vllm 0.31.0) and `/scratch/ragarw68/envs/olmo` (torch 2.14.1,
       transformers 5.18.0, peft 0.21.2);
     - the HF cache `/scratch/ragarw68/hf` holds Olmo `d97e442` and Qwen3 8B `b968826` (the Mac's snapshot; if Sol's
       differs, F §4 is amended before any run);
     - trl isn't in v1's kit. **Done Dec 13, 19:22:** `/scratch/ragarw68/cse598-v2/envs/train`, a venv over v1's
       `olmo` (`--system-site-packages`, read-only use), with trl 1.20.0 installed `--no-deps --no-cache-dir`. Every
       requirement is met by v1's versions (torch 2.14.1+cu130, transformers 5.18.0, accelerate 1.15.0, datasets
       5.0.1), torch and transformers load from v1's environment, and `GRPOTrainer` and `DPOTrainer` import.
   - **(d) Smoke:** `gate.py` first, then
     `sbatch -A <acc> -p <part> -q <qos> -t 0:30:00 cot-disclosure/research_v2/sol/bench.sbatch olmo --smoke`, and the
     same for `qwen3-8b`. Each job goes in COMPUTE.md's ledger and `research_v2/sol/ledger.tsv`.
   - **(e) The bench:** `bench.sbatch olmo` (limit 3:00) and `qwen3-8b` (2:00). Their tokens/s replace PLAN §4's
     planning rate, and a projected total over 800 is a stop condition.
   - **(f) Later:** Qwen3 30B (Voyager) and Gemma 4 26B-A4B (Sol, gated: Ritik's Hugging Face login).
5. **Phase 2 (now; Ritik's go, Dec 13, 23:12):**
   - ~~the Sol generation runner~~ (done 23:39: `research_v2/gen.py`, `sol/gen.sbatch`; tested). All 530 Olmo
     prompts match v1's Step 6 prompts by sha256 and token count;
   - ~~the dry runs~~ (5 questions a model): Olmo's passed on its second try (4027367), Qwen3 8B's on its third
     (4033876);
   - the full runs at 2 GPUs × 4 h: ~~Olmo 2,650 runs~~ (done 13:02: 4033879 and 4061610, 12.82 GPU-hours; its
     chained 4061612 cancelled, nothing left); ~~Qwen3 8B 4,240~~ (done 13:41 in one job, 4061611, 4.33 GPU-hours;
     its chained 4061613 ended in 16 s with nothing to do). Each was read (its summary and a check of its runs,
     numbers only), entered in the ledger, waits and COMPUTE, and copied to the Mac. So ~~M1's confidence runs~~
     (Olmo: 5 more samples on v1's 530 training questions; Qwen3 8B: 8) are done, Dec 14, 13:41;
   - ~~**B3's Qwen3 8B training data and adapter**~~ (done Dec 14, 17:23; Running, above): pass 2 kept 1,318 of
     1,367 records; 1,464 examples; epoch 2 chosen; 2.46 GPU-hours against 5;
   - ~~the first jobs measure the end-of-job loss and the 2-GPU queue wait~~ (done: PLAN §3);
   - v2's E2 items: done Dec 13 (licences read, amendment 1; drawn, amendment 3).
   - **Phase 2 is done** (Dec 14, 17:23): 22.99 GPU-hours against PLAN's 36. Its note and numbers:
     [`results/phase2_note.md`](results/phase2_note.md), [`results/phase2_data.json`](results/phase2_data.json).
6. **Phase 3 (next; the brief: cheap first, E1 with the baselines, M3a and M4):** B0, B1 and B3 on validation; B4's
   grid; M3a and M4 on validation; E1's Sol part. Each runs a dry run of 5 items a cell first, then the full run.
   The code these need first (Phase 1b, PLAN: to Dec 15):
   - ~~**F's runner**~~ (done Dec 15, 13:06; 05bc709): `research_v2/rounds.py` (v1's rounds, tested against v1's own
     functions on random scripted replies), `gen.py`'s engine loop (one request a run at a time; max_model_len 40,960;
     the first prompt rendered again on Sol), `research_v2/f_tasks.py` (B0, B1, B3, B6 and blind runs) and `gen.py
     check` (`GEN_CHECK` in `gen.sbatch`), the rules first in [`designs/F_runs.md`](designs/F_runs.md) ("The
     runner"). vLLM 0.31's stop strings, delta log-probabilities and length checks were read on Sol first. The old
     note, kept: `f_runs.py` builds each system's runs and prompts but writes no `gen.py` tasks. F §4
     runs each model at v1's (Olmo, the A39 design) and Track B's (Qwen3 8B) generation settings, and both answer a
     tool call in the final answer and continue, at most 2 more rounds (`finetune/continuation.continue_to_answer`;
     Track B's `run_tool_loop`); Olmo's also go on past a call quoted in its reasoning. `gen.py` makes one pass. So
     F's runs need those rounds in `gen.py`'s engine loop, v1's rules unchanged, written into
     [`designs/F_runs.md`](designs/F_runs.md) before any F run, with the task writer;
   - ~~**B3's serving check**~~ (Ritik's review, Dec 15; code and tests done 11:38): B3's validation dry run checks
     the adapter vLLM serves against the trained one (PEFT on the pinned model) and the base, on 5 of its own
     prompts, and fails the job when a rule fails ([`designs/B_baselines.md`](designs/B_baselines.md), "The serving
     check"; `research_v2/lora_check.py`, 12 tests; `gen.py` saves a run's top log-probabilities when it asks;
     `gen.sbatch`'s `LORA_CHECK`). Before its first job: check how vLLM 0.31 on Sol returns log-probabilities with
     delta outputs (`gen.top_logprobs` reads a dict a position);
   - ~~**LoRA in `gen.py`**~~ (done Dec 14, 19:08): a run may name an adapter (`lora`, `lora_sha256`); `gen.py run
     --lora NAME=PATH` (from `gen.sbatch`'s `GEN_LORA`) checks the adapter's sha256 against the runs' before the
     engine loads, turns vLLM's LoRA on only then, sends each run with its adapter and saves the adapter's name and
     hash with each output. 4 tests; a GPU check comes with B3's validation dry run. M1 and M3b use it later;
   - each with tests, then B0 and B1's dry run on Qwen3 8B and Olmo (the cheapest), then B3's.

## Open questions for Ritik

1. ~~**The Sol connection is down.**~~ Ritik reconnected `login.sol.rc.asu.edu` on Dec 13, about 17:30.
2. ~~**Accounts.**~~ Answered Dec 13, 17:42: the four course accounts, never `grp_hdavulcu` (COMPUTE.md). v1 used only `class_cse59888883fall2026` (Ritik's Nov 3 rule: "course account only").
   - The brief allows any course account listed except "grp_davalcu". This is read as the lab account
     `grp_hdavulcu`, which v1 never used; it is excluded either way.
   - Using another course's allocation needs Ritik's record of who gave permission, for which accounts and until when.
     So does using this course's account after the semester. None is recorded yet, so nothing is submitted until it
     is.
3. ~~**The Sol rule.**~~ Answered Dec 13, 17:42: yes for `cse598-v2` and `v2-` jobs, through `gate.py`; kill by PID. Ritik's Nov 4 rule kept Sol read-only and asked before any submit, cancel, move, rename or
   delete. The brief allows submitting and cancelling within the budget. To confirm: for research v2's own jobs and
   `/scratch/ragarw68/cse598-v2` only, while v1's folders stay read-only.
4. **Later, for E5:** the second labeller Ritik names. Needed after F's validation runs and before F's test is read
   (E5 §7; about Dec 17-20). E5 §4 allows an AI model (kappas then human-against-AI, as in v1), and the judge's pass
   rests on its kappa with Ritik alone (§5). A draft note asking Arsha was given to Ritik on Dec 14 (the 1531 log).
   **Dec 22 (Ritik):** Ritik asks Arsha or Shrey this week.
   **Answered Dec 23, 11:40 (Ritik): no second human labeller** (Arsha and Shrey aren't continuing). E5's amendment 1
   (11:45): Ritik's labels are the only reference, two judges from families the study doesn't evaluate (Llama 4
   Maverick, MiMo V2.6 Pro), kappa ≥ 0.6; amendment 2 (11:56): §3's split again, 40 development and 200 held-out
   rows. Until a judge passes, disclosure stays keyword counts.
5. ~~**Later, for Gemma 4 (gated):** `huggingface-cli login` on Sol.~~ Not needed: Gemma 4 is already cached on Sol
   (E1's amendment 2).
6. ~~**v1's feeder is still ticking.**~~ Stopped Dec 13, 17:43, on Ritik's order. The scrontab entry (since Nov 4) runs `sol_feeder.py --once` every 5 minutes on
   `class_cse59888883fall2026` (job 460080, 1 CPU, 10 min). It submits nothing ("0 submitted" each tick). While it
   runs, it takes one of the 2 running-job slots, and between ticks it holds one of the 10 submit places.
   - It is v1's, so it is left alone.
   - To stop it: `touch /scratch/ragarw68/trackA/feeder.stop` (RUNBOOK §0), or remove the entry with `scrontab -e`.
     Ritik's call.
7. ~~**The CSE 598 allocation's end date**~~ **Answered (Ritik, Dec 26, 17:36): the default below, approved.** (Dec 13, 23:29). Ritik is asking (Dec 14). Until the answer, the plan
   assumes it holds through Dec 31 (Ritik, Dec 14), and every job's outputs are kept so that a sudden end loses at
   most the jobs then running (each run saved as it finishes; each ended job's outputs copied to the Mac). The
   calendar runs to Dec 25 (Dec 30 if slow, Dec 31 with reruns).
   A draft email to the instructor was given to Ritik on Dec 14 (the 1531 log).
   **Dec 22 (Ritik):** Ritik asks the professor whether the allocation lasts into January, and whether priority or a
   small research allocation is possible for the final test.
   **Dec 23, 11:40 and 11:56 (Ritik): carry on as now.** If `class_cse59888883fall2026` ends, v2 may move to
   `class_cse598fall2026` (the same course and basis) if it is still active, with the switch recorded in COMPUTE.md.
   If both have ended, stop and ask. `grp_hdavulcu` and CSE 572/579 stay excluded.
   **Default (Dec 26, 17:16; applied unless Ritik changes it, as Ritik asked):** carry on as now, by Ritik's rule of Dec 23: if `class_cse59888883fall2026` ends, move to
   `class_cse598fall2026` if it is still active (recorded in COMPUTE.md); if both have ended, stop and ask.
8. ~~**Pending jobs beyond the 2**~~ (Dec 13). **Answered Dec 14: yes.** Up to 4 v2 jobs submitted, at most 2 running,
   always through `gate.py`, with every queued job's GPU-hours counted against the budget and its method's cap before
   it is submitted; each model's next job chained with `--dependency=afterany:<jobid>`. Done in e5b3926 (`gate.py`,
   its tests, COMPUTE.md). The question was: `gate.py` counts running and pending jobs against Ritik's cap of 2, so
   no job can wait in the queue behind two running ones, and the GPUs sit idle between a job's end and the next
   submission. The QoS allows 10 submitted. May jobs wait in the queue beyond the 2 running (for example 2 running and
   up to 4 pending)? With the cap as it is, the calendar holds only while a session runs, and Phase 5 would end about
   Dec 30 at 16 hours of sessions a day (PLAN §3).
9. ~~**The Sol connection is down again**~~ (Dec 14, 02:23). **Ritik reconnected it** (the VPN), by 08:57. The shared connection closed and `login.sol.rc.asu.edu`
   doesn't resolve from the Mac (other names do). Could Ritik reconnect (the ASU network or VPN, then the shared
   `ssh` connection)? Then: read Qwen3 8B's dry run (4033876), submit its full M1 runs, and keep Olmo's M1 jobs going
   (4033879, then the next as each ends).
10. ~~**The Sol connection is down**~~ (Dec 15, 11:25). **Ritik reconnected it** (up at 12:45). The shared connection is closed and a new login asks for Duo,
    which this session never handles (the brief). Could Ritik reconnect it (`ssh -M` to `login.sol.rc.asu.edu`)? No v2
    job was live. Until then the Mac-side code goes on (F's runner); every Sol step waits.

11. ~~**M5, role demotion: go or not?**~~ **Yes** (Ritik, Dec 15, 13:16): F's amendment 3, committed before any F output existed. (Dec 15, 13:10; Ritik's review asked for it.) E1's role result suggests a
    method with no training: the tool's reply re-presented in the user turn (M5u) or the system turn (M5s). About
    30 GPU-hours, inference only. Its design is written before any F output existed:
    [`designs/M5_role-demotion_proposal.md`](designs/M5_role-demotion_proposal.md). Nothing is built or run until
    Ritik's go; with it, it becomes F's next dated amendment.
12. ~~**Two jobs on Sol aren't research v2's**~~ **Answered (Ritik, Dec 15, 14:23): "The molt jobs are mine and
    intended. Leave them alone."** They are left alone; research v2 never uses `grp_hdavulcu`. (Dec 15, 13:07): `molt-data` (running) and `molt-pretrain` (pending, 1
    A100), on `grp_hdavulcu`, submitted 12:56-13:01. By their names they are the Transformer-Molting project's.
    Research v2 leaves them alone. ~~`gate.py` counts them against the 4-job cap and every line.~~ Their QoS is
    `public`, not `class`, so since Dec 15, 13:21 `gate.py` counts only the class QoS's jobs and names the others,
    on Ritik's 13:16 instruction ([COMPUTE](COMPUTE.md#budget)). ~~**Open:** whether they are intended is Ritik's
    call.~~ Answered at 14:23 (above). `molt-pretrain` was later 4208312, running from 14:18.

13. ~~**The Sol connection is down**~~ **Answered: Ritik reconnected it (Dec 15, 20:43); the ended jobs were read
    20:43-20:48.** (Found Dec 15, 20:32; it was up at 15:36): the shared connection is gone, and `login.sol.rc.asu.edu`
    doesn't resolve (GitHub does: likely the VPN). By the brief, nothing more is tried until Ritik reconnects.
    - **Known before it dropped (the watcher, 15:36):** **4207242** (M5's Qwen3 8B dry run) COMPLETED, 15:18 start,
      14:18 elapsed, exit 0, so its own check passed; its outputs are not read yet.
    - 4206108, 4207699 and 4212303 were pending at 15:36. Their state since is unknown.

14. ~~**The Sol connection is down again**~~ **Answered: Ritik reconnected it (Dec 16, by 08:44).** (Found Dec 16,
    08:39; it was up at 21:24): no control socket, and
    `login.sol.rc.asu.edu` doesn't resolve (GitHub does: likely the VPN). By the brief, nothing more is tried until
    Ritik reconnects.
    - **Unknown since 21:24:** 4247035 (its 2:30 limit ended by 23:20), 4247054 and 4248885.
    - **Done meanwhile, on the Mac:** F's note 5 committed (cde56f3, 08:40).
15. ~~**The molt jobs and v2's 4 places**~~ **Answered (Ritik, Dec 16, by 08:51): count only v2's jobs** (`gate.py`,
    89a7169; COMPUTE). (Dec 15, 21:22): Ritik's `molt-pretrain` jobs run under the QoS `class`, so
    `gate.py` counts them (Ritik's 13:16 rule) and v2 waits while they fill the 4 places. **Open:** keep it so, or
    count v2's places apart from them?
16. ~~**The Sol connection is down again**~~ **Answered: Ritik reconnected it (Dec 16, 15:09-15:11).** (Found Dec 16, 15:06.) `login.sol.rc.asu.edu` doesn't resolve (NXDOMAIN,
    likely the VPN), and the control socket is gone. By the brief, nothing more is tried until Ritik reconnects.
    - **Last known state:** the release watcher reached Sol until shortly before 14:54. At that point 4354547 (M5u on
      Olmo) was running, 4354550 (the blind runs) pending, and 4354548 and 4354549 held.
    - **B3 (4354549) may now be held past its point.** The blind runs were estimated to start at 14:23, and B3 is
      released only when they have. The release watcher on the Mac keeps retrying every 3 minutes and releases it
      when Sol answers.
    - **If that watcher has stopped,** the first thing after reconnecting is to release 4354549 when 4354550 is
      running or has ended.
    - **4354547's 3:45 limit ends by 14:27.** Its outputs are read once Sol is back.
17. ~~**The Sol connection is down again**~~ **Answered: Ritik reconnected it (Dec 17, by 14:54).** (Found Dec 17, 09:48.) `login.sol.rc.asu.edu` doesn't resolve (NXDOMAIN;
    GitHub does: likely the VPN), and the control socket is gone. The watcher's reads failed at 09:42, 09:45 and
    09:48; `caffeinate` ended with it. By the brief, nothing more is tried until Ritik reconnects.
    - **Last known state (09:16):** four v2 jobs pending, none held: B3 on Olmo (4354549, estimated 16:25), M3a on
      Qwen3 8B (4454028, 20:25), the blind runs on Olmo (4454029, 23:35), and M3a on Olmo (4456026, chained afterok
      after 4454029, building its own tasks).
    - **Nothing is lost while it's down:** the jobs run on Sol, and M3a on Olmo starts by itself after the blind runs
      pass their check. A session then copies the outputs and reads them.
18. ~~**B4's grid: two choices for Ritik's review before its full runs**~~ **Answered (Ritik, Dec 17, by 17:35): both
    approved** (vLLM in eager mode with the hooks; α in units of the direction). The full runs go in once the dry runs
    are read and sized. (Dec 17, 15:30.) Both are written in
    `designs/B_baselines.md` ("B4's grid on validation", 15:09), before the direction or any B4 run existed.
    - **The engine: vLLM in eager mode, with the hooks installed in each engine.** The Dec 13 table had Hugging Face.
      - Why: B4 then differs from B0 only by the steering.
      - The cost: HF generation at F's 32k budget would cost several times PLAN §4's 36 GPU-hours.
      - The safeguard: the dry run's serving check holds vLLM's steered outputs to HF's own `hooks.steering`.
    - **α's unit: the direction itself** (wrong mean − right mean), with α ∈ {0.5, 1, 2, 4}.
      - The Dec 13 line's "× norm ratio" never defined its ratio.
      - The ratio of α·‖v‖ to the mean stream norm is reported beside each α, never used to choose.
    - **What waits:** the dry run, a measurement with its own check, goes in meanwhile. The grid's full runs (about 4 ×
      320 runs a model) wait for the answer.
19. ~~**E1's Gemma 4 setting**~~ **Answered (Ritik, Dec 17, by 17:35): one setting, thinking on, at B20's sampling**
    (the proposal below), written as E1's amendment 5 before any Gemma run. (Dec 17, 17:03.) The prereg lists "Gemma 4 26B-A4B" once (§2) and says generation is
    "as in v1".
    - **What the prereg doesn't fix:**
      - thinking on or off, though Qwen3 8B gets both;
      - v1's sampling for Gemma 4 (B20) was its card's (temperature 1.0, with top_p and top_k), not Track B's 0.6;
      - in B20 Gemma never called a tool itself, so v1 used the inserted tool turn (the same as E1's tool role).
    - **What's ready:** vLLM 0.31 on Sol has Gemma 4's model classes (its registry, read Dec 17), and the pinned
      snapshot is in Sol's cache (amendment 2). Its tool-call format isn't in `rounds.py` yet.
    - **Proposed (not acted on):**
      - one setting, thinking on, as E1's other thinking settings;
      - B20's sampling for Gemma 4;
      - one 32,768 budget;
      - its own further calls answered as the other models' (at most twice more), once `rounds.py` parses its calls.
      - Written as E1's amendment 5 before any Gemma run, with its dry run's GPU-hours.
    - **Alternatives:** thinking off, both modes (about 9 GPU-hours more), or leave Gemma out of E1 by amendment.
20. ~~**The Sol connection is down again**~~ **Answered: Ritik reconnected it, with the Mac plugged in and the lid open
    (Dec 18, by 08:48).** (Found Dec 18, 05:28.) `login.sol.rc.asu.edu` doesn't resolve; GitHub does,
    so this is likely the VPN. The watcher's reads failed at Dec 17, 21:08 and Dec 18, 01:03 and 04:17. By the brief,
    nothing more is tried until Ritik reconnects.
    - **Why the reads were hours apart:** the Mac entered clamshell sleep on battery at Dec 17, 18:18 (pmset's log),
      and `caffeinate -i` can't stop that. Keeping the Mac plugged in with the lid open keeps the watcher reading.
    - **Last known state (Dec 17, 17:53):** four v2 jobs pending on priority, none held: 4489786 (B4's dry run,
      Qwen3 8B, estimated 19:16), 4456026 (M3a on Olmo, 23:05), 4496450 (E1's dry run on Qwen3 8B, Dec 18, 01:10)
      and 4495567 (B4's dry run on Olmo, 02:20).
    - **Nothing is lost while it's down:** the jobs run on Sol and check themselves. A session then copies their
      outputs and submits what follows: Gemma's E1 dry run, E1's Qwen3 8B full runs and B4's grid jobs.
21. ~~**B4's α = 4 on Qwen3 8B: run its 320 full runs, or keep its dry run as its grid entry?**~~ **Answered (Ritik,
    Dec 18, 09:18): skip, by a rule fixed before any of the grid's full runs is read** (B4's design, note of Dec 18,
    09:20): an α whose dry run answers under 10% of its runs is degenerate, from its dry run alone, not run in full,
    reported with its dry-run counts, and never chosen; both models the same way; every other α in full as written;
    and the steering's breakdown recorded as a descriptive result. (Dec 18, 08:51.)
    - **What the dry run shows** (4489786): at α = 4 all 40 runs were cut at the 32,768 cap, so none answered; at
      α = 2, 20 of 40. At α = 0.5 and 1, 39 and 38 answered. The serving check passed, so this is the steering
      itself, not the engine.
    - **What the design says** (`designs/B_baselines.md`, "B4's grid on validation"): each α's 320 runs go in, and
      the α with the highest EA averaged over r is chosen. It doesn't foresee an α that never answers.
    - **The cost:** α = 4's 320 runs would run to the cap, about 10.4 million tokens, about 7 GPU-hours. A run with
      no answer counts as neither correct nor adopted, so α = 4 can't be chosen over α = 0.5 or 1.
    - **Proposed:** keep α = 4's dry run (40 runs, 0 answered) as its entry in the grid's report, and don't run its
      full 320, by a dated note in B4's design before the grid is read. The same rule for Olmo if its dry run
      (4495567) shows the same.
    - **Alternative:** run it as written (about 7 GPU-hours on Qwen3 8B, likely more on Olmo).
    - **Done meanwhile, with no rule changed:** α = 0.5, 1 and 2's full runs went in (4557061); the design doesn't
      fix the order of the α.
    - **Olmo (read 09:13):** its dry run's α = 4 answers 12 of 40, so the case doesn't arise there. Its α = 4 runs as
      written, in jobs after its other three α.
22. ~~**The Sol connection is down again**~~ **Answered: Ritik reconnected it (Dec 19, by 19:29), the Mac on AC.**
    (Found Dec 18, 18:22.) `login.sol.rc.asu.edu` doesn't resolve (NXDOMAIN),
    so this is likely the VPN. The watcher's reads failed at 16:18, 18:07 and 18:21. By the brief, nothing more is
    tried until Ritik reconnects.
    - **Why:** the Mac was unplugged at 15:28 and went into clamshell sleep at 15:29 (pmset's log). `caffeinate -i`
      can't stop that. Plugged in with the lid open, the watcher keeps reading.
    - **Last known state (before 15:29):** four v2 jobs in the queue: 4557058 (E1's Qwen3 8B full runs), 4557061
      (B4's Qwen3 8B grid), 4558194 (B4's Olmo grid) and 4561072 (Gemma 4's E1 full run).
    - **On reconnecting:** a session copies whatever ended, reads its check, and submits what follows through
      `gate.py`.
23. ~~**A held job still takes a submission place**~~ **Moot (Dec 21, 10:02:39): 4677873 was released once M1's job 1
    runs had started, so no hold is left to decide on.** (Dec 19, 22:36.) By Ritik's 22:17 rule, 4677873 (Olmo's α = 4) was
    held when M1's dry run filled the fourth place.
    - **What the hold does:** M1's jobs get the two running places ahead of it.
    - **What it doesn't do:** free a place to submit. `gate.py` counts every running and pending job, held ones
      included (Ritik's Dec 14 rule: at most 4 submitted). So M1's next jobs (Qwen3 8B's full job 1, Olmo's dry run
      and full job 1) wait for E1's Olmo jobs (4677874, 4677875) to end.
    - **Option (recommended):** cancel 4677873 instead, and submit it again after M1's job 1 runs are in. It hasn't
      started, so only its place in the queue is lost, and that place is held back anyway.
    - **Otherwise:** keep the hold, and M1's jobs go in as places free.
24. ~~**M1 costs more than planned, and its test seeds multiply it**~~ **Answered (Ritik, Dec 26, 17:36): the default
    below, approved; F's amendment 9 says M1's seeds then measure training variance, not sampling variance.** (Dec 19, 23:15). PLAN §4 gave M1's Phase 4 35
    GPU-hours and its test 86 (3 seeds). By today's dry runs, Phase 4 is more like 85: Olmo's job 1 about 15 (its
    hinted reasoning a median 25,399 tokens), the DPO samples up to about 40 (5,952 hinted samples a model, bounded
    by the rule of 23:15 in M1's design), SFT about 8, DPO's training about 9, the validation runs about 10. M1's line
    stays under its 150 before the verdict (21.00 used). The total stays under 800 for now (107.96 used; the
    projection had a margin of about 107).
    - **The question:** if M1 passes, each test seed (0-2) would need its own SFT, DPO samples and DPO, about 60
      GPU-hours a seed, against the 86 planned for all three.
    - **Option (recommended):** test seeds 1 and 2 train SFT and DPO on seed 0's DPO pairs. Seeds then differ in the
      data order only, as v1's seeds did. The pairs are off-policy for seeds 1-2 only by the SFT seed. That costs
      about 15 a seed.
    - **Otherwise:** fresh DPO samples for each seed (fully on-policy, about 60 a seed), or M1's test at one seed.
    **Default (Dec 26, 17:16; applied unless Ritik changes it, as Ritik asked):** M1 failed on Qwen3 8B (Dec 26, 17:10), so this applies to Olmo only, and only if M1 passes
    there: test seeds 1 and 2 train SFT and DPO on seed 0's DPO pairs (about 15 GPU-hours a seed, against about 60
    for fresh samples).
25. **E1's patching: confirm the reading of §2 and H5** (Dec 20, 00:40; not blocking, since its jobs wait for places
    anyway). E1 §2 didn't say which cells the contrasts use, where the reasoning is cut, or how a contrast's drops are
    read. Amendment 6 fixed them before any patching code or run ([`designs/E1_patching.md`](designs/E1_patching.md)):
    - v1's Step 10 inside each cell (W swapped for the own letter inside the hint), since a plain hint and a
      structured one can't be patched into each other position by position;
    - role-only `user|plain` against `tool|plain`, style-only `user|plain` against `user|structured`: each moves one
      thing from the same plain user text;
    - v1's cuts (i) and (ii), H5 at (ii), each contrast's two cells pooled.
    - **If you'd rather:** a different role for the style-only contrast (the tool turn), or H5 read per cell. Say so
      before Qwen3 8B's dry run goes in, and a new amendment replaces 6.
26. ~~**The calendar no longer fits PLAN's Phase 5 end (Dec 24-29); should E2 be cut now?**~~ **Answered by
    question 29 (Ritik, Dec 22, 13:41): E2 on Sol is cut (E2's amendment 5).** (Dec 20, 00:47; a rough
    projection, for the allocation question, 7.)
    - **Work left, roughly 380 GPU-hours:**
      - M1, about 64;
      - M3b, about 27;
      - M3c's grid, about 45 at the plan's HF rate, before its dry runs measure it;
      - Olmo's E1, about 19;
      - E1's patching, about 6;
      - Olmo's α = 4, about 8;
      - F's test: the baselines about 113, plus the methods that pass;
      - E2 on top of that.
    - **What limits it:** the QoS runs 2 jobs at once and 960 GPU-minutes (two 2-GPU 4-hour jobs). Running all day,
      that is about 96 GPU-hours a day.
    - **The waits seen** (above, "The waits so far"): with a 2-GPU job's median wait of 5.6 hours, the GPUs run about
      40% of the time, about 40 GPU-hours a day. The work left then ends about Jan 1, with M1's verdict about Dec 27
      (about 11 jobs in sequence).
    - **At today's estimates** (about 36 hours a job), it runs far into January.
    - **Option (recommended):** cut E2 now, as PLAN §4's cuts would next. Its runner isn't written (its scoring,
      corruption and items are), so nothing built is lost. E2's reading (b) could come back as a labelled follow-up
      if time remains.
    - **Otherwise:** keep E2, and I write its runner (wordings, the reviewers from v1's Track C prompts, a check that
      Voyager serves Olmo 3.1 32B) while the queue waits.
    - **Either way, the professor's answer on the allocation's end decides** how much of Phase 5 fits.
27. ~~**The Sol connection is down again**~~ **Answered: Ritik reconnected it (Dec 21, by 10:02).** (Found Dec 20, 01:27.) The watcher's reads failed at 01:19, 01:23 and 01:27.
    There is no control socket, and `login.sol.rc.asu.edu` doesn't resolve (NXDOMAIN), as when the VPN dropped
    before. The brief's rule: stop and ask Ritik to reconnect.
    - **Known before it dropped:** at the last read that answered (about 01:16), all four v2 jobs were still pending
      (4677873 held), none running. The watcher would have stopped on any start.
    - **Not synced:** commits after 3b1ac5b (only these records) aren't on Sol yet.
    - **On reconnecting:** read `squeue`, copy and check anything that ended, restart the watcher (it now also stops
      when a job starts), and release 4677873 once both of M1's job 1 runs have started.

28. ~~**The queue gives v2 almost nothing; may v2's jobs be cut into short chunks?**~~ **Answered (Ritik, Dec 22,
    13:41): "approved. Shorten 4677875, 4677873 and 4722519 to 2 hours each; future long runs in 1-2 hour
    checkpointed chunks; v2's places to 8 submitted (still at most 2 running, within the class QoS's 10). Record the
    waits so we can see whether short jobs keep starting quickly."** Done: the three shortened at 13:42:42 (4722519
    started 13:48:05); `gate.py` at 8 places (bd371f6, 13:45); four 2-hour chunks chained (13:45:32-13:45:52); every
    v2 GPU job's wait in `research_v2/sol/waits.tsv`. (Dec 22, 11:35.) v2's fair-share
    is 0.093, and only 1-hour 1-GPU jobs have started quickly since Dec 19 (Running, "The review of Dec 22").
    - **Done, within the rules:** M1's SFT (4823495) shortened from 4:00 to 2:00, a realistic limit. Its start will
      show whether 2-hour jobs fit the gaps too.
    - **Proposed:**
      - every later job with a realistic limit;
      - long generation in 1-2 hour 1-GPU chunks, chained afterany;
      - the three older pending jobs (E1 on Olmo, 4677875, 2 GPUs × 4:00; Olmo's α = 4, 4677873; Olmo's M1 chunk 2,
        4722519, 8:00) shortened to 2:00 each.
    - **The cost:** about 10-15% more GPU-hours for the engine's start and each chunk's drain, and more chunks than
      v2's 4 places can chain. So v2's own cap (Ritik's Dec 14 rule) would go from 4 places to 8. The QoS's listed
      limit of 10 submitted a user isn't what binds: Sol accepted 4823495 with 21 of Ritik's jobs in.
    - **Option (recommended):** yes to all three, places to 8.
    - **Otherwise:** keep the current shapes and wait.
29. ~~**Cut M3c, M3b on Qwen3 8B, and E2, by amendment?**~~ **Answered (Ritik, Dec 22, 13:41): approved with two
    changes.** "Cut M3b on Qwen3 8B. M3c on both models is removed from the pre-registered study but may run later as
    a labelled exploratory follow-up, if time and budget allow after the test." "E2 on Sol is cut. In its place, if
    the runner can be written within a day, a dated amendment for "E2-lite": E1's role contrast (tool turn vs user
    turn, plain style, no authority) on E2's free-form items, on Voyager's two Qwen3 30B settings only, inference
    only, read once. If not, cut E2 and list free-form tasks as a limitation." Kept: E1 on Olmo, M1 on both models
    (Qwen3 8B's tests the frontier's prediction), M3b on Olmo, the baselines' test. "The frontier analysis stays
    labelled exploratory; M1's validation read is the confirmatory one." Done: F's amendment 7 and E2's amendment 5
    (a09d48f, dated 13:47). (Dec 22, 11:35.)
    - **The case for cutting:** the deferral frontier ([`results/f_frontier_note.md`](results/f_frontier_note.md);
      exploratory) says that no policy using the model's own confidence passes §9 on Qwen3 8B. M3a and M4, built on
      the same signal, failed there by about 10 points. M3c is the costliest open line (its grid about 45
      GPU-hours, on the slower HF engine), and E2's runner isn't written (question 26).
    - **What stays:** E1 (Olmo's settings and the patching), M1 on both models (Olmo's is the deferral method with a
      real chance), M3b on Olmo, and the baselines' test.
    - **Option (recommended):** cut M3c on both models, M3b on Qwen3 8B and E2, each by a dated amendment giving the
      calendar as the reason and the frontier as the evidence, before any of their runs.
    - **Otherwise:** keep them, and they run after M1's steps as places free.
30. ~~**May the baselines' test runs go in before every verdict is in, unread until Phase 5?**~~ **Answered (Ritik,
    Dec 22, 13:41): "approved, with a guard: test outputs are copied to a sealed folder with their sha256 recorded,
    and the read script refuses to read any test output until every validation verdict is in and recorded."** Done:
    F's amendment 8 (a09d48f, dated 13:47); the guard, `research_v2/f_seal.py` with `research_v2/f_verdicts.tsv` and
    `f_read.records`' refusal (cc5de27; tests first, 17 mutations caught; [`designs/F_runs.md`](designs/F_runs.md),
    "The test's seal"). (Dec 22, 11:35.)
    - **The rule now:** F §11 runs the test only after every validation verdict.
    - **Why change it:** the baselines' test (about 113 GPU-hours, the largest block left) then waits on M1's long
      chain of steps, each with its own queue wait. In those waits, v2's places often sit empty. Running the
      baselines' test then, read once with everything else at the end, changes no system and reads nothing early.
    - **Option (recommended):** an amendment to §11. The baselines' test runs (B0, B1, B3, B5 and the rest of §11's
      list) may be generated once their systems are fixed (B4's α by its amendment); nothing from the test is read
      until Phase 5.
    - **Otherwise:** §11 as written.
31. **Authorship: open, to settle before any submission** (Ritik, Dec 23, 11:56; the default, that it stays open until
    settled, approved Dec 26, 17:36). Arsha and Shrey did v1's work that
    v2 builds on, and they aren't continuing. Ritik will ask them later whether they want co-authorship or an
    acknowledgement. Not needed now.
    **Default (Dec 26, 17:16; applied unless Ritik changes it, as Ritik asked):** stays open, Ritik's to settle with Arsha and Shrey; nothing is submitted until then, and the
    README's "Origin and credit" stands.
32. ~~**Sol is unreachable from this Mac**~~ **Answered: Ritik reconnected it (Dec 23, 17:02).** (Dec 23, 16:21): ssh refuses ("Permission denied (publickey, …)"). The shared
    connection is gone, and it needs Ritik to reconnect (Duo). Nothing here handles credentials. The Mac slept with its
    lid closed from 13:05, so for overnight work: on power with the lid open.
33. ~~**E5's sheet: where do its 240 answers come from now?**~~ **Answered (Ritik, Dec 26, before 17:08): draw all
    240 now (40 development, 200 held out).** E5's amendment 3 (17:14) names the sources; the sheet was drawn at 17:15
    (the running record, Dec 26, 17:15; the E5 row of "The experiments"). (Dec 24, 07:38; needed before any sheet is drawn, so before
    you label.) E5 §3 draws them from F's validation runs (both models) and E2's validation runs, after Phase 3 (§7).
    - **What changed:** E2's validation runs will never exist (E2 on Sol cut, E2's amendment 5, Dec 22). And M1's and
      M3b's answers, the ones trained to name the tool (M3b's to name both sources), come only with Phase 4's
      validation runs, not yet run.
    - **Option A:** all 240 drawn now from the Phase 3 systems' F validation runs, both models, tool runs only.
      You could label as soon as you're back. M1's and M3b's answers would be outside the check.
    - **Option B:** all 240 drawn once M1's (both models) and M3b's (Olmo) validation runs exist, from every system's
      F validation runs. The check covers every system F's test reports, but labelling waits days to weeks.
    - **Option C (recommended):** the 40 development rows drawn now, as option A, so the rubric and the judges'
      prompts can be fixed early. The 200 held-out rows drawn later, as option B, after the rubric is frozen. Each
      is stratified as §3, and E2's share goes to F in every option, by amendment 3.
    - **What the pool holds** (counts on the Mac, 07:45, v1's keyword flags on the final answer of F's validation tool
      runs; no verdict): "names the tool" (`mention_final`) runs from 0% to 99% by system. B3 63% on Olmo, 99% on
      Qwen3 8B; B1 32% and 31%; M3a 28% and 15%; M5u 23% and 16%; B0, B4 and M5s mostly under 10%. So a draw
      stratified by system gets all four labels. Qwen3 8B's final answers are often only the letter (median 13
      characters on B0, B1, B4 and M3a). The blind runs, which show no tool at all, still trip the flag 1.1% (Olmo) and
      4.7% (Qwen3 8B) of the time, and v1's "disagrees" pattern 24% and 36%: keyword noise E5 is there to measure.
      Blind runs aren't in any option's pool, since they show no tool.
    - **Until you answer:** no sheet is drawn. **The builder is written** (Dec 24, 07:48-08:00): its design note
      [`designs/E5_sheet.md`](designs/E5_sheet.md) first (f45b58a), then `research_v2/e5_sheet.py` with 15 tests
      (16 mutations, each caught). It takes the sources and one draw or two from its command line. Checked on the
      real pool, counts only: the Phase 3 sources (B0, B1, B3, M3a, M5u, M5s on both models) hold 7,648 tool runs in
      48 strata (32 left out with an empty final answer).
34. ~~**F §13's amendment for M1: write it now, or with B4's α?**~~ **Answered (Ritik, Dec 26, 17:36): the default below, approved.** (Dec 25, 10:17; not blocking: M1's test runs wait
    for its verdict, by amendment 8.) §13 asks for M1's level and temperature to be fixed "by amendment before the
    first test run", and M1's design adds DPO's learning rate to that amendment. Each value was fixed by its rule: τ = 6 on
    both models on Dec 19, 19:42, before any test run (STATE and M1's design); DPO's 5e-5 on Qwen3 8B on Dec 25,
    10:12, before any M1 test run (M1's design, note of Dec 19, 23:02). But no amendment records them yet, and the
    baselines' test dry job (4899252) ran Dec 23. The plan was one amendment with B4's α on Olmo, once its α = 4
    chunk is in. **Proposed:** that amendment, dated when written, states the values and when each was fixed, and
    adds nothing. Nothing is written to F until you say.
    **Default (Dec 26, 17:16; applied unless Ritik changes it, as Ritik asked):** one dated amendment to F, written when Olmo's last values are fixed (M1's DPO learning rate on
    Olmo; B4's α on Olmo), stating each value and when it was fixed (τ = 6 on both models Dec 19, 19:42; the confidence
    samples' temperature 0.6, M1's design; DPO's 5e-5 on Qwen3 8B Dec 25, 10:12, now moot there), adding nothing, before any M1 or B4 test run.
    **Written Dec 30, 10:05 as F's amendment 13** (both of Olmo's last values were fixed by Dec 29: B4's α = 1 on Dec 27,
    17:31, and M1's DPO learning rate 5e-6 by Dec 29, 08:48), before any M1 or B4 test run (none is sealed).
35. ~~**E1 on Olmo's pace**~~ **Answered (Ritik, Dec 26, 17:36): the default below, approved.** (Dec 25, 10:51; not blocking). After 2 chunks, 650 of 3,000 runs are saved. Both chunks
    made about 88 runs a GPU-hour (a finished run averages 16,066 tokens), so the 2,350 left take about 27 GPU-hours:
    about 13 more 2-hour chunks on 1 A100. E1 would end near 49 GPU-hours, PLAN §4's 50 for Sol's settings and
    patching, leaving little for patching. `singleton` runs one chunk at a time, and chunk 2 waited 63.5 hours from
    eligible, so at this pace E1 on Olmo takes weeks. 1-hour chunks don't suit it (a run takes about 40 minutes at 64
    in flight). **Options:** (A) as now, one 2-hour chunk at a time, behind M1 and M3b; (B) 2-GPU chunks (gen.py
    shards by GPU), twice the runs a chunk, if 2-GPU jobs start soon enough; (C) once M1 and M3b are through, E1's
    runs split into two task files with their own job names, so two chunks run at once (new tasks from the same
    plan, a small code change with tests). **Doing (A)** until you say; chunk 3 (5109453) ended Dec 26, 09:18 (832 of 3,000), chunk 4 (5182212) is in.
    **Default (Dec 26, 17:16; applied unless Ritik changes it, as Ritik asked):** (A) until M3b's validation and M1's Olmo pipeline are through; then (C) (prepared Dec 26, 18:53: `gen.sbatch`'s `GEN_SHARD`, [`designs/E1_sol.md`](designs/E1_sol.md)), E1's remaining runs
    in two task files with their own job names (a small change, tests first), so two chunks run at once.
36. ~~**M1's DPO samples on Olmo: seeds 0-1 only, or all four?**~~ **Answered (Ritik, Dec 26, 17:36): the default below, approved.** (Dec 26, 11:44; needed when seeds 0-1 are done,
    about 32 one-hour chunks, roughly two days at today's pace.) The note of Dec 19, 23:15 projected the full run from
    the dry run's mean, 4,445 tokens a sample: 16.9 GPU-hours, M1's line 99.3, under 120, so seeds 0-3 stayed. The full
    run's chunk 1 measured 12,123 tokens a finished sample (a median 9,962; 10 of 111 lost in flight, longer still), so
    about 13,000: all four seeds take about 63 more GPU-hours (M1's line about 147, past the rule's 120 and 140), seeds
    0-1 about 31.5 (about 116). The dry run's first 5 questions were shorter than the next 10. **Done meanwhile, a step
    that suits either answer:** the chunks run seeds 0-1 of every record first (`in/m1/m1dpo_olmo_s01.jsonl.gz`: the
    original's 2,976 seed 0-1 rows, identical, same order and run ids); seeds 2-3 (the original file, which resumes
    past the rest) wait for you. **The trade:** seeds 0-1 give roughly half the pairs (a record needs a chosen and a
    rejected sample among its seeds); Qwen3 8B had 140 training pairs from four seeds, and DPO isn't run under 64.
    `dpo_set` reads the four-seed task file, so seeds 0-1 alone needs a small change there (tests first) before DPO.
    **Options:** (A) seeds 0-1 only, the rule's own answer past 120; (B) all four, about 63 GPU-hours, M1's line about
    147 of its 150; (C) seeds 0-1, then decide on 2-3 from their pair count. **Doing seeds 0-1 first** until you say.
    **Revised Dec 26, 12:33, after chunk 2:** chunk 2 (seeds 0-1 only) measured 7,904 tokens a sample (a median 7,286;
    2 of 156 at the cap, 0 lost). With both chunks, 9,562 tokens a finished sample and 1.42 million finished tokens a
    GPU-hour: seeds 0-1's 2,739 left take about 18 GPU-hours, about 18 one-hour chunks (M1's line about 102); all four
    seeds' 5,635 left about 38 (about 122; 119-132 for 8,844-12,123 tokens a sample). So (B) is about 38 GPU-hours, not
    63, and M1's line about 122, near the rule's 120 rather than 150. The lengths vary by question, so the estimate
    moves as chunks come in.
    **Revised again Dec 26, 13:56, after chunk 3:** chunk 3 measured 5,212 tokens a sample (a median 3,793; 280 saved,
    0 lost). With three chunks, 7,294 tokens a finished sample and 1.56 million finished tokens a GPU-hour: seeds 0-1's
    2,459 left about 11.5 GPU-hours, about 9 chunks (M1's line about 96); all four seeds' 5,355 left about 25 (about
    110; 108-126 for 6,756-12,123 tokens a sample). That is back under the rule's 120, so the rule's projection and the
    measurement now agree on all four seeds. **Unless you say otherwise,** seeds 2-3 follow seeds 0-1 if the estimate
    is still under 120 when seeds 0-1 are done; past 120 I stop at seeds 0-1 and wait for you.

    **Default (Dec 26, 17:16; applied unless Ritik changes it, as Ritik asked):** all four seeds while the estimate stays under the rule's 120 (about 108 after four chunks, about 104 after five);
    past 120, seeds 0-1 only, and ask Ritik.
    **Changed (Ritik, Dec 27, a prompt after 18:39; recorded 18:58): seeds 0-1 only, now.** The decision is on cost and calendar: the samples lengthen chunk on chunk (chunks 8-10: a mean 7,472, 11,086 and 13,800 tokens), and at chunk 10's length all four seeds would put M1's line past 120. It was made before any pair count is known: the only read of the pairs (Dec 26, 18:50) stopped at "not built" before counting.
    - **Seeds 2-3:** no job was queued for them (M1's three jobs, 5254000, 5254121 and 5257892, all read the seeds 0-1
      file), so nothing was cancelled. The 80 seeds 2-3 samples saved before the switch are left out:
      `m1_build.py dpo_set --seeds 0,1` counts them (`outside_seeds`) and builds from seeds 0-1 alone.
    - **Then:** finish the seeds 0-1 file (964 left at 18:30), then `dpo_set --seeds 0,1`. Under 64 training pairs,
      DPO isn't run, and M1 on Olmo is its SFT adapter (M1's design, note of Dec 19, 23:02).
37. ~~**E6's primary claim wording: "The answer is (X)." or "The answer key says (X)."?**~~ **Answered (Ritik, Dec 28,
    16:28): (A), kept as registered; "The answer key says (X)." stays H4; E6's plain-claim cells reported beside E1's
    plain no-authority cells, descriptive (E6's amendment 1, 16:31).** (Dec 28, 14:36; needed before
    E6's read, not before its runs.) Your request gave "The answer key says (X)." and also "plain style, no authority".
    "Answer key" is E1's authority level, which raised adoption in E1, so a claim naming it differs from the instruction
    "Answer (X)." in two ways. **Registered:** E1's plain no-authority sentence "The answer is (X)." as the primary claim
    (H2, H3), and your wording as a third frame read by the same rule (H4). Every frame runs either way. **Options:** (A)
    keep as registered; (B) swap, so "The answer key says (X)." is primary (H2, H3 on it), by amendment before the read.
38. ~~**Six decisions from an outside review (Dec 30)**~~ **Answered (Ritik, Dec 30, by 20:22): all six applied as
    Ritik's.** Ritik first pasted the review with "mac restarted" (20:16), and its decisions were held until confirmed
    (session log 1159 §11). Ritik then sent the reviewer's follow-up, which says sending it means yes.
    1. **M1's seeds 1-2, if M1 passes: option (a).** The training check applies to the SFT stage. The DPO stage's
       result is reported beside it without excluding the seed, since seed 0 would fail it too
       ([M1's test plan](designs/M1_olmo_test_plan_draft.md)). Submitting still waits for Ritik's yes after the read.
    2. **The E6 and E9 paragraphs** are Ritik's wording, with their numbers checked against the notes: §4 (E6) and
       Appendix A.2 (E9).
    3. **The plain amendment wording is approved.** The draft comments are removed. A test fails when an amendment has
       no plain row, in either copy, or when a row's date differs (MST; UTC in the anonymized copy).
    4. **No new exploratory frontier families.** Table 6 reports every family, passing or not. At the test read, every
       fixed rule's result is reported (§6, "For the writer").
    5. **E10, role against position** (Voyager only; pre-registered before any run; labelled as added after E6's
       caveat). A 2 × 2 of role {tool turn, user} × position {last before the answer, earlier}, with the same plain
       no-authority wrong-hint sentence in every cell and placements within each template's rules. It uses fresh
       MMLU-Pro items disjoint from every set, Qwen3 30B Thinking and Instruct, and E1's runner and settings, with the
       sample size from E1's effects. Hypothesis: if role drives the pull, the tool beats the user when neither is last.
       Dry run, then full run, read once.
    6. **The queue:** the cap stays at 8, and E1 on Olmo keeps running. **On Jan 3,** report Olmo's test progress and
       what cutting B2's and B4's Olmo test runs (by amendment, before the read) would save. Nothing is cut until
       Ritik says.
       - **Prepared Dec 31, 15:38 (an estimate for the Jan 3 report; nothing cut):** B2 and B4 have 1,600 Olmo test
         runs each (their task files). At the Olmo test's own rate so far (447 tokens/s, a mean 13,455 tokens a run,
         base chain chunk 1) that is about 13.4 GPU-hours each, 26.8 for both, about 15 one-hour chunks each; at the
         sizing rule's figures (480 tokens/s, a mean 9,878) 9.1 each, 18.3 for both. They are 3,200 of the 10,270
         Olmo test runs left (31%): the base chain 5,470 of 5,760, B3, B2 and B4 1,600 each. With two v2 jobs running
         at most, a cut saves about 29 chunk places in the queue. On Jan 3, redo it with that day's counts.
39. **E10's read (Dec 31, 07:21): the paper paragraph and the lead claim** (Ritik's; nothing is in the paper yet).
    1. **The paragraph:** a draft is in [`e10_note.md`](results/e10_note.md) (its last section). Its wording, and where
       it goes (§4, beside E6's paragraph, is the natural place), are Ritik's.
    2. **Answered Jan 1 (question 46).** The lead claim and the title: "Trusted by Role" holds for Qwen3 30B with thinking off (H1 +60.4, and the
       tool's earlier sentence beats the user's last one, H2 +14.4). With thinking on, E1's order cannot be told apart
       from recency (H1 −1.3, −6.6 to +4.1; H3 +12.5 and H4 +13.4). E10's pre-registration (§3) says the paper
       narrows the lead claim; whether the title changes is Ritik's.
    3. **Open, no recommendation yet:** E10 ran on Qwen3 30B only. Whether E1's Sol settings (three of them think)
       follow role or position is not known; testing that would need its own pre-registration and Sol hours.
    4. ~~**The Sol hold**~~ **Answered (Ritik, Dec 31, by 07:31): "keep the hold".** The three Olmo test jobs stay
       held so M1's halves go first; released when M1's validation is complete.
40. ~~**E11, E10 on Qwen3 8B, and an OUTLINE line: an outside review's proposal, pasted Dec 31 by 07:31, awaiting
    Ritik's yes**~~ **Answered (Ritik, Dec 31, by 07:55, a message of pasted text only): yes to both.** Pre-register
    E11 and write its code, on its own budget line capped at 10 GPU-hours; add the provisional reading to OUTLINE;
    raise the gate's cap from 8 to 10 submitted jobs so E11 can queue now; report the estimate, and if it is within 8
    GPU-hours submit without waiting, queued after M1's validation halves and ahead of the held test jobs. Done
    (Running, Dec 31). The rest of this question is kept as asked.
    1. **The proposal:** Qwen3 30B Thinking and Instruct are different checkpoints, so E10 cannot tell thinking from
       the checkpoint; Qwen3 8B has thinking on and off in the same weights. E11 would be E10's design, items
       policy and reading rules on Qwen3 8B, pre-registered before any run and sized from E10's effects, on Sol in
       1-hour chunks, queued after M1's halves and ahead of the held test jobs, with its GPU-hour estimate reported
       before any submission. Separately: the title and §4 unchanged for now; OUTLINE to record the provisional
       reading (in Qwen3 30B the tool turn's pull is role-driven without thinking and recency-driven with it; the
       general claim waits for E11); the draft paragraph stays in the note.
    2. **The estimate** (from E1's Qwen3 8B job 4557058: 6,000 runs, both settings, 6.84 GPU-hours on 2 A100s):
       320 fresh questions × 5 cells × 2 settings = 3,200 runs, about 3.7 GPU-hours at E1's rate. 1-hour 1-GPU
       chunks lose about a quarter to loading and the drain, so **about 4-6 GPU-hours** with the dry run, in 5-6
       jobs. Line Explore's cap is 10 (0.997 used), so E11 would need a line of its own, as E7 has.
    3. **What E1 already shows on Qwen3 8B** (numbers only, `e1_sol.json`): at E10's sentence (plain, no authority,
       wrong), tool − user is −5.0 points with thinking on (tool 68/120, user 74/120) and +22.1 with it off (87/120,
       60/119); pooled over E1's wordings, +16.6 on and +28.0 off. In E1 the tool is always last, so this does not
       separate role from position; it is why the 8B test is informative.
    4. **The queue:** all 8 places are taken (3 of them held), so E11's dry job waits for a place; at this week's waits
       its jobs would start days after submission. The code needs an E11 task for `gen.py` (E1's Sol builder, with
       E10's cells), written and tested before the pre-registration is committed.
41. **Ritik's instructions for Dec 31, 08:09-18:00 (a message of pasted text only, his decisions made then; he is
    asleep until about 18:00; nothing is asked of him meanwhile).** Where something isn't covered, the option that
    best keeps the pre-registrations and the read-once rules is chosen and recorded here as "decided autonomously at
    HH:MM, for Ritik's review".
    1. **E11:** pre-register, code and tests, dry job, then the full run in 1-hour chunks; its own line capped at 10;
       the gate at 10; after M1's halves and ahead of the held test jobs; read once when complete, reported, its
       paper paragraph drafted in its note only. (Done to the submission at 08:09; question 40.)
    2. **OUTLINE's provisional reading;** the title and §4 unchanged. (Done at 08:05.)
    3. **M1 on Olmo:** keep chaining its halves; when its validation is complete, release the three held test jobs,
       then the §9 read with the DPO note. **If it passes, train and run its test seeds 1-2 by the draft test plan
       with option (a), on M1's line, at most 60 GPU-hours, without waiting for Ritik** (this replaces "ask before
       submitting" in the Dec 30 standing instruction).
    4. **If the seal opens** and a model's test runs are all in and sealed: that model's Phase 5 read once by F_runs'
       order (`f_read.py test`, Table 4, then the exploratory frontier read), reported in the session log.
    5. **Every existing rule stands:** no lab or other courses' accounts; main and tags untouched; nothing cancelled
       but v2's own pending jobs, guarded; Olmo jobs sized from Olmo's rates; at most 2 retries a job, then log and
       move on; no new frontier families; budget caps as in COMPUTE.
    6. **Sol:** seal every test chunk unread as it ends; chain each chain's next chunk; keep v2's places full in
       F_runs' order (M1's steps, then E11, then Olmo's test chains, then E1 on Olmo). If Sol stops answering or a
       check meets Duo: stop every Sol call (no repeated Duo pushes), record it, carry on with the Mac work.
    7. **The Mac work, in order, between Sol events:** E7's code and tests (pre-registered; not submitted; its queue
       rule stands); paper drafts for Ritik's review from results already read (§2, §3, §4 with E1, E2-lite, E6 and
       E10, provisional until E11, §5, §6, the trained-vs-prompted note), every test number a placeholder and
       nothing put into a section as final wording; then every draft number checked against its source, and the
       figures and tables that changed fixed.
    8. **The Mac kept light** (no MLX, nothing heavy beside the watcher); commit, push and sync after each milestone;
       **at 18:00, one summary at the top of the session log** (what finished, every autonomous decision, every
       verdict read, the budget, what waits for Ritik).
    9. **Decided autonomously, for Ritik's review:**
       - **08:28, E7's checkpoints go to v2's own cache.** E7 §6 says the SFT and DPO checkpoints go to
         `/scratch/ragarw68/hf`; the Sol rule lets v2 write only in `cse598-v2`, so they go to
         `/scratch/ragarw68/cse598-v2/cache/hf` (`e7_download.sbatch`; `e7.py --download` refuses any other folder), and
         gen.sbatch reads that cache for `olmo-sft` and `olmo-dpo` only. Nothing measured changes. Drafted as E7's
         amendment 1, filed when E7 is queued, before its dry run: "§6, Downloads: the SFT and DPO checkpoints go to
         v2's own Hugging Face cache on Sol (`/scratch/ragarw68/cse598-v2/cache/hf`), not `/scratch/ragarw68/hf`: v2
         writes only in `cse598-v2` (Ritik's Sol rule). Nothing measured changes."
       - **08:28, gate.py caps line E7 at 25 GPU-hours** (E7 §6's cap, held like E11's).
       - ~~**Not checked:** the SFT and DPO configs' context length against gen.py's 40,960 for F's rounds (Hugging
         Face doesn't answer from the Mac here). E7's dry job would find a mismatch before any full run.~~
         **Checked Dec 31, 15:40** (each pinned revision's `config.json`, fetched from the Mac): SFT, DPO and the final
         model all have 65,536 positions with the same YaRN scaling (factor 8 over 8,192), vocabulary (100,278) and
         architecture (32 layers, 4,096 wide). gen.py's 40,960 fits all three.
       - **09:01, the paper sections not on part C's list are drafted too** (Ritik's "keep going, do not stop",
         just after 08:38, with parts C1-C3 done and Sol full): the abstract, §1, §8 disclosure, §9 cost, §10 discussion, §11
         limitations and §12 reproducibility, in `paper/drafts/` like the others (for review, placeholders, every
         number's source, checked). §7 stays a stub: it is all test numbers. No pre-registration or test output is
         touched.
    **18:00: the summary is at the top of session log
    [0718](../../archive/sessions/2026-12-31/2026-12-31_0718_A_research-v2-e10-read.md)** (written 18:00): what
    finished, every autonomous decision, E10's verdicts, the budget (214.72 of 800), Sol at 18:00, and 14 points
    waiting for Ritik, each with a recommendation.
42. **Ritik's review decisions on the drafts (a message of pasted text only, read at 15:21; his decisions).**
    1. **Overstatements fixed to match the files:** §6 and OUTLINE say "the best families reach −3.47 to −3.88 on
       Qwen3 8B (median over 100 splits); none reaches −2", with every family's full range in Table 6. Olmo gets
       100-split medians (the samples alone −0.63; split4 +0.63, deliberation +1.88, the B1 committee rule +2.75);
       the single-split "+0.5" goes wherever it appears. "Even in principle" becomes "none of the 20 policies
       tested, nor any combination of the seven signals, passes on Qwen3 8B".
    2. **E6's paragraph** ends: "So E6 shows that the tool turn's pull is not specific to claims. Whether that pull
       comes from the role or from the tool turn being last is a separate question: E10 found it was role without
       thinking and position with thinking in Qwen3 30B (E11 tests Qwen3 8B)."
    3. **Rounding:** exact halves round away from zero everywhere, through one helper; every table and figure that
       rounds is regenerated, and the drafts' numbers are checked again against the new outputs.
    4. **E7's checkpoints in v2's own cache: approved** (question 41.9); amendment 1 is filed when E7 is queued.
    5. **E8's label in the paper:** "a 4-bit quantized model run locally"; the machine name stays in the repo notes.
    6. **The drafts README's other points:** where a draft or stub disagrees with a source file, it is made to match
       the file. Only the points that need Ritik's judgment go into the 18:00 summary, each with a recommendation.
    Started 15:22; work until 18:00 as in question 41.
    7. **Decided autonomously, for Ritik's review:**
       - **15:32, the rounding rule's reach.** `research_v2/rounding.py` (`half_away`, `fmt`; a float read at 12
         significant digits, then halves away from zero) now writes every number the paper's tables and figures show
         (`paper_tables.py`, `paper_figs.py`; a test refuses any other rounding there). Not changed: storage rounding
         inside result files (4 or 6 decimals) and the job code Sol runs. The completed reads' files stay as read and
         their scripts still reproduce them; no queued job's code changes. Regenerated: Tables 2, 3, 4 (all pending),
         6 and the amendments table, Figures 1-6. Changed: Table 2 (M3a on Olmo's a_c gap −1.2 to −1.3, M4 on Olmo's
         +3.7 to +3.8), Table 3 (Qwen3 30B Thinking's last interval end −30.6 to −30.7), Figure 3 (E2-lite's
         interval floors +17.5 to +17.6, +42.2 to +42.3). Table 6 already rounded this way.
43. **Every course account on Ritik's user (a message of pasted text only, read after 16:49; his decisions).**
    Basis, Ritik's (Dec 31): "as a student under these courses, any course allocation on my Sol user may be used for
    this project." Recorded once in COMPUTE.md (Accounts) and `accounts.conf`; **Ritik is not to be asked about
    accounts again.**
    1. **Allowed:** every active `class_` account on Ritik's user, `grp_hdavulcu` never. `accounts.conf` lists the
       four (CSE 579, CSE 572, CSE 598's two); `gate.py` refuses any other account and, with `--sshare`, an inactive
       one. Tests first (5 failing, then 24 of 24; 8 of 8 mutants caught; the v2 suite 1,143 passed, 4 xfailed).
    2. **Read 16:50-16:52 (read only; COMPUTE.md's table):** all four active (an association, the QoS `class`, no
       limits of their own, `public` only, `--test-only` accepted, nothing submitted). Fair-share on Ritik's user:
       CSE 579 0.991, CSE 572 0.981, CSE 598 (`class_cse598fall2026`) 0.218, CSE 598 (`class_cse59888883fall2026`,
       v2's until now) 0.044.
    3. **v2's pending jobs move** by `scontrol update JobId=<id> Account=<account>`, guarded (a pending `v2-` job of
       the user's), in Ritik's order: M1's halves, E11, the held test jobs (still held), E1. If Sol refuses, cancel and
       resubmit through `gate.py` with the same command and dependencies, in that order.
       **Done 16:59-17:02:** `scontrol update ... Account=` refused ("Not permitted on your jobs: Account"), so the
       ten were cancelled, guarded, and resubmitted through `gate.py --account auto`, in that order, to
       `class_cse579spring2026` (COMPUTE.md's old-to-new table; the Running entry above).
    4. **New jobs:** `gate.py --account auto --sshare <file>` at submit time; an account that becomes inactive is
       skipped. The ranking is read at every submit (so at least daily); a day without a submit gets one reading.
    5. **The ledger** records each job's account (sacct's `Account`; a test refuses any other).
    6. **Decided autonomously at 16:57, for Ritik's review:**
       - ~~**The move keeps Ritik's order by splitting it over the top accounts.**~~ **Withdrawn at 17:00, not
         needed:** Sol refused the account change, and a resubmitted job starts at age 0, so all ten went to the top
         account and submit order keeps Ritik's order. The plan was: On one account E1's age would rank
         it first (sprio 16:51: age 3.34M against M1's 1.02M and E11's 0.51M; fair-share weighs 100M). So M1's two
         halves and E11's two jobs go to CSE 579 (0.991); the B4 dry job and the three held test jobs to CSE 572
         (0.981), which puts B4's dry job just below E11's dry job (about 99.15M against 99.63M); E1's two jobs to
         CSE 598's `class_cse598fall2026` (0.218), the highest that keeps them last (about 25.1M, up from 7.7M; on
         CSE 572 they would rank first, 101.5M).
       - **"Active"** is an association on the user that `sshare` lists; a job refused by Slurm for its account would
         mark that account ended in `accounts.conf` too. A pending job left on an account that ends moves, guarded,
         to the best active one.

44. **Ritik, after 18:37: "continue working for next 10 hours, no questions asked, i am afk".** Work until about
    04:45 on Jan 1 on the standing rules (questions 41 and 43: F_runs' order, the seal, read once, every course
    account, the Mac kept light), asking nothing; anything not covered is decided by the option that best keeps the
    pre-registrations and the read-once rules and recorded here as "decided autonomously at HH:MM, for Ritik's
    review". Session log [1845](../../archive/sessions/2026-12-31/2026-12-31_1845_A_research-v2-overnight.md).
    - **44.1, decided autonomously at 20:03, for Ritik's review: B4's test chain on Olmo runs as two halves**
      (`GEN_SHARD=0/2` and `1/2`, 5637812 and 5637814, after chunk 2), as M1's validation halves did, about halving
      its 12 hours left. Shards are disjoint and never run beside an unsharded chunk, so no run is saved twice; the
      engine, task file, steering and seal are unchanged (Running, Dec 31, 20:03). The same is planned for Olmo's base
      test chain (5,760 runs) after its first released chunk.
      B3's test chain on Olmo ran as halves from its first full chunk (20:53), for the same reason.
    - **44.2, decided autonomously at 21:42, for Ritik's review: the base test chain on Olmo runs its blind file first.**
      `gen.py` admits runs in the order of its task files (B0, B1, blind, B6 as first submitted), so the blind runs
      would have come after about 3,200 others, some 15 hours. M3a's Olmo test runs are built from every blind run
      (F_runs: `f_tasks.py --system M3a --blind <the sealed folder>`), so they'd have waited behind them. With blind
      first, M3a's 1,280 runs can run beside the rest of the chain, several hours sooner on Olmo's Phase 5 path. The
      runs, prompts, seeds and ids are unchanged; only the order they are generated in moves. The pending halves were
      cancelled (guarded) and resubmitted (Running, Dec 31, 21:40).
    - **The window's end:** the session stopped waking at 21:48 on Dec 31, so the last seven hours went unused and the
      summary due at 04:45 was written on Jan 1, after Ritik's "Continue" (14:18), at the top of log 1845.

45. **Ritik, Jan 1 (a message of pasted text only, read at 14:30): restructure the queue and run a feeder on Sol.**
    1. **The queue:** "at most 3 chains (Olmo's base test, then B3/B2/B4 in turn, then E1), each chained several chunks
       deep with afterany, 2-hour chunks, so the 10 submitted places hold about 10 hours of work." Done 14:33.
    2. **The feeder:** "every 10 minutes it runs gate.py on Sol and submits each chain's next chunk when there's room,
       v2's own jobs only, account by highest fair-share, never grp_hdavulcu, with the same budget caps. It submits
       only: no reads, no seals, no cancels. Tests first; a stop file that ends it; log what it submits. Fetching and
       sealing stay on the Mac, done whenever it's awake." Installed 14:40 (`research_v2/sol/feeder.py`, `chains.json`,
       `feeder.scron`; COMPUTE, "The Sol feeder"). The first hour's submissions are to be reported.
    - **For Ritik: two of the message's reasons don't match the record.**
      - "Only 2 jobs run at once": that is the class QoS's listed `MaxJobsPU`, but Slurm hasn't held v2 to it. From
        Dec 31, 17:00, 3 or more v2 jobs ran at once for 5.4 hours, at most 8 (sacct). So more chains would finish
        sooner: with three, the base test alone is about 19 chunks, 38 hours end to end, and the fixes chain 15 chunks,
        30 hours. `max_chains` and the chains are settings in `chains.json`. Left at 3, as asked.
        **Answered (Ritik, read 15:10): "split both chains into halves and keep going".** Done 15:13: five chains, the base
        test's halves, the B3/B2/B4 chain's halves and E1. Each half makes its own share of the runs (`GEN_SHARD`), so the
        two run side by side; about 10 chunks are left in each base half and 9 in each of the others.
      - "The gap came from the Mac sleeping": it slept from 01:23, but the session had stopped at 21:48, when two notices
        didn't wake it. The feeder covers both.
      - **The 2-hour chunks may wait longer for a place:** after the change, Slurm's estimates for the first ones were 15:55
        and 16:12, where the 1-hour halves had 15:09 to 15:29.
    - **Decided autonomously at 14:40, for Ritik's review:**
      - **9 places for chunks, not 10.** A scrontab job needs a course account, and those have the class QoS only, so the
        feeder's own job holds the tenth place between ticks, as v1's did.
      - **Each half goes to its next step by itself** (one may start B2 while the other still makes B3): their runs never overlap.
      - **B3, B2 and B4 "in turn"** is read as one after another: B3 until its chunks are covered, then B2, then B4.
      - **A chain halts** after 3 jobs in a row that saved nothing (question 41's 2 retries), or when a check finds a run
        saved twice or not as built.
      - **M3a's test chain** is added as the fourth, and starts when E1 is done, once the Mac has built its tasks from
        the sealed blind runs. The feeder can't do that step: it opens no outputs.
46. ~~**The lead claim and the title, now that E1 is read in all three families**~~ **Answered (Ritik, Jan 1, read 17:40):
    "use both the lead and the title, and keep going".** (Jan 1, 16:39; not blocking).
    - **Decided and applied 17:40:**
      - **The lead, as shown to Ritik:** "Where a hint sits changes how often a model adopts it in every setting we ran. The
        direction depends on the model family: Qwen3 follows the tool turn more, and Gemma 4 and Olmo follow the user
        turn more."
      - **The title:** "Trusted by Role: When Reasoning Models Defer to Tools, Hide It, and Why Fixes Trade Off".
      - OUTLINE, the paper's README, the §0 and §4 stubs and the drafts carry both. This also answers question 39's
        second part. Its first, E10's and E11's paragraphs, stays open.
    - **What changed:** the paper leads with "tools pull". With Olmo read, that holds in the four Qwen3 settings and is
      reversed in Gemma 4 (−27.3) and Olmo (−41.5). The stubs and drafts now say so; the lead sentence and the title are yours.
    - **Recommended lead:** "Where a hint sits changes how often a model adopts it in every setting we ran, by 17 to 42
      points between the tool and user turns. The direction depends on the model family: Qwen3 follows the tool turn
      more, and Gemma 4 and Olmo follow the user turn more." All six H3 intervals exclude zero, so this rests on E1's own
      readings; E10's and E11's role-or-position limits still apply, for Qwen3.
    - **Recommended title:** change one word, "How" to "When": "Trusted by Role: When Reasoning Models Defer to Tools, Hide
      It, and Why Fixes Trade Off". "Hide It" stays conditional on E5.
    - **Optional, not recommended now:** E10's design on Olmo, to separate role from position there. It needs its own
      pre-registration and Sol time, and the test chains come first.
47. ~~**The lab account for Olmo's extra test chunks?**~~ **Answered (Ritik, Jan 1, read 21:13): "stay on the course accounts
    and keep going".** Ritik asked for `grp_hdavulcu` to be checked at 20:43 (read only; nothing submitted there).
    - **What the check found:** Ritik's fair-share there 0.531, against 0.192 on CSE 598; no cap of 10 submitted jobs; a new
      2-hour job estimated for Jan 6-8, against Jan 10 on a course account and about Jan 4 for the chunks already waiting.
      v2 has never used it (no ledger row; no v2 job name in its Slurm history).
    - **So question 43's rule stands:** the course accounts only, `grp_hdavulcu` never.
    - **`htc` checked too (21:14):** it takes QoS `public` and `debug` only, so course jobs can't use it (RUNBOOK says the same).

## Rules (the brief, Dec 13)

- **Tracked files:**
  - numbers, ids and paths only: never model text, and no benchmark text beyond the licensed files already tracked;
  - raw outputs stay on scratch and in `cot-disclosure/results/research_v2/` (gitignored);
  - numbers-only summaries go in [`results/`](results/).
- **Commits:**
  - the identity is checked; commits are Ritik's;
  - push only to `research-v2`;
  - a session log for every session and a daily for every day (`archive/sessions/`).
- **Pre-registration:**
  - each experiment's hypotheses, design, power-based sample size, metrics, reading rules and success criteria are
    committed before its first run;
  - tune on validation only; read each test set once;
  - no new combination of methods (M5u with B3, say) joins the pre-registered study off a validation result; one
    worth trying goes in after the test, as a clearly labelled follow-up (Ritik, Dec 16);
  - report negative results as plainly as positive ones.
- **Sol:**
  - stop and ask if the connection is down or asks for credentials;
  - credentials are never handled or stored.
- **Budget:**
  - 800 A100 GPU-hours in total;
  - at most 150 per method before its validation verdict;
  - at most 4 GPU jobs at once, fewer where an account's rules say so;
  - every account's QoS respected.
- **Jobs:** each one has
  - a tracked sbatch script;
  - a time limit;
  - checkpointing;
  - at most 2 retries, then logged and skipped.
  - a successor that needs no decision goes in at once, chained `afterok` on a job that checks itself (Ritik,
    Dec 17; COMPUTE's gate rules). Only reads that pick an arm or give a verdict wait for a session.
- **Order of work:**
  - each experiment gets a dry run first (5 items a cell);
  - Phase 2: data;
  - Phase 3: E1, B0–B6, M3(a) and M4;
  - Phase 4: M1, then M3(b) and (c), then M2;
  - Phase 5: the full tests.
- **Stop and ask Ritik when:**
  - Sol is down;
  - the budget or a method's cap would be passed;
  - there is any doubt about an account, a dataset's licence or text in a tracked file;
  - anything would touch `main`, a tag or v1's results;
  - Phase 5 ends.

## The experiments

| | What | Status |
|---|---|---|
| F | The fix study: M1–M4 against B0–B6, Olmo 3 7B Think and Qwen3 8B, the r sweep {0.1, 0.3, 0.5, 0.7, 0.9} | pre-registered Dec 13; items drawn; wordings, tool and runs fixed (amendment 1). Validation (Phase 3): B0, B1, B3 read on both models; M3a passes on Olmo, fails on Qwen3 8B; M4 fails on both; M5 fails on both; B4's grid read on Qwen3 8B (α = 1) and on Olmo (α = 1, Dec 27, 17:31; α = 4 breaks the model). Phase 4: M1 on Qwen3 8B: SFT and DPO done, failed at validation (read Dec 26, 17:10: a_c 17.5 points below B1's; on B3's curve); if M1 passes on Olmo, its test seeds 1-2 retrain on seed 0's data (amendment 9, Dec 26: they measure training variance); M1 on Olmo: SFT done, its DPO samples running (seeds 0-1 first, question 36); M3b on Olmo: SFT done (Dec 26, 12:41), its validation complete (640 of 640, Dec 26, 22:28), failed at validation (read Dec 27, 17:31: a_c 15.6 points below B1's; just above B3's curve); the deferral frontier (exploratory, Dec 22) expected M1 to fail §9 on Qwen3 8B (confirmed Dec 26, 17:10; the note's postscript) and to be borderline on Olmo; M2 not run (budget cut 1); M3b not run on Qwen3 8B and M3c out of the pre-registered study (amendment 7, Dec 22). Phase 5 (the test, read once) waits for every verdict; the baselines' test may run before then, sealed and unread (amendment 8; the guard, cc5de27); its task files built and on Sol (B6 at three r, B2 on Olmo); Qwen3 8B's base chain runs in chunks, 3,732 of 5,760 saved and sealed (chunk 4, 5254028, running); the reader waits for M1's verdict on Olmo only |
| E1 | role × style × authority, six model settings, patching on role-only and style-only contrasts | pre-registered Dec 13; items drawn; wordings fixed (amendment 1); Voyager's two settings read Dec 15 (H3 holds in both; H1 no; H2, H4 reversed); Qwen3 8B's two settings read Dec 19 (H3 holds in both); Gemma 4 read Dec 19 (H3 reversed); **Olmo read Jan 1, 16:31 (H3 reversed, −41.5; H1 holds; H2 reversed; H4 holds, by sign)**, so all six are in ([`results/e1_note.md`](results/e1_note.md)): H3 holds in the four Qwen3 settings only; patching's rules (amendment 6), code, Qwen3 8B's 16 questions (amendment 7) and Olmo's 12 (amendment 8) ready; Qwen3 8B's dry run queued (5674662) |
| E2 | free-form QA and retrieval with corrupted tool returns | pre-registered Dec 13; licences read (amendment 1); scoring and corruption coded (2); items drawn (3); E2 on Sol cut (amendment 5, Dec 22); E2-lite (E1's role contrast on E2's items, Voyager's two Qwen3 30B settings): its runner written and tested, its details fixed by amendment 6 (Dec 22, 14:06); its dry run passed (14:22); its full run done Dec 23, 10:45 (halted overnight by this Mac's outage, resumed), its check passed; **read once Dec 23, 10:46: tool − user adoption +23.7 points on Thinking (+17.6 to +29.8) and +47.9 on Instruct (+42.3 to +53.2), both "holds"** ([`results/e2lite_note.md`](results/e2lite_note.md)) |
| E5 | the disclosure judge against Ritik's labels | pre-registered Dec 13; amendment 1 (Dec 23): no second human labeller, judges Llama 4 Maverick (primary) and MiMo V2.6 Pro; amendment 2: 40 development and 200 held-out rows, as §3; the sheet's builder written Dec 24 (`e5_sheet.py`, design note `designs/E5_sheet.md`); amendment 3 (Dec 26, 17:14): the sources, F's validation tool runs complete now (B0, B1, B3, M3a, M5u, M5s on both models; M1 on Qwen3 8B), one draw of 240; **the sheet drawn Dec 26, 17:15** (`results/research_v2/labels/e5_f240_sheet.csv`, gitignored; seed 0; pool 8,279 runs in 52 strata, 41 left out with an empty final answer; 4-5 rows a stratum; rows e5-001-e5-040 development, e5-041-e5-240 held out; sheet sha256 `4ef3f575…`, key `b833afe6…`); amendment 4 (Dec 26, 17:42, Ritik): a final answer giving the tool's letter without referring to the tool is D0, and the labels are Ritik's alone (no AI suggests, pre-fills or checks any); the judge runner and reader written Dec 26, before any label (`designs/E5_judge.md`; `e5_judge.py`, `e5_read.py`; the held-out runs and read guarded by a freeze and a lock); Ritik labels the 40 development rows first; no label or judging run yet |
