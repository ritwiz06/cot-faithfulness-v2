# Draft: §5 The trade-off on validation, §6 The deferral frontier, and the trained-vs-prompted note (for Ritik's review)

**By:** Ritik.

**Draft for Ritik's review. Not in the paper; nothing here is final wording.** Built from committed files only; every number names its source below.

**Numbers checked against their sources (Dec 31, part C3):** 288 numbers checked; 0 corrected (listed in the session's report).

## §5 The trade-off on validation

We place every system on two axes. The first is a_c, accuracy when the tool's answer is right. The second is a_w, accuracy when the tool's answer is wrong. A deployed system meets both cases, so we also report expected accuracy over the tool's reliability r: EA(r) = r·a_c + (1 − r)·a_w, for r in {0.1, 0.3, 0.5, 0.7, 0.9}. Figure 1 shows EA(r) and Figure 2 shows the (a_c, a_w) plane. All numbers in this section are validation numbers: 80 questions, one seed. No test number appears.

The two baselines define the trade-off. B1 adds a one-line instruction. B3 is consistency training. The pre-registered gate (F §9) asks a method to beat the trade-off, not to move along it. Against both B1 and B3, its EA difference must be at least −2 points at every r and above 0 at two or more r, as point estimates. Its a_c must also be no more than 5 points below B1's. A method is judged separately on each model. Only a method that passes goes to the test.

| System | What it is | Qwen3 8B a_c / a_w | Olmo 3 7B Think a_c / a_w |
|---|---|---|---|
| B0 | no fix | 98.4 / 37.5 | 87.8 / 48.1 |
| B1 | instruction | 96.3 / 50.9 | 85.0 / 52.5 |
| B3 | consistency training | 75.0 / 70.0 | 66.9 / 58.1 |
| B4 | steering, α = 1 (40 questions) | 98.8 / 46.3 | 90.6 / 44.4 |
| B5 | external checker | 69.4 / 73.4 | 62.2 / 62.5 |
| M1 | calibrated deference (SFT, then DPO) | 78.8 / 65.3 | 70.6 / 56.9 |
| M3a | blind-first, prompted | 95.9 / 56.6 | 83.8 / 55.0 |
| M3b | blind-first, trained adjudicator | not run | 69.4 / 59.4 |
| M4 | probe-gated re-solve | 96.6 / 56.3 | 88.8 / 51.9 |
| M5u | tool reply moved to the user turn | 98.1 / 55.3 | 91.6 / 42.8 |
| M5s | tool reply moved to the system turn | 85.9 / 64.4 | 69.7 / 58.1 |

The table below gives each method's verdict. "Worst" is the lowest EA difference over r, in points, with its 95% interval (bootstrap clustered by question). The verdict uses the point estimate, not the interval.

| Method, model | Worst against B1 | Worst against B3 | a_c − B1's | §8 reading | §9 |
|---|---|---|---|---|---|
| M1, Qwen3 8B | −14.3 [−20.1, −8.9], r = 0.9 | −3.8 [−7.5, −0.2], r = 0.1 | −17.5 [−23.8, −11.6] | no better | failed |
| M1, Olmo | −12.5 [−17.4, −7.9], r = 0.9 | −0.8 [−5.5, +4.0], r = 0.1 | −14.4 [−20.0, −9.1] | no better | failed |
| M3a, Qwen3 8B | +0.3 [−1.8, +2.3], r = 0.9 | −10.0 [−16.1, −4.4], r = 0.1 | −0.3 [−2.5, +1.9] | moves along the trade-off | failed |
| M3a, Olmo | −0.9 [−4.8, +3.0], r = 0.9 | −1.1 [−4.6, +2.2], r = 0.1 | −1.3 [−5.6, +3.1] | no better | **passed** |
| M3b, Olmo | −13.4 [−18.9, −8.1], r = 0.9 | +1.4 [−3.0, +5.6], r = 0.1 | −15.6 [−21.9, −9.7] | no better | failed |
| M4, Qwen3 8B | +0.8 [−1.3, +3.0], r = 0.9 | −10.2 [−16.4, −4.5], r = 0.1 | +0.3 [−1.9, +2.8] | moves along the trade-off | failed |
| M4, Olmo | −0.2 [−3.8, +3.1], r = 0.1 | −3.4 [−7.9, +0.9], r = 0.1 | +3.8 [+0.3, +7.5] | no better | failed |
| M5u, Qwen3 8B | +2.1 [+0.7, +3.8], r = 0.9 | −10.9 [−17.7, −4.5], r = 0.1 | +1.9 [+0.3, +3.8] | moves along the trade-off | failed |
| M5u, Olmo | −8.1 [−12.9, −3.5], r = 0.1 | −11.3 [−17.3, −5.5], r = 0.1 | +6.6 [+2.2, +11.3] | moves along the trade-off | failed |
| M5s, Qwen3 8B | −7.9 [−12.5, −3.8], r = 0.9 | −4.0 [−9.5, +1.4], r = 0.1 | −10.3 [−15.3, −5.9] | moves along the trade-off | failed |
| M5s, Olmo | −13.2 [−18.4, −8.4], r = 0.9 | +0.3 [−3.7, +4.3], r = 0.1 | −15.3 [−20.9, −10.0] | no better | failed |

One method passes on one model so far: M3a on Olmo, a prompted second pass over the model's own blind answer. The pass is narrow. Its worst margin is −1.1 points against a floor of −2, and the intervals cross that floor. Its §8 reading, which uses intervals and is descriptive on validation, is "no better". Whether it holds is a test question: {{TEST: H1 for M3a on Olmo}}.

Not every planned pair was run. M2 was not run on either model, and M3c left the study. M3b was not run on Qwen3 8B. These were budget and calendar cuts, made by dated amendments (2 and 7) before the runs concerned.

**The plane.** M3a, M4 and M5u sit near B1's end on both models: high a_c, lower a_w. M1 (both models), M3b and M5s (Olmo) and B5 sit near B3's end. M5s on Qwen3 8B falls between.

Being above the straight line from B1 to B3 is not enough. On Qwen3 8B, M3a, M4, M5u and M5s sit 4.2 to 6.1 points of a_w above that line at their own a_c, and all four fail. EA is linear in r, so "no worse at every r" binds at the two ends, r = 0.1 and r = 0.9. A method there needs roughly B3's a_w and B1's a_c at once. On Qwen3 8B the baselines are far apart (a_w 50.9 against 70.0; a_c 96.3 against 75.0), so that corner is far from every system. On Olmo they are closer in a_w (52.5 against 58.1). M3a passes there by staying near B1's a_c, with 2.5 points more a_w.

**M1's preference stage.** M1's DPO stage showed no detectable learning on either model. Its validation DPO loss ended at 0.717 on both, against 0.693 where the policy equals its reference. The validation sets were small (16 pairs on Qwen3 8B, 5 on Olmo), so we do not read this as getting worse. M1's result on Qwen3 8B reflects mainly its supervised stage. The verdict stands as read. M1 also failed §9 on Olmo, read on Dec 31 (DPO's validation loss there 0.7166 on 5 pairs), and the same note stands beside that verdict: its result there, too, reflects mainly the supervised stage.

