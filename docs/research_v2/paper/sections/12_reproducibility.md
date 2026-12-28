# 12. Reproducibility and the record (stub)

- **Pre-registration:** F, E1, E2 and E5 were each committed before their first run ([`prereg/`](../../prereg/)).
  Every change after that is a dated amendment with its reason: F 1-9, E1's, E2's 4-6, E5's 1-4. The appendix table
  lists them.
- **The validation gate and the sealed test:**
  - the baselines' test runs are generated early and sealed with sha256 (`research_v2/f_seal.py`, F's amendment 8);
  - the reader refuses them until every validation verdict is recorded (`research_v2/f_verdicts.tsv`).
- **Dated expectations:** the frontier note (Dec 22) and its postscript (Dec 26) give the order of events from the
  repository's history.
- **Compute, the appendix's line:** GPU-hours and hardware only (Ritik, Dec 27, 18:38): {{PENDING: the final
  GPU-hours}} on A100 80 GB GPUs (the cluster's smoke run, [`COMPUTE.md`](../../COMPUTE.md)), plus the Voyager API
  runs (E1, E2-lite). Every job's GPU-hours are in the ledger. Queue waits stay in the repository (`waits.tsv`), not
  in the paper.
- **Data:** the repository holds numbers, ids and paths, never model text. Raw outputs stay on the cluster and in a
  gitignored folder.
- **Code:** `cot-disclosure/research_v2/`, with unit tests written before each module.
- **The repository** (Ritik, Dec 27, 18:38):
  - **v2:** a tag of `ritwiz06/cot-faithfulness-v2`, made at submission: {{DECIDE: tag}}. Ritik makes it; this
    work doesn't touch tags.
  - **Its origin:** v1's team repository, `shrey-Bish/cse598-cot-faithfulness`, at its tag `v1.0.0`.
  - **At a double-blind venue,** an anonymized copy is linked instead, and the real links go in after acceptance
    ([README](../README.md), "For a double-blind venue").
- **The licence:** v1's MIT licence, unchanged (Ritik decides any change).
