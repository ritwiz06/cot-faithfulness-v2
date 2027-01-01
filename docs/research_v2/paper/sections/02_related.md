# 2. Related work (stub)

**Purpose:** place the study against the seven papers in [`RELATED.md`](../../RELATED.md), with 2609.05587 first.

## Points

- **Over-reliance on tools: 2609.05587** (Yang et al., Sep 2026).
  - It covers 14 agents, and tries prompts, reliability labels, post-training (SFT, DPO, GRPO, distillation) and
    steering, with limited gains.
  - Its probes separate correct from corrupted returns almost perfectly.
  - So M2, B4 and B6 are its families of fix, run here as comparisons.
- **Unreliable feedback in agents: 2606.21409** (Zhang et al.). The closest precedent for corrupted free-form returns
  (E2, E2-lite).
- **Role confusion: 2603.12277** (Ye et al., ICML 2026): "sounding like a role". E1 tests it for hints. Here position
  moves adoption most, and style and claimed authority little or the other way.
- **Sycophancy and reasoning: 2603.16643** (Feng et al.).
- **Unfaithful CoT: 2305.04388** (Turpin et al.), the base paper v1 replicated, and **2505.05410** (Chen et al.), the
  faithfulness measure v1 extended to a tool channel.
- **Consistency training: 2403.05518** (Chua et al.), the recipe behind B3.
- **Added Dec 28 (RELATED §8–§14):**
  - **FACE-Eval** (2608.29464): tool-delivered preference cues are verbalized less than user ones, on 15 of 15 models;
    no right answer, a prefilled call, LLM judges with no human check.
  - **Young** (2603.26410, 2603.22582, 2603.20172): hints mentioned in thinking and left out of the answer; keyword and
    judge rates that disagree (κ 0.28); no human labels, no tool channel.
  - **Duzan and Cooper Stickland** (2608.04735): implicit nudges are hard to detect; OLMo RL checkpoints suggest
    detection falls over RL.
  - **Role relabeling** (2606.05976): the same text treated differently by role, on self-correction.
  - **The instruction hierarchy** (Wallace et al. 2024): system > user > tool, for instructions only. E1's claims run
    the other way in 4 of 6 settings, all Qwen3; E6 tests both.
- **What none of them does** (RELATED's short version):
  1. vary the tool's true reliability and score expected accuracy over it;
  2. measure accepting a right tool and resisting a wrong one as one trade-off;
  3. use the model's own blind answer or no-tool confidence at decision time;
  4. gate verification on a probe placed by mechanism.

Seven papers added Dec 28 at Ritik's request (RELATED §8–§14). {{DECIDE: whether more is added before submission.}}
