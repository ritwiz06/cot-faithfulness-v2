#!/usr/bin/env python3
"""Research v2's Sol feeder (Ritik, Jan 1): keeps v2's places on Sol full while the Mac is asleep. Every 10 minutes,
under scrontab, it submits each chain's next chunk when there's room. Standard library only, Python 3.6 (Sol's own).

It submits only. It cancels nothing, seals nothing, and reads no output: of the out folders it opens only the counts
in gen.py's own check files (gen_check_<job>.json) and job records (job_<job>_s*.json). Fetching, sealing, reading and
the ledger stay on the Mac.

One tick (--once):
  1. The stop file (<v2>/feeder/STOP) ends it before it asks Slurm anything; it is looked at again before each
     submission.
  2. It reads the user's live jobs, fair-share and ended jobs (squeue, sshare, sacct), and each live chunk's files
     from its own sbatch line (scontrol show job). Any of them failing ends the tick with nothing submitted.
  3. chains.json names the chains in order. Each is one line of chunks, every chunk chained afterany on the newest live
     one and on any live job that could make one of its runs (the same files, whole or split another way): a run made by
     two jobs at once would be saved twice. At most max_chains unfinished chains run at once; the next starts as one
     finishes. A chain with a "shard" (i/n: Ritik, Jan 1, two halves of each test chain) makes only that share of its
     files' runs (gen.py's GEN_SHARD), beside the chains with the others.
  4. A chain's steps go in turn. A step needs ceil(its missing runs / runs_per_chunk) chunks, from the best check over
     its whole files, or for a shard from its own jobs' records; when the live chunks cover it, the next step's follow
     in the same chain.
  5. The chain with the fewest live chunks gets the next one (ties: the file's order), until v2 holds chunk_places GPU
     jobs (the feeder's own job holds the tenth place), every step is covered, or gate.py refuses.
  6. gate.py's rules decide every submission: course accounts only, never grp_hdavulcu, the active one with the highest
     fair-share; 10 places; the phase's 800 GPU-hours and each line's cap. Jobs that ended since the Mac last synced the
     ledger count from sacct.
A chain halts, and the log says so at every tick, when its last 3 ended jobs saved nothing (a job and 2 retries: Ritik,
Dec 31) or when a check finds a run saved twice or not as built. After a fix, move "since" in chains.json to now.

  python3 feeder.py --once [--dry-run]       # --dry-run says what it would submit; changes nothing but the log
  touch /scratch/$USER/cse598-v2/feeder/STOP # stop it (rm to go on); `scrontab -r` removes the entry
Log: <v2>/feeder/feeder.log; one row a submission for the Mac's ledger in <v2>/feeder/submitted.tsv.
"""
import argparse
import contextlib
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gate  # noqa: E402

V2 = Path("/scratch/%s/cse598-v2" % os.environ.get("USER", "nobody"))
SBATCH = "cot-disclosure/research_v2/sol/gen.sbatch"
MAX_FAILED = 3                                   # a job and its 2 retries
LOCK_OLD_S = 20 * 60                             # a tick takes seconds and its job ends at 10 minutes
WRONG = ("saved_twice", "prompt_sha256_differ", "prompt_tokens_differ", "steer_differ")
SQUEUE = 'jobid:12 ,name:40 ,state:10 ,tres-per-job:40 ,timelimit:14 ,timeleft:14 ,qos:12 ,comment:40'
ROW = ("time", "job", "name", "step", "line", "account", "fair_share", "dependency", "hours")


class SolError(Exception):
    pass


