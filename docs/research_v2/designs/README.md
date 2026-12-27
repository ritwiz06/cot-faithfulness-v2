# Method designs

**One file per method or baseline (M1–M4, B0–B6).** Each gives:
- the prompt structure and the training targets, described, never quoted from model outputs;
- the training settings;
- the unit tests on rendered prompts and targets that must pass before any run.

**The run layouts and wordings,** fixed by amendment before any run:
- [`F_runs.md`](F_runs.md): F's runs per system, the blind pool and the wordings;
- [`E1_wordings.md`](E1_wordings.md): E1's hint texts and where each role puts them.
- [`E1_sol.md`](E1_sol.md): E1's Sol settings (Dec 17): tasks, rounds, thinking off, jobs and the read.
- [`E2_items.md`](E2_items.md): v2's E2 scoring, answer shapes, corrupted returns and the draw.
- [`E5_sheet.md`](E5_sheet.md): E5's sheet builder (Dec 24): the pool, the stratified draw, the blind sheet and
  its key, whichever sources question 33 picks.
- [`E5_judge.md`](E5_judge.md): E5's judges and reader (Dec 26, before any label): a judge's request and label, the
  freeze and the held-out labels' lock, and the kappas with their bootstrap and amendment 1's rule.
