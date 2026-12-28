# Session log: research v2, Dec 27, from 18:13: the paper's skeleton, from what is already read (2026-12-27 18:13 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-27](DAILY_2026-12-27.md).
- **Previous log:** [1727](2026-12-27_1727_A_research-v2-m3b-fails-b4-olmo-alpha.md) (the overnight stall; M3b fails §9
  on Olmo; B4's α on Olmo).
- **Time of the prompt:** before 18:13:52, the clock of this prompt's first command.

## 0. Input (Ritik)

A pasted instruction, taken as Ritik's request:
- while M1 on Olmo finishes, draft the paper's skeleton in `docs/research_v2/paper/` (the outline, section stubs and a
  figure list), from what is already read:
  - E1 and E2-lite (the role effect);
  - the channel split;
  - the validation trade-off plane, with every system placed on it;
  - the frontier note, with its dated prediction;
  - the cost figure.
- Every test number is a placeholder, and no test output is read.
- Add a descriptive note, labelled exploratory: on both models, every trained fix (B3, M1 on Qwen3 8B, M3b on Olmo)
  landed on or near B3's curve, while the only method to pass (M3a on Olmo) is prompted, not trained.
- Continue from STATE.md.

## 1. What was written (18:14-18:23)

- **`docs/research_v2/paper/`:**
  - `README.md`: the placeholder rules, `{{TEST: …}}`, `{{PENDING: …}}` and `{{DECIDE: …}}`;
  - `OUTLINE.md`: the story in five lines, and each section's claim, source and status;
  - `FIGURES.md`: six figures and the tables, with every system's validation (a_c, a_w) on both models;
  - `sections/00`-`12`: one stub each;
  - `exploratory_trained_vs_prompted.md`: the note.
  - At the commit: 23 test placeholders, 39 pending and 8 for Ritik to decide.
- **Read for it:** only committed result files (the f_validation, f_frontier, e1, e2lite and b4grid JSONs and notes),
  the pre-registrations, PLAN §4 and the ledger. **No test output, sealed or not, was opened.**
- **Checked:** every number against its JSON (a script); 112 relative links, 0 missing; the repo's hygiene and link
  tests (13 passed).
- **Pointers:** `docs/research_v2/README.md` (the paper folder); `results/README.md` (the exploratory note).

## 2. What the drafting found (no new data; arithmetic on read numbers)

- **The exploratory note holds as stated, with a definition and two qualifications:**
  - **The definition:** "on or near B3's curve" here means EA within 4 points of B3's at every r. The line was set
    after looking.
    - M1 on Qwen3 8B is within 3.8 points; M3b on Olmo within 2.4.
  - **"Trained"** means the model's weights change. M4 trains only a probe, and its answers are M3a's, so it counts as
    untrained. B4 steers.
  - **Not specific to training:** untrained systems reach B3's curve too. M5s on Olmo is within 2.5 and B5 on Olmo
    within 3.8 (B5 on Qwen3 8B within 4.7).
  - **Prompted isn't enough:** M3a fails on Qwen3 8B, and M4 and M5 fail on both models.
  - **The cleanest contrast:** M3a against M3b on Olmo. They share the blind runs and the tool runs, and differ only
    in whether the second pass is prompted or trained. Training moved it from (83.8, 55.0) to (69.4, 59.4), and from
    passing to failing.
- **Above the B1-B3 line isn't the same as passing §9.**
  - On Qwen3 8B, M3a, M4, M5u and M5s sit 4.2 to 6.1 points of a_w above the straight line, yet fail.
  - §9 needs about B1's a_c and B3's a_w at once (EA is linear in r, so r = 0.1 and 0.9 bind).
  - Qwen3 8B's baselines are 19.1 points of a_w apart, Olmo's 5.6.
  - The region test from B1's and B3's points reproduces every §9 verdict: only M3a on Olmo falls inside. Figure 2
    shades that region.