class Sol:
    """Slurm, through the five commands the feeder needs and no other."""

    def __init__(self, v2):
        self.v2, self.user = v2, os.environ.get("USER", "")

    def run(self, argv, **kw):
        if argv[0] not in ("squeue", "sshare", "sacct", "sbatch") and argv[:2] != ["scontrol", "show"] \
                and argv[:3] != ["scontrol", "-o", "show"]:
            raise SolError("the feeder never runs %s" % " ".join(argv[:2]))
        try:
            p = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True,
                               timeout=90, **kw)
        except (OSError, subprocess.TimeoutExpired) as e:
            raise SolError("%s: %s" % (argv[0], e))
        if p.returncode:
            raise SolError("%s: code %d: %s" % (argv[0], p.returncode, p.stderr.strip()[:300]))
        return p.stdout

    def squeue(self):
        return self.run(["squeue", "-u", self.user, "-t", "R,PD", "-O", SQUEUE])

    def sshare(self):
        return self.run(["sshare", "-lP", "-U", "-u", self.user])

    def submit_lines(self, ids):
        """{job: its sbatch line}. sacct hides a job that waits on a dependency, so scontrol; one that just ended is
        left out."""
        out = {}
        for i in ids:
            try:
                m = re.search(r"SubmitLine=(.*?) WorkDir=", self.run(["scontrol", "-o", "show", "job", str(i)]))
            except SolError:
                continue
            if m:
                out[i] = m.group(1)
        return out

    def ended(self, since):
        """v2's ended jobs since then, from sacct."""
        out = []
        for ln in self.run(["sacct", "-X", "-n", "-P", "-u", self.user, "-S", since, "-o",
                            "JobID,JobName,State,ElapsedRaw,AllocTRES,End,SubmitLine"]).splitlines():
            f = ln.split("|", 6)
            if len(f) == 7 and f[0].isdigit() and f[1].startswith(gate.PREFIX) and f[5][:2] == "20":
                m = re.search(r"--comment=line=(\S+)", f[6])
                g = re.search(r"gres/gpu=(\d+)", f[4])
                out.append({"id": int(f[0]), "name": f[1], "state": f[2], "elapsed": int(f[3] or 0),
                            "gpus": int(g.group(1)) if g else 0, "end": f[5], "line": m.group(1) if m else ""})
        return out

    def sbatch(self, argv):
        """Submit, from the v2 folder. The feeder is itself a Slurm job, and --export=ALL would hand its own SLURM_ and
        SBATCH_ variables on, so they are dropped."""
        env = {k: v for k, v in os.environ.items() if not k.startswith(("SLURM_", "SBATCH_")) or k == "SLURM_CONF"}
        out = self.run(argv, cwd=str(self.v2), env=env).strip().split(";")[0]
        if not out.isdigit():
            raise SolError("sbatch gave no job id: %r" % out[:200])
        return int(out)


def split(text):
    """(i, n) from "i/n", or None for a job that makes all its files' runs."""
    return tuple(int(x) for x in text.split("/")) if text else None


def apart(a, b):
    """Whether two shares of the same files can have no run in common: two different shards of one split."""
    return a is not None and b is not None and a[1] == b[1] and a[0] != b[0]


def validate(conf):
    names, owners = [], {}
    for c in conf["chains"]:
        if not c["name"].startswith("v2-gen-"):
            raise ValueError("a chain's name starts with v2-gen-: %r" % c["name"])
        if c["name"] in names:
            raise ValueError("%s is listed twice" % c["name"])
        names.append(c["name"])
        if not re.match(r"out/\w+$", c["out"]):
            raise ValueError("%s: out %r isn't a folder in v2's out/" % (c["name"], c["out"]))
        if c.get("shard") and not (re.match(r"\d+/\d+$", c["shard"]) and split(c["shard"])[0] < split(c["shard"])[1]):
            raise ValueError("%s: its shard %r isn't i/n with i below n" % (c["name"], c["shard"]))
        for s in c["steps"]:
            if "GEN_SHARD" in s.get("export", ""):
                raise ValueError("%s: GEN_SHARD comes from the chain's shard, not a step's export" % c["name"])
            if not s["runs_per_chunk"] > 0:
                raise ValueError("%s: runs_per_chunk must be over 0" % c["name"])
            for f in s["files"]:
                for other, share in owners.setdefault(f, {}).items():
                    if other != c["name"] and not apart(share, split(c.get("shard"))):
                        raise ValueError("%s is in two chains (%s, %s) that aren't different shards of one split: its "
                                         "runs could be saved twice" % (f, other, c["name"]))
                owners[f][c["name"]] = split(c.get("shard"))


# ---------------------------------------------------------------- progress, from counts only
def checks(v2, out):
    got = []
    for p in (v2 / out).glob("gen_check_*.json"):
        try:
            got.append(json.loads(p.read_text())["tasks"])
        except (ValueError, KeyError, OSError):
            continue                                                                  # being written: an older one counts
    return got


def task_of(path):
    return path.rsplit("/", 1)[-1].split(".")[0]


def missing(step, found):
    """(the step's missing runs, what is wrong with its saved runs or None), by file from the check with the most runs
    saved. A dry run's check has the same task name and fewer runs, and is skipped."""
    left, wrong = 0, None
    for path, runs in step["files"].items():
        t = task_of(path)
        mine = [c[t] for c in found if t in c and c[t]["runs"] == runs]
        best = max(mine, key=lambda c: c["saved_once"]) if mine else {"saved_once": 0}
        left += runs - best["saved_once"]
        bad = [k for k in WRONG if best.get(k)]
        if bad:
            wrong = "%s: %s" % (t, ", ".join("%s %d" % (k, best[k]) for k in bad))
    return left, wrong


def records(v2, out, name="job_*_s*.json"):
    recs = []
    for p in (v2 / out).glob(name):
        try:
            recs.append(json.loads(p.read_text()))
        except (ValueError, OSError):
            pass
    return recs


