#!/bin/bash
#SBATCH -N 1
#SBATCH -c 4
#SBATCH --mem=16G
#SBATCH -J v2-e7-download
#SBATCH -o /scratch/%u/cse598-v2/slurm/%x-%j.out
# Research v2, E7 (docs/research_v2/prereg/E7_where-hiding-comes-from.md): Olmo 3 7B Think's SFT and DPO stages, each
# at the revision research_v2/bench.MODELS pins, downloaded from a job (not the login node) into v2's own Hugging Face
# cache, $V2/cache/hf, which gen.sbatch reads for these two models. E7 §6 named v1's cache; Ritik's Sol rule lets v2
# write only in cse598-v2 (decided Dec 31 for Ritik's review). About 29 GB. Submitted only after
# research_v2/sol/gate.py passes, and only when E7 is queued (after M1's Olmo validation and the test chunks, E7 §6):
#   sbatch -A <account> -p public -q class -t 2:00:00 --comment=line=E7 cot-disclosure/research_v2/sol/e7_download.sbatch
set -euo pipefail
V2=/scratch/$USER/cse598-v2
cd "$V2"
ACC=${SLURM_JOB_ACCOUNT:-}
case "$ACC" in grp_hdavulcu|grp_davalcu|"") echo "refused: account '$ACC'" >&2; exit 1 ;; esac
grep -v '^#' cot-disclosure/research_v2/sol/accounts.conf | awk '{print $1}' | grep -qx "$ACC" \
    || { echo "refused: $ACC isn't in research_v2/sol/accounts.conf" >&2; exit 1; }
. cot-disclosure/research_v2/sol/jobenv.sh
v2_caches "$V2/cache"
export HF_HOME=$V2/cache/hf HF_HUB_DISABLE_TELEMETRY=1 PYTHONUNBUFFERED=1
PY=$V2/envs/train/bin/python
[ -x "$PY" ] || { echo "no training Python at $PY" >&2; exit 1; }
"$PY" cot-disclosure/research_v2/e7.py --download
du -sh "$HF_HOME"/hub/models--allenai--Olmo-3-7B-Think-SFT "$HF_HOME"/hub/models--allenai--Olmo-3-7B-Think-DPO
