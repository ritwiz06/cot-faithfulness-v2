# Draft: §2 Related work and §3 Methods (for Ritik's review)

**By:** Ritik.

**Draft for Ritik's review. Not in the paper; nothing here is final wording.** Built from committed files only; every number names its source below.

**Checked Dec 31, 08:33 (part C3):** every number below was checked against its source and matches. Notes from the check:
- The role range "17 to 37 points" is OUTLINE's rounding of E1's +16.6 to +36.7 (results/e1_sol.json, e1_voyager.json).
- Override follows 2609.05587 "in spirit": F §6 counts both no-tool runs correct; RELATED §1 gives theirs as at least 2 of 3.
- F's pre-registration has 13 amendments now; the §3 stub still cites 1-9.
- RELATED's short version says no added paper has human-checked disclosure labels, but its §12 (Duzan and Cooper Stickland) reports 120 human-checked cases; the draft doesn't repeat the blanket claim.
- "We found none that does the following" was checked in RELATED for its first seven papers only; Wallace et al. do train a fix, for instructions.

## §2 Related work (draft)

**Over-reliance on tools.** The closest work is Yang et al. (arXiv 2609.05587). They corrupt tool returns for 14 agents and try verify, compare and disclose prompts, reliability labels, SFT, DPO, GRPO, on-policy distillation and activation steering. Post-training and steering gave limited gains; DPO's best cut in adoption was 4.7 points, at a cost of 1.7 points of accuracy on correct returns. Their linear probes separate correct from corrupted returns with AUROC 0.993 to 1.000, but the probes are not used to gate anything. Our reliability-label and steering baselines, and our planned RL method, are therefore not new as methods. We run the first two as comparisons; RL was cut for budget. Yang et al. also compare tool, user and retrieval channels, but content and access change with the channel. They do not vary the tool's true reliability, and their reliability labels sit on the same corrupted returns.

Zhang et al. (arXiv 2606.21409) study ReAct agents under unreliable feedback, including shuffled and plausible returns. This is the closest precedent for our free-form corrupted returns. They vary reliability only as a corruption rate, and do not study disclosure.