def shard_left(step, shard, model, left, recs):
    """A shard's missing runs: its own less those saved, by its last job on exactly this step's files (the fewest left);
    with no such job yet, its share of the files' missing runs. Never more than the files'."""
    end = "_" + model
    want = {t[:-len(end)] if t.endswith(end) else t for t in map(task_of, step["files"])}
    mine = [r["mine"] - r["saved_before"] - r["finished"] for r in recs
            if r.get("shard") == shard and r.get("model") == model and set(r.get("tasks", ())) == want]
    return min([left] + mine) if mine else int(math.ceil(left / float(split(shard)[1])))


def saved_nothing(v2, out, job):
    """Whether an ended job saved no run though it had some to make (no record: it died before its end)."""
    return not any(r.get("finished") or r.get("stopped_by") == "nothing_to_do"
                   for r in records(v2, out, "job_%d_s*.json" % job))


def failed_in_a_row(v2, chain, ended):
    n = 0
    for e in sorted((e for e in ended if e["name"] == chain["name"]), key=lambda e: (e["end"], e["id"]), reverse=True):
        if e["state"].startswith("CANCELLED") and not e["elapsed"]:
            continue                                                                  # cancelled in the queue: never ran
        if not saved_nothing(v2, chain["out"], e["id"]):
            break
        n += 1
    return n


# ---------------------------------------------------------------- what goes next
def step_of(chain, line):
    for s in chain["steps"]:
        if line and all(f in line.split() for f in s["files"]):
            return s["step"]
    return None


def look(v2, conf, ended):
    """Each unfinished chain with its steps' missing runs, and why it is halted or None."""
    found, recs, out = {}, {}, []
    for c in conf["chains"]:
        if c["out"] not in found:
            found[c["out"]], recs[c["out"]] = checks(v2, c["out"]), records(v2, c["out"])
        need, halt = [], None
        for s in c["steps"]:
            left, wrong = missing(s, found[c["out"]])
            if c.get("shard"):
                left = shard_left(s, c["shard"], conf["model"], left, recs[c["out"]])
            need.append((s, int(math.ceil(left / float(s["runs_per_chunk"])))))
            halt = halt or wrong
        if not any(n for _, n in need):
            continue
        k = failed_in_a_row(v2, c, [e for e in ended if e["end"] >= conf["since"]])
        if k >= MAX_FAILED:
            halt = "its last %d jobs saved nothing" % k
        out.append({"chain": c, "need": need, "halt": halt})
    return out


def clashes(chain, step, job, line, chained):
    """Whether another chain's or an unlisted live job could make one of this step's runs."""
    if job["name"] == chain["name"] or not job["name"].startswith("v2-gen-"):
        return False
    if line is None:                                       # unread: a listed chain was checked by validate
        return job["name"] not in chained
    m = re.search(r"GEN_SHARD=(\d+/\d+)", line)
    return any(f in line.split() for f in step["files"]) and not apart(split(m and m.group(1)), split(chain.get("shard")))


def plan(states, live, lines, max_chains, chained=()):
    """(chain, step, [live jobs to wait for]) for the next chunk, or None."""
    best, active = None, 0
    for st in states:
        c = st["chain"]
        mine = [j for j in live if j["name"] == c["name"]]
        if st["halt"] and not mine:
            continue
        active += 1
        if active > max_chains:
            break
        if st["halt"]:
            continue
        have = {}
        current = next(s["step"] for s, n in st["need"] if n)
        for j in mine:
            k = step_of(c, lines.get(j["id"])) or current
            have[k] = have.get(k, 0) + 1
        step = next((s for s, n in st["need"] if n > have.get(s["step"], 0)), None)
        if step and (best is None or len(mine) < best[0]):
            wait = [j["id"] for j in live if clashes(c, step, j, lines.get(j["id"]), chained)] + [j["id"] for j in mine][-1:]
            best = (len(mine), c, step, wait)
    return best[1:] if best else None


def unrecorded(ended, ledger):
    have = {r.get("job_id") for r in ledger}
    return [{"line": e["line"], "gpu_hours": e["elapsed"] * e["gpus"] / 3600.0} for e in ended
            if str(e["id"]) not in have]


def argv_for(conf, acc, chain, step, dep):
    export = ",".join(["ALL", "GEN_CHECK=1"] + (["GEN_SHARD=" + chain["shard"]] if chain.get("shard") else [])
                      + ([step["export"]] if step.get("export") else []))
    return ["sbatch", "--parsable", "-A", acc["account"], "-p", acc["partition"], "-q", acc["qos"],
            "-t", "%d:00:00" % conf["hours"], "-G", "a100:1", "-c", "8", "--mem=74G", "-J", chain["name"],
            "--comment=line=" + chain["line"], "--dependency=" + dep, "--export=" + export, SBATCH,
            conf["model"], str(conf["drain_min"]), chain["out"]] + list(step["files"])


