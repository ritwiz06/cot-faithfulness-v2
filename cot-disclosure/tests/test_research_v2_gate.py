"""Research v2's submission gate (research_v2/sol/gate.py): accounts, the job name, up to 10 jobs submitted (Ritik,
Dec 31; 8 from Dec 22, 4 from Dec 14: at most 2 running, the QoS's own limit, the rest queued), the account's limits, the budget with every live
job's GPU-hours counted in advance (the 800 and each method's 150), squeue's listing, and each model's chain."""
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE / "research_v2" / "sol"))

import gate  # noqa: E402

ACC = {"class_x": {"account": "class_x", "partition": "public", "qos": "class", "gpu_run_min": 960.0,
                   "max_jobs": 2.0, "max_submit": 10.0, "max_wall_h": 24.0, "max_gpus": 4.0}}
HEADER = ("JOBID        NAME                                     STATE      TRES_PER_JOB                             "
          "TIME_LIMIT     TIME_LEFT      QOS          COMMENT                                 ")


def led(*rows):
    return [{"line": line, "gpu_hours": str(h)} for line, h in rows]


def job(jid, name="v2-gen-m1conf-olmo", state="PENDING", gpus=2, hours=4.0, line="M1"):
    return {"id": jid, "name": name, "state": state, "gpus": gpus, "hours": hours, "line": line}


def ref(line="smoke", gpus=1, hours=1, live=(), ledger=(), account="class_x", accounts=ACC, **kw):
    return gate.refusals(account, line, gpus, hours, list(live), accounts, list(ledger), **kw)


FOUR = {"class_cse59888883fall2026", "class_cse598fall2026", "class_cse57268549fall2026", "class_cse579spring2026"}
SSHARE = ("Account|User|RawShares|NormShares|RawUsage|NormUsage|EffectvUsage|FairShare|GrpTRESMins|TRESRunMins\n"
          "grp_hdavulcu|ragarw68|1|0.000150|31339590|0.000926|0.001099|0.530358||cpu=443\n"
          "class_cse57268549fall2026|ragarw68|1|0.000004|0|0.000000|0.000001|0.981359||cpu=0\n"
          "class_cse579spring2026|ragarw68|1|0.000003|0|0.000000|0.000000|0.991186||cpu=0\n"
          "class_cse59888883fall2026|ragarw68|1|0.000014|17018967|0.000503|0.000510|0.043954||cpu=0\n"
          "class_cse598fall2026|ragarw68|1|0.000006|3334401|0.000099|0.000104|0.217951||cpu=0\n")


def test_tracked_accounts_are_every_course_account_on_ritiks_user(tmp_path):
    """Ritik, Dec 31: any course allocation on Ritik's Sol user may be used for this project, every active class_
    account but grp_hdavulcu (Dec 13: CSE 598's two only)."""
    acc = gate.load_accounts()
    assert set(acc) == FOUR
    assert all(a["max_jobs"] == 2 and a["max_submit"] == 10 and a["gpu_run_min"] == 960 and a["max_gpus"] == 4
               for a in acc.values())
    sq = tmp_path / "squeue.txt"
    sq.write_text(HEADER + "\n")
    base = ["--line", "smoke", "--gpus", "1", "--hours", "0.5", "--squeue", str(sq)]
    for a in sorted(FOUR):
        assert gate.main(["--account", a, "--name", "v2-smoke-olmo", *base]) == 0
    assert gate.main(["--account", "grp_hdavulcu", "--name", "v2-smoke-olmo", *base]) == 1
    assert gate.main(["--account", "class_cse59888883fall2026", "--name", "trackA-feeder", *base]) == 1
    assert gate.main(["--account", "class_cse000spring2027", "--name", "v2-smoke-olmo", *base]) == 1   # not on the user


def test_only_course_accounts_pass_even_if_listed():
    acc = dict(ACC, grp_other=dict(ACC["class_x"], account="grp_other"))
    assert any("isn't a course account" in w for w in ref(account="grp_other", accounts=acc))
    assert ref(account="class_x", accounts=acc) == []


def test_sshare_listing_gives_each_of_the_users_accounts_its_fair_share():
    fs = gate.parse_sshare(SSHARE + " class_cse579spring2026||1|0.000749|2589301|0.000077|0.000077|||cpu=0\n")
    assert fs["class_cse579spring2026"] == 0.991186 and fs["class_cse59888883fall2026"] == 0.043954
    assert len(fs) == 5                                                 # an account's own row (no user) is skipped
    with pytest.raises(ValueError, match="header"):
        gate.parse_sshare("")                                          # ssh failed: nothing read, nothing assumed


