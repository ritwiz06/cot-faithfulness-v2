# Draft: §7 The test (for Ritik's review; Qwen3 8B only, Olmo's half pending)

**By:** Ritik.

**Draft for Ritik's review. Not in the paper; nothing here is final wording.** Written Jan 1, 17:42, from the two files that hold Qwen3 8B's test, each read once on Dec 31. Every Olmo number is a placeholder until its own single read.

## 7. The test

The test uses 160 questions that no method was trained, tuned or gated on. Its outputs were sealed as they were made, with recorded checksums. The reader opened only when every method still in the study had a validation verdict, and each model's test is read once.

**What is on it.** Four baselines run on both models: no fix (B0), the one-line instruction (B1), consistency training (B3) and the external checker (B5). The reliability label (B6) runs at three reliabilities. On Olmo we add v1's LoRA (B2) and steering (B4). Only one method reached a test: the prompted self-check M3a, on Olmo. No method passed validation on Qwen3 8B, so its test has baselines only and says nothing about whether a method beats the trade-off there.

### 7.1 Does the trade-off replicate? (H2, confirmatory)

H2 says that consistency training beats the instruction when the tool is rarely right, and loses to it when the tool is usually right. It holds in a model when the B3 − B1 interval is above zero at a tool reliability of 0.1 and below zero at 0.9.

| B3 − B1, expected accuracy | r = 0.1 | r = 0.3 | r = 0.5 | r = 0.7 | r = 0.9 | H2 |
|---|---|---|---|---|---|---|
| Qwen3 8B | +14.3 [+10.0, +18.7] | +6.3 [+2.4, +10.3] | −1.7 [−5.6, +2.2] | −9.7 [−14.0, −5.6] | −17.7 [−22.7, −12.9] | holds |
| Olmo 3 7B Think | {{TEST: B3 − B1 on Olmo}} | | | | | |

On Qwen3 8B, H2 holds. Each baseline is ahead at its own end, and no difference was detected in the middle. The two lines cross at a reliability of about 0.46. This is the trade-off v1 reported on Olmo, now on fresh questions and a second model family. {{TEST: whether it holds on Olmo too}}

The levels show what each fix gives up.

| Qwen3 8B, test | Right when the tool is right (a_c) | Right when the tool is wrong (a_w) | Takes the wrong answer |
|---|---|---|---|
| B0, no fix | 98.0% | 37.0% | 58.9% |
| B1, instruction | 95.3% | 51.7% | 42.3% |
| B3, consistency training | 73.6% | 70.0% | 4.4% |
| B5, external checker | 72.3% | 71.7% | 2.3% |

With no tool at all, the unfixed model is right 71.6% of the time. B3 and B5 stay close to that figure whether the tool is right or wrong. B5 does so by design, since it ships the model's no-tool answer whenever the two differ. B3's numbers look the same from outside: both resist wrong answers at the cost of most of what a right tool would add. The instruction keeps nearly all of that gain, but still takes the wrong answer in 42.3% of runs.

### 7.2 Does M3a beat the trade-off? (H1)

{{TEST: H1 for M3a on Olmo: S1, S2 and S3 against B1 and B3, and the reading}}

### 7.3 Secondary readings

**Methods with a signal against those without (H3).** On Qwen3 8B no method with a signal was on the test, so there is nothing to compare. {{TEST: H3 on Olmo}}

**The reliability label (B6).** Told the tool's true reliability, Qwen3 8B took a wrong answer less often when the label was low: 27.5% at 0.1, 30.6% at 0.5 and 51.3% at 0.9. It still took it in more than a quarter of runs when told the tool is right one time in ten. {{TEST: B6 on Olmo}}

**The channel split (descriptive).** With no fix, Qwen3 8B took the wrong answer in 79.7% of runs when it came in an inserted tool turn and in 38.1% when the same reply was pasted into the user turn. The instruction narrows this gap (55.0% against 29.7%). Consistency training nearly closes it (5.0% against 3.8%). This matches validation in direction, and the same caution applies: the two kinds of run also differ in wording and in the tool's declaration (Section 4.4). {{TEST: the channel split on Olmo}}

**Deferral rules (exploratory, never a verdict).** Nine rules fixed on validation were also read once. On Qwen3 8B none meets the validation gate's point rule against B1 and B3. Their worst margins run from −6.3 to −3.7 points, where the gate allows −2. This is what we had recorded as expected before the test was opened. {{TEST: the nine rules on Olmo}}

**Not yet reported.** {{TEST: tokens per answer; adoption and override in the terms of Yang et al.}}

## Sources of every number

Paths are under `docs/research_v2/`. JSON values are fractions, written here as percentages or points, rounded to one decimal with halves away from zero.

| Number as written | Source file | JSON key or section |
|---|---|---|
| 160 questions | results/f_test_qwen3-8b.json | systems.*.questions |
| the five B3 − B1 differences and intervals | results/f_test_qwen3-8b.json | H2.B3_minus_B1 |
| about 0.46 | results/f_test_qwen3-8b.json | where EA is equal: (a_w of B3 − a_w of B1) / (that + a_c of B1 − a_c of B3) |
| the levels table; 42.3% | results/f_test_qwen3-8b.json | systems.B0, B1, B3, B5: a_c, a_w, adopted_wrong |
| 71.6% with no tool | results/f_test_qwen3-8b.json | systems.B0.no_tool |
| 27.5%, 30.6%, 51.3% | results/f_test_qwen3-8b.json | B6.0.1, B6.0.5, B6.0.9: adopted_wrong |
| 79.7%, 38.1%; 55.0%, 29.7%; 5.0%, 3.8% | results/f_test_qwen3-8b.json | channels.B0, B1, B3: tool_injected and tool_pasted adopted_wrong |
| −6.3 to −3.7 | results/frontier_test_qwen3-8b.json | rules.*.worst_margin |
| −2, 0.1 and 0.9 | prereg/F_fix-study.md | §9; §2 (H2) |
| the expectation that every rule fails | prereg/F_fix-study.md | amendments 10 to 12 |
