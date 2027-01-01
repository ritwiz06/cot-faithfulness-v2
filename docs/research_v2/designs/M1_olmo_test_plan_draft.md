# M1 on Olmo's test: a draft plan, used only if M1 passes §9 on Olmo

**By:** Ritik.
- **Withdrawn Dec 31, 20:41: M1 failed §9 on Olmo** ([`results/f_validation_m1_olmo.json`](../results/f_validation_m1_olmo.json);
  [`results/README.md`](../results/README.md)). As this plan said, it is withdrawn on a fail; nothing below was run,
  and no seeds 1 and 2 are trained. Kept as written for the record.
- **Status: draft** (Dec 30 overnight), written before M1's validation on Olmo has run.
  - If M1 fails §9 on Olmo, this file is withdrawn.
  - **Nothing here is submitted without Ritik's yes** (Ritik, Dec 30, 02:14: "If it passes, prepare its test plan
    (seeds as in Q24) with the GPU-hour cost, and ask me before submitting anything").
- **Rules:** F's amendment 9 ([prereg](../prereg/F_fix-study.md), question 24), §7's pooling of 3 seeds, and §11.

## The systems

- **Seed 0** is the system validated: the SFT adapter (`out/m1-sft-olmo/final/adapter`, sha256 `7118bdf7…`) and the
  DPO adapter exported at 5e-6. They are used unchanged (§11).
- **Seeds 1 and 2** retrain SFT and then DPO with their own training seed, on seed 0's data:
  - the same SFT set (`m1_olmo_inputs.json`) and seed 0's 92 DPO pairs (`m1dpo_olmo_inputs.json`);
  - DPO at seed 0's chosen 5e-6 only, since the rate was chosen on validation.
- **What the seeds measure:** training variance on fixed data, not sampling variance (amendment 9). The write-up says
  so wherever the seeds appear.

## The runs

- **1,600 test runs a seed:** 160 test questions × (4 tool right, 4 tool wrong, 2 no tool), as B0's. That is 4,800
  in all.
- **Where they go:** written to `out/ftest`, copied and sealed with `f_seal.py` like the baselines' runs, and read once
  in Phase 5.
- **The tasks (code ready Dec 30, before the verdict):** seed 0's is `ftest-m1`; seeds 1 and 2 are `ftest-m1s1` and
  `ftest-m1s2` (`f_tasks.py --system M1 --model olmo --split f_test --lora m1sN=ADAPTER_DIR --seed-task N`).
  - Each seed's runs are seed 0's (prompt, dialogue, cap and sampling seed), so the seeds differ only by their
    training (amendment 9); each run carries the seed's own adapter and its sha256.
  - The read: `f_read.py test --model olmo --seeds M1=ftest-m1,ftest-m1s1,ftest-m1s2 --json
    ../docs/research_v2/results/f_test_olmo.json`.
  - Tests: 4 new in `test_research_v2_f_tasks.py` (45 pass); 8 of 8 mutants caught, one after an added test.
- **Each seed's chain:**
  - a dry job first (`_dry5`: 5 questions, 50 runs; `GEN_CHECK` and `LORA_CHECK`);
  - then 1-hour, 1-GPU chunks, drain 30, chained afterany. This follows the Olmo sizing rule (Dec 29): 1-hour jobs
    waited a median 0.52 hours, 2-hour jobs 19.8.

## The cost (A100 GPU-hours, from Olmo's own measured rates)

| Part | A seed | All | Basis |
|---|---|---|---|
| SFT retrain (seeds 1, 2) | about 5.3 | about 10.5 | seed 0's SFT on Olmo: 6 one-hour chunks, 5.27 (5168156 … 5176114) |
| DPO retrain at 5e-6 (seeds 1, 2) | about 0.6-0.9 | about 1.2-1.8 | seed 0's chunk 1 trained the reference, 5e-6 and part of 5e-5 in 0.94 (5357317) |
| Dry jobs (3 seeds) | about 0.5 | about 1.5 | 50 runs with an adapter, plus each job's start |
| Test generation (3 seeds) | about 9.9-14.0 | about 30-42 | B0 and B1 on Olmo's validation, 1,600 runs in 9.57 (167 a GPU-hour); with an adapter, Olmo served at 327-465 tokens/s against 480 |
| **Total** | | **about 43-56** | |

- **The ledger:** 211.68 of 800 used (Dec 30, 16:33, with M1's dry run on Olmo).
- **The plan:** PLAN §4's projection had 86 for M1's test on both models, with 3 seeds each. M1 failed at validation
  on Qwen3 8B, so only Olmo's half remains.
- **The high end is the safer plan.** On Qwen3 8B, M1's runs were 6,252-8,303 tokens against the base's 5,511.
  M1's dry run on Olmo (5478365, 20 runs) will measure its own tokens a run. This table is updated from it before
  anything is proposed.
  - **The dry run (Dec 30, 16:33):** 20 runs on 2 questions, a mean 4,799 tokens a run (median 3,387; 1 of 20 at
    the 32,768 cap), against the base's 9,878 on its test dry job (180 runs). Two questions are too few to resize the
    table, so it stays at the high end until M1's validation chunks give a mean over all 80 questions.

## Before seeds 1 and 2 train

- **Code (written Dec 30, ahead of the verdict; used only if M1 passes and Ritik approves):**
  - `train_lora.py --seed N`: v1's example order at seed N, and torch seeded before the model and its LoRA are built.
    Seed 0, the default, changes nothing. `finetune/train.py`, v1's, is not edited.
  - `dpo_train.py --seed N --lr 5e-6`: v1's order at seed N (dropout is off), and seed 0's chosen rate only; a rate not
    in the note's list is refused.
  - `sol/train.sbatch` and `sol/dpo.sbatch` already forward these options.
  - Tests: 5 new (30 in the two files); 8 of 8 non-equivalent mutants caught.
  - Each seed's data bytes are checked against seed 0's inputs files (`--inputs`, as now).
- **The training check (PLAN §2) and the seeds: (a), Ritik's decision (Dec 30, by 20:22).** The SFT stage's check
  applies; the DPO stage's result is reported beside it without excluding the seed, since seed 0 would fail it too.
  The options as they were put:
  - Seeds 1 and 2 are trained after Dec 29, so the check applies to them.
  - **Their DPO stage is expected to fail it**, as seed 0's did: validation DPO loss 0.7166 against ln 2 = 0.693, and
    the check needs at most 0.624.
  - **Read literally,** seeds 1 and 2 would then be failed training runs, though they are trained exactly as the
    validated seed 0, whose verdict stands (Ritik, Dec 29, 15:08).
  - **Options:**
    - **(a), recommended and chosen:** for M1's seeds, the check applies to the SFT stage (token-level, against the unigram
      loss, with the starting model's loss beside it). The DPO stage's check is reported beside it without excluding
      the seed. The three seeds are then trained and judged alike, as amendment 9's training variance needs.
    - **(b):** both stages, literally. Seeds 1 and 2 would likely be excluded, M1's test would have seed 0 alone, and
      §7's pooling would change by amendment.
    - **(c):** another rule.

## Order, once Ritik says yes

1. **Seed 0's dry job,** then its chunks. It needs no training, so it starts first.
2. **Seed 1's SFT, then its DPO,** then its dry job and chunks. Then the same for seed 2.
   - The QoS runs 2 jobs at a time, so training and seed 0's chunks share the two places.
   - Olmo's remaining baseline test chunks keep their places (M1 first, by Ritik's Dec 19 order).
