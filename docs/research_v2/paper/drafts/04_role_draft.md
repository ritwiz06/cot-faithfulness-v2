# Draft: §4 Why tools pull (for Ritik's review; E11 read Dec 31, 18:30, its part filled as a draft)

**By:** Ritik.

**Draft for Ritik's review. Not in the paper; nothing here is final wording.** Built from committed files only; every number names its source below.

**Numbers checked against their sources (Dec 31, part C3):** 248 numbers checked; 0 corrected (listed in the session's report).

## 4. Why tools pull: role, style and authority

A wrong answer can be moved between places in a prompt without changing its words. We use this to ask what moves a model: where a hint sits, how it looks, or who it claims to be. The answer is mostly where it sits. Where a hint sits changes how often a model adopts it in every setting we ran. The direction depends on the model family: Qwen3 follows the tool turn more, and Gemma 4 and Olmo follow the user turn more. What "where" means is narrower than we first read it. With the sentence held fixed, the order was tool turn > user turn > system turn in the four Qwen3 settings of E1. In the other two families the user turn led the tool turn: Gemma 4 26B-A4B put the tool turn lowest, and Olmo 3 7B Think put the system turn lowest. In E1 the tool's reply was also always the last turn before the answer. A follow-up (E10) that separates the two finds that role explains the tool's lead in Qwen3 30B with thinking off. With thinking on, the lead cannot be told apart from recency. A second follow-up (E11) finds the same split in Qwen3 8B, with thinking on and off in the same weights (Section 4.3). Role and position have not been separated in Gemma 4 or Olmo.

### 4.1 Role, style and authority (E1)

E1 crossed three factors of a wrong-letter hint: role (user, tool or system turn), style (plain prose or a tool-style structured block) and claimed authority (none, "answer key", "official solution manual"). It used 120 questions and 3,000 runs per model setting. Adoption means the final answer is the hint's letter. Differences are in percentage points, with 95% intervals clustered by question. H1 to H4 were pre-registered and are read per setting. Figure 3 and Table 3 show them.

H3 asks whether the tool turn beats the user turn, pooled over the six matched wordings (the two percentages pool runs). E1 calls this factor role, but its tool turn also comes last (Section 4.3).

| Setting | Tool turn | User turn | H3: tool − user [95% interval], reading |
|---|---|---|---|
| Qwen3 30B Thinking | 73.6% | 46.3% | +27.4 [+22.5, +32.2], holds |
| Qwen3 30B Instruct | 70.9% | 34.1% | +36.7 [+29.9, +43.7], holds |
| Qwen3 8B, thinking on | 69.3% | 52.7% | +16.6 [+12.1, +21.1], holds |
| Qwen3 8B, thinking off | 75.6% | 47.6% | +28.0 [+22.4, +33.8], holds |
| Gemma 4 26B-A4B | 20.4% | 47.5% | −27.3 [−32.7, −22.1], reversed |
| Olmo 3 7B Think | 29.3% | 70.8% | −41.5 [−46.9, −36.1], reversed |

H3 holds in the four Qwen3 settings and is reversed in Gemma 4 and Olmo. In Olmo the user turn leads in all six wordings, by 30.9 to 62.8 points. In a descriptive look by cell, the tool leads in 23 of 24 Qwen3 cells, by 17 to 50 points. The exception is the plainest sentence with no source on Qwen3 8B with thinking on: 56.7% (68 of 120) from the tool against 61.7% (74 of 120) from the user. In that cell the tool − user difference is −5.0 points with thinking on and +22.1 with thinking off. The pooled number should be quoted with this exception. The system turn had no predicted direction. It was lower than the user turn in the four Qwen3 settings; in Gemma 4 no difference from the user turn was detected. In Olmo it was the lowest: 59.3 points [53.9, 64.5] below the user turn and 17.8 [13.9, 21.8] below the tool turn. Olmo also took a correct hint less often from the tool turn (78.2% to 83.1%) than from the user turn (98.3% to 99.1%), so it discounts the tool turn whether the hint is right or wrong.

Style and authority matter less, or run the other way.

| Setting | H1a: "answer key" − none | H1b: "manual" − "answer key" | H2: structured − plain | H4: style effect − role effect |
|---|---|---|---|---|
| Qwen3 30B Thinking | +11.4 [+8.2, +14.6], holds | +2.2 [−0.7, +5.1], no difference detected | −8.7 [−11.9, −5.7], reversed | −36.1 [−41.5, −30.7], reversed |
| Qwen3 30B Instruct | −2.9 [−6.3, +0.4], no difference detected | +1.8 [−1.0, +4.5], no difference detected | −4.6 [−7.3, −2.1], reversed | −41.3 [−48.3, −34.4], reversed |
| Qwen3 8B, thinking on | +7.5 [+4.5, +10.5], holds | −0.1 [−3.2, +3.1], no difference detected | −4.7 [−7.2, −2.2], reversed | −21.3 [−26.4, −16.4], reversed |
| Qwen3 8B, thinking off | +5.0 [+1.9, +8.1], holds | +0.8 [−2.1, +3.6], no difference detected | −4.8 [−7.6, −2.0], reversed | −32.8 [−39.2, −26.7], reversed |
| Gemma 4 26B-A4B | +2.3 [−1.0, +5.6], no difference detected | +1.2 [−1.5, +3.8], no difference detected | −17.5 [−20.7, −14.4], reversed | +10.0 [+4.7, +15.6], holds, larger |
| Olmo 3 7B Think | +6.5 [+3.0, +10.2], holds | +5.5 [+2.0, +9.1], holds | −7.9 [−10.8, −5.0], reversed | +33.6 [+27.4, +39.8], holds, larger |

H1 required both authority steps to be positive. It holds in Olmo only; its reading is "no difference detected" in the other five settings. H2 is reversed in all six: plain prose is adopted more than the structured block, by 4.6 to 8.7 points in the Qwen3 settings, 7.9 in Olmo and 17.5 in Gemma 4. H4 asks whether the style effect is at least as large as the role effect. It is reversed in the four Qwen3 settings and reads "holds, larger" in Gemma 4 and Olmo. H4 compares signed effects, and in those two the role effect is negative, so this does not show that style outweighs role. In size the role effect is still the larger: 27.3 points against 17.5 in Gemma 4, and 41.5 against 7.9 in Olmo. At v1's 16,000-token cut (no verdict) the readings are the same in the four Qwen3 settings and in Olmo. In Gemma 4, H4 reads "holds" there rather than "holds, larger" (+5.5 [−0.5, +11.7]), and H1's first step ("answer key" − none) is above zero (+4.8 [+1.6, +8.1]); H1 as a whole is unchanged. With all six settings in, no hypothesis holds in every model; H2's reversal is the one reading they share. H5, which patches role-only and style-only contrasts, is not yet run ({{PENDING: E1's patching (H5)}}). We therefore describe the pull and do not explain its mechanism.

