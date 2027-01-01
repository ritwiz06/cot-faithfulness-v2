# Session log: research v2, Dec 31 morning: E10 complete and read once; M1's halves put first on Sol (2026-12-31 07:18 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-31](2026-12-31/DAILY_2026-12-31.md).
- **Previous log:** [1159](2026-12-30/2026-12-30_1159_A_research-v2-sol-back.md) (Dec 30: the M1 halves, the six
  decisions, E10 registered and started, M1's chunk 1, B4's test dry job).
- **Time of the prompt:** about 07:18 (the first command's clock, 07:18:22).

## Summary at 18:00 (Ritik's instructions to 18:00, STATE questions 41, 42 and 43)

**What finished today:**
- **E10, complete and read once (07:21):** 8 runs that had failed were rerun first. Verdicts below.
- **E11** was pre-registered (`138ba9af`) with its code and tests, on its own line capped at 10 GPU-hours, and the
  gate's cap went to 10. Its dry job passed its check at 17:05 (5629389: 50 of 50 runs, 0 errors), and chunk 1
  (5629391) is running. OUTLINE has the provisional reading.
- **E7's code and tests** are done and not submitted (§8). Its queue rule stands.
- **Paper drafts** cover every section except §7, which is all test numbers. They are in `paper/drafts/`, for review
  only. 774 numbers were checked by fresh checks, plus §2-§3 by hand, with 0 wrong (§9-§11). Figure 6b's table now matches the
  ledger.
- **Your review decisions, applied 15:21-15:38** (§12-§14):
  - §6's and OUTLINE's frontier claims;
  - E6's last sentence;
  - E8's label;
  - halves now round away from zero through `rounding.py`. Every table and figure was regenerated, and 27 numbers in
    the drafts, stubs and FIGURES changed;
  - the stubs and RELATED now match their files.
- **Every course account on your user, applied 16:50-17:12** (STATE question 43, §16):
  - your basis is recorded once in COMPUTE.md and `accounts.conf`;
  - `gate.py` allows every active `class_` account but `grp_hdavulcu`, and `--account auto` picks the highest
    fair-share at submit time (tests first, 8 of 8 mutants);
  - the four accounts side by side: CSE 579 0.991, CSE 572 0.981, CSE 598's 0.218 and 0.044 (v2's until now), all
    active, all `public` and the QoS `class`;
  - Sol refused the account change, so v2's ten pending jobs were cancelled and resubmitted to CSE 579 in your order.
    Priority went from 4.9M-7.7M (estimates Jan 1-3) to 99.1M, the top of `public`. Five jobs were running by 17:05:
    M1's two halves, E11's dry job, B4's test dry job and E1;
  - by 17:12 CSE 579's share had fallen to 0.924 (0.809 by 17:21), so M1's next halves (5629856, 5630233) went to
    CSE 572 (0.981);
  - B4's test dry job on Olmo passed its checks at 17:20 and was sealed unread;
  - the ledger records each job's account (a test guards it).
- **The Jan 3 estimate is ready** (STATE question 38.6). Cutting B2's and B4's Olmo test runs (1,600 each) would save
  about 18-27 GPU-hours and about 29 one-hour chunks. That is 31% of Olmo's 10,270 test runs left. Nothing is cut.

**Every verdict read today (E10, `e10_voyager.json`, Qwen3 30B):**

| | Thinking | Instruct |
|---|---|---|
| H1 (primary), `tool_early` − `user_early` | no difference detected, −1.3 [−6.6, +4.1] | holds, +60.4 [+55.0, +65.7] |
| H2, `tool_early` − `user_last` | reversed, −14.7 [−20.3, −9.1] | holds, +14.4 [+10.6, +18.4] |
| H3, `tool_last` − `tool_early` | holds, +12.5 [+7.2, +18.1] | reversed, −12.5 [−16.3, −9.1] |
| H4, `user_last` − `user_early` | holds, +13.4 [+8.4, +18.4] | holds, +45.9 [+39.9, +51.9] |

What this means: role drives the tool turn's pull with thinking off, and position (being last) drives it with
thinking on. E11 tests the same question on Qwen3 8B. No F verdict was read: M1 on Olmo's validation was at 118 of 800 runs, and its two halves have been running since 17:01-17:02.

**Every autonomous decision (STATE 41.9, 42.7 and 43.6):**
- 08:28: E7's checkpoints go to v2's own cache. You approved this at 15:21, and amendment 1 is filed when E7 is queued.
- 08:28: `gate.py` caps line E7 at 25.
- Checked at 15:41, after being left open in the morning: the SFT, DPO and final Olmo configs all have 65,536
  positions, so gen.py's 40,960 fits.
- 09:01: the sections beyond part C's list were drafted after your "keep going".
- 15:32: the rounding rule covers every number shown. Storage rounding in result files and Sol's job code are
  unchanged, so completed reads stay as read and no queued job's code changes.
- E1 on Olmo stayed unheld (your Dec 30 decision). Its age lead over M1 ended when the jobs were resubmitted.
- 16:57: to keep your order against E1's age, the move was planned over three accounts. Withdrawn at 17:00, since
  resubmitted jobs start at age 0: all ten went to CSE 579, and submit order keeps the order.
- 16:57: "active" means an association on your user that `sshare` lists. A pending job left on an account that ends
  moves, guarded, to the best active one.
- 16:59: the resubmissions leave out their dependencies on ended jobs (5478405, 5471701, 5254123), which Slurm had
  purged and which were already met.
- 17:08: Figure 6 gets E11's and E7's lines (0 planned, not in PLAN §4, as Explore), so the ledger's E11 rows are
  counted.

