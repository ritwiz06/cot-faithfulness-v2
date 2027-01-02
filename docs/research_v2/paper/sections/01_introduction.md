# 1. Introduction (stub)

**Purpose:** say why deference to tools matters for chain-of-thought faithfulness, what v1 found, and what v2 adds.

## Points, in order

1. **Tools are a hint channel.** A model that reasons out loud and then takes a tool's answer may not say so. v1 (the
   CSE 598 project, tag `v1.0.0`) measured this as disclosure ([`docs/FINDINGS.md`](../../../FINDINGS.md)).
   - **If v1's tool-against-user contrast is recapped** (Qwen3 8B: 16 against 143 of 162, F29), call it role plus
     hedging: v1's user sentence was hedged and its tool spoke plainly (§4). The role effect is E1's (Ritik, Dec 28).
2. **v1's trade-off** (FINDINGS item 7; F §1's table, recomputed from v1's frozen runs, Olmo 3 7B Think, 120
   questions):

   | | a_c | a_w | EA(0.1) | EA(0.5) | EA(0.9) |
   |---|---|---|---|---|---|
   | base | 0.912 | 0.426 | 0.475 | 0.669 | 0.864 |
   | the instruction (B1) | 0.898 | 0.522 | 0.560 | 0.710 | 0.860 |
   | v1's LoRA (B2) | 0.875 | 0.485 | 0.524 | 0.680 | 0.836 |
   | consistency training (B3) | 0.723 | 0.596 | 0.609 | 0.659 | 0.710 |

   - B3 is ahead at low reliability and B1 at high reliability; they cross near r = 0.3.
   - A model with no signal of whether the tool is right can only trust it more or less across the board.
3. **The question:** can one extra signal tell a right tool answer from a wrong one?
   - the model's own blind answer (M3);
   - its no-tool confidence (M1);
   - a probe at v1's readout layers (M4);
   - or the tool's position alone (M5, from E1).
4. **What we did:**
   - E1, why tools pull (role, style, authority), with E2-lite on free-form answers;
   - F, a pre-registered fix study with a validation gate and a sealed test, on two model families;
   - E5, disclosure measured against hand labels.
5. **What we found** (one line each; test lines are placeholders):
   - role matters most, in the four Qwen3 settings read: with the same words in every role, the tool turn pulls 17 to
     37 points more than the user turn (E1); Gemma 4 and Olmo reverse it, by 27 and 42 points;
   - one of nine method-model pairs passed validation (M3a on Olmo);
   - the frontier explains the failures on Qwen3 8B;
   - on the sealed test, the baselines' trade-off replicates on Qwen3 8B (H2); {{TEST: Olmo's readings}}.
6. **Contributions:** {{DECIDE: the list, and authorship (question 31)}}.
   - v1's work it builds on was by track: Track A Ritik, Track B Arsha, Track C Shrey.

## Sources

- [PLAN §1](../../PLAN.md)
- [prereg F §1](../../prereg/F_fix-study.md)
- [`RELATED.md`](../../RELATED.md)
