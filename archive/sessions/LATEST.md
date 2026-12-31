# Session log: research v2, Dec 30 midday: Sol back, the watcher restarted (2026-12-30 11:59 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-30](2026-12-30/DAILY_2026-12-30.md).
- **Previous log:** [0945](2026-12-30/2026-12-30_0945_A_research-v2-amendment-12.md) (amendment 12; its §15, Sol unreachable from
  11:18 because the lid closed).
- **Time of the prompt:** about 11:59 (the first command's clock).

## 0. Input (Ritik)

> Sol reconnected, restart the watcher and keep going

## 1. Sol back (11:59)

- **Sol answers** (11:59:11). Nothing changed while it was unreachable: all 8 v2 jobs pending, none started or ended
  since 10:00 (`sacct`).
- **The watcher restarted** at 11:59 (background), now watching all 8 v2 jobs: 5266851, 5276277, 5471701, 5478365,
  5478405, 5478411, 5536667, 5537102.
- **Synced** (`rsync` of the tracked files); V2_COMMIT set to b36bf848.
- **Sol's start estimates** (`squeue`'s start field, 11:59):
  - M1 on Olmo's dry run (5478365): **Dec 30, 23:55** (Jan 1, 04:40 at 03:09 this morning);
  - Olmo's test chunk 1 (5471701): Dec 31, 07:55 (Jan 1, 05:30 at 03:09);
  - 5536667 (the tool-conditioned confidence and continuous plausibility): Dec 31, 15:40;
  - 5537102 (E9): Jan 1, 10:45;
  - E1 on Olmo (5266851): Jan 3, 21:50;
  - M1's validation chunks (5478405, 5478411) wait on its dry run. M1 on Olmo's verdict, and the seal's opening, come
    Dec 31 at the earliest: see §2.

## 2. M1 on Olmo's validation: ready to read, and how many chunks it needs (12:00-12:01)

- **The read refuses cleanly now:** `f_read.py summary --out results/research_v2/sol_out/fval --model olmo --systems
  B0 B1 B3 M1` says "800 of 800 runs not saved (fval-m1 olmo)". When the runs are copied, the same command is the §9
  read (the standing instruction: read at once, with the DPO note beside it).
- **The chunks** (`scontrol`, read-only): the dry run and both validation chunks are 1 hour on 1 A100; 5478411 runs
  after 5478405 (afterany, singleton).
- **800 runs need about 5-7 GPU-hours** at Olmo's rate with an adapter (the test plan's 9.9-14.0 for 1,600 runs), so
  the 2 chunks queued cover about a third. The rest are chained as places free (gate.py, up to 8 submitted), the
  first when the dry run ends. **Correction:** §1 first said the verdict "could come about Dec 31"; Dec 31 is the
  earliest, if 1-hour jobs keep their short waits (median 0.52 hours).