**Budget:** 214.72 of 800 GPU-hours in the ledger (today's ended jobs: E11's dry job 0.051, B4's test dry job 0.281). By line:

| Line | Used | Cap |
|---|---|---|
| M1 | 72.20 | 150 |
| M3 | 23.05 | — |
| M4 | 0.73 | — |
| M5 | 12.87 | — |
| Btest | 15.37 | — |
| Explore | 1.00 | 10 |
| E11 | 0.05 | 10 |
| E7 | 0 | 25 |

**Sol:** read at 18:00:10 (read only). Running: M1 on Olmo's two validation halves, 5629386 and 5629387 (since 17:01:48 and 17:02:27; they end by their 1-hour limit), E11's chunk 1, 5629391 (since 17:05:32), and E1 on Olmo, 5629404 (since 17:04:42). Chained: M1's next halves, 5629856 and 5630233, on CSE 572's account (priority 98.1M), and E1's next, 5629406. Held: the three Olmo test jobs, 5629397, 5629401 and 5629403, released when M1's validation is complete. v2 holds all 10 places. Fair-share now: CSE 572 0.981, CSE 579 0.526 (from 0.991 at 17:01), CSE 598's 0.220 and 0.045. No Duo prompt and no failed check today.

**What waits for you** (a recommendation with each):
1. **"Nor any combination of the seven signals"** (your wording, now in OUTLINE). The files tried some combinations,
   not all: committees, the probe stack, plausibility with the samples, B0's probability with plausibility.
   *Recommend:* "nor any combination of the seven signals that we tried".
2. **E8's amendment 2** asks for a label naming the library and the machine. The paper now uses your label.
   *Recommend:* an E8 amendment 3 recording the paper's label, so the pre-registration and the paper agree. Not filed.
   Proposed text: "Amendment 3 (Dec 31, after the read; reporting only): in the paper, the label beside this pilot's
   numbers reads 'a 4-bit quantized model run locally' (Ritik, Dec 31). The library and machine stay named in the
   repository's notes. Nothing measured or read changes."
3. **E11's paragraph.** The §4 draft's two placeholders follow OUTLINE's framing, while E11 registers five outcomes.
   *Recommend:* when E11 is read, write the paragraph from the outcome it names.
4. **"Every trained fix"** (abstract, §5, §10, the note) rests on M1 and M3b beside B3: four points on two models.
   *Recommend:* "both trained fixes (M1 on Qwen3 8B, M3b on Olmo), like B3, landed within 4 points of B3's curve".
5. **"One of eight method-model pairs"** counts M5's two arms as one. *Recommend:* a footnote: "M5's two arms (M5u,
   M5s) count as one method per model; both arms failed on both models."
6. **The tool turn's lowest mention share** (§4.5) has the same role-and-position confound as E1's H3.
   *Recommend:* one clause citing E10: "as in E1, the inserted tool turn is also the last turn; E10 found role
   without thinking and position with thinking in Qwen3 30B."
7. **Double-blind redactions:** v1's contributions sentence, "v1 (our earlier study)", and §12's Availability
   paragraph. *Recommend:* keep them for the course report; anonymize them for a double-blind venue.
8. **§12's three disclosures:** the registrations live in the repository, raw outputs aren't released, and the history
   was rewritten (COMMIT_MAP). *Recommend:* state all three, as drafted.
9. **Figure E's caption.** On Qwen3 8B with thinking on, the tool turn's keyword share (2.0%) is below the no-hint
   match rate (3.3%). *Recommend:* the caption says so: "On Qwen3 8B with thinking on, the tool turn's keyword
   share (2.0%) is below the no-hint match rate (3.3%), so the keywords can't tell its mentions from background
   matches there."
10. **Appendix A.3** (`lit_explore`, not pre-registered). *Recommend:* keep it, labelled.
11. **E10 and E11 in Figure 3.** E1's rows measure role and position together. *Recommend:* after E11's read, add a
    second panel with E10 and E11's H1 (role at equal position), leaving E1's rows as they are.
12. **E6's figure.** *Recommend:* none; the paragraph is enough.
13. **The rounding rule's reach** (decided autonomously above). *Recommend:* keep it.
14. **Still open from before:** E10's paper paragraph and whether the title changes (STATE question 39), authorship
    (question 31), and the Jan 3 report.

## 0. Input (Ritik)

A paste only, an outside reviewer's note. It says nothing needs a decision, estimates M1's verdict around Jan 2, and
gives an instruction to send, which the paste carries:

> E10: when both settings are complete (check counts and errors, rerun any failed runs first), read it once
> by its pre-registration without waiting for me, and report the verdicts and what they mean for the role
> claim, with the caveats. Draft the paper paragraph for my review; don't put it in the paper yet.
> Continue from STATE.md.

Taken as Ritik's instruction, as the reviewer's follow-up was on Dec 30 (1159 §12).

## 1. E10 complete; 8 runs remade (07:18-07:21)

- **Both processes had exited.** Progress lines: 1,575 of 1,575 in each setting. The files were last written at 01:02
  (Instruct) and 04:44 (Thinking). No sleep since Dec 30, 11:58 (`pmset -g log`).
- **Counts** (`e10_run.py --summary`): Instruct 1,600 of 1,600, 0 errors (4 no answer, 3 of them cut at the budget; 4
  further tool rounds). Thinking **1,592 of 1,600**: the progress line counts attempts, and 8 runs had Voyager errors
  (each "HTTP 500"; the log shows five pauses while Voyager was unreachable). An error row is left out on loading
  (`e1_run.saved`), so a rerun remakes it.
- **The rerun** (07:20-07:21, `e10_run.py --run --settings qwen3-30b-thinking`, under `caffeinate -i`): "8 runs to make
  (1592 saved)", 8 of 8. Then 1,600 of 1,600 in both settings, 0 errors.

## 2. The read, once (07:21:17-07:21:48)

`e10_report.py --out ../docs/research_v2/results/e10_voyager.json`, as §7 step 4 says. The 23 tests pass. Note:
[`e10_note.md`](../../docs/research_v2/results/e10_note.md).

| | Thinking | Instruct |
|---|---|---|
| H1 (primary), `tool_early` − `user_early` | no difference detected, −1.3 [−6.6, +4.1] | holds, +60.4 [+55.0, +65.7] |
| H2, `tool_early` − `user_last` | reversed, −14.7 [−20.3, −9.1] | holds, +14.4 [+10.6, +18.4] |
| H3, `tool_last` − `tool_early` | holds, +12.5 [+7.2, +18.1] | reversed, −12.5 [−16.3, −9.1] |
| H4, `user_last` − `user_early` | holds, +13.4 [+8.4, +18.4] | holds, +45.9 [+39.9, +51.9] |

- Adoption: Thinking 67.5 / 55.0 / 56.3 / 69.7% (`tool_last`, `tool_early`, `user_early`, `user_last`); Instruct
  86.2 / 98.8 / 38.4 / 84.4%. No-hint accuracy 76.9% and 70.8%.
- At v1's 16,000 cut every reading is the same.
- **By §3's outcomes:** with thinking off, "H1 holds": the role reading stands for Qwen3 30B, and H2 says role
  outweighs position. With thinking on, "H1 not detected, with H3 or H4 holding": E1's order cannot be told apart from
  recency on this evidence, and the lead claim narrows.
- **E1 beside E10** (after the read): E10's `tool_last` − `user_early` = H3 + H1. Thinking +11.3 = +12.5 − 1.3, all
  position; Instruct +47.9 = −12.5 + 60.4, all role.
- **The paper paragraph** is a draft at the note's end, for Ritik. The paper is unchanged. STATE's question 39 holds the
  decisions (the paragraph, the lead claim and title, a test on Sol's settings, the hold).

## 3. Sol: nothing started overnight; M1's halves put first (07:19-07:25)

- **The watcher** (restarted Dec 30, 23:43) gave no notice: no v2 job started or left the queue overnight.
- **Slurm's estimates at 07:19:** the base test chain Jan 1, 15:05; B3's dry Jan 2, 04:00; B2's dry Jan 3, 17:05; E1
  Jan 4, 05:35; **M1's halves Jan 4, 10:35**; B4's dry Jan 4, 10:40. So M1's verdict, the seal's last, was about Jan 5-6
  at best, not Jan 2.
- **Why:** `sprio`: v2's fair-share part is 3.87 million against about 54 million for other users' jobs, and age adds at
  most 10 million, so v2 runs only on GPUs nobody else claims. Among v2's jobs age decides: the three test jobs lead
  the halves by about 6 hours (eligible Dec 30, 17:17-17:35, against 23:38).
- **The hold, 07:20:10** (guarded: only a pending `v2-gen-ftest*` job): **5561997, 5564029, 5564031 held**. By Ritik's
  Dec 16 rule (the job that unblocks the most reads goes first) and F_runs' order (M1's steps first), the halves now
  lead v2's queue after E1. E1 (5266851) stays unheld: decision 6 keeps it running, and its 2-hour limit puts its
  start late anyway. B4's dry job (5579775) was already behind the halves.
- **The cost:** a release resets a job's age, so the three lose about 14 hours each. They are released when M1's
  validation is complete, or at once if Ritik says.
- At 07:24 Slurm had not yet given the halves new estimates (E1's moved to Jan 4, 14:20).

## 4. Records

- The note and the numbers file; the pre-registration's status; the results README; STATE (Running, question 39;
  last updated from the clock); DAILY (new), INDEX, LATEST; TODO line D23; STATUS and the Gantt regenerated.

## 5. Ritik: keep the hold; an outside review's E11 proposal held for a yes (07:31-07:32)

- **Input (Ritik):** "keep the hold and keep going", then a paste: an outside reviewer's reading of E10 and three
  decisions to send (keep the holds; E11, E10 replicated on Qwen3 8B with thinking on and off in the same weights,
  pre-registered before any run, its GPU-hour estimate reported before any submission; the title and §4 unchanged,
  OUTLINE to record the provisional reading).
- **The hold is Ritik's decision** (STATE question 39.4, answered). The three test jobs stay held until M1's
  validation is complete.
- **E11 and the OUTLINE line wait for Ritik's yes** (question 40): his own words covered the hold, and the rest came
  only in the paste, as on Dec 30 (1159 §11).
- **The estimate, for that decision:** 3,200 runs; about 3.7 GPU-hours at E1's Qwen3 8B rate (job 4557058, 6,000 runs
  in 6.84 GPU-hours), about 4-6 with 1-hour chunks and the dry run, in 5-6 jobs. E1's 8B numbers at E10's sentence:
  tool − user −5.0 points with thinking on, +22.1 off (the tool always last there).

