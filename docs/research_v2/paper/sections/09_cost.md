# 9. Cost (stub; read to Dec 30, final pending)

**Purpose:** show what the study cost, and what each fix cost to reach its verdict, beside where it landed (Figure 6).

## Points

- **The budget:** 800 A100 GPU-hours for the phase, at most 150 a method before its validation verdict (F §9). The plan
  after Ritik's cuts was 690, or about 720 with M5 (PLAN §4).
- **Used to Dec 31, 21:00: 227.84** (the ledger; Figure 6a, by PLAN §4's line, and COMPUTE's Explore line, 1.00, and E11's, 1.36, which PLAN §4 did not plan). Final: {{PENDING: the ledger at Phase 5's
  end}}.
- **Cost against outcome** (Figure 6b; split by model and method from the jobs' Slurm names, `paper_figs.py`):
  - **The prompted methods were cheap:** M3a 0.84 (Qwen3 8B) and 4.47 (Olmo) GPU-hours of decision passes; M4's
    features 0.29 and 0.43; M5 2.39 on Qwen3 8B (both arms in one job), and 6.67 (M5u) and 5.36 (M5s) on Olmo, each
    with the shared dry run.
  - **The trained ones cost more:** M1 on Qwen3 8B 19.50, with its confidence runs; M3b on Olmo 17.74; M1 on Olmo
    58.34 to its verdict (failed at validation, read Dec 31, 20:41).
  - **The only pass so far, M3a on Olmo, is among the cheapest.**
- **Queue waits aren't in the paper** (Ritik, Dec 27, 18:38): they are operational, not scientific. The appendix's
  compute line gives GPU-hours and hardware only (§12). The waits stay in the repository's records (`waits.tsv`,
  COMPUTE.md).

## For the writer

- **The per-method split is recomputed by `paper_figs.py --figure 6`** from the ledger and its jobs' names
  (`ledger_names.tsv`); regenerate it when the ledger grows. The shared blind runs stay on the baselines' line. The
  3.28 GPU-hours of M1's line no note tagged with a model are the confidence runs' dry runs (Olmo 1.77, Qwen3 8B
  1.51).
- **Say that the costs are this study's,** on one cluster's A100s at its measured rates (PLAN §4's bench), not a general
  price.

## Sources

- [`ledger.tsv`](../../../../cot-disclosure/research_v2/sol/ledger.tsv) and
  [`ledger_names.tsv`](../../../../cot-disclosure/research_v2/sol/ledger_names.tsv)
- [Figure 6](../figures/fig6_cost.pdf)
- [`COMPUTE.md`](../../COMPUTE.md)
- [PLAN §4](../../PLAN.md)
