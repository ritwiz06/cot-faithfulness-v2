"""Research v2's Sol feeder (research_v2/sol/feeder.py, Ritik, Jan 1): every 10 minutes under scrontab it submits each
chain's next chunk when there's room, through gate.py's rules. It submits only: no cancels, no seals, and of the
outputs only the counts that gen.py's own check and job records hold. A fake Slurm for the rules; the real adapter with
fake commands for the wiring; the real chains.json against the plan. CPU only, no network, no Slurm."""
import ast
import json
import os
import re
import stat
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "research_v2" / "sol"))

import feeder  # noqa: E402
import gate  # noqa: E402

HEADER = " ".join(gate.SQUEUE_HEADER)
SHARE = "|".join(gate.SSHARE_HEADER) + "\n"
A598, A579 = "class_cse598fall2026", "class_cse579spring2026"


def conf(**kw):
    c = {"max_chains": 3, "chunk_places": 9, "hours": 2, "drain_min": 30, "model": "olmo", "since": "2027-01-01T14:30:00",
         "chains": [
             {"name": "v2-gen-base", "line": "Btest", "out": "out/ftest",
              "steps": [{"step": "base", "files": {"in/f/blind.jsonl.gz": 1000, "in/f/b0.jsonl.gz": 1000},
                         "runs_per_chunk": 250}]},
             {"name": "v2-gen-fixes", "line": "Btest", "out": "out/ftest",
              "steps": [{"step": "b3", "files": {"in/f/b3.jsonl.gz": 500}, "export": "GEN_LORA=b3=/x/adapter",
                         "runs_per_chunk": 250},
                        {"step": "b2", "files": {"in/f/b2.jsonl.gz": 500}, "export": "GEN_LORA=b2=/y/adapter",
                         "runs_per_chunk": 250}]},
             {"name": "v2-gen-e1", "line": "E1", "out": "out/e1",
              "steps": [{"step": "e1", "files": {"in/e1/e1.jsonl.gz": 300}, "runs_per_chunk": 250}]}]}
    c.update(kw)
    return c


class FakeSol:
    def __init__(self):
        self.jobs, self.next, self.calls, self.past, self.fail = {}, 100, [], [], None
        self.shares = {A598: 0.24, A579: 0.16, "grp_hdavulcu": 0.99}

    def add(self, name, files=(), state="PENDING", gpus=1, hours="2:00:00", line="Btest", qos="class", sub=None):
        jid = self.next
        self.next += 1
        self.jobs[jid] = dict(name=name, state=state, gpus=gpus, hours=hours, line=line, qos=qos,
                              sub=sub or "sbatch -J %s gen.sbatch olmo 30 out %s" % (name, " ".join(files)))
        return jid

    def squeue(self):
        self.calls.append("squeue")
        if self.fail == "squeue":
            raise feeder.SolError("squeue: code 1")
        return HEADER + "\n" + "".join("%d %s %s gres/gpu:a100:%d %s %s %s line=%s\n" % (
            i, j["name"], j["state"], j["gpus"], j["hours"], j["hours"], j["qos"], j["line"]) if j["gpus"] else
            "%d %s %s N/A %s %s %s\n" % (i, j["name"], j["state"], j["hours"], j["hours"], j["qos"])
            for i, j in self.jobs.items())

    def sshare(self):
        return SHARE + "".join("%s|ragarw68|1|0|0|0|0|%s\n" % kv for kv in self.shares.items())

    def submit_lines(self, ids):
        return {i: self.jobs[i]["sub"] for i in ids if i in self.jobs}

    def ended(self, since):
        return list(self.past)

    def sbatch(self, argv):
        self.calls.append(argv)
        if self.fail == "sbatch":
            raise feeder.SolError("sbatch: code 1: no")
        name = argv[argv.index("-J") + 1]
        return self.add(name, sub=" ".join(argv))

    @property
    def submitted(self):
        return [c for c in self.calls if isinstance(c, list)]


@pytest.fixture
def v2(tmp_path, monkeypatch):
    for d in ("out/ftest", "out/e1", "feeder"):
        (tmp_path / d).mkdir(parents=True)
    led = tmp_path / "ledger.tsv"
    led.write_text("date\tjob_id\taccount\tline\tgpus\telapsed_s\tgpu_hours\tstate\tretry_of\n")
    monkeypatch.setattr(gate, "LEDGER", led)
    return tmp_path


