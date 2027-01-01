# Session log: research v2, Dec 31 evening to Jan 1: ten hours on Ritik's standing rules (2026-12-31 18:45 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-31](2026-12-31/DAILY_2026-12-31.md).
- **Previous log:** [0718](2026-12-31/2026-12-31_0718_A_research-v2-e10-read.md) (Dec 31: E10 read; Ritik's day; every course
  account; E11 read once, "E10's split, in the same weights"; the 18:00 summary at its top).
- **Time of the prompt:** 18:45 (the clock at the first command after it, 18:44:49).

## 0. Input (Ritik)

"continue working for next 10 hours, no questions asked, i am afk" (read after 18:37, the last clock reading
before it; STATE question 44). So: work until about 04:45 on Jan 1, ask nothing, and decide what isn't covered by
the option that best keeps the pre-registrations and the read-once rules, recorded in STATE as "decided
autonomously at HH:MM, for Ritik's review" (question 41's rule).

## 1. The plan, from STATE (questions 41, 43 and 38)

- **Sol, by F_runs' order:** M1 on Olmo's validation halves chained until 800; then release the three held Olmo test
  jobs (5629397, 5629401, 5629403) and M1's §9 read with the DPO note; if M1 passes, its seeds 1-2 by option (a), at
  most 60 GPU-hours. Olmo's test chains (B4 now; the base chain, B3 and B2 after the release) sealed unread, chunk by
  chunk. E1 on Olmo kept going. New jobs on the highest fair-share account (`gate.py --account auto`).
- **If the seal opens** (M1 on Olmo's verdict is the last): Qwen3 8B's test runs are all in and sealed (the base
  chain 5,760, B3 1,600), so its Phase 5 read runs once by F_runs' order: `f_read.py test`, Table 4, then
  `frontier_test.py --test`. Olmo's waits for its own test runs, M3a's included (built from the sealed blind runs
  once the seal opens).
- **The Mac:** light work only, commit, push and sync after each milestone, and a summary at the top of this log at
  the end.

