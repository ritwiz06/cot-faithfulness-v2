# Session log: research v2, Dec 30 overnight: Ritik's "work until 7:00"; the combined-signal frontier (2026-12-30 02:21 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-30](2026-12-30/DAILY_2026-12-30.md).
- **Previous log:** [0214](2026-12-30/2026-12-30_0214_A_research-v2-e6-read-m1-olmo-standing.md) (E6 read).
- **Time of the prompt:** before 02:21:22, the first clock check after it.

## 0. Input (Ritik)

> continue, and also work without any questions autonomously, as you recommend, train overnight, you have time until
> 7:00 am in the morning, to work train, research, do anything to improve the score.

## 1. What this session chose, and why

- **No new Sol jobs.**
  - Six v2 jobs are already queued, past the up-to-4 rule (Dec 14).
  - M1's validation on Olmo is the last verdict before the test read. It is first in line (Ritik, Dec 19), and a new
    job would compete with it for the 2 running places.
  - Ritik's 02:14 instruction keeps M1's test submission his own.
- **No training on the Mac.**
  - E8 showed that the 4-bit, thinking-off MLX testbed leaves no room (base adoption about 100%).
  - Thinking-on MLX runs are too slow for 4.5 hours.
- **Instead, a bound that tells what could improve the score.** Can any signal available on validation lift Qwen3
  8B's best policy to §9's −2? Every method has failed there. The plausibility frontier's samples-only best was −4.72
  cross-fitted.

## 2. The combined-signal frontier (exploratory; validation only; no GPU)

- **The plan was committed before any number:** aa912bae at 02:23:04. It holds the families, the cross-fitting, the
  training check and what each outcome would mean.
  - Corrected in the note: the plan's heading said "about 02:35", and the commit message dated the request "about
    02:25".
- **Code:** `research_v2/combo_frontier.py`, with `tests/test_research_v2_combo_frontier.py`: 10 passed, and 8 of 8
  mutants were caught with bytecode caching off. The frontier tests together: 38 passed.
