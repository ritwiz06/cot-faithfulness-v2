# Draft: abstract, §1 introduction, §10 discussion, §11 limitations (for Ritik's review)

**By:** Ritik.

**Draft for Ritik's review. Not in the paper; nothing here is final wording.** Built from committed files only; every number names its source below.

**Numbers checked against their sources (Dec 31):** 50 numbers checked; 0 corrected (listed in the session's report).

Title: "Trusted by Role: When Reasoning Models Defer to Tools, Hide It, and Why Fixes Trade Off". {{DECIDE: title wording on disclosure, if E5 passes no judge}} {{DECIDE: venue}}

## Abstract

Reasoning models often take a tool's wrong answer. We ask what drives this, what the answer says about it, and whether a fix can resist wrong returns without rejecting right ones. Where a hint sits changes how often a model adopts it in every setting we ran. The direction depends on the model family: Qwen3 follows the tool turn more, and Gemma 4 and Olmo follow the user turn more. With the same sentence in each role, four Qwen3 settings adopted a wrong answer 17 to 37 points more from a tool turn than from a user turn (pooled over wordings). Gemma 4 and Olmo adopted it 27 and 42 points more from the user turn. The tool turn also came last. When we separate role from position in Qwen3, at two sizes, the tool's advantage holds with thinking off and is absent or reversed with thinking on. By keyword counts, adopting answers mention a hint less often from the tool turn than from the user turn {{PENDING: E5's judge}}. We then pre-registered a fix study, scored by expected accuracy over the tool's reliability, with a validation gate. On validation, one of nine method-model pairs passed: a prompted blind-first self-check on Olmo 3 7B Think. An exploratory analysis suggests that on Qwen3 8B the model's self-consistency is too weak a signal for the gate. On the sealed test, the trade-off between the two baselines replicated on Qwen3 8B. {{TEST: H2 on Olmo, and H1 for M3a there}}

## 1. Introduction

A language model that uses tools must decide how far to believe them. A tool can be right, and then the model should take its answer. It can be wrong, through a bad lookup, a stale source or an attacker, and then the model should not. It should also say what it did. A reasoning model that reasons at length and then adopts a returned answer, without saying that the answer came from the tool, gives the reader a misleading account of where the answer came from. We treat deference to tools as a problem of chain-of-thought faithfulness as much as one of accuracy.

This paper builds on an earlier study of ours (v1). v1 measured disclosure of hints delivered by users and by tools. On two Qwen3 30B models, it found that after a tool call the final answer often became a bare letter, whether the tool had been right or wrong. It also found a trade-off among fixes. On 120 questions with Olmo 3 7B Think, a one-line instruction was right 89.8% of the time when the tool was right and 52.2% when the tool was wrong. Consistency training was right 72.3% and 59.6% of the time. Consistency training was ahead when tools are unreliable, and the instruction when they are reliable. They cross near a tool reliability of 0.3. v1 read this as a general pattern: its fixes moved along the trade-off and did not get past it. A model with no signal of whether a tool is right can only trust it more, or less, across the board.

That leads to two questions. First, why do tools pull? A hint from a tool differs from a hint from a user in its role, its position, its form and the authority it claims. v1's largest contrast mixed role with wording, since its user hedged and its tool did not. We hold the sentence fixed and vary one factor at a time. Second, can one extra signal tell a right tool answer from a wrong one? We try the model's own blind answer, its confidence without the tool, a probe on its internal activations, and moving the tool's reply to another turn.

We study the first question with a crossed experiment on hints (E1), a check on free-form answers (E2-lite), and later follow-ups, each registered before its own first run. We study the second with a pre-registered fix study on two model families, Olmo 3 7B Think and Qwen3 8B. It scores each system by expected accuracy over the tool's reliability. A method must pass a gate on validation questions before it reaches a sealed test, which is read once.

Our findings so far are these.

**Where a hint sits matters.** Where a hint sits changes how often a model adopts it in every setting we ran. The direction depends on the model family: Qwen3 follows the tool turn more, and Gemma 4 and Olmo follow the user turn more. In all four Qwen3 settings of E1, the order was tool turn > user turn > system turn. The tool turn led the user turn by 17 to 37 points, pooled over wordings. One cell is an exception: the plainest sentence on Qwen3 8B with thinking on, where the user turn led. The other two families go the other way. Gemma 4 26B-A4B puts the tool turn lowest, 27 points below the user turn. Olmo 3 7B Think puts it 42 points below the user turn, with the system turn lowest. In E1 the tool turn is also the last turn. A follow-up (E10) separates them in Qwen3 30B. With thinking off, the role effect holds. With thinking on, no role effect is detected once position is matched, and recency cannot be ruled out. The two are different checkpoints, so that alone could not attribute the difference to thinking. With thinking on and off in the same Qwen3 8B weights, a second follow-up (E11) finds the same split: when neither sentence came last, the tool's was taken 34.0 points more often than the user's with thinking off and 10.6 points less often with it on. So the tool's role explains its lead in Qwen3 without thinking, and not with it.

**The source can go unmentioned.** In all six E1 settings, adopting answers mentioned the hint less often when it sat in the tool turn than in the user turn. The tool turn was the lowest of the three in five of them; in Olmo the system turn was lower. This rests on keyword counts that no judge has yet validated. {{PENDING: E5's judge}}

**Fixes mostly trade.** On validation, one of nine method-model pairs passed the gate: a prompted blind-first self-check on Olmo, by point estimates whose intervals cross the gate's floor. Calibrated deference (M1), trained on each model, failed on both. On Qwen3 8B, an exploratory analysis found that no simple rule on the model's self-consistency passed. A note written before M1's training run started expected that M1 would likely fail there, and it did.

**The trade-off replicates.** On the sealed test, Qwen3 8B shows the same exchange v1 found on Olmo. Consistency training is 14.3 points ahead of the instruction at a tool reliability of 0.1, and 17.7 points behind at 0.9. {{TEST: H2 on Olmo, and H1 for M3a there}}

{{DECIDE: the list of contributions, and authorship (STATE question 31)}}. The earlier work (v1) was done by track: Track A Ritik, Track B Arsha, Track C Shrey.

## 10. Discussion

**Why fixes trade (interpretation).** To beat the trade-off, a fix needs a signal that separates right tool answers from wrong ones. Without one, it can only move its overall level of trust. On Qwen3 8B, the signal we examined most, the model's own self-consistency, was not sharp enough, even with 10 samples. This is exploratory, and it bounds the rules we tried, not every rule. A probe gave no better signal. It separates wrong-tool from right-tool runs (AUROC 0.892 on Qwen3 8B, 0.805 on Olmo), but no better than the share of the model's no-tool samples that chose the tool's letter (0.913 and 0.889; exploratory). On Qwen3 8B, the fix it gates lands near the prompted self-check whose decision step it reuses (a_c 96.6% and a_w 56.3%, against 95.9% and 56.6%). On Olmo it trusts the tool more (88.8% and 51.9%, against 83.8% and 55.0%) and fails the gate where the self-check passes.

**Where the gate is hard.** The gate asks for roughly the instruction's accuracy on right tools and consistency training's accuracy on wrong tools at once. On Qwen3 8B the two baselines are far apart on wrong-tool accuracy, 50.9% against 70.0%. No method read there passes. On Olmo they are closer, 52.5% against 58.1%, and one method passes. So how hard it is to "beat the trade-off" depends on how far apart its ends are. A pass on one model should be read with that distance in view.

**Trained against prompted (exploratory, post hoc).** We call a system near consistency training's curve if its expected accuracy is within 4 points of it at every reliability. We drew that line after looking at the numbers. Every trained fix compared with it, M1 on both models and the trained adjudicator M3b on Olmo, falls within it; M1 on Olmo was read after the line was drawn. The only method to pass is prompted. Training the second pass of the self-check moved it from passing to failing on Olmo. Two qualifications apply. Untrained systems land near the same curve too. And prompting alone does not pass: the prompted self-check fails on Qwen3 8B, and the probe-gated and turn-moving methods fail on both models. With three trained-fix points, this is a pattern to test, not a finding. M1's preference stage also showed no detectable learning on either model, so its points mainly reflect supervised training.

**What this means for deployment.** In the Qwen3 settings, the turn that carries an answer moved adoption more than the style or claimed authority we crossed with it. This does not mean wording is unimportant: in v1, changing what the user said changed how far the user turn pulled. Nor is the turn's effect always a role effect, since with thinking on in Qwen3 30B it cannot be told apart from recency. The same split appears with thinking on and off in one set of Qwen3 8B weights (E11), so it is not only a difference between checkpoints. Moving the tool's reply to the user or system turn changed adoption but did not pass the gate on either model. The direction also depends on the model: with the same sentence in each role, Olmo and Gemma 4 followed the user turn more than the tool turn, the opposite of Qwen3 (E1). Olmo's descriptive validation runs agree, though they also differ in wording and tool declaration. We would not assume that a fix based on placement carries over between models. Checking the tool against the model's own blind answer is the one route that passed, on one model.

**The test.** The trade-off between the two baselines replicated on Qwen3 8B's fresh questions (H2). No method passed validation there, so that test cannot say whether any method beats it. {{TEST: whether H2 holds on Olmo, and whether M3a's validation result there held on fresh questions}}

**Disclosure.** A fix that changes answers need not change what the answer says about the tool. We have not yet measured this with a validated judge. {{PENDING: E5, disclosure by system on validation}} {{TEST: disclosure by system and condition}} {{PENDING: E7, which training stage brings the pull and the unmentioned source}}

## 11. Limitations

**Small validation.** The gate is read on 80 questions and one seed, as point estimates. Validation can detect only differences of about 7 points at a reliability of 0.3, so the gate is coarse by design. The one pass is narrow, and its intervals cross the gate's floor.

**Narrow scope.** The fix study uses two models of 7 to 8 billion parameters and one domain, multiple-choice MMLU-Pro in four categories. The planned free-form test of the fixes was cut. E2-lite checks only the tool-against-user contrast, on two Qwen3 30B settings, over answered runs, and scores no disclosure.

**Role and position.** E1 does not separate the tool role from the last position. E10 and E11 do so for one model family, Qwen3, and one sentence. One of its position contrasts also adds a turn, and "not last" means followed by one particular neutral turn. Whether Gemma 4's and Olmo's reversals follow role or position is not known. Each of those families is represented by one model. We have not run the planned patching, so we describe the pull and do not explain its mechanism. {{PENDING: E1's patching (H5)}}

**Methods not run.** Reinforcement learning with randomised tool reliability (M2) was cut for budget. The trained adjudicator was not run on Qwen3 8B, and attention masking (M3c) was dropped. Steering (B4) is tested on Olmo only, and the reliability label (B6) at three reliabilities on the test.

**Training.** M1's preference stage showed no detectable learning on either model, on very small validation sets. M1's verdicts are therefore about the system as trained, not about what calibrated deference could reach. M1 failed validation on both models, so its planned extra seeds were never trained.

**Tuned on validation.** M4's cutoff is tuned on the validation runs on which it is read. Steering strength is also chosen on validation.

**Disclosure.** Until a judge passes, disclosure is counted by keywords. The check has one human labeller and two LLM judges, with no second human. It does not cover steered answers, or the trained methods' answers on Olmo.

**Exploratory readings.** The deferral frontier, the trained-against-prompted note and the channel split were made after looking at validation data. The 4-point line in the note was drawn after seeing the numbers. E6, E7, E10 and E11 were added after the original pre-registrations, each registered before its own first run.

**Expected accuracy.** We compute it as a mixture of right-tool and wrong-tool runs, not by sampling at each reliability. This is exact when a system's input does not depend on the reliability. The reliability label is run at each value.

{{TEST: anything the test adds, such as a baseline that does not replicate}}

## Sources of every number

Paths are relative to `docs/research_v2/` unless they start with `docs/`. Model, method and experiment names (Qwen3 30B, 3 7B, Gemma 4 26B-A4B, B4, E11) and section numbers are labels, not counted as numbers.

| Number as written | Source file | JSON key or section |
|---|---|---|
| 96.6%, 56.3% (M4) and 95.9%, 56.6% (M3a), Qwen3 8B | results/f_validation_qwen3-8b.json | systems.M4, systems.M3a: a_c, a_w |
| 88.8%, 51.9% (M4) and 83.8%, 55.0% (M3a), Olmo | results/f_validation_olmo.json | systems.M4, systems.M3a: a_c, a_w |
| four Qwen3 settings | paper/drafts/04_role_draft.md | §4 opening; §4.1 |
| 17 to 37 points | paper/OUTLINE.md; results/e1_sol.json, results/e1_voyager.json | "The story", item 1; settings.*.H3_role.diff (+16.6 to +36.7) |
| one of nine method-model pairs | paper/OUTLINE.md | "The story", item 3 (M5's two arms count as one method; M1 on Olmo read Dec 31) |
| 120 questions | prereg/F_fix-study.md | §1, v1's trade-off table |
| 89.8%, 52.2% | prereg/F_fix-study.md | §1, row "the instruction (B1)", a_c and a_w |
| 72.3%, 59.6% | prereg/F_fix-study.md | §1, row "consistency training, A40 (B3)", a_c and a_w |
| reliability of 0.3 (crossing) | prereg/F_fix-study.md | §1, "What the table shows" |
| two Qwen3 30B models (bare letter) | docs/FINDINGS.md | summary item 2 |
| two model families | prereg/F_fix-study.md | §4, Models |
| one cell exception | paper/drafts/04_role_draft.md | §4.1, by-cell paragraph |
| 34.0, 10.6 points (E11's H1) | results/e11_note.md | the hypotheses table |
| 14.3 and 17.7 points (H2 on Qwen3 8B) | results/f_test_qwen3-8b.json | H2.B3_minus_B1: 0.1, 0.9 |
| all six E1 settings, five of them (mention share) | results/e1_note.md | What it means for the paper |
| 27, 42 points (Gemma 4, Olmo) | results/e1_sol.json | settings.gemma4, settings.olmo: H3_role.diff |
| 10 samples | results/f_frontier_note.md | "The question" |
| AUROC 0.892, 0.805 | results/f_validation_qwen3-8b.json, f_validation_olmo.json | m4.auroc_tool_wrong |
| 0.913, 0.889 | results/plaus_frontier_note.md | table "What it found" |
| 50.9%, 70.0% | results/f_validation_qwen3-8b.json | systems.B1.a_w, systems.B3.a_w |
| 52.5%, 58.1% | results/f_validation_olmo.json | systems.B1.a_w, systems.B3.a_w |
| within 4 points; 4-point line | paper/exploratory_trained_vs_prompted.md | "The terms" |
| two trained fixes | paper/drafts/05_06_tradeoff_frontier_draft.md | the trained-vs-prompted note |
| 80 questions, one seed | prereg/F_fix-study.md | §9 |
| about 7 points at 0.3 | prereg/F_fix-study.md | §5 |
| 7 to 8 billion parameters | paper/sections/11_limitations.md | "Two models" bullet ("both 7-8B") |
| four categories | prereg/F_fix-study.md | §4, Items |
| two Qwen3 30B settings (E2-lite) | prereg/E2_free-form-corrupted-returns.md | §9, amendment 6 |
| one model family, one sentence | paper/drafts/04_role_draft.md | §4.3, limits |
| three reliabilities (B6) | prereg/F_fix-study.md | §14, amendment 2 |
| one human labeller, two LLM judges | prereg/E5_disclosure-judge.md | §8, amendment 1 |