- **E2-lite's "17 and 50 points" comparison** is E1's plain, no-authority cell (E2's amendment 6), not E1's pooled H3
  (27.4 and 36.7). The stubs say which.

## 3. Sol (the watcher)

- Running at 18:23: M1's chunk 10 (5253999), the baselines' test chunk 4 (5254028) and E1's chunk 5 (5254029).
- Chained: M1's 11 and 12, the test's 5, and E1's 6.
- **18:30:29: M1's chunk 10 (5253999) ended** (17:31:17-18:30:29 on sg017, 0.987 GPU-hours): stopped at its
  deadline, 108 admitted, 97 saved, 11 lost in flight (144,962 tokens), 0 errors; 2,012 of 2,976. Copied (3 files,
  sha256 matching). Chunk 11 (5254000) started 18:31:03 on sg236; chunk 13 (5257892, `afterany:5254121,singleton`)
  chained through `gate.py` at 18:33:12, keeping two chunks ahead.
  - **The samples are lengthening:** chunks 8, 9 and 10 averaged 7,472, 11,086 and 13,800 tokens.
  - **Question 36's projection** with the running mean (6,852 tokens a sample, 1.66 million a GPU-hour):
    the 3,860 left on all four seeds take about 15.9 GPU-hours, so M1's line is about 107, under 120.
  - **At chunk 10's own length and rate** it would be about 130, past 120. Recomputed at every chunk. If the
    rule's projection passes 120: seeds 0-1 only, and Ritik is asked.
  - 187.99 of 800 (M1 60.72). (The running total was 187.006, shown as 187.01.)
- **18:36: Ritik's decisions on the skeleton** (a pasted reply, taken as Ritik's), applied at 18:38:
  - **The working title:** "Trusted by Role: How Reasoning Models Defer to Tools, Hide It, and Why Fixes Trade Off"
    ([OUTLINE](../../../docs/research_v2/paper/OUTLINE.md)). "Hide It" stays only if E5's judge passes; otherwise
    `{{DECIDE: title wording on disclosure}}`.
  - **Queue waits aren't in the paper.** §9's waits bullet and its `{{DECIDE}}` are gone; §12 and FIGURES give the
    appendix's compute line, GPU-hours and hardware only (A100 80 GB; the final GPU-hours a `{{PENDING}}`).
  - **The repository:** §12 cites a tag of ritwiz06/cot-faithfulness-v2 made at submission (`{{DECIDE: tag}}`,
    Ritik's to make), with shrey-Bish/cse598-cot-faithfulness at `v1.0.0` as the origin. The paper's README gained
    "For a double-blind venue": an anonymized copy at submission, and what in the repository names its authors (the
    `By:` lines, the session logs, `team_identities.txt`, the course and the cluster).
  - **Authorship** stays open (question 31).
  - **The exploratory note:** its post-hoc definition and both qualifications are marked to keep in the final text
    (the note, §0, §5, §10).
  - Placeholders now: 23 `{{TEST}}` (unchanged), 40 `{{PENDING}}` and 7 `{{DECIDE}}`.
- **Ritik's prompt after 18:39: question 36 changed, seeds 0-1 only, now** (recorded 18:58). The decision is on cost
  and calendar (chunks 8-10: a mean 7,472, 11,086 and 13,800 tokens a sample), before any pair count is known.
  - **Seeds 2-3:** no job was queued (`sacct`'s submit lines: 5254000, 5254121 and 5257892 all read
    `in/m1/m1dpo_olmo_s01.jsonl.gz`), so nothing was cancelled.
  - **`dpo_set --seeds 0,1`** (tests first; [M1's design](../../../docs/research_v2/designs/M1_calibrated-deference.md),
    note of Dec 27): seeds 0-1's tasks alone, each output still needed once; the 80 seeds 2-3 outputs saved before the
    switch are left out and counted. 1 new test, 8 of 8 mutations caught; v2's suite 735 passed, 4 xfailed.
  - **On the copies** (read only): it stops as it should, "964 of 2976 tasks have no output", with nothing written and
    no pair counted.
  - **Seeds 0-1's 964 left:** about 4.0 GPU-hours at the running mean, about 9.8 at chunk 10's length; M1's
    line about 95-101. Under 64 training pairs, M1 on Olmo is its SFT adapter.
  - Agreed: the paper keeps "landed on or near B3's curve", not "blanket distrust".
- **19:10:56: the baselines' test chunk 4 (5254028) ended** (17:31:17-19:10:56 on sg032, 1.661 GPU-hours): ended by
  its drain (emptied in 9.4 minutes), 861 admitted, 861 saved (blind 788, B6 73), 0 lost, 0 errors; 4,593 of 5,760.
  Copied (4 files, sha256 matching) and sealed at 19:12:46, 1.8 minutes after it ended; only counts looked at
  (`f_seal.py check`: 11 sealed, 0 problems; verdicts missing: M1 on Olmo). The watcher, which ends at each job's end,
  was restarted. Chunk 6 (5260835, `afterany:5254122,singleton`) chained through `gate.py` at 19:13:30; the 1,167
  runs left are all B6's. 189.65 of 800 (Btest 6.69).
- **19:30:12: M1's chunk 11 (5254000) ended** (18:31:03-19:30:12 on sg236, 0.986 GPU-hours): stopped at its
  deadline, 119 admitted, 116 saved (58 a seed), 3 lost in flight, 0 errors; 2,128 of 2,976 (848 left). A mean 12,915
  tokens a sample (a median 11,975; 2 at the cap). Copied (3 files, sha256 matching); the watcher restarted.
  - **Seeds 0-1's 848 left:** about 3.7 GPU-hours at the running mean (7,179 tokens, 1.65 million a
    GPU-hour), about 7.2 at chunk 11's length; about 7-8 more 1-hour chunks. M1's line about 95-99.
  - Chunks 12 (5254121, Slurm's estimate 20:06) and 13 (5257892) stay two ahead; nothing new chained. 190.64 of 800.
- **19:31:51: M1's chunk 12 (5254121) started** on sg019 (wait 1.7 minutes). The watcher, which ends at each start
  or end, ended at 19:33; it was restarted at 19:34.
- **19:34:00: E1's chunk 5 (5254029) ended, found at 20:31.** It ended between my check at 19:33:57 and the watcher's
  restart, so the watcher never saw it. **A gap in the watching:** a job that ends just before a restart isn't in the
  new watcher's list. Nothing was lost, as chunk 6 was already chained. 250 saved, 9 lost in flight (1,314 of 3,000);
  FAILED only by its own `GEN_CHECK` on the 1,686 runs left (0 prompt or token differences, 0 saved twice). 2 model
  calls, the first in E1 on Olmo: E1's `lookup`, which is answered with the hint again by design (`designs/E1_sol.md`;
  the check reports calls with no rule). Copied (4 files, sha256 matching).
- **20:31:02: M1's chunk 12 ended** (0.986): stopped at its deadline, 107 admitted, 94 saved, 13 lost in flight, 0
  errors; 2,222 of 2,976 (754 left). A mean 14,292 tokens a sample (a median 12,019; 9 at the cap). Copied (3 files,
  sha256 matching). Seeds 0-1's rest: about 3.5 GPU-hours at the running mean, 7.9 at chunk 12's length;
  about 7 chunks; M1's line about 96-101. Chunk 13 (5257892) started 20:31:40 (wait 0.6 minutes).
- **20:32: chained through `gate.py`:** M1's chunk 14 (5266849, `afterany:5257892,singleton`) and E1's chunk 7
  (5266851, `afterany:5254123,singleton`).
- **20:33: the baselines' test chunks 5 and 6 (5254122, 5260835) shortened from 2:00 to 1:00** (guarded
  `scontrol update TimeLimit`; their age kept). At 20:32 Slurm estimated chunk 5's start for Dec 28, 19:00, and E1's
  chunk 6 for Dec 28, 22:55. There's no reservation on Sol: v2's jobs (priority about 2.6 million against the public
  partition's top 90.6 million) start only by backfill, where 1-hour holes come often (M1's last four chunks waited 0.6-1.7
  minutes). The B6 runs left are short (chunk 4: a mean 6,560 tokens at 974 tokens/s), so 1-hour chunks suit them.
  E1 stays at 2:00 by question 35's option (A): a run takes about 40 minutes at 64 in flight.
