"""Research v2: one Sol job's files copied to the Mac, each sha256 compared with Sol's, and a test job's "ftest-"
files sealed at once (F amendment 8; designs/F_runs.md, "Sealing a test job"). Dec 30, for the many 1-hour chunks of
Olmo's test chains, each copied and sealed by hand until now.

Read-only on Sol: one ssh (find and sha256sum in the job's output folder) and one rsync pull. A job's files are found
by its id: gen.py's run files (*.j<job>.*), its checks (*_<job>.json) and its records (*_<job>_s*.json). Nothing here
opens a file's contents: names, bytes and sha256 only.

Refused, before anything is copied: a job id that isn't digits, a folder that isn't one plain name, a Sol line that
isn't a sha256 and a plain file name, a job with no files, test outputs ("ftest-") without --seal, --seal with no test
outputs, and a test output already sealed. After the copy: any sha256 that differs from Sol's, before any seal.

  python research_v2/fetch_job.py --job 5478365 --folder fdry
  python research_v2/fetch_job.py --job 5471701 --folder ftest --seal
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

from research_v2 import f_seal  # noqa: E402

HOST = "login.sol.rc.asu.edu"
V2 = "/scratch/ragarw68/cse598-v2"
DEST = CODE / "results" / "research_v2" / "sol_out"
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
SHA = re.compile(r"[0-9a-f]{64}")
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "LogLevel=ERROR", "-o", "ConnectTimeout=20", HOST]


def find_cmd(folder, job):
    """The command Sol runs: the job's files in out/<folder>, each with its sha256."""
    if not re.fullmatch(r"[0-9]+", job or ""):
        raise SystemExit(f"refused: job {job!r} isn't a Slurm job id")
    if not NAME.fullmatch(folder or ""):
        raise SystemExit(f"refused: folder {folder!r} isn't one plain name under out/")
    return (f"cd {V2}/out/{folder} && find . -maxdepth 1 -type f \\( -name '*.j{job}.*' -o -name '*_{job}.json' "
            f"-o -name '*_{job}_s*.json' \\) -printf '%f\\n' | sort | xargs -r sha256sum")


def parse(text):
    """{name: sha256} from sha256sum's lines; refuses any line that isn't a sha256 and one plain file name."""
    out = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        digest, _, name = line.partition("  ")
        if not SHA.fullmatch(digest) or not NAME.fullmatch(name):
            raise SystemExit(f"refused: Sol's line {line!r} isn't a sha256 and a plain file name")
        out[name] = digest
    return out


def run_sol(cmd, input=None):
    return subprocess.run(cmd, input=input, capture_output=True, text=True, check=True, timeout=600).stdout


def fetch(job, folder, dest=DEST, run=run_sol, seal=False):
    """Copies job's files from Sol's out/<folder> to dest/<folder>, compares each sha256 with Sol's, and with seal
    moves its "ftest-" files into the seal (f_seal.seal). Returns {"copied": [names], "sealed": [manifest rows]}."""
    sol = parse(run(SSH + [find_cmd(folder, job)]))
    if not sol:
        raise SystemExit(f"refused: no files of job {job} in out/{folder} on Sol")
    tests = sorted(n for n in sol if n.startswith(f_seal.PREFIX))
    if tests and not seal:
        raise SystemExit(f"refused: job {job} has test outputs ({len(tests)} ftest- files); they are sealed as they "
                         "are copied (--seal)")
    if seal and not tests:
        raise SystemExit(f"refused: --seal, but job {job} has no ftest- files")
    done = [n for n in tests if (f_seal.SEALED / n).exists()]
    if done:
        raise SystemExit(f"refused: {done[0]} is already sealed")
    to = Path(dest) / folder
    names = sorted(sol)
    run(["rsync", "-a", "--files-from=-", f"{HOST}:{V2}/out/{folder}/", f"{to}/"], input="".join(n + "\n" for n in names))
    for n in names:
        if not (to / n).exists() or f_seal.sha256(to / n) != sol[n]:
            raise SystemExit(f"refused: {n}: sha256 differs from Sol's (or not copied); nothing sealed")
    rows = f_seal.seal([to / n for n in tests], job) if seal else []
    return {"copied": names, "sealed": rows}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--job", required=True)
    ap.add_argument("--folder", required=True, help="the job's folder under Sol's out/ (and the Mac's sol_out/)")
    ap.add_argument("--seal", action="store_true", help="a test job: seal its ftest- files once copied")
    a = ap.parse_args(argv)
    got = fetch(a.job, a.folder, seal=a.seal)
    sealed = {r["file"] for r in got["sealed"]}
    for n in got["copied"]:
        print(f"{n}: sha256 matching" + ("; sealed" if n in sealed else ""))
    if a.seal:
        broken = f_seal.check()
        print(f"sealed files: {len(f_seal.read_manifest())}; seal problems: {len(broken)}")
        for b in broken:
            print("  " + b)
        return 1 if broken else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