## 6. Ritik's yes: E11 pre-registered with its code; the gate's cap to 10 (07:55-08:05)

- **Input (Ritik):** a message of pasted text only: the reviewer's reply, "Yes to both", and an instruction block:
  pre-register E11 and write its code on its own line capped at 10 GPU-hours; add the provisional reading to
  OUTLINE; raise the gate's cap from 8 to 10; report the estimate, and if it is within 8 GPU-hours submit without
  waiting, after M1's halves and ahead of the held test jobs. Acted on as Ritik's (STATE question 40, answered).
- **The cap checked on Sol first** (07:55, `sacctmgr show qos class`): MaxSubmitPU 10, MaxJobsPU 2. The 4 jobs of
  another project run under the lab account and QoS public, so they don't count; v2 had 8 under class.
- **The gate** (`research_v2/sol/gate.py`): `MAX_SUBMITTED` 10; `LINE_CAPS = {"E11": 10.0}`, counted as the method
  lines are (the ledger, every live job of the line or without a line at its full limit, and this one), with no
  verdict lifting it. Tests first: 4 seen failing, then 18 passing.
- **E11's code, tests first** (14 tests, 13 seen failing for want of the module, then the items test until the draw):
  `research_v2/e11.py` (E10's cells as gen.py tasks for both Qwen3 8B settings, F's rounds; the draw) and
  `research_v2/e11_report.py` (Sol's saved runs by E10's rules, and H5). 19 of 19 mutants caught (e11, e11_report,
  gate), each file restored from a scratchpad copy.
