# Where trained and untrained fixes landed on validation (exploratory, Dec 27)

**By:** Ritik. **Exploratory and descriptive:** not pre-registered. It carries no verdict and changes no rule or system.
- **Written:** Dec 27, 2026, after every verdict below was read. M1's verdict on Olmo hadn't been read yet; this note
  doesn't anticipate it.
- **Data:** validation only (F's 80 questions, one seed, point estimates, as §9 reads them). No test output.
- **Sources:**
  - [`f_validation_qwen3-8b.json`](../results/f_validation_qwen3-8b.json),
    [`f_validation_m1_qwen3-8b.json`](../results/f_validation_m1_qwen3-8b.json);
  - [`f_validation_olmo.json`](../results/f_validation_olmo.json),
    [`f_validation_m3b_olmo.json`](../results/f_validation_m3b_olmo.json).

## The observation

On both models, every trained fix read so far landed on or near B3's curve: B3 itself, M1 on Qwen3 8B, and M3b on
Olmo. The only method to pass §9, M3a on Olmo, is prompted, not trained.

## The terms, as used here

- **Trained:** the model's weights are changed.
  - **The trained fixes:** B3 (consistency training), M1 (SFT, then DPO) and M3b (SFT of the second pass).
  - **B2** (v1's LoRA) is trained too, but it has no validation runs.
  - **M4 trains a linear probe, not the model.** Its answers come from M3a's prompted re-solve, so it is counted here
    with the untrained.
  - **B4** steers activations, with no training.
- **On or near B3's curve:** EA within 4 points of B3's at every r.
  - The 4-point line was set here, after seeing the numbers. It describes; it tests nothing.

## The numbers

EA minus B3's EA, in points, at r = 0.1, 0.3, 0.5, 0.7 and 0.9, and the largest gap:

| Model | System | Trained? | r = 0.1 | 0.3 | 0.5 | 0.7 | 0.9 | Largest | §9 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3 8B | **M1** | **yes** | −3.8 | −2.2 | −0.5 | +1.2 | +2.9 | **3.8** | failed |
| Qwen3 8B | B5 | no | +2.5 | +0.7 | −1.1 | −2.9 | −4.7 | 4.7 | (baseline) |
| Qwen3 8B | M5s | no | −4.0 | −0.7 | +2.7 | +6.0 | +9.3 | 9.3 | failed |
| Qwen3 8B | M3a | no | −10.0 | −3.1 | +3.8 | +10.6 | +17.5 | 17.5 | failed |
| Qwen3 8B | M4 | probe only | −10.2 | −3.2 | +3.9 | +11.0 | +18.0 | 18.0 | failed |
| Qwen3 8B | M5u | no | −10.9 | −3.3 | +4.2 | +11.8 | +19.3 | 19.3 | failed |
| Olmo | **M3b** | **yes** | +1.4 | +1.6 | +1.9 | +2.1 | +2.4 | **2.4** | failed |
| Olmo | M5s | no | +0.3 | +0.8 | +1.4 | +2.0 | +2.5 | 2.5 | failed |
| Olmo | B5 | no | +3.5 | +1.7 | −0.2 | −2.0 | −3.8 | 3.8 | (baseline) |
| Olmo | **M3a** | no | −1.1 | +2.9 | +6.9 | +10.9 | +14.9 | 14.9 | **passed** |
| Olmo | M4 | probe only | −3.4 | +2.2 | +7.8 | +13.4 | +19.1 | 19.1 | failed |
| Olmo | M5u | no | −11.3 | −3.3 | +4.7 | +12.7 | +20.7 | 20.7 | failed |

On the plane (a_c, a_w):
- **The trained fixes** sit at B3's end of the trade-off:
  - Qwen3 8B: B3 (75.0, 70.0) and M1 (78.8, 65.3);
  - Olmo: B3 (66.9, 58.1) and M3b (69.4, 59.4).
- **M3a, the one pass,** sits near B1's end on Olmo: (83.8, 55.0) against B1's (85.0, 52.5).

## What it shows

- **Every trained fix is within 4 points of B3's EA at every r:** M1 on Qwen3 8B (3.8 at most), M3b on Olmo (2.4),
  and B3 itself. None landed anywhere else on the plane.
- **The one method to pass is untrained:** M3a on Olmo, a prompted second pass over the model's own blind answer.
- **M3a against M3b on Olmo is the cleanest contrast.**
  - The two share the blind runs and the tool runs (F's amendment 1). Only the second pass differs: prompted (M3a) or
    trained by SFT (M3b).
  - Training moved it from (83.8, 55.0) to (69.4, 59.4). That gave up 14.4 points of a_c for 4.4 of a_w, along the
    trade-off toward B3. It went from passing §9 to failing it (a_c 15.6 below B1's; the gate allows 5).

## What it doesn't show

**In the final text** (Ritik, Dec 27, 18:38): keep the post-hoc definition (the 4-point line, drawn after looking) and the
first two qualifications below.

- **Being near B3's curve isn't special to training.** Untrained systems land there too: M5s on Olmo (within 2.5) and B5
  on Olmo (3.8); B5 on Qwen3 8B is just outside the 4-point line (4.7). What stands out is that no trained fix landed anywhere else.
- **Being prompted isn't enough to pass.** M3a fails on Qwen3 8B, M5 fails on both models, and M4 fails on both.
- **There are few points.** The trained fixes give four (B3 on each model, M1 once, M3b once), on two models, from 80
  questions and one seed. The 4-point line was drawn after looking.
- **It is post hoc.** It isn't one of F's hypotheses. The pre-registered secondary reading near it is H3: systems
  with an extra signal against those without, at r = 0.5, read on the test.
- **M1 on Olmo is unread.** This note doesn't predict it. When it is read, a dated postscript adds it, whatever it
  shows.
- **A question it raises, not tested here:** can training on these targets learn a signal sharper than the base
  model's own confidence? On Qwen3 8B, the frontier note found that self-consistency alone isn't sharp enough to pass
  the gate ([`f_frontier_note.md`](../results/f_frontier_note.md)).

## Postscript, Dec 29: M1's DPO stage added nothing measurable

- **The facts:** M1 is SFT, then DPO. Its DPO stage's validation loss ended at 0.717 on both models (16 validation
  pairs on Qwen3 8B, 5 on Olmo). At the start, where the policy equals its reference, it is ln 2 = 0.693. With so
  few pairs, that is no detectable learning, not getting worse.
- **What it adds here:** M1's point near B3's curve on Qwen3 8B reflects mainly its SFT stage. So the trained fix
  that landed there did so without its preference stage measurably moving it.
- **What it doesn't change:**
  - M1's verdict on Qwen3 8B, read under F's rules, stands.
  - The training check (PLAN §2) applies to runs trained from Dec 29 on.
  - M1 on Olmo is still unread. Its postscript, when it is read, carries the same note.

## Postscript, Dec 31: M1 on Olmo

- **The verdict,** read once on Dec 31 at 20:41 ([`f_validation_m1_olmo.json`](../results/f_validation_m1_olmo.json)):
  failed at validation. a_c 14.4 points below B1's (the gate allows 5); EA −12.5 against B1 at r = 0.9.
- **Where it landed:** (70.6, 56.9) in (a_c, a_w), within 3.3 points of B3's EA at every r (−0.8 to +3.3). So it is
  inside the 4-point line: every trained fix read, B3 on each model, M1 on each model and M3b on Olmo, landed on or near
  B3's curve. It is the one trained fix read after the line was drawn, and the line wasn't a prediction, so this is a
  description that still holds, not a test passed.
- **The DPO note** (Ritik, Dec 29) stands beside it: on Olmo, DPO's validation loss ended at 0.7166 (5e-6, 5 pairs)
  against ln 2 = 0.693. M1's point there reflects mainly its SFT stage.
- **What it doesn't change:** both qualifications (untrained systems land near B3's curve too; prompting alone doesn't
  pass), the post-hoc line, and the thin evidence (80 questions, one seed). H3, the pre-registered reading nearest it,
  is read on the test; on Qwen3 8B no method with an extra signal reached the test, so H3 has no difference there.

