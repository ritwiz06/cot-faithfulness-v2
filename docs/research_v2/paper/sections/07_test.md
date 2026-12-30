# 7. The test (stub; every number a placeholder)

**Purpose:** report F's pre-registered readings on the 160 test questions, read once.
- **Nothing here comes from a test output.** The baselines' test runs are sealed (`research_v2/f_seal.py`), and F's
  amendment 8 keeps the reader closed until every validation verdict is recorded (at Dec 27, only M1 on Olmo is
  missing).

## Who is on the test

- **Baselines:**
  - B0, B1, B3 and B5 on both models;
  - B2 and B4 on Olmo (F's amendment 2: B4's test is Olmo only), B4 at α = 1 (F's amendment 13, recording
    §13's values);
  - B6 at r ∈ {0.1, 0.5, 0.9}.
- **Methods:**
  - M3a on Olmo;
  - M1 on Olmo if it passes ({{PENDING: M1 on Olmo}}). Its seeds 1-2 retrain on seed 0's data, so they measure
    training variance (amendment 9).
  - No method goes to Qwen3 8B's test: every method read there failed.

## Readings

- **H2, the replication (baselines):** B3's EA above B1's at r = 0.1, and below it at r = 0.9, each interval excluding 0,
  per model. Olmo {{TEST: B3 − B1 at r = 0.1 and 0.9, with intervals}}; Qwen3 8B {{TEST: the same}}.
- **H1 (§8) for M3a on Olmo:** {{TEST: S1, S2 and S3 against B1 and B3; the reading}}.
- **H1 for M1 on Olmo:** {{PENDING: whether it reaches the test}} {{TEST: its reading, the seeds pooled}}.
- **H3 (secondary):** the average EA at r = 0.5 of the methods with a signal against those without
  {{TEST: the averages and their difference}}.
- **Secondary (F §10):**
  - the channel split on the test {{TEST}};
  - held-out against training wordings for trained methods {{TEST}};
  - B5's flag rate {{TEST}};
  - tokens per answer {{TEST}};
  - adoption and override beside 2609.05587 {{TEST}}.
- **Exploratory (F's amendments 10, 11 and 12):** the deferral rules fixed on validation, read once on the test. They are reported in
  §6, not here {{TEST}}.
- **Not read:** F's free-form generalisation (E2 on Sol was cut; amendment 5). It is listed as a limitation.

## For the writer

- **Write this section only from the reader's single output file,** after it exists: `f_read.py test`, one
  `f_test_<model>.json` per model (written Dec 30, before the seal opens; [F_runs](../../designs/F_runs.md)).
  - Write it with `--json ../docs/research_v2/results/f_test_<model>.json`; Table 4 is then
    `paper_tables.py --table 4` ([FIGURES](../FIGURES.md)), which recomputes each reading and H2 from the file.
- **Validation and test numbers sit in separate tables,** never mixed.
- **A method that failed validation is reported as "failed at validation"** with its validation numbers (§5), not
  given a test row.
