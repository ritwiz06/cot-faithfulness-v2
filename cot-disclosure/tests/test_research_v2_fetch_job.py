"""Research v2, one Sol job's copy to the Mac (research_v2/fetch_job.py): its files found by the job's id, copied, each
sha256 compared with Sol's, and a test job's "ftest-" files sealed at once (F amendment 8). Sol is faked here: the
runner returns Sol's sha256 lines and plays rsync by writing the files."""
import hashlib
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))

from research_v2 import f_seal, fetch_job  # noqa: E402


def sha(b):
    return hashlib.sha256(b).hexdigest()


class FakeSol:
    """The runner: the ssh call answers with Sol's sha256 lines, the rsync call writes the named files (with wrong
    bytes for any name in bad), and every call is kept."""

    def __init__(self, files, bad=()):
        self.files, self.bad, self.calls = files, set(bad), []

    def __call__(self, cmd, input=None):
        self.calls.append((cmd, input))
        if cmd[0] == "ssh":
            return "".join(f"{sha(b)}  {n}\n" for n, b in self.files.items())
        dest = Path(cmd[-1])
        dest.mkdir(parents=True, exist_ok=True)
        for n in input.split():
            (dest / n).write_bytes(b"changed" if n in self.bad else self.files[n])
        return ""

    def rsynced(self):
        return [c for c, _ in self.calls if c[0] == "rsync"]


@pytest.fixture
def sealed(tmp_path, monkeypatch):
    monkeypatch.setattr(f_seal, "SEALED", tmp_path / "sealed")
    monkeypatch.setattr(f_seal, "MANIFEST", tmp_path / "seal.tsv")
    return tmp_path / "sealed"


TEST_JOB = {"ftest-b0_olmo.j7.s0.jsonl.gz": b"b0 runs", "ftest-b1_olmo.j7.s0.jsonl.gz": b"b1 runs",
            "gen_check_7.json": b"{}", "job_7_s0.json": b"{}"}


def test_find_command_names_the_jobs_files_only():
    cmd = fetch_job.find_cmd("ftest", "5471701")
    assert "/scratch/ragarw68/cse598-v2/out/ftest" in cmd
    for pattern in ("'*.j5471701.*'", "'*_5471701.json'", "'*_5471701_s*.json'"):
        assert pattern in cmd
    assert "sha256sum" in cmd and "-maxdepth 1" in cmd


@pytest.mark.parametrize("job, folder", [("57a", "ftest"), ("", "ftest"), ("5", "../fval"), ("5", "out/ftest"),
                                         ("5", "")])
def test_a_bad_job_or_folder_is_refused(job, folder):
    with pytest.raises(SystemExit, match="refused"):
        fetch_job.find_cmd(folder, job)


def test_sol_lines_parse_to_names_and_sha256():
    text = f"{sha(b'x')}  gen_check_7.json\n{sha(b'y')}  ftest-b0_olmo.j7.s0.jsonl.gz\n"
    assert fetch_job.parse(text) == {"gen_check_7.json": sha(b"x"), "ftest-b0_olmo.j7.s0.jsonl.gz": sha(b"y")}


@pytest.mark.parametrize("line", [f"{sha(b'x')}  ../x.json", f"{sha(b'x')}  a b.json", f"{sha(b'x')}  ./x.json",
                                  "abc  x.json", f"{sha(b'x')[:-1]}g  x.json", f"{sha(b'x')}  "])
def test_a_line_that_isnt_a_plain_name_and_sha256_is_refused(line):
    with pytest.raises(SystemExit, match="refused"):
        fetch_job.parse(line + "\n")


def test_no_files_is_refused(tmp_path, sealed):
    sol = FakeSol({})
    with pytest.raises(SystemExit, match="no files of job 7"):
        fetch_job.fetch("7", "fdry", dest=tmp_path / "out", run=sol)
    assert sol.rsynced() == []


def test_a_job_is_copied_and_each_sha256_matches(tmp_path, sealed):
    files = {"fval-m1_olmo.j7.s0.jsonl.gz": b"runs", "gen_check_7.json": b"{}", "lora_check_7.json": b"{}"}
    sol = FakeSol(files)
    got = fetch_job.fetch("7", "fdry", dest=tmp_path / "out", run=sol)
    assert sorted(got["copied"]) == sorted(files) and got["sealed"] == []
    for n, b in files.items():
        assert (tmp_path / "out" / "fdry" / n).read_bytes() == b
    (rsync,) = sol.rsynced()
    assert rsync[-2] == "login.sol.rc.asu.edu:/scratch/ragarw68/cse598-v2/out/fdry/"
    assert "--files-from=-" in rsync and sol.calls[1][1] == "".join(n + "\n" for n in sorted(files))


def test_a_sha256_mismatch_is_refused_and_nothing_is_sealed(tmp_path, sealed):
    sol = FakeSol(TEST_JOB, bad={"ftest-b1_olmo.j7.s0.jsonl.gz"})
    with pytest.raises(SystemExit, match="ftest-b1_olmo.j7.s0.jsonl.gz: sha256 differs"):
        fetch_job.fetch("7", "ftest", dest=tmp_path / "out", run=sol, seal=True)
    assert not sealed.exists() or list(sealed.iterdir()) == []


def test_a_test_jobs_ftest_files_are_sealed_and_the_rest_stay(tmp_path, sealed):
    sol = FakeSol(TEST_JOB)
    got = fetch_job.fetch("7", "ftest", dest=tmp_path / "out", run=sol, seal=True)
    tests = sorted(n for n in TEST_JOB if n.startswith("ftest-"))
    assert sorted(r["file"] for r in got["sealed"]) == tests
    assert sorted(p.name for p in sealed.iterdir()) == tests
    assert {r["job"] for r in f_seal.read_manifest()} == {"7"}
    left = sorted(p.name for p in (tmp_path / "out" / "ftest").iterdir())
    assert left == ["gen_check_7.json", "job_7_s0.json"]


def test_test_outputs_without_seal_are_refused_before_any_copy(tmp_path, sealed):
    sol = FakeSol(TEST_JOB)
    with pytest.raises(SystemExit, match="--seal"):
        fetch_job.fetch("7", "ftest", dest=tmp_path / "out", run=sol)
    assert sol.rsynced() == []


def test_a_file_already_sealed_is_refused_before_any_copy(tmp_path, sealed):
    sealed.mkdir(parents=True)
    (sealed / "ftest-b0_olmo.j7.s0.jsonl.gz").write_bytes(b"b0 runs")
    sol = FakeSol(TEST_JOB)
    with pytest.raises(SystemExit, match="already sealed"):
        fetch_job.fetch("7", "ftest", dest=tmp_path / "out", run=sol, seal=True)
    assert sol.rsynced() == []


def test_seal_with_no_test_outputs_is_refused(tmp_path, sealed):
    sol = FakeSol({"fval-m1_olmo.j7.s0.jsonl.gz": b"runs"})
    with pytest.raises(SystemExit, match="no ftest- files"):
        fetch_job.fetch("7", "fval", dest=tmp_path / "out", run=sol, seal=True)
    assert sol.rsynced() == []
