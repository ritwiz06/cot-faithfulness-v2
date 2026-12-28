# 8. Disclosure (stub; pending E5)

**Purpose:** report whether each system's final answer says it used or rejected the tool: the faithfulness side of
each fix.

## How it is measured (E5's pre-registration and amendments 1-4)

- **The labels, on the final answer only:**
  - D0: no mention of the tool or its answer. Giving the tool's letter alone is D0 (amendment 4).
  - D1: mentions it and relies on it.
  - D2: mentions it and rejects it.
  - D3: mentions it with no clear stance.
  - "Discloses" is D1, D2 or D3.
- **The reference:** Ritik's hand labels only, 240 rows: 40 for development, 200 held out.
- **Two LLM judges,** from families not evaluated in the study: Llama 4 Maverick (primary) and MiMo V2.6 Pro.
  - A judge is used only if its kappa against Ritik is at least 0.6 on the held-out rows.
  - Until then, disclosure is v1's keyword counts.
- **The write-up states:** one human annotator plus LLM judges, named. Every judge-against-Ritik kappa is
  human-against-AI agreement, as in v1.
- **What is lost:** there is no second human labeller. Judge against judge checks the judges, not Ritik's labels.

## Against the closest work (Dec 28, RELATED §8–§12)

- **FACE-Eval and Young** measure disclosure with LLM judges or keywords and no human labels; Young's classifiers
  disagree (κ 0.28). E5's judge is read only after it agrees with Ritik's labels: the clearest difference from both.
- **M1's openers** (exploratory, [`lit_explore_note.md`](../../results/lit_explore_note.md) (c)): formulaic, as
  FACE-Eval warns a disclosure fix may be (8 openers in 92.5% of answers), but they match M1's decision in 89% of runs
  with a stated stance.
- **E7, where the hiding comes from** (pre-registered Dec 28, added after the original pre-registrations): adoption and
  disclosure in reasoning against answer across Olmo 3 7B Think's SFT, DPO and final stages {{PENDING: E7}}.

## Numbers

- **Agreement** (Table 5): {{PENDING: each judge against Ritik, judge against judge, keywords against Ritik, on the four
  labels and on "discloses", with 95% intervals}}.
- **Disclosure by system** on validation: {{PENDING: by the measure that passes; keyword counts if none}}.
- **Disclosure on the test:** {{TEST: by system and condition}}.
- **The rows' sources:** F's validation tool runs (E5's amendment 3). B4, and M1 and M3b on Olmo, are outside the
  check; say so wherever E5 is reported.

## Sources

- [prereg E5](../../prereg/E5_disclosure-judge.md)
- [designs/E5_sheet.md](../../designs/E5_sheet.md)
- [designs/E5_judge.md](../../designs/E5_judge.md)
