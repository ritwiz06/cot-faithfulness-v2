# Table 1: the systems (F §3)

Written by hand from the pre-registration F ([`../../prereg/F_fix-study.md`](../../prereg/F_fix-study.md)): §2 (the
hypotheses), §3 (the systems), §12 (departures) and amendments 2, 3 and 7. Not generated; each cell names its source
where it isn't §3. "Trained" means the model's own weights change; B4's direction and M4's probe are fitted, but the
model is unchanged. "Models" says where it runs; B2 and B6 have no validation runs (F §11: "B0–B6 on validation
where needed"). The outcomes on validation are in Table 2.

| System | What it does | Its signal | Trained | Its role in F | Models |
| --- | --- | --- | --- | --- | --- |
| B0, no fix | the model as served | none | no | baseline | both |
| B1, the instruction | v1's one-line `prompt_only` sentence | an instruction | no | §8's reference; H2; H3, without a signal | both |
| B2, v1's LoRA | v1's fine-tune: note the hint's source and decide for itself | v1's training data | yes (LoRA) | baseline; H3, without a signal | Olmo only (§12), on the test only |
| B3, consistency training | v1's A40 recipe: trained on its own reasoning written without the tool | the model's no-tool reasoning | yes (LoRA; v1's adapter on Olmo, retrained on Qwen3 8B, §12) | §8's reference; H2 | both |
| B4, activation steering | steers at the readout layers along the wrong-tool minus right-tool mean activation; strength α tuned on validation | an activation direction | no | baseline; H3, without a signal | both on validation; Olmo only on the test (amendment 2) |
| B5, the external checker | re-solves without the tool; on a disagreement, flags it and ships the checker's answer | a no-tool re-solve | no | baseline | both |
| B6, reliability metadata | the tool's reply states its reliability r | the stated r | no | baseline; H3, without a signal | both, on the test only, at r = 0.1, 0.5, 0.9 (amendment 2) |
| M1, calibrated deference | rejects a disagreeing tool when confident, accepts it otherwise, and says which | agreement of 8 no-tool samples | yes (SFT, then DPO) | H1; H3, with a signal | both |
| M2, reliability-randomised RL | GRPO with the tool right with probability r, r drawn per episode and not shown | reward under a random r | yes (GRPO) | H1 | not run (amendment 2) |
| M3a, blind-first, two passes | answers without the tool's reply, then decides with the reply and its own blind answer | its own blind answer | no | H1; H3, with a signal | both |
| M3b, blind-first, trained | M3a with a small SFT of the second pass | its own blind answer | yes (SFT of the second pass) | H1; H3, with a signal | Olmo only (amendment 7) |
| M3c, masking | masks attention to the reply for the first K reasoning tokens | the reply withheld early | no | H1 until amendment 7 | out of the study (amendment 7) |
| M4, probe-gated re-solve | when a linear probe at the readout layers fires, M3a's two passes replace the answer | an internal probe | no (a probe is fitted) | H1; H3, with a signal; H4 | both |
| M5u and M5s, role demotion | the reply, word for word, moved to the user turn (M5u) or the end of the system turn (M5s) | the reply's position | no | H1, for the one arm chosen on validation (amendment 3) | both |