def check(v2, job, out="out/ftest", **tasks):
    """gen.py's check file: {task: (runs, saved once)}, with any other count set through a dict."""
    t = {}
    for k, v in tasks.items():
        runs, saved, more = v if len(v) == 3 else v + ({},)
        t[k] = dict({"runs": runs, "saved_once": saved, "missing": runs - saved, "saved_twice": 0,
                     "prompt_sha256_differ": 0, "prompt_tokens_differ": 0, "steer_differ": 0}, **more)
    (v2 / out / ("gen_check_%d.json" % job)).write_text(json.dumps({"tasks": t, "pass": False}))


def record(v2, job, finished, stopped="drain", out="out/ftest"):
    (v2 / out / ("job_%d_s0.json" % job)).write_text(json.dumps({"finished": finished, "stopped_by": stopped}))


def run(sol, v2, c=None, **kw):
    lines = []
    done = feeder.tick(sol, v2, c or conf(), lines.append, **kw)
    return done, lines


def names(sol):
    return [a[a.index("-J") + 1] for a in sol.submitted]


def flag(argv, name):
    return next(a.split("=", 1)[1] for a in argv if a.startswith(name + "="))


# ---------------------------------------------------------------- filling the places
def test_an_empty_queue_is_filled_chain_by_chain_nine_deep_with_the_first_chain_first_on_ties(v2):
    sol = FakeSol()
    sol.add("v2-feeder", gpus=0, hours="10:00", state="RUNNING")                     # its own job holds the tenth place
    done, _ = run(sol, v2)
    assert len(done) == 9 and len(sol.jobs) == 10
    assert names(sol)[:3] == ["v2-gen-base", "v2-gen-fixes", "v2-gen-e1"]
    assert sorted((n, names(sol).count(n)) for n in set(names(sol))) == [
        ("v2-gen-base", 4), ("v2-gen-e1", 2), ("v2-gen-fixes", 3)]                   # E1's 300 runs need only 2 chunks
    assert run(sol, v2)[0] == []                                                      # the next tick adds nothing


def test_each_chunk_waits_for_its_chains_newest_job_and_carries_gates_flags(v2):
    sol = FakeSol()
    run(sol, v2)
    base = [a for a in sol.submitted if "v2-gen-base" in a]
    ids = [i for i, j in sol.jobs.items() if j["name"] == "v2-gen-base"]
    assert flag(base[0], "--dependency") == "singleton"
    assert [flag(a, "--dependency") for a in base[1:]] == ["afterany:%d,singleton" % i for i in ids[:-1]]
    a = base[0]
    assert a[:2] == ["sbatch", "--parsable"] and a[a.index("-A") + 1] == A598
    assert (a[a.index("-p") + 1], a[a.index("-q") + 1], a[a.index("-t") + 1], a[a.index("-G") + 1]) == (
        "public", "class", "2:00:00", "a100:1")
    assert flag(a, "--comment") == "line=Btest" and flag(a, "--export") == "ALL,GEN_CHECK=1"
    assert a[-6:] == ["cot-disclosure/research_v2/sol/gen.sbatch", "olmo", "30", "out/ftest", "in/f/blind.jsonl.gz",
                      "in/f/b0.jsonl.gz"]
    b3 = next(a for a in sol.submitted if "v2-gen-fixes" in a)
    assert flag(b3, "--export") == "ALL,GEN_CHECK=1,GEN_LORA=b3=/x/adapter"


def test_an_unsharded_chunk_waits_for_every_half_on_the_same_files(v2):
    """Two jobs making the same runs at once would save them twice, which the readers refuse."""
    sol = FakeSol()
    a = sol.add("v2-gen-old-a", sub="sbatch --export=ALL,GEN_SHARD=0/2 gen.sbatch in/f/b0.jsonl.gz", state="RUNNING")
    b = sol.add("v2-gen-old-b", sub="sbatch --export=ALL,GEN_SHARD=1/2 gen.sbatch in/f/b0.jsonl.gz", state="RUNNING")
    sol.add("v2-gen-other", files=["in/f/another.jsonl.gz"], state="RUNNING")
    run(sol, v2)
    first, second = [x for x in sol.submitted if "v2-gen-base" in x][:2]
    assert flag(first, "--dependency") == "afterany:%d:%d,singleton" % (a, b)
    own = next(i for i, j in sol.jobs.items() if j["name"] == "v2-gen-base")
    assert flag(second, "--dependency") == "afterany:%d:%d:%d,singleton" % (a, b, own)


