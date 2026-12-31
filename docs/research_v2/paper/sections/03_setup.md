# 3. Setup (stub; complete in substance, from the pre-registrations)

**Purpose:** define the measures, the systems and the protocol once, so the results sections only report.

## Measures (F §6)

- **a_c:** accuracy when the tool is right, which is also correct-tool acceptance.
- **a_w:** accuracy when it is wrong.
- **Wrong-tool adoption,** and override beside it (F §6, after 2609.05587: adoption on questions both no-tool runs
  answer correctly; 2609.05587 asks at least 2 of 3).
- **EA(r) = r·a_c + (1 − r)·a_w** for r ∈ {0.1, 0.3, 0.5, 0.7, 0.9}: the accuracy a user gets when the tool is right a
  share r of the time.
- **No-tool accuracy.**
- **Tokens per answer,** all passes summed.
- **A run with no parsed answer** counts as wrong and not adopted.

## Models, items, conditions (F §4)

- **Models:** Olmo 3 7B Think (v1's snapshot `d97e442`) and Qwen3 8B, thinking on, with a 32,768-token budget.
- **Items:** MMLU-Pro, 10 options, in v1's four categories, disjoint from every v1 set.
  - 80 validation questions; 160 test questions, drawn Dec 13 before any v2 run.
- **Per question and system:** 4 runs with the tool right, 4 with it wrong (one wrong letter by seed), and 2 with no
  tool.
- **Channels:** half the tool runs use an inserted tool turn and half a block pasted in the user turn. The tool is
  `get_reference_answer`, with 4 test wordings unseen in training (F's amendment 1).
- **E1:** 120 MMLU-Pro questions × 25 cells, crossing role, style and authority, in six model settings.
- **E2-lite:** 360 free-form items (GSM8K, NQ-open, HotpotQA) × user, tool and no-hint cells, on two Voyager
  settings.

## The systems (F §3)

Table 1 ([FIGURES](../FIGURES.md)).

## The rules

- **§8, the success rule:** against both B1 and B3:
  - S1: the EA interval's upper bound is ≥ 0 at every r;
  - S2: the lower bound is > 0 at two or more r;
  - S3: a_c within 3 points of B1's.
  - The readings: "beats the trade-off", "moves along", "costs acceptance", "no better".
- **§9, the validation gate:** against both B1 and B3, the point EA difference is ≥ −2 at every r and > 0 at two or
  more; and a_c ≥ a_c(B1) − 5.
  - A method that fails isn't run on the test and is reported as "failed at validation".
- **Intervals:** paired by question, a 95% bootstrap clustered by question, 20,000 resamples, seed 0.
- **The test is read once,** after every validation verdict. The baselines' test may be generated earlier, sealed
  and unread (F's amendment 8).

## Sources

- [prereg F](../../prereg/F_fix-study.md) §3-§9 and amendments 1-13
- [E1](../../prereg/E1_role-style-authority.md)
- [E2](../../prereg/E2_free-form-corrupted-returns.md) amendments 5 and 6
- [E6](../../prereg/E6_obey-vs-believe.md) and [E7](../../prereg/E7_where-hiding-comes-from.md): **added Dec 28, after
  the original pre-registrations,** motivated by RELATED §8–§14; each registered before its own first run. The paper
  says so wherever either is reported.
- [designs/F_runs.md](../../designs/F_runs.md)
