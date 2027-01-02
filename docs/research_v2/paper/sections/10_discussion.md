# 10. Discussion (stub)

**Purpose:** say what the results mean for fixing deference, keeping pre-registered verdicts, exploratory readings and
the writer's interpretation apart.

## Points, to be written after the test

1. **Why fixes trade.** A fix needs a signal that separates right tool answers from wrong ones.
   - The frontier shows the model's own self-consistency isn't sharp enough on Qwen3 8B, even with 10 samples (§6).
   - M4's probe separates the runs (AUROC 0.89 and 0.81), but the fix it gates lands near M3a only on Qwen3 8B; on Olmo it trusts
     the tool more and fails where M3a passes (§5).
2. **Where the gate is hard.** §9 asks for about B1's a_c and B3's a_w at once.
   - On Qwen3 8B the two baselines are 19 points of a_w apart, so no system read comes close.
   - On Olmo they are 6 apart, and M3a passes.
   - The difficulty of beating the trade-off depends on how far apart its ends are.
3. **Trained against prompted (exploratory):** every trained fix read so far landed on or near B3's curve, and the
   only pass is prompted.
   - Training M3's second pass moved it from passing to failing on Olmo
     ([`../exploratory_trained_vs_prompted.md`](../exploratory_trained_vs_prompted.md)).
   - Present it as a pattern to test, not a finding. M1 on Olmo, read Dec 31 after the line was drawn, landed inside
     it too (3.3 points at most) and failed; the note's dated postscript adds it.
   - **Keep, in the final text** (Ritik, Dec 27): the post-hoc definition (within 4 points of B3's EA, a line drawn
     after looking) and both qualifications: untrained systems land near B3's curve too, and prompting alone doesn't
     pass.
4. **What tools pull means for deployment:**
   - position matters most (E1, E2-lite), and wording or claimed authority little in the Qwen settings (Gemma 4's style effect is −17.5);
   - demoting the tool's reply (M5) moved adoption but didn't pass §9;
   - Olmo's channel split runs opposite to Qwen3 8B's, so a fix by position isn't portable.
5. **The test:** H2 replicated on Qwen3 8B; {{TEST: whether it does on Olmo, and whether M3a's validation result held there}}.
6. **Disclosure:** {{PENDING: E5}}. Whether fixes that change answers also change what the answer says about the tool.

## For the writer

- **Keep every exploratory reading labelled in the text,** as in the notes.
- **Don't let the exploratory note's pattern become a claim** unless the test or a later study tests it.
