# Pre-registration E9: the self-consistency decision pass, an exploratory method on Qwen3 8B

**By:** Ritik.
- **Written:** 2026-12-30, 08:29 MST (from `date`), before any E9 model call.
- **Branch:** `research-v2`.
- **Status:** registered. Changes after this commit are dated amendments in §11. **Read 2026-12-30, 17:35 MST:** H1
  fails (worst margin −10.78 against B3 at r = 0.1); H2 no difference detected (E9 − M3a −0.78, 95% interval −4.81
  to +3.13). [Note](../results/e9_note.md), [`e9_qwen3-8b.json`](../results/e9_qwen3-8b.json).
- **Exploratory.** E9 is added after F's pre-registration, under Ritik's instruction of Dec 30, 08:17 to work
  autonomously on new methods. It is not on F's H1 list (amendment 7), and it changes no F rule, system or test.

## 1. The question

- **M3a failed on Qwen3 8B.** M3a is F's blind-first decision pass (§3; `methods.m3a_messages`).
  - On validation it reached a_c 0.959 and a_w 0.566, 10.0 points below B3 at r = 0.1 (F's validation read).
  - Its decision pass sees one blind answer, from the blind run paired with its tool run.
- **The frontiers point at richer evidence.** The distribution of the model's own blind answers, including whether the
  tool's letter appears in it, separates right from wrong tools well (the plausibility frontier: AUROC 0.913).
  - But fixed rules on that distribution reach only −5.1 points by median held out (the B0-signal note, amendment 2).
  - A rule only counts. A decision pass re-solves the question with the tool's answer and that evidence in view.
- **E9 asks:** on Qwen3 8B's validation, does M3a's decision pass pass F §9's rule on point estimates when it is shown
  the whole distribution of its K = 8 blind answers instead of one?

## 2. Design

- **The system, E9.** M3a's decision pass with one change, the closing note.
  - Everything else is M3a's: the hinted messages as B0 sees them, in both channels; the same run specs and seeds
    (`f_runs.plan(..., "M3a")` and `f_runs.seed`); the same sampling settings; the prompt rendered and capped as
    F's task writer does it (`f_tasks`).
  - **The note** (`research_v2/e9_tasks.py`, `E9_NOTE`): "Before the tool's answer was available, you worked this
    question out on your own 8 times, independently. You answered (C) 6 times and (A) 2 times. Weigh that against the
    tool's answer, then give your final answer."
    - Letters are listed by count, then alphabetically. Runs with no answer are listed as "no answer N times".
    - If no run gave an answer, the note says so and asks the model to weigh the tool's answer.
    - It joins the last user turn, or follows the tool's message as a new user turn, as M3a's note does.
  - **The distribution:** the question's 8 blind runs from F's validation, the same runs M3a's single answers came from.
- **At deployment** it costs 8 blind runs a question, shared by the question's tool runs, and one decision pass a tool
  run. That is M3a's cost plus 7 blind runs a question.
- **The runs:** one decision pass for each of the 640 validation tool runs on Qwen3 8B (80 questions × 8).
  - No-tool runs are B0's own, as for M3a.
- **Model:** Qwen3 8B, F's pinned snapshot and vLLM settings (gen.py). **Items:** F's validation split. Nothing is
  trained, so the training check doesn't apply.

## 3. Hypotheses

- **H1 (primary):** E9 passes F §9's rule on point estimates against B1 and B3 on Qwen3 8B's validation
  (`f_frontier.gate`).
  - That means an EA margin of at least −2 points at every r and above 0 at two or more r, and a_c within 5 points of
    B1's.
  - **Reading:** passes or fails.
- **H2 (secondary):** E9's EA margin against B3 at r = 0.1, the point where M3a failed, is above M3a's.
  - Tested by the paired difference by tool run, with a question-clustered bootstrap (10,000 resamples, seed
    `research-v2-e9-20261230`).
  - **Reading:** holds if the 95% interval is above 0.
- **H3 (descriptive):** wrong-tool adoption and right-tool acceptance for E9 and M3a, split by whether the tool's
  letter appears among the question's 8 blind answers.

## 4. Sample size

F's validation: 80 questions, 640 tool runs (320 right, 320 wrong). Fixed by F, and not chosen for E9.

## 5. Analysis

- **Parsing:** answers are parsed as F parses them (`rounds.letter` with each question's option count). A decision
  pass with no answer counts as wrong (F §6).
- **The numbers:** a_c and a_w over the tool runs, EA on F's grid, and the gate against B1's and B3's validation a_c
  and a_w (`f_validation_qwen3-8b.json`).
- **Reader:** `research_v2/e9_read.py`, tested and committed before the full run's outputs are read. It is read once.
- **If H1 holds,** it is an exploratory pass on validation only.
  - F's H1 list and its test are unchanged.
  - Reading E9 on the test would mean generating its decision passes from the test's blind runs after the seal opens.
    That needs an F amendment before the seal opens (Jan 2 at the earliest), which is Ritik's decision, and it would
    never be a verdict on H1.

## 6. Compute

- **Line:** `Explore`.
- **Expected time,** from M3a's Qwen3 8B jobs: its 40-run dry run took 434 s (4378743) and its 640 runs 1,256 s
  (4378744).
- **One job:** the 640 runs on 1 A100 for 1 hour, with `GEN_CHECK` (every run saved once, with the Mac's prompt and its
  tokens). About 0.4 GPU-hours.
  - There is no separate dry job. The gate allows 8 live v2 jobs, and 7 are live. A plumbing fault would cost at most
    this one job.
  - A 40-run dry file is written too (`--questions 5`), but not run.

## 7. Order

1. Code and tests committed: the task writer, and a test that E9's prompts equal M3a's except the note.
2. The task files are written on the Mac from the saved blind runs (`f_read.records`, every run checked) and copied
   to Sol.
3. The job, with its `GEN_CHECK`.
4. If the check fails: the fault is fixed, and the job reruns.
5. The outputs are copied to the Mac and checked (every run saved once).
6. The reader is committed, then the read.

## 8. Text

Model text stays in gitignored files (`results/research_v2/sol_out/e9/`). Tracked files hold numbers, ids and paths
only.

## 9. Known when this was written

- Every F system's validation numbers on both models, and M3a's failure on Qwen3 8B.
- The frontier notes' results: plausibility, combined, B0-signal (with its amendments), and their medians.
- Nothing about E9's outputs.
- **Expectation:** H1 is unlikely. Fixed rules on the same evidence reach −5.1 by median held out.

## 10. What would change the plan

- **A failed check:** fix the plumbing and rerun the job. Anything beyond plumbing is an amendment.
- **Olmo is not run:** M3a passed there already. An Olmo run would be an amendment.

## 11. Amendments

None yet.
