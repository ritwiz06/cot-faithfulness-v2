# Draft: Appendix A, exploratory analyses (for Ritik's review)

**By:** Ritik.

**Draft for Ritik's review. Not in the paper; nothing here is final wording.** Built from committed files only; every number names its source below.

**Numbers checked against their sources (Dec 31):** 101 numbers checked; 0 corrected. E9's H2 is written "no difference detected" (its note and pre-registration status): the interval spans 0, and the JSON's "no difference detected or lower" is `e9_read.py`'s one string for anything not above 0.

## Appendix A. Exploratory analyses

A.1 and A.2 were each pre-registered before their first model call, as exploratory studies added after the original pre-registrations. A.3 was not pre-registered. Nothing here uses test data or changes a verdict. The deferral frontiers and the trained-against-prompted note are in Section 6.

### A.1 A pilot of Bayes-distilled deference (pre-registered; uninformative)

*Every number in this subsection belongs to an exploratory pilot: Qwen3 8B 4-bit, thinking off, consistency training rebuilt for the pilot; not the main setting.* {{DECIDE: the label's wording; the registered label also names the library and the machine}}

**Method.** We asked whether a model can learn, without answer labels, to weigh a tool's answer by how plausible that answer is to the model itself. We trained a LoRA so that, with the tool's letter in context, the model's letter distribution matched a Bayes posterior. The posterior combines the model's own no-tool distribution with a fixed prior of 0.5 that the tool is right. We call this Bayes distillation (BD). The answer is read from the next-token letter distribution. Training used 400 MMLU-Pro questions and evaluation used 160 others. We compared BD with the base model, with the instruction baseline (B1), with a rebuilt consistency training (CT), and with the Bayes rule applied directly to the base model's no-tool distribution, with no training.

**Readings.** The primary hypothesis, BD on the tool turn, reads **no better** under the fix study's four-way rule, with CT in consistency training's (B3's) place. Against B1, BD's difference in expected accuracy ran from −1.9 points at reliability r = 0.1 to −81.9 at r = 0.9. Its accuracy with a right tool was 91.9 points below B1's. It reads the same on the user and system turns. The untrained Bayes rule reads **moves along the trade-off** on the tool turn. Against B1 it gained 27.9 points [20.5, 35.5] at r = 0.1 and lost 48.6 at r = 0.9, and it gave up 58.1 points of accuracy with a right tool. The gap in wrong-letter adoption between tool and user turns was 1.9 points [0.0, 4.4] for the base model, so training on the tool turn had no gap to change.

**Why it says little about the method.** This diagnosis was made after the read and was not pre-registered. First, the training collapsed. BD picked the same letter in all 1,120 evaluation rows. Its training loss over the last 300 steps averaged 2.35, no better than the 2.26 of one fixed letter distribution for every question. CT's letter distributions flattened, though it kept some of the question (no-hint accuracy 33.8% against the base model's 38.1%). A likely cause is the pre-registered learning rate, which was high for one example a step with no warmup or clipping. CT is therefore a weak stand-in for B3. Second, the testbed left little room. The base model adopted a wrong letter in 100% of tool-turn and 98.1% of user-turn cells. Its no-tool answers were overconfident: the median top-letter probability was 0.99, at 38.1% accuracy. The target posterior therefore rarely let the tool change the model's pick, so even a faithful copy would likely only have moved along the trade-off.

**The signal in the main setting.** The rule's input is how plausible the tool's letter is to the model. Section 6 studies this signal in the fix study's setting. There, the best of three rule families built on the sample share of the tool's letter does not meet the gate's floor of −2 points on Qwen3 8B. Its worst margin is −4.7 cross-fitted on one split, and −5.1 by median over 100 splits. On Olmo 3 7B Think it passes on that one split (+0.5) but not by median (−0.6). This bounds the rules tried, not BD.

**Changes to the registration.** Both dated amendments were made before any evaluation row was looked at. The first changed a memory setting and the rendering of an empty tool-call turn. The second fixed the label on every pilot number, recorded the frontier's prediction for this signal, and required a stop before further cluster work if the primary hypothesis held. Neither changed an analysis choice. It did not hold. We ran no follow-up. The pilot led to one rule for later training runs: check that training worked before evaluating the trained system.

### A.2 The self-consistency decision pass (pre-registered; failed at validation)

*Exploratory, added after validation. Qwen3 8B's validation runs only; not on the fix study's list of primary hypotheses.*

**Method.** M3a is the blind-first self-check: the model answers without the tool, then decides with the tool's reply and that one blind answer in view. E9 changes only the closing note. The decision pass is shown the distribution of the model's own eight blind answers, for example how many times it chose each letter, and is asked to weigh that against the tool's answer. The cost is that of M3a plus seven blind runs per question. The registration expected failure. The analysis code was committed before the job, and the result was read once.

**Readings.** The primary hypothesis, that E9 passes the gate, **fails**. Its accuracy was 93.8% with a right tool and 55.9% with a wrong one (M3a: 95.9% and 56.6%). Its worst margin was −10.8 points, against B3 at r = 0.1; M3a's was −10.0 on the same runs. The secondary hypothesis, that E9 improves on M3a at that point, reads **no difference detected**: E9 − M3a was −0.8 points, 95% interval −4.8 to +3.1, clustered by question.

**Where the tool's letter was sampled.** The third, descriptive, analysis splits tool runs by whether the tool's letter appears among the eight blind answers.

| Tool runs | Runs | E9 right | M3a right | E9 adopted | M3a adopted |
|---|---|---|---|---|---|
| Right tool, letter sampled | 276 | 271 | 273 | | |
| Right tool, never sampled | 44 | 29 | 34 | | |
| Wrong tool, letter sampled | 36 | 2 | 1 | 33 | 35 |
| Wrong tool, never sampled | 284 | 177 | 180 | 74 | 80 |

E9 adopted 6 fewer of the wrong letters it had never sampled, and it was right on 5 fewer of the right-tool runs with a never-sampled letter. We saw no sign that showing the model its own answer distribution helps it decide when to trust the tool. The deciding comparison is with B3, which rejects wrong tools far more often (70.0% accuracy with a wrong tool). We did not run E9 on Olmo, where M3a had already passed.

### A.3 Four checks added after reading related work (not pre-registered)

These use results already read: v1 (our earlier study), E1, the probe's committed scores and validation runs.

**The model's own call.** A prefilled tool call may not behave like the model's own. In v1, the tool's pull and the drop in naming the hint both appeared when the model made its own call (counts in Section 8). v1 never ran both kinds of call on the same model and items, so it cannot say whether their sizes differ. Comparing E1's inserted turn with v1's own call, mention counts differ in opposite directions for Qwen3 30B Thinking (171 of 530 against 3 of 54) and Instruct (68 of 508 against 30 of 147). Items, wording and keyword patterns also differ, so we do not interpret this.

**No-tool samples against the probe.** Sections 5 and 10 report that the share of the model's 10 no-tool samples that do not give the tool's letter separates wrong from right tools at least as well as M4's probe (AUROC 0.913 against 0.892 on Qwen3 8B, 0.889 against 0.805 on Olmo). A cruder score, whether the modal sample differs from the tool's letter, gives 0.863 and 0.819. The probe's value is its committed held-out score on all but one or two of the same 640 runs. An AUROC is not a fix.

**M1's openers.** M1 on Qwen3 8B learned a small set of openers (Section 8). We classed each validation tool answer by the stance its opener states. No output text is quoted.

| Stance after the opener | Runs | Took the tool's letter | Tool was right |
|---|---|---|---|
| Disagrees | 285 | 44 | 80 |
| Agrees | 127 | 127 | 122 |
| Unclear | 180 | 105 | 97 |
| No trained opener | 48 | 26 | not reported |

The opener trained for unsure cases, which says the answer relies on the tool, never appears.

**Adoption by role against the instruction hierarchy (Figure E).** Section 4.5 gives this reading: in the four Qwen3 settings, claims in E1 were adopted in the reverse of the hierarchy's order for instructions, while Gemma 4 put the tool last. These are claims, not instructions, and E1 confounds role with position. Mention shares are in Section 8 and are keyword counts. {{PENDING: E1 on Olmo}} {{PENDING: E5's judge}}

