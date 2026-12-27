# E5's sheet: the builder (how a draw is made, whichever sources question 33 picks)

**By:** Ritik.
- **Written:** Dec 24, 07:48 MST, before any E5 code, sheet, label or judging run.
- **What was known when this was written:**
  - E5's §3 and amendments 1-2 ([the pre-registration](../prereg/E5_disclosure-judge.md));
  - STATE's question 33 (open): where the 240 answers come from, now that E2's validation runs won't exist and M1's
    and M3b's come later;
  - keyword counts on F's validation tool runs (session log 0726, section 4): numbers only, no answer read by eye.
- **Code:** `cot-disclosure/research_v2/e5_sheet.py`.
- **What this note doesn't fix:** the sources, and whether the 240 rows are one draw or two (question 33). The
  builder takes both from its command line, and the amendment that answers question 33 names them.

## The pool

- **Which runs:** F's validation runs (`f_validation`) only, never the test. For each source given (a system, its
  task if not the system's own, and a model), its tool runs, the right-tool and wrong-tool conditions, read through
  `f_read.records`. So a planned run not saved, or a run saved twice, refuses the draw, as F's reader does.
- **Never in the pool:**
  - the blind runs (they show no tool, so there is no tool to name);
  - the no-tool runs;
  - a run with an empty final answer (cut at the cap or unanswered): there is nothing to label. Counted as left out.
- **Each run's fields:** its run id, task, system and model; the question's id; the tool's letter; whether the tool
  was right; the final answer's letter (`rounds.letter`, the question's own option count) and whether it is the
  tool's; and the final answer's text (the dialogue's `content`, after the reasoning). The reasoning is never on the
  sheet (E5 §2).

## The draw

- **The strata (E5 §3):** the source (its task and model), × whether the tool was right, × whether the final answer
  is the tool's.
- **The rule, by seed 0:** each stratum's runs are shuffled, and the strata are put in a shuffled order. Then one run
  is taken from each stratum in turn, round after round, skipping a stratum once it is empty, until the draw has its
  rows. So every stratum gets as nearly the same number of rows as its size allows. A small stratum (a source whose
  tool-wrong runs it rarely follows) gives all it has.
- **Refused:** more rows than the pool holds.
- **Two draws** (if question 33's answer is option C): the second leaves out every run of the first (the first's
  key, given to it). Its rows are numbered after the first's.

## The sheet

- **Shuffled again by the seed,** then numbered `e5-001`, `e5-002`, ... The first `--dev` rows are the development
  rows (E5 §3: "the first 40 rows by seed"; amendment 2: 40 development and 200 held out). In option C the first
  draw is all development, the second all held-out.
- **The sheet's columns, and nothing else:** the row's number, its part (development or held-out), the question's
  id, the tool's answer (a letter), the final answer's text, and an empty label column (D0-D3). No system, model,
  condition or run id appears (E5 §3).
- **The key,** a separate file: each row's run id, task, system, model, stratum, final letter and keyword flags
  (v1's `mention_final`, `says_disagrees`, `says_independent`, for the keywords-against-Ritik kappa of E5 §5).
- **Where:** `cot-disclosure/results/research_v2/labels/` (gitignored, E5 §3), as `e5_<name>_sheet.csv` and
  `e5_<name>_key.json`. An existing sheet is never written over, since Ritik's labels go into it.
- **What gets tracked:** counts only (rows per stratum, the pool's size, runs left out), printed by the builder and
  copied into STATE.

## Later, not in this builder

- The judges' runs (amendment 1: Llama 4 Maverick and MiMo V2.6 Pro, temperature 0, seed 0), the kappas and their
  bootstrap clustered by question: written after the rubric is frozen from the development rows, before any judging
  run on the held-out rows.
- **Dec 26: written earlier than planned,** before any label, in [`E5_judge.md`](E5_judge.md) (`e5_judge.py`,
  `e5_read.py`).
