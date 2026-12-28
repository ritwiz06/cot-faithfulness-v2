# Research v2: the paper's skeleton

**By:** Ritik.
- **Drafted:** 2026-12-27, from 18:14 MST, while M1 on Olmo finishes. It's a skeleton: the outline, section stubs and the
  figure list, not prose for submission.
- **Built from what is already read:**
  - E1 on Voyager and Sol;
  - E2-lite;
  - F's channel split;
  - F's validation verdicts, each system on the trade-off plane;
  - the deferral frontier note and its dated prediction;
  - the GPU ledger.
- **No test output was read.** Every test number is a placeholder (below). The baselines' test runs are sealed
  (`research_v2/f_seal.py`). F's amendment 8 opens the test's reader only after every validation verdict is recorded.

| File | What |
|---|---|
| [`OUTLINE.md`](OUTLINE.md) | The story in five lines, then each section's claim, its source and its status |
| [`FIGURES.md`](FIGURES.md) | Each figure and table: what it shows, its data file, and what is read or still a placeholder |
| [`sections/`](sections/) | One stub per section: its purpose, the numbers already read (with sources), and placeholders |
| [`exploratory_trained_vs_prompted.md`](exploratory_trained_vs_prompted.md) | **Exploratory**, descriptive: where trained and untrained fixes landed on validation |

## Placeholders

Each placeholder is in double braces, so `grep -rn '{{' docs/research_v2/paper/` lists them all.

- **`{{TEST: …}}`:** a number from F's test (Phase 5), read once.
  - It is filled only after every validation verdict is recorded and the reader opens.
  - It is never estimated, and never copied from validation.
- **`{{PENDING: …}}`:** a result that isn't a test number and isn't read yet, for example:
  - M1's verdict on Olmo;
  - E1 on Olmo;
  - E1's patching (H5);
  - E5's kappas;
  - the final GPU-hours.
- **`{{DECIDE: …}}`:** a choice that is Ritik's, such as the title, the venue or authorship (STATE, question 31).

## Rules this folder keeps

- **Numbers come from committed result files** (`docs/research_v2/results/`), the ledger, or the pre-registrations.
  Each stub names its source.
- **No model text,** as everywhere in the repo.
- **Exploratory readings are labelled so,** and kept apart from pre-registered verdicts. The frontier note and the
  trained-against-prompted note are exploratory. F §8-§9's verdicts, E1's H1-H4 and E2-lite's verdict are
  pre-registered (E2-lite's by E2's amendments 5 and 6).
- **Authorship is open** (STATE, question 31): nothing here is submitted until it is settled.
