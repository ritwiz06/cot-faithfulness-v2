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

## 4. Errors

- **§2's heading was typed as "12:03-12:06"** before the clock was read; the work ran from 12:00:34 (b8f3bff6) to
  12:01. Corrected in the log and DAILY before the commit.
- **§1 said M1 on Olmo's verdict "could come about Dec 31"** without counting the chunks it needs; corrected in §2.