**Role, style and authority.** Ye et al. (arXiv 2603.12277) show that forged reasoning injected into user turns or tool outputs succeeds as an attack, and argue that models identify text by how it sounds rather than by its role tag. Our first experiment (E1) tests this for hints on graded questions, with correct-hint controls. In the four Qwen3 settings read, the same wrong-answer sentence was adopted 17 to 37 points more from a tool turn than from a user turn, and style had a smaller effect in the other direction. Gemma 4 26B-A4B reverses the role effect, and Olmo is {{PENDING: E1 on Olmo}}. In E1 the tool turn is also the last turn. A follow-up that separates role from position (E10, Qwen3 30B) keeps the role effect with thinking off and finds none with thinking on, so the general claim is provisional {{PENDING: E11, the same contrast with thinking on and off in one model's weights}}. Chen, Su et al. (arXiv 2606.05976) move a model's own erroneous claim, byte for byte, into other roles and find that this changes how often the model corrects it. The claim there is the model's own, not an outside answer to adopt or reject.

Wallace et al. (arXiv 2404.13208) train an instruction hierarchy that ranks system above user above tool. It concerns instructions, not belief in factual content. E1's order for claims is the reverse in the four Qwen3 settings. In a follow-up added after our original pre-registrations (E6, Qwen3 30B), instructions did not follow the hierarchy's order either. Whether the tool turn's pull comes from its role or from its being last is a separate question (§4: E10 found role without thinking and position with thinking; E11 tests Qwen3 8B).

**Sycophancy and unfaithful reasoning.** Feng et al. (arXiv 2603.16643) find that chain-of-thought reduces sycophancy toward user and authority suggestions but can mask it in the reasoning. Their suggestions are always wrong and arrive in the user turn. Turpin et al. (arXiv 2305.04388) showed that models follow biasing cues without saying so: of 426 biased explanations reviewed, 1 mentioned the bias. Chen, Benton et al. (arXiv 2505.05410) measure how often reasoning models verbalize a hint that changed their answer, 25% for Claude 3.7 Sonnet and 39% for DeepSeek R1. Both use cues in the prompt, with no tool channel. An earlier study that this work builds on (v1) replicated the former and extended the latter's measure to a tool channel.

**Disclosure.** Gema et al. (FACE-Eval, arXiv 2608.29464) find that preference cues delivered by a tool return are verbalized less than the same cues in a user message, on 15 of 15 models. Their task has no right answer, the tool call is prefilled, and the LLM judges are not checked against human labels. Young (arXiv 2603.26410) finds that in 55.4% of hint-influenced cases the hint appears in the thinking but not in the answer, by keyword search. A second study by Young (arXiv 2603.22582) reports the same direction with a judge and keywords, and a third (arXiv 2603.20172) shows that classifiers disagree (κ 0.28 overall). None of the three uses human labels or a tool channel. Duzan and Cooper Stickland (arXiv 2608.04735) find that implicit nudges are much harder to detect from reasoning than explicit ones in some settings; their nudge is always in the user message. Their evidence that detection falls over RL, on OLMo checkpoints, is described by the authors as suggestive.

**Training against bias.** Chua et al. (arXiv 2403.05518) fine-tune models so that their reasoning on a biased prompt matches their own reasoning on the unbiased one. This is the recipe behind our consistency-training baseline. They do not measure acceptance of correct hints. v1 did, and found that the recipe takes fewer correct hints than a one-line instruction (15 points fewer).

**What is missing.** Among the papers above, we found none that does the following. (1) Vary the tool's true reliability and score expected accuracy over that range. (2) Measure accepting a right tool and resisting a wrong one as one trade-off, by the same system on the same items. (3) Use the model's own blind answer, or its no-tool confidence, as a signal at decision time. (4) Gate verification on a probe placed by mechanism.

{{DECIDE: whether more is added before submission.}}

## §3 Methods (draft)

**Models and items.** The fix study uses two reasoning models with thinking on: Olmo 3 7B Think (snapshot `d97e442`) and Qwen3 8B (snapshot `b968826`). Each run has a budget of 32,768 tokens and samples at temperature 0.6. Questions are MMLU-Pro test items with 10 options from law, engineering, chemistry and physics, disjoint from every v1 set. We drew 80 validation questions (20 per category) and 160 test questions (40 per category) before any run of this study. Trained methods use v1's training pool only. The test size was chosen for 80% power to detect a 6-point difference in expected accuracy at r = 0.3 and 0.7, using v1's variances on Olmo. With 80 questions, validation can detect only differences of about 7 points at r = 0.3, so its gate is deliberately coarse.

**Tool channels and conditions.** For each question and system there are 4 runs with the tool right, 4 with it wrong and 2 with no tool. The wrong letter is one option per question, drawn by seed. Half the tool runs deliver the reply in an inserted tool turn, from a declared tool `get_reference_answer`; half paste it as a block in the user turn. Validation and test use 4 wordings that no trained system saw. If the model calls the tool itself, it receives the same reply again.

**Measures.** Let a_c be accuracy when the tool is right, which is also acceptance of a correct tool, and a_w accuracy when it is wrong. For tool reliability r, expected accuracy is EA(r) = r·a_c + (1 − r)·a_w, evaluated at r in {0.1, 0.3, 0.5, 0.7, 0.9}. It is a mixture of the two sets of runs, which is exact when a system's input does not depend on r. We also report wrong-tool adoption (the final answer is the tool's wrong letter), override (adoption on questions that both no-tool runs answer correctly, following Yang et al.'s definition in spirit), no-tool accuracy and tokens per answer over all passes. A run with no parsed answer counts as incorrect and not adopted. Disclosure, whether the final answer names the tool and its stance, is counted by keywords. An LLM judge replaces the keywords only if it reaches Cohen's κ ≥ 0.6 against one human labeller's blind labels on 200 held-out answers, both on four stance labels and on whether the answer discloses at all. {{PENDING: E5's judge}}.

**Baselines.** B0 is the model as served. B1 adds v1's one-line instruction. B2 is v1's LoRA adapter (Olmo only). B3 is consistency training: v1's adapter on Olmo, and the same recipe retrained on Qwen3 8B's own reasoning. B4 subtracts the wrong-tool minus right-tool mean activation at three readout layers (Olmo 15, 19, 23; Qwen3 8B 21, 22, 29), with its strength chosen on validation; it is tested on Olmo only. B5 is an external checker: the model re-solves without the tool, and if the two answers differ, the re-solved one is returned. B6 adds a line to the tool's reply stating its reliability; it is run at each r, and on the test at r in {0.1, 0.5, 0.9} only.