- 193.61 of 800 (M1 62.69, E1 28.41).
- **20:42:05: the baselines' test chunk 5 (5254122) started** on sg239, 9 minutes after its limit was shortened to
  1:00 (eligible since 19:10:56: a wait of 91.2 minutes). The watcher restarted at 20:44, with nothing due to end within
  minutes.
- **21:10:02: E1's chunk 6 (5254123) started** on sg029, a wait of 96.0 minutes from chunk 5's end. Slurm had
  estimated Dec 29, 02:30 (at 20:33) and Dec 30, 10:50 (at 20:35), so its estimates for v2's jobs are loose bounds. The
  watcher restarted at 21:11; M1's chunk 13 was 20 minutes from its end.
- **21:19:22: the baselines' test chunk 5 (5254122) ended** (20:42:05-21:19:22, 0.621 GPU-hours; its first 1-hour
  chunk): ended by its drain (from 21:12:05, emptied in 7.1 minutes), 353 saved (B6), 0 lost, 0 errors; 4,946 of
  5,760. Copied (3 files, sha256 matching) and sealed at 21:20:58, 1.6 minutes after it ended; only counts looked at
  (12 sealed, 0 problems; verdicts missing: M1 on Olmo). Chunk 7 (5270217, 1:00, `afterany:5260835,singleton`) chained
  through `gate.py` at 21:21; 814 runs left, all B6's. The watcher restarted at 21:20 with M1's chunk 13 in its list.
  194.23 of 800 (Btest 7.31).
- **21:30:49: M1's chunk 13 (5257892) ended** (0.986 GPU-hours): stopped at its deadline, 111 admitted, 102 saved (51
  a seed), 9 lost in flight, 0 errors; 2,324 of 2,976 (652 left). A mean 12,872 tokens a sample. Copied (3 files,
  sha256 matching). The 652 left: about 3.2-6.3 GPU-hours, about 6 chunks; M1's line about 97-100. Chunk 15
  (5270730, `afterany:5266849,singleton`) chained through `gate.py` at 21:33.