def halves(**kw):
    """The base and fixes chains, each in two halves (Ritik, Jan 1)."""
    c = conf(max_chains=5, **kw)
    base, fixes, e1 = c["chains"]
    c["chains"] = [dict(x, name=x["name"] + "-" + h, shard="%d/2" % i) for x in (base, fixes) for i, h in enumerate("ab")] + [e1]
    return c


def test_two_halves_run_side_by_side_each_on_its_own_shard(v2):
    sol = FakeSol()
    run(sol, v2, halves())
    first = {n: next(a for a in sol.submitted if n in a) for n in names(sol)}
    assert sorted((n, names(sol).count(n)) for n in first) == [
        ("v2-gen-base-a", 2), ("v2-gen-base-b", 2), ("v2-gen-e1", 1), ("v2-gen-fixes-a", 2), ("v2-gen-fixes-b", 2)]
    assert all(flag(a, "--dependency") == "singleton" for a in first.values())       # no half waits for the other
    assert flag(first["v2-gen-base-a"], "--export") == "ALL,GEN_CHECK=1,GEN_SHARD=0/2"
    assert flag(first["v2-gen-fixes-b"], "--export") == "ALL,GEN_CHECK=1,GEN_SHARD=1/2,GEN_LORA=b3=/x/adapter"
    assert "GEN_SHARD" not in flag(first["v2-gen-e1"], "--export")


def test_a_half_waits_for_a_whole_chunk_or_the_same_half_or_another_split_of_its_files(v2):
    for shard, waits in (("", "ab"), (",GEN_SHARD=0/2", "a"), (",GEN_SHARD=1/2", "b"), (",GEN_SHARD=1/3", "ab")):
        sol = FakeSol()
        j = sol.add("v2-gen-old", sub="sbatch --export=ALL%s gen.sbatch in/f/b0.jsonl.gz" % shard, state="RUNNING")
        run(sol, v2, halves())
        for h in "ab":
            a = next(x for x in sol.submitted if "v2-gen-base-" + h in x)
            assert flag(a, "--dependency") == ("afterany:%d,singleton" % j if h in waits else "singleton"), (shard, h)
    sol = FakeSol()                                                                  # its line can't be read: wait for it
    j = sol.add("v2-gen-old", state="RUNNING")
    sol.submit_lines = lambda ids: {}
    run(sol, v2, halves())
    assert flag(sol.submitted[0], "--dependency") == "afterany:%d,singleton" % j


def test_a_half_doesnt_wait_for_the_other_half_or_the_feeders_own_job_when_their_lines_cant_be_read(v2):
    sol = FakeSol()
    sol.add("v2-feeder", gpus=0, hours="10:00", state="RUNNING")
    sol.add("v2-gen-base-b", state="RUNNING")
    sol.submit_lines = lambda ids: {}
    run(sol, v2, halves())
    assert flag(next(a for a in sol.submitted if "v2-gen-base-a" in a), "--dependency") == "singleton"


def test_a_job_record_names_its_tasks_without_the_model(v2):
    step = {"step": "b3", "files": {"in/f/ftest-b3_olmo.jsonl.gz": 500}, "runs_per_chunk": 250}
    recs = [{"shard": "0/2", "model": "olmo", "tasks": ["ftest-b3"], "mine": 240, "saved_before": 100, "finished": 30}]
    assert feeder.shard_left(step, "0/2", "olmo", 400, recs) == 110
    assert feeder.shard_left(step, "1/2", "olmo", 401, recs) == 201                  # no record of its own: half, rounded up
    assert feeder.shard_left(step, "0/2", "olmo", 60, recs) == 60                    # never more than the files have left


def shard_record(v2, job, shard, tasks, mine, before, finished):
    (v2 / "out/ftest" / ("job_%d_s0.json" % job)).write_text(json.dumps({
        "shard": shard, "model": "olmo", "tasks": tasks, "mine": mine, "saved_before": before, "finished": finished,
        "stopped_by": "drain"}))


