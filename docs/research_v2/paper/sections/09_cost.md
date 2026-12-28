# 9. Cost (stub; read to Dec 27, final pending)

**Purpose:** show what the study cost, and what each fix cost to reach its verdict, beside where it landed (Figure 6).

## Points

- **The budget:** 800 A100 GPU-hours for the phase, at most 150 a method before its validation verdict (F §9). The plan
  after Ritik's cuts was 690, or about 720 with M5 (PLAN §4).
- **Used to Dec 27, 17:40: 187.01** (the ledger; Figure 6a). Final: {{PENDING: the ledger at Phase 5's end}}.
- **Cost against outcome** (Figure 6b; draft splits from the ledger's notes):
  - **The prompted methods were cheap:** M3a 0.84 (Qwen3 8B) and 4.47 (Olmo) GPU-hours of decision passes; M4's
    features 0.73; M5 12.87 for both models and both arms.
  - **The trained ones cost more:** M1 on Qwen3 8B 17.99, with its confidence runs; M3b on Olmo 17.74; M1 on Olmo
    38.47 so far {{PENDING}}.
  - **The only pass so far, M3a on Olmo, is among the cheapest.**
- **What drove the time:** Sol's queue more than the GPU-hours. For example, E1 on Olmo's chunk 2 waited 63.5 hours,
  and a stall left the queue empty 19 hours on Dec 26-27 (COMPUTE.md). {{DECIDE: whether waits go in the paper or only
  the repo}}

## For the writer

- **Recompute the per-method split with a script** before using it. The shared blind runs are booked under the
  baselines' line, and 3.28 GPU-hours of M1's line aren't tagged with a model.
- **Say that the costs are this study's,** on one cluster's A100s at its measured rates (PLAN §4's bench), not a general
  price.

## Sources

- [`ledger.tsv`](../../../../cot-disclosure/research_v2/sol/ledger.tsv)
- [`COMPUTE.md`](../../COMPUTE.md)
- [PLAN §4](../../PLAN.md)
- [`waits.tsv`](../../../../cot-disclosure/research_v2/sol/waits.tsv)