- **21:32:33: the baselines' test chunk 6 (5260835) started** on sg046 (a wait of 13.2 minutes). 195.22 of 800.
- **21:34:33: M1's chunk 14 (5266849) started** on sg236 (a wait of 3.7 minutes).
- **22:07:30: the baselines' test chunk 6 (5260835) ended** (21:32:33-22:07:30, 0.583 GPU-hours): ended by its drain
  (emptied in 4.7 minutes), 396 saved (B6), 0 lost, 0 errors; 5,342 of 5,760 (418 left). Copied (3 files, sha256
  matching) and sealed at 22:09:53, 2.4 minutes after it ended; only counts looked at (13 sealed, 0 problems). Chunk 8
  (5272248, 1:00, `afterany:5270217,singleton`) chained through `gate.py` at 22:10, in case chunk 7 leaves runs.
  195.80 of 800 (Btest 7.89).
- **22:33:45: M1's chunk 14 (5266849) ended** (0.987 GPU-hours): stopped at its deadline, 106 admitted, 94 saved (47
  a seed), 12 lost in flight, 0 errors; 2,418 of 2,976 (558 left). A mean 14,353 tokens a sample. Copied (3 files,
  sha256 matching). The 558 left: about 2.8-5.9 GPU-hours, about 5-6 chunks; M1's line about 97-101. Chunk 16
  (5273769, `afterany:5270730,singleton`) chained through `gate.py` at 22:34. 196.79 of 800.
- **22:37:27: the baselines' test chunk 7 (5270217) started** on sg239 (a wait of 30.0 minutes); **22:46:54: M1's
  chunk 15 (5270730)** on sg019 (13.2 minutes).
- **23:02:57: E1's chunk 6 (5254123) ended** (21:10:02-23:02:57, 1.882 GPU-hours): ended by its drain (emptied in 22.7
  minutes), 275 saved, 0 lost, 0 errors; 1,589 of 3,000. FAILED only by its own `GEN_CHECK` on the 1,411 runs left (0
  prompt or token differences, 0 saved twice, no new model calls). Copied (4 files, sha256 matching). Chunk 8 (5276277,
  `afterany:5266851,singleton`) chained through `gate.py` at 23:05. About 5-6 more 2-hour chunks. 198.67 of 800.
- **23:12:03: the baselines' test chunk 7 (5270217) ended: done.** The last 418 runs saved (B6), 0 lost, 0 errors.
  **Qwen3 8B's base chain is complete:** 5,760 of 5,760 (B0 and B1 1,600 each, blind and B6 1,280 each), 8.29 GPU-hours
  with its dry job. Copied (3 files, sha256 matching) and sealed at 23:14:07, 2.1 minutes after it ended; only counts
  looked at (14 sealed, 0 problems; verdicts missing: M1 on Olmo).
- **23:15:16: chunk 8 (5272248) cancelled** while pending (guarded to its name and state): nothing left for it.
- **23:15: B3's test chain on Qwen3 8B submitted,** next by [`designs/F_runs.md`](../../../docs/research_v2/designs/F_runs.md)'s
  order (Qwen3 8B first; a place only where M1 needs none):
  - **the dry job,** 5276980 (`v2-gen-ftestb3-qwen3-8b`: the 5-question file, 50 runs; 1 A100, 1:00, drain 5,
    `GEN_CHECK=1`; `GEN_LORA=b3=out/b3-train-qwen3-8b/final/adapter`, the adapter validation served, sha256
    `6d0dca44…`, as in the task files);
  - **chunk 1,** 5277006 (the 1,600-run file; 1:00, drain 30; `afterok:5276980,singleton`).
  - **Then** Olmo's base, B3 and B2 chains as places free. B4 on Olmo waits for question 34's amendment. Places kept
    free for M1's and E1's next chunks.
- 199.25 of 800 (Btest 8.47).
- **23:44:24: B3's test dry job on Qwen3 8B (5276980) started** on sg039 (a wait of 29.1 minutes).
- **23:46:03: M1's chunk 15 (5270730) ended** (0.986 GPU-hours): stopped at its deadline, 112 admitted, 102 saved, 10
  lost in flight, 0 errors; 2,520 of 2,976 (456 left). A mean 13,553 tokens a sample. Copied (3 files, sha256
  matching). The 456 left: about 2.4-4.4 GPU-hours, about 4-5 chunks; M1's line about 98-100. Chunk 17
  (5279935, `afterany:5273769,singleton`) chained through `gate.py` at 23:47. 200.23 of 800.