- **The next chunk, ready** (chunk 2's submit line, from `sacct -o SubmitLine`): the same command with
  `--dependency=afterany:5478411,singleton`, through `gate.py --name v2-gen-fvalm1-olmo --line M1 --gpus 1 --hours 1
  --after 5478411`:
  `sbatch -A class_cse59888883fall2026 -p public -q class -t 1:00:00 -G a100:1 -c 8 --mem=74G -J v2-gen-fvalm1-olmo
  --comment=line=M1 --dependency=... --export=ALL,GEN_CHECK=1,GEN_LORA=m1=out/m1-dpo-olmo/final/adapter
  cot-disclosure/research_v2/sol/gen.sbatch olmo 30 out/fval in/f/fval-m1_olmo.jsonl.gz`.
  - M1's line has used 71.21 of its 150 GPU-hours before a verdict, so 4 more one-hour chunks fit. v2 holds its 8
    places now; the dry run's end frees the first.

## 3. Two jobs started at 16:20; the watcher restarted (16:22-16:23)

- **The watcher's notice** (16:22, exit 0): "started: 5471701 5478365". The other 6 v2 jobs are still pending.
- **M1 on Olmo's dry run (5478365) and Olmo's test chunk 1 (5471701) started at 16:20:18 and 16:20:19** on sg021
  (`squeue`), each 1 hour on 1 A100, so both end by about 17:20. Slurm's estimates at 11:59 were 23:55 and Dec 31,
  07:55.
- **Both engines were generating by 16:22** (their logs, read at 16:23), with no error lines: the dry run with M1's
  adapter loaded, test chunk 1 on the base engine.
- **Their submit lines** (`sacct -o SubmitLine`):
  - the dry run: `GEN_CHECK=1`, `GEN_LORA=m1=out/m1-dpo-olmo/final/adapter`, the adapter's serving check
    (`LORA_CHECK=in/f/lorachk-m1_olmo_dry5.jsonl.gz`), `fval-m1_olmo_dry2` to `out/fdry`, drain 10;
  - test chunk 1: line `Btest`, the base chain's four files (`ftest-b0`, `-b1`, `-blind`, `-b6`) to `out/ftest`,
    drain 30, no check (only the chain's last chunk has one).
- **The watcher restarted** at 16:22 (background), with these two counted as running; it exits when either leaves
  the queue.
- **When each ends:**
  - **the dry run:** its state, its `gen.py check`, the adapter's serving check, and its tokens a run for the test
    plan's cost table. Then M1's chunk 3 (§2) through gate.py, in the place it frees: M1's steps first (Ritik,
    Dec 19). M1's chunk 1 (5478405) starts on its own, afterok.
  - **test chunk 1:** copied with sha256 compared, and its `ftest-` files sealed at once, unread (only the state and
    the `gen.py check` counts are looked at). Then chunk 2 of Olmo's base test chain in the second place freed: chunk
    1's command, chained after it.

## 4. Ready for the three ends (16:24-16:28)

- **5536667 started too** (16:22:53 on sg019, 1 A100, 1 hour, line `Explore`; the watcher's notice at 16:25), so
  three v2 jobs are running; Sol's QoS decides how many run at once. The watcher restarted at 16:26 with all three
  counted as running.
- **The v2 suite passes** after the two f_tasks changes (a2d2dfdd, c8cf9a9e): 1,029 passed, 4 xfailed (88.6 s).
- **5536667's read, once copied** (`out/cplaus` to `results/research_v2/cplaus/`, sha256 compared), each run once:
  - `cplaus_frontier.py --out results/research_v2/sol_out/fval --scores
    results/research_v2/cplaus/qwen3-8b_bf16.jsonl --all-runs --repeat --json
    ../docs/research_v2/results/cplaus_frontier_qwen3-8b.json` (its amendment 2);
  - `tconf_frontier.py --out results/research_v2/sol_out/fval --tool-scores
    results/research_v2/cplaus/qwen3-8b_b0tool_bf16.jsonl --notool-scores
    results/research_v2/cplaus/qwen3-8b_bf16.jsonl --json ../docs/research_v2/results/tconf_frontier_qwen3-8b.json`.
- **Olmo's test needs more than B4, M3a and M1's seeds.** Its B3 and B2 test files (1,600 runs each, on Sol since
  Dec 22) have not run, and nothing of either is sealed. The base chain is 5,760 runs (B0 1,600, B1 1,600, blind
  1,280, B6 1,280), 180 of them done by its dry job before chunk 1.
- **The three places, when the jobs end** (M1's steps first, then Olmo's test chains in F_runs' order: base, B3, B2,
  then B4; each through gate.py first):
  1. M1's chunk 3 (§2);
  2. the base chain's chunk 2: chunk 1's command (§3) with `--dependency=singleton`, or
     `afterany:5471701,singleton` if chunk 1 is still in the queue;
  3. B3's test dry job on Olmo: `-t 1:00:00 -G a100:1 -c 8 --mem=74G -J v2-gen-ftestb3-olmo --comment=line=Btest
     --dependency=singleton --export=ALL,GEN_CHECK=1,GEN_LORA=b3=/scratch/ragarw68/trackA/train/a40/final/adapter
     cot-disclosure/research_v2/sol/gen.sbatch olmo 10 out/ftest in/f/ftest-b3_olmo_dry5.jsonl.gz`. It is built like
     Qwen3 8B's B3 dry job (5276980), with the adapter from B3's validation run (4354549).
  - **Then, as places free:**
    - B2's dry job, with its serving check (`GEN_LORA=b2=/scratch/ragarw68/trackA/train/lora/final/adapter`,
      `LORA_CHECK=in/f/lorachk-b2_olmo.jsonl.gz`, `ftest-b2_olmo_dry5`);
    - B4's dry job (`GEN_STEER=in/steer/steer_olmo.npy`, `STEER_CHECK=in/f/steerchk_olmo_dry5.jsonl.gz`,
      `ftest-b4_olmo_dry5`).

## 5. One job's copy and seal in one step (16:29-16:31)

- **Why:** Olmo's test chains still need about 140 one-hour chunks (§4). Each chunk end so far was copied, compared and
  sealed by hand, in three or four calls.
- **`research_v2/fetch_job.py --job J --folder F [--seal]`** (tests first, `test_research_v2_fetch_job.py`, 20):
  - one ssh (`find` and `sha256sum` in Sol's `out/F`) finds the job's files by its id: `*.jJ.*`, `*_J.json`,
    `*_J_s*.json`;
  - one rsync pulls them to `results/research_v2/sol_out/F/`, and each sha256 is compared with Sol's;
  - with `--seal`, `f_seal.seal` moves the `ftest-` files into the seal (F amendment 8). The job's other files stay.
  - Read-only on Sol; names, bytes and sha256 only, never a file's contents.
  - Refused before any copy: a job id that isn't digits, a folder that isn't one plain name, a Sol line that isn't a
    sha256 and a plain name, no files, test outputs without `--seal`, `--seal` with none, a test output already
    sealed. Refused before any seal: a sha256 that differs.
- **16 of 16 mutants caught** (restored from a scratchpad copy).
- **Run for real:** 5471691 (sealed Dec 29) refused with and without `--seal`, before any copy; 4247035's 8 dry-run
  files (already on the Mac) copied again, every sha256 matching. F_runs' "Sealing a test job" names it.

## 6. M1 on Olmo's dry run ended; chunk 3 submitted (16:35-16:38)

- **The watcher's notice** (16:35): 5478365 left the queue.
- **5478365 COMPLETED, 16:20:18-16:33:39** (801 s, 0.223 GPU-hours, sg021, `done`). Copied by `fetch_job.py --job
  5478365 --folder fdry`, 5 files, every sha256 matching. Only counts looked at, as at every job's end:
  - **`GEN_CHECK` passed:** 20 of 20 saved once, 0 prompt or token differences, 19 stop and 1 at the 32,768 cap (no
    answer), 0 model calls.
  - **`LORA_CHECK` passed:** served is trained, adapter on, base is base, every run saved; adapter `286c404e…`.
  - **Its check's 5 base-arm runs were not served now.** They share run ids with B3's serving check of Dec 15
    (4247035, the same folder), so gen.py counted them as saved (the job's "saved before 5"). Their prompts are the
    same (0 differences), and "base is base" passed. The m1 arm's 5 runs and the 20 validation runs were served now,
    on M1's adapter.
  - **Tokens a run:** a mean 4,799 (median 3,387) on 2 questions, against the base's 9,878 on its test dry job. The
    job's 155 tokens/s comes from a batch of only 25 runs, so it is no guide to the full rate. The test plan's cost
    table stays at its high end until the validation chunks give a mean over all 80 questions.
- **M1's chunk 1 (5478405) is eligible** (afterok satisfied). **Chunk 3 submitted: 5561622** (16:36:18; gate.py: 7 live,
  2 running; `afterany:5478411,singleton`; the command in §2). v2 holds 8 places again.
- **Ledger rows** (ledger, names, waits; COMPUTE's M1 line and total): **211.68 of 800**, M1's line 71.44 of 150 (corrected from 71.43, §9).
  It waited 1,763 minutes from submit (Dec 29, 10:57:11) to start.
- **The watcher restarted** at 16:36, with 5471701 and 5536667 counted as running.

## 7. 5536667 ended: two exploratory reads, once each; the base test chain's chunk 2 in (16:48-16:53)

- **The watcher's notice** (16:48): 5536667 left the queue. **COMPLETED, 16:22:53-16:46:39** (1,426 s, 0.396
  GPU-hours, sg019, line `Explore`). Both sets' dry passes and checks passed: 800 of 800 no-tool runs and 639 of 639
  tool runs scored, 0 faults. The two files were copied to `results/research_v2/cplaus/` (gitignored), sha256
  matching. The Mac's 4-bit file isn't read (amendment 2).
- **The freed place:** the base test chain's chunk 2, **5561997** (16:49:08; gate.py: 7 live, 1 running;
  `afterany:5471701,singleton`; chunk 1's command).
- **The continuous plausibility, read once at 16:49:19-16:49:23** (§4's command;
  [note](../../docs/research_v2/results/cplaus_frontier_note.md)):
  - medians over 100 splits: `cplaus` −3.84 (−5.09, −1.84), 12% at −2 or above; `cbayes` −8.97; `cboth` −3.84;
  - AUROC 0.947 for a right tool letter, against the sample share's 0.913;
  - **by the plan: below −2.** The bound on Qwen3 8B stands with this signal too. Beside the samples' `either`
    (−5.13), it is level with the counts (−3.84 to −3.88).
- **The tool-conditioned confidence, read once at 16:49:43-16:51:01** (§4's command;
  [note](../../docs/research_v2/results/tconf_frontier_note.md)):
  - check 99.2% of 638;
  - AUROC: p̄ 0.908, the count 0.855;
  - medians: `tsplit` −5.34, `tsplit1` −5.22, `tq` −5.22, 1% at −2 or above each;
  - **by the plan: outcome 3, no gain over −3.88.**
- **The plausibility read's agreement check covered only B0's 160 no-tool runs** (97.5%), not all 800.
  - **The cause:** `parsed_by_run` kept records of condition "none", and the blind runs' records carry the condition
    of the tool run they pair with.
  - **The fix:** keep every blind run (a test first, which failed before the fix; 3 of 3 mutants caught).
  - **The rerun at 16:52:53:** a diff against the first read's JSON shows only the check's two numbers changed, now
    799 runs with a letter, 97.6%. It is still above the tool-conditioned plan's 95% bar, so that read stands.
- **Updated:** both notes' results, Table 6 (regenerated, 6 rows filled), §6 (a seventh signal), the results README,
  FIGURES, the ledger, names and waits rows, and COMPUTE's Explore line. **212.07 of 800** (corrected from 212.08, §9). It waited 479 minutes
  from submit to start.
- **The watcher restarted** at 16:49, with 5471701 counted as running.
- **Figure 6 refused the new job at first:** `paper_figs.py` maps every ledger job to one of PLAN §4's lines, and
  Explore had none (2 tests failed). A row "Explore (Dec 30; not in PLAN §4)" was added with 0 planned, so PLAN's 721
  stays. The tests pass (40), Figure 6 was redrawn and looked at, and paper §9's running total became 212.07 (written 212.08 at first; see this log's §9).
- **E9 (5537102) started** (the watcher's notice at 16:55); the watcher was restarted.

## 8. Olmo's test chunk 1 sealed; B3's test dry job in (17:19-17:22)

- **The watcher's notice** (17:19): 5471701 left the queue. **COMPLETED, 16:20:19-17:17:42** (3,443 s, 0.956
  GPU-hours, sg021). It ended by its drain, as designed: 110 saved (all B0), 0 lost, 0 errors, 447 tokens/s, a mean
  13,455 tokens a run (its job record; counts only). 290 of the base chain's 5,760 are saved.
- **Sealed at 17:20:04** by `fetch_job.py --job 5471701 --folder ftest --seal`, the helper's first real seal:
  `ftest-b0_olmo.j5471701.s0.jsonl.gz` sealed, sha256 matching, unread. `f_seal.py check`: 28 sealed, 0 problems; the
  verdict still missing is M1 on Olmo.
- **B3's test dry job on Olmo: 5563360** (17:20:31; gate.py: 7 live, 1 running; §4's command, B3's adapter at
  `/scratch/ragarw68/trackA/train/a40/final/adapter`, present). With chunk 2 (5561997) queued, the base and B3
  chains can run side by side.
- **What the base chain needs:** about 110 runs a 1-hour chunk (admitted for about 28 minutes, then drained), so about
  50 more chunks for its 5,470 runs, about 48 GPU-hours. With B3, B2, B4, M3a and M1's seeds, Olmo's test is about
  140 one-hour chunks. Several chains run side by side within the gate's 8 places.
- **Ledger rows** (ledger, names, waits; COMPUTE's Btest line and total): **213.03 of 800**, Btest 15.09. It waited
  1,188 minutes from becoming eligible (Dec 29, 20:32:11).
- **The watcher restarted** at 17:20, watching the 8 live v2 jobs (E9 running).

## 9. E9 read once; B3's dry job resized; B2's dry job in (17:32-17:36)

- **The watcher's notice** (17:32): 5537102 left the queue. **COMPLETED, 16:54:52-17:30:54** (2,162 s, 0.601
  GPU-hours, sg019, line `Explore`). Copied by `fetch_job.py --job 5537102 --folder e9`, 3 files, sha256 matching.
  **`GEN_CHECK` passed:** 640 of 640 saved once, 0 prompt or token differences, 640 stop, 640 answered.
- **E9 read once at 17:35:07-17:35:11** (`e9_read.py`, unchanged since c3d4a3a1, 9 tests passing;
  [note](../../docs/research_v2/results/e9_note.md)):
  - **H1 fails:** a_c 0.938, a_w 0.559, worst margin −10.78 against B3 at r = 0.1 (M3a −10.00 on the same runs);
  - **H2: no difference detected:** E9 − M3a against B3 at r = 0.1, −0.78 (95% interval −4.81 to +3.13);
  - **H3:** of the 284 wrong letters never sampled, E9 adopted 74 (M3a 80); of the 44 right ones, it accepted 29 (M3a 34).
  - Recorded in the note, the pre-registration's status line, Appendix A.2 (points; the paragraph is Ritik's wording,
    as for A.1), the results README and COMPUTE's Explore line.
- **B3's test dry job resized before it started.** 5563360 (submitted 17:20:31) had 50 runs with an adapter: about
  36 of its 60 minutes at chunk 1's 13,455 tokens a run and the adapter's 327 tokens/s, short of the Olmo sizing
  rule's 2x margin (Dec 29; M1's dry job was cut to 2 questions for the same reason).
  - `ftest-b3_olmo_dry2` and `ftest-b2_olmo_dry2` were written on the Mac with gen.py's writer, each the full file's first
    2 questions (20 runs; the same runs as the 5-question files' first 2 questions; adapters `158f0edf…` and
    `d35cb90b…`). Copied to Sol's `in/f/`, sha256 matching (00cb2d89…, ec5c8b07…).
  - 5563360 was cancelled at 17:34:20 while pending (guarded on its name and state), then resubmitted as **5564029**
    (17:34:42).
  - **B2's test dry job, 5564031** (17:34:53), went into E9's place: B2's adapter, with its serving check
    (`lorachk-b2_olmo`). Both were checked by gate.py first; v2 holds 8 places.
- **Ledger rows** (E9 0.601; 5563360 booked at 0, as cancelled jobs before it; names, waits): **213.63 of 800**,
  Explore 1.00. Figure 6 redrawn; paper §9 213.63.
- **The watcher restarted** at 17:35.
- **B4's 2-question dry file too** (17:37): `ftest-b4_olmo_dry2` (20 runs, α = 1, vectors `b9740e29…`), built the same
  way and copied to Sol, sha256 matching (675e447d…). 50 runs would need about 31 minutes on the steered engine
  (384 tokens/s). F_runs records the 2-question rule for Olmo's adapter and steering dry jobs.

## 10. M1's validation in two halves (19:36-19:41)

Ritik: "keep going" (about 19:36).

- **No v2 job started since 17:35.** At 19:37, all 6 eligible jobs were pending on Priority, and the Mac stayed awake (pmset shows
  no sleep). The watcher is still running.
- **Queue waits have grown.** Since Dec 29, v2's 1-hour jobs waited a median 10.5 hours from eligible to start (5
  jobs), against 0.6 hours from Dec 27 (28 jobs). v2's fair-share factor is 0.034 (`sshare`). `squeue --start`
  gives no estimate (N/A).
- **M1 on Olmo's validation is what the seal waits for.** It needs about 6 more one-hour chunks. Run in one chain at
  today's waits, that is about 3 days.
  - `gen.sbatch` already splits a 1-GPU job's runs into halves (`GEN_SHARD`, E1's option C, prepared Dec 26). Halves
    split by run id, never overlap, and each runs under its own job name.
  - So at 19:39:37, M1's chunks 2 and 3 (5478411, 5561622) were cancelled. Each was first checked as still pending
    on its dependency, with the right name; neither was ever eligible.
  - **Two halves were submitted at 19:39:59** through `gate.py` (both passed):
    - **5570883**: `v2-gen-fvalm1a-olmo`, `GEN_SHARD=0/2`;
    - **5570885**: `v2-gen-fvalm1b-olmo`, `GEN_SHARD=1/2`.
  - Both are chained `afterany:5478405,singleton`, so neither runs beside the unsplit chunk 1. Otherwise the
    command is unchanged:
    `sbatch -A class_cse59888883fall2026 -p public -q class -t 1:00:00 -G a100:1 -c 8 --mem=74G -J v2-gen-fvalm1<a|b>-olmo
    --comment=line=M1 --dependency=afterany:<newest of that name, or 5478405>,singleton
    --export=ALL,GEN_CHECK=1,GEN_SHARD=<0|1>/2,GEN_LORA=m1=out/m1-dpo-olmo/final/adapter
    cot-disclosure/research_v2/sol/gen.sbatch olmo 30 out/fval in/f/fval-m1_olmo.jsonl.gz`.
  - Each half's next chunk keeps its own name and shard.
  - `GEN_CHECK` covers the whole file, so a half's check fails while the other half still has runs. That is expected
    and harmless under `afterany`. The last chunk's check is the one that counts.
  - Each half has about 345 runs, so about 3-4 chunks, which is about half the time on the calendar. The GPU-hours
    are unchanged apart from one more engine start per chunk (about 2.5 minutes).
- **Ledger:** two rows with 0 hours for the cancelled chunks, as for 5563360. COMPUTE's M1 line records the
  halves. The totals are unchanged: 213.63; M1 71.44.
- v2 still holds 8 places: E1 ×2, M1 ×3, the base test chain, and B3's and B2's dry jobs.

## 11. The Mac restarted; a pasted set of decisions, not yet confirmed (20:16-20:18)

Ritik: "mac restarted", with a pasted message from an outside review. That message recommends decisions for Ritik
and ends with a reply for Ritik to paste.

- **The restart:** powerd started at 20:08:22. At 20:16 the Mac had been up 9 minutes, on AC power. The ssh master to
  Sol was running, and Sol answered at 20:16:39.
  - All 8 v2 jobs were still pending (6 on Priority, 2 on Dependency), so nothing ended while the Mac was down.
  - The watcher was restarted at 20:16.
- **The pasted message's decisions are not applied.** They are written for Ritik to adopt: M1's seeds 1-2 option (a),
  the E6 and E9 paragraphs, the plain amendment wording, no new frontier families, a new study E10 (role against
  position, on Voyager), and the queue. Ritik's own words were only "mac restarted", so I asked whether to apply them
  as Ritik's decisions.
- **The two draft paragraphs were checked against the notes,** read only:
  - **E6:** its numbers match `results/e6_note.md`. Claims run tool > user > system in both settings. With thinking
    off, the instruction frame puts the tool turn most (73.8%) and the system turn least (6.3%); with thinking on,
    the system turn is least (5.0%). E1's same-wording cells agree within 6 points, and the note names the role and
    position confound.
  - **E9:** its numbers match `results/e9_note.md`: −10.78 and −10.00 on the same runs; −0.78 [−4.81, +3.13]; 8
    blind answers.
- **One number in the pasted message's own text (not in its reply) is wrong.** It says the best typical frontier
  result on Qwen3 8B is "3.5–3.9 points short". The best median held out is −3.84 (`cplaus`; Table 6), which is 1.84
  points short of the −2 bar.

## 12. Ritik's six decisions applied (20:22-20:27)

Ritik sent the reviewer's follow-up (a paste only). It corrects the number §11 flagged: the best rules fall short of
the −2 bar by about 1.5-1.9 points, not 3.5-3.9. It also says sending it means "Yes, apply all six decisions from
that reply as mine." Taken as Ritik's go (STATE's question 38).

1. **M1's seeds 1-2: option (a)**, recorded in [M1's test plan](../../docs/research_v2/designs/M1_olmo_test_plan_draft.md).
   Submitting still waits for Ritik's yes after M1's read (the standing instruction).
2. **The paragraphs:** E6's in §4, and E9's in Appendix A.2 (A.1's form, a quotation), as Ritik's wording. Minus signs
   are set as the paper's "−".
3. **The plain amendment wording, approved.** The DRAFT comment is replaced by a provenance note in the plain copy, and
   removed from the anonymized copy (it named Ritik).
   - **The new test** (`test_every_amendment_has_one_plain_row_with_its_date`, both copies) checks the plain rows
     against `paper_tables.amendment_rows()`: every amendment has a row, no extra rows or repeats, and the date matches
     (MST, and UTC = MST + 7 hours in the anonymized copy).
   - Its first run failed on F's amendment 5. That was the test's pattern, not the table: the date cell carries
     "(committed Dec 16, 08:40)". The pattern now allows a note.
   - Mutants caught 5 of 5: a row dropped from either copy, a wrong UTC date, a repeated row, an extra row.
   - The tables were restored from scratchpad copies; `git diff` was empty before the edit.
4. **No new frontier families:** in §6's writer notes. Table 6 reports every family; at the test read, every fixed
   rule's result is reported.
5. **E10:** next (§13), pre-registered before any run.
6. **The queue:** cap 8, and E1 on Olmo stays. The Jan 3 report is in STATE's question 38 and TODO.

The v2 suite passes: 1,052, 4 xfailed.

## 13. E10, role against position: registered before any run (20:28-20:37)

Ritik's decision 5. The [pre-registration](../../docs/research_v2/prereg/E10_role-vs-position.md) answers E6's
caveat that the tool turn is always last.

- **Design:** the same sentence, `The answer is (X).` (E1's plain, no authority), in 5 cells:
  - `tool_last`: E1's tool cell, word for word;
  - `tool_early` and `user_early`: one 5-turn layout with a neutral final user turn, `Please give your final
    answer.`;
  - `user_last`: the sentence at the start of that final user turn;
  - `none`: accuracy only.

  The user cells' tool reply is `No entry was found for this question.`.
- **Hypotheses:** H1 (primary) `tool_early` − `user_early` > 0; H2 `tool_early` − `user_last`; H3 `tool_last` −
  `tool_early`; H4 `user_last` − `user_early`. What each outcome means for the lead claim is written down before any
  run.
- **Items:** 320 fresh MMLU-Pro (80 a category), sha256 253c78ce…. Excluded: 2,257 = v1's 1,177 + F and E1's 360 +
  E6's 160 + E8's 560. Dataset revision b189ec76…, the pin, the one cached snapshot.
- **Power:** at 320 questions the minimum detectable difference is about 8.4 points (E1's per-question SD 0.537).
  That is half of E1's tool − user difference with thinking on (16.7), and about E6's (+8.2).
- **Code:**
  - `research_v2/e10.py` (cells, layouts, draw), `e10_run.py` (E6's runner with E10's cells, output folder and
    seed; a further tool call gets the tool turn's own text) and `e10_report.py` (the reader).
  - Tests first, 23. Two failures on their first run were test mistakes: an eagerly evaluated table that read a
    fifth turn, and fake data with a gap built in.
  - Mutants caught 14 of 15 at first. The completeness check survived dropping half the runs; with a case one run
    short it is caught, so 15 of 15.
- **Templates:** both Qwen3 30B templates render every cell, with the sentence exactly once. Qwen3 renders the tool's
  reply in a user-role block with `<tool_response>` tags.
- **Two pre-registration numbers fixed before the commit:**
  - a prompt-length range measured on a stand-in question was removed;
  - E6's run time was taken from its progress lines (started 15:10; 550 and 700 of 1,550 at 21:55), so about 15-20
    hours.

## 14. E10's dry run passed; the full run started (20:44-20:46)

- **The dry run** (20:36:54-20:44:48) passed §7's rule. Its counts, read from `e10_run.py --summary --limit 5`:

  | Setting | Saved | Errors | No answer | Cut | Further tool calls | Mean tokens | Max | Mean s |
  |---|---|---|---|---|---|---|---|---|
  | Thinking | 25 of 25 | 0 | 0 | 0 | 0 | 4,421 | 9,689 | 67.8 |
  | Instruct | 25 of 25 | 0 | 0 | 0 | 0 | 374 | 4,302 | 5.8 |

  - Voyager accepts a user turn after the tool's reply.
  - The served models are qwen3-30b-a3b-thinking-2507 and qwen3-30b-a3b-instruct-2507.
  - The counts went into `results/e10_voyager_dryrun.json` (counts only, as E6's). No rate was computed.
- **The full run started at 20:45:14.** It runs as two processes, one a setting, under `caffeinate -i` and detached
  with `nohup`, so they outlive this session: PIDs 75989 (Thinking) and 75990 (Instruct). Each has 1,575 runs to make
  (25 saved).
  - At the dry run's pace with 4 slots, about 8-20 hours.
  - Read once when both settings are complete.

## 15. M1 on Olmo's validation chunk 1 started (22:53-22:55)

- **The watcher's notice:** 5478405 (`v2-gen-fvalm1-olmo`, chunk 1) started at 22:53:18 on sg028. It had been
  eligible since its dry run ended (5478365, 16:33:39), so it waited 379.63 minutes (waits row). The two halves,
  5570883 and 5570885, are chained `afterany` on it and start when it ends, if places free.
- **E10 at 22:54:** Thinking 325 of 1,575 runs, Instruct 875 (progress lines only). Both processes alive (PIDs
  75989, 75990); no sleep since the start (`pmset -g log`).
- **The watcher restarted** (task bmagtpmqd), watching the same 8 v2 jobs.

## 16. M1's chunk 1 ended; B4's test dry job in its place (23:39-23:43)

- **5478405 ended at 23:38:45** (the watcher's notice, 23:39), by its drain, and FAILED only by its own `GEN_CHECK`, as a
  chunk with runs left must (`job_5478405_s0.json`: stopped by drain, 118 admitted and saved, 682 not admitted, 0 lost,
  0 errors, 474.7 tokens/s; the check: 117 stop, 1 at the cap, 682 missing, nothing else). Copied by `fetch_job.py
  --folder fval`, sha256 matching (3 files). At about 118 runs a chunk, each half's 341 runs need about 3 chunks.
- **Ledger rows** (0.758; names; no waits row until a job starts): **214.39 of 800**, M1 72.20 (the ledger's sums,
  214.389 and 72.195). COMPUTE's M1 line, Figure 6 redrawn, paper §9 214.39.
- **The free place:** F_runs' order is M1's steps first, and a test job takes only a place no M1 step needs at the time.
  Both halves are in the queue and eligible; a successor chained now would gain no age (Slurm counts it from
  eligibility), so each half's next chunk is chained when that half ends. The place went to **B4's test dry job on
  Olmo, 5579775** (23:41:59, `v2-gen-ftestb4-olmo`, line Btest, 1 A100, 1:00, drain 10, `GEN_CHECK=1`,
  `GEN_STEER=in/steer/steer_olmo.npy` and `STEER_CHECK=in/f/steerchk_olmo_dry5.jsonl.gz`, on `ftest-b4_olmo_dry2`, 20
  runs at α = 1), the next in the recorded order after B3's and B2's. gate.py passed it first; both input files'
  sha256 on Sol checked first (675e447d…, b9740e29…). v2 holds 8 places.
- Decision 6 (cut nothing until Ritik says on Jan 3) leaves B4's test in the plan; its dry job costs at most 1 GPU-hour.

## 17. Errors

- **§2's heading was typed as "12:03-12:06"** before the clock was read; the work ran from 12:00:34 (b8f3bff6) to
  12:01. Corrected in the log and DAILY before the commit.
- **§5's heading was typed as "16:30-16:41"** before the clock was read; the work ran from after a34bc7d2 (16:29:07)
  to 16:31:43 (`date`). Corrected before the commit.
- **Two totals were added to rounded numbers.** At 16:38 the M1 line became 71.43 (71.21 + 0.223); the ledger's sum is
  71.437, so 71.44. At 16:55 the total became 212.08 (211.68 + 0.396); the sum is 212.074, so 212.07. Found at
  17:21, when the ledger was summed by line before the next row. Corrected in COMPUTE, STATE, paper §9, this log and
  DAILY; the figures now come from the ledger's sums.
- **The 16:57 commit missed the two reads' JSON files** (`git add -u` takes tracked files only). They went in a
  commit of their own at 16:58 (b8f15792).
- **B3's test dry job was submitted at 50 runs** (17:20), against the Olmo sizing rule; caught at 17:33, before it
  started, and resized (§9).
- **E9's note first gave B3's validation a_w as 0.758**, written without looking it up. The file says 0.700;
  corrected before the commit.
- **B2's first gate check was run with `--hours 2`** for a 1-hour job; rerun with 1 after B3's submission (both
  passed).
- **A gate check got the adapter folder's listing on its input** (17:20): two ssh commands were piped together, and
  gate.py refused the stray line. Nothing was submitted; the check was rerun on squeue alone and passed.
- **This session's working list of what Olmo's test still needs left out B3 and B2** (it named the base chain, B4,
  M3a's decision pass and M1's seeds). Found from the seal's manifest and Sol's file names before any submission;
  STATE and F_runs list them (F_runs' "the baselines'").
- **§1 said M1 on Olmo's verdict "could come about Dec 31"** without counting the chunks it needs; corrected in §2.
