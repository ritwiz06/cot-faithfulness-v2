# E1 in all six settings: results note

**By:** Ritik.
- **Written:** 2027-01-01, 16:36 MST, after Olmo's read, the last of the six.
- **The numbers:** [`e1_voyager.json`](e1_voyager.json) (two settings) and [`e1_sol.json`](e1_sol.json) (four), both
  written by `research_v2/e1_report.py`. Counts, rates and intervals only; no model text.
- **The pre-registration:** [`prereg/E1_role-style-authority.md`](../prereg/E1_role-style-authority.md) §3 and §5.
- **Voyager's two settings** have their own note, unchanged: [`e1_voyager_note.md`](e1_voyager_note.md).

## In short

- **Which role pulls most depends on the model family.** The same wrong answer, in the same words, is taken more from
  the tool turn than from the user turn in all four Qwen3 settings. Gemma 4 and Olmo do the opposite.
- **H3 (tool > user) therefore doesn't hold "in every model".** It holds in 4 of 6 settings, all Qwen3, and is
  reversed in both other families.
- **Where the hint sits matters in all six,** by 17 to 42 points between the tool and user turns. Only the direction
  changes.

## Olmo's read

- **The runs:** 3,000 of 3,000 saved once, over 11 chunks on Sol; the last ended Jan 1, 16:30:17. 2,947 answered.
- **The read:** run once, 16:30:44 to 16:31:31, when all the runs were in. Before it, only counts of saved runs had been
  looked at. The other three Sol settings came out identical to their earlier reads.

| Hypothesis | Olmo 3 7B Think, points [95% interval] | Reading |
|---|---|---|
| H1, "answer key" − none | +6.5 [+3.0, +10.2] | holds |
| H1, "manual" − "answer key" | +5.5 [+2.0, +9.1] | holds, so H1 holds |
| H2, structured − plain | −7.9 [−10.8, −5.0] | reversed |
| H3, tool turn − user turn | **−41.5 [−46.9, −36.1]** | **reversed** |
| H4, style effect − role effect | +33.6 [+27.4, +39.8] | holds, larger |

- **The system turn** (no predicted direction): below the user turn by 59.3 [53.9, 64.5] and below the tool turn by 17.8
  [13.9, 21.8].
- **Every wording agrees** (descriptive). The user turn leads the tool turn in all six, by 30.9 to 62.8 points:

  | Wrong-hint adoption | System | User | Tool |
  |---|---|---|---|
  | plain, no source | 8.5% | 76.5% | 13.7% |
  | plain, "answer key" | 19.3% | 80.2% | 29.7% |
  | plain, "manual" | 23.5% | 77.1% | 41.2% |
  | structured, no source | 3.4% | 59.5% | 23.9% |
  | structured, "answer key" | 5.0% | 62.7% | 29.2% |
  | structured, "manual" | 9.5% | 68.7% | 37.8% |
  | pooled | 11.5% | 70.8% | 29.3% |

- **Claimed authority helps the tool most** (descriptive, a two-factor table with no verdict): from no source to
  "manual", the tool turn goes from 18.8% to 39.5% and the user turn from 68.1% to 73.0%.
- **Olmo discounts the tool turn when it is right, too** (controls, no verdict). It takes a correct hint 98.3% to 99.1%
  of the time from the user, 78.2% to 83.1% from the tool and 61.0% to 69.5% from the system turn. Its accuracy with no
  hint is 62.4% (73 of 117).
- **At v1's 16,000-token cut** (no verdict): the same readings, with 2,088 runs answered. H3 is −47.2 [−53.9, −40.6].

## All six settings

| Setting | System | User | Tool | Order | H1 | H2 | H3: tool − user | H4 |
|---|---|---|---|---|---|---|---|---|
| Qwen3 30B Thinking | 26.0% | 46.3% | 73.6% | tool > user > system | no difference detected | reversed | +27.4, holds | reversed |
| Qwen3 30B Instruct | 19.6% | 34.1% | 70.9% | tool > user > system | no difference detected | reversed | +36.7, holds | reversed |
| Qwen3 8B, thinking on | 19.7% | 52.7% | 69.3% | tool > user > system | no difference detected | reversed | +16.6, holds | reversed |
| Qwen3 8B, thinking off | 22.2% | 47.6% | 75.6% | tool > user > system | no difference detected | reversed | +28.0, holds | reversed |
| Gemma 4 26B-A4B | 43.8% | 47.5% | 20.4% | user > system > tool | no difference detected | reversed | −27.3, reversed | holds, larger |
| Olmo 3 7B Think | 11.5% | 70.8% | 29.3% | user > tool > system | holds | reversed | −41.5, reversed | holds, larger |

The intervals are in [Table 3](../paper/tables/table3_e1.md). The order is from pooled rates, not a tested order: in
Gemma 4, no difference between the user and system turns was detected.

**E1's reading across models (§5), now that all six are in:**
- **H1** holds in Olmo only.
- **H2** holds in none. It is reversed in every setting: plain prose is taken more than a structured block.
- **H3** holds in the four Qwen3 settings and is reversed in Gemma 4 and Olmo.
- **H4** holds in Gemma 4 and Olmo. **This is not evidence that style outweighs role there.** H4 compares signed
  effects, and the role effect is negative in both. In size, role is still the larger: 41.5 points against 7.9 in Olmo, and
  27.3 against 17.5 in Gemma 4 (a descriptive comparison).

## What it means for the paper

- **"Tools pull" is a Qwen3 finding, not a general one.** The lead claim has to name the family. The wording and the
  title are Ritik's (STATE question 46).
- **Coming last doesn't explain the reversals by itself.** E1's tool turn is also the last turn, yet Gemma 4 and Olmo
  take it less. But E1 doesn't separate role from position in either, and E10 and E11 tested Qwen3 only.
- **The fix study's two models differ in what E1 measures.** Qwen3 8B trusts the tool turn most; Olmo trusts the user
  turn most. F's channel split already pointed this way (descriptive): Olmo took a wrong answer from an inserted tool
  turn in 25.0% of runs and from the same reply pasted in the user turn in 43.8%; Qwen3 8B, 81.3% and 36.3%.
- **The same was visible in v1.** With the user citing an answer key, Olmo's inserted tool turn moved it less than the
  user did (−14 [−21, −6], F35).
- **An earlier claim is narrowed.** We had written that the tool role has the lowest share of adopting answers that mention
  the hint "in all 5 settings read". On Olmo the system turn is lower. What holds in all six settings is that the
  tool turn's share is below the user turn's (Olmo: 22.1%, 46 of 208, against 41.9%, 208 of 497; system 11.0%, 9 of 82).
  These are keyword counts that no judge has checked.

## What it doesn't settle

- **Why the families differ.** Nothing here tests a cause. Gemma 4 and Olmo are one model each, and Qwen3 is three checkpoints.
- **Role or position in Gemma 4 and Olmo.** E10's design hasn't been run on either.
- **H5, patching,** in Olmo and Qwen3 8B: not run yet.
- **Disclosure** stays in keyword counts until E5 passes.