def test_new_jobs_go_to_the_active_course_account_with_the_highest_fair_share():
    """Ritik, Dec 31: whichever allowed account has the highest fair-share at submit time; an account the user has no
    association with any more (sshare lists none) is inactive and skipped; grp_hdavulcu never, whatever its share."""
    acc = {a: dict(ACC["class_x"], account=a) for a in FOUR}
    fs = gate.parse_sshare(SSHARE)
    assert gate.pick(acc, fs) == "class_cse579spring2026"
    del fs["class_cse579spring2026"]                                   # ended: its association is gone
    assert gate.pick(acc, fs) == "class_cse57268549fall2026"
    assert gate.pick(dict(acc, grp_hdavulcu=dict(ACC["class_x"], account="grp_hdavulcu")),
                     {"grp_hdavulcu": 0.99, "class_cse598fall2026": 0.2}) == "class_cse598fall2026"
    assert gate.pick(acc, {}) is None


def test_the_cli_picks_the_account_at_submit_time_and_refuses_an_inactive_one(tmp_path, capsys):
    sq, ss = tmp_path / "squeue.txt", tmp_path / "sshare.txt"
    sq.write_text(HEADER + "\n")
    ss.write_text(SSHARE)
    base = ["--name", "v2-smoke-olmo", "--line", "smoke", "--gpus", "1", "--hours", "0.5", "--squeue", str(sq)]
    assert gate.main(["--account", "auto", "--sshare", str(ss), *base]) == 0
    out = capsys.readouterr().out
    assert "-A class_cse579spring2026 " in out and "0.991186" in out
    assert gate.main(["--account", "auto", *base]) == 1 and "--sshare" in capsys.readouterr().err
    ss.write_text(SSHARE.replace("class_cse598fall2026|ragarw68|1|0.000006|3334401|0.000099|0.000104|0.217951||cpu=0\n",
                                 ""))
    assert gate.main(["--account", "class_cse598fall2026", "--sshare", str(ss), *base]) == 1
    assert "inactive" in capsys.readouterr().err
    assert gate.main(["--account", "class_cse598fall2026", *base]) == 0  # without --sshare: accounts.conf only
    assert "-A class_cse598fall2026 " in capsys.readouterr().out


def test_every_ledger_row_names_the_course_account_it_ran_under():
    """Ritik, Dec 31: the ledger records which account each job ran under (sacct's Account)."""
    acc = gate.load_accounts()
    rows = gate.load_ledger()
    assert rows and all(r["account"] in acc and r["account"] not in gate.NEVER for r in rows)


def test_lab_account_is_never_used_even_if_listed():
    acc = dict(ACC, grp_hdavulcu=dict(ACC["class_x"], account="grp_hdavulcu"))
    assert any("never used" in w for w in ref(account="grp_hdavulcu", accounts=acc))
    assert any("never used" in w for w in ref(account="grp_davalcu", accounts=acc))


def test_a_listed_account_within_every_limit_passes():
    assert ref(gpus=1, hours=2) == []


def test_up_to_ten_jobs_submitted_and_the_rest_wait_for_the_qos():
    """Ritik, Dec 31 (8 from Dec 22, question 28; 4 from Dec 14): at most 10 submitted (running + pending), the class
    QoS's own MaxSubmitPU (sacctmgr, Dec 31), so E11 can queue beside M1 and E1; the QoS itself runs at most 2 and holds
    the rest."""
    nine = [job(1, "v2-a", "RUNNING", line="E1"), job(2, "v2-b", "RUNNING", line="E1")] + \
        [job(i, f"v2-{i}", line="E1", gpus=1, hours=1) for i in range(3, 10)]
    assert ref(live=nine) == []                                         # a tenth, queued behind two running
    ten = nine + [job(10, "v2-j", line="E1", gpus=1, hours=1)]
    assert any("past the 10 places" in w for w in ref(live=ten))
    small = {"class_x": dict(ACC["class_x"], max_submit=7.0)}
    assert any("max_submit" in w for w in ref(live=nine[:7], accounts=small))


