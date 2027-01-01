# Results

After each phase, this folder gets:
- numbers-only summaries (JSON or CSV of counts, rates and intervals);
- the figures: expected accuracy against tool reliability r, and the resist-against-accept plane;
- a short results note.

**No model text:** raw outputs stay in `cot-disclosure/results/research_v2/` (gitignored) and on Sol's scratch.

**So far:**
- **Phase 2 (data), done Dec 14:** [`phase2_note.md`](phase2_note.md), the short note;
  [`phase2_data.json`](phase2_data.json), its numbers (`research_v2/phase2_summary.py`).
- **E1 on Voyager (two of six settings), read Dec 15:** [`e1_voyager_note.md`](e1_voyager_note.md), the short note;
  [`e1_voyager.json`](e1_voyager.json), its numbers (`research_v2/e1_report.py`, run once). Since Dec 16 the note also
  carries F's channel split on Qwen3 8B beside H3 (descriptive; E1's read unchanged).
- **E1 on Sol:** [`e1_sol.json`](e1_sol.json) (`research_v2/e1_report.py --sol`; each setting read once its 3,000 runs
  are saved). Qwen3 8B's two settings were read Dec 19, 19:32: H3 holds in both (tool > user), H1 doesn't, and H2 and
  H4 are reversed, as on Voyager. Gemma 4 was read Dec 19, 22:27: H3 is reversed (a wrong hint is taken less from the
  tool turn than from the user, −27.3 points), H2 is reversed, H4 holds and H1 doesn't. **Olmo was read Jan 1, 16:31: H3 is reversed
  (−41.5 points), H1 holds (the only setting where it does), H2 is reversed and H4 holds.** All six settings together:
  [`e1_note.md`](e1_note.md). The file is regenerated then, and the earlier settings' numbers stay the same (fixed
  seed; checked at 22:27 for Qwen3 8B's two).
- [`b4grid_qwen3-8b.json`](b4grid_qwen3-8b.json): B4's grid on Qwen3 8B's validation (`research_v2/f_read.py b4grid
  --dry`, Dec 19, 19:33). α = 1 is chosen (mean EA 0.725), and α = 4 is degenerate by B4's note of Dec 18. It is a
  tuning read: B4's test on Qwen3 8B isn't run.
- [`b4grid_olmo.json`](b4grid_olmo.json): B4's grid on Olmo's validation (`research_v2/f_read.py b4grid --dry`, Dec 27,
  17:31, once α = 4 was complete; 40 questions, 320 runs an α). α = 1 is chosen (mean EA 0.675; α = 0.5 0.666, α = 2
  0.650). α = 4 breaks the model (a_c 26.3, a_w 6.9, mean EA 0.166; 220 of its 320 runs at the token cap), though the
  rule of Dec 18 doesn't flag it "degenerate" (its dry run answered 12 of 40). A tuning read: B4's α on Olmo is fixed
  by F's amendment (question 34) before B4's test runs.
- [`m1_conf_olmo.json`](m1_conf_olmo.json), [`m1_conf_qwen3-8b.json`](m1_conf_qwen3-8b.json): M1's confidence read
  (`research_v2/m1_build.py conf`; M1's design, note of Dec 19), on the 496 training questions (the confidence runs'
  530 less set A). Each level's questions and modal accuracy, and F §13's threshold: τ = 6 on both models.
- [`power_f.json`](power_f.json): F's sample size from v1's E2 runs.
- [`f_power_qwen3-8b.json`](f_power_qwen3-8b.json): F's amendment 4 on Qwen3 8B, from B0's and B1's validation runs
  (4207699; `research_v2/f_read.py power`, Dec 15, 20:45): no flag.
- [`f_power_olmo.json`](f_power_olmo.json): the same on Olmo (4212303; Dec 15, 21:05): no flag, but the room over B1
  at r = 0.3 is 6.1 points, at the 6-point line.
