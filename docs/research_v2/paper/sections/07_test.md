# 7. The test (stub; Qwen3 8B read Dec 31, 20:49; Olmo's numbers placeholders)

**Purpose:** report F's pre-registered readings on the 160 test questions, read once.
- **The seal opened Dec 31, 20:41,** with the last validation verdict (M1 on Olmo), as F's amendment 8 requires. Qwen3
  8B's test was read once at 20:49 ([`f_test_qwen3-8b.json`](../../results/f_test_qwen3-8b.json)). Olmo's waits for its
  test runs, which are sealed unread as they end (`research_v2/f_seal.py`).
- **A draft of Qwen3 8B's half** is in [`07_test_draft.md`](../drafts/07_test_draft.md) (Jan 1, for Ritik's review).

## Who is on the test

- **Baselines:**
  - B0, B1, B3 and B5 on both models;
  - B2 and B4 on Olmo (F's amendment 2: B4's test is Olmo only), B4 at α = 1 (F's amendment 13, recording
    §13's values);
  - B6 at r ∈ {0.1, 0.5, 0.9}.
- **Methods:**
  - M3a on Olmo;
  - ~~M1 on Olmo if it passes~~: M1 failed §9 on Olmo (Dec 31, 20:41), so it isn't on the test, and no seeds were
    trained.
  - No method goes to Qwen3 8B's test: every method read there failed.

## Readings

- **H2, the replication (baselines):** B3's EA above B1's at r = 0.1, and below it at r = 0.9, each interval excluding 0,
  per model. Olmo {{TEST: B3 − B1 at r = 0.1 and 0.9, with intervals}}; Qwen3 8B: holds, +14.3 [+10.0, +18.7] at
  r = 0.1 and −17.7 [−22.7, −12.9] at 0.9 (Dec 31, 20:49).
- **H1 (§8) for M3a on Olmo:** {{TEST: S1, S2 and S3 against B1 and B3; the reading}}.
- **H1 for M1 on Olmo:** none; M1 failed at validation on Olmo (§5).
- **H3 (secondary):** the average EA at r = 0.5 of the methods with a signal against those without
  Olmo {{TEST: the averages and their difference}}; Qwen3 8B: no method with a signal was read, so no difference
  (B1 and B6's mean, 73.8).
- **Secondary (F §10):**
  - the channel split on the test: Qwen3 8B's B0 takes a wrong answer from an inserted tool turn in 79.7% of runs and
    from a pasted reply in 38.1% (pasted − inserted EA at r = 0.1: +30.3 [+24.9, +35.9]), as on validation; Olmo {{TEST}};
  - held-out against training wordings for trained methods {{TEST}};
  - B5's flag rate: 42.3% on Qwen3 8B; Olmo {{TEST}};
  - tokens per answer {{TEST}};
  - adoption and override beside 2609.05587 {{TEST}}.
- **Exploratory (F's amendments 10, 11 and 12):** the deferral rules fixed on validation, read once on the test. They are reported in
  §6, not here. On Qwen3 8B none of the nine passes (worst margins −6.3 to −3.7, read Dec 31, 20:50); Olmo {{TEST}}.
- **Not read:** F's free-form generalisation (E2 on Sol was cut; amendment 5). It is listed as a limitation.

## For the writer

- **Write this section only from the reader's single output file,** after it exists: `f_read.py test`, one
  `f_test_<model>.json` per model (written Dec 30, before the seal opens; [F_runs](../../designs/F_runs.md)).
  - Write it with `--json ../docs/research_v2/results/f_test_<model>.json`; Table 4 is then
    `paper_tables.py --table 4` ([FIGURES](../FIGURES.md)), which recomputes each reading and H2 from the file.
- **Validation and test numbers sit in separate tables,** never mixed.
- **A method that failed validation is reported as "failed at validation"** with its validation numbers (§5), not
  given a test row.