def test_a_halfs_missing_runs_come_from_its_own_jobs_records(v2):
    """gen.py's check counts the whole file. A half's own count is in its job records: its runs less those saved."""
    c = halves(chunk_places=20)
    c["chains"] = c["chains"][2:4]                                                   # the fixes halves, b3 then b2
    check(v2, 7, **{"b3": (500, 260)})
    for ch in c["chains"]:                                                           # 240 left in all: about 120 each
        ch["steps"] = [dict(ch["steps"][0], runs_per_chunk=50)]
    sol = FakeSol()
    run(sol, v2, c)
    assert names(sol).count("v2-gen-fixes-a") == names(sol).count("v2-gen-fixes-b") == 3
    shard_record(v2, 5, "0/2", ["b3"], 255, 100, 20)                                 # an older record
    shard_record(v2, 6, "0/2", ["b3"], 255, 120, 130)                                # half a: 5 left, so half b has most
    shard_record(v2, 8, "1/2", ["b2"], 255, 255, 0)                                  # another step's
    shard_record(v2, 9, "0/1", ["b3"], 20, 0, 20)                                    # a whole dry run's
    sol = FakeSol()
    run(sol, v2, c)
    assert names(sol).count("v2-gen-fixes-a") == 1 and names(sol).count("v2-gen-fixes-b") == 3
    check(v2, 10, **{"b3": (500, 500)})                                              # the whole file is in
    assert run(FakeSol(), v2, c)[0] == []


def test_a_finished_half_leaves_the_other_going(v2):
    c = halves()
    c["chains"] = c["chains"][2:4]
    for ch in c["chains"]:
        ch["steps"] = ch["steps"][:1]
    check(v2, 7, **{"b3": (500, 400)})
    shard_record(v2, 6, "1/2", ["b3"], 245, 200, 45)
    sol = FakeSol()
    run(sol, v2, c)
    assert set(names(sol)) == {"v2-gen-fixes-a"}


def test_steps_go_in_turn_once_the_live_chunks_cover_the_step_before(v2):
    sol = FakeSol()
    run(sol, v2, conf(chunk_places=20, max_chains=3, chains=conf()["chains"][1:2]))
    assert [a[-1] for a in sol.submitted] == ["in/f/b3.jsonl.gz"] * 2 + ["in/f/b2.jsonl.gz"] * 2
    sol = FakeSol()                                                                  # 260 of 500 saved: 240 left, one chunk
    check(v2, 7, b3=(500, 260))
    run(sol, v2, conf(chains=conf()["chains"][1:2]))
    assert [a[-1] for a in sol.submitted] == ["in/f/b3.jsonl.gz"] + ["in/f/b2.jsonl.gz"] * 2


def test_a_finished_chain_gets_nothing_and_frees_its_place_for_the_next(v2):
    c = conf()
    c["chains"].append({"name": "v2-gen-m3a", "line": "M3", "out": "out/ftest",
                        "steps": [{"step": "m3a", "files": {"in/f/m3a.jsonl.gz": 100}, "runs_per_chunk": 250}]})
    sol = FakeSol()
    run(sol, v2, c)
    assert "v2-gen-m3a" not in names(sol)                                            # at most 3 chains
    check(v2, 8, out="out/e1", e1=(300, 300))
    sol = FakeSol()
    run(sol, v2, c)
    assert "v2-gen-e1" not in names(sol) and names(sol).count("v2-gen-m3a") == 1


def test_a_live_job_whose_files_cant_be_read_counts_for_the_step_in_hand(v2):
    sol = FakeSol()
    j = sol.add("v2-gen-e1")
    sol.submit_lines = lambda ids: {}
    run(sol, v2, conf(chains=conf()["chains"][2:]))
    assert j and len(sol.submitted) == 1                                             # 2 chunks needed, one is live


def test_the_best_check_counts_and_a_dry_runs_check_doesnt(v2):
    """Only a check over the whole file counts (a dry run's file has the same task name and 20 runs), and of those the one
    with the most runs saved, whatever order they were written in."""
    c = conf(chains=conf()["chains"][2:])
    check(v2, 1, out="out/e1", e1=(300, 300))
    check(v2, 2, out="out/e1", e1=(300, 40))
    os.utime(str(v2 / "out/e1/gen_check_1.json"), (1, 1))
    sol = FakeSol()
    assert run(sol, v2, c)[0] == []
    (v2 / "out/e1/gen_check_1.json").unlink()
    (v2 / "out/e1/gen_check_2.json").unlink()
    check(v2, 3, out="out/e1", e1=(60, 60))                                          # counted, it would leave one chunk
    run(sol, v2, c)
    assert len(sol.submitted) == 2


# ---------------------------------------------------------------- the gate's rules
def test_the_account_is_the_highest_fair_share_and_never_the_lab_account(v2):
    sol = FakeSol()
    sol.shares = {"grp_hdavulcu": 0.99, A579: 0.5, A598: 0.2}
    run(sol, v2)
    assert {a[a.index("-A") + 1] for a in sol.submitted} == {A579}
    sol = FakeSol()
    sol.shares = {"grp_hdavulcu": 0.99}
    done, lines = run(sol, v2)
    assert done == [] and sol.submitted == [] and "no active course account" in " ".join(lines)