- **23:51:04: B3's test dry job on Qwen3 8B (5276980) passed** (6:40, 0.111 GPU-hours): `GEN_CHECK` 50 of 50 saved
  once, 0 prompt or token differences, 0 model calls, all stop, every run on B3's adapter `6d0dca44…`. Copied (4 files,
  sha256 matching) and sealed at 23:54:11 (15 sealed, 0 problems); only counts looked at. Its chunk 1 (5277006,
  afterok) is free to start; chunk 2 (5280519, `afterany:5277006,singleton`) chained through `gate.py` at 23:54.
  200.35 of 800 (Btest 8.58).

## 4. Dec 28 (no new prompt; the work continues)

- **02:44:01: M1's chunk 16 (5273769) started** on sg006 (a wait of 178.0 minutes from chunk 15's end). The Mac stayed
  awake through the night (`caffeinate` held from 23:54 to 02:45 without a break).
- **02:54:55: B3's test chunk 1 on Qwen3 8B (5277006) started** on sg006 (183.8 minutes from its dry job's end). E1's
  chunk 7 (5266851; 2:00, kept by question 35's option (A)) is estimated for Dec 30, 02:05.
- **02:56-03:02: Figure 2's validation panels drawn,** the first figure script
  ([`paper_figs.py`](../../../cot-disclosure/research_v2/paper_figs.py); the dataviz method's palette and mark specs):
  - the trade-off plane, a_w against a_c, on both models: every system with a validation point, B4 hollow (its grid's
    40 questions), the B1-B3 line dashed, and §9's point region shaded;
  - colour by role only: baselines grey, trained fixes blue, untrained methods orange; each point named, and the pass
    marked "(passed)";
  - **tests first** (13): the region against `f_frontier.gate`'s point estimates on every placed system and a 41 × 41
    grid; a recorded pass inside and a failure on the floor or on acceptance outside; files that disagree refused; a
    file named as a test file refused. 6 of 9 mutations caught at first. Two misses were real: a redundant override,
    removed; and a region with no area (a corner or an edge) gave a polygon, now none (tested; its mutation now caught). The third (`>` for `>=`
    on a polygon corner exactly on a boundary) changes no figure. v2's suite: 748 passed, 4 xfailed.
  - Two draws are byte-identical. Labels placed by eye after the first render (Olmo's B3, M5s, B4 and M5u had crossed).
  - **On validation only M3a on Olmo sits inside the region,** and it passed; nothing inside failed. The caption must
    say the shading leaves out "more than 0 at two or more r".
  - Files: [`figures/fig2_tradeoff_validation.pdf`](../../../docs/research_v2/paper/figures/fig2_tradeoff_validation.pdf)
    and `.png`; [FIGURES](../../../docs/research_v2/paper/FIGURES.md)'s Figure 2 entry says what is drawn and what isn't
    yet (the frontier's policies; M1 on Olmo, which appears once its validation file is committed).
- **03:02-03:06: Figure 3 drawn** (`paper_figs.py --figure 3`; tests first, 5 tests, 5 of 5 mutations caught): E1's
  H3, tool − user adoption of the same wrong hint, one row per setting with its 95% interval, number and reading;
  E2-lite's two pooled rows after E1's. Olmo's row reads "not read yet" until E1 on Olmo is read. A setting the figure
  doesn't name is refused. The numbers drawn match FIGURES.md's table. Two draws byte-identical; v2's suite 753 passed,
  4 xfailed. Committed as 746b1e3 (Figure 2), then this.
- **03:07-03:09: Figure 4 drawn** (`paper_figs.py --figure 4`; 6 tests, 5 of 5 mutations caught; the unknown-system
  refusal's test was written after its code, and its mutation is caught): per model, every system's wrong-tool
  adoption on the inserted tool turn and on the pasted block. **What it shows beyond B0** (descriptive, F §10, no
  verdict): on Qwen3 8B every system but B3 adopts more from the inserted turn (B5 by only 1.2 points); on Olmo every
  system but M5u and B5 adopts more from the pasted block. a_w by channel and pasted − inserted EA stay in the table.
  Figure 2 redrawn byte-identical after the shared code moved; v2's suite 758 passed, 4 xfailed.
- **03:10-03:13: Figure 5 drawn** (`paper_figs.py --figure 5`; 3 tests, 4 of 4 mutations caught): the deferral
  frontier (exploratory), modal(t) and sample(t) over their thresholds, the oracle, B1, B3 and M1 (Qwen3 8B; Olmo's not
  validated yet), the B1-B3 line and §9's region; the frontier file's B1 and B3 must match the validation files'. The
  best policy ringed: sample(6) fails on Qwen3 8B (−6.1), modal(7) passes on Olmo (+0.25). One fault found by the first
  draw: M1 was looked up on Olmo, where it isn't validated yet (fixed; the drawing test caught it). Figures 2-4
  redrawn byte-identical; v2's suite 761 passed, 4 xfailed. Left: Figure 1 (EA against r) and Figure 6 (cost).
- **03:14-03:18: Figure 1's validation panels drawn** (`paper_figs.py --figure 1`; 4 tests, 5 of 5 mutations caught):
  **as small multiples, not one panel per model as FIGURES planned,** because ten EA lines on one panel cross
  unreadably near r = 0.9. One cell per method and model: the method's EA(r) against B1's and B3's, §9's floor (2
  points under the higher baseline) shaded, the verdict in the corner; M3b on Qwen3 8B "not run (F's amendment 7)",
  M1 on Olmo "pending". Each line computed from a_c and a_w and tested against the EA in the validation files. A
  `{{DECIDE}}` placeholder in FIGURES for Ritik (small multiples or the planned panel). Figures 2-5 redrawn
  byte-identical; v2's suite 765 passed, 4 xfailed. Left: Figure 6 (cost).
- **03:41:18: B3's test chunk 1 on Qwen3 8B (5277006) ended** (02:54:55-03:41:18, 0.773 GPU-hours): ended by its drain
  (emptied in 16.2 minutes), 228 saved, 0 lost, 0 errors, every run on B3's adapter `6d0dca44…`; 278 of 1,600 (1,322
  left). A mean 8,565 tokens a run at 739 tokens/s. Copied (3 files, sha256 matching) and sealed at 03:44:00, 2.7
  minutes after it ended; only counts looked at (16 sealed, 0 problems; verdicts missing: M1 on Olmo). At about 228 a
  1-hour chunk, about 6 more chunks (about 4.5 GPU-hours). Chunk 3 (5304532, `afterany:5280519,singleton`) chained
  through `gate.py` at 03:44.
- **03:43:13: M1's chunk 16 (5273769) ended** (0.987 GPU-hours): stopped at its deadline, 112 admitted, 100 saved (50 a
  seed), 12 lost in flight, 0 errors; 2,620 of 2,976 (356 left). A mean 13,414 tokens a sample (a median 12,405; 5 at
  the cap). Copied (3 files, sha256 matching). The 356 left: about 1.9-3.5 GPU-hours, about 4 chunks; M1's
  line about 99-100. Chunk 18 (5304527, `afterany:5279935,singleton`) chained through `gate.py` at 03:44.
- 202.11 of 800 (M1 66.64, Btest 9.35).
- **05:12:06: M1's chunk 17 (5279935, sg019) and B3's test chunk 2 on Qwen3 8B (5280519, sg012) started**, waits of
  88.9 and 90.8 minutes from their dependencies met. At 05:14 M1's chunk 19 (5313813, `afterany:5304527,singleton`)
  and B3's chunk 4 (5313822, `afterany:5304532,singleton`) chained through `gate.py`, so each line keeps two chunks
  queued behind the running one: 8 places submitted, 2 running.
- **05:15-05:24: Tables 2 and 3 built** (`research_v2/paper_tables.py`, [`paper/tables/`](../../../docs/research_v2/paper/tables/);
  21 tests):
  - **Table 2, the methods' validation verdicts:** per method and model, the worst point EA difference against B1 and
    B3 and its r, the r ahead of each, a_c's gap to B1's, the §8 reading, §9's verdict and its reasons; M2, M3b on Qwen3
    8B and M3c name the amendment that cut them, and M1 on Olmo is pending. The recorded reading and verdict are
    recomputed from the stored differences (`ea.py`) and a file that disagrees with its own numbers is refused (11
    tests, 10 of 10 mutations caught). **Its numbers agree with §5's hand-typed table and FIGURES' cost table.**
  - **Table 3, E1's H1-H4 per setting:** each contrast's difference, interval and reading, and a row counting where each
    holds; every reading recomputed from its interval by E1's rules (`e1_report.py`), a mismatch refused (10 tests,
    tests first, 9 of 9 mutations caught). H3 holds in 4 of the 5 settings read (Gemma 4 reversed); H2 is reversed in
    all 5; H4 reversed in 4 and "holds, larger" on Gemma 4. Its H3 numbers agree with §4's.
  - **Table 2's tests were written before its code but not run red first** (the module didn't exist yet); its mutation
    check stands in for that. Two of Table 3's mutations first went uncaught, so two tests were added (H1's combined
    reading, and H4 at an upper bound of exactly 0).
  - **A flaw in the mutation checks, found and fixed:** Python's cached bytecode (`__pycache__`) is keyed on the
    source's modification second and size, so a mutation the same length as the one before it, written within the same
    second, ran the previous mutation's code. One mutation of Table 3 read "caught" that way and was really missed.
    The checks now delete the cache and write none (`-B`, `PYTHONDONTWRITEBYTECODE`). **Every figure's mutations rerun
    so (Figures 1-5): every count reported tonight holds** (Figure 2 8 of 9 with its known equivalent miss; Figures 3, 4,
    5 and 1 5 of 5, 5 of 5, 4 of 4 and 5 of 5).
  - v2's suite: 786 passed, 4 xfailed.