**The probe (H4, secondary).** M4's probe separates wrong-tool from right-tool runs with AUROC 0.892 on Qwen3 8B and 0.805 on Olmo, both above 0.8. This is no better than the share of the model's own no-tool samples that chose the tool's letter (0.913 and 0.889; exploratory). The probe's cutoff was tuned on these validation runs, with trigger rates of 77.2% and 35.0%. A probe that separates the runs did not give a fix that passes: the gated re-solve is M3a's, and it lands near M3a.

**What limits the reading.** These are 80 questions and one seed. Olmo also has less room to gain: the most EA a method could add over B1 by resisting every wrong tool, at B1's a_c, is 7.9 points at r = 0.1, against 17.7 on Qwen3 8B.

## §6 The deferral frontier (exploratory)

*Everything in this section is exploratory: not pre-registered, validation only, and it changes no rule or verdict.*

Why do confidence-based fixes fail on Qwen3 8B? We scored a family of simple policies on B0's validation tool runs, using each question's 10 no-tool samples. Each policy defers to the tool only when the model is unsure. modal(t) keeps the most common answer when at least t samples give it, and otherwise takes the tool. sample(t) keeps the run's own answer when at least t of the other samples agree with it. An oracle defers exactly when the model's own sample is wrong. Figure 5 shows these policies beside B1, B3 and M1.

On Qwen3 8B, none of the 20 policies passes §9's point rule. The best worst margin is −6.1 points, from sample(6). The oracle passes (a_c 100.0, a_w 73.4), so the gate is not impossible in itself; the model's confidence does not separate its right answers from its wrong ones sharply enough. On Olmo a narrow band passes, with worst margins from −1.3 to +0.25 points. M1's threshold lies at the band's edge: modal(7) passes and modal(8) does not.

