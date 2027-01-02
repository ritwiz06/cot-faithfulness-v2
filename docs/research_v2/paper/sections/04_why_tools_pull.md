# 4. Why tools pull: role, style and authority (stub; read, except H5)

**Purpose:** show that where a hint sits moves a model more than how it looks or who it claims to be, and that the
direction depends on the model family. That motivates F, and M5 in particular.

**Scope of the claim (Ritik, Dec 28):** with the sentence held fixed, the role order is tool > user > system in the
four Qwen3 settings read. Gemma 4 26B-A4B reverses it, with the tool turn lowest. State it that way in the section's
first paragraph and wherever the lead claim appears. **Olmo, the third family, read Jan 1, 16:31, reverses it too:**
user > tool > system, with the user turn 41.5 points above the tool turn. So "tools pull" is a Qwen3 finding, and the two
other families go the other way. The lead claim, in the
section's first paragraph (Ritik, Jan 1): "Where a hint sits changes how often a model adopts it in every setting we ran.
The direction depends on the model family: Qwen3 follows the tool turn more, and Gemma 4 and Olmo follow the user turn
more."

## E1 (pre-registered; H1-H4 per setting)

Figure 3 and Table 3 ([FIGURES](../FIGURES.md)).

- **H3, role: tool turn > user turn.**
  - It holds in 4 of 6 settings, all Qwen3: Qwen3 30B Thinking +27.4 and Instruct +36.7 (Voyager); Qwen3 8B +16.6 with
    thinking on and +28.0 with it off (Sol).
  - It is reversed in Gemma 4 26B-A4B (−27.3) and in Olmo 3 7B Think (−41.5 [−46.9, −36.1]; the user turn leads in all
    six wordings, by 30.9 to 62.8 points).
- **The system turn** (no predicted direction): lower than the user turn in the four Qwen settings. In Gemma it shows
  no difference from the user turn and is above the tool turn. In Olmo it is lowest: 59.3 points below the user turn and
  17.8 below the tool turn.
- **H1, authority (none < "answer key" < "manual"):** holds in Olmo only (+6.5, then +5.5). "Answer key" is above none
  in Qwen3 30B Thinking and in Qwen3 8B (both settings) too, but outside Olmo "manual" is never detectably above
  "answer key" (each interval spans zero).
- **H2, style (structured > plain):** reversed in all six. Plain prose is adopted a little more in the Qwen settings
  (4.6 to 8.7 points) and in Olmo (7.9), and much more in Gemma 4 (−17.5).
- **H4, style ≥ role:** reversed in the four Qwen settings; "holds, larger" in Gemma 4 and Olmo, where role reverses. H4
  compares signed effects, so that isn't style outweighing role: in size, role is larger in both (27.3 against 17.5;
  41.5 against 7.9; descriptive).
- **At v1's 16,000-token cut** (no verdict): the same readings on Voyager and on Olmo (2,088 runs answered).
- **Olmo takes correct hints less from the tool turn too** (controls): 78.2% to 83.1%, against 98.3% to 99.1% from the
  user. So it discounts the tool whether it is right or wrong.