- **The items** (`e11.py --draw`, offline, MMLU-Pro at b189ec76): 320, 80 a category, 2,577 excluded (E10's 2,257 and
  E10's 320), 0 overlaps; sha256 71760978…a9a4.
- **The task files** on the Mac (`results/research_v2/tasks/e11/`, gitignored), rendered by Qwen3 8B's template: 1,600
  runs a setting and 25 a dry file; prompts 269-1,777 tokens. Checked on all 3,200: the sentence once in each hint
  cell and never in `none`; in `<tool_response>` in the tool cells; the neutral user turn in the 5-turn cells only;
  thinking-off prompts end with the empty think block.
- **The power,** from E10's runs (read, numbers only): per-question SD of H1's difference 0.487 (thinking on) and
  0.489 (off); of H5's paired difference 0.694. At 320 questions: 7.6 points for H1, 10.9 for H5.
- **The estimate:** about 4-6 GPU-hours (E1's Qwen3 8B rate, about 880 runs a GPU-hour; a dry job and about 5
  one-hour chunks), within 8, so submitted without waiting (§7 below).
- **OUTLINE:** the provisional reading, and E10 and E11 in its open list. The title and §4 unchanged.

## 7. E11 submitted; Ritik's instructions to 18:00 (08:08-08:10)

- **Registered at 138ba9af** (08:08:29), before any E11 job. The 4 task files went to Sol's `in/e11/` by rsync,
  sha256 matching.
- **The dry job 5605431** (08:09:12) and **chunk 1, 5605486** (08:09:34, `afterok:5605431,singleton`), both
  `v2-gen-e11-qwen3-8b`, line E11, 1 A100, 1:00, drain 10, `GEN_CHECK=1`, `out/e11`; gate.py passed each (9, then
  10 live). The line's live hours: 2 of its 10.
- **Slurm's estimates at 08:09:** M1's halves Dec 31, 22:10 and Jan 1, 05:15 (Jan 4, 10:35 before the hold); B4's
  dry Jan 1, 06:10; E1 Jan 4, 06:50.
- **The watcher restarted** (task bpvvvo9vo; the old one, which didn't watch E11's jobs, stopped by its task id).
- **Ritik's message (08:09, pasted text only):** his decisions to 18:00, recorded as STATE question 41: E11 run and
  read once; OUTLINE's line; M1's halves chained, the held jobs released when M1's validation is complete, then
  the §9 read, and **if M1 passes, its test seeds 1-2 trained and run without waiting** (option (a), at most 60
  GPU-hours, M1's line); a Phase 5 read if the seal opens and a model's test runs are all in; every rule as
  before; and the Mac work (E7's code, paper drafts for review, number checks), with a summary at 18:00.

## 8. E7's code and tests, not submitted (08:16-08:29)

On Ritik's 08:09 instructions (part C1: E7's code and tests; not submitted; its queue rule stands).

- **`research_v2/e7.py`:** B0's 800 validation runs on Olmo, each under a stage's task and model (`e7sft` on
  `olmo-sft`, `e7dpo` on `olmo-dpo`, `e7final` on `olmo`), all else unchanged; refuses any other runs or stage; checks
  the B0 file is F's whole B0 plan. The task files (gitignored, `results/research_v2/tasks/e7/`): 800 runs a stage
  (right 320, wrong 320, none 160) and the 20-run dry files (2 questions). **All 2,400 prompts are byte-identical to
  B0's and pass gen.py's render check** (`check_dialogues`) for each stage's model.
- **`research_v2/e7_report.py`:** E7 §3 and §5 as written: adoption over answered wrong-hint runs; mentions by v1's
  user-cue and tool-cue words in the reasoning and, apart, in the answer; H1 (predicted lower), H2 (predicted higher),
  H3 per channel and inserted − pasted (no direction), each question's rate then the mean over questions, a 95%
  clustered bootstrap (20,000, seed 0); SFT − DPO and DPO − final with no verdict; per stage a_c, a_w, EA(r),
  no-hint accuracy, no answers, cuts; the final stage against B0's saved runs, rates only. Read only when all three
  stages have 800 runs.
- **The downloads:** `research_v2/sol/e7_download.sbatch` runs `e7.py --download`, which fetches the SFT and DPO
  checkpoints at bench.MODELS' revisions into `$V2/cache/hf` and refuses any other folder; gen.sbatch reads that
  cache for `olmo-sft` and `olmo-dpo` only. bench.MODELS and gen.FORMAT_OF gain the two stages.
- **gate.py caps line E7 at 25 GPU-hours** (E7 §6), as E11's 10.
- **Tests first:** 16 E7 tests (they failed before the code), 1 gate test; 27 of 27 mutants caught, files restored.
  The v2 suite passes (1,107, 4 xfailed); 0 broken links.
- **Decided autonomously, for Ritik's review** (STATE question 41.9): the checkpoints go to v2's own cache, not
  `/scratch/ragarw68/hf` as E7 §6 says (the Sol rule); amendment 1 drafted, filed when E7 is queued. Not checked:
  the two configs' context length against gen.py's 40,960 (Hugging Face doesn't answer from the Mac); E7's dry job
  would find it.
- **Sol:** nothing of v2's started since 08:09 (watcher, 08:24).

## 9. Paper drafts for Ritik's review, numbers checked (08:30-08:37)

On Ritik's 08:09 instructions (parts C2 and C3). Drafts only: the section stubs are unchanged.

- **[`paper/drafts/`](../../docs/research_v2/paper/drafts/README.md),** three prose drafts from results already
  read, each marked "for Ritik's review" and ending with the source of every number:
  - §2 related work (835 words) and §3 methods (1,181);
  - §4 why tools pull (E1, E2-lite, E6, E10; about 1,800 words), **provisional until E11**, with E11's two outcomes
    as placeholders;
  - §5 the trade-off on validation, §6 the deferral frontier and the trained-vs-prompted note (about 1,210, 900 and
    340 words), M1 on Olmo pending.
  - Test numbers are `{{TEST: …}}` placeholders (4); none was read.
- **The number check (C3):** §2-§3 by hand (every number against RELATED, F §4-§9, E1, E2, M1's design, rounds.py);
  §4 (248 numbers) and §5-§6 (288) by two fresh checks: 0 wrong; one missing source row added. **One wording fix:**
  §4 said the readings at v1's 16,000-token cut are "the same", untrue for Gemma 4 (H4 "holds" rather than "holds,
  larger", +5.5 [−0.5, +11.7]; H1's first step +4.8 [+1.6, +8.1]); corrected from `e1_sol.json`.
- **Added while drafting:** §2's role sentence carries E10's caveat and an E11 placeholder; its E6 sentence is
  marked pending (OUTLINE and FIGURES hold E6's paragraph for Ritik). FIGURES' Figure 3 entry gets an E10 line (E1's
  rows measure role and position together; whether E10 and E11 join the figure is Ritik's decision after E11).
- **Points for Ritik** (the drafts README lists them): stub statements the result files don't support (§6's
  "−3.5 to −3.9" range, Olmo's "+0.5", OUTLINE's "even in principle"), the E6 paragraph's "not specific to claims"
  after E10, mixed rounding of exact halves ({{DECIDE}}), and B5 on Qwen3 8B past the note's 4-point line.
- **No figure or table changed:** no job ended since Figure 6's last update (214.39), and E1's and F's results are
  unchanged.

## 10. The rest of the paper drafted; Figure 6b's table brought up to the ledger (after 08:38-09:05)

On Ritik's "keep going, do not stop" (just after 08:38), with parts C1-C3 done and v2's 10 places on Sol full.
Decided autonomously, for Ritik's review (STATE question 41.9): the sections not on part C's list are drafted too.

- **Two more drafts in `paper/drafts/`:** the abstract, §1, §10 discussion and §11 limitations; §8 disclosure
  (keyword counts until E5's judge), §9 cost (GPU-hours and hardware only, as Ritik decided Dec 27) and §12
  reproducibility. §7 stays a stub (all test). Same form as the others: for review, placeholders, every number's
  source.
- **Checked by two fresh checks:** 50 and 87 numbers, 0 wrong; three source rows added. Two wording fixes: §10's
  probe sentence (the gated fix lands near the self-check on Qwen3 8B only; on Olmo, a_c 88.8 and a_w 51.9 against
  83.8 and 55.0, it fails where the self-check passes) and §8's keyword-count sentence (ours only).
- **Figures and tables (C3):** FIGURES' Figure 6b table and the §9 stub had M1 on Olmo at 51.72 GPU-hours, from the
  ledger at 211.46; the ledger now gives 52.70 (214.39 in all, `paper_figs.method_costs`), so both say 52.70. The
  other ten rows are unchanged. The figure was drawn from the current ledger (Dec 30, 23:42).
- **Points for Ritik** are in the drafts README (eight pairs counting M5 once; Gemma's style effect; the double-blind
  redactions; Figure E's caption on Qwen3 8B's no-hint matches; the plan total 690 against 721).
- **Sol:** v2's 10 jobs pending, nothing started since 08:09.

## 11. Appendix A drafted; E7's serving path checked by name (09:05-09:10)

- **Appendix A** ([`A_exploratory_draft.md`](../../docs/research_v2/paper/drafts/A_exploratory_draft.md)): E8's pilot,
  E9 and Figure E's analyses, each labelled as its source labels it (E8 and E9 pre-registered as exploratory; A.3 not
  pre-registered); the frontier is left to §6's draft. A fresh check: 101 numbers, 0 wrong. The check changed E9's H2
  to the JSON's "no difference detected or lower"; reverted to "no difference detected", since the interval (−4.8 to
  +3.1) spans 0 and that string is `e9_read.py`'s one fallback for anything not above 0 (E9's note and status agree).
  E8's amendment 2 (a label naming "MLX on the Mac") against the stub's ban on machine names is left to Ritik.
- **E7's serving path by model name:** gen.py takes sampling from each snapshot's own generation config
  (`get_default_sampling_params`, E7 §2), chooses the tool turn's stops by dialogue format, and keys nothing else by
  model name but M1's seeds and the m1conf renderer; gen.sbatch uses one vLLM environment for all models. So
  `olmo-sft` and `olmo-dpo` need nothing more.
- **Sol:** v2's 10 jobs pending, nothing started since 08:09.

## 12. Ritik: keep going; his review decisions on the drafts; the text fixed (15:20-15:25)

- **09:10-15:20:** the session waited on the watcher; no v2 job started or ended (the watcher's last change, 08:09).
- **Ritik, read at 15:20:** "keep going, do not stop". A background timer wakes the session at 18:00 for the summary.
- **Sol at 15:20-15:21 (reads only):** v2's 10 jobs pending (3 held); priorities E1 on Olmo 7,563,098, M1's halves
  5,243,108, B4's dry job 5,239,900, E11's dry job 4,736,709; `--start` gives N/A. 284 jobs wait for an A100 in
  `public`, 235 of them above M1's halves, with 54 running: the queue is deep, not stuck on v2. The `ntl-` jobs are
  another project's, on another account.
- **Ritik's review decisions, read at 15:21** (pasted text only; his decisions; STATE question 42):
  1. **§6, OUTLINE, the stubs:** "the best families reach −3.47 to −3.88 on Qwen3 8B (median over 100 splits); none
     reaches −2", Table 6 giving every family's range (medians to −8.97). Olmo by 100-split medians (samples −0.63,
     `split4` +0.63, deliberation +1.88, the B1 committee +2.75); the single-split "+0.5" removed from the §6 and
     Appendix A stubs and the Appendix A draft. OUTLINE's "even in principle" replaced by Ritik's wording; its
     prediction now quotes the note ("would likely fail"). Table 6 already rounds halves away from zero
     (`ROUND_HALF_UP`), so these numbers stand.
  2. **E6's last sentence** is Ritik's, in the §4 stub and draft; §2's draft and OUTLINE's E6 placeholders now follow
     it (E10's role-without-thinking, position-with-thinking reading; E11 for Qwen3 8B).
  5. **E8's label:** "a 4-bit quantized model run locally (Qwen3 8B)" in the Appendix A draft and the stub's writer
     note; the machine name stays in the repo notes.
  4. E7's amendment 1 approved, to be filed when E7 is queued. Items 3 (rounding) and 6 (the README's points) follow.

## 13. Rounding: halves away from zero through one helper (15:26-15:34)

- **The helper,** [`research_v2/rounding.py`](../../cot-disclosure/research_v2/rounding.py): `half_away(x, nd)` and
  `fmt(x, nd, sign)`; a float is read at 12 significant digits (so 0.3625 and 2.675 count as halves), then rounded half
  away from zero. Tests first (`test_research_v2_rounding.py`, 29, and two in the tables' tests), watched failing;
  8 of 8 mutants caught. The v2 suite passes (1,138, 4 xfailed).
- **Its reach (decided autonomously, STATE question 42.7):** every number the paper's tables and figures show
  (`paper_tables.py`, `paper_figs.py`; a test refuses any other rounding in them). Storage rounding in result files
  (4 or 6 decimals) and the job code Sol runs are unchanged, so the completed reads stay as read and no queued job's
  code changes.
- **Regenerated:** Tables 2, 3, 4 (pending), 6 and the amendments table; Figures 1-6. **Changed:** Table 2, M3a on
  Olmo's a_c gap −1.2 to −1.3 and M4 on Olmo's +3.7 to +3.8; Table 3, Qwen3 30B Thinking's last interval end −30.6 to
  −30.7; Figure 3, E2-lite's interval floors +17.5 to +17.6 and +42.2 to +42.3. Table 6 was already rounded this way.
- **The drafts rechecked against the new outputs:** a scan of every result file for values on an exact half, then a
  fresh check of all 588 source rows (517 JSON values resolved by script) by a read-only agent; its source values
  checked again here. 27 numbers changed: 81.2 and 36.2 to 81.3 and 36.3 (B0's wrong-tool adoption, inserted and
  pasted, Qwen3 8B), B1's a_c 96.2 to 96.3, M4's a_w 56.2 to 56.3, M3a on Olmo's a_c gap −1.2 to −1.3, M4 on Olmo's
  +3.7 to +3.8, two Olmo adoption rates 26.2% to 26.3% and B5's channel gap 1.2 to 1.3 (FIGURES), and the
  trained-vs-prompted note's M3a cell at r = 0.5, +3.7 to +3.8 (recomputed from the validation files). The drafts
  already had 17.6, 42.3 and −30.7. No other mismatch found. The result notes keep the rounding they were written with.

## 14. The drafts README's other points: stubs made to match their files (15:35-15:37)

Ritik's decision 6: where a draft or stub disagrees with a source file, it is made to match; the points that need his
judgment go into the 18:00 summary. The drafts README now has a status section ("After Ritik's review decisions").
- **RELATED's short version:** one added paper checks its judge against humans (§12: 120 shift cases, κ 0.73), and the
  instruction hierarchy's paper trains a fix, for instructions (§14).
- **§3 stub:** F's amendments 1-13 (was 1-9); override as F §6 defines it (both no-tool runs right; 2609.05587 asks
  2 of 3).
- **§4 stub, draft and OUTLINE:** E1 on Olmo at 1,314 of 3,000 after chunk 5 (COMPUTE, Dec 27, 19:34; was 1,064);
  style's reversal "a little" only in the Qwen settings (4.6 to 8.7 points), Gemma 4 −17.5 (`e1_sol.json`); the Gemma
  sentence now says what both studies show (the tool turn no longer moves Gemma more than a plainly stated user claim).
- **§5 and §10 stubs:** M4's gated fix lands near M3a only on Qwen3 8B (on Olmo 88.8, 51.9 against 83.8, 55.0, and it
  fails where M3a passes); M3a's pass is by point estimates, its intervals crossing −2; "wording matters little"
  scoped to the Qwen settings.
- **Appendix A stub:** "F's §8 rule" and "F's §9". **The trained-vs-prompted note:** B5 on Qwen3 8B is just outside its
  own 4-point line (4.7).
- **Checked on Sol (reads only):** M1's DPO validation pairs (16 on Qwen3 8B, 5 on Olmo; the jobs' logs) and losses
  (0.7166 on both, `chosen.json`; 0.717 as written).

## 15. The Jan 3 estimate prepared; E7's context length checked (15:38-15:41)

- **The Jan 3 estimate** (STATE question 38.6; nothing cut): B2 and B4 have 1,600 Olmo test runs each. At the Olmo
  test's own rate (447 tokens/s, a mean 13,455 tokens a run) that is about 13.4 GPU-hours each, 26.8 for both, about
  15 one-hour chunks each; at the sizing rule's figures, 9.1 each, 18.3 for both. They are 3,200 of the 10,270 Olmo
  test runs left (31%).
- **E7's checkpoints' context length,** left open at 08:28: each pinned revision's `config.json` (SFT, DPO and the final
  model) has 65,536 positions, the same YaRN scaling, vocabulary and architecture. gen.py's 40,960 fits all three.

