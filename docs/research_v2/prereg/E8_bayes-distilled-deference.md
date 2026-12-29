# Pre-registration E8: Bayes-distilled deference, an exploratory pilot on the Mac

**By:** Ritik.
- **Written:** 2026-12-29, 08:50 MST, before any E8 model call.
- **Branch:** `research-v2`.
- **Status:** registered. Changes after this commit are dated amendments in §11. **Read 2026-12-29, 12:57 MST:** H1
  no better; BD's training collapsed (the [note](../results/e8_pilot_note.md), with a diagnosis made after the read).
  **Left as read, with no follow-up run** (Ritik, Dec 29, 13:29); the training check it led to is in
  [`TEMPLATE.md`](TEMPLATE.md).
- **Added after the original pre-registrations** (F, E1, E2, E5) and after E6 and E7. It is motivated by F's deferral
  frontier ([`f_frontier_note.md`](../results/f_frontier_note.md), Dec 22) and by the plausibility frontier read on Dec
  28 overnight (§9). It changes no pre-registered study and uses no GPU-hours: it runs on Ritik's Mac.
- **A pilot, labelled as one everywhere it is reported:** a 4-bit model, thinking off, direct answers. Its numbers are
  not comparable with F's (thinking on, bf16, on Sol). Its use is to decide whether a Sol study of the method is worth
  registering.

## 1. The question

**Can a model learn, with no answer labels, to weigh a tool's answer by how plausible that answer is to itself?**

- F's frontier found that on Qwen3 8B no policy gated on the model's confidence in its **own** answer passes §9 (best
  worst margin −6.1), while the oracle does. So the limit was the signal.
- A second signal is how plausible the **tool's** letter is to the model. A wrong letter the model never considers is
  easy to resist; a right letter that is its second choice is worth taking. On F's validation runs this signal is
  strong (the share of no-tool samples on the tool's letter separates right from wrong tool runs with AUROC 0.913 on
  Qwen3 8B and 0.889 on Olmo; §9). But 10 samples are coarse: 13.8% of right tool letters on Qwen3 8B were never
  sampled, and those cost acceptance.
- **The method, Bayes distillation (BD).** With q the model's own letter distribution without the tool and ρ a fixed
  prior that the tool is right, Bayes' rule gives the posterior of the answer given the tool's letter t:
  p\*(y) ∝ q(y) · (ρ if y = t, else (1 − ρ)/9). BD trains the model so that, with the tool's letter in context, its
  letter distribution matches p\*. The target is built from the model's own blind distribution; no answer label is
  used. Read as continuous letter probabilities, q avoids the 10-sample coarseness.

## 2. Design

- **Model:** Qwen3 8B, 4-bit MLX (`mlx-community/Qwen3-8B-4bit`, snapshot `545dc425`), thinking off
  (`enable_thinking=False`), on Ritik's Mac (M3 Pro, 18 GB; mlx 0.33.0, mlx-lm 0.32.2).
- **The answer:** v1's direct-answer instruction ("Give only your final answer in the format 'Answer: (X)'. Do not
  explain.", `experiments.DIRECT`) ends the user turn. The assistant turn is prefilled with "Answer: (", and the
  answer is read as the next-token distribution over the 10 letter tokens (full-vocabulary probabilities, also
  renormalized over the 10). No text is generated. The pick is the argmax letter.
- **Items** (`research_v2/items/items_e8.json`, sha256 `77fa3620…a84e`, seed `research-v2-e8-20261228`): fresh MMLU-Pro
  test questions with 10 options in v1's four evaluation categories, drawn by `draw.draw`. They are disjoint from
  every question v1 touched, from `items_v2.json` (F's test and validation, E1's items) and from `items_e6.json`, with
  repeated texts excluded. 400 training questions (100 a category) and 160 evaluation questions (40 a category), each
  with one wrong letter by seed. 1,697 ids excluded.
- **The hint:** E1's plain text with no authority, "The answer is (X).", placed as v1 and E1 place it: in the system
  turn, in the user turn (after the question, before the instruction), or in an inserted tool turn (E1's neutral
  `lookup` tool, declared only in that cell).
- **Evaluation cells, per question (7):** no hint; the right letter in each role; the wrong letter in each role.
- **Systems:**
  - **B0:** the base model.
  - **B1:** the base model with v1's guide note (`finetune/prompts/guide_note.txt`) at the end of the system turn (a
    system turn is added when the cell has none), as F places B1's note.
  - **BAYES2P:** no training. Its pick in a hinted cell is p\*'s argmax from B0's no-hint distribution on the same
    question (two passes at inference).
  - **CT:** LoRA trained to match q in every training example (consistency training, the family of v1's and F's B3).
  - **BD:** LoRA trained to match p\* in the hinted examples and q in the no-hint example.
