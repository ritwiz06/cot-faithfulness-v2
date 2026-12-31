# Pre-registrations

**One file per experiment:** `<ID>_<name>.md` (F, E1, E2, E5, E6, E7, E8, E9, E10, E11). Each is committed **before** the experiment's
first run. New ones start from [`TEMPLATE.md`](TEMPLATE.md).

Each file gives:
- the hypotheses;
- the design;
- the sample size, from a power calculation on v1's effects;
- the metrics;
- the reading rules;
- the success criteria;
- for any trained system, the training check (from Dec 29, [`TEMPLATE.md`](TEMPLATE.md)): before its evaluation is read,
  its final validation loss must clearly beat the best fixed-guess loss, or the run is recorded as a failed training
  run, not a method verdict.

**Tuning uses validation splits only, and each test set is read once.** A change after the first run is a dated
amendment at the end of the file, with its reason; the original text stays.