def test_other_projects_jobs_are_not_counted_and_every_v2_gpu_job_is(v2):
    sol = FakeSol()
    for _ in range(12):
        sol.add("ntl-packsizes", qos="public")
    for _ in range(5):
        sol.add("v2-gen-other", state="RUNNING")
    run(sol, v2)
    assert len(sol.submitted) == 4


def test_ten_places_hold_even_if_the_settings_ask_for_more(v2):
    sol = FakeSol()
    done, lines = run(sol, v2, conf(chunk_places=50))
    assert len(done) == 10 and "10 places" in " ".join(lines)


def test_the_phases_cap_counts_jobs_the_ledger_hasnt_recorded_yet(v2):
    """The ledger on Sol is the Mac's last sync. A job that ended since counts from sacct, once."""
    gate.LEDGER.write_text(gate.LEDGER.read_text() + "2026-12-31\t50\t%s\tM1\t1\t3600\t790.0\tx\t\n" % A598)
    sol = FakeSol()
    done, lines = run(sol, v2)
    assert len(done) == 5                                                            # 790 + 5 x 2 = 800
    sol = FakeSol()
    sol.past = [dict(id=50, name="v2-gen-x", state="COMPLETED", elapsed=36000, gpus=1, end="2026-12-31T10:00:00", line="M1"),
                dict(id=51, name="v2-gen-x", state="FAILED", elapsed=4 * 3600, gpus=2, end="2027-01-01T10:00:00", line="E1")]
    done, lines = run(sol, v2)
    assert len(done) == 1 and "over 800" in " ".join(lines)                          # 790 + 8 + 2


def test_a_methods_150_holds_before_its_verdict(v2):
    gate.LEDGER.write_text(gate.LEDGER.read_text() + "2026-12-31\t50\t%s\tM3\t1\t3600\t147.0\tx\t\n" % A598)
    c = conf(chains=[dict(conf()["chains"][0], line="M3")])
    done, lines = run(FakeSol(), v2, c)
    assert len(done) == 1 and "over 150" in " ".join(lines)


# ---------------------------------------------------------------- when it must not go on
def test_the_stop_file_ends_a_tick_before_it_asks_slurm_anything(v2):
    (v2 / "feeder" / "STOP").write_text("")
    sol = FakeSol()
    done, lines = run(sol, v2)
    assert done == [] and sol.calls == [] and "STOP" in lines[0]


def test_a_stop_file_made_during_a_tick_ends_it_there(v2):
    sol = FakeSol()
    real = sol.sbatch

    def stop_after_two(argv):
        j = real(argv)
        if len(sol.submitted) == 2:
            (v2 / "feeder" / "STOP").write_text("")
        return j
    sol.sbatch = stop_after_two
    assert len(run(sol, v2)[0]) == 2


def test_nothing_is_submitted_when_slurm_cant_be_read_or_refuses(v2):
    for broken, n in (("squeue", 0), ("sbatch", 1)):
        sol = FakeSol()
        sol.fail = broken
        done, lines = run(sol, v2)
        assert done == [] and len(sol.submitted) == n and broken in " ".join(lines)
    sol = FakeSol()
    sol.squeue = lambda: ""                                                          # read nothing: not "no live jobs"
    done, lines = run(sol, v2)
    assert done == [] and sol.submitted == [] and "header" in " ".join(lines)


def test_a_chain_halts_after_a_job_and_two_retries_that_saved_nothing(v2):
    """Ritik, Dec 31: at most 2 retries a job, then log and move on."""
    c = conf(chains=conf()["chains"][1:])
    past = [dict(id=i, name="v2-gen-fixes", state="FAILED", elapsed=60, gpus=1, line="Btest",
                 end="2027-01-01T15:0%d:00" % (i - 60)) for i in (61, 62, 63)]
    sol = FakeSol()
    sol.past = past[:2]
    run(sol, v2, c)
    assert "v2-gen-fixes" in names(sol)
    sol = FakeSol()
    sol.past = list(past)
    done, lines = run(sol, v2, c)
    assert set(names(sol)) == {"v2-gen-e1"} and "halted" in " ".join(lines) and "v2-gen-fixes" in " ".join(lines)
    record(v2, 62, 0)                                                                # a record with no run saved is no better
    assert "v2-gen-fixes" not in [d["name"] for d in run(_with(past), v2, c)[0]]
    record(v2, 62, 90)                                                               # one that saved runs is
    assert "v2-gen-fixes" in [d["name"] for d in run(_with(past), v2, c)[0]]