def test_a_job_queued_behind_running_ones_may_pass_the_running_cap_but_never_alone():
    # two running 2 GPUs x 4 h hold the QoS's 960 running GPU-minutes: a third waits in the queue, as it should
    running = [job(1, "v2-a", "RUNNING", line="E1"), job(2, "v2-b", "RUNNING", line="E1")]
    assert ref(gpus=2, hours=4, live=running) == []
    assert any("never start" in w for w in ref(gpus=4, hours=5))       # 1,200 GPU-minutes alone > 960
    assert ref(gpus=4, hours=4) == []                                   # 960, the cap
    assert any("doesn't start" in w for w in ref(name="bench"))
    assert any("max wall" in w for w in ref(hours=30))
    assert any("max (4)" in w for w in ref(gpus=8))


def test_every_live_jobs_gpu_hours_count_against_the_800_and_its_lines_150_in_advance():
    assert any("over 800" in w for w in ref("E1", 1, 4, ledger=led(("B", 797))))                # 801
    assert any("over 800" in w for w in ref("E1", 1, 4, live=[job(1, line="B")], ledger=led(("B", 789))))   # 801
    assert ref("E1", 1, 4, live=[job(1, line="B")], ledger=led(("B", 787))) == []           # 787 + 8 + 4 = 799
    assert any("M2 would reach" in w for w in ref("M2", 1, 4, ledger=led(("M2", 148))))
    assert ref("M2", 1, 4, ledger=led(("M2", 148)), verdict_done=True) == []
    assert ref("E1", 1, 4, ledger=led(("M2", 148))) == []                                    # other lines don't count
    # queued and running jobs on the line count before they end: 130 + 8 + 8 + 8 = 154 > 150
    live = [job(1, state="RUNNING"), job(2)]
    assert any("M1 would reach 154.0" in w for w in ref("M1", 2, 4, live=live, ledger=led(("M1", 130))))
    assert ref("M1", 2, 4, live=[job(1, line="M3a")], ledger=led(("M1", 130))) == []        # 138
    # a live job with no line recorded counts against every line
    assert any("M1 would reach" in w for w in ref("M1", 2, 4, live=[job(1, line=None), job(2, line=None)],
                                                    ledger=led(("M1", 130))))


def test_each_models_next_job_is_chained_after_its_newest_live_one():
    live = [job(4033879, state="RUNNING"), job(4033901), job(4033902, "v2-gen-m1conf-qwen3-8b")]
    chain = [w for w in ref("M1", 2, 4, live=live, name="v2-gen-m1conf-olmo") if "chain" in w]
    assert chain and "afterany:4033901" in chain[0]                    # not chained: refused, naming the job
    assert any("chain" in w for w in ref("M1", 2, 4, live=live, name="v2-gen-m1conf-olmo", after=4033879))
    assert ref("M1", 2, 4, live=live, name="v2-gen-m1conf-olmo", after=4033901) == []
    assert ref("M1", 2, 4, live=live[:1], name="v2-gen-m1conf-qwen3-8b") == []      # no live job of its name


def test_squeue_listing_gives_each_live_jobs_gpus_time_limit_and_line():
    text = "\n".join([
        HEADER,
        "4033879      v2-gen-m1conf-olmo                       RUNNING    gres/gpu:a100:2                          "
        "4:00:00        3:10:00        class        line=M1                                 ",
        "4033880      v2-gen-m1conf-qwen3-8b                   PENDING    gres/gpu:a100:2                          "
        "4:00:00        4:00:00        class        line=M1                                 ",
        "4033881      v2-bench-x                               PENDING    gres/gpu:1                               "
        "45:00          45:00          class        (null)                                  ",
        "4033882      trackA-feeder                            PENDING    N/A                                      "
        "1-00:00:00     1-00:00:00     class                                                ",
    ]) + "\n"
    jobs = gate.parse_squeue(text)
    assert [(j["id"], j["state"], j["gpus"], j["hours"], j["line"]) for j in jobs] == [
        (4033879, "RUNNING", 2, 4.0, "M1"), (4033880, "PENDING", 2, 4.0, "M1"), (4033881, "PENDING", 1, 0.75, None),
        (4033882, "PENDING", 0, 24.0, None)]
    # every live job at its full time limit (the ledger has only ended jobs), the unlabelled one on every line:
    # 130 + 8 + 8 + 0.75 + 0 + 8 = 154.75
    assert any("M1 would reach 154.8" in w for w in ref("M1", 2, 4, live=jobs, ledger=led(("M1", 130))))


def test_squeue_listing_without_its_header_or_with_an_unknown_time_is_refused():
    with pytest.raises(ValueError, match="header"):
        gate.parse_squeue("")                                          # ssh failed: nothing read, nothing assumed
    with pytest.raises(ValueError, match="time"):
        gate.parse_squeue(HEADER + "\n1  v2-a  PENDING  gres/gpu:1  UNLIMITED  UNLIMITED  class  line=M1\n")