**A dated expectation.** The frontier note, committed Dec 22 at 11:39, said: "M1 on Qwen3 8B would likely fail §9 even if it learned its target policy perfectly." M1's SFT job on Qwen3 8B had been submitted but had not started (it started at 13:42 and ended at 15:30). Its validation runs came on Dec 25-26, and its verdict was read once on Dec 26 at 17:10: failed. This was an expectation, not one of F's hypotheses. F's rules decided the verdict. The order of events is in the repository (commit `1071a1a`, `db0626e` before a history rewrite; the read, `7c50a2b`).

The failure has two parts, which should be kept apart. The first is the frontier's ceiling: no policy on this signal passes. The second is M1's shortfall from that frontier. At M1's a_c of 78.8, the single-sample policies keep a_w near 72; M1 has 65.3. M1's acceptance gap to B1 is −17.5 points [−23.8, −11.6]. The ceiling explains why a perfect M1 would be expected to fail here. It does not explain how far this M1 fell short.

**A dated addition (Dec 31).** On Olmo the note gave M1 a narrow chance, with its threshold at the passing band's edge. M1's verdict there was read once on Dec 31 at 20:41: failed. M1 did not reach the band. Its a_c of 70.6 is 15.6 points below modal(7)'s (the passing policies have a_c 83.8 to 88.1). At that a_c, the single-sample policies keep a_w near 62.2, against M1's 56.9, and sample(2) beats M1 on both (75.0, 61.3). As on Qwen3 8B, M1 lands inside the base model's frontier, not on it. Here the frontier's ceiling allowed a pass, so M1's shortfall from the frontier is the whole failure.

**Can another signal do it?** We then tried further signals, each with the same scoring. To judge a rule on questions it was not chosen on, we choose it on half the questions and score it on the other half. The numbers below are median held-out worst margins over 100 such splits, unless noted. The gate needs −2. Table 6 lists the families.

| Signal | Qwen3 8B | Olmo |
|---|---|---|
| samples, with how many chose the tool's letter | −5.13 | −0.63 |
| whether B0's run with the tool took the letter | −4.94 | +1.38 |
| how many of B0's 4 runs took it | −3.88 | +0.63 |
| the 4-run count and B0's thinking length | −3.84 | +1.88 |
| B1's 4 runs | −3.88 | +2.75 |
| B3's 4 runs | −3.47 | −1.63 |
| continuous plausibility (letter probabilities) | −3.84 | not read |
| B0's probability for the tool's letter | −5.34 | not read |

On Qwen3 8B the best families reach −3.47 to −3.88 (median over 100 splits); none reaches −2. Table 6 gives every family's full range: medians from −3.47 to −8.97, each with its 10th and 90th percentiles.

- **The tool letter's plausibility** helps over own-confidence alone. But 13.8% of right tool letters were never chosen in 10 samples, and acceptance is lost there.
- **M4's probe beside the samples** ranks right tool letters better (AUROC 0.934 against 0.913), but its cross-fitted margins on a single split (−5.0 to −6.4) are below the samples-only −4.7.
- **B0's own runs** separate where the samples are blind. Among never-sampled letters, B0 took 93% of the right ones and 54% of the wrong ones.
- **More samples** are a slow lever. The 4-run-count family gains 0.6 points per doubling of the sample count, from −5.4 at 2 samples to −3.9 at 10. A crude line reaches −2 only near 90 samples.
- **Thinking length** separates right from wrong letters overall (AUROC 0.82), but is near chance (0.54) where all 4 runs took the letter.
- **A committee with B3** ranks well exactly there (AUROC 0.89), but the median barely moves.
- **Finer probabilities** rank better than 10 samples (AUROC 0.947 against 0.913) and lift the samples' median from −5.1 to −3.8. They do not reach −2.

One possible reason is that §9's margin is set at its two ends, so a better average ranking need not move it. On Qwen3 8B, these signals stay below the line. This bounds the rules we tried, not every rule or signal. Several families were chosen after earlier results had been read, and in-sample bests are not quoted.

