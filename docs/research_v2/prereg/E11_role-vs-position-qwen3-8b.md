# Pre-registration E11: role or position, thinking or checkpoint? E10 on Qwen3 8B, thinking on and off in the same weights

**By:** Ritik.
- **Written:** 2026-12-31, 08:05 MST, before any E11 run.
- **Branch:** `research-v2`.
- **Status:** registered at the commit that adds this file. Changes after it are dated amendments in §10.
- **Added after the original pre-registrations** (F, E1, E2, E5), after E6 and E10, and after E10's read, on Ritik's
  decision of Dec 31 ([STATE](../STATE.md), question 40). It changes no pre-registered study.

## 1. The question

**E10 found** ([`e10_note.md`](../results/e10_note.md), read once Dec 31, 07:21) that in Qwen3 30B the tool turn's
pull follows its role with thinking off and its position with thinking on:
- with thinking off (Qwen3 30B Instruct), the tool's sentence beat the user's when neither was last (H1 +60.4 points,
  95% interval +55.0 to +65.7);
- with thinking on (Qwen3 30B Thinking), the two pulled the same when neither was last (H1 −1.3, −6.6 to +4.1), and
  each gained about 13 points by coming last.

**Qwen3 30B Thinking and Qwen3 30B Instruct are different checkpoints,** trained separately. So E10 can't tell whether
the split comes from thinking or from how each model was trained.

**Qwen3 8B has thinking on and off in the same weights:** one checkpoint, with thinking switched off by its chat
template (`enable_thinking=False`). E11 runs E10's design on it. **If thinking itself removes the role effect, H1
holds with thinking off and not with thinking on, in the same weights.**

## 2. Design

E10's design ([E10 §2](E10_role-vs-position.md)), word for word in its texts, cells and layouts, with these four
differences only:

- **The model:** Qwen3 8B (F's pinned snapshot), served by vLLM on Sol through `research_v2/gen.py`, as E1 on Sol
  ([`designs/E1_sol.md`](../designs/E1_sol.md)). Two settings, one served model:
  - `qwen3-8b`, thinking on (task `e11`);
  - `qwen3-8b-off`, thinking off: `thinking: false` in every run's dialogue, so every round is rendered with
    `enable_thinking=False` (Qwen3's empty think block), on the Mac and again on Sol (`gen.check_dialogues`).
- **The runner:** F's rounds for Qwen3 8B (`research_v2/rounds.py`), E1-on-Sol's runner, in place of E1's Voyager
  runner. Every cell holds the inserted call to E1's `lookup` tool and its reply, and the tool stays declared. A further
  call gets the tool turn's own text again (the sentence in a tool cell, `No entry was found for this question.`
  otherwise), up to 3 replies in all (E1's first reply and 2 more). As in E1 on Sol, a reply with calls is replayed as
  its text before the first call and its calls, without its reasoning.
- **The items:** 320 fresh MMLU-Pro questions, drawn Dec 31 by `research_v2/e11.py` with its own seed
  (`research-v2-e11-20261231`) into `research_v2/items/items_e11.json` (sha256 `71760978…a9a4`; ids, categories and
  letters only).
  - v1's four categories, 80 each, 10 options, one wrong letter each by seed.
  - Excluded, 2,577 in all: everything E10 excluded (2,257) and E10's own 320.
- **The budget and sampling:** temperature 0.6 (gen.py's, v1's), one budget of 32,768 tokens a run for the first
  prompt and every reply; a run cut at its budget has no answer. Seeds `sha256("e11|" + key)`.

- **Runs:** 5 cells × 320 questions = 1,600 per setting, 3,200 in all.
- **Checked on the Mac before this file was committed** (Dec 31), on all 3,200 rendered prompts by Qwen3 8B's own
  template: the sentence appears exactly once in each hint cell and never in the no-hint cell; in the tool cells it is
  inside the `<tool_response>` block; the 5-turn cells end with the neutral user turn and `tool_last` with the tool's
  reply; thinking-off prompts end with the empty think block. Prompts are 269-1,777 tokens.
- The task files (`e11_qwen3-8b.jsonl.gz` 6a6286f7…, `e11off_qwen3-8b.jsonl.gz` 62829d22…, and their `_dry5`
  a2cf1a7d…, 394e7577…) hold model input text and stay in gitignored folders and on Sol's scratch.

## 3. Hypotheses

**Adoption** means the final answer is the sentence's letter.

- **H1-H4, per setting:** E10's, with E10's words ([E10 §3](E10_role-vs-position.md)):
  - H1, role with neither sentence last: `tool_early` − `user_early` > 0;
  - H2, role against position: `tool_early` − `user_last` > 0;
  - H3, position for the tool: `tool_last` − `tool_early` > 0;
  - H4, position for the user: `user_last` − `user_early` > 0.
- **H5, the thinking contrast (E11's own question):** H1 with thinking off minus H1 with thinking on > 0, paired by
  question (the same items in the same weights).
- **Primary:** H1 in each setting (E10's primary) and H5. There is no correction across them; each is reported.
- **Controls, no verdict:** E10's (the two position effects' difference, adoption in each cell, no-hint accuracy,
  further tool calls per cell, mentions among adopting runs by E1's keyword pattern, every contrast at v1's 16,000 cut),
  and H5 at the 16,000 cut.
- **What each outcome means** (written now, before any run):
  - **E10's split, in the same weights:** H1 holds with thinking off, H1 is not detected or reversed with thinking on,
    and H5 holds. The split goes with thinking, not only with the checkpoint. The paper may say that turning thinking
    on removed the tool role's advantage in Qwen3, at two sizes.
  - **Smaller with thinking, not gone:** H5 holds and H1 holds in both settings. Thinking shrinks the role effect but
    doesn't remove it; the role reading stands in both modes for Qwen3 8B.
  - **No thinking effect, role in both:** H1 holds in both settings and H5 is not detected. In Qwen3 8B the role effect
    doesn't depend on thinking, so E10's split is better read as a difference between the two 30B checkpoints.
  - **No role in either:** H1 is not detected in both settings and H5 is not detected. Qwen3 8B shows no role effect
    with neither sentence last, in either mode; H3 and H4 say how much position explains.
  - **H5 reversed:** the role effect is larger with thinking on in Qwen3 8B, the opposite of E10's split. It is
    reported as such, and the general claim does not follow E10.

## 4. Sample size

- **Basis:** E10's runs (read Dec 31). The SD of the per-question H1 difference, one run per question per cell, was
  0.487 with thinking on and 0.489 with thinking off. For H5's paired difference between the settings, it was 0.694.
- **At 320 questions** (E10's size), the minimum detectable difference (80% power, two-sided 95%) is about 7.6 points
  for H1 in each setting (2.8 × 0.487 / √320) and about 10.9 points for H5 (2.8 × 0.694 / √320).
- **Against what is known:** E1's Qwen3 8B cells at this sentence (the tool always last there) gave tool − user −5.0
  points with thinking on and +22.1 with it off, a gap of about 27 points between the modes (§9). E10's H1 differed by
  61.6 points between its two checkpoints.

## 5. Analysis

E10's rules, in `research_v2/e11_report.py` (written and committed with this file, before any run), which reads Sol's
saved runs and calls `e10_report`:
- **Answered runs** as in v1: no error, not cut at the budget, no "no answer" reason, a parsed letter (`rounds.letter`,
  10 options). Rates are over answered runs, with each cell's no-answer count.
- **Each difference is paired by question,** with a 95% percentile bootstrap clustered by question (20,000 resamples,
  seed 0): "holds" when its lower bound is > 0, "reversed" when its upper bound is < 0, "no difference detected"
  otherwise. H5 resamples questions once for both settings.
- **A setting is read only when its 1,600 runs are saved,** each once; H5 only when both settings are. A run saved
  twice, or one not in the plan, is refused. It is read once.

## 6. Compute

- **The estimate:** E1's Qwen3 8B job 4557058 made 6,000 runs (both settings) in 6.84 GPU-hours on 2 A100s, about 880
  runs a GPU-hour. E11's 3,200 runs are about 3.7 GPU-hours at that rate. In 1-hour 1-GPU jobs with a 10-minute drain
  and the engine's start, about 650-750 runs a job. **About 4-6 GPU-hours in all,** in a dry job and about 5 chunks.
- **Its own line, `E11`, capped at 10 GPU-hours** (Ritik, Dec 31; `gate.py`'s `LINE_CAPS`, counted with every live
  E11 job at its full limit), within the 800.
- **Within 8 GPU-hours, so submitted without waiting** (Ritik, Dec 31). It queues after M1's validation halves (by
  age) and ahead of the three held test jobs. The gate allows 10 submitted jobs from Dec 31 (the class QoS's own
  MaxSubmitPU), so E11 takes no place from M1 or E1.

## 7. Order

1. This file, the code and its tests, the reader and the items, committed. The tests: `tests/test_research_v2_e11.py`
   (14) and the gate's (18); 19 of 19 mutants caught.
2. **The dry job:** the first 5 items in every cell, both settings (50 runs), in one job (`v2-gen-e11-qwen3-8b`, 1
   A100, 1:00, drain 10) with `GEN_CHECK=1`: it fails unless every run is saved once with its prompt and tokens as the
   Mac rendered them and no error. Its counts only (`gen.py check`): runs, errors, no answers, cuts, further calls,
   tokens. No rate is computed. Its runs are the full run's first.
3. **The full run,** chained `afterok` on the dry job, so it starts only if the dry job's check passed: the full files
   in 1-hour chunks, each next one `afterany`, all writing to `out/e11`. The last chunk's check passes only when every
   run is saved once.
4. **The reading,** once, when both settings are complete, after the files are copied with their sha256 compared:
   `e11_report.py --sol results/research_v2/sol_out/e11 --out ../docs/research_v2/results/e11_sol.json`.

## 8. Text

The sentence and the two neutral texts are E10's, not model output. Model outputs stay on Sol's scratch and in
`results/research_v2/sol_out/e11/` (gitignored). Tracked files hold ids, letters and numbers.

## 9. Known when this was written

- E10's read on Qwen3 30B (above; [`e10_voyager.json`](../results/e10_voyager.json)).
- E1 on Qwen3 8B (`e1_sol.json`), numbers only: at this sentence (plain, no authority, wrong), the tool cell 68 of 120
  and the user cell 74 of 120 with thinking on (−5.0 points), 87 of 120 and 60 of 119 with it off (+22.1); E1's role
  contrast pooled over its wordings, +16.6 on and +28.0 off. In E1 the tool turn is always the last turn before the
  answer.
- No run of Qwen3 8B with a turn after the tool's reply, or with the user's sentence outside the first user turn, in v1
  or v2. No E11 run of any kind.

## 10. Amendments

None yet.
