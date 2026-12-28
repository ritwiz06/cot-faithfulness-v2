# Session log: research v2, Dec 28, from 12:56: "continue from STATE.md", Sol's A100 queue busy, M1's DPO still waiting (2026-12-28 12:56 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-28](2026-12-28/DAILY_2026-12-28.md).
- **Previous log:** [1210](2026-12-28/2026-12-28_1210_A_research-v2-continue.md) (M1's DPO on Olmo waiting for its start).
- **Time of the prompt:** before 12:56:00, the clock of this prompt's first command.

## 0. Input (Ritik)

"continue from STATE.md".

## 1. State at 12:56

- **Nothing of v2's has started since 11:32.** M1's DPO on Olmo (5357317) is still pending on priority; Slurm's estimate
  moved from Dec 29, 06:26 to Dec 30, 06:15. Its resume chunk, the three held jobs and the two chained behind them are
  unchanged.
- **Sol's public partition is busy** (read-only `sinfo`/`squeue` at 12:56): 279 A100 jobs pending against 75 running;
  of the 4-GPU A100 nodes, 45 are mixed and planned by the backfill scheduler for higher-priority jobs, 3 drained and
  1 down. Other users' A100 jobs started at 12:47-12:51. v2's priority (about 1.85 million) is far under the
  partition's top (about 90 million, Dec 27's reading), so v2 starts only by backfill.
- **The holds have cost nothing so far:** no free place has reached any v2 job since 11:32. They stay until M1's DPO
  starts, so that M1 goes first (Ritik, Dec 19).
- **The Mac:** awake on AC since 11:12, with no sleep since; the watcher has run since 11:32.
- 208.68 of 800.

## 2. Sol (the watcher)

- (events from 12:56 go here)

## 3. Next

- As in [1210](2026-12-28/2026-12-28_1210_A_research-v2-continue.md) §3: release the held jobs when M1's DPO starts; when it ends,
  read its learning rate and losses, copy the adapter, build M1's validation tasks on Olmo, then its dry run and full
  run; then the §9 read with Ritik.
