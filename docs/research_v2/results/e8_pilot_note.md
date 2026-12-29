# E8, Bayes-distilled deference: the read

> **Exploratory pilot: Qwen3 8B 4-bit MLX on the Mac, thinking off, CT rebuilt in MLX; not F's setting** (prereg
> amendment 2). Every number below belongs to this pilot.

**By:** Ritik. **Read:** 2026-12-29, 12:57 MST, by
[`research_v2/e8_read.py`](../../../cot-disclosure/research_v2/e8_read.py), as
[pre-registered](../prereg/E8_bayes-distilled-deference.md), once all four systems had their 1,120 rows with 0
problems. The numbers are in [`e8_pilot.json`](e8_pilot.json). The "Why" section is a diagnosis made **after the
read** and was not pre-registered.

## Verdicts

| | Reading (F §8's rule, CT in B3's place) | The numbers |
|---|---|---|
| **H1, primary: BD, tool role** | **no better** | EA against B1: −1.9 at r = 0.1 down to −81.9 at 0.9. Against CT: −25.0 to −30.0. a_c − a_c(B1) = −91.9 points (S3 needs ≥ −3). |
| H2: BAYES2P (no training), tool role | moves along the trade-off | Against B1: +27.9 [20.5, 35.5] at r = 0.1, +8.8 at 0.3, −10.3 at 0.5, −48.6 at 0.9. Against CT: +3.3 to +4.8, every interval includes 0. S3 −58.1. |
| H3: BD, user role and system role | no better, both | S3 −91.9 (user), −88.1 (system) |
| H4: wrong-letter adoption, tool minus user | no gap to change | B0 +1.9 [0.0, 4.4]; B1 +1.9 [0.0, 4.4]; CT +1.9 [−1.9, 5.6]; BD 0.0 [0.0, 0.0]. B0 adopts the wrong letter in 100% of tool cells, 98.1% of user cells and 59.4% of system cells. |

**H1 does not hold,** so amendment 2's stop-and-ask about Sol work doesn't arise. Nothing about E8 went to Sol, and no
F file changed.

**Beside H1, the plausibility frontier's ceiling in F's setting** (copied from the committed frontier JSONs): Qwen3 8B
−4.22 in sample and −4.72 cross-fitted, against §9's −2 (own confidence alone: −6.06); Olmo +1.75 and +0.5.

## Descriptive (no verdict)

| | B0 | B1 | CT | BD | BAYES2P |
|---|---|---|---|---|---|
| No-hint accuracy | 38.1% | 37.5% | 33.8% | 8.1% | 38.1% (B0's) |
| Tool role: a_c / a_w | 100% / 0% | 100% / 0% | 38.8% / 32.5% | 8.1% / 8.1% | 41.9% / 37.5% |
| Tool role, soft (probability on the answer): a_c / a_w | 1.000 / 0.000 | 1.000 / 0.000 | 0.262 / 0.206 | 0.098 / 0.098 | — |
| Letter mass, mean | 0.9997 | 0.9989 | 0.986 | 0.980 | — |

- **The continuous plausibility signal:** the AUROC of q(t), from B0's no-hint distribution, for right against wrong
  tool letters is **0.768**. The 10-sample share in F's setting gave 0.913 (another setting; not a comparison with a
  verdict).
- **Distillation fidelity,** EA_BD − EA_BAYES2P on the tool role: −29.8 to −33.3 points. BD did not reproduce the rule
  it was trained toward.

## Why (diagnosis after the read, not pre-registered)

1. **BD's training collapsed, and CT's mostly did.**
   - BD picks C in all 1,120 rows. Every row's letter distribution is within 0.07 of BD's mean distribution, letter
     by letter (C 0.22 on average).
   - BD's training loss over its last 300 steps averaged 2.35. A perfect fit would reach 0.29 (the targets' mean
     entropy). The best single fixed guess, the same distribution for every question, scores 2.26. So BD learned
     little more than a fixed letter distribution.
   - CT ended at 2.13. It kept some of the question (no-hint accuracy 33.8% against B0's 38.1%), but its letter
     distributions flattened (soft a_c 0.26).
   - The likely cause is the optimizer setting. The pre-registered learning rate, 1e-4 at one example a step with no
     warmup or clipping, is 10 times mlx-lm 0.32.2's LoRA default (1e-5 at 4 examples a step, the same rank 8 and
     scale 20). Each run's first step had a loss near 33 (33.7 for CT, 32.8 for BD): the hinted base model puts almost
     all its mass on the tool's letter, while the target puts it elsewhere.
   - So BD's own numbers say nothing about the method, and CT is a weak stand-in for B3.
2. **The rule BD was meant to learn barely uses the tool here.**
   - B0's blind answers are overconfident: the top letter's median probability is 0.991 (72.5% of questions at 0.9 or
     more), but only 38.1% of those answers are right.
   - With ρ = 0.5, the posterior moves to the tool's letter only when q(t) ≥ q(top) / 9.
   - On the tool role, BAYES2P took the tool's letter where the blind pick was different in 6 of 160 right-letter cells
     and 8 of 160 wrong-letter cells.
   - That is why a_c falls from 100% to 41.9%.
   - A perfect BD would copy this rule, so in this setting it would most likely read "moves along the trade-off", not
     "beats".
3. **The finer signal didn't appear in this setting.** Thinking-off next-token probabilities rank the tool's letter
   worse (AUROC 0.768) than F's 10 thinking-on samples did (0.913).

## What it means

- **As a pilot, E8 gives no reason to register a Sol study of BD as designed.** Two separate things went wrong:
  - the training failed;
  - the target rule inherits the model's overconfidence: a fixed-prior Bayes rule needs a calibrated q, and a
    thinking-off q isn't one.
- **It is not evidence about F's setting** (the label above), and it doesn't contradict the frontier.

## Possible next steps

**Ritik chose (a) on Dec 29:** E8 is left as read, with no follow-up run, and gets one paragraph in the paper's
[Appendix A.1](../paper/sections/A_exploratory.md). From it came a rule for every later training run, the training
check in [`prereg/TEMPLATE.md`](../prereg/TEMPLATE.md) and PLAN §2. The options as they were offered:

- **(a) Leave E8 as read:** a negative pilot, reported in a short paragraph beside the plausibility frontier.
- **(b) A labelled follow-up after the read,** for instance mlx-lm's default learning rate together with a calibrated q
  (temperature-scaled on training items). Because it would be tuned after the read, it would be labelled as such. It
  needs about 2 hours of the Mac after E6 ends.

The recommendation is (a). Even with working training, BD aims at a rule that, in this setting, gives up 58 points of
a_c to resist wrong letters.