- **05:25-05:29: the appendix's amendments table built** (`paper_tables.py --table amendments`,
  [`tables/appendix_amendments.md`](../../../docs/research_v2/paper/tables/appendix_amendments.md); 8 tests, written
  first and run red, 8 of 8 mutations caught with the cache off):
  - one row per amendment from its bold heading in the Amendments section of each pre-registration: number, date and
    time, what it was made before, what it changes; 26 in all (F 9, E1 7, E2 6, E5 4);
  - every amendment, E2's 1-3 included, though FIGURES planned E2's 4-6 only (each is dated before any E2 run);
  - a gap or repeat in a study's numbering, a heading without its date and time, and an amendment dated before the one
    it follows are refused; none is, so every amendment is in order;
  - **not yet the paper's wording:** the headings name people and STATE's questions. The paper's appendix needs wording
    for outside readers, anonymized for a double-blind venue (noted in FIGURES).
  - v2's suite: 794 passed, 4 xfailed.
- **05:31: Table 1, the systems, written by hand** ([`tables/table1_systems.md`](../../../docs/research_v2/paper/tables/table1_systems.md)),
  from F §2, §3, §11, §12 and amendments 2, 3 and 7: what each system does, its signal, whether the model's weights
  are trained (B2, B3, M1, M2, M3b; B4's direction and M4's probe are fitted, the model unchanged), its role in F
  (§8's references, H1-H4) and where it runs. Not generated: it holds no result. Checked against the result files: B2
  and B6 have no validation runs (B6's block is empty in both validation files), so both rows say "on the test only";
  B4's grid ran on both models.
- **05:56:53: B3's test chunk 2 on Qwen3 8B (5280519) ended** (05:12:06-05:56:53, 0.746 GPU-hours): ended by its drain
  (emptied in 14.6 minutes), 235 saved, 0 lost, 0 errors, every run on B3's adapter `6d0dca44…`; 513 of 1,600 (1,087
  left). A mean 8,841 tokens a run at 824 tokens/s. Copied (3 files, sha256 matching) and sealed at 05:57:17, 24
  seconds after it ended; only counts looked at (17 sealed, 0 problems; verdicts missing: M1 on Olmo). About 5 more
  chunks. Chunk 5 (5318249, `afterany:5313822,singleton`) chained through `gate.py` at 05:57.
- **06:11:16: M1's chunk 17 (5279935) ended** (0.986 GPU-hours): stopped at its deadline, 101 admitted, 91 saved (seed 0
  42, seed 1 49), 10 lost in flight, 0 errors; 2,711 of 2,976 (265 left). A mean 14,267 tokens a sample (a median
  12,448; 8 at the cap). Copied (3 files, sha256 matching). The 265 left: about 1.5-2.9 GPU-hours, about 3
  chunks; M1's line about 99-100. Chunk 20 (5319922, `afterany:5313813,singleton`) chained through `gate.py`
  at 06:13, so chunks 18-20 are queued.