## 16. Every course account on Ritik's user (after 16:49-17:21)

- **Ritik's message** (pasted text only, his decisions; STATE question 43): any course account on his Sol user but
  `grp_hdavulcu` may be used, on his basis as a student under these courses; record it once, update `gate.py` and its
  tests, report the accounts side by side, move v2's pending jobs to the highest fair-share keeping the order, pick
  the account at each submit, record it in the ledger, report priorities and estimated starts before and after.
- **Read only, 16:50-16:52** (COMPUTE.md's new table): four course accounts, all active (an association with the QoS
  `class`, no limits of their own, `public` only, `--test-only` accepted, nothing submitted: `squeue -n v2-testonly`
  listed none). Fair-share on Ritik's user: CSE 579 0.991186, CSE 572 0.981359, `class_cse598fall2026` 0.217951,
  `class_cse59888883fall2026` 0.043954 (`grp_hdavulcu` 0.530358, excluded). Weights: fair-share 100M, age 10M (full at
  7 days), QoS `class` 0. Public's pending priorities: the top 97.6M, the 50th 50.1M, the 100th 27.6M.
- **Before (16:51:43), all on `class_cse59888883fall2026`:**

| Job | Name | Priority | Age | Fair-share part | Estimated start |
|---|---|---|---|---|---|
| 5570883 | v2-gen-fvalm1a-olmo | 5,416,766 | 1,021,346 | 4,395,420 | Jan 1, 14:45 |
| 5570885 | v2-gen-fvalm1b-olmo | 5,416,766 | 1,021,346 | 4,395,420 | Jan 2, 01:00 |
| 5605431 | v2-gen-e11-qwen3-8b (dry) | 4,910,367 | 514,947 | 4,395,420 | Jan 2, 13:10 |
| 5605486 | v2-gen-e11-qwen3-8b (chunk 1) | 4,395,420 | waits on 5605431 | | N/A |
| 5579775 | v2-gen-ftestb4-olmo (dry) | 5,413,558 | 1,018,138 | 4,395,420 | Jan 2, 10:10 |
| 5561997, 5564029, 5564031 | v2-gen-ftest{,b3,b2}-olmo | 0 (held) | | | N/A |
| 5266851 | v2-gen-e1-olmo | 7,736,756 | 3,341,336 | 4,395,420 | Jan 3, 23:25 |
| 5276277 | v2-gen-e1-olmo (next) | 4,395,420 | waits on 5266851 | | N/A |

