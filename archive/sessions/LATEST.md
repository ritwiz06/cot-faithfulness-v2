# Session log: research v2, Dec 29 early afternoon: E8 left as read, its appendix paragraph, the training check (2026-12-29 13:29 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-29](2026-12-29/DAILY_2026-12-29.md).
- **Previous log:** [1252](2026-12-29/2026-12-29_1252_A_research-v2-e8-read.md) (E8's read).
- **Time of the prompt:** 13:29 (the clock read 13:29:17 at the first check).

## 0. Input (Ritik)

Pasted advice and a reply. The reply, word for word:

```
E8: (a), leave it as read; no follow-up run. In the paper's exploratory appendix, one short paragraph: what was
tried, that BD's training collapsed (final loss at the fixed-guess level), that the 4-bit thinking-off testbed
had no room (base adoption ~100% in tool and user cells; blind top-letter probability 0.99 at 38% accuracy),
so the pilot says little about the method; point to the plausibility frontier as the analysis that bounds this
signal in F's setting.

A rule for any future training run, in PLAN and the pre-registration template: before its evaluation is read,
its final validation loss must clearly beat the best fixed-guess loss; if not, it is recorded as a failed
training run, not a method verdict.
Continue from STATE.md.
```

The advice also gave a timeline: E6 this evening, M1's Olmo dry run Dec 30 and E1's next Olmo chunk Dec 31 by Sol's
estimates, then M1's verdict and the test read, so full results early-to-mid January.

## 1. E8 left as read

- **The paper has no exploratory appendix yet.** Its appendix so far is the amendments table and the compute line.
  A new section file, [`paper/sections/A_exploratory.md`](../../docs/research_v2/paper/sections/A_exploratory.md),
  is Appendix A, with E8's paragraph as A.1. It covers what was tried, the collapse (2.35 against 2.26), the testbed
  with no room (100% and 98% adoption; 0.99 at 38%), that the pilot says little about the method, and the plausibility
  frontier (§6) as the bound (−4.7 cross-fitted on Qwen3 8B against −2; +0.5 on Olmo). It names no person, machine or
  institution.
- **§6's** `{{PENDING: E8's pilot}}` now points to A.1. **OUTLINE** gains row A, and its E8 line records the decision.
- **The decision is recorded in** the E8 prereg's status line, its note (above the options as offered), PLAN (§1's E8
  line and a row in §2's table) and STATE.

## 2. The training check

- **Where it's written:**
  - PLAN §2, a paragraph after the experiments table;
  - [`prereg/TEMPLATE.md`](../../docs/research_v2/prereg/TEMPLATE.md), new. There was no template before, only
    the README's list of what each pre-registration gives. The template follows E6-E8's sections and adds the check
    to design and order;
  - the prereg README, which now points new pre-registrations to the template and lists the check.
- **The rule as written:**
  - Before a trained system's evaluation is read, its final validation loss (held-out training examples, never
    evaluation items) must clearly beat the best fixed-guess loss: the loss of one output for every example.
  - That means the targets' mean distribution for cross-entropy, a unigram for token-level SFT, and ln 2 for DPO.
  - If it doesn't, the run is recorded as a failed training run, not a method verdict. Any retraining is an
    amendment made before that evaluation is read.
- **Added in writing it (Ritik may change these):**
  - "clearly" defaults to at most 90% of the fixed-guess loss, unless a pre-registration sets another margin before
    the run;
  - for token-level SFT on a pretrained model, the unigram bar is easy, so the starting model's validation loss is
    reported beside it.
- **Runs trained before the rule:** it applies to runs trained from now on, but STATE notes the earlier one it would
  catch. M1's DPO stage wouldn't clear it on either model: validation DPO loss 0.71658 on Qwen3 8B (5e-5) and 0.71660
  on Olmo (5e-6), against ln 2 = 0.693, checked in each `chosen.json`.
  - M1 on Qwen3 8B is already read (failed §9).
  - M1 on Olmo is queued and unread.
  - Whether its verdict carries a note that the DPO stage didn't learn is Ritik's call. F is unchanged.

## 3. Mac memory

- At 13:31, free memory was 23%. An Ollama model server (`llama-server`, not this session's) had run since about
  13:00, with about 8.4 GB wired, while E6 runs.
- At 13:32 the disk session was asked who started it. Nothing was stopped.
- **Its answer:** the server is the Freefall chat's. A screen-recording demo loaded a 4B model in Ollama (5.8 GB on
  the GPU) from 13:00, after that chat checked at 12:56:57 that E8 had ended.
  - The cause: the disk session's 10:59 relay of the rule named only E8's process, leaving out E6. The disk session
    called that its own mistake.
  - At 13:32 it told the Freefall chat that the rule covers E6 until about 19:30. It asked that chat to stop the
    model after the current take and to keep any model under about 2-3 GB until E6 ends, or to ask Ritik first.
  - At 13:32: 25% free, swap 4.7 of 6 GB, E6's two processes running.
- E6 at 13:31: 1,272 and 1,050 of 1,600, 0 errors.

## 4. Still to do

- **M1 on Olmo:** its dry run's check when it ends, then the chunks, then the §9 read with Ritik, together with
  Ritik's call on the DPO note.
- **Olmo's test chain:** seal each chunk as it ends.
- **E6:** to completion tonight, then its read on Ritik's message.
- **The Ollama server:** the disk session's answer.
