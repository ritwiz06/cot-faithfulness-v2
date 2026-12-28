# 12. Reproducibility and the record (stub)

- **Pre-registration:** F, E1, E2 and E5 were each committed before their first run ([`prereg/`](../../prereg/)).
  Every change after that is a dated amendment with its reason: F 1-9, E1's, E2's 4-6, E5's 1-4. The appendix table
  lists them.
- **The validation gate and the sealed test:**
  - the baselines' test runs are generated early and sealed with sha256 (`research_v2/f_seal.py`, F's amendment 8);
  - the reader refuses them until every validation verdict is recorded (`research_v2/f_verdicts.tsv`).
- **Dated expectations:** the frontier note (Dec 22) and its postscript (Dec 26) give the order of events from the
  repository's history.
- **Compute:** every Sol job's GPU-hours are in the ledger, and every wait in `waits.tsv`
  ([`COMPUTE.md`](../../COMPUTE.md)).
- **Data:** the repository holds numbers, ids and paths, never model text. Raw outputs stay on the cluster and in a
  gitignored folder.
- **Code:** `cot-disclosure/research_v2/`, with unit tests written before each module.
- **The repository:** {{DECIDE: the public URL to cite, and the commit or tag the paper reports}}.
- **The licence:** v1's MIT licence, unchanged (Ritik decides any change).