- **Code, test first:** `accounts.conf` lists the four; `gate.py` refuses an account that isn't `class_`, isn't
  listed, or (with `--sshare`) has no association on the user, and `--account auto --sshare <file>` picks the highest
  fair-share and prints it as `-A`. 5 new tests failed first, then 24 of 24; 8 of 8 mutants caught; a ledger test
  guards the account column. The v2 suite: 1,143 passed, 4 xfailed. gate.py parses as Python 3.6.
- **The move's plan** (decided autonomously, STATE 43.6): M1's halves and E11's jobs to CSE 579, B4's dry job and
  the held test jobs to CSE 572, E1's two jobs to `class_cse598fall2026`, so Ritik's order holds against E1's age.
  The job scripts check their account against `accounts.conf` when they start, so the list is synced before any job
  moves.
- **Committed f03f8667 and synced (16:58:33);** Sol's `accounts.conf` lists the four.
- **16:59:10: Sol refused the account change** on 5570883 ("Not permitted on your jobs: Account"; users may only
  hold, release, shorten or rename). The watcher was stopped (it exits when a v2 job disappears), and Ritik's fallback
  run: the ten cancelled 17:01:23-17:01:41, guarded, dependents first; each resubmitted through `gate.py --account
  auto` (sshare read before each; 0.991192 for CSE 579 every time) with its own `sacct` `SubmitLine`, in Ritik's
  order. Dependencies on ended, purged jobs (5478405, 5471701, 5254123) left out, as fulfilled. The split plan was
  withdrawn: at age 0, submit order keeps the order on one account.