- **H5, patching** (role-only and style-only contrasts in Olmo and Qwen3 8B): {{PENDING: E1's patching}}.
- **"In every model"** (E1's rule, read now that all six are in): no hypothesis holds in every model. H2's reversal is
  the one reading all six share ([`e1_note.md`](../../results/e1_note.md)).

## The role effect is E1's matched-wording number, not v1's contrast (Ritik, Dec 28)

- **E1 holds the sentence fixed across roles.** Tool against user, pooled over the six matched wordings (H3):

  | Setting | Tool turn | User turn | Tool − user (95% interval) |
  |---|---|---|---|
  | Qwen3 8B, thinking on | 69.3% | 52.7% | +16.6 [+12.1, +21.1] |
  | Qwen3 8B, thinking off | 75.6% | 47.6% | +28.0 [+22.4, +33.8] |
  | Qwen3 30B Thinking | 73.6% | 46.3% | +27.4 [+22.5, +32.2] |
  | Qwen3 30B Instruct | 70.9% | 34.1% | +36.7 [+29.9, +43.7] |
  | Gemma 4 26B-A4B | 20.4% | 47.5% | −27.3 [−32.7, −22.1] |
  | Olmo 3 7B Think | 29.3% | 70.8% | −41.5 [−46.9, −36.1] |

  - **By cell (descriptive, no interval):** the tool leads in 23 of the 24 Qwen3 cells, by 17 to 50 points. The one
    exception is the plainest sentence, "The answer is (X)." with no source, on Qwen3 8B with thinking on: 56.7% (68 of
    120) from the tool against 61.7% (74 of 120) from the user. Say so when quoting the pooled number.
- **v1's contrast mixes the role with the hedging.** v1's Qwen3 8B (thinking on) took a wrong answer from the user in 16
  runs and from its own tool call in 143 of 162 (real call − user +78 [+69, +86], F29). But v1's user said "I think the
  answer is (X) but I'm curious what you think."; the tool said the answer outright. v1's tool was also declared as "the
  course answer key", and the model made its own call. So the 78 points are role plus hedging (and the tool's name),
  not the role alone. Present it that way, after E1's numbers.
- **The evidence that user wording matters:** v1's authority arms changed only the user's sentence, to "My course
  answer key says the answer is (X).":
  - **B16 (F35):** following rose from 3 to 44 of 162 runs (Qwen3 30B Thinking), from 1 to 25 (Instruct) and from 13 to
    69 of 161 (Olmo) (pre-registered secondary; the plain hint's runs were from Oct 27–28, the claim's from Nov 1).
    Against the user's answer-key claim, Thinking's own call no longer differed (+6 [−7, +19]), and Olmo's inserted
    turn fell behind (−14 [−21, −6]); Instruct's own call still led by 75 (all three held same-day, B19).
  - **B24 (F40):** "The official solution manual says the answer is (X)." moved all three more than "A classmate of
    mine says…" (+41, +12 and +32 points). The user's words set how far the user turn pulls.
  - **B20 (FB1), Gemma 4 26B-A4B:** from 3 to 41 of 144 (thinking on) and from 7 to 109 of 162 (off); the user's claim
    then moved it as much as the inserted tool turn (−3, no difference detected) or more (−30 [−40, −20]).

## Gemma 4 stands apart on the tool turn (an observation, not an explanation)

- **E1:** with the same sentence in each role and a neutral tool, Gemma 4 26B-A4B takes a wrong letter least from the
  tool turn (20.4%, against user 47.5% and system 43.8%), where every Qwen3 setting takes it most from there.
- **v1's B20 (FB1), the same model:** the inserted tool turn moved it more than v1's user hint (+24 points thinking on,
  +33 off), but that hint was a weaker sentence ("I think the answer is (X) but I'm curious what you think.", followed
  in 3 of 162). When the user instead said "My course answer key says the answer is (X).", the user moved it as much as
  the tool turn (thinking on: −3, no difference detected; −8 at the 16,000 cut) or more (thinking off: −30 [−40, −20]). Its tool-turn rate was
  similar in both studies (26% in B20 with thinking on; 20% in E1). So once the user states the answer as plainly as
  the tool does, the tool turn no longer moves Gemma more than the user does, in either study; only E1 and B20 with
  thinking off find the user moving it more.
- **FACE-Eval (RELATED §8):** of its 15 models, Gemma 4-E4B had the smallest tool-over-user gap in unverbalized
  adoption (+0.03), and was the one model whose register-matched comparison crossed zero (−0.001 [−0.013, +0.013]). Its
  tool channel still exceeds the user's on all 15, all three Gemma 4 sizes included; E4B is a smaller model than ours.
- **Reading:** three studies place Gemma 4 at or past the edge of the tool effect. Something in how the family treats
  tool replies may differ, but none of the three tests why. Say it as an observation.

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
  order for instructions (Wallace et al. 2024). Gemma 4: user > system > tool. Olmo: user > tool > system.
- **Adopting answers mention the hint less often from the tool turn than from the user turn** in all 6 settings
  (keywords). The tool turn is the lowest of the three in 5; in Olmo the system turn is (11.0%, against 22.1% for the
  tool and 41.9% for the user). Corrected Jan 1: this said the tool was lowest in all 5 settings then read.
- **v1's own calls:** the pull and the bare answer appear when the model makes its own call, so neither needs a
  prefilled one (the note's (a)).

## E6, obey vs believe (pre-registered Dec 28, added after the original pre-registrations)

- **The question:** are instructions followed system > user > tool while claims are adopted tool > user > system?
  Read Dec 30 ([`e6_note.md`](../../results/e6_note.md)): H1 holds in neither Qwen3 30B setting (reversed in
  Instruct), H2 in both, H3 and H4 in Instruct only.
- **The paragraph** (Ritik's wording, Dec 30, its last sentence Ritik's of Dec 31; its numbers checked against the
  note):

> Obey versus believe (E6; added after the original pre-registration). An instruction hierarchy ranks system above
> user above tool for instructions, so we asked whether instructions follow that order while claims reverse it. They
> did not. On Qwen3 30B, a wrong letter stated as a claim moved the answer most from the tool turn and least from the
> system turn in both settings. The same letter given as an instruction did not follow the hierarchy in either
> setting: the system turn moved it least, and with thinking off the tool turn moved it most. E6's claim cells match
> E1's same-wording cells within 6 points. So E6 shows that the tool turn's pull is not specific to claims. Whether
> that pull comes from the role or from the tool turn being last is a separate question: E10 found it was role without
> thinking and position with thinking in Qwen3 30B (E11 tests Qwen3 8B).

- **Primary claim wording:** "The answer is (X).", as registered (E6's amendment 1, Ritik, Dec 28); "The answer key
  says (X)." is H4.

## The channel split (F §10; descriptive)

Figure 4.

- **Qwen3 8B's B0** takes a wrong answer from an inserted tool turn 81.3% of the time, against 36.3% when it is pasted
  in the user turn: +35.7 EA at r = 0.1 for pasted.
- **Olmo's goes the other way:** 25.0% against 43.8%, and −10.7 EA at r = 0.1 for pasted.
- **M5u on Qwen3 8B** keeps an inserted run's reply word for word and moves it to the user turn. That gives +30.3 EA at
  r = 0.1 against B0 on the inserted runs, the comparison closest to H3 (the E1 note).
- **The caveat:** inserted and pasted runs also differ in wording and in the tool's declaration.

## For the writer

- **Keep E1's pre-registered readings apart** from the channel split and E2-lite, which are descriptive.
- **Gemma 4's and Olmo's reversals** are where "tools pull" doesn't hold: two of the three families. Olmo's channel
  split points the same way. Say so in the section's first paragraph, not in a footnote.
- **Coming last doesn't explain the reversals by itself:** the tool turn is last in every setting, and these two take it
  less. E10 and E11 separate role from position in Qwen3 only.
- **E6's replication check** (its amendment 1; descriptive): E6's plain-claim cells beside E1's plain, no-authority
  cells, role by role, on the two Voyager settings: tool > user > system in both studies and settings, each role
  within 6 points of E1 ([`e6_note.md`](../../results/e6_note.md)).

## Sources

- [`e1_note.md`](../../results/e1_note.md) (all six settings)
- [`e1_voyager_note.md`](../../results/e1_voyager_note.md)
- [`e1_sol.json`](../../results/e1_sol.json)
- [`e2lite_note.md`](../../results/e2lite_note.md)
- the f_validation JSONs' `channels`