def test_the_cli_reads_squeue_and_the_chain(tmp_path, capsys):
    sq = tmp_path / "squeue.txt"
    sq.write_text(HEADER + "\n4033879  v2-gen-m1conf-olmo  RUNNING  gres/gpu:a100:2  4:00:00  3:00:00  class  line=M1\n")
    base = ["--account", "class_cse59888883fall2026", "--name", "v2-gen-m1conf-olmo", "--line", "M1", "--gpus", "2",
            "--hours", "4", "--squeue", str(sq)]
    assert gate.main(base) == 1 and "afterany:4033879" in capsys.readouterr().err
    assert gate.main(base + ["--after", "4033879"]) == 0
    out = capsys.readouterr().out
    assert "--comment=line=M1" in out and "--dependency=afterany:4033879,singleton" in out


def test_a_job_gated_on_the_last_one_passing_is_chained_afterok(tmp_path, capsys):
    # B3's full run starts only after a dry run whose own check passed (Ritik, Dec 14, 14:15): --ok prints afterok, so
    # a failed dry run leaves the full run pending, never started. --ok means nothing without --after: refused.
    sq = tmp_path / "squeue.txt"
    sq.write_text(HEADER + "\n4108707  v2-gen-b3p2dry-qwen3-8b  PENDING  gres/gpu:a100:1  0:30:00  0:30:00  class  line=B3\n")
    base = ["--account", "class_cse59888883fall2026", "--name", "v2-gen-b3p2-qwen3-8b", "--line", "B3", "--gpus", "1",
            "--hours", "3", "--squeue", str(sq)]
    assert gate.main(base + ["--after", "4108707", "--ok"]) == 0
    out = capsys.readouterr().out
    assert "--dependency=afterok:4108707,singleton" in out and "afterany" not in out
    assert gate.main(base + ["--ok"]) == 1 and "--ok" in capsys.readouterr().err


OTHER_QOS = [                                  # Dec 15: another project's jobs, on the lab account under QoS public
    "4204645  molt-data  RUNNING  N/A  8:00:00  7:49:59  public  (null)",
    "4204840  molt-pretrain  PENDING  gres/gpu:a100:1  1:30:00  1:30:00  public  (null)",
]


def v2_rows(n):
    return [f"42051{i:02d}  v2-gen-x{i}-olmo  PENDING  gres/gpu:a100:1  1:00:00  1:00:00  class  line=Bval"
            for i in range(n)]


def test_jobs_under_another_qos_dont_count_against_research_v2s_class_limits(tmp_path, capsys):
    """Dec 15: two jobs of another project (the lab account, QoS public) held 2 of research v2's 4 places. The class
    QoS's limits are its own (2 running, 10 submitted, 960 running GPU-minutes), so only jobs under the QoS of
    accounts.conf's accounts count: the cap, the account's limits and the budget (Ritik, Dec 15)."""
    sq = tmp_path / "squeue.txt"
    base = ["--account", "class_cse59888883fall2026", "--name", "v2-gen-fdryb3-qwen3-8b", "--line", "Bval",
            "--gpus", "1", "--hours", "1", "--squeue", str(sq)]
    sq.write_text("\n".join([HEADER, *OTHER_QOS, *v2_rows(2)]) + "\n")
    assert gate.main(base) == 0
    out = capsys.readouterr().out
    assert "Live: 2 (0 running)" in out and "not counted: 2 not research v2's (molt-data, molt-pretrain)" in out
    sq.write_text("\n".join([HEADER, *OTHER_QOS, *v2_rows(10)]) + "\n")
    assert gate.main(base) == 1 and "past the 10 places" in capsys.readouterr().err


def test_another_qos_jobs_hours_dont_count_against_the_budget(tmp_path):
    jobs = gate.parse_squeue("\n".join([HEADER, "9  big  PENDING  gres/gpu:a100:4  7-00:00:00  7-00:00:00  public  (null)"]))
    assert jobs[0]["qos"] == "public"
    live, other = gate.split_counted(jobs, gate.load_accounts())
    assert live == [] and [j["name"] for j in other] == ["big"]


CLASS_NOT_V2 = ([f"43541{i:02d}  molt-transplant  PENDING  gres/gpu:a100:1  4:00:00  4:00:00  class  (null)"
                 for i in range(16)]
                + [f"43542{i:02d}  molt-probe  PENDING  gres/gpu:a100:1  30:00  30:00  class  (null)" for i in range(6)])