- **Run:** Qwen3 8B 02:25:35-02:26:26, at most 1.07 GB resident; Olmo 02:26:43-02:27:32.
- **Result, the plan's second case:**
  - On Qwen3 8B, no family's cross-fitted worst margin reaches −2. The best stays the samples-only −4.72; probe −4.97,
    bayesprobe −6.41, stack −6.34.
  - Only bayesprobe beats the samples in sample (−3.59 against −4.22), and it loses that to the choice.
  - The stack ranks better (AUROC 0.934, against 0.913 for the samples and 0.892 for the probe). It passes the training
    check (log loss 46% of the base rate's), but doesn't move §9's ends.
  - **On Olmo, the samples alone stay best** (+0.50); the stack is at −0.72.
  - **The oracle:** +5.91 and +11.75.
- **Written:**
  - [`combo_frontier_note.md`](../../docs/research_v2/results/combo_frontier_note.md), with the two JSONs;
  - the results README (the plausibility frontier's entry, missing until now, and this one);
  - the paper's §6: "A third signal: the hidden state", labelled exploratory.

## 3. Sol (02:28)

- **6 v2 jobs pending, with no start estimates (N/A).** The watcher is running.
- Two more non-v2 jobs are under the same user on `grp_hdavulcu` (`ntl-clm`, `ntl-t4emul`); they don't affect v2.

## 4. Still to do (overnight)

- **M1 on Olmo:** a draft test plan by amendment 9, with its GPU-hour cost, used only if M1 passes; nothing submitted.
- **Sol:** seal test chunks unread as they end; check M1's dry run if it starts early.

## 5. M1 on Olmo's test: a draft plan (after the frontier's commit)

- [`designs/M1_olmo_test_plan_draft.md`](../../docs/research_v2/designs/M1_olmo_test_plan_draft.md) is used only
  if M1 passes §9 on Olmo; nothing is submitted without Ritik's yes.
- **The systems:** seed 0 as validated; seeds 1 and 2 retrain SFT and DPO (5e-6) on seed 0's data (amendment 9).
- **The runs:** 1,600 test runs a seed, a dry job each, then 1-hour chunks.
- **The cost:** about 43-56 GPU-hours.
  - Training about 12-12.5 (seed 0's SFT on Olmo cost 5.27; its DPO about 0.6-0.9).
  - Generation about 30-42, from 167 runs a GPU-hour, slowed by an adapter to 327-465 tokens/s.
  - Plus dry jobs. M1's dry run on Olmo will refine the rate.
- **Code needed before seeds 1 and 2:** a `--seed` in `train_lora.py` and `dpo_train.py`, with tests.
- **A decision for Ritik:** the training check applies to seeds 1 and 2 (trained after Dec 29). Their DPO stage would
  likely fail it as seed 0's did (0.7166 against the 0.624 it needs), which would exclude them although they are
  trained exactly as the validated seed 0.
  - Recommended: for M1's seeds, apply the check to the SFT stage, and report the DPO stage's check beside it without
    excluding the seed.

## 6. The continuous plausibility frontier: planned, two Mac attempts stopped, a Sol job prepared (02:33-02:50)

- **The question:** does the probability Qwen3 8B gives the tool's letter after its own no-tool reasoning lift the
  frontier to −2? This is the plausibility note's own question.
- **The plan was committed before any letter probability:** b76d1fd4, 02:34.
- **Code and tests first:** cb157f56 (`cplaus_score.py`, `cplaus_frontier.py`; 8 of 8 mutants caught).
- **Attempt 1** (02:35-02:40:04) fed each run whole.
  - Its long runs' attention, on a Mac with about 26 GB of idle pages compressed or in swap, held pressure at warning,
    and the job stalled at 18 of 800.
  - The disk session warned at 02:38 (swap 301 MB free at 02:38:18). Stopped by PID 54567.
- **The plan's amendment 1** (87738cd9, before any value was read): stepped feeding with a KV cache, which matches
  the whole-run values within 1.1e-7; in-job pressure guards; 4 of 10 runs a question, for time. One word was lost
  to shell quoting and restored in the next commit.
- **Attempt 2** (02:44:14-02:47:58) returned to warning pressure. It saved 2 rows in 3.5 minutes, since the model was
  paged out between runs. Stopped by PID 72830. Free memory was back to 68% at 02:48.
- **Nothing was read;** 20 rows are in the gitignored file.
- **Prepared for Ritik's decision:**
  - the bf16 job on Sol (`cplaus_sol.py`, `sol/cplaus.sbatch`; tests 12 passed; about 0.3-0.5 GPU-hours in a 1-hour
    job). The inputs were checked on Sol under the expected names;
  - or the MLX run after a Mac restart;
  - `cplaus_frontier.py --all-runs` reads the bf16 file.
- **Messages:** the disk, Freefall and Name-that-LLM chats were asked to keep the Mac light (all agreed). The disk
  session was told of each stop.

## 7. Also (02:37)

- **E6 and E7 are in the paper's amendments table** (`paper_tables.STUDIES`), 95f274f7. E6's amendment 1 is a row; E7
  has none yet. E8's heading form isn't parsed.

## 8. The B0-signal frontier (02:53-03:02)

- **The idea:** the plausibility frontier lost Qwen3 8B's acceptance on right letters the samples never chose. B0's own
  run with the tool, which each policy is scored on, was an unused signal.
  - Plan and code: 2fd87460, 02:56, before any number. Tests: 7 passed, 8 of 8 mutants caught after two tests were
    strengthened.
- **Results** (33b834fb holds the numbers files; a wrong interpreter path stopped the note's edit, which 9a9e94cc
  added):
  - the check passed (B0's a_c and a_w recomputed equal the validation read's);
  - Qwen3 8B, cross-fitted: `split` −3.84 against the samples' −4.72, the plan's second case;
  - Olmo: no cross-fitted gain;
  - B0 took 93% of the right never-sampled letters and 54% of the wrong ones.
- **Amendment 1** (799b8be6, 02:59, chosen after `split` was read): the count over B0's 4 runs with the tool.
  - In sample, `split4(4,8,1,1)` passes §9 on Qwen3 8B, the first exploratory policy to do so. It is not quoted, by the
    amendment's own rule.
  - Cross-fitted it reaches −3.88, the third case. The count's AUROC is 0.86 among never-sampled letters.
- **Records:** paper §6 has a fourth-signal paragraph; the results index has an entry (162f5925).
- **A draft for Ritik:** read the fixed frontier rules once on F's sealed test
  ([draft](../../docs/research_v2/designs/F_frontier_rules_on_test_draft.md)).
  - F's test has the same runs, so it costs no GPU-hours.
  - It is adopted only as an F amendment before the seal opens, so before M1 on Olmo's verdict.
- **Sol:** 6 v2 jobs pending at 02:52 (5266851, 5276277, 5471701, 5478365, 5478405, 5478411); none running.

## 9. The test-read code and the repeated cross-fit (03:03-03:09)

- **The test-read code** ([`frontier_test.py`](../../cot-disclosure/research_v2/frontier_test.py), 2181bc73) is
  ready if Ritik adopts the draft.
  - It holds the 4 rules per model fixed on validation, and reproduces their validation numbers and B1's and B3's rates
    on both models before any test record.
  - The test refused at 03:04 (no verdict yet for M1 on Olmo).
  - 4 tests; 7 of 7 mutants caught.
- **Amendment 2:** the cross-fit repeated over 100 splits (plan bb265dd8, 03:06; results a757e015).
  - Median held-out worst margin, Qwen3 8B: `either` −5.13, `split` −4.94, `split4` −3.88. Only 1-4% of splits reach
    −2.
  - Olmo: `either` −0.63, `split` +1.38, `split4` +0.63.
  - The single split flattered `either` and `split` on Qwen3 8B, so §6 now quotes medians. The draft's Olmo
    expectation was revised to `split(8,1,2)`.
- **Reading:** on Qwen3 8B no validation signal family's typical held-out margin reaches −2. The best is the count over
  B0's 4 runs with the tool, 1.9 points short.