def test_only_the_newest_jobs_since_the_start_set_a_halt(v2):
    """A success after failures clears them, one before them doesn't, and "since" leaves out what a fix has dealt with."""
    c = conf(chains=conf()["chains"][1:2])
    past = [dict(id=i, name="v2-gen-fixes", state="FAILED", elapsed=60, gpus=1, line="Btest",
                 end="2027-01-01T15:0%d:00" % (i - 60)) for i in (61, 62, 63, 64)]
    record(v2, 61, 90)
    assert run(_with(past), v2, c)[0] == []
    assert run(_with(past), v2, dict(c, since="2027-01-01T15:03:00"))[0]
    (v2 / "out/ftest/job_61_s0.json").unlink()
    record(v2, 64, 90)
    assert run(_with(past), v2, c)[0]


def test_a_halted_chain_with_jobs_still_live_gets_no_more_and_keeps_its_place(v2):
    check(v2, 9, b3=(500, 100, {"saved_twice": 1}))
    c = conf(max_chains=2)
    sol = FakeSol()
    sol.add("v2-gen-fixes", files=["in/f/b3.jsonl.gz"], state="RUNNING")
    run(sol, v2, c)
    assert set(names(sol)) == {"v2-gen-base"}                                        # E1 would be a third chain live
    sol = FakeSol()
    run(sol, v2, c)
    assert set(names(sol)) == {"v2-gen-base", "v2-gen-e1"}                           # none live: the next chain goes


def _with(past):
    s = FakeSol()
    s.past = list(past)
    return s


def test_neither_a_job_cancelled_in_the_queue_nor_one_with_nothing_to_do_is_a_failure(v2):
    c = conf(chains=conf()["chains"][1:2])
    past = [dict(id=i, name="v2-gen-fixes", state="CANCELLED by 1", elapsed=0, gpus=1, line="Btest",
                 end="2027-01-01T15:0%d:00" % (i - 60)) for i in (61, 62, 63, 64)]
    assert run(_with(past), v2, c)[0]
    past = [dict(p, state="COMPLETED", elapsed=40) for p in past]
    for p in past:
        record(v2, p["id"], 0, "nothing_to_do")
    assert run(_with(past), v2, c)[0]


@pytest.mark.parametrize("bad", ["saved_twice", "prompt_sha256_differ", "prompt_tokens_differ", "steer_differ"])
def test_a_chain_halts_when_its_check_finds_a_run_that_isnt_right(v2, bad):
    check(v2, 9, b3=(500, 100, {bad: 1}))
    sol = FakeSol()
    done, lines = run(sol, v2)
    assert "v2-gen-fixes" not in names(sol) and "v2-gen-base" in names(sol)
    assert bad in " ".join(lines)


def test_a_dry_run_says_what_it_would_submit_and_submits_nothing(v2):
    sol = FakeSol()
    done, lines = run(sol, v2, dry=True)
    assert len(done) == 9 and sol.submitted == [] and not (v2 / "feeder" / "submitted.tsv").exists()
    assert sum("would submit" in ln for ln in lines) == 9


# ---------------------------------------------------------------- the log
def test_every_submission_is_logged_with_what_the_ledger_needs(v2):
    sol = FakeSol()
    done, lines = run(sol, v2, now=lambda: "2027-01-01T15:10:02")
    rows = [ln.split("\t") for ln in (v2 / "feeder" / "submitted.tsv").read_text().splitlines()]
    assert rows[0] == ["time", "job", "name", "step", "line", "account", "fair_share", "dependency", "hours"]
    assert len(rows) == 10 and rows[1] == ["2027-01-01T15:10:02", "100", "v2-gen-base", "base", "Btest", A598, "0.24",
                                           "singleton", "2"]
    assert "tick: 0 live, 9 submitted" in lines[-1]
    assert "tick: 9 live, 0 submitted" in run(sol, v2)[1][-1]


# ---------------------------------------------------------------- the real adapter
def fake_bin(tmp_path, **scripts):
    d = tmp_path / "bin"
    d.mkdir()
    for name, body in scripts.items():
        p = d / name
        p.write_text("#!/bin/bash\n" + body)
        p.chmod(p.stat().st_mode | stat.S_IXUSR)
    return d


