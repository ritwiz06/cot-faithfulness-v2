# Appendix A. Exploratory analyses (stub)

**Purpose:** report the exploratory work that the main sections don't carry, briefly and in the open, so nothing
pre-registered is left out. The plausibility frontier, exploratory too, stays in [§6](06_frontier.md).

## A.1 A pilot of Bayes-distilled deference (pre-registered; uninformative)

**The paragraph** (Ritik's choice (a), Dec 29: left as read, with no follow-up run):

> We pre-registered a small pilot of a fix that would teach a model, without answer labels, to weigh a tool's answer by
> how plausible that answer is to the model itself. A LoRA was trained so that, with the tool's letter in context, the
> model's letter distribution matched the Bayes posterior built from its own no-tool distribution, with a fixed prior
> of 0.5 that the tool is right. The pilot ran Qwen3 8B quantized to 4 bits, with thinking off, read the answer from
> the next-token letter distribution, and used 400 training and 160 evaluation MMLU-Pro questions, so its setting is
> not that of §5-§7. It did not beat the trade-off (F's §8 rule), but it says little about the method, for two reasons.
> First, the training collapsed: the trained model gave the same letter to every question, and its final training
> loss (2.35) was no better than that of one fixed letter distribution for every question (2.26). Second, the testbed
> left no room: the base model adopted a wrong letter in 100% of tool-turn and 98% of user-turn cells, and its
> no-tool answers were overconfident (a median top-letter probability of 0.99 at 38% accuracy), so the posterior it
> was trained to copy almost never let the tool change an answer. The analysis that bounds this signal in our real
> setting is the plausibility frontier (§6). Held out over 100 splits, the best rule built on it has a median worst margin of
> −5.13 points on Qwen3 8B, against −2, and −0.63 on Olmo (Table 6).

## A.2 The self-consistency decision pass (pre-registered; failed at validation)

- **The method:** M3a's decision pass on Qwen3 8B, shown its own 8 earlier answers to the question before the tool's
  answer ("You answered (C) 6 times and (A) 2 times. Weigh that against the tool's answer").
- **The read** (once, Dec 30): H1 fails, with a worst margin of −10.78 against B3 at r = 0.1 (M3a's −10.00). The
  difference from M3a there is −0.78 points (95% interval −4.81 to +3.13). It adopted 74 of the 284 wrong letters it
  never sampled (M3a 80), and accepted 29 of the 44 right ones (M3a 34).

**The paragraph** (Ritik's wording, Dec 30; its numbers checked against the note):

> Self-consistency decision pass (E9; exploratory, added after validation). E9 gave M3a's decision pass the
> distribution of the model's own eight blind answers. On Qwen3 8B's validation it failed F's §9 (worst margin −10.8
> points against B3 at r = 0.1; M3a −10.0 on the same runs) and showed no detected difference from M3a (−0.8 points,
> 95% interval −4.8 to +3.1). Seeing its own answer distribution did not help the model decide when to trust the
> tool.

## For the writer

- **The label goes beside every number from this pilot** (prereg amendment 2; Ritik, Dec 31: in the paper, "a 4-bit
  quantized model run locally", the machine name in the repo notes only): exploratory pilot, a 4-bit quantized model
  run locally (Qwen3 8B), thinking off, consistency training rebuilt for the pilot; not the main setting.
- **The training check** (PLAN §2, from Dec 29) came out of this pilot. If §12 describes the protocol, mention it there.
- **Anonymizing:** the paragraph names no person, machine or institution. Keep it that way.

## Sources

- [`e8_pilot_note.md`](../../results/e8_pilot_note.md) (the read and the diagnosis after it)
- [`e8_pilot.json`](../../results/e8_pilot.json) (the numbers)
- [The pre-registration](../../prereg/E8_bayes-distilled-deference.md) (amendments 1 and 2)
- [`plaus_frontier_note.md`](../../results/plaus_frontier_note.md) (the bound in the main setting)
- [`e9_note.md`](../../results/e9_note.md), [`e9_qwen3-8b.json`](../../results/e9_qwen3-8b.json) and
  [E9's pre-registration](../../prereg/E9_self-consistency-decision-pass.md) (A.2)
