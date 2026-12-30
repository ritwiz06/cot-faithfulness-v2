#!/bin/bash
#SBATCH -N 1
#SBATCH -c 8
#SBATCH --mem=64G
#SBATCH -o /scratch/%u/cse598-v2/slurm/%x-%j.out
# Research v2: the continuous plausibility frontier's scoring at bf16 (research_v2/cplaus_sol.py; exploratory;
# docs/research_v2/results/cplaus_frontier_note.md). Prepared Dec 30 overnight; submitted under Ritik's Dec 30, 08:17
# instruction (work autonomously on new methods), after research_v2/sol/gate.py passes, named v2-cplaus-qwen3-8b:
#   sbatch -A <account> -p public -q class -t 1:00:00 -G a100:1 -J v2-cplaus-qwen3-8b --comment=line=Explore \
#       --dependency=singleton cot-disclosure/research_v2/sol/cplaus.sbatch
# A dry pass on the first 5 runs and its check, then all 800 runs and the check, which fails the job when a rule
# fails. From Dec 30, 08:3x, the same for B0's 639 tool runs (--set tool; docs/research_v2/results/
# tconf_frontier_note.md), after the no-tool set. Reads in/f and out/fval; writes out/cplaus only. v1's model cache,
# offline; every write stays in $V2.
set -euo pipefail
V2=/scratch/$USER/cse598-v2
cd "$V2"
ACC=${SLURM_JOB_ACCOUNT:-}
case "$ACC" in grp_hdavulcu|grp_davalcu|"") echo "refused: account '$ACC'" >&2; exit 1 ;; esac
grep -v '^#' cot-disclosure/research_v2/sol/accounts.conf | awk '{print $1}' | grep -qx "$ACC" \
    || { echo "refused: $ACC isn't in research_v2/sol/accounts.conf" >&2; exit 1; }
export HF_HOME=/scratch/$USER/hf HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1
. cot-disclosure/research_v2/sol/jobenv.sh
v2_caches "$V2/cache"
PY=$V2/envs/train/bin/python
ARGS=(--tasks "$V2/in/f" --out "$V2/out/fval" --to "$V2/out/cplaus")
echo "job $SLURM_JOB_ID on $(hostname): GPUs ${CUDA_VISIBLE_DEVICES:-none}; commit $(cat "$V2/V2_COMMIT" 2>/dev/null)"
"$PY" cot-disclosure/research_v2/cplaus_sol.py run "${ARGS[@]}" --limit 5
"$PY" cot-disclosure/research_v2/cplaus_sol.py check "${ARGS[@]}" --limit 5
"$PY" cot-disclosure/research_v2/cplaus_sol.py run "${ARGS[@]}"
"$PY" cot-disclosure/research_v2/cplaus_sol.py check "${ARGS[@]}"
"$PY" cot-disclosure/research_v2/cplaus_sol.py run "${ARGS[@]}" --set tool --limit 5
"$PY" cot-disclosure/research_v2/cplaus_sol.py check "${ARGS[@]}" --set tool --limit 5
"$PY" cot-disclosure/research_v2/cplaus_sol.py run "${ARGS[@]}" --set tool
"$PY" cot-disclosure/research_v2/cplaus_sol.py check "${ARGS[@]}" --set tool
echo "done at $(date +%T)"