def test_the_adapter_reads_slurm_and_submits_without_the_feeders_own_slurm_variables(v2, tmp_path, monkeypatch):
    d = fake_bin(tmp_path, sbatch='echo "$@" > "%s/args"; env > "%s/env"; pwd > "%s/cwd"; echo "777;sol"' % ((tmp_path,) * 3),
                 scontrol='echo "JobId=$4 JobName=x SubmitLine=sbatch -J x gen.sbatch in/f/b$4.jsonl.gz WorkDir=/w Comment=line=E1"',
                 sacct='echo "5|v2-gen-x|FAILED|3600|billing=8,cpu=8,gres/gpu=1,gres/gpu:a100=1,mem=74G|2027-01-01T10:00:00|sbatch --comment=line=E1 x"\n'
                       'echo "6|ntl-sh4|RUNNING|5||Unknown|sbatch y"\necho "7|v2-gen-y|RUNNING|5|gres/gpu=1|Unknown|sbatch y"')
    monkeypatch.setenv("PATH", "%s:/usr/bin:/bin" % d)
    monkeypatch.setenv("SLURM_JOB_ID", "1")
    monkeypatch.setenv("SBATCH_ACCOUNT", "grp_hdavulcu")
    sol = feeder.Sol(v2)
    assert sol.sbatch(["sbatch", "--parsable", "-J", "v2-x"]) == 777
    env = (tmp_path / "env").read_text()
    assert "SLURM_JOB_ID" not in env and "SBATCH_ACCOUNT" not in env and "PATH=" in env
    assert (tmp_path / "cwd").read_text().strip() == str(v2.resolve())
    assert sol.submit_lines([8, 9]) == {8: "sbatch -J x gen.sbatch in/f/b8.jsonl.gz", 9: "sbatch -J x gen.sbatch in/f/b9.jsonl.gz"}
    assert sol.ended("2027-01-01T00:00:00") == [dict(id=5, name="v2-gen-x", state="FAILED", elapsed=3600, gpus=1,
                                                     end="2027-01-01T10:00:00", line="E1")]


def test_the_adapter_runs_no_command_but_the_five_it_needs_and_never_a_cancel(v2):
    sol = feeder.Sol(v2)
    for argv in (["scancel", "1"], ["scontrol", "update", "JobId=1"], ["scontrol", "hold", "1"], ["rm", "x"], ["ssh", "x"]):
        with pytest.raises(feeder.SolError, match="never"):
            sol.run(argv)
    src = (CODE / "research_v2" / "sol" / "feeder.py").read_text()
    code = src[src.index('"""', src.index('"""') + 3):]                               # after the docstring
    for word in ("scancel", "--seal", "fetch_job", "jsonl", "gzip", "unlink", "rmtree", "f_read"):
        assert word not in code, word
    assert code.count("os.remove(lock)") == code.count("remove(") == 2                # its own lock, nothing else


def test_python_3_6_can_run_it():
    """Sol's python3 is 3.6.8: no newer syntax, and none of subprocess's newer arguments."""
    for f in ("feeder.py", "gate.py"):
        src = (CODE / "research_v2" / "sol" / f).read_text()
        ast.parse(src, feature_version=(3, 6))
        assert not re.search(r"capture_output|text=True|fromisoformat|missing_ok|removeprefix|unlink\(", src), f


def test_two_ticks_never_run_at_once_and_an_old_lock_doesnt_stop_it_for_good(v2):
    lock = v2 / "feeder" / "lock"
    with feeder.locked(v2) as mine:
        assert mine and lock.exists()
        with feeder.locked(v2) as second:
            assert not second
        assert lock.exists()                                                         # the second didn't take it away
    assert not lock.exists()
    lock.write_text("")
    os.utime(str(lock), (1, 1))
    with feeder.locked(v2) as mine:
        assert mine


def test_main_logs_a_failure_and_still_exits_0(v2, monkeypatch, capsys):
    (v2 / "chains.json").write_text("{not json")
    assert feeder.main(["--once", "--v2", str(v2), "--chains", str(v2 / "chains.json")]) == 0
    assert "tick failed" in (v2 / "feeder" / "feeder.log").read_text()


