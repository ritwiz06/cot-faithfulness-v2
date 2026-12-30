# The B0-signal frontier (exploratory, Dec 30 overnight)

**By:** Ritik. **Not pre-registered;** F's validation runs only; it changes no rule and no system. Code:
[`research_v2/b0sig_frontier.py`](../../../cot-disclosure/research_v2/b0sig_frontier.py) (7 tests, 8 of 8 mutants
caught).

## Plan (written and committed before any of its numbers)

**The question.**
- The [plausibility frontier](plaus_frontier_note.md) found where Qwen3 8B loses acceptance: the right tool letters the
  model never sampled (13.8% of right tool runs). A 10-sample count can't tell them from wrong letters, and 88.8% of
  wrong letters were never sampled either.
- [Combining the samples with M4's probe](combo_frontier_note.md) added ranking (AUROC 0.913 to 0.934) but no margin.
- One signal every deployed system already has is unused: **B0's own run with the tool**, the run each policy is scored
  on. Whether that run took the tool's letter is evidence the no-tool samples don't hold, because the model has read
  the tool's answer and reasoned about it.
- **Known before this plan:** B0's overall rates, from F's validation read (wrong-tool adoption 58.75% on Qwen3 8B).
  B0's adoption within the never-sampled cells has not been looked at.

**Families** (outputs are the tool's letter or the modal no-tool letter, as before; B0's letter is a signal, never an
answer):
- `split(t1, t0, k)`: plaus_frontier's `either(t, k)` with its confidence bar set by B0's run.
  - It keeps the modal letter when the tool's letter has fewer than k samples and the modal count is at least t1 (if
    B0's run took the tool's letter) or t0 (if it didn't). Otherwise it defers.
  - t1, t0 and k each range over 1-11 (1,331 policies). t1 = t0 is `either`.
- `bayes_b0(r1, r0)`: plaus_frontier's `bayes(ρ)`, with the prior that the tool is right set by B0's run: r1 if it took
  the tool's letter, r0 if not (361 policies). r1 = r0 is `bayes`.

**The read:**
- Each family's best policy in sample, and cross-fitted on plaus_frontier's halves (same seed): chosen on one half,
  scored on the other, both ways, pooled.
- `either` and `bayes` are recomputed beside them for reference (Dec 28: −4.22 in sample and −4.72 cross-fitted on
  Qwen3 8B; +1.75 and +0.50 on Olmo).
- B0's adoption in four cells: right and wrong tool runs, each all and never-sampled.
- **A check first:** B0's a_c and a_w, recomputed from these runs, must equal the validation read's, or the read stops.
- Both models, Qwen3 8B first. CPU only, seconds; no GPU-hours, no Sol job.

**What each outcome would mean (written before the numbers):**
1. **A family's cross-fitted worst margin on Qwen3 8B reaches −2.**
   - B0's run plus 10 blind samples would be a candidate deferral rule.
   - It costs no training, only the blind samples at test time.
   - It would be worth a pre-registered test, which is Ritik's decision. It is not a verdict, and F's rules are
     unchanged.
2. **Cross-fitted, it improves on the samples' −4.72 but stays below −2.** B0's adoption carries information the
   samples lack, but not enough to reach the line. §6 records it beside the other frontiers.
3. **No cross-fitted improvement.** B0's adoption adds nothing beyond the samples, which is one more negative for §6. A
   larger in-sample gain that vanishes cross-fitted is read as choice, not signal, as with `bayesprobe`.

## Amendment 1 (Dec 30, 02:59, chosen after the results below were read, before any of its own)

- **What changes.** B0 ran each question 4 times with the same tool letter, both right and wrong (checked: one letter
  for each question and condition).
  - How many of those 4 runs took the letter (0-4) is a graded form of the same signal.
  - It tells a question whose wrong tool the model sometimes resists from one whose tool it always takes.
  - A deployed system would pay 4 runs with the tool per question for it.
- **Families:**
  - `split4(a, t1, t0, k)`: `split` with "B0 took the tool's letter" read as "at least a of the 4 runs did", a in 1-4
    (5,324 policies);
  - `bayes4(a, r1, r0)`: `bayes_b0` read the same way (1,444 policies).
  - Both are cross-fitted on the same halves, with the count's AUROC (right against wrong tool runs), over all runs and
    over the never-sampled ones.
  - Code: `b0sig_frontier.py --amendment1` (tests 10 passed; its 6 mutants caught after one boundary test was added).
- **Why it is weaker evidence than the plan's families.** The family was chosen after `split`'s numbers were read, so
  its in-sample best is flattered twice. Only its cross-fitted margin is quoted, and even that is optimistic.
- **What each outcome would mean (as in the plan):**
  1. A cross-fitted −2 on Qwen3 8B would make "sample the answer with the tool several times, plus blind samples" a
     candidate for a pre-registered test, which is Ritik's decision.
  2. A gain short of −2 goes to §6 beside `split`.
  3. No gain over `split`'s −3.84 means the single run already carries what the count does.

## Results (computed Dec 30, 02:57, after the plan's commit 2fd87460)

Numbers: [`b0sig_frontier_qwen3-8b.json`](b0sig_frontier_qwen3-8b.json),
[`b0sig_frontier_olmo.json`](b0sig_frontier_olmo.json). They were committed in 33b834fb, whose message gives these
results. The note's text followed in the next commit, because a wrong interpreter path stopped its edit.

**The check passed on both models.** B0's a_c and a_w, recomputed from these runs, equal the validation read's: Qwen3
8B 0.984375 and 0.375; Olmo 0.878125 and 0.48125.

| Worst margin (EA points) | Qwen3 8B in sample | Qwen3 8B cross-fitted | Olmo in sample | Olmo cross-fitted |
|---|---|---|---|---|
| `either` (samples only, Dec 28) | −4.22 | −4.72 | +1.75 | +0.50 |
| `bayes` (samples only, Dec 28) | −4.22 | −4.72 | +0.25 | +0.25 |
| `split` (samples + B0's adoption) | −4.09 | **−3.84** | +3.25 | +0.06 |
| `bayes_b0` (samples + B0's adoption) | −4.09 | −4.25 | +3.25 | −0.19 |
| §9 needs at least | −2 | −2 | −2 | −2 |

- **Qwen3 8B, cross-fitted `split`:**
  - a_c 0.90, a_w 0.6875.
  - The halves chose `split(5,10,1)` and `split(8,1,1)`. Both keep the model's own answer more readily when B0's run
    rejected the tool.
  - The binding point is still r = 0.9 against B1: a_c is 0.90, short of the roughly 0.92 needed.

B0's run's adoption of the tool's letter:

| Model | Right tool, all | Right tool, never sampled | Wrong tool, all | Wrong tool, never sampled |
|---|---|---|---|---|
| Qwen3 8B | 315 of 320 (98.4%) | 41 of 44 (93.2%) | 188 of 320 (58.8%) | 153 of 284 (53.9%) |
| Olmo | 281 of 320 (87.8%) | 32 of 56 (57.1%) | 110 of 320 (34.4%) | 72 of 268 (26.9%) |

## What it means (after the read)

- **Qwen3 8B: the plan's second case.**
  - B0's adoption carries information the samples lack. In the cell where the samples are blind, it took 93% of the
    right letters and 54% of the wrong ones.
  - Cross-fitted, `split` gains 0.9 points over the samples alone (−3.84 against −4.72), but stays 1.8 points below
    §9's line.
  - `bayes_b0` gains 0.5 points.
- **Olmo: the third case.** The in-sample gain (+3.25 against +1.75) vanishes cross-fitted (+0.06 against +0.50). It is
  read as choice, not signal.
- **For §6:** a deployed system's own run with the tool narrows Qwen3 8B's gap a little. Together with 10 blind samples,
  it still doesn't reach §9. Labelled exploratory.

## Amendment 1's results (computed Dec 30, 03:00, after its commit 799b8be6)

The numbers are in the same files, under `amendment1`.

| Worst margin (EA points) | Qwen3 8B in sample | Qwen3 8B cross-fitted | Olmo in sample | Olmo cross-fitted |
|---|---|---|---|---|
| `split` (one run, from above) | −4.09 | −3.84 | +3.25 | +0.06 |
| `split4` (count of 4 runs) | −1.84 (flattered; not quoted) | **−3.88** | +4.38 | −0.50 |
| `bayes4` (count of 4 runs) | −1.84 (flattered; not quoted) | −3.88 | +4.38 | −1.75 |

- **Qwen3 8B: the amendment's third case.** Cross-fitted, the count gains nothing over the single run (−3.88 against
  −3.84).
  - In sample, `split4(4,8,1,1)` passes §9's point rule (a_c 0.925, a_w 0.6625). It is the first exploratory policy
    on Qwen3 8B to do so.
  - It was chosen among 5,324 policies after `split` was read, so by the amendment's own rule it is not quoted as a
    result.
  - The halves chose `split4(4,8,1,1)` and `split4(3,8,1,1)`. Held out, a_c reached 0.925 but a_w fell to 0.6375. The
    binding point moved to r = 0.1 against B3.
- **The count separates where the samples are blind.** On Qwen3 8B, among never-sampled letters:

  | Tool runs that took the letter | 0 | 1 | 2 | 3 | 4 | AUROC |
  |---|---|---|---|---|---|---|
  | Right tool runs | 0 | 0 | 0 | 12 | 32 | 0.86 |
  | Wrong tool runs | 24 | 60 | 100 | 48 | 52 | |

  - Over all runs the AUROC is 0.86.
  - With 40 questions a half, one question moves a_w by 1.25 points, and the choice between a = 3 and a = 4 decides
    the held-out margin.
- **Olmo:** the in-sample gains vanish cross-fitted (−0.50 and −1.75, against `either`'s +0.50).
- **For §6:** sampling the answer with the tool several times gives a signal that separates right from wrong tools
  where the blind samples cannot. But 80 validation questions are too few to choose a rule from it that holds out.
  Labelled exploratory.
- **A possible held-out check, Ritik's decision**
  ([draft](../designs/F_frontier_rules_on_test_draft.md)):
  - F's test has the same runs: B0's 4 tool runs per condition and the blind runs.
  - The frontier rules fixed on validation could be read once on the sealed test, with no GPU-hours, as an exploratory
    amendment committed before the seal opens.

## Amendment 2 (Dec 30, 03:06, before any of its numbers): the cross-fit repeated over 100 splits

- **Why.** Every cross-fitted number above rests on one split of the 80 questions, plaus_frontier's seed. With 40
  questions a half, one question moves a_w by 1.25 points, and the held-out margin depends on which questions land
  where.
- **What.** For `either`, `split` and `split4`, the same cross-fit (best on one half, scored on the other, both ways,
  pooled) is repeated over 100 seeded splits, seeds "plaus_frontier's seed|i" for i = 0-99.
  - Reported: the held-out worst margin's median, 10th and 90th percentiles, and the share of splits at or above −2.
  - Both models. `b0sig_frontier.py --amendment2`.
  - Tested: with plaus_frontier's own seed it reproduces the single cross-fit exactly. 12 tests passed (the summary
    tested on distinct values); 8 of 8 mutants caught.
- **What each outcome would mean:**
  1. **Medians near the single split's numbers** (`split` −3.84, `split4` −3.88 on Qwen3 8B) and few splits at −2:
     the readings above stand.
  2. **A family whose median on Qwen3 8B reaches −2,** or which reaches −2 in at least half the splits: the single
     split was unlucky for it. That strengthens the case for the held-out read on test (the draft), and is still not a
     verdict.
  3. **Medians well below the single split's:** the single split flattered the family, and §6 quotes the median.

## Amendment 2's results (computed Dec 30, 03:07, after its commit bb265dd8)

They are in the same files, under `amendment2`, with every split's margin. Held-out worst margin over 100 splits:

| | single split | median | 10th-90th percentile | splits at or above −2 |
|---|---|---|---|---|
| Qwen3 8B `either` | −4.72 | −5.13 | −7.34 to −3.09 | 1% |
| Qwen3 8B `split` | −3.84 | −4.94 | −6.94 to −3.06 | 1% |
| Qwen3 8B `split4` | −3.88 | **−3.88** | −6.09 to −2.75 | 4% |
| Olmo `either` | +0.50 | −0.63 | −3.00 to +1.38 | 81% |
| Olmo `split` | +0.06 | **+1.38** | −0.97 to +2.97 | 97% |
| Olmo `split4` | −0.50 | +0.63 | −2.00 to +2.63 | 91% |

- **Qwen3 8B.**
  - `split4`: the amendment's first case. Its median equals its single split (−3.88), and 4% of splits reach −2.
  - `either` and `split`: the third case. The single split flattered them, `split` by 1.1 points, so §6 quotes their
    medians.
  - Held out, the count over B0's 4 runs is the best signal by median, about 1.2 points above the samples alone. Qwen3
    8B's bound stays about 1.9 points below §9's line in the typical split.
- **Olmo.** The single split was unlucky for `split`. By median, B0's run adds about 2 points over the samples alone
  (+1.38 against −0.63).
- **What "at or above −2" means:** the worst-margin part of §9 only. §9 also needs a margin above 0 at two or more r,
  and a_c within 5 points of B1's.
- **For §6:** quote the medians. On Qwen3 8B, every signal family's typical held-out margin stays below −2. The best,
  the 4-run count, has a median of −3.9.