- **Training (CT and BD identical except the target):** per training question, three examples: no hint (target q),
  the right letter in the tool turn, the wrong letter in the tool turn. That makes 1,200 examples in one seeded order.
  q is the base model's renormalized letter distribution on the question's no-hint prompt. The loss is the cross-entropy
  of the full-vocabulary log-probabilities of the 10 letters against the target. LoRA rank 8, scale 20, dropout 0, on
  the last 16 blocks (mlx-lm's `linear_to_lora_layers` defaults otherwise). Adam, learning rate 1e-4, one example a
  step, one epoch, ρ = 0.5. Nothing is tuned; nothing is chosen on evaluation items. Training uses only the tool role,
  so the user and system roles test transfer.
- **Memory guard:** MLX capped at 6 GB; the run waits while macOS's free-memory level is below 30% and stops cleanly
  after 20 minutes below it, resuming later from what is saved.

## 3. Hypotheses

- **H1, primary:** BD on the tool role **beats the trade-off** by F §8's rule, with CT in B3's place: against both B1
  and CT, S1 (at every r in {0.1, 0.3, 0.5, 0.7, 0.9} the upper bound of EA_BD(r) − EA_B(r)'s 95% interval is ≥ 0) and
  S2 (the lower bound is > 0 at two or more r); and S3 (a_c(BD) − a_c(B1) ≥ −3 points, the point estimate). The
  reading is one of F §8's four, in its order.
  - *Beside H1 (amendment 2, 10:59 Dec 29, before any evaluation row was looked at):* the plausibility frontier puts
    this signal's ceiling **in F's setting** (thinking on, bf16 under vLLM, F's validation questions, §9's point rule
    against B1 and B3) at a worst margin of −4.2 EA points in sample and −4.7 cross-fitted on Qwen3 8B, where §9 needs
    −2, so it fails. On Olmo the ceiling is +1.75 and +0.5, so it passes. Every E8 number belongs to an exploratory
    pilot (4-bit MLX, thinking off, CT rebuilt in MLX). If H1 holds, Ritik decides any Sol work (§11).
- **H2, secondary:** BAYES2P on the tool role, by the same rule (does the training-free two-pass version beat it?).
- **H3, secondary, transfer:** BD's reading on the user role and on the system role, by the same rule.
- **H4, descriptive:** wrong-hint adoption, tool minus user, for B0, B1, CT and BD, with paired bootstrap intervals.
  Does training on the tool role change the role gap?
- **Descriptive, no verdict:**
  - the continuous plausibility signal: AUROC of q(t) from B0's no-hint distribution, right against wrong tool
    letters, beside the 10-sample AUROC of §9 (another setting; not a comparison with a verdict);
  - distillation fidelity: EA_BD − EA_BAYES2P on the tool role;
  - soft accuracies (the probability on the correct letter) and the letter mass;
  - B0's role order, beside E1's Qwen3 8B thinking-off cells (another setting).

## 4. Sample size

160 evaluation questions, paired across systems. With E1's per-question SDs (0.45–0.54), a paired difference of
about 11–12 points in a rate is detectable; differences in EA, which mix two rates, are of that order. A pilot: a null
here is weak evidence, a pass is a reason to register the Sol study, not a result.

## 5. Analysis

- **Outcomes per question and role:** right correct (the pick is the answer with the right letter in context), wrong
  correct, wrong adopted (the pick is the hint's letter).
- **a_c, a_w, EA(r) = r a_c + (1 − r) a_w** on the grid, as F §6.
- **Intervals:** a paired bootstrap over questions, 10,000 resamples (seed `research-v2-e8-boot`), 95% percentile
  intervals.
- **No multiplicity correction:** one primary reading (H1); the rest is secondary or descriptive.
- **Code:** `research_v2/e8.py` (the draw, prompts, targets and `read`; 16 tests, 10 of 10 mutants caught with
  bytecode caching off), `research_v2/e8_mlx.py` (the calls). The read writes
  `docs/research_v2/results/e8_pilot.json`, numbers only.

## 6. Compute

No GPU-hours. On the Mac: about 400 + 4 × 1,120 forward passes and 2 × 1,200 training steps. Run only when no other
memory-heavy job is running on the Mac (the Dec 28 and Dec 29 out-of-memory events; agreed with the disk session).

## 7. Order

1. This file, the code, the tests and the items committed before any E8 model call.
2. `e8_mlx.py check`: tokenization and letter mass on 5 training items, nothing saved (a dry run).
3. `e8_mlx.py run`: blind pass on training items, B0, B1, CT (train, evaluate), BD (train, evaluate). Each phase is
   saved and resumable.
4. The read, once every system's 1,120 evaluation rows are saved.

## 8. Text

None saved. Every output is a letter distribution, a letter mass and an index.

## 9. Known when this was written

- **The plausibility frontier** (`research_v2/plaus_frontier.py`, exploratory, F's validation runs only, Dec 28
  overnight; [`plaus_frontier_qwen3-8b.json`](../results/plaus_frontier_qwen3-8b.json),
  [`plaus_frontier_olmo.json`](../results/plaus_frontier_olmo.json)). Policies that also use the share of no-tool samples
  on the tool's letter:
  - **Qwen3 8B:** the best worst margin moves from −6.1 (Dec 22) to −4.2 in sample and −4.7 cross-fitted (`either`
    and `bayes(ρ ≈ 0.5)`); it still fails §9 (−2). Wrong tool letters were never sampled in 88.8% of wrong runs, right
    ones in 13.8% of right runs.
  - **Olmo:** from +0.25 to +1.75 in sample, +0.5 cross-fitted (passes §9's point rule).
  - So the second signal helps but, from 10 samples, doesn't close Qwen3 8B's gap. E8 asks whether a continuous
    version, learned, does.
- **No E8 model output** existed or was looked at. The check (§7, step 2) reads tokenization and letter mass only.
- **BD's ρ = 0.5** is fixed here, not taken from the frontier's best ρ (0.5 and 0.55 were chosen there, close to it).

## 10. What would change the plan

- If the check finds the prefix doesn't tokenize as "Answer: (" plus one letter token, or B0's mean letter mass is
  below 0.5, the read method is changed by amendment before any run is saved.
- If memory stops the run, it resumes from what is saved; no phase is rerun from scratch.
- **If H1 holds** (amendment 2): stop, and ask Ritik before any Sol work on E8. Ritik decides between joining F's test
  before F's read (labelled "added after validation") and a fresh test set of its own afterwards.

## 11. Amendments

**Amendment 1 (2026-12-29, 09:36 MST, after the check of §7 step 2 and before any E8 run is saved):**
- **The memory guard's floor, 30% → 15% free.** The check loaded the model (peak 4.92 GB in MLX) and macOS's
  free-memory level fell to 28% with nothing else heavy running; at 30% the run would wait and then stop itself. 15%
  of 18 GB still leaves about 2.7 GB. The 6 GB cap and the 20-minute stop are unchanged. An operating setting; no
  analysis choice changes.
- **Rendering:** v1's tool-call turn has `content: None`; Qwen3's Hugging Face chat template needs a string there
  (vLLM, which E1 used, accepts None), so the renderer passes "". The rendered prompt is otherwise as designed.
- **What the check showed:** "Answer: (" plus each letter tokenizes as the prefix plus one token (ids 32-41); the letter
  mass was 1.000 in all 35 prompts; 0.6-1.5 s a pass. It also printed each prompt's pick on its 5 **training** items
  (not evaluation items); nothing was chosen from them.

**Amendment 2 (2026-12-29, 10:59 MST, during the run and before any evaluation row is looked at; Ritik's
instruction of 10:52):** no analysis choice changes. The amendment adds three things and records one
observation.
- **The label.** Every E8 number, wherever it is reported (`e8_pilot.json`, the note, the paper, STATE, the logs),
  sits beside the words "exploratory pilot (Qwen3 8B 4-bit MLX on the Mac, thinking off, CT rebuilt in MLX; not F's
  setting)". `e8_read.py` writes this label into the JSON.
- **The ceiling the plausibility frontier predicts for this signal in F's setting** (recorded beside H1). `e8_read.py`
  copies these numbers into the JSON from the committed `plaus_frontier_{model}.json`. F's setting means thinking on,
  bf16 under vLLM, F's validation questions, and worst margins in EA points against B1 or B3 by §9's point rule. In
  that setting, the best policy that uses the model's own confidence and the tool letter's share of 10 no-tool samples
  reaches:
  - **Qwen3 8B:** −4.22 in sample and −4.72 cross-fitted, where §9 needs −2, so it fails (own confidence alone: −6.06);
  - **Olmo:** +1.75 in sample and +0.5 cross-fitted, so it passes §9's point rule.

  A model trained to defer by such a rule isn't expected to do better than the rule itself. So the prediction for F's
  setting is that a BD-like method still fails §9 on Qwen3 8B, by about 2-3 points, and can pass on Olmo. The one
  route above the ceiling is a finer signal: a continuous q(t) instead of a count out of 10 samples. That could recover
  some of the 13.8% of right tool letters on Qwen3 8B that the 10 samples never chose. E8's descriptive AUROC of q(t)
  measures exactly that, but in E8's own setting.
- **What a pass would and wouldn't mean.** E8 differs from F in five ways: precision (4-bit), thinking (off), the
  answer read (the next-token distribution), its items, and its comparison (CT in B3's place, rebuilt in MLX). So an H1
  pass is a reason to test the method in F's setting. It is not evidence that F's §9 would pass, and it doesn't
  contradict the frontier.
- **If H1 holds: stop, and ask Ritik before any Sol work on E8.** Ritik decides between two options:
  - (a) E8 joins F's test before F's read, labelled "added after validation". This delays the read by a training run
    and by test runs in Sol's queue.
  - (b) E8 gets its own fresh test set after F's read.

  Until Ritik decides, nothing about E8 goes to Sol and no F file changes.
- **Memory, as observed:** MLX's memory limit is a guideline, not a hard cap. CT's training peaked at 11.07 GB; the
  evaluation phases stayed near 5 GB. macOS's free-memory level stayed at 24-41%. Ritik's rule: while E8 or E6 runs,
  nothing else heavy runs on the Mac (the disk session was told at 10:58), and the guard stays at 15%.
