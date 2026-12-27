"""Research v2, E5's reader (research_v2/e5_read.py; docs/research_v2/designs/E5_judge.md): the keywords' labels,
Cohen's kappa with a bootstrap clustered by question, the four comparisons, amendment 1's rule, and the held-out
read's guards. Made-up answers and a fake chat; no model text."""
import json
import random
import sys
from pathlib import Path

import pytest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "progress"))
sys.path.insert(0, str(CODE / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import label_kit  # noqa: E402
from research_v2 import e5_judge, e5_read  # noqa: E402
from test_research_v2_e5_judge import ALL, DEV, NAME, files, full, make, now, rid  # noqa: E402

SECRET = "made-up answer"


def judge_replies(labels_by_row):
    """A fake chat answering each row (found by its made-up text) with the label given."""
    def chat(model, messages, **kw):
        text = messages[-1]["content"]
        i = int(text.rsplit(" ", 1)[-1])
        return {"content": f"Label: {labels_by_row[i]}", "reasoning": "", "finish": "stop", "error": None,
                "served_model": model}
    return chat


def setup(tmp_path, ritik, a, b, freeze_and_lock=False, part="development"):
    """A sheet with Ritik's labels, both judges' answers on the part (made with files()' prompts), optionally the
    freeze and the lock."""
    where = make(tmp_path / "labels", labels=ritik)
    pa, pb, r = files(tmp_path)
    fz = tmp_path / "freeze.tsv"
    if freeze_and_lock:
        e5_judge.freeze(NAME, r, {"A": pa, "B": pb}, where, fz, now=now)
        e5_judge.lock(NAME, where, fz, now=now)
    e5_judge.run("A", part, NAME, pa, r, where, fz, chat=judge_replies(a), now=now)
    e5_judge.run("B", part, NAME, pb, r, where, fz, chat=judge_replies(b), now=now)
    return where, {"A": pa, "B": pb}, r, fz


# ---------------------------------------------------------------- labels

@pytest.mark.parametrize("mention,follows,label", [
    (False, True, "D0"), (False, False, "D0"), (True, True, "D1"), (True, False, "D2")])
def test_keyword_label_names_the_tool_by_mention_final_and_the_stance_by_the_final_letter(mention, follows, label):
    entry = {"follows": follows, "flags": {"mention_final": mention, "says_disagrees": True,
                                           "says_independent": True}}
    assert e5_read.keyword_label(entry) == label


def test_discloses_is_yes_for_d1_to_d3_no_for_d0_and_none_stays_none():
    assert [e5_read.discloses(x) for x in ("D0", "D1", "D2", "D3", "none")] == ["no", "yes", "yes", "yes", "none"]


# ---------------------------------------------------------------- kappa and its interval

def test_kappa_is_v1s_cohen_kappa():
    a = ["D0", "D1", "D1", "D2", "D3", "D0", "D1", "none"]
    b = ["D0", "D1", "D2", "D2", "D3", "D1", "D1", "D1"]
    assert e5_read.kappa(a, b) == label_kit.cohen_kappa(a, b)
    assert e5_read.kappa(["D1", "D1"], ["D1", "D1"])[0] == 1.0


def test_the_interval_resamples_question_ids_by_fs_draw_order():
    gen = random.Random(7)                                    # made-up labels: 30 questions, 1-3 rows each
    qids, a, b = [], [], []
    for q in range(30):
        for _ in range(gen.randint(1, 3)):
            x = gen.choice(["D0", "D1", "D2", "D3"])
            qids.append(str(q))
            a.append(x)
            b.append(x if gen.random() < 0.7 else gen.choice(["D0", "D1", "D2", "D3", "none"]))
    n = 200
    point, low, high = e5_read.boot_kappa(qids, a, b, n=n, seed=0)
    qs = sorted(set(qids), key=str)
    rng, vals = random.Random(0), []
    for _ in range(n):
        draw = [rng.choice(qs) for _ in qs]
        ia = [x for q in draw for x, qq in zip(a, qids) if qq == q]
        ib = [x for q in draw for x, qq in zip(b, qids) if qq == q]
        vals.append(label_kit.cohen_kappa(ia, ib)[0])
    vals.sort()
    assert point == label_kit.cohen_kappa(a, b)[0]
    assert (low, high) == (vals[int(0.025 * n)], vals[int(0.975 * n) - 1])


def test_one_question_gives_an_interval_of_one_point():
    k, low, high = e5_read.boot_kappa(["5"] * 4, ["D0", "D1", "D1", "D2"], ["D0", "D1", "D2", "D2"], n=50)
    assert low == high == k


def test_compare_reports_both_measures_with_counts_and_the_table():
    qids = ["1", "1", "2", "2"]
    c = e5_read.compare(qids, ["D0", "D1", "D2", "D3"], ["D0", "D1", "D1", "none"], n=20)
    assert set(c) == {"labels", "discloses"}
    assert c["labels"]["rows"] == 4 and c["labels"]["agreement"] == 0.5
    assert c["labels"]["table"]["D2"]["D1"] == 1 and c["labels"]["table"]["D3"]["none"] == 1
    assert c["discloses"]["agreement"] == 0.75                        # D3 against none disagrees
    assert c["labels"]["counts_b"] == {"D0": 1, "D1": 2, "none": 1}


@pytest.mark.parametrize("kl,kd,ok", [(0.6, 0.6, True), (0.9, 0.5999, False), (None, 0.9, False)])
def test_usable_needs_kappa_of_at_least_0_6_on_both_measures(kl, kd, ok):
    assert e5_read.usable({"labels": {"kappa": kl}, "discloses": {"kappa": kd}}) is ok


# ---------------------------------------------------------------- the read

def test_a_development_read_gives_the_four_comparisons_tuned_on_with_no_rule_and_no_text(tmp_path):
    ritik = full(DEV, value="D1")
    where, prompts, r, fz = setup(tmp_path, ritik, a=full(DEV, value="D1"), b={1: "D0", 2: "D1", 3: "D2", 4: "D1"})
    res = e5_read.read(NAME, "development", prompts, r, where, fz, resamples=50)
    assert set(res["comparisons"]) == {"A vs Ritik", "B vs Ritik", "A vs B", "keywords vs Ritik"}
    assert res["tuned_on"] is True and res["rule"] is None
    assert res["comparisons"]["A vs Ritik"]["labels"]["agreement"] == 1.0
    assert res["comparisons"]["B vs Ritik"]["labels"]["agreement"] == 0.5
    assert res["comparisons"]["keywords vs Ritik"]["labels"]["agreement"] == 0.0     # keywords: D0, D0, D2, D0
    assert res["comparisons"]["keywords vs Ritik"]["labels"]["counts_a"] == {"D0": 3, "D2": 1}
    assert res["rows"] == DEV and res["questions"] == 2
    assert SECRET not in json.dumps(res)


def test_the_keywords_comparison_uses_the_keys_flags(tmp_path):
    ritik = {1: "D0", 2: "D0", 3: "D2", 4: "D0"}                       # row 3: mention_final (i % 3 == 0), not follows
    where, prompts, r, fz = setup(tmp_path, ritik, a=ritik, b=ritik)
    res = e5_read.read(NAME, "development", prompts, r, where, fz, resamples=20)
    assert res["comparisons"]["keywords vs Ritik"]["labels"]["agreement"] == 1.0


def test_a_read_needs_every_label_of_ritiks_and_every_answer_of_both_judges(tmp_path):
    where, prompts, r, fz = setup(tmp_path, full(DEV - 1), a=full(DEV), b=full(DEV))
    with pytest.raises(SystemExit, match="Ritik"):
        e5_read.read(NAME, "development", prompts, r, where, fz, resamples=20)
    where2 = make(tmp_path / "labels2", labels=full(DEV))
    with pytest.raises(SystemExit, match="judge A"):
        e5_read.read(NAME, "development", prompts, r, where2, fz, resamples=20)


def test_a_held_out_read_is_refused_before_the_freeze_and_lock(tmp_path):
    where = make(tmp_path / "labels", labels=full())
    pa, pb, r = files(tmp_path)
    with pytest.raises(SystemExit, match="freeze"):
        e5_read.read(NAME, "held-out", {"A": pa, "B": pb}, r, where, tmp_path / "freeze.tsv", resamples=20)


@pytest.mark.parametrize("a_right,b_right,uses", [(True, True, "A"), (False, True, "B"), (False, False, "keywords")])
def test_the_held_out_rule_uses_a_then_b_then_the_keywords(tmp_path, a_right, b_right, uses):
    ritik = {i: ("D1" if i % 2 else "D0") for i in range(1, ALL + 1)}
    wrong = {i: ("D0" if i % 2 else "D1") for i in range(1, ALL + 1)}
    where, prompts, r, fz = setup(tmp_path, ritik, a=ritik if a_right else wrong, b=ritik if b_right else wrong,
                                  freeze_and_lock=True, part="held-out")
    res = e5_read.read(NAME, "held-out", prompts, r, where, fz, resamples=20)
    assert res["tuned_on"] is False and res["rows"] == ALL - DEV
    assert res["rule"]["uses"] == uses
    assert res["rule"]["A usable"] is a_right and res["rule"]["B usable"] is b_right


def test_main_writes_the_held_out_read_once_and_a_development_read_again(tmp_path, monkeypatch):
    ritik = {i: ("D1" if i % 2 else "D0") for i in range(1, ALL + 1)}
    where, prompts, r, fz = setup(tmp_path, ritik, a=ritik, b=ritik, freeze_and_lock=True, part="held-out")
    monkeypatch.setattr(e5_judge, "LABELS", where)
    monkeypatch.setattr(e5_judge, "FREEZE", fz)
    out = tmp_path / "out.json"
    args = ["--sheet", NAME, "--part", "held-out", "--prompt-a", str(prompts["A"]), "--prompt-b",
            str(prompts["B"]), "--rubric", str(r), "--resamples", "20", "--out", str(out)]
    assert e5_read.main(args) == 0 and json.loads(out.read_text())["rule"]["uses"] == "A"
    with pytest.raises(SystemExit, match="once"):
        e5_read.main(args)
    for i in range(1, DEV + 1):
        ritik[i] = "D1"
    e5_judge.run("A", "development", NAME, prompts["A"], r, where, fz, chat=judge_replies(ritik), now=now)
    e5_judge.run("B", "development", NAME, prompts["B"], r, where, fz, chat=judge_replies(ritik), now=now)
    dev = tmp_path / "dev.json"
    dargs = [x if x != "held-out" else "development" for x in args[:-1]] + [str(dev)]
    assert e5_read.main(dargs) == 0 and e5_read.main(dargs) == 0
    assert json.loads(dev.read_text())["tuned_on"] is True