- 203.84 of 800 (M1 67.63, Btest 10.10).
- **06:38:01: M1's chunk 18 (5304527) and B3's test chunk 3 (5304532) started** on sg015, waits of 26.8 and 41.1
  minutes.
- **06:58:28-11:12:26: the Mac slept with its lid closed on battery, and the watcher with it** (`pmset -g log`:
  "Clamshell Sleep", then only dark wakes until a full wake on AC at 11:12:26). The third time (Dec 22, Dec 26). The
  watcher's last poll before it was 06:39; it reported at 11:17. Sol ran on:
  - **B3's test on Qwen3 8B, chunks 3-5:** 5304532 (06:38:01-07:30:22, 0.873, by its drain, 228 saved), 5313822
    (07:39:55-08:17:15, 0.622, by its drain, 353 saved) and 5318249 (09:43:54-10:43:05, 0.986, at its deadline, 349
    saved, 1 lost); 0 errors, every run on B3's adapter; **1,443 of 1,600**. Copied and sealed at 11:17:32-35, **3 h 47
    min, 3 h 0 min and 34.5 min after they ended**: late, because nothing could copy them while the Mac slept. They sat
    on Sol, unread, until the copy; only their counts were looked at (20 sealed, 0 problems).
  - **M1's chunks 18-19:** 5304527 (06:38:01-07:37:12, 0.986: 115 saved, seed 0 61 and seed 1 54, 4 lost) and 5313813
    (07:41:34-08:40:43, 0.986: 110 saved, 54 and 56, 4 lost), both at their deadlines, 0 errors; **2,936 of 2,976**.
    Copied, sha256 matching, at 11:18.
  - M1's chunk 20 (5319922) started at 11:01:42 with the last 40. B3's chain had nothing queued from 10:43 to 11:18.