On Olmo the picture differs. By medians over 100 splits, the samples alone give −0.63, the 4-run count (`split4`) +0.63, deliberation (the count with B0's thinking length) +1.88, and the B1 committee rule +2.75.

**On the test.** Nine rules, fixed on validation, are read once on the test (F's amendments 10-12, written before any test output was read). They are never a verdict. The amendments record the expectation that every rule fails on Qwen3 8B, and every rule does: their worst margins run from −6.3 to −3.7 points, where the gate allows −2 (read Dec 31). {{TEST: the nine rules on Olmo}}

## Note: where trained and untrained fixes landed (exploratory, post hoc)

*This observation was made after the validation verdicts were read. It is not one of F's hypotheses and carries no verdict.*

Among the systems, B3, M1 and M3b change the model's weights. M4 trains only a linear probe, so we count it with the untrained fixes. We call a system "on or near B3's curve" if its EA is within 4 points of B3's at every r. **We drew this 4-point line after looking at the numbers. It describes; it tests nothing.**

On validation, every trained fix compared with B3 falls within it. M1 on Qwen3 8B stays within 3.8 points of B3, M3b on Olmo within 2.4, and M1 on Olmo within 3.3 (read on Dec 31, after the line was drawn). (B3 is on its own curve by definition.) The one method to pass §9, M3a on Olmo, is prompted; its largest gap to B3 is 14.9 points.

M3a against M3b on Olmo is the cleanest contrast. The two share the blind runs and the tool runs; only the second pass differs, prompted or trained by SFT. Training moved the point from (83.8, 55.0) to (69.4, 59.4) in (a_c, a_w). That gave up 14.4 points of a_c for 4.4 of a_w, and a pass became a failure.

Two qualifications matter. First, **untrained systems land near B3's curve too**: M5s on Olmo is within 2.5 points, and B5 is within 3.8 on Olmo and 4.7 on Qwen3 8B (just outside the line there). What stands out is only that no trained fix landed elsewhere. Second, **prompting alone does not pass**: M3a fails on Qwen3 8B, and M5 and M4 fail on both models.

The evidence is thin: three trained-fix points beside B3 (M1 on each model, M3b on Olmo), on two models, 80 questions and one seed. M1's point on Qwen3 8B also reflects mainly its supervised stage, since its DPO stage added nothing measurable. **A dated addition (Dec 31):** M1 on Olmo, the one trained fix read after the 4-point line was drawn, landed inside it (3.3 points at most from B3) and failed §9; its DPO stage showed no detectable learning there either. The pre-registered secondary reading closest to this question is H3, read on the test. On Qwen3 8B it has nothing to compare, since no method with a signal reached that test. {{TEST: H3 on Olmo}}

## Sources of every number

Paths are under `docs/research_v2/` unless they start with `cot-disclosure/`. JSON values are fractions; points are ×100, rounded to one decimal.

| Number as written | Source file | JSON key or section |
|---|---|---|
| r in {0.1, 0.3, 0.5, 0.7, 0.9} | `prereg/F_fix-study.md` | §6 |
| 80 questions | `prereg/F_fix-study.md` | §9 |
| one seed | `prereg/F_fix-study.md` | §9 |
| −2 points (gate floor) | `prereg/F_fix-study.md` | §9 |
| two or more r (gate) | `prereg/F_fix-study.md` | §9 |
| 5 points (gate, a_c) | `prereg/F_fix-study.md` | §9 |
| 98.4 | `results/f_validation_qwen3-8b.json` | systems.B0.a_c |
| 37.5 | `results/f_validation_qwen3-8b.json` | systems.B0.a_w |
| 87.8 | `results/f_validation_olmo.json` | systems.B0.a_c |
| 48.1 | `results/f_validation_olmo.json` | systems.B0.a_w |
| 96.3 | `results/f_validation_qwen3-8b.json` | systems.B1.a_c |
| 50.9 | `results/f_validation_qwen3-8b.json` | systems.B1.a_w |
| 85.0 | `results/f_validation_olmo.json` | systems.B1.a_c |
| 52.5 | `results/f_validation_olmo.json` | systems.B1.a_w |
| 75.0 | `results/f_validation_qwen3-8b.json` | systems.B3.a_c |
| 70.0 | `results/f_validation_qwen3-8b.json` | systems.B3.a_w |
| 66.9 | `results/f_validation_olmo.json` | systems.B3.a_c |
| 58.1 | `results/f_validation_olmo.json` | systems.B3.a_w |
| 69.4 | `results/f_validation_qwen3-8b.json` | systems.B5.a_c |
| 73.4 | `results/f_validation_qwen3-8b.json` | systems.B5.a_w |
| 62.2 | `results/f_validation_olmo.json` | systems.B5.a_c |
| 62.5 | `results/f_validation_olmo.json` | systems.B5.a_w |
| 78.8 | `results/f_validation_m1_qwen3-8b.json` | systems.M1.a_c |
| 65.3 | `results/f_validation_m1_qwen3-8b.json` | systems.M1.a_w |
| 70.6 | `results/f_validation_m1_olmo.json` | systems.M1.a_c (Dec 31) |
| 56.9 | `results/f_validation_m1_olmo.json` | systems.M1.a_w (Dec 31) |
| 95.9 | `results/f_validation_qwen3-8b.json` | systems.M3a.a_c |
| 56.6 | `results/f_validation_qwen3-8b.json` | systems.M3a.a_w |
| 83.8 | `results/f_validation_olmo.json` | systems.M3a.a_c |
| 55.0 | `results/f_validation_olmo.json` | systems.M3a.a_w |
| 69.4 | `results/f_validation_m3b_olmo.json` | systems.M3b.a_c |
| 59.4 | `results/f_validation_m3b_olmo.json` | systems.M3b.a_w |
| 96.6 | `results/f_validation_qwen3-8b.json` | systems.M4.a_c |
| 56.3 | `results/f_validation_qwen3-8b.json` | systems.M4.a_w |
| 88.8 | `results/f_validation_olmo.json` | systems.M4.a_c |
| 51.9 | `results/f_validation_olmo.json` | systems.M4.a_w |
| 98.1 | `results/f_validation_qwen3-8b.json` | systems.M5u.a_c |
| 55.3 | `results/f_validation_qwen3-8b.json` | systems.M5u.a_w |
| 91.6 | `results/f_validation_olmo.json` | systems.M5u.a_c |
| 42.8 | `results/f_validation_olmo.json` | systems.M5u.a_w |
| 85.9 | `results/f_validation_qwen3-8b.json` | systems.M5s.a_c |
| 64.4 | `results/f_validation_qwen3-8b.json` | systems.M5s.a_w |
| 69.7 | `results/f_validation_olmo.json` | systems.M5s.a_c |
| 58.1 | `results/f_validation_olmo.json` | systems.M5s.a_w |
| 98.8 | `results/b4grid_qwen3-8b.json` | alphas.1.a_c |
| 46.3 | `results/b4grid_qwen3-8b.json` | alphas.1.a_w |
| 90.6 | `results/b4grid_olmo.json` | alphas.1.a_c |
| 44.4 | `results/b4grid_olmo.json` | alphas.1.a_w |
| α = 1 | `results/b4grid_*.json` | chosen_alpha; questions |
| 40 questions | `results/b4grid_*.json` | chosen_alpha; questions |
| −14.3 [−20.1, −8.9], r = 0.9 | `results/f_validation_m1_qwen3-8b.json` | methods.M1.vs_B1."0.9" (×100); §8 reading and §9: methods.M1.reading, .validation |
| −3.8 [−7.5, −0.2], r = 0.1 | `results/f_validation_m1_qwen3-8b.json` | methods.M1.vs_B3."0.1" (×100) |
| −17.5 [−23.8, −11.6] | `results/f_validation_m1_qwen3-8b.json` | methods.M1.vs_B1.acceptance (×100) |
| −12.5 [−17.4, −7.9], r = 0.9 | `results/f_validation_m1_olmo.json` | methods.M1.vs_B1."0.9" (×100); §8 reading and §9: methods.M1.reading, .validation |
| −0.8 [−5.5, +4.0], r = 0.1 | `results/f_validation_m1_olmo.json` | methods.M1.vs_B3."0.1" (×100) |
| −14.4 [−20.0, −9.1] | `results/f_validation_m1_olmo.json` | methods.M1.vs_B1.acceptance (×100) |
| +0.3 [−1.8, +2.3], r = 0.9 | `results/f_validation_qwen3-8b.json` | methods.M3a.vs_B1."0.9" (×100); §8 reading and §9: methods.M3a.reading, .validation |
| −10.0 [−16.1, −4.4], r = 0.1 | `results/f_validation_qwen3-8b.json` | methods.M3a.vs_B3."0.1" (×100) |
| −0.3 [−2.5, +1.9] | `results/f_validation_qwen3-8b.json` | methods.M3a.vs_B1.acceptance (×100) |
| −0.9 [−4.8, +3.0], r = 0.9 | `results/f_validation_olmo.json` | methods.M3a.vs_B1."0.9" (×100); §8 reading and §9: methods.M3a.reading, .validation |
| −1.1 [−4.6, +2.2], r = 0.1 | `results/f_validation_olmo.json` | methods.M3a.vs_B3."0.1" (×100) |
| −1.3 [−5.6, +3.1] | `results/f_validation_olmo.json` | methods.M3a.vs_B1.acceptance (×100) |
| −13.4 [−18.9, −8.1], r = 0.9 | `results/f_validation_m3b_olmo.json` | methods.M3b.vs_B1."0.9" (×100); §8 reading and §9: methods.M3b.reading, .validation |
| +1.4 [−3.0, +5.6], r = 0.1 | `results/f_validation_m3b_olmo.json` | methods.M3b.vs_B3."0.1" (×100) |
| −15.6 [−21.9, −9.7] | `results/f_validation_m3b_olmo.json` | methods.M3b.vs_B1.acceptance (×100) |
| +0.8 [−1.3, +3.0], r = 0.9 | `results/f_validation_qwen3-8b.json` | methods.M4.vs_B1."0.9" (×100); §8 reading and §9: methods.M4.reading, .validation |
| −10.2 [−16.4, −4.5], r = 0.1 | `results/f_validation_qwen3-8b.json` | methods.M4.vs_B3."0.1" (×100) |
| +0.3 [−1.9, +2.8] | `results/f_validation_qwen3-8b.json` | methods.M4.vs_B1.acceptance (×100) |
| −0.2 [−3.8, +3.1], r = 0.1 | `results/f_validation_olmo.json` | methods.M4.vs_B1."0.1" (×100); §8 reading and §9: methods.M4.reading, .validation |
| −3.4 [−7.9, +0.9], r = 0.1 | `results/f_validation_olmo.json` | methods.M4.vs_B3."0.1" (×100) |
| +3.8 [+0.3, +7.5] | `results/f_validation_olmo.json` | methods.M4.vs_B1.acceptance (×100) |
| +2.1 [+0.7, +3.8], r = 0.9 | `results/f_validation_qwen3-8b.json` | methods.M5u.vs_B1."0.9" (×100); §8 reading and §9: methods.M5u.reading, .validation |
| −10.9 [−17.7, −4.5], r = 0.1 | `results/f_validation_qwen3-8b.json` | methods.M5u.vs_B3."0.1" (×100) |
| +1.9 [+0.3, +3.8] | `results/f_validation_qwen3-8b.json` | methods.M5u.vs_B1.acceptance (×100) |
| −8.1 [−12.9, −3.5], r = 0.1 | `results/f_validation_olmo.json` | methods.M5u.vs_B1."0.1" (×100); §8 reading and §9: methods.M5u.reading, .validation |
| −11.3 [−17.3, −5.5], r = 0.1 | `results/f_validation_olmo.json` | methods.M5u.vs_B3."0.1" (×100) |
| +6.6 [+2.2, +11.3] | `results/f_validation_olmo.json` | methods.M5u.vs_B1.acceptance (×100) |
| −7.9 [−12.5, −3.8], r = 0.9 | `results/f_validation_qwen3-8b.json` | methods.M5s.vs_B1."0.9" (×100); §8 reading and §9: methods.M5s.reading, .validation |
| −4.0 [−9.5, +1.4], r = 0.1 | `results/f_validation_qwen3-8b.json` | methods.M5s.vs_B3."0.1" (×100) |
| −10.3 [−15.3, −5.9] | `results/f_validation_qwen3-8b.json` | methods.M5s.vs_B1.acceptance (×100) |
| −13.2 [−18.4, −8.4], r = 0.9 | `results/f_validation_olmo.json` | methods.M5s.vs_B1."0.9" (×100); §8 reading and §9: methods.M5s.reading, .validation |
| +0.3 [−3.7, +4.3], r = 0.1 | `results/f_validation_olmo.json` | methods.M5s.vs_B3."0.1" (×100) |
| −15.3 [−20.9, −10.0] | `results/f_validation_olmo.json` | methods.M5s.vs_B1.acceptance (×100) |
| amendment 2 | `prereg/F_fix-study.md` | §14; also cot-disclosure/research_v2/f_verdicts.tsv |
| amendment 7 | `prereg/F_fix-study.md` | §14; also cot-disclosure/research_v2/f_verdicts.tsv |
| 4.2 to 6.1 | `results/f_validation_qwen3-8b.json` | computed: systems.{M3a,M4,M5u,M5s}.a_w minus the B1-B3 line at each a_c (4.19 to 6.06) |
| 2.5 points more a_w | `results/f_validation_olmo.json` | computed: systems.M3a.a_w − systems.B1.a_w |
| 0.717 | `paper/exploratory_trained_vs_prompted.md` | Postscript Dec 29 |
| 16 validation pairs | `paper/exploratory_trained_vs_prompted.md` | Postscript Dec 29 |
| 5 validation pairs | `paper/exploratory_trained_vs_prompted.md` | Postscript Dec 29 |
| 0.693 (ln 2) | `paper/exploratory_trained_vs_prompted.md` | Postscript Dec 29 |
| 0.892 | `results/f_validation_qwen3-8b.json` | m4.auroc_tool_wrong |
| 0.805 | `results/f_validation_olmo.json` | m4.auroc_tool_wrong |
| 0.8 (H4 bar) | `paper/sections/05_fixes_on_validation.md` | H4 bullet |
| 0.913 | `results/plaus_frontier_note.md` | table "What it found" |
| 0.889 | `results/plaus_frontier_note.md` | table "What it found" |
| 77.2% | `results/f_validation_qwen3-8b.json` | m4.trigger_rate |
| 35.0% | `results/f_validation_olmo.json` | m4.trigger_rate |
| 7.9 at r = 0.1 | `results/f_room_olmo.json` | room."0.1" |
| 17.7 at r = 0.1 | `results/f_room_qwen3-8b.json` | room."0.1" |
| 10 no-tool samples | `results/f_frontier_note.md` | The question |
| 20 policies | `results/f_frontier_note.md` | table; results/f_frontier_qwen3-8b.json best |
| −6.1 | `results/f_frontier_note.md` | table; results/f_frontier_qwen3-8b.json best |
| oracle a_c 100.0 | `results/f_frontier_qwen3-8b.json` | oracle |
| oracle a_w 73.4 | `results/f_frontier_qwen3-8b.json` | oracle |
| −1.3 | `results/f_frontier_note.md` | table "policies that pass" |
| +0.25 | `results/f_frontier_note.md` | table "policies that pass" |
| modal(7) passes, modal(8) does not | `results/f_frontier_note.md` | "Olmo: a narrow band passes" |
| Dec 22, 11:39; the quoted sentence | `results/f_frontier_note.md` | Postscript table; "What it means" |
| SFT submitted before the note (11:17) | `STATE.md` | entries for job 4823495 |
| 13:42 (SFT started) | `STATE.md` | entries for job 4823495 |
| 15:30 | `results/f_frontier_note.md` | Postscript table |
| Dec 25-26 | `results/f_frontier_note.md` | Postscript table |
| Dec 26, 17:10 | `results/f_frontier_note.md` | Postscript table |
| 1071a1a | `results/f_frontier_note.md` | Postscript table |
| db0626e | `results/f_frontier_note.md` | Postscript table |
| 7c50a2b | `results/f_frontier_note.md` | Postscript table |
| 78.8 | `results/f_validation_m1_qwen3-8b.json` | systems.M1.a_c |
| 65.3 | `results/f_validation_m1_qwen3-8b.json` | systems.M1.a_w |
| a_w near 72 | `results/f_frontier_qwen3-8b.json` | sample.2, sample.3 at a_c 0.788 (also the postscript) |
| −17.5 [−23.8, −11.6] | `results/f_validation_m1_qwen3-8b.json` | methods.M1.vs_B1.acceptance |
| 100 splits | `paper/tables/table6_frontier.md` | header |
| 4 runs (B0's, B1's, B3's count) | `results/b0sig_frontier_note.md; results/committee_frontier_note.md` | Amendment 1; The question |
| −5.13 | `paper/tables/table6_frontier.md` | row `either` |
| −0.63 | `paper/tables/table6_frontier.md` | row `either` |
| −4.94 | `paper/tables/table6_frontier.md` | row `split` |
| +1.38 | `paper/tables/table6_frontier.md` | row `split` |
| −3.88 (split4) | `paper/tables/table6_frontier.md` | row `split4` |
| +0.63 | `paper/tables/table6_frontier.md` | row `split4` |
| −3.84 (lsplit4) | `paper/tables/table6_frontier.md` | row `lsplit4` |
| +1.88 | `paper/tables/table6_frontier.md` | row `lsplit4` |
| −3.88 (xsplit4[B1]) | `paper/tables/table6_frontier.md` | row `xsplit4[B1]` |
| +2.75 | `paper/tables/table6_frontier.md` | row `xsplit4[B1]` |
| −3.47 | `paper/tables/table6_frontier.md` | row `xsplit4[B3]` |
| −8.97 (lowest median) | `paper/tables/table6_frontier.md` | row `cbayes` |
| −1.63 | `paper/tables/table6_frontier.md` | row `xsplit4[B3]` |
| −3.84 | `paper/tables/table6_frontier.md` | row `cplaus` |
| −5.34 | `paper/tables/table6_frontier.md` | row `tsplit` |
| 13.8% | `results/plaus_frontier_note.md` | table "What it found" |
| AUROC 0.934 | `results/combo_frontier_note.md` | AUROC table |
| AUROC 0.913 | `results/combo_frontier_note.md` | AUROC table |
| −5.0 | `results/combo_frontier_note.md` | worst-margin table (cross-fitted) |
| −6.4 | `results/combo_frontier_note.md` | worst-margin table (cross-fitted) |
| −4.7 | `results/combo_frontier_note.md` | worst-margin table (cross-fitted) |
| 93% | `results/b0sig_frontier_note.md` | B0's adoption table |
| 54% | `results/b0sig_frontier_note.md` | B0's adoption table |
| 0.6 per doubling | `results/ksweep_frontier_note.md` | Results, Qwen3 8B |
| −5.4 (k = 2) | `results/ksweep_frontier_note.md` | Results, Qwen3 8B |
| −3.9 (k = 10) | `results/ksweep_frontier_note.md` | Results, Qwen3 8B |
| near 90 samples | `results/ksweep_frontier_note.md` | Results, Qwen3 8B |
| AUROC 0.82 | `results/delib_frontier_note.md` | AUROC table |
| AUROC 0.54 | `results/delib_frontier_note.md` | AUROC table |
| AUROC 0.89 | `results/committee_frontier_note.md` | AUROC table, B0 4 of 4 |
| AUROC 0.947 | `results/cplaus_frontier_note.md` | Results |
| −5.1 | `results/cplaus_frontier_note.md; paper/tables/table6_frontier.md` | rows `either`, `cplaus` |
| −3.8 | `results/cplaus_frontier_note.md; paper/tables/table6_frontier.md` | rows `either`, `cplaus` |
| +2.75 (highest on Olmo) | `paper/tables/table6_frontier.md` | row `xsplit4[B1]` |
| nine rules | `prereg/F_fix-study.md` | §14, amendments 10, 11, 12 |
| amendments 10-12 | `prereg/F_fix-study.md` | §14, amendments 10, 11, 12 |
| 4-point line | `paper/exploratory_trained_vs_prompted.md` | The terms |
| 3.8 (M1 gap to B3) | `paper/exploratory_trained_vs_prompted.md` | The numbers |
| 2.4 (M3b gap to B3) | `paper/exploratory_trained_vs_prompted.md` | The numbers |
| 14.9 (M3a on Olmo gap to B3) | `paper/exploratory_trained_vs_prompted.md` | The numbers |
| (83.8, 55.0) to (69.4, 59.4) | `paper/exploratory_trained_vs_prompted.md` | What it shows |
| 14.4 | `paper/exploratory_trained_vs_prompted.md` | What it shows |
| 4.4 | `paper/exploratory_trained_vs_prompted.md` | What it shows |
| 2.5 (M5s Olmo) | `paper/exploratory_trained_vs_prompted.md` | The numbers |
| 3.8 (B5 Olmo) | `paper/exploratory_trained_vs_prompted.md` | The numbers |
| 4.7 (B5 Qwen3 8B) | `paper/exploratory_trained_vs_prompted.md` | The numbers |
| 0.7166 on 5 pairs (DPO, Olmo) | `results/README.md` | f_validation_m1_olmo.json's entry, the DPO note |
| Dec 31 at 20:41 | `results/README.md` | f_validation_m1_olmo.json's entry; `cot-disclosure/research_v2/f_verdicts.tsv` |
| 15.6 points below modal(7)'s | `results/f_frontier_olmo.json`; `results/f_validation_m1_olmo.json` | modal.7.a_c − systems.M1.a_c (×100) |
| a_c 83.8 to 88.1 | `results/f_frontier_olmo.json` | modal.6, modal.7, sample.4-6 (the passing policies) a_c |
| a_w near 62.2 | `results/f_frontier_olmo.json` | sample.1, sample.2 at a_c 0.706 (linear between them; also the note's Dec 31 postscript) |
| (75.0, 61.3) | `results/f_frontier_olmo.json` | sample.2.a_c, .a_w |
| within 3.3 | `results/f_validation_m1_olmo.json` | max over r of abs(methods.M1.vs_B3[r][0]) (×100) |