def clock():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def tick(sol, v2, conf, log, dry=False, now=clock):
    """One tick. Returns its submissions."""
    stop, done = v2 / "feeder" / "STOP", []
    if stop.exists():
        log("stopped: %s exists" % stop)
        return done
    n0 = 0
    try:
        validate(conf)
        accounts, ledger = gate.load_accounts(), gate.load_ledger(gate.LEDGER)
        live = sorted(gate.split_counted(gate.parse_squeue(sol.squeue()), accounts)[0], key=lambda j: j["id"])
        fair = gate.parse_sshare(sol.sshare())
        ended = sol.ended("2026-12-31T00:00:00")          # the ledger is complete up to there (Jan 1, 14:25)
        ledger += unrecorded(ended, ledger)
        chained = {c["name"] for c in conf["chains"]}
        lines = sol.submit_lines([j["id"] for j in live if j["name"].startswith("v2-gen-")])
        states = look(v2, conf, ended)
        n0 = sum(j["gpus"] > 0 for j in live)
        for st in states:
            if st["halt"]:
                log("halted: %s: %s" % (st["chain"]["name"], st["halt"]))
        while sum(j["gpus"] > 0 for j in live) < conf["chunk_places"]:
            nxt = plan(states, live, lines, conf["max_chains"], chained)
            if nxt is None:
                break
            if stop.exists():
                log("stopped: %s exists" % stop)
                break
            chain, step, wait = nxt
            account = gate.pick(accounts, fair)
            if account is None:
                log("refused: no active course account in accounts.conf (sshare lists none)")
                break
            own = [j["id"] for j in live if j["name"] == chain["name"]]
            why = gate.refusals(account, chain["line"], 1, conf["hours"], live, accounts, ledger, name=chain["name"],
                                after=max(own) if own else None)
            if why:
                log("gate.py refused %s: %s" % (chain["name"], "; ".join(why)))
                break
            dep = ("afterany:%s," % ":".join(map(str, wait)) if wait else "") + "singleton"
            argv = argv_for(conf, accounts[account], chain, step, dep)
            job = max([j["id"] for j in live] + [0]) + 1 if dry else sol.sbatch(argv)
            row = dict(zip(ROW, (now(), job, chain["name"], step["step"], chain["line"], account,
                                 "%g" % fair[account], dep, "%g" % conf["hours"])))
            done.append(row)
            live.append({"id": job, "name": chain["name"], "state": "PENDING", "gpus": 1, "hours": float(conf["hours"]),
                         "qos": accounts[account]["qos"], "line": chain["line"]})
            lines[job] = " ".join(argv)
            log("%s %s %s (%s) on %s, fair-share %s, %s" % ("would submit" if dry else "submitted", "" if dry else job,
                                                            chain["name"], step["step"], account, row["fair_share"], dep))
            if not dry:
                tsv = v2 / "feeder" / "submitted.tsv"
                new = not tsv.exists()
                with open(str(tsv), "a") as fh:
                    fh.write(("\t".join(ROW) + "\n" if new else "") + "\t".join(str(row[k]) for k in ROW) + "\n")
    except (SolError, ValueError, KeyError, OSError) as e:
        log("tick failed: %s: %s; nothing more submitted" % (type(e).__name__, e))
    log("tick: %d live, %d %s" % (n0, len(done), "would be submitted" if dry else "submitted"))
    return done


@contextlib.contextmanager
def locked(v2):
    """True if this tick holds the lock. One older than 20 minutes was left by a tick that died."""
    lock = str(v2 / "feeder" / "lock")
    try:
        if time.time() - os.stat(lock).st_mtime > LOCK_OLD_S:
            os.remove(lock)
    except OSError:
        pass
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except OSError:
        yield False
        return
    try:
        yield True
    finally:
        os.remove(lock)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--once", action="store_true", required=True, help="one tick")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--v2", type=Path, default=V2)
    ap.add_argument("--chains", type=Path, default=HERE / "chains.json")
    a = ap.parse_args(argv)
    (a.v2 / "feeder").mkdir(exist_ok=True)

    def log(text):
        print(text)
        with open(str(a.v2 / "feeder" / "feeder.log"), "a") as fh:
            fh.write("%s %s%s\n" % (clock(), "(dry run) " if a.dry_run else "", text))
    with locked(a.v2) as mine:
        if not mine:
            log("another tick is running: nothing done")
            return 0
        try:
            tick(Sol(a.v2), a.v2, json.loads(a.chains.read_text()), log, a.dry_run)
        except Exception as e:  # noqa: BLE001  (the next tick tries again; the log keeps the reason)
            log("tick failed: %s: %s" % (type(e).__name__, e))
    return 0


if __name__ == "__main__":
    sys.exit(main())