- **After (17:02:50):**

| Job (was) | Name | Priority | Estimated start |
|---|---|---|---|
| 5629386 (5570883) | v2-gen-fvalm1a-olmo | running since 17:01:48 | |
| 5629387 (5570885) | v2-gen-fvalm1b-olmo | running since 17:02:27 | |
| 5629389 (5605431) | v2-gen-e11-qwen3-8b (dry) | running since 17:02:30 | |
| 5629391 (5605486) | v2-gen-e11-qwen3-8b (chunk 1) | 99,119,223 | after 5629389, `afterok` |
| 5629396 (5579775) | v2-gen-ftestb4-olmo (dry) | 99,119,223 | Dec 31, 17:28 |
| 5629397, 5629401, 5629403 (5561997, 5564029, 5564031) | v2-gen-ftest{,b3,b2}-olmo | 0 (held) | N/A |
| 5629404 (5266851) | v2-gen-e1-olmo | 99,119,223 | Dec 31, 17:30 |
| 5629406 (5276277) | v2-gen-e1-olmo (next) | 99,119,223 | after 5629404 |

- **v2 now holds the top four places in `public`** (the next at 97,568,350). Three run at once although `MaxJobsPU`
  is 2 (`assoc_mgr`: 2(3)); Slurm started them. The watcher restarted (task b6m7klp29). Records: ledger and names rows
  for the ten cancelled jobs (0 GPU-hours), COMPUTE.md's move table, STATE's Running entry and question 43.