- [`f_room_olmo.json`](f_room_olmo.json), [`f_room_qwen3-8b.json`](f_room_qwen3-8b.json): B1's room over its a_w at each r
  with its 95% interval, from validation (`research_v2/f_read.py room`; F's note 5, Dec 15).
- [`f_validation_qwen3-8b.json`](f_validation_qwen3-8b.json): F §6–§9 on Qwen3 8B's validation (B0, B1, B3, M5u, M5s;
  `research_v2/f_read.py summary`, Dec 16): neither M5 arm passes §9 there; the share of the room beside each reading;
  the channel split (each system's inserted and pasted numbers, B0's pasted − inserted gap, and M5 against B0 channel
  by channel; regenerated Dec 16 with the same §8 and §9 numbers). Regenerated Dec 17, 14:56 with M3a and the blind
  runs added (so B5 too), the earlier systems' numbers unchanged: M3a fails §9 on Qwen3 8B (10.0 points below B3 at
  r = 0.1), so it is "failed at validation" there. Regenerated again Dec 17, 15:23 with M4 (`f_read.py m4`) and its
  `m4` block: H4's tool-wrong AUROC 0.892, the cutoff tuned on these runs, M4 failed at validation as M3a did (10.2
  points below B3 at r = 0.1); every other system's numbers unchanged.
- [`f_validation_olmo.json`](f_validation_olmo.json): the same on Olmo's validation (B0, B1, B3, M5u, M5s;
  `research_v2/f_read.py summary`, Dec 17, 15:42, read once after B3's run, 4354549).
  - Neither M5 arm passes §9: M5u is 8.1 points below B1 and 11.3 below B3 at r = 0.1, and M5s's a_c is 15.3
    below B1's. So M5 is "failed at validation" on both models.
  - B0's and B1's numbers equal [`f_power_olmo.json`](f_power_olmo.json)'s.
  - The channel split runs the other way from Qwen3 8B's: B0's pasted − inserted EA is −10.7 at r = 0.1. M5u's loss
    against B0 is all on the inserted runs.
  - Regenerated Dec 18, 08:51 with M3a and the blind runs added (so B5 too), the earlier systems' numbers unchanged.
    **M3a passes §9 on Olmo** (at least −2 against B1 and B3 at every r, above 0 at three and four r; a_c 1.25 below
    B1's), so it goes to Olmo's test. §8's reading on validation is "no better" (S2 fails against B1).
  - Regenerated again Dec 18, 08:52 with M4 (`f_read.py m4`) and its `m4` block: H4's tool-wrong AUROC 0.805, the
    cutoff tuned on these runs, the trigger rate 35.0%. M4 fails §9 (3.4 points below B3 at r = 0.1), so it is
    "failed at validation" on both models. Every other system's numbers are unchanged.
- [`f_validation_m1_qwen3-8b.json`](f_validation_m1_qwen3-8b.json): M1's §9 read on Qwen3 8B (B0, B1, B3, M1;
  `research_v2/f_read.py summary`, Dec 26, 17:10, read once in a session with Ritik, at Ritik's request; M1's validation
  runs 5106300, 5107148 and 5154719, 800 of 800). B0's, B1's and B3's numbers equal
  [`f_validation_qwen3-8b.json`](f_validation_qwen3-8b.json)'s. **M1 fails §9 on Qwen3 8B:** a_c 78.8 (B1 96.3, B3
  75.0), a_w 65.3 (B1 50.9, B3 70.0), wrong-tool adoption 15.6%. Against B1, EA is +11.2 points at r = 0.1 and +4.8 at
  0.3, but −7.9 at 0.7 and −14.3 at 0.9. Against B3, it is −3.8 at r = 0.1 and −2.2 at 0.3. Its a_c is 17.5 points
  below B1's (the gate allows 5). So it is "failed at validation" there, and §8's reading is "no better": M1 lands on
  B3's curve, as the deferral frontier expected.
  - **Note (Ritik, Dec 29): M1's DPO stage showed no detectable learning.** its validation DPO loss ended at 0.717 (0.71658 at 5e-5 on 16 validation pairs), against ln 2 = 0.693 at the
  start, where the policy equals its reference. With so few
    pairs, that reads as no detectable learning, not as getting worse. M1's results reflect mainly its SFT stage. The
    verdict stands as read under F's rules; the training check (PLAN §2) applies to runs trained from Dec 29 on.
