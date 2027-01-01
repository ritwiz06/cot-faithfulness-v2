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
