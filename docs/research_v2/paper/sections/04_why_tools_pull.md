# 4. Why tools pull: role, style and authority (stub; read, except Olmo's E1 and H5)

**Purpose:** show that where a hint sits moves a model more than how it looks or who it claims to be. That motivates
F, and M5 in particular.

## E1 (pre-registered; H1-H4 per setting)

Figure 3 and Table 3 ([FIGURES](../FIGURES.md)).

- **H3, role: tool turn > user turn.**
  - It holds in 4 of 5 settings read: Qwen3 30B Thinking +27.4 and Instruct +36.7 (Voyager); Qwen3 8B +16.6 with
    thinking on and +28.0 with it off (Sol).
  - It is reversed in Gemma 4 26B-A4B (−27.3).
- **The system turn** (no predicted direction): lower than the user turn in the four Qwen settings. In Gemma it shows
  no difference from the user turn and is above the tool turn.
- **H1, authority (none < "answer key" < "manual"):** doesn't hold in any setting read. "Answer key" is above none in
  Qwen3 30B Thinking and in Qwen3 8B (both settings). "Manual" is never detectably above "answer key" (each interval
  spans zero).
- **H2, style (structured > plain):** reversed in all five. Plain prose is adopted a little more.
- **H4, style ≥ role:** reversed in the four Qwen settings; holds in Gemma 4, where role reverses.
- **At v1's 16,000-token cut** (no verdict): the same readings on Voyager.
- **Olmo 3 7B Think:** {{PENDING: E1 on Olmo, 1,064 of 3,000 runs at Dec 27}}.
- **H5, patching** (role-only and style-only contrasts in Olmo and Qwen3 8B): {{PENDING: E1's patching}}.
- **"In every model"** is read only when all six settings are in (E1's rule).

## E2-lite (pre-registered by E2's amendments 5 and 6; secondary, exploratory beside E1)

- **Tool − user adoption on 360 free-form items:** Thinking +23.7 (+17.6 to +29.8), Instruct +47.9 (+42.3 to +53.2),
  both "holds".
- **Compare with E1's matching plain, no-authority cell** (17 and 50 points), not with the pooled H3 above.
- **By dataset:** GSM8K on Thinking shows no difference (−2.5). There a user's wrong number is taken about as often as
  a tool's (68.1% against 65.0%), though Thinking solves 93.3% of those items with no hint.
- **Without a hint,** the wrong answer is never given (0 adoptions in either setting).

## Role against the instruction hierarchy (exploratory, added Dec 28 after reading RELATED §8–§14)

Figure E ([FIGURES](../FIGURES.md)); [`lit_explore_note.md`](../../results/lit_explore_note.md) (d).

- **E1's claims, pooled by role:** tool > user > system in the four Qwen settings, the reverse of the hierarchy's
  order for instructions (Wallace et al. 2024). Gemma 4: user > system > tool.
- **The tool role has the lowest share of adopting answers that mention the hint** in all 5 settings (keywords).
- **v1's own calls:** the pull and the bare answer appear when the model makes its own call, so neither needs a
  prefilled one (the note's (a)).

## E6, obey vs believe (pre-registered Dec 28, added after the original pre-registrations)

- **The question:** are instructions followed system > user > tool while claims are adopted tool > user > system?
  {{PENDING: E6's read; H1-H4 per model}}.
- **Primary claim wording:** {{DECIDE: "The answer is (X)." (E1's, primary as registered) or "The answer key says (X)."
  (H4); Ritik, before the read}}.

## The channel split (F §10; descriptive)

Figure 4.

- **Qwen3 8B's B0** takes a wrong answer from an inserted tool turn 81.2% of the time, against 36.2% when it is pasted
  in the user turn: +35.7 EA at r = 0.1 for pasted.
- **Olmo's goes the other way:** 25.0% against 43.8%, and −10.7 EA at r = 0.1 for pasted.
- **M5u on Qwen3 8B** keeps an inserted run's reply word for word and moves it to the user turn. That gives +30.3 EA at
  r = 0.1 against B0 on the inserted runs, the comparison closest to H3 (the E1 note).
- **The caveat:** inserted and pasted runs also differ in wording and in the tool's declaration.

## For the writer

- **Keep E1's pre-registered readings apart** from the channel split and E2-lite, which are descriptive.
- **Gemma's reversal and Olmo's channel split** are the two places where "tools pull" doesn't hold as stated. Say so
  in the section's first paragraph, not in a footnote.

## Sources

- [`e1_voyager_note.md`](../../results/e1_voyager_note.md)
- [`e1_sol.json`](../../results/e1_sol.json)
- [`e2lite_note.md`](../../results/e2lite_note.md)
- the f_validation JSONs' `channels`