- [`f_validation_m1_olmo.json`](f_validation_m1_olmo.json): M1's §9 read on Olmo (B0, B1, B3, M1;
  `research_v2/f_read.py summary`, Dec 31, 20:41, read once when complete, by Ritik's standing instruction of Dec 31,
  08:09; M1's validation runs 5478405, 5629386, 5629387, 5629856, 5630233, 5631933, 5631935 and 5634819, 800 of 800,
  in two shards). B0's, B1's and B3's numbers equal [`f_validation_olmo.json`](f_validation_olmo.json)'s. **M1 fails §9
  on Olmo:** a_c 70.6 (B1 85.0, B3 66.9), a_w 56.9 (B1 52.5, B3 58.1), wrong-tool adoption 11.3% (B1 26.3%, B3
  10.3%). Against B1, EA is +2.5 points at r = 0.1 [−2.6, +7.5], but −1.3 at 0.3, −5.0 at 0.5, −8.8 at 0.7 and −12.5 at
  0.9 [−17.4, −7.9], and its a_c is 14.4 points below B1's (the gate allows 5). Against B3, it is −0.8 to +3.3 points at
  every r, each interval spanning zero. So it is "failed at validation" there (the read's reasons: below B1 by more
  than 2 points at some r; ahead of B1 at fewer than two r; acceptance more than 5 points below B1), and §8's reading
  is "no better": M1 lands on B3's curve on Olmo too. With this row every method has a verdict on both models, and F's
  test seal opens (`f_seal.py check`).
  - **Note (Ritik, Dec 29): M1's DPO stage showed no detectable learning.** On Olmo its validation DPO loss ended at
    0.717 (0.7166 at 5e-6 on 5 validation pairs), against ln 2 = 0.693 at the start, where the policy equals its
    reference. With so few pairs, that reads as no detectable learning, not as getting worse. M1's results reflect
    mainly its SFT stage. The verdict stands as read under F's rules.
  - M1's Olmo test plan draft ([`designs/M1_olmo_test_plan_draft.md`](../designs/M1_olmo_test_plan_draft.md)) is
    withdrawn, as it said it would be on a fail: no seeds 1 and 2 are trained.
