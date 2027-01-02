# The paper's outline

**By:** Ritik. Drafted Dec 27, 2026. Placeholders: `{{TEST: …}}`, `{{PENDING: …}}`, `{{DECIDE: …}}` ([README](README.md)).

**Working title** (Ritik, Jan 1, read 17:40; "When" for "How" in the title of Dec 27): "Trusted by Role: When Reasoning
Models Defer to Tools, Hide It, and Why Fixes Trade Off".

**Lead claim** (Ritik, Jan 1, read 17:40): "Where a hint sits changes how often a model adopts it in every setting we
ran. The direction depends on the model family: Qwen3 follows the tool turn more, and Gemma 4 and Olmo follow the user
turn more."
- **It names the three findings:** the role decides whom a model trusts, and when that is the tool (E1, E2-lite); the answer hides its source
  (disclosure, §8); and fixes trade off (F, §5-§7).
- **"Trusted by Role" is scoped (Ritik, Dec 28):** with the sentence held fixed, the tool role is trusted most in the
  four Qwen3 settings read; Gemma 4 reverses it (tool lowest). **Olmo's E1, the third family, read Jan 1, 16:31,
  reverses it too** (user > tool > system; tool − user −41.5). The title's "When" and the lead claim say so (STATE
  question 46).
- **Provisional reading after E10 (Ritik, Dec 31):** in Qwen3 30B, the tool turn's pull is role-driven without
  thinking and recency-driven with thinking (E10, [`e10_note.md`](../results/e10_note.md): H1 +60.4 points with
  thinking off, −1.3 with it on, where each sentence gains about 13 points by coming last). Qwen3 30B Thinking and
  Instruct are different checkpoints, so the general claim waits for E11 (Qwen3 8B, thinking on and off in the same
  weights; [pre-registration](../prereg/E11_role-vs-position-qwen3-8b.md)). **E11 read Dec 31, 18:30:** the same split
  in the same weights (H1 +34.0 with thinking off, −10.6 with it on). So the lead claim is about where the hint sits;
  calling Qwen3's lead a *role* effect holds with thinking off only. E10's and E11's paragraphs stay in their notes.
- **"Hide It" is conditional.** It stays only if E5's disclosure judge passes (kappa ≥ 0.6 against Ritik's labels, by
  E5's rule). Until one does, the disclosure claim rests on keyword counts. If none passes: {{DECIDE: title wording on
  disclosure}}.
- v1's question, "Do thinking modes make chain-of-thought more honest?", is no longer the paper's centre.

**Authors:** {{DECIDE: authorship, STATE question 31; settled before any submission}}. Still open (Ritik, Dec 27).

## The story in five lines

1. **Where a hint sits matters, and the direction depends on the family.** The lead claim above. In Qwen3, tools pull: the
   same wrong answer, in the same words, is followed far more often when a tool returns
   it than when the user states it, and least from the system turn: tool > user > system in all four Qwen3 settings
   read (Qwen3 8B with thinking on and off, Qwen3 30B Thinking and Instruct), and on free-form questions (E1, E2-lite,
   both Qwen3). **Gemma 4 26B-A4B and Olmo 3 7B Think reverse it:** the user turn leads the tool turn by 27.3 and 41.5 points
   (user > system > tool; user > tool > system). The role effect is
   E1's matched-wording number (+17 to +37 points); v1's larger contrast (Qwen3 8B, 16 against 143 of 162) paired the
   tool with a hedged user sentence, so it is role plus hedging (§4). In size,
   the gap between the two turns is 17 to 42 points in all six settings.
2. **Fixes trade.** v1 found that every fix moved along one trade-off: a model that resists wrong tool answers also
   takes fewer right ones. v2 pre-registered a rule for beating it: expected accuracy (EA) over the tool's reliability
   r, against the instruction (B1) and consistency training (B3), with a validation gate before any test run.
3. **On validation, one of the nine method-model pairs read passed:** M3a on Olmo, a prompted two-pass
   self-check. The other eight failed the gate.
   - M1 on Olmo, the ninth, was read Dec 31, 20:41: failed (a_c 14.4 below B1's), on B3's curve like the other trained fixes.
   - Five pairs weren't run: M2 on both models, M3b on Qwen3 8B, and M3c on both (F's amendments 2 and 7).