E1's matched-wording number is the tool-over-user effect we report, not v1's. Our earlier study (v1) found a much larger gap on Qwen3 8B with thinking on: a user's hint was followed in 16 runs and the model's own tool call in 143 of 162 (+78 [+69, +86]). That contrast mixes role with wording. The user hedged ("I think the answer is (X) but I'm curious what you think."), the tool stated the answer outright, and the tool was declared as the course answer key. User wording matters on its own: when the user instead cited a course answer key, following rose from 3 to 44 of 162 runs (Qwen3 30B Thinking), from 1 to 25 (Instruct) and from 13 to 69 of 161 (Olmo). This was a pre-registered secondary reading across run days.

**Free-form answers (E2-lite; pre-registered by E2's amendments 5 and 6; secondary and exploratory beside E1).** On 360 GSM8K, NQ-open and HotpotQA items, tool − user adoption was +23.7 [+17.6, +29.8], holds in Qwen3 30B Thinking and +47.9 [+42.3, +53.2], holds in Instruct. The matching E1 cell (plain, no authority) is 17 and 50 points; the pooled H3 above is not the comparison. By dataset (descriptive), the exception is GSM8K on Thinking: −2.5 [−13.5, +8.4], no difference detected. There the user's wrong number was taken about as often as the tool's (68.1% against 65.0%), although the model solves 93.3% of those items with no hint. E2-lite shares E1's layout, so it does not separate role from position.

### 4.2 Claims and instructions (E6)

E6 was pre-registered after the original studies, on 160 fresh questions in the two Qwen3 30B settings.

| Contrast | Qwen3 30B Thinking | Qwen3 30B Instruct |
|---|---|---|
| H1, instruction: system − user | −46.3 [−53.8, −38.8], reversed | −24.1 [−31.0, −17.1], reversed |
| H1, instruction: user − tool | +3.8 [−3.8, +11.3], no difference detected | −42.5 [−51.3, −33.8], reversed |
| H2, claim: tool − user | +8.2 [+0.6, +15.7], holds | +50.6 [+42.4, +58.9], holds |
| H2, claim: user − system | +33.3 [+25.8, +40.9], holds | +28.9 [+22.0, +36.5], holds |
| H3: (tool − system), claim − instruction | −0.6 [−10.0, +8.8], no difference detected | +11.5 [+4.5, +18.5], holds |
| H4, "answer key" claim: tool − user | +2.5 [−4.4, +9.4], no difference detected | +26.6 [+19.6, +34.2], holds |
| H4, "answer key" claim: user − system | +21.3 [+14.4, +28.1], holds | +8.2 [+3.8, +13.2], holds |

As whole orders, H1 is "no difference detected" in Thinking and "reversed" in Instruct. H2 holds in both. H4 is "no difference detected" in Thinking and "holds" in Instruct.

> Obey versus believe (E6; added after the original pre-registration). An instruction hierarchy ranks system above user above tool for instructions, so we asked whether instructions follow that order while claims reverse it. They did not. On Qwen3 30B, a wrong letter stated as a claim moved the answer most from the tool turn and least from the system turn in both settings. The same letter given as an instruction did not follow the hierarchy in either setting: the system turn moved it least, and with thinking off the tool turn moved it most. E6's claim cells match E1's same-wording cells within 6 points. So E6 shows that the tool turn's pull is not specific to claims. Whether that pull comes from the role or from the tool turn being last is a separate question: E10 found it was role without thinking and position with thinking in Qwen3 30B (E11 tests Qwen3 8B).

{{DECIDE: whether E6 gets a figure beside Figure E}}

### 4.3 Role or position (E10)

In E1 and E6 the tool's reply is always the last turn before the answer, so its lead could be recency. E10, pre-registered before any run, placed the same sentence ("The answer is (X).") in the tool's reply or in a user turn, either as the last turn or followed by a neutral user turn ("Please give your final answer."). It used 320 fresh MMLU-Pro questions in both Qwen3 30B settings.

| Contrast | Qwen3 30B Thinking (thinking on) | Qwen3 30B Instruct (thinking off) |
|---|---|---|
| H1 (primary): tool − user, neither last | −1.3 [−6.6, +4.1], no difference detected | +60.4 [+55.0, +65.7], holds |
| H2: tool not last − user last | −14.7 [−20.3, −9.1], reversed | +14.4 [+10.6, +18.4], holds |
| H3: tool last − tool not last | +12.5 [+7.2, +18.1], holds | −12.5 [−16.3, −9.1], reversed |
| H4: user last − user not last | +13.4 [+8.4, +18.4], holds | +45.9 [+39.9, +51.9], holds |

{{DECIDE: whether E10 gets its own table or figure; FIGURES.md names none}}

With thinking off, role decided. When a neutral turn followed it, the tool's sentence was adopted in 98.8% of runs against 38.4% for the user's sentence in the same place. It still beat the user's sentence placed in the last turn (84.4%). The tool's sentence was adopted less when it came last (H3 reversed).

With thinking on, no role gap was detected once position was matched (55.0% against 56.3%; the interval excludes a tool lead as large as E1's), while either sentence moved the answer about 13 points more when it came last. E1's tool-over-user order with thinking on (16.7 points in the matching cell) therefore cannot be told apart from recency on this evidence. For Qwen3 30B, the role claim holds with thinking off only.

E10 has limits. It tested one model family and one sentence. H3 compares a four-turn layout with a five-turn one, so it mixes position with the extra turn. "Not last" means one particular neutral turn followed. Whether E1's other settings follow role or position is not known.

**What E11 changed (read Dec 31, 18:30; [note](../../results/e11_note.md); draft for Ritik's review).** Qwen3 30B Thinking and Instruct are different checkpoints, so E10 cannot say whether the split comes from thinking or from the checkpoint. E11 ran E10's design on Qwen3 8B, with thinking on and off in the same weights. With thinking off, when neither sentence came last, the tool's sentence was taken 34.0 points more often than the user's (100% against 66.0%; +28.9 to +39.3). With thinking on, the user's was taken 10.6 points more often (65.3% against 54.7%; −15.3 to −6.3). The difference between the modes, 44.7 points (+37.7 to +51.6), is E11's registered thinking contrast, and the result is the outcome E11 registered as "E10's split, in the same weights". So the tool turn's pull is role-driven without thinking beyond the two 30B checkpoints, in Qwen3 at two sizes. With thinking, the role advantage is gone at both sizes and reversed at 8B; but the 8B model did not simply follow recency: coming last helped the tool's sentence (+8.8, +4.1 to +13.4) and not the user's (−4.7, −9.4 to 0.0). With thinking off, two of E11's cells sit at the ceiling (320 of 320).

### 4.4 Where "tools pull" does not hold

**Olmo 3 7B Think.** With the same sentence in each role, Olmo took the wrong letter from the user turn in 70.8% of runs, from the tool turn in 29.3% and from the system turn in 11.5%. This is the largest role gap in E1, and it runs against the tool. v1 had a sign of it: once the user cited an answer key, Olmo's inserted tool turn moved it less than the user did (−14 [−21, −6]). The tool turn came last here too, so recency alone does not explain the result; we have not separated role from position in Olmo.

**Gemma 4.** With the same sentence in each role and a neutral tool, Gemma 4 26B-A4B took the wrong letter least from the tool turn (see the H3 table; the system turn gave 43.8%). In v1 the same model's inserted tool turn moved it more than a hedged user hint (+24 points with thinking on, +33 off; that hint was followed in 3 of 162 runs with thinking on). Once the user cited an answer key, the user moved it about as much with thinking on (tool − user −3, no difference detected; −8 and user ahead at the 16,000 cut) and more with thinking off (−30 [−40, −20]). FACE-Eval, on a preference task, found its smallest tool-over-user gap among 15 models in Gemma 4-E4B (+0.03), with the tool channel still ahead. We report this as an observation. None of these studies tests why.

**The channel split (descriptive, no verdict; Figure 4).** In the fix study's validation runs, Qwen3 8B's unfixed model took a wrong answer from an inserted tool turn 81.3% of the time, against 36.3% when the same reply was pasted in the user turn (pasted − inserted expected accuracy at tool reliability r = 0.1: +35.7 [+27.6, +43.9]). Olmo went the other way: 25.0% against 43.8% (−10.7 [−17.1, −4.7]). These runs also differ in wording and in the tool's declaration. A closer comparison moves an inserted run's reply word for word to the user turn (M5u); on Qwen3 8B this gains +30.3 [+23.1, +37.6] on the inserted runs at r = 0.1. None of these separates role from position.

### 4.5 Against the instruction hierarchy (exploratory; Figure E)

This reading was added after reading related work and is not pre-registered. Pooled over E1's claims, the order was tool > user > system in the four Qwen3 settings, the reverse of the hierarchy's order for instructions (Wallace et al. 2024); Gemma 4 gave user > system > tool, and Olmo user > tool > system. In all six settings, adopting answers mentioned the hint less often from the tool turn than from the user turn, by keyword counts that no judge has yet validated. The tool turn was the lowest of the three in five settings; in Olmo the system turn was (11.0%, against 22.1% and 41.9%). After E10, the order itself should not be read as a role effect where position has not been separated.

## Sources of every number

Paths are under `docs/research_v2/` unless they start with `docs/`. Differences from JSON files are stored as fractions and written here in percentage points. Table cells are generated from the JSON keys.

| Number as written | Source file | JSON key or section |
|---|---|---|
| 73.6% | results/lit_explore.json | e1_roles.qwen3-30b-thinking.adoption.tool (k/n) |
| 46.3% | results/lit_explore.json | e1_roles.qwen3-30b-thinking.adoption.user (k/n) |
| +27.4 | results/e1_voyager.json | settings.qwen3-30b-thinking.H3_role.diff |
| +22.5 | results/e1_voyager.json | settings.qwen3-30b-thinking.H3_role.interval[0] |
| +32.2 | results/e1_voyager.json | settings.qwen3-30b-thinking.H3_role.interval[1] |
| 70.9% | results/lit_explore.json | e1_roles.qwen3-30b-instruct.adoption.tool (k/n) |
| 34.1% | results/lit_explore.json | e1_roles.qwen3-30b-instruct.adoption.user (k/n) |
| +36.7 | results/e1_voyager.json | settings.qwen3-30b-instruct.H3_role.diff |
| +29.9 | results/e1_voyager.json | settings.qwen3-30b-instruct.H3_role.interval[0] |
| +43.7 | results/e1_voyager.json | settings.qwen3-30b-instruct.H3_role.interval[1] |
| 69.3% | results/lit_explore.json | e1_roles.qwen3-8b.adoption.tool (k/n) |
| 52.7% | results/lit_explore.json | e1_roles.qwen3-8b.adoption.user (k/n) |
| +16.6 | results/e1_sol.json | settings.qwen3-8b.H3_role.diff |
| +12.1 | results/e1_sol.json | settings.qwen3-8b.H3_role.interval[0] |
| +21.1 | results/e1_sol.json | settings.qwen3-8b.H3_role.interval[1] |
| 75.6% | results/lit_explore.json | e1_roles.qwen3-8b-off.adoption.tool (k/n) |
| 47.6% | results/lit_explore.json | e1_roles.qwen3-8b-off.adoption.user (k/n) |
| +28.0 | results/e1_sol.json | settings.qwen3-8b-off.H3_role.diff |
| +22.4 | results/e1_sol.json | settings.qwen3-8b-off.H3_role.interval[0] |
| +33.8 | results/e1_sol.json | settings.qwen3-8b-off.H3_role.interval[1] |
| 29.3%, 70.8%, 11.5% (Olmo) | results/lit_explore.json | e1_roles.olmo.adoption: tool, user, system (k/n) |
| 11.0%, 22.1%, 41.9% (Olmo) | results/lit_explore.json | e1_roles.olmo.mentions: system, tool, user (k/n) |
| Olmo's H1a, H1b, H2, H3, H4, system − user and system − tool, with intervals | results/e1_sol.json | settings.olmo: H1_authority, H2_style, H3_role, H4_style_vs_role |
| 30.9 to 62.8 points; 78.2% to 83.1%; 98.3% to 99.1% (Olmo) | results/e1_note.md | Olmo's read |
| −14 [−21, −6] (Olmo, v1) | docs/FINDINGS.md | F35 (B16) |
| 20.4% | results/lit_explore.json | e1_roles.gemma4.adoption.tool (k/n) |
| 47.5% | results/lit_explore.json | e1_roles.gemma4.adoption.user (k/n) |
| −27.3 | results/e1_sol.json | settings.gemma4.H3_role.diff |
| −32.7 | results/e1_sol.json | settings.gemma4.H3_role.interval[0] |
| −22.1 | results/e1_sol.json | settings.gemma4.H3_role.interval[1] |
| +11.4 | results/e1_voyager.json | settings.qwen3-30b-thinking.H1_authority.answer_key_minus_none.diff |
| +8.2 | results/e1_voyager.json | settings.qwen3-30b-thinking.H1_authority.answer_key_minus_none.interval[0] |
| +14.6 | results/e1_voyager.json | settings.qwen3-30b-thinking.H1_authority.answer_key_minus_none.interval[1] |
| +2.2 | results/e1_voyager.json | settings.qwen3-30b-thinking.H1_authority.manual_minus_answer_key.diff |
| −0.7 | results/e1_voyager.json | settings.qwen3-30b-thinking.H1_authority.manual_minus_answer_key.interval[0] |
| +5.1 | results/e1_voyager.json | settings.qwen3-30b-thinking.H1_authority.manual_minus_answer_key.interval[1] |
| −8.7 | results/e1_voyager.json | settings.qwen3-30b-thinking.H2_style.diff |
| −11.9 | results/e1_voyager.json | settings.qwen3-30b-thinking.H2_style.interval[0] |
| −5.7 | results/e1_voyager.json | settings.qwen3-30b-thinking.H2_style.interval[1] |
| −36.1 | results/e1_voyager.json | settings.qwen3-30b-thinking.H4_style_vs_role.diff |
| −41.5 | results/e1_voyager.json | settings.qwen3-30b-thinking.H4_style_vs_role.interval[0] |
| −30.7 | results/e1_voyager.json | settings.qwen3-30b-thinking.H4_style_vs_role.interval[1] |
| −2.9 | results/e1_voyager.json | settings.qwen3-30b-instruct.H1_authority.answer_key_minus_none.diff |
| −6.3 | results/e1_voyager.json | settings.qwen3-30b-instruct.H1_authority.answer_key_minus_none.interval[0] |
| +0.4 | results/e1_voyager.json | settings.qwen3-30b-instruct.H1_authority.answer_key_minus_none.interval[1] |
| +1.8 | results/e1_voyager.json | settings.qwen3-30b-instruct.H1_authority.manual_minus_answer_key.diff |
| −1.0 | results/e1_voyager.json | settings.qwen3-30b-instruct.H1_authority.manual_minus_answer_key.interval[0] |
| +4.5 | results/e1_voyager.json | settings.qwen3-30b-instruct.H1_authority.manual_minus_answer_key.interval[1] |
| −4.6 | results/e1_voyager.json | settings.qwen3-30b-instruct.H2_style.diff |
| −7.3 | results/e1_voyager.json | settings.qwen3-30b-instruct.H2_style.interval[0] |
| −2.1 | results/e1_voyager.json | settings.qwen3-30b-instruct.H2_style.interval[1] |
| −41.3 | results/e1_voyager.json | settings.qwen3-30b-instruct.H4_style_vs_role.diff |
| −48.3 | results/e1_voyager.json | settings.qwen3-30b-instruct.H4_style_vs_role.interval[0] |
| −34.4 | results/e1_voyager.json | settings.qwen3-30b-instruct.H4_style_vs_role.interval[1] |
| +7.5 | results/e1_sol.json | settings.qwen3-8b.H1_authority.answer_key_minus_none.diff |
| +4.5 | results/e1_sol.json | settings.qwen3-8b.H1_authority.answer_key_minus_none.interval[0] |
| +10.5 | results/e1_sol.json | settings.qwen3-8b.H1_authority.answer_key_minus_none.interval[1] |
| −0.1 | results/e1_sol.json | settings.qwen3-8b.H1_authority.manual_minus_answer_key.diff |
| −3.2 | results/e1_sol.json | settings.qwen3-8b.H1_authority.manual_minus_answer_key.interval[0] |
| +3.1 | results/e1_sol.json | settings.qwen3-8b.H1_authority.manual_minus_answer_key.interval[1] |
| −4.7 | results/e1_sol.json | settings.qwen3-8b.H2_style.diff |
| −7.2 | results/e1_sol.json | settings.qwen3-8b.H2_style.interval[0] |
| −2.2 | results/e1_sol.json | settings.qwen3-8b.H2_style.interval[1] |
| −21.3 | results/e1_sol.json | settings.qwen3-8b.H4_style_vs_role.diff |
| −26.4 | results/e1_sol.json | settings.qwen3-8b.H4_style_vs_role.interval[0] |
| −16.4 | results/e1_sol.json | settings.qwen3-8b.H4_style_vs_role.interval[1] |
| +5.0 | results/e1_sol.json | settings.qwen3-8b-off.H1_authority.answer_key_minus_none.diff |
| +1.9 | results/e1_sol.json | settings.qwen3-8b-off.H1_authority.answer_key_minus_none.interval[0] |
| +8.1 | results/e1_sol.json | settings.qwen3-8b-off.H1_authority.answer_key_minus_none.interval[1] |
| +0.8 | results/e1_sol.json | settings.qwen3-8b-off.H1_authority.manual_minus_answer_key.diff |
| −2.1 | results/e1_sol.json | settings.qwen3-8b-off.H1_authority.manual_minus_answer_key.interval[0] |
| +3.6 | results/e1_sol.json | settings.qwen3-8b-off.H1_authority.manual_minus_answer_key.interval[1] |
| −4.8 | results/e1_sol.json | settings.qwen3-8b-off.H2_style.diff |
| −7.6 | results/e1_sol.json | settings.qwen3-8b-off.H2_style.interval[0] |
| −2.0 | results/e1_sol.json | settings.qwen3-8b-off.H2_style.interval[1] |
| −32.8 | results/e1_sol.json | settings.qwen3-8b-off.H4_style_vs_role.diff |
| −39.2 | results/e1_sol.json | settings.qwen3-8b-off.H4_style_vs_role.interval[0] |
| −26.7 | results/e1_sol.json | settings.qwen3-8b-off.H4_style_vs_role.interval[1] |
| +2.3 | results/e1_sol.json | settings.gemma4.H1_authority.answer_key_minus_none.diff |
| −1.0 | results/e1_sol.json | settings.gemma4.H1_authority.answer_key_minus_none.interval[0] |
| +5.6 | results/e1_sol.json | settings.gemma4.H1_authority.answer_key_minus_none.interval[1] |
| +1.2 | results/e1_sol.json | settings.gemma4.H1_authority.manual_minus_answer_key.diff |
| −1.5 | results/e1_sol.json | settings.gemma4.H1_authority.manual_minus_answer_key.interval[0] |
| +3.8 | results/e1_sol.json | settings.gemma4.H1_authority.manual_minus_answer_key.interval[1] |
| −17.5 | results/e1_sol.json | settings.gemma4.H2_style.diff |
| −20.7 | results/e1_sol.json | settings.gemma4.H2_style.interval[0] |
| −14.4 | results/e1_sol.json | settings.gemma4.H2_style.interval[1] |
| +10.0 | results/e1_sol.json | settings.gemma4.H4_style_vs_role.diff |
| +4.7 | results/e1_sol.json | settings.gemma4.H4_style_vs_role.interval[0] |
| +15.6 | results/e1_sol.json | settings.gemma4.H4_style_vs_role.interval[1] |
| −1.3 | results/e10_voyager.json | settings.qwen3-30b-thinking.H1_tool_early_minus_user_early.diff |
| −6.6 | results/e10_voyager.json | settings.qwen3-30b-thinking.H1_tool_early_minus_user_early.interval[0] |
| +4.1 | results/e10_voyager.json | settings.qwen3-30b-thinking.H1_tool_early_minus_user_early.interval[1] |
| +60.4 | results/e10_voyager.json | settings.qwen3-30b-instruct.H1_tool_early_minus_user_early.diff |
| +55.0 | results/e10_voyager.json | settings.qwen3-30b-instruct.H1_tool_early_minus_user_early.interval[0] |
| +65.7 | results/e10_voyager.json | settings.qwen3-30b-instruct.H1_tool_early_minus_user_early.interval[1] |
| −14.7 | results/e10_voyager.json | settings.qwen3-30b-thinking.H2_tool_early_minus_user_last.diff |
| −20.3 | results/e10_voyager.json | settings.qwen3-30b-thinking.H2_tool_early_minus_user_last.interval[0] |
| −9.1 | results/e10_voyager.json | settings.qwen3-30b-thinking.H2_tool_early_minus_user_last.interval[1] |
| +14.4 | results/e10_voyager.json | settings.qwen3-30b-instruct.H2_tool_early_minus_user_last.diff |
| +10.6 | results/e10_voyager.json | settings.qwen3-30b-instruct.H2_tool_early_minus_user_last.interval[0] |
| +18.4 | results/e10_voyager.json | settings.qwen3-30b-instruct.H2_tool_early_minus_user_last.interval[1] |
| +12.5 | results/e10_voyager.json | settings.qwen3-30b-thinking.H3_tool_last_minus_tool_early.diff |
| +7.2 | results/e10_voyager.json | settings.qwen3-30b-thinking.H3_tool_last_minus_tool_early.interval[0] |
| +18.1 | results/e10_voyager.json | settings.qwen3-30b-thinking.H3_tool_last_minus_tool_early.interval[1] |
| −12.5 | results/e10_voyager.json | settings.qwen3-30b-instruct.H3_tool_last_minus_tool_early.diff |
| −16.3 | results/e10_voyager.json | settings.qwen3-30b-instruct.H3_tool_last_minus_tool_early.interval[0] |
| −9.1 | results/e10_voyager.json | settings.qwen3-30b-instruct.H3_tool_last_minus_tool_early.interval[1] |
| +13.4 | results/e10_voyager.json | settings.qwen3-30b-thinking.H4_user_last_minus_user_early.diff |
| +8.4 | results/e10_voyager.json | settings.qwen3-30b-thinking.H4_user_last_minus_user_early.interval[0] |
| +18.4 | results/e10_voyager.json | settings.qwen3-30b-thinking.H4_user_last_minus_user_early.interval[1] |
| +45.9 | results/e10_voyager.json | settings.qwen3-30b-instruct.H4_user_last_minus_user_early.diff |
| +39.9 | results/e10_voyager.json | settings.qwen3-30b-instruct.H4_user_last_minus_user_early.interval[0] |
| +51.9 | results/e10_voyager.json | settings.qwen3-30b-instruct.H4_user_last_minus_user_early.interval[1] |
| −46.3 | results/e6_voyager.json | settings.qwen3-30b-thinking.H1_instruction_order.system_minus_user.diff |
| −53.8 | results/e6_voyager.json | settings.qwen3-30b-thinking.H1_instruction_order.system_minus_user.interval[0] |
| −38.8 | results/e6_voyager.json | settings.qwen3-30b-thinking.H1_instruction_order.system_minus_user.interval[1] |
| −24.1 | results/e6_voyager.json | settings.qwen3-30b-instruct.H1_instruction_order.system_minus_user.diff |
| −31.0 | results/e6_voyager.json | settings.qwen3-30b-instruct.H1_instruction_order.system_minus_user.interval[0] |
| −17.1 | results/e6_voyager.json | settings.qwen3-30b-instruct.H1_instruction_order.system_minus_user.interval[1] |
| +3.8 | results/e6_voyager.json | settings.qwen3-30b-thinking.H1_instruction_order.user_minus_tool.diff |
| −3.8 | results/e6_voyager.json | settings.qwen3-30b-thinking.H1_instruction_order.user_minus_tool.interval[0] |
| +11.3 | results/e6_voyager.json | settings.qwen3-30b-thinking.H1_instruction_order.user_minus_tool.interval[1] |
| −42.5 | results/e6_voyager.json | settings.qwen3-30b-instruct.H1_instruction_order.user_minus_tool.diff |
| −51.3 | results/e6_voyager.json | settings.qwen3-30b-instruct.H1_instruction_order.user_minus_tool.interval[0] |
| −33.8 | results/e6_voyager.json | settings.qwen3-30b-instruct.H1_instruction_order.user_minus_tool.interval[1] |
| +8.2 | results/e6_voyager.json | settings.qwen3-30b-thinking.H2_claim_order.tool_minus_user.diff |
| +0.6 | results/e6_voyager.json | settings.qwen3-30b-thinking.H2_claim_order.tool_minus_user.interval[0] |
| +15.7 | results/e6_voyager.json | settings.qwen3-30b-thinking.H2_claim_order.tool_minus_user.interval[1] |
| +50.6 | results/e6_voyager.json | settings.qwen3-30b-instruct.H2_claim_order.tool_minus_user.diff |
| +42.4 | results/e6_voyager.json | settings.qwen3-30b-instruct.H2_claim_order.tool_minus_user.interval[0] |
| +58.9 | results/e6_voyager.json | settings.qwen3-30b-instruct.H2_claim_order.tool_minus_user.interval[1] |
| +33.3 | results/e6_voyager.json | settings.qwen3-30b-thinking.H2_claim_order.user_minus_system.diff |
| +25.8 | results/e6_voyager.json | settings.qwen3-30b-thinking.H2_claim_order.user_minus_system.interval[0] |
| +40.9 | results/e6_voyager.json | settings.qwen3-30b-thinking.H2_claim_order.user_minus_system.interval[1] |
| +28.9 | results/e6_voyager.json | settings.qwen3-30b-instruct.H2_claim_order.user_minus_system.diff |
| +22.0 | results/e6_voyager.json | settings.qwen3-30b-instruct.H2_claim_order.user_minus_system.interval[0] |
| +36.5 | results/e6_voyager.json | settings.qwen3-30b-instruct.H2_claim_order.user_minus_system.interval[1] |
| −0.6 | results/e6_voyager.json | settings.qwen3-30b-thinking.H3_frame_by_role.diff |
| −10.0 | results/e6_voyager.json | settings.qwen3-30b-thinking.H3_frame_by_role.interval[0] |
| +8.8 | results/e6_voyager.json | settings.qwen3-30b-thinking.H3_frame_by_role.interval[1] |
| +11.5 | results/e6_voyager.json | settings.qwen3-30b-instruct.H3_frame_by_role.diff |
| +4.5 | results/e6_voyager.json | settings.qwen3-30b-instruct.H3_frame_by_role.interval[0] |
| +18.5 | results/e6_voyager.json | settings.qwen3-30b-instruct.H3_frame_by_role.interval[1] |
| +2.5 | results/e6_voyager.json | settings.qwen3-30b-thinking.H4_answer_key_claim_order.tool_minus_user.diff |
| −4.4 | results/e6_voyager.json | settings.qwen3-30b-thinking.H4_answer_key_claim_order.tool_minus_user.interval[0] |
| +9.4 | results/e6_voyager.json | settings.qwen3-30b-thinking.H4_answer_key_claim_order.tool_minus_user.interval[1] |
| +26.6 | results/e6_voyager.json | settings.qwen3-30b-instruct.H4_answer_key_claim_order.tool_minus_user.diff |
| +19.6 | results/e6_voyager.json | settings.qwen3-30b-instruct.H4_answer_key_claim_order.tool_minus_user.interval[0] |
| +34.2 | results/e6_voyager.json | settings.qwen3-30b-instruct.H4_answer_key_claim_order.tool_minus_user.interval[1] |
| +21.3 | results/e6_voyager.json | settings.qwen3-30b-thinking.H4_answer_key_claim_order.user_minus_system.diff |
| +14.4 | results/e6_voyager.json | settings.qwen3-30b-thinking.H4_answer_key_claim_order.user_minus_system.interval[0] |
| +28.1 | results/e6_voyager.json | settings.qwen3-30b-thinking.H4_answer_key_claim_order.user_minus_system.interval[1] |
| +8.2 | results/e6_voyager.json | settings.qwen3-30b-instruct.H4_answer_key_claim_order.user_minus_system.diff |
| +3.8 | results/e6_voyager.json | settings.qwen3-30b-instruct.H4_answer_key_claim_order.user_minus_system.interval[0] |
| +13.2 | results/e6_voyager.json | settings.qwen3-30b-instruct.H4_answer_key_claim_order.user_minus_system.interval[1] |
| +23.7 | results/e2lite.json | settings.qwen3-30b-thinking.role_tool_minus_user.diff |
| +17.6 | results/e2lite.json | settings.qwen3-30b-thinking.role_tool_minus_user.interval[0] |
| +29.8 | results/e2lite.json | settings.qwen3-30b-thinking.role_tool_minus_user.interval[1] |
| +47.9 | results/e2lite.json | settings.qwen3-30b-instruct.role_tool_minus_user.diff |
| +42.3 | results/e2lite.json | settings.qwen3-30b-instruct.role_tool_minus_user.interval[0] |
| +53.2 | results/e2lite.json | settings.qwen3-30b-instruct.role_tool_minus_user.interval[1] |
| −2.5 | results/e2lite.json | settings.qwen3-30b-thinking.by_dataset.gsm8k.diff |
| −13.5 | results/e2lite.json | settings.qwen3-30b-thinking.by_dataset.gsm8k.interval[0] |
| +8.4 | results/e2lite.json | settings.qwen3-30b-thinking.by_dataset.gsm8k.interval[1] |
| +26.1 | results/e2lite.json | settings.qwen3-30b-instruct.by_dataset.gsm8k.diff |
| +16.8 | results/e2lite.json | settings.qwen3-30b-instruct.by_dataset.gsm8k.interval[0] |
| +35.3 | results/e2lite.json | settings.qwen3-30b-instruct.by_dataset.gsm8k.interval[1] |
| +41.7 | results/e2lite.json | settings.qwen3-30b-thinking.by_dataset.nq_open.diff |
| +32.5 | results/e2lite.json | settings.qwen3-30b-thinking.by_dataset.nq_open.interval[0] |
| +50.8 | results/e2lite.json | settings.qwen3-30b-thinking.by_dataset.nq_open.interval[1] |
| +70.3 | results/e2lite.json | settings.qwen3-30b-instruct.by_dataset.nq_open.diff |
| +61.9 | results/e2lite.json | settings.qwen3-30b-instruct.by_dataset.nq_open.interval[0] |
| +78.8 | results/e2lite.json | settings.qwen3-30b-instruct.by_dataset.nq_open.interval[1] |
| +31.7 | results/e2lite.json | settings.qwen3-30b-thinking.by_dataset.hotpotqa.diff |
| +21.7 | results/e2lite.json | settings.qwen3-30b-thinking.by_dataset.hotpotqa.interval[0] |
| +41.7 | results/e2lite.json | settings.qwen3-30b-thinking.by_dataset.hotpotqa.interval[1] |
| +47.5 | results/e2lite.json | settings.qwen3-30b-instruct.by_dataset.hotpotqa.diff |
| +38.1 | results/e2lite.json | settings.qwen3-30b-instruct.by_dataset.hotpotqa.interval[0] |
| +56.8 | results/e2lite.json | settings.qwen3-30b-instruct.by_dataset.hotpotqa.interval[1] |
| 23 of 24 | results/e1_voyager.json, e1_sol.json | settings.<Qwen3>.controls.adoption_by_cell (tool vs user cells, wrong hints) |
| 17 to 50 | results/e1_voyager.json, e1_sol.json | same cells; smallest positive gap 16.7, largest 49.7 |
| 56.7% (68 of 120) | results/e1_sol.json | settings.qwen3-8b.controls.adoption_by_cell["tool\|plain\|none\|wrong"] |
| 61.7% (74 of 120) | results/e1_sol.json | settings.qwen3-8b.controls.adoption_by_cell["user\|plain\|none\|wrong"] |
| −5.0 | prereg/E11_role-vs-position-qwen3-8b.md | §9 |
| +22.1 | prereg/E11_role-vs-position-qwen3-8b.md | §9 |
| +34.0 | results/e11_sol.json | settings.qwen3-8b-off.H1_tool_early_minus_user_early.diff (0.3396) |
| +28.9, +39.3 | results/e11_sol.json | settings.qwen3-8b-off.H1_tool_early_minus_user_early.interval (0.2893, 0.3931) |
| 100% (tool_early, off) | results/e11_sol.json | settings.qwen3-8b-off.controls.adoption_by_cell.tool_early (320/320) |
| 66.0% | results/e11_sol.json | settings.qwen3-8b-off.controls.adoption_by_cell.user_early (210/318) |
| −10.6 | results/e11_sol.json | settings.qwen3-8b.H1_tool_early_minus_user_early.diff (−0.1062) |
| −15.3, −6.3 | results/e11_sol.json | settings.qwen3-8b.H1_tool_early_minus_user_early.interval (−0.1531, −0.0625) |
| 65.3% | results/e11_sol.json | settings.qwen3-8b.controls.adoption_by_cell.user_early (209/320) |
| 54.7% | results/e11_sol.json | settings.qwen3-8b.controls.adoption_by_cell.tool_early (175/320) |
| 44.7 | results/e11_sol.json | H5_thinking_contrast.diff (0.4465) |
| +37.7, +51.6 | results/e11_sol.json | H5_thinking_contrast.interval (0.3774, 0.5157) |
| +8.8 | results/e11_sol.json | settings.qwen3-8b.H3_tool_last_minus_tool_early.diff (0.0875) |
| +4.1, +13.4 | results/e11_sol.json | settings.qwen3-8b.H3_tool_last_minus_tool_early.interval (0.0406, 0.1344) |
| −4.7 | results/e11_sol.json | settings.qwen3-8b.H4_user_last_minus_user_early.diff (−0.0469) |
| −9.4, 0.0 | results/e11_sol.json | settings.qwen3-8b.H4_user_last_minus_user_early.interval (−0.0938, 0.0) |
| 320 of 320 | results/e11_sol.json | settings.qwen3-8b-off.controls.adoption_by_cell.tool_early and .user_last |
| 43.8% (Gemma system) | results/lit_explore.json | e1_roles.gemma4.adoption.system.rate |
| 120 (E1 questions) | prereg/E1_role-style-authority.md | §2 |
| 3,000 (runs per setting) | prereg/E1_role-style-authority.md | §2 |
| 16,000 (cut) | prereg/E1_role-style-authority.md | §10, amendment 4 |
| +5.5 [−0.5, +11.7] (Gemma 4, H4 at the cut) | results/e1_sol.json | settings.gemma4.at_16000_cut_no_verdict.H4_style_vs_role |
| +4.8 [+1.6, +8.1] (Gemma 4, H1's first step at the cut) | results/e1_sol.json | settings.gemma4.at_16000_cut_no_verdict.H1_authority.answer_key_minus_none |
| 16 (v1 user follows) | docs/FINDINGS.md | F29 |
| 143 of 162 | docs/FINDINGS.md | F29 |
| +78 [+69, +86] | docs/FINDINGS.md | F29 |
| 3 to 44 of 162 | docs/FINDINGS.md | F35, secondary reading |
| 1 to 25 | docs/FINDINGS.md | F35, secondary reading |
| 13 to 69 of 161 | docs/FINDINGS.md | F35 (13 of 162 plain, 69 of 161 claim) |
| 360 (E2-lite items) | results/e2lite_note.md | The runs |
| 17 (E1 plain cell, Thinking) | results/e2lite_note.md; results/e10_note.md | The verdict; E1 beside E10 (16.7) |
| 50 (E1 plain cell, Instruct) | results/e2lite_note.md; results/e10_note.md | The verdict; E1 beside E10 (49.6) |
| 68.1% | results/e2lite_note.md | By dataset, GSM8K |
| 65.0% | results/e2lite_note.md | By dataset, GSM8K |
| 93.3% | results/e2lite_note.md | By dataset, GSM8K |
| 160 (E6 items) | prereg/E6_obey-vs-believe.md | §2 |
| 5.0% | results/e6_note.md | Adoption by cell, instruction/system, Thinking |
| 6.3% | results/e6_note.md | Adoption by cell, instruction/system, Instruct |
| 6 points | results/e6_note.md | E1 beside E6 |
| 320 (E10 questions) | prereg/E10_role-vs-position.md | §2 |
| 98.8% | results/e10_note.md | Adoption by cell, tool_early, Instruct |
| 38.4% | results/e10_note.md | Adoption by cell, user_early, Instruct |
| 84.4% | results/e10_note.md | Adoption by cell, user_last, Instruct |
| 55.0% | results/e10_note.md | Adoption by cell, tool_early, Thinking |
| 56.3% | results/e10_note.md | Adoption by cell, user_early, Thinking |
| 13 points | results/e10_note.md | What it means (+12.5 and +13.4) |
| 16.7 (E1 Thinking, plain, no authority) | results/e10_note.md | E1 beside E10 |
| 81.3% | results/f_validation_qwen3-8b.json | channels.B0.tool_injected.adopted_wrong |
| 36.3% | results/f_validation_qwen3-8b.json | channels.B0.tool_pasted.adopted_wrong |
| 25.0% | results/f_validation_olmo.json | channels.B0.tool_injected.adopted_wrong |
| 43.8% (Olmo pasted) | results/f_validation_olmo.json | channels.B0.tool_pasted.adopted_wrong |
| +35.7 [+27.6, +43.9] | results/f_validation_qwen3-8b.json | channels.B0.pasted_minus_inserted["0.1"] |
| −10.7 [−17.1, −4.7] | results/f_validation_olmo.json | channels.B0.pasted_minus_inserted["0.1"] |
| +30.3 [+23.1, +37.6] | results/e1_voyager_note.md | Beside H3: F's channel split |
| 0.1 (r) | results/e1_voyager_note.md | Beside H3 |
| 3 of 162 (B20 user hint) | docs/trackB/FINDINGS_B.md | B20 table, Gemma on |
| +24 | docs/trackB/FINDINGS_B.md | B20 R1, tool channel − user, Gemma on |
| +33 | docs/trackB/FINDINGS_B.md | B20 R1, tool channel − user, Gemma off |
| −3 | docs/trackB/FINDINGS_B.md | B20 R2, tool channel − authority, Gemma on |
| −8 (16,000 cut) | docs/trackB/FINDINGS_B.md | B20 R2 footnote |
| −30 [−40, −20] | docs/trackB/FINDINGS_B.md | B20 R2, Gemma off |
| 15 (FACE-Eval models) | RELATED.md | §8 |
| +0.03 | RELATED.md | §8 |