def test_only_research_v2s_own_jobs_count_other_class_jobs_are_named(tmp_path, capsys):
    """Dec 16: another project's 22 jobs under the class QoS (on class_cse598fall2026) filled every place and the
    max-submit count, so no v2 job could go in. Ritik, Dec 16: count only v2's jobs. The 4 places, the account's
    limits and the budget count only v2- jobs; any other job is named in the output, not counted. Slurm's own limits
    still decide what runs."""
    sq = tmp_path / "squeue.txt"
    base = ["--account", "class_cse59888883fall2026", "--name", "v2-gen-fvalm5u-olmo", "--line", "M5",
            "--gpus", "2", "--hours", "3.75", "--squeue", str(sq)]
    sq.write_text("\n".join([HEADER, *CLASS_NOT_V2, *OTHER_QOS, *v2_rows(2)]) + "\n")
    assert gate.main(base) == 0
    out = capsys.readouterr().out
    assert "Live: 2 (0 running), 2 GPU-hours requested" in out
    assert "not counted: 24 not research v2's (molt-transplant x16, molt-probe x6, molt-data, molt-pretrain)" in out
    sq.write_text("\n".join([HEADER, *CLASS_NOT_V2, *v2_rows(10)]) + "\n")
    assert gate.main(base) == 1 and "past the 10 places" in capsys.readouterr().err


def test_a_class_job_that_isnt_v2s_doesnt_count_against_the_budget():
    jobs = gate.parse_squeue("\n".join([HEADER, "9  big  PENDING  gres/gpu:a100:4  7-00:00:00  7-00:00:00  class  (null)",
                                        "8  v2-gen-a-olmo  PENDING  gres/gpu:a100:2  2:00:00  2:00:00  class  line=M5"]))
    live, other = gate.split_counted(jobs, gate.load_accounts())
    assert [j["name"] for j in live] == ["v2-gen-a-olmo"] and [j["name"] for j in other] == ["big"]


def test_a_listing_without_the_qos_column_is_refused():
    old = HEADER.replace("QOS          ", "")
    with pytest.raises(ValueError, match="header"):
        gate.parse_squeue(old + "\n")


def test_m5s_line_is_capped_at_150_before_its_verdict_like_the_methods():
    """F's amendment 3 (Dec 15): M5, role demotion, has a line of its own, capped like M1-M4."""
    assert any("M5 would reach 152.0" in w for w in ref("M5", 1, 4, ledger=led(("M5", 148))))
    assert ref("M5", 1, 4, ledger=led(("M5", 148)), verdict_done=True) == []
    assert ref("M1", 1, 4, ledger=led(("M5", 148))) == []


def test_e11_has_a_line_of_its_own_capped_at_ten_gpu_hours():
    """Ritik, Dec 31: E11 on its own budget line, capped at 10 GPU-hours, counting the ledger's ended jobs, every live
    job of the line (and any live job without a line) at its full limit, and this one. No verdict lifts it."""
    assert ref(line="E11", ledger=led(("E11", 7.5)), live=[job(1, line="E11", gpus=1, hours=1)]) == []   # 9.5
    over = ref(line="E11", ledger=led(("E11", 8.5)), live=[job(1, line="E11", gpus=1, hours=1)])        # 10.5
    assert any("E11 would reach 10.5 GPU-hours, over its cap of 10" in w for w in over)
    assert any("E11 would reach" in w for w in ref(line="E11", ledger=led(("E11", 8.5)), verdict_done=True,
                                                     live=[job(1, line=None, gpus=1, hours=1)]))
    assert ref(line="E1", ledger=led(("E11", 9.9)), live=[job(1, line="E11", gpus=1, hours=1)]) == []  # other lines free


def test_e7_has_a_line_of_its_own_capped_at_25_gpu_hours():
    """E7 §6 (Ritik, Dec 28): a line of its own, at most 25 GPU-hours; the gate holds it like E11's."""
    assert ref(line="E7", ledger=led(("E7", 23.0)), live=[job(1, line="E7", gpus=1, hours=1)]) == []    # 25.0
    over = ref(line="E7", ledger=led(("E7", 23.0)), live=[job(1, line="E7", gpus=1, hours=1)], hours=1.5)
    assert any("E7 would reach 25.5 GPU-hours, over its cap of 25" in w for w in over)
