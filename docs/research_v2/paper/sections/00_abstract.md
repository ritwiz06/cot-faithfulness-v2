# 0. Abstract (stub)

**Status:** a draft of the claims, not of the wording. Test numbers are placeholders.

- **The problem:** thinking models follow a tool's wrong answer, and fixes that cut this also cut acceptance of right
  answers (v1).
- **Why tools pull:** in 4 of 5 model settings read, the same wrong hint is adopted 17 to 37 points more often from a
  tool turn than from the user turn (E1, H3). The effect reaches free-form answers (E2-lite: +24 and +48 points). Gemma
  4 reverses it. {{PENDING: E1 on Olmo}}.
- **The fix study:** pre-registered, scored as expected accuracy over the tool's reliability r ∈ [0.1, 0.9], against
  the instruction (B1) and consistency training (B3), with a validation gate.
  - Of eight method-model pairs read, one passed: M3a on Olmo, a prompted blind-first self-check.
  - Every trained fix landed on or near B3's curve (exploratory, post hoc; untrained systems landed there too, and
    prompting alone didn't pass).
  - {{PENDING: M1 on Olmo}}.
- **A dated prediction:** a deferral frontier, written before M1 was trained on Qwen3 8B, said no confidence-based
  deferral could pass there. M1's read confirmed it.
- **The test:** {{TEST: H2, the trade-off's replication on fresh items; H1 for each surviving method}}.
- **Disclosure:** {{PENDING: E5's judges against one human annotator}}.
