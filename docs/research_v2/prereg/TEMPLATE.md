# Pre-registration template

Copy this to `<ID>_<name>.md`, fill in each section and commit it **before** the experiment's first run. The sections
follow E6, E7 and E8. A section that doesn't apply says "None" and why, rather than being dropped.

```markdown
# Pre-registration <ID>: <name>

**By:** <author>.
- **Written:** <date>, <time> MST (from `date`), before any <ID> model call.
- **Branch:** `research-v2`.
- **Status:** registered. Changes after this commit are dated amendments in §11.

## 1. The question
## 2. Design
   Models, items (the draw, its seed, its exclusions), cells, systems, and for any trained system its training
   (data, target, loss, optimizer, learning rate, steps) and **its training check** (below).
## 3. Hypotheses
   One primary, with its reading rule; secondary and descriptive ones marked as such.
## 4. Sample size
## 5. Analysis
## 6. Compute
## 7. Order
   Code, tests and items committed; a dry run; the runs; the training check; then the read.
## 8. Text
   What, if any, model text is saved (tracked files hold numbers, ids and paths only).
## 9. Known when this was written
## 10. What would change the plan
## 11. Amendments
```

## The training check (every trained system; Ritik, Dec 29)

**Before a trained system's evaluation is read, its final validation loss must clearly beat the best fixed-guess loss.
If it doesn't, the run is recorded as a failed training run, not as a verdict on the method.**

- **Validation loss:** the training loss on held-out examples from the training split (never evaluation items), at
  the end of training.
- **The best fixed-guess loss** is the lowest loss reachable by giving every example the same output, whatever the
  input. The pre-registration states which of these it uses, or defines its own:
  - **cross-entropy against a target distribution or label:** the loss of the targets' mean distribution, the same for
    every example;
  - **token-level SFT:** the loss of a single unigram distribution over the target tokens;
  - **DPO or another pairwise preference loss:** ln 2 (0.693), the loss of preferring neither answer.
- **"Clearly":** the final validation loss is at most 90% of the fixed-guess loss, unless the pre-registration sets
  another margin before the run (confirmed by Ritik, Dec 29, with the next bullet).
- **For fine-tuning a pretrained model with token-level SFT,** the unigram bar is easy to clear. Report the starting
  model's validation loss beside it.
- **A failed check:**
  - the training run is recorded as failed, with both losses;
  - its evaluation may be run and saved, but it isn't read as a verdict;
  - any retraining is a dated amendment made before that evaluation is read.
- **Why:** E8's distilled model ended at a training loss of 2.35, against 2.26 for one fixed letter distribution. It
  answered every question with the same letter, and the read reported that as "no better" before the collapse was
  found ([E8's note](../results/e8_pilot_note.md)).