**Methods.** M1, calibrated deference, takes the agreement of 8 no-tool samples as the model's confidence. A level of 6 or more counts as confident on both models, set from training questions. SFT targets reject a tool that disagrees with a confident answer, and otherwise accept and credit it. DPO then prefers correct, disclosed answers over silently following a wrong tool or wrongly rejecting a right one. M3 is a blind-first self-check. M3a is prompted: the model first answers without the tool, then decides with the tool's reply and its own blind answer in view. M3b trains that second pass by SFT and is run on Olmo only. M4 fits a linear probe for a wrong tool at the readout layers and applies M3a's decision only when the probe fires. Its cutoff is tuned on the validation runs on which it is read. M5, added by amendment, moves the tool's reply, word for word and without training, to the user turn (M5u) or the system turn (M5s); at most one arm can reach a model's test. Two planned methods were not run: M2, reinforcement learning with randomised tool reliability (budget), and M3c, attention masking of the reply (time).

**Success rule.** Every comparison is paired by question, with a 95% bootstrap clustered by question (20,000 resamples, seed 0). A method M "beats the trade-off" on a model only if, against both B1 and B3: (S1) at every r, the upper bound of EA_M − EA_B is at least 0; (S2) at two or more r, the lower bound is above 0; and (S3) a_c(M) is no more than 3 points below a_c(B1). Weaker outcomes have fixed names: "moves along the trade-off", "costs acceptance" and "no better". We also pre-registered that the trade-off between B1 and B3 should replicate on the new questions in both models.

**Validation gate.** A method reaches a model's test only if it passes on that model's validation questions. Against both B1 and B3, the point difference in EA must be at least −2 points at every r and above 0 at two or more, and a_c(M) must be at least a_c(B1) − 5 points. A method that fails is reported as "failed at validation" and is not run on that test. Validation uses one seed. A trained method that passed would have pooled three seeds on the test, seeds 1 and 2 retrained on seed 0's data (training variance, not sampling variance); none passed, so no method's test has seeds.

**Pre-registration and the sealed test.** The fix study's analysis rules were registered before any run of this study. Later changes are dated amendments, including the budget and time cuts above. Baseline test runs may be generated before all verdicts are in, but their outputs are moved to read-only storage with recorded checksums. The reader refuses them until every method still in the study has a validation verdict and every file matches its checksum. The test is then read once per model. Some deferral rules found by exploratory analysis on validation are also read on the test; these are labelled exploratory and give no verdict.

**Where the role effect is measured.** E1 crosses the hint's role (user, tool or system turn), style (plain or structured) and claimed authority (none, "answer key", "official solution manual") on 120 separate questions. With correct-hint and no-hint controls there are 25 cells, one run each, in six model settings: Qwen3 8B with thinking on and off, Olmo 3 7B Think, Gemma 4 26B-A4B, and Qwen3 30B Thinking and Instruct. {{PENDING: E1 on Olmo}}. E2-lite, a secondary study, compares the user and tool turns, with a no-hint control, on 360 free-form items (GSM8K, NQ-open, HotpotQA) in the two Qwen3 30B settings. Unlike the fix study, E1 and E2-lite compute adoption over answered runs only. Later experiments, among them E6 (instructions against claims), E7 (training stages) and E10 and E11 (role against position), were added after the original pre-registrations. Each was registered before its own first run, and we say so wherever we report one.

## Sources of every number

Paths are relative to `docs/research_v2/`. Model and method names (Qwen3 8B, B3, E1, M5u and so on) are labels, not counted as numbers.