- **11:18-11:19, chained through `gate.py`:** B3's chunk 6 (5356073, singleton), likely the last (157 left); M1's chunk
  21 (5356074, `afterany:5319922,singleton`), a safety chunk in case chunk 20 loses any of the 40 in flight (gen.py
  ends it in seconds, with no engine, if nothing is left); and **Olmo's base test chain's dry job** (5356161,
  `v2-gen-ftest-olmo`, the four `_dry5` files, 1:00, drain 5, `GEN_CHECK=1`), as F_runs plans once Qwen3 8B's chains
  are nearly done; its full files follow afterok.
- 208.29 of 800 (M1 69.60, Btest 12.58).
- **11:22:05: Olmo's base test chain's chunk 1** (5356438: the four full files, 5,760 runs; 1:00; drain 30;
  `afterok:5356161,singleton`) chained through `gate.py`, a no-decision successor.
- **11:25:20: M1's chunk 20 (5319922) ended, done** (11:01:42-11:25:20, 0.394 GPU-hours): the last 40 admitted and saved
  (20 a seed), 0 lost, 0 errors; **the seeds 0-1 file complete, 2,976 of 2,976** (`to_do` 0). Copied, sha256
  matching. The safety chunk 21 (5356074) cancelled at 11:28:45 before it started, after a guarded check.
- **11:29: `m1_build.py dpo_set --model olmo --out results/research_v2/sol_out/m1 --seeds 0,1`**, as Ritik's Q36 paste
  says ("Finish the seeds 0-1 file, then dpo_set"):
  - 1,487 records; **97 pairs: 92 training, 5 validation**; by kind agrees 52, relies 23, reject 22; no chosen 174, no
    rejected 776, neither 440, cut 87; none over the cap; the longer side a median 11,692 tokens, at most 24,799;
  - seeds 2-3's 80 saved samples left out and counted (`outside_seeds`);
  - **92 ≥ 64: M1 on Olmo is trained with DPO**, not left at its SFT adapter (the pre-registered rule). Qwen3 8B had
    140 and 16;
  - **a caveat for the read:** only 5 validation pairs choose DPO's learning rate (5e-6 or 5e-5, the lower validation
    DPO loss). The rule is fixed in advance, so nothing is decided here, but the choice rests on 5 pairs.
  - The inputs file (`research_v2/sol/m1dpo_olmo_inputs.json`: paths, sizes, sha256) committed as c1cc041 and synced;
    the pairs (model text, gitignored) copied to Sol, sha256 matching.
- **11:30:47: M1's DPO on Olmo submitted** through `gate.py` (5357317, `v2-dpo-olmo`: `dpo.sbatch
  finetune/data/m1dpo_olmo research_v2/sol/m1dpo_olmo_inputs.json out/m1-sft-olmo/final/adapter out/m1-dpo-olmo
  --base olmo`; 1 A100; 1:00; singleton), with a resume chunk (5357318, afterany). Qwen3 8B's took one 44-minute chunk.
- **11:31:02: M1 first (Ritik, Dec 19).** Slurm's priorities (`sprio`) put three older jobs ahead of the DPO job by
  age: E1's chunk 7 (2,584,914), B3's test chunk 6 (1,854,871) and Olmo's test dry job (1,854,111), against 1,845,529.
  The three held (guarded to pending v2 jobs), to be released once the DPO job starts.
- 208.68 of 800 (M1 69.99).
- **11:42: Ritik's next prompt** (question 36's reply pasted again, already applied): its log is
  [1142](../2026-12-28/2026-12-28_1142_A_research-v2-q36-repaste.md), and later events go there.

## 5. Next

- **The paper:** Figure 6's script (Figures 1-5's validation panels drawn Dec 28) and Tables 4 and 5 once the test
  and E5 are read (Tables 1-3 and the appendix's amendments table built Dec 28), reading only committed result files; prose once M1 on Olmo is read; the test
  section only from the reader's single output.
- **M1 on Olmo:** DPO (submitted 11:30; release the three held jobs once it starts), then its validation (dry run,
  then the full run, as on Qwen3 8B), then the §9 read with Ritik: the last verdict before the test's reader opens.
- **Sol:** as in [1727](2026-12-27_1727_A_research-v2-m3b-fails-b4-olmo-alpha.md) §3.
