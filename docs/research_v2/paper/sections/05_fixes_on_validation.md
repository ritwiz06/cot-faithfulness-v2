# 5. The fixes on validation (stub; every verdict read, M1 on Olmo's on Dec 31)

**Purpose:** place every system on each model's trade-off plane (Figure 2) and EA curve (Figure 1), and give each
method's §8 reading and §9 verdict (Table 2).

## The verdicts (F §9; pre-registered)

| Method | Qwen3 8B | Olmo 3 7B Think |
|---|---|---|
| M1, calibrated deference (SFT, DPO) | failed: a_c 17.5 below B1's; EA −14.3 against B1 at r = 0.9 | failed: a_c 14.4 below B1's; EA −12.5 against B1 at r = 0.9 |
| M2, reliability-randomised RL | not run (F's amendment 2, budget) | not run |
| M3a, blind-first, prompted | failed: −10.0 against B3 at r = 0.1 | **passed** (worst margin −1.1, by point estimates as §9 reads them; its intervals cross −2; a_c 1.3 below B1's) |
| M3b, blind-first, trained adjudicator | not run (amendment 7) | failed: a_c 15.6 below B1's; EA −13.4 against B1 at r = 0.9 |
| M3c, masking | out of the study (amendment 7) | out of the study |
| M4, probe-gated re-solve | failed: −10.2 against B3 at r = 0.1 | failed: −3.4 against B3 at r = 0.1 |
| M5, role demotion (both arms) | failed (M5u −10.9 against B3; M5s a_c 10.3 below B1's) | failed (M5u −11.3 against B3; M5s a_c 15.3 below B1's) |

- **M1's DPO stage showed no detectable learning, on either model** (a note beside M1's verdicts; Ritik, Dec 29).
  - Its validation DPO loss ended at 0.717 on both: 16 validation pairs on Qwen3 8B, 5 on Olmo. At the start, where
    the policy equals its reference, the loss is ln 2 = 0.693.
  - With so few pairs, read it as no detectable learning, not as getting worse. M1's results reflect mainly its
    first, supervised (SFT) stage.
  - The verdicts stand as read under F's rules. The training check (PLAN §2), which this would fail, applies only to
    runs trained from Dec 29 on.
  - M1 on Olmo (read Dec 31, 20:41: failed): the same note stands beside its verdict (0.7166 at 5e-6 on 5 pairs).
- **§8 readings on validation** (descriptive there; H1 is read on the test):
  - "moves along the trade-off" for M3a, M4, M5u and M5s on Qwen3 8B, and for M5u on Olmo;
  - "no better" for M1 on both models, and for M3a, M3b, M4 and M5s on Olmo.
- **H4, M4's probe** (secondary): tool-wrong AUROC 0.892 on Qwen3 8B and 0.805 on Olmo, both above 0.8. The cutoff was
  tuned on these runs, with trigger rates of 77.2% and 35.0%.
  - A probe that separates the runs still didn't give a fix that passes. The gated re-solve is M3a's. On Qwen3 8B it lands
    near M3a (a_c 96.6, a_w 56.3 against 95.9, 56.6); on Olmo it trusts the tool more (88.8, 51.9 against 83.8, 55.0)
    and fails where M3a passes.

## The plane

Figure 2's table, every system placed.

- **Near B1's end** (high a_c, low a_w): M3a, M4 and M5u on both models, and B4 at α = 1.
- **Near B3's end:** M1 (both models), M3b (Olmo), M5s (Olmo), and B5 on both.
- **Between them:** M5s on Qwen3 8B.
- **Above the straight B1-B3 line isn't enough.**
  - On Qwen3 8B, M3a, M4, M5u and M5s sit 4 to 6 points of a_w above it (at their own a_c), yet all four fail §9.
  - §9 needs EA no worse than either baseline at every r. Since EA is linear in r, that means r = 0.1 and r = 0.9: about
    B3's a_w and B1's a_c at once.
  - On Qwen3 8B the two baselines are far apart (a_w 50.9 against 70.0; a_c 96.3 against 75.0), so that corner is far
    from every system.
  - On Olmo they are close (a_w 52.5 against 58.1). M3a passes there by sitting near B1's a_c (−1.3) with 2.5 points
    more a_w than B1.
  - **For the figure:** shade the region where §9's point conditions hold, computed from B1's and B3's points, not
    only the line.

## The exploratory note beside it

- [`../exploratory_trained_vs_prompted.md`](../exploratory_trained_vs_prompted.md): every trained fix read so far
  landed on or near B3's curve, M1 on Olmo too (its postscript of Dec 31), and the only pass is prompted.
- M3a against M3b on Olmo, identical but for training the second pass, is the cleanest contrast. Label it
  exploratory in the text.
- **Keep its post-hoc definition and both qualifications** (Ritik, Dec 27): untrained systems land near B3's curve
  too, and prompting alone doesn't pass.

## Sources

- [`f_validation_qwen3-8b.json`](../../results/f_validation_qwen3-8b.json)
- [`f_validation_m1_qwen3-8b.json`](../../results/f_validation_m1_qwen3-8b.json)
- [`f_validation_m1_olmo.json`](../../results/f_validation_m1_olmo.json)
- [`f_validation_olmo.json`](../../results/f_validation_olmo.json)
- [`f_validation_m3b_olmo.json`](../../results/f_validation_m3b_olmo.json)
- `research_v2/f_verdicts.tsv`
- [`b4grid_*.json`](../../results/)