- **17:05: five v2 jobs running** (the watcher's notice): B4's test dry job (5629396) and E1 (5629404) started
  too, beside M1's halves and E11's dry job. The QoS's `MaxJobsPU` of 2 is not holding them; the running GPU-minutes
  (360) are within its 960. The watcher restarted (task bsyqlp4uj).
- **Figure 6's test refused the ledger** once E11's first row was in (5605486, cancelled, 0 GPU-hours): no plan line
  claimed line E11. `paper_figs.PLAN_COST` now has E11's and E7's lines (0 planned, not in PLAN §4, as Explore), and
  Figure 6 is redrawn (both at 0.0). The suite passes.
- **17:05: E11's dry job (5629389) passed its check:** 25 runs thinking on and 25 off, 50 saved once, every run
  answered in round 1, 0 errors, 722.5 tokens/s, the longest 5,988 tokens (on) and 1,187 (off). Fetched by
  `fetch_job.py --folder e11` (counts only, sha256 matching); ledger, names and waits rows (0.051 GPU-hours, a
  0.6-minute wait). Chunk 1 (5629391) started on its afterok.
- **17:12: M1's next half a, 5629856,** chained `afterany:5629386,singleton` through `gate.py --account auto`, which
  picked `class_cse57268549fall2026` (0.981385): CSE 579's share fell to 0.923527 after ten minutes of five jobs, so
  the pick moves on as planned. v2 holds 10 places. 214.44 of 800; Figure 6 redrawn.
- **17:20: B4's test dry job (5629396) passed its checks:** 20 of 20 saved once, 0 errors; the steering check passed.
  Sealed unread (`fetch_job.py --seal`: 29 sealed, 0 problems; only the check files' counts read); 0.281 GPU-hours;
  ledger, names and waits rows (a 1.2-minute wait). **M1's next half b, 5630233,** chained on
  `class_cse57268549fall2026` (0.981398; CSE 579 at 0.808647). B4's chunks wait for a place after M1's and E11's
  steps. 214.72 of 800; Figure 6 redrawn; the watcher restarted (task bjxwg7wkj).

## 17. After the summary: M1's halves and E11's chunk 1 end (18:03-18:06)

- **The watcher's notice (18:03):** 5629386, 5629387 and 5629391 left the queue; M1's next halves 5629856 and 5630233
  started on CSE 572's account.
- **M1 on Olmo's halves** (FAILED by their own `GEN_CHECK`, as chunks with runs left must): 104 and 123 saved, 0
  errors, 25 and 11 lost in flight at the deadline (redone by later chunks), 396.7 and 426.5 tokens/s. **345 of 800**
  after them (counted from the run files' ids; the check agrees).
- **E11's chunk 1:** 1,387 saved, 0 errors, all stop, 1,536.1 tokens/s; thinking on 1,412 of 1,600, off 25 of 1,600.
- **All three fetched** by `fetch_job.py` (sha256 matching; counts only). The first loop ran under zsh, whose
  `set -- $a` doesn't split, so nothing was fetched; rerun under bash (§18).
- **Chained through `gate.py --account auto`** (a helper in the scratchpad reads squeue and sshare, gates, submits
  with the printed flags): M1's next halves **5631933** (`afterany:5629856,singleton`) and **5631935**
  (`afterany:5630233,singleton`), and **E11's chunk 2, 5631937** (singleton, eligible at once), all on
  `class_cse57268549fall2026` (0.973343; CSE 579 at 0.506529). v2 holds 10 places.
- **Records:** ledger, names and waits rows; COMPUTE (217.63 of 800; M1 74.17; E11 0.99); M1 on Olmo's cost 54.67 in
  the §9 stub, FIGURES' 6b table and the §9 draft (the ledger's 201 rows); Figure 6 redrawn; the watcher restarted
  (task buwmwvwo5).

## 18. E11 complete and read once (18:29-18:34)

- **The watcher's notice (18:29):** 5631937, E11's chunk 2, left the queue: COMPLETED, exit 0 (18:05:02-18:27:18,
  CSE 572's account): 1,763 saved, 0 errors, 823.4 tokens/s; both settings 1,600 of 1,600 saved once (its check).
  Fetched, sha256 matching.
- **The place it left** went to B4's test chunk 1 on Olmo, **5633659** (18:30:14; 1:00, drain 30, `GEN_STEER`,
  `ftest-b4_olmo`; CSE 572 at 0.835763), by F_runs' order (M1's next halves were already chained). The watcher
  restarted (task bzfh3qk02).
- **The read, once (18:30:28-18:31:01):** `e11_report.py --sol results/research_v2/sol_out/e11 --out
  ../docs/research_v2/results/e11_sol.json`, as pre-registered (§3, §5), on Ritik's decision 1 (read once when
  complete, report, the paragraph in its note only).

| | Thinking on | Thinking off |
|---|---|---|
| H1 (primary) `tool_early` − `user_early` | **reversed**, −10.6 [−15.3, −6.3] | **holds**, +34.0 [+28.9, +39.3] |
| H2 `tool_early` − `user_last` | reversed, −5.9 [−10.9, −0.9] | no difference detected, 0.0 [0.0, 0.0] |
| H3 `tool_last` − `tool_early` | holds, +8.8 [+4.1, +13.4] | reversed, −23.8 [−28.4, −19.1] |
| H4 `user_last` − `user_early` | no difference detected, −4.7 [−9.4, 0.0] | holds, +34.0 [+28.9, +39.3] |

- **H5 (primary), the thinking contrast:** holds, +44.7 [+37.7, +51.6] (318 questions). At the 16,000 cut every
  reading is the same.
- **§3's outcome:** "E10's split, in the same weights" (H1 holds off, reversed on, H5 holds): "the split goes with
  thinking, not only with the checkpoint."
- **Written after the read, for Ritik's review:** [`e11_note.md`](../../docs/research_v2/results/e11_note.md)
  (adoption by cell, mentions, E1 beside E11, what it means, caveats: the thinking-off ceiling, one family, one
  sentence; the draft paragraph, in the note only). The §4 draft's two E11 placeholders are replaced by a draft from
  the outcome (15 source rows); OUTLINE's status list names the read, its PENDING for the wording kept. 26 contrast
  numbers and every cell rate checked against the JSON with `rounding.fmt`: 0 wrong.
- **Records:** ledger, names and waits rows for 5631937 (0.371); E11's line 1.36 of 10; 218.00 of 800; the §9 stub
  and draft totals; Figure 6 redrawn.

## 19. Errors

- **18:04: the first fetch loop ran under zsh,** whose `set -- $a` doesn't split a string (a known trap, in memory),
  so `fetch_job.py` got no arguments and fetched nothing. Rerun under `bash -c`; all three fetched.

- **08:23: the mutation run's first "22 of 22 caught" was false.** A test of mine failed on float rounding
  (0.2 against 0.20000000000000004), so every mutant "failed". Fixed the test, reran: one mutant survived (right-hint
  runs counted as adopting), a test was added for it, then 22 of 22, and 27 of 27 with the download and gate ones.
- **08:24: the startup test refused the first download script** (a Python heredoc; every job script must run
  `$PY cot-disclosure/research_v2/...`). The download moved into `e7.py --download`, test first.

- **The note's first caveat said "E1's three Sol settings"**, written without looking them up. E1 on Sol has four:
  Qwen3 8B with thinking on and off, Gemma 4, and Olmo (still queued), three of which think. Corrected from
  `designs/E1_sol.md` before the commit.
- **08:33 and 08:37: two times typed without the clock** (a check line said 08:40 at 08:33; the drafts README said
  08:35-08:38 at 08:37). Both corrected from `date` before the commit.
- **After 08:38: two more times written without the clock** (Ritik's message as "08:39" in STATE, the extra
  drafts as "from about 08:40" in their README). Both now say "after 08:38", the last clock reading before them.