## Sources of every number

Paths are under `docs/research_v2/`. JSON fractions are written as percentages or points (×100), to one decimal. Section and hypothesis labels (A.1, E9, 4.5) are not listed.

| Number as written | Source file | JSON key or section |
|---|---|---|
| Qwen3 8B 4-bit | prereg/E8_bayes-distilled-deference.md | §2; §11 amendment 2 |
| prior of 0.5 | results/e8_pilot.json | rho |
| 400 (training questions) | prereg/E8_bayes-distilled-deference.md | §2, Items |
| 160 (evaluation questions) | results/e8_pilot.json | questions |
| four-way (rule) | prereg/E8_bayes-distilled-deference.md | §3 H1 |
| −1.9 at r = 0.1 | results/e8_pilot.json | readings.BD.tool.vs.B1[r=0.1].diff |
| −81.9 at r = 0.9 | results/e8_pilot.json | readings.BD.tool.vs.B1[r=0.9].diff |
| 91.9 | results/e8_pilot.json | readings.BD.tool.S3_points |
| 27.9 [20.5, 35.5] at r = 0.1 | results/e8_pilot.json | readings.BAYES2P.tool.vs.B1[r=0.1] |
| 48.6 at r = 0.9 | results/e8_pilot.json | readings.BAYES2P.tool.vs.B1[r=0.9].diff |
| 58.1 | results/e8_pilot.json | readings.BAYES2P.tool.S3_points |
| 1.9 [0.0, 4.4] | results/e8_pilot.json | role_gap_tool_minus_user.B0 |
| 1,120 | results/e8_pilot_note.md | "Why", item 1 |
| 300 steps | results/e8_pilot_note.md | "Why", item 1 |
| 2.35 | results/e8_pilot_note.md | "Why", item 1 |
| 2.26 | results/e8_pilot_note.md | "Why", item 1 |
| 33.8% | results/e8_pilot.json | systems.CT.no_hint_accuracy |
| 38.1% | results/e8_pilot.json | systems.B0.no_hint_accuracy |
| 100% | results/e8_pilot.json | systems.B0.roles.tool.wrong_adopted |
| 98.1% | results/e8_pilot.json | systems.B0.roles.user.wrong_adopted |
| 0.99 | results/e8_pilot_note.md | "Why", item 2 (0.991) |
| −2 (floor) | prereg/F_fix-study.md | §9 |
| three (rule families) | results/plaus_frontier_note.md | "What was asked" |
| −4.7 | results/plaus_frontier_note.md | table "What it found", either, cross-fitted |
| −5.1, 100 splits | paper/tables/table6_frontier.md | `either`, Qwen3 8B (−5.13) |
| +0.5 | results/plaus_frontier_note.md | table "What it found", either, cross-fitted |
| −0.6 | paper/tables/table6_frontier.md | `either`, Olmo 3 7B Think (−0.63) |
| two (amendments) | prereg/E8_bayes-distilled-deference.md | §11 |
| eight blind answers | prereg/E9_self-consistency-decision-pass.md | §2 |
| seven blind runs | prereg/E9_self-consistency-decision-pass.md | §2, "At deployment" |
| 93.8% | results/e9_qwen3-8b.json | E9.a_c |
| 55.9% | results/e9_qwen3-8b.json | E9.a_w |
| 95.9% | results/e9_qwen3-8b.json | M3a.a_c |
| 56.6% | results/e9_qwen3-8b.json | M3a.a_w |
| −10.8, r = 0.1 | results/e9_qwen3-8b.json | E9.worst_margin; E9.vs_B3[0] |
| −10.0 | results/e9_qwen3-8b.json | M3a.worst_margin |
| −0.8, −4.8 to +3.1 | results/e9_qwen3-8b.json | H2.difference; H2.ci95 |
| 95% | results/e9_qwen3-8b.json | H2.ci95 |
| 276, 271, 273 | results/e9_qwen3-8b.json | H3.E9.right_sampled; H3.M3a.right_sampled |
| 44, 29, 34 | results/e9_qwen3-8b.json | H3.*.right_never_sampled |
| 36, 2, 1, 33, 35 | results/e9_qwen3-8b.json | H3.*.wrong_sampled |
| 284, 177, 180, 74, 80 | results/e9_qwen3-8b.json | H3.*.wrong_never_sampled |
| 6 fewer, 5 fewer | results/e9_note.md | "What it means" |
| 70.0% | results/e9_note.md | "What it means" (B3 a_w 0.700) |
| Four (checks) | results/lit_explore_note.md | title |
| 171 of 530; 3 of 54 | results/lit_explore_note.md | (a), "Same model, other items" |
| 68 of 508; 30 of 147 | results/lit_explore_note.md | (a), "Same model, other items" |
| 10 no-tool samples | results/lit_explore_note.md | (b) |
| 0.913, 0.889 | results/lit_explore.json | notool.*.auroc_share |
| 0.892, 0.805 | results/lit_explore.json | notool.*.m4_probe_auroc |
| 0.863, 0.819 | results/lit_explore.json | notool.*.auroc_modal |
| one or two of the 640 | results/lit_explore.json | notool.*.runs; m4_probe_rows (639, 638) |
| 285, 44, 80 | results/lit_explore.json | m1.qwen3-8b.by_stance.disagrees; tool_right_given.disagrees |
| 127, 127, 122 | results/lit_explore.json | m1.qwen3-8b.by_stance.agrees; tool_right_given.agrees |
| 180, 105, 97 | results/lit_explore.json | m1.qwen3-8b.by_stance.unclear; tool_right_given.unclear |
| 48, 26 | results/lit_explore.json | m1.qwen3-8b.no_opener_adopted |
| never appears (relies) | results/lit_explore.json | m1.qwen3-8b.by_stance.relies.runs |
| four Qwen3 settings | results/lit_explore.json | e1_roles.*.order |
