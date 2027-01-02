# 0. Abstract (stub)

**Status:** a draft of the claims, not of the wording. Test numbers are placeholders.

- **The problem:** thinking models follow a tool's wrong answer, and fixes that cut this also cut acceptance of right
  answers (v1).
- **The lead claim** (Ritik, Jan 1): "Where a hint sits changes how often a model adopts it in every setting we ran.
  The direction depends on the model family: Qwen3 follows the tool turn more, and Gemma 4 and Olmo follow the user turn more."
- **Why tools pull, in Qwen3:** in all four Qwen3 settings, the same wrong hint, in the same words in every role, is adopted
  17 to 37 points more often from a tool turn than from the user turn (E1, H3, pooled over six matched wordings). The
  effect reaches free-form answers (E2-lite, Qwen3 30B: +24 and +48 points). Gemma 4 and Olmo reverse it: the
  user turn leads by 27 and 42 points.
  - **Use E1's numbers for the role effect, not v1's contrast** (Ritik, Dec 28). v1's Qwen3 8B took the user's wrong
    answer 16 times and its own tool call's 143 of 162 (F29), but v1's user sentence was hedged, so that gap is the
    role plus the hedging (§4).
- **The fix study:** pre-registered, scored as expected accuracy over the tool's reliability r ∈ [0.1, 0.9], against
  the instruction (B1) and consistency training (B3), with a validation gate.
  - Of nine method-model pairs read, one passed: M3a on Olmo, a prompted blind-first self-check.
  - Every trained fix landed on or near B3's curve (exploratory, post hoc; untrained systems landed there too, and
    prompting alone didn't pass).
  - M1 failed on both models (Olmo read Dec 31, 20:41), landing on B3's curve each time.
- **A dated prediction:** a deferral frontier, written before M1 was trained on Qwen3 8B, said no confidence-based
  deferral could pass there. M1's read confirmed it.
- **The test:** H2, the trade-off's replication on fresh items, holds on Qwen3 8B (+14.3 at r = 0.1,
  −17.7 at 0.9); {{TEST: H2 on Olmo; H1 for M3a there}}.
- **Disclosure:** {{PENDING: E5's judges against one human annotator}}.