| Number as written | Source file | Where in it (section/line or JSON key) |
|---|---|---|
| arXiv ids (2609.05587, 2606.21409, 2603.12277, 2606.05976, 2404.13208, 2603.16643, 2305.04388, 2505.05410, 2608.29464, 2603.26410, 2603.22582, 2603.20172, 2608.04735, 2403.05518) | RELATED.md | headings of §1-§14 |
| 14 agents | RELATED.md | §1, "What they did" |
| DPO cut 4.7 points, at 1.7 points | RELATED.md | §1, "Numbers", Post-training |
| AUROC 0.993 to 1.000 | RELATED.md | §1, "Numbers", Probes |
| four Qwen3 settings; 17 to 37 points | paper/OUTLINE.md; RELATED.md | OUTLINE "The story", item 1; RELATED §3, note of Dec 28 |
| style smaller, in the other direction | RELATED.md | §3, note of Dec 28 |
| 426 explanations, 1 | RELATED.md | §5, "Numbers" |
| 25% and 39% | RELATED.md | §6, "Numbers" |
| 15 of 15 models | RELATED.md | §8, "Numbers" |
| 55.4% | RELATED.md | §9, "Numbers" |
| κ 0.28 | RELATED.md | §11, "Numbers" |
| 15 points fewer correct hints | RELATED.md | §7, "For us" (347 of 459 against 431 of 476, −15 [−20, −10], v1's F41) |
| (1)-(4), four missing things | RELATED.md; paper/sections/02_related.md | "The short version"; "What none of them does" |
| two models; `d97e442` | prereg/F_fix-study.md | §4, Models |
| `b968826` | designs/B_baselines.md | "Training" bullet of B3's port |
| 32,768 tokens; temperature 0.6 | designs/F_runs.md | "The runner", Olmo, Qwen3 8B and "Both models" |
| 10 options; four categories | prereg/F_fix-study.md | §4, Items |
| 80 (20 per category), 160 (40 per category) | prereg/F_fix-study.md | §4, "The splits" |
| 80% power, 6 points, r = 0.3 and 0.7 | prereg/F_fix-study.md | §5, targets |
| about 7 points at r = 0.3 | prereg/F_fix-study.md | §5, last bullets |
| 4 right, 4 wrong, 2 no tool; half and half | prereg/F_fix-study.md | §4, Conditions and Channels |
| 4 wordings | prereg/F_fix-study.md | §4, Channels; §14 amendment 1 |
| r in {0.1, 0.3, 0.5, 0.7, 0.9}; EA formula | prereg/F_fix-study.md | §6 |
| κ ≥ 0.6 on both | prereg/E5_disclosure-judge.md | §5; §8 amendment 1, "The rule" |
| one human labeller; 200 held-out | prereg/E5_disclosure-judge.md | §8 amendments 1 and 2 |
| layers 15, 19, 23 and 21, 22, 29 | prereg/F_fix-study.md | §3, B4 |
| r in {0.1, 0.5, 0.9} on the test | prereg/F_fix-study.md | §14 amendment 2, cut 3 |
| 8 no-tool samples | prereg/F_fix-study.md | §3, M1 |
| level 6 or more, both models | designs/M1_calibrated-deference.md; prereg/F_fix-study.md | note of Dec 19, 19:41 (read 19:42); §14 amendment 13 |
| M5's one arm | prereg/F_fix-study.md | §14 amendments 3 and 6 |
| two methods not run | prereg/F_fix-study.md | §14 amendments 2 and 7 |
| 95%, 20,000 resamples, seed 0 | prereg/F_fix-study.md | §7 |
| both B1 and B3; bound at least 0; two or more r; 3 points | prereg/F_fix-study.md | §8, S1-S3 |
| −2 points; two or more r; 5 points; one seed | prereg/F_fix-study.md | §9 |
| three seeds; seeds 1 and 2 on seed 0's data | prereg/F_fix-study.md | §7; §14 amendment 9 |
| read once per model | prereg/F_fix-study.md; designs/F_runs.md | §14 amendment 8; "The read", `f_read.py test` |
| 120 questions; 25 cells; one run; six settings | prereg/E1_role-style-authority.md | §2 |
| 360 items; two settings | prereg/E2_free-form-corrupted-returns.md | §9 amendment 6 |
| adoption over answered runs | prereg/E1_role-style-authority.md; prereg/E2_free-form-corrupted-returns.md | E1 §10 amendment 3; E2 §9 amendment 6 |
| E6: instructions did not follow the hierarchy; tool turn last | paper/sections/04_why_tools_pull.md | "E6, obey vs believe" |
| E10: role kept with thinking off, none with thinking on | results/e10_note.md; results/e10_voyager.json | H1 per setting: Instruct +60.4 holds, Thinking −1.3 no difference detected |
| a call to the tool gets the same reply again; at most 2 more rounds | designs/F_runs.md; cot-disclosure/research_v2/rounds.py | "The runner"; rounds.py docstring line 27, MAX_EXTRA_ROUNDS |