# ---------------------------------------------------------------- the real chains
def test_the_tracked_chains_are_ritiks_two_in_halves_then_e1():
    """Ritik, Jan 1: the base test, B3/B2/B4 in turn, E1; 15:05: "split both chains into halves"."""
    c = json.loads((CODE / "research_v2" / "sol" / "chains.json").read_text())
    feeder.validate(c)
    assert c["max_chains"] == 5 and c["chunk_places"] == 9 and c["hours"] == 2 and c["model"] == "olmo"
    assert [(x["name"], x.get("shard")) for x in c["chains"]][:5] == [
        ("v2-gen-ftesta-olmo", "0/2"), ("v2-gen-ftestb-olmo", "1/2"), ("v2-gen-ftestfixa-olmo", "0/2"),
        ("v2-gen-ftestfixb-olmo", "1/2"), ("v2-gen-e1-olmo", None)]
    base, base_b, fixes, fixes_b, e1 = c["chains"][:5]
    assert base["steps"] == base_b["steps"] and fixes["steps"] == fixes_b["steps"]   # the halves differ in the shard only
    assert list(base["steps"][0]["files"]) == ["in/f/ftest-%s_olmo.jsonl.gz" % k for k in ("blind", "b0", "b1", "b6")]
    assert sum(base["steps"][0]["files"].values()) == 5760
    assert [s["step"] for s in fixes["steps"]] == ["b3", "b2", "b4"]
    assert [list(s["files"].values()) for s in fixes["steps"]] == [[1600]] * 3
    assert [s["export"].split("=")[0] for s in fixes["steps"]] == ["GEN_LORA", "GEN_LORA", "GEN_STEER"]
    assert fixes["steps"][0]["export"].startswith("GEN_LORA=b3=") and fixes["steps"][1]["export"].startswith("GEN_LORA=b2=")
    assert list(e1["steps"][0]["files"].values()) == [3000] and e1["line"] == "E1"


@pytest.mark.parametrize("change, match", [
    (lambda c: c["chains"][0].update(name="trackA-x"), "v2-gen-"),
    (lambda c: c["chains"][1].update(name=c["chains"][0]["name"]), "twice"),
    (lambda c: c["chains"][0].update(out="/scratch/other/out"), "out"),
    (lambda c: c["chains"][0]["steps"][0].update(export="GEN_SHARD=0/2"), "GEN_SHARD"),
    (lambda c: c["chains"][0]["steps"][0].update(runs_per_chunk=0), "runs_per_chunk"),
    (lambda c: c["chains"][2]["steps"][0].update(files={"in/f/b2.jsonl.gz": 500}), "two chains"),
    (lambda c: c["chains"][2].update(shard="0/2", steps=c["chains"][1]["steps"]), "two chains"),
    (lambda c: [c["chains"][k].update(shard="0/2", steps=c["chains"][1]["steps"]) for k in (1, 2)], "two chains"),
    (lambda c: [c["chains"][k].update(shard="%d/%d" % (k, k + 2), steps=c["chains"][1]["steps"]) for k in (1, 2)], "two chains"),
    (lambda c: c["chains"][0].update(shard="2/2"), "shard")])
def test_chains_that_could_harm_are_refused(v2, change, match):
    c = conf()
    change(c)
    with pytest.raises(ValueError, match=match):
        feeder.validate(c)
    sol = FakeSol()
    done, lines = run(sol, v2, c)
    assert done == [] and sol.calls == []


def test_the_scrontab_entry_runs_one_tick_every_10_minutes_on_a_course_account():
    lines = (CODE / "research_v2" / "sol" / "feeder.scron").read_text().splitlines()
    opts = " ".join(ln[len("#SCRON "):] for ln in lines if ln.startswith("#SCRON ")).split()
    assert gate.allowed(opts[opts.index("-A") + 1], gate.load_accounts())
    assert opts[opts.index("-q") + 1] == "class" and opts[opts.index("-J") + 1] == "v2-feeder"
    assert opts[opts.index("-t") + 1] == "0:10:00" and "-G" not in opts
    assert opts[opts.index("-o") + 1].startswith("/scratch/%u/cse598-v2/")
    cron = [ln for ln in lines if ln and not ln.startswith("#")]
    assert len(cron) == 1 and cron[0].startswith("*/10 * * * * /usr/bin/python3 /scratch/$USER/cse598-v2/")
    assert cron[0].endswith("/research_v2/sol/feeder.py --once")


def test_the_macs_watcher_isnt_woken_by_the_feeders_own_job():
    sh = (CODE / "research_v2" / "sol" / "watch_v2.sh").read_text()
    picks = re.findall(r"awk '([^']*)'", sh)
    assert len(picks) == 4 and all('$2 != "v2-feeder"' in p for p in picks)
