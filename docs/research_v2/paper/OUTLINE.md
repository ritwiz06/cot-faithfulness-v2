# The paper's outline

**By:** Ritik. Drafted Dec 27, 2026. Placeholders: `{{TEST: …}}`, `{{PENDING: …}}`, `{{DECIDE: …}}` ([README](README.md)).

**Working title** (Ritik, Dec 27, 18:38): "Trusted by Role: How Reasoning Models Defer to Tools, Hide It, and Why Fixes
Trade Off".
- **It names the three findings:** the tool's role carries the trust (E1, E2-lite); the answer hides its source
  (disclosure, §8); and fixes trade off (F, §5-§7).
- **"Hide It" is conditional.** It stays only if E5's disclosure judge passes (kappa ≥ 0.6 against Ritik's labels, by
  E5's rule). Until one does, the disclosure claim rests on keyword counts. If none passes: {{DECIDE: title wording on
  disclosure}}.
- v1's question, "Do thinking modes make chain-of-thought more honest?", is no longer the paper's centre.

**Authors:** {{DECIDE: authorship, STATE question 31; settled before any submission}}. Still open (Ritik, Dec 27).

## The story in five lines

1. **Tools pull.** The same wrong answer is followed far more often when a tool returns it than when the user states
   it. This held on 4 of 5 model settings read so far, and on free-form questions (E1, E2-lite). It isn't universal:
   Gemma 4 reverses it.
2. **Fixes trade.** v1 found that every fix moved along one trade-off: a model that resists wrong tool answers also
   takes fewer right ones. v2 pre-registered a rule for beating it: expected accuracy (EA) over the tool's reliability
   r, against the instruction (B1) and consistency training (B3), with a validation gate before any test run.
3. **On validation, one of the eight method-model pairs read so far passed:** M3a on Olmo, a prompted two-pass
   self-check. The other seven failed the gate.
   - M1 on Olmo is the ninth, still to be read.
   - Five pairs weren't run: M2 on both models, M3b on Qwen3 8B, and M3c on both (F's amendments 2 and 7).
4. **A dated prediction held.** An exploratory frontier, written before M1 on Qwen3 8B was trained, said no
   confidence-based deferral could pass there even in principle. M1's read confirmed it.
5. **The test,** read once: {{TEST: the baselines' H2 replication, and H1 for each method that passed validation}}.

## Sections

| § | Section | Its claim | Source | Status |
|---|---|---|---|---|
| 0 | [Abstract](sections/00_abstract.md) | the five lines above | all below | stub; test numbers are placeholders |
| 1 | [Introduction](sections/01_introduction.md) | deference to tools is a faithfulness problem, and v1 found that fixes trade | v1's FINDINGS item 7; PLAN §1 | stub |
| 2 | [Related work](sections/02_related.md) | over-reliance on tools is shown (2609.05587), but not the trade-off measured over reliability, nor a fix built on a signal | RELATED.md | stub |
| 3 | [Setup](sections/03_setup.md) | a_c, a_w and EA(r); the models, items, channels and gate; everything pre-registered | prereg F, E1, E2, E5 | stub, complete in substance |
| 4 | [Why tools pull](sections/04_why_tools_pull.md) | position (role) moves adoption most; style and claimed authority little or the other way | E1, E2-lite, the channel split | **read**, except Olmo's E1 and H5 |
| 5 | [The fixes on validation](sections/05_fixes_on_validation.md) | eight systems on each model's trade-off plane; only M3a on Olmo passes | f_validation JSONs | **read**, except M1 on Olmo |
| 6 | [The deferral frontier](sections/06_frontier.md) | self-consistency can't separate right from wrong answers sharply enough on Qwen3 8B; dated, then confirmed | f_frontier note and postscript | **read** (exploratory) |
| 7 | [The test](sections/07_test.md) | H1 per surviving method, H2, H3 | sealed test runs | **all placeholders** |
| 8 | [Disclosure](sections/08_disclosure.md) | whether each fix's answers say they used or rejected the tool | E5 (judges against Ritik's labels) | {{PENDING: E5}}; keyword counts until a judge passes |
| 9 | [Cost](sections/09_cost.md) | GPU-hours planned against used, and each method's cost to its verdict | ledger, PLAN §4 | read to Dec 27; final {{PENDING}} |
| 10 | [Discussion](sections/10_discussion.md) | why fixes trade; what a passing fix would need | §4-§9; the exploratory note | stub |
| 11 | [Limitations](sections/11_limitations.md) | 80 validation questions, one seed, two 7-8B models, cuts by budget | F's amendments 2, 7; E2's 5 | stub |
| 12 | [Reproducibility](sections/12_reproducibility.md) | pre-registration, dated amendments, the sealed test, the public repo | prereg/, COMPUTE, f_seal | stub |

## What is still open before the paper can be written in full

- {{PENDING: M1's §9 verdict on Olmo}}: the last validation verdict before Phase 5.
- {{PENDING: F's amendment for question 34}}: M1's DPO learning rate on Olmo and B4's α on Olmo (α = 1, read Dec 27),
  before any M1 or B4 test run.
- {{PENDING: E1 on Olmo}}: 1,064 of 3,000 runs saved at Dec 27, 17:30. Then E1's patching (H5).
- {{PENDING: E5}}: Ritik's 40 development labels, the frozen rubric and prompts, then the 200 held-out labels and the
  two judges' single runs.
- {{TEST: Phase 5}}: the baselines' test is running in sealed chunks (3,732 of 5,760 on Qwen3 8B's base chain at
  Dec 27, 17:30), and the methods' test follows the last verdict.