4. **A dated prediction held.** An exploratory frontier, written before M1 on Qwen3 8B was trained, said M1 would
   likely fail there. M1's read confirmed it. None of the 20 policies tested, nor any combination of the seven
   signals, passes on Qwen3 8B: the best families reach −3.47 to −3.88 (median over 100 splits); none reaches −2
   (Table 6 gives every family's full range).
5. **The test,** read once: the baselines' trade-off replicates on Qwen3 8B (H2: +14.3 at r = 0.1, −17.7 at 0.9);
   {{TEST: H2 on Olmo, and H1 for M3a there}}.

## What is new against the closest work (Dec 28, after [RELATED.md](../RELATED.md) §8–§14)

1. **The role finding.** FACE-Eval shows tool-delivered cues are verbalized less, but on preference questions with no
   right answer and a prefilled call; 2609.05587 compares channels whose content changes with the channel. **New
   here:** one string in every role on graded items, with correct-hint controls; role crossed with style and authority
   (E1); claims believed in the reverse of the instruction hierarchy's order in the four Qwen3 settings, with Gemma 4
   putting the tool last and Olmo the user first (the exploratory note's (d), Figure E); and the tool's pull with the model's own call, not only a prefilled one
   (v1, the note's (a)). Whether the same roles are *obeyed* in the hierarchy's order: no; E6 (added Dec 28, read Dec 30) finds the
   instruction's order runs the same way as the claim's (the paragraph in §4, Ritik's wording of Dec 30, its last sentence of Dec 31:
   role or position is E10's question, and E11's on Qwen3 8B).
2. **The provenance gap.** Young finds hints mentioned in thinking and left out of the answer (55.4% of influenced
   cases), by keywords; FACE-Eval by two LLM judges; neither checks its labels against humans, and Young's own
   classifiers disagree (κ 0.28). **New here:** adopting answers mention the hint less from the tool turn than from the
   user turn in all 6 settings (E1, keywords; the tool is the lowest of the three roles in 5, and in Olmo the system is); the drop follows the model's own call too (v1); and E5 reads a judge only after
   it agrees with Ritik's blind labels {{PENDING: E5}}. Which training stage brings it: {{PENDING: E7, added Dec 28}}.
3. **The fixes.** 2609.05587 finds limited gains from prompts, post-training and steering, and near-perfect probes on
   corrupted numbers. **New here:** each fix scored over the tool's true reliability (EA(r)) against a pre-registered
   gate, so a fix that resists by refusing right tools fails; M4's probe at v1's readout layers is no better than the
   model's own no-tool samples (0.892 against 0.913 on Qwen3 8B, 0.805 against 0.889 on Olmo); and M1's trained
   openers are formulaic (8 openers in 92.5% of answers) but match its decision in 89% (the note's (b), (c);
   exploratory).

## Sections

| § | Section | Its claim | Source | Status |
|---|---|---|---|---|
| 0 | [Abstract](sections/00_abstract.md) | the five lines above | all below | stub; test numbers are placeholders |
| 1 | [Introduction](sections/01_introduction.md) | deference to tools is a faithfulness problem, and v1 found that fixes trade | v1's FINDINGS item 7; PLAN §1 | stub |
| 2 | [Related work](sections/02_related.md) | over-reliance on tools is shown (2609.05587), but not the trade-off measured over reliability, nor a fix built on a signal | RELATED.md | stub |
| 3 | [Setup](sections/03_setup.md) | a_c, a_w and EA(r); the models, items, channels and gate; everything pre-registered | prereg F, E1, E2, E5 | stub, complete in substance |
| 4 | [Why tools pull](sections/04_why_tools_pull.md) | where a hint sits moves adoption most, toward the tool in Qwen3 and toward the user in Gemma 4 and Olmo; style and claimed authority less | E1, E2-lite, the channel split; E6 (added Dec 28) | **read**, except H5 |
| 5 | [The fixes on validation](sections/05_fixes_on_validation.md) | eight systems on each model's trade-off plane; only M3a on Olmo passes | f_validation JSONs | **read** (M1 on Olmo Dec 31) |
| 6 | [The deferral frontier](sections/06_frontier.md) | self-consistency can't separate right from wrong answers sharply enough on Qwen3 8B; dated, then confirmed | f_frontier note and postscript; the plausibility frontier (exploratory, added Dec 28); E8 (pilot, added Dec 29) | **read** (exploratory) |
| 7 | [The test](sections/07_test.md) | H1 per surviving method, H2, H3 | sealed test runs | Qwen3 8B read Dec 31; Olmo placeholders |
| 8 | [Disclosure](sections/08_disclosure.md) | whether each fix's answers say they used or rejected the tool | E5 (judges against Ritik's labels); E7 (added Dec 28) | {{PENDING: E5, E7}}; keyword counts until a judge passes |
| 9 | [Cost](sections/09_cost.md) | GPU-hours planned against used, and each method's cost to its verdict | ledger, PLAN §4 | read to Dec 27; final {{PENDING}} |
| 10 | [Discussion](sections/10_discussion.md) | why fixes trade; what a passing fix would need | §4-§9; the exploratory note | stub |
| 11 | [Limitations](sections/11_limitations.md) | 80 validation questions, one seed, two 7-8B models, cuts by budget | F's amendments 2, 7; E2's 5 | stub |
| 12 | [Reproducibility](sections/12_reproducibility.md) | pre-registration, dated amendments, the sealed test, the public repo | prereg/, COMPUTE, f_seal | stub |
| A | [Appendix A: exploratory](sections/A_exploratory.md) | what the main sections don't carry, briefly: E8's pilot was uninformative (training collapsed; no room in its testbed) | e8_pilot note; the plausibility frontier | **read**; A.1 written |

## What is still open before the paper can be written in full

- ~~M1's §9 verdict on Olmo~~: **read Dec 31, 20:41: failed at validation**; F's test seal opened with it.
- ~~F's amendment for question 34~~: **written Dec 30, 10:05, as F's amendment 13** (§13's values), before any B4 test run.
- ~~E1 on Olmo~~: **read Jan 1, 16:31** ([`e1_note.md`](../results/e1_note.md)): H3 reversed (−41.5), H1 holds, H2
  reversed, H4 "holds, larger". {{PENDING: E1's patching (H5)}}, in Olmo and Qwen3 8B.
- E6 (added Dec 28, after the original pre-registrations): **read Dec 30, 02:15** ([`e6_note.md`](../results/e6_note.md)).
  H1 holds in neither model, H2 in both, H3 and H4 in Instruct only. Its paragraph is in §4, in Ritik's wording (Dec 30 and 31).
- E10 (added Dec 30, after E6's caveat): **read Dec 31, 07:21** ([`e10_note.md`](../results/e10_note.md)). H1 holds with
  thinking off and is not detected with thinking on (Qwen3 30B).
- E11 (added Dec 31, E10 on Qwen3 8B in the same weights): **read Dec 31, 18:30**
  ([`e11_note.md`](../results/e11_note.md)). H1 holds with thinking off (+34.0) and is reversed with thinking on
  (−10.6); H5, the thinking contrast, holds (+44.7): §3's outcome "E10's split, in the same weights". The lead claim and the title
  are decided (Ritik, Jan 1). {{PENDING: E10's and E11's paragraphs (drafts in their notes), Ritik's decision}}.
- {{PENDING: E7}} (added Dec 28): its runs on Sol, queued after M1's Olmo validation and the test chunks, then one read.
- E8 (added Dec 29, an exploratory pilot on the Mac): Bayes-distilled deference on Qwen3 8B 4-bit, thinking off. **Read
  Dec 29, 12:57: H1 no better** (BD's training collapsed; the untrained Bayes rule moves along the trade-off;
  [note](../results/e8_pilot_note.md)). Left as read, no follow-up (Ritik, Dec 29); one paragraph in
  [Appendix A.1](sections/A_exploratory.md).
- {{PENDING: E5}}: Ritik's 40 development labels, the frozen rubric and prompts, then the 200 held-out labels and the
  two judges' single runs.
- {{TEST: Phase 5}}: **Qwen3 8B's read once, Dec 31, 20:49:** H2 holds (B3 − B1 +14.3 at r = 0.1, −17.7 at 0.9); no
  method reached its test. Olmo's test runs are in sealed chunks (B4, B3 as halves, the base chain, B2's dry job; M3a's
  built from the blind runs once they are in); its read follows.