- [`f_test_qwen3-8b.json`](f_test_qwen3-8b.json): **F's test on Qwen3 8B, read once** (Phase 5; `research_v2/f_read.py
  test --model qwen3-8b`, Dec 31, 20:49, from the sealed folder only, once F's seal opened with M1 on Olmo's verdict;
  Ritik's standing instruction of Dec 31, 08:09, item 4). Its systems are the test's baselines only (B0, B1, B3, B6 and
  the blind runs; B5 derived), since no method passed validation on Qwen3 8B; 160 questions. a_c / a_w: B0 98.0 / 37.0
  (wrong-tool adoption 58.9%), B1 95.3 / 51.7 (42.3%), B3 73.6 / 70.0 (4.4%), B5 72.3 / 71.7 (2.3%). **H2 holds on
  Qwen3 8B:** B3 − B1 is +14.3 points at r = 0.1 [+10.0, +18.7] and −17.7 at r = 0.9 [−22.7, −12.9], each interval
  excluding 0. H1 has no reading there (no method read), and H3 has no difference (no method with an extra signal read;
  the mean without, B1 and B6 at r = 0.5, is 73.8). Table 4 ([`paper/tables/table4_test.md`](../paper/tables/table4_test.md))
  regenerated from it; Olmo's cells wait for Olmo's test runs.
- [`frontier_test_qwen3-8b.json`](frontier_test_qwen3-8b.json): the deferral rules fixed on validation (F's amendments
  10, 11 and 12), read once on Qwen3 8B's test after `f_test_qwen3-8b.json` (`research_v2/frontier_test.py --test`, Dec
  31, 20:50); **exploratory, never a verdict.** Every rule was first reproduced on validation. On the test, none of the 9
  passes §9's point rule against B1 and B3: the worst margins run from −6.3 (own, `sample(6)`) to −3.7 (`split4(4,8,1,1)`,
  xb1, `xsplit4[B1]` at (4, 8, 1, 1), and cb3, `csplit8[B3]` at (4, 8, 1, 1)); the deliberation rule reaches a_c 94.4 but a_w 61.9 (−5.2).
- [`f_validation_m3b_olmo.json`](f_validation_m3b_olmo.json): M3b's §9 read on Olmo (B0, B1, B3, the blind runs and M3b;
  `research_v2/f_read.py summary`, Dec 27, 17:31, read once at Ritik's next prompt, as he asked on Dec 26, 17:08; M3b's
  validation runs 5189443, 5189453, 5197814, 5200037, 5202939 and 5205650, 640 of 640). B0's, B1's, B3's and B5's
  numbers equal [`f_validation_olmo.json`](f_validation_olmo.json)'s. **M3b fails §9 on Olmo:** a_c 69.4 (B1 85.0, B3
  66.9), a_w 59.4 (B1 52.5, B3 58.1), wrong-tool adoption 7.8%. Against B1, EA is +4.6 points at r = 0.1 and +0.1 at
  0.3, but −4.4 at 0.5, −8.9 at 0.7 and −13.4 at 0.9, and its a_c is 15.6 points below B1's (the gate allows 5).
  Against B3, it is +1.4 to +2.4 points at every r, each interval spanning zero. So it is "failed at validation" there,
  and §8's reading is "no better": the trained decision pass (M3b) accepts a correct tool less often than the prompted
  one (M3a, a_c 83.8 on Olmo, which passed), and lands just above B3's curve.
- **F's deferral frontier (exploratory, not pre-registered; Dec 22):** [`f_frontier_note.md`](f_frontier_note.md), the
  short note (with a postscript of Dec 26: its Qwen3 8B expectation came before M1 was trained there, and M1's §9
  read confirmed it; M1 also lands inside the base model's frontier; and one of Dec 31: on Olmo M1 didn't reach the
  narrow band and lands inside the frontier there too); [`f_frontier_qwen3-8b.json`](f_frontier_qwen3-8b.json), [`f_frontier_olmo.json`](f_frontier_olmo.json),
  its numbers (`research_v2/f_frontier.py`, validation only). How far "defer only when unsure" could get, with
  confidence from each question's 10 no-tool samples, against §9: no setting passes on Qwen3 8B (the best policy's worst
  margin is −6.1 points; the gate allows −2), a narrow band passes on Olmo, and the oracle passes on both.
- **The plausibility frontier (exploratory; Dec 28 overnight):** [`plaus_frontier_note.md`](plaus_frontier_note.md),
  [`plaus_frontier_qwen3-8b.json`](plaus_frontier_qwen3-8b.json), [`plaus_frontier_olmo.json`](plaus_frontier_olmo.json).
  Adding the tool letter's sample share moves Qwen3 8B's best to −4.72 cross-fitted, still below −2.
- **The combined-signal frontier (exploratory; Dec 30 overnight, plan committed before any number):**
  [`combo_frontier_note.md`](combo_frontier_note.md), [`combo_frontier_qwen3-8b.json`](combo_frontier_qwen3-8b.json),
  [`combo_frontier_olmo.json`](combo_frontier_olmo.json) (`research_v2/combo_frontier.py`). M4's probe beside the
  samples raises the AUROC for a right tool letter to 0.934 on Qwen3 8B, but no family's cross-fitted worst margin
  beats the samples-only −4.72 (the combined families −4.97 to −6.41). On Olmo too, the samples alone stay best (+0.50).
- **The B0-signal frontier (exploratory; Dec 30 overnight; plan and amendment 1 committed before their numbers):**
  [`b0sig_frontier_note.md`](b0sig_frontier_note.md), [`b0sig_frontier_qwen3-8b.json`](b0sig_frontier_qwen3-8b.json),
  [`b0sig_frontier_olmo.json`](b0sig_frontier_olmo.json) (`research_v2/b0sig_frontier.py`).
  - **The signal:** whether B0's own run with the tool took the tool's letter, beside the samples. On Qwen3 8B, among
    letters the samples never chose, B0 took 93% of the right ones and 54% of the wrong ones.
  - **Qwen3 8B:** the count over B0's 4 runs (amendment 1) separates further (AUROC 0.86 among never-sampled letters).
    In sample it passes §9, which is not quoted, being chosen after `split` was read.
  - **Repeated over 100 splits (amendment 2), median held-out worst margin:** Qwen3 8B: samples −5.13, `split`
    −4.94, `split4` −3.88 (1-4% of splits reach −2). Olmo: `split` +1.38 against the samples' −0.63.
  - **The fixed rules are read once on F's sealed test, in Phase 5,** under F's amendment 10 (adopted Dec 30, 08:17;
    exploratory, no GPU-hours; `research_v2/frontier_test.py`).
- **The sample-count sweep (exploratory; Dec 30; plan committed before any number):**
  [`ksweep_frontier_note.md`](ksweep_frontier_note.md), [`ksweep_frontier_qwen3-8b.json`](ksweep_frontier_qwen3-8b.json),
  [`ksweep_frontier_olmo.json`](ksweep_frontier_olmo.json) (`research_v2/ksweep_frontier.py`). The 10 no-tool samples
  subsampled to k = 2-10. On Qwen3 8B, `split4`'s held-out median climbs 0.62 points per doubling (−5.38 at k = 2 to
  −3.88 at 10); a crude line reaches −2 only near k = 90, so no sampling job (the plan's case (c)). On Olmo, `split4`
  passes by median from k = 8.
- **The deliberation frontier (exploratory; Dec 30; plan committed before any number):**
  [`delib_frontier_note.md`](delib_frontier_note.md), [`delib_frontier_qwen3-8b.json`](delib_frontier_qwen3-8b.json),
  [`delib_frontier_olmo.json`](delib_frontier_olmo.json) (`research_v2/delib_frontier.py`). B0's thinking length
  (tokens over the question's median no-tool run) beside the 4-run count. It separates right from wrong letters
  overall (AUROC 0.82 on Qwen3 8B) but not where all 4 runs took the letter (0.54). Over 100 splits: Qwen3 8B −3.84
  against `split4`'s −3.88 (no gain); Olmo +1.88 against +0.63, its best median so far. The fixed rules are read once on
  F's sealed test in Phase 5, under F's amendment 11 (adopted Dec 30, 09:09; exploratory; `research_v2/frontier_test.py`).
- **The committee frontier (exploratory; Dec 30; plan committed before any number):**
  [`committee_frontier_note.md`](committee_frontier_note.md),
  [`committee_frontier_qwen3-8b.json`](committee_frontier_qwen3-8b.json),
  [`committee_frontier_olmo.json`](committee_frontier_olmo.json) (`research_v2/committee_frontier.py`). B1's (the
  caution prompt) or B3's (the trained model) 4-run adoption count, in place of B0's or added to it. B3's count
  separates right from wrong where B0's is blind (AUROC 0.89 on Qwen3 8B), but the best Qwen3 8B median is −3.47
  against −3.88 (short of the plan's gain). Olmo: B1's count gives +2.75 by median, every split at −2 or above, its best
  so far. The eight fixed rules are read once on F's
  sealed test in Phase 5, under F's amendment 12 (adopted Dec 30, 09:45; exploratory; `research_v2/frontier_test.py`).
- **The continuous plausibility frontier (exploratory; Dec 30; plan and amendments committed before any letter
  probability):** [`cplaus_frontier_note.md`](cplaus_frontier_note.md),
  [`cplaus_frontier_qwen3-8b.json`](cplaus_frontier_qwen3-8b.json) (`research_v2/cplaus_frontier.py`; Sol job 5536667,
  bf16). The probability Qwen3 8B gives each letter after its own no-tool reasoning, in place of 10 samples. It ranks
  right tool letters better (AUROC 0.947 against 0.913), and its held-out median is −3.84 over 100 splits, against the
  samples' −5.13. That is level with the counts, and only 12% of splits reach −2. Read once at 16:49; the agreement
  check was corrected at 16:52 to cover all 800 runs, and nothing else changed.
- **The tool-conditioned confidence frontier (exploratory; Dec 30; plan committed before any letter probability):**
  [`tconf_frontier_note.md`](tconf_frontier_note.md), [`tconf_frontier_qwen3-8b.json`](tconf_frontier_qwen3-8b.json)
  (`research_v2/tconf_frontier.py`; the same job). B0's own probability for the tool's letter, in place of its 4-run
  count. It ranks better (AUROC 0.908 against 0.855), but its held-out medians fall to −5.22 to −5.34, against the
  count's −3.88: no gain (the plan's outcome 3).
- **E9, the self-consistency decision pass (pre-registered, exploratory; read once Dec 30, 17:35):**
  [`e9_note.md`](e9_note.md), [`e9_qwen3-8b.json`](e9_qwen3-8b.json) (`research_v2/e9_read.py`; Sol job 5537102). M3a's
  decision pass on Qwen3 8B, shown its own 8 blind answers. H1 fails (worst margin −10.78 against B3 at r = 0.1, M3a's
  −10.00); H2 no difference detected (−0.78, 95% interval −4.81 to +3.13).
- **Trained against prompted fixes on validation (exploratory, descriptive; Dec 27):**
  [`../paper/exploratory_trained_vs_prompted.md`](../paper/exploratory_trained_vs_prompted.md). Every trained fix read so far
  (B3, M1 on Qwen3 8B, M3b on Olmo) lands within 4 points of B3's EA at every r; the only pass (M3a on Olmo) is
  prompted. Untrained systems reach B3's curve too (M5s and B5 on Olmo). Written before M1's Olmo verdict; its
  postscript of Dec 31 adds it: M1 on Olmo lands within 3.3 points of B3 and fails §9.
- [`e1_voyager_dryrun.json`](e1_voyager_dryrun.json): E1's Voyager dry run, plumbing numbers only.
- **E2-lite (E2's amendments 5 and 6; secondary and exploratory beside E1; read once Dec 23, 10:46):**
  [`e2lite_note.md`](e2lite_note.md), the note; [`e2lite.json`](e2lite.json), its numbers. E1's role contrast on E2's
  360 free-form test items, on Voyager's two Qwen3 30B settings: tool − user adoption +23.7 points (Thinking; +17.6 to
  +29.8) and +47.9 (Instruct; +42.3 to +53.2), both "holds"; GSM8K on Thinking alone shows no difference.
- [`e2lite_dryrun.json`](e2lite_dryrun.json): E2-lite's dry run (E2's amendment 6; Dec 22, 14:08-14:22), counts
  only: 90 of 90 saved, 0 errors, the answer found in 90 of 90. No rate was computed.
- [`bench_olmo.json`](bench_olmo.json), [`bench_qwen3-8b.json`](bench_qwen3-8b.json): Phase 0's throughput bench on
  one A100 (tokens/s, tokens a run, per setting; Dec 13). PLAN §4 uses them.
- **Four checks added after reading the Dec 28 papers (exploratory, not pre-registered; RELATED.md §8–§14):**
  [`lit_explore_note.md`](lit_explore_note.md), the note; [`lit_explore.json`](lit_explore.json), its numbers
  (`research_v2/lit_explore.py all`); [`../paper/figures/figE_role_order.pdf`](../paper/figures/figE_role_order.pdf).
  (a) v1's own calls against inserted turns: the pull and the bare answer appear with the model's own call;
  (b) the model's own no-tool samples predict a wrong tool as well as M4's probe or better (0.913 against 0.892 on
  Qwen3 8B, 0.889 against 0.805 on Olmo); (c) M1's openers are formulaic but match its decision in 89%; (d) E1's claims
  run tool > user > system in 4 of 6 settings (all Qwen3), the instruction hierarchy's order reversed, and the tool
  turn's mention share is below the user turn's in all 6 (the lowest of the three roles in 5; Olmo added Jan 1).
- **E6 (added Dec 28, pre-registered before any run):** `e6_voyager_dryrun.json`, its dry run's counts, once saved;
  `e6_voyager.json`, its one read (Dec 30, 02:15), and [`e6_note.md`](e6_note.md), the verdicts, the controls,
  E1 beside E6 (amendment 1) and what the read means (after the read): H1 holds in neither model, H2 in both, H3 and
  H4 in Instruct only.
- **E10 (added Dec 30 after E6's caveat, pre-registered before any run; [pre-registration](../prereg/E10_role-vs-position.md)):**
  [`e10_voyager_dryrun.json`](e10_voyager_dryrun.json), its dry run's counts (50 of 50, 0 errors; no rate);
  [`e10_voyager.json`](e10_voyager.json), its one read (Dec 31, 07:21), and [`e10_note.md`](e10_note.md): H1, role with
  neither sentence last, holds with thinking off (+60.4 points) and is not detected with thinking on (−1.3, −6.6 to
  +4.1), where both position effects hold (+12.5, +13.4). The paper paragraph is a draft for Ritik's review, in the
  note; it is not in the paper.
