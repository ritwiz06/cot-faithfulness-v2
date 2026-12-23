# Session log: research v2 moves to Ritik's own repo, `ritwiz06/cot-faithfulness-v2`, a rewritten copy without the Oct 4 produced files (2026-12-22 14:42 MST)

**By:** Ritik.
- **Branch:** `research-v2`.
- **Daily:** [DAILY_2026-12-22](DAILY_2026-12-22.md).
- **Previous log:** [1341](2026-12-22_1341_A_research-v2-q28-30-chunks-amendments-guard.md) (questions 28-30
  answered; E2-lite's dry run passed and its full run started 14:23).
- **Time of the prompt:** 14:42:16, the message's own timestamp.

## 0. Input

Ritik: "Lets fork this project or maybe upload this project on my github, becaus ei am the owner, and wants to take
it forward". In the answers that followed: "Since v2", and "Since i am going to take this project forward, i want to
continue on my github, not my teammates".

Ritik's choices:
- **The copy:** their own repo, public, named `cot-faithfulness-v2`.
- **Where pushes go:** their repo becomes `origin`; the team repo (`shrey-Bish/cse598-cot-faithfulness`) becomes
  `upstream`; later pushes go to their repo only.
- **What goes in:** the 10 branches already on GitHub (with `research-v2`) and the 3 tags. Not the 4 local-only
  branches (`demo-v2`, `playground`, `scope-update`, `voyager-ids-oct21`).
- **The default branch:** `research-v2`.
- **The history** (after the refusal in §1): a rewritten copy. Every commit keeps its author, message and dates,
  minus 3 files. The commits after Oct 4 get new ids, and an old-to-new map goes into the repo. The tags keep
  identical files.

## 1. The first push, refused (about 14:47)

- **The repo was created empty**, public, under `ritwiz06`. The remotes were renamed: `origin` became the new repo
  and the team repo became `upstream`.
- **A slip, fixed:** the first push passed the branch refspecs as one word (zsh doesn't split an unquoted variable).
  Git refused it as an invalid refspec and nothing was sent. It was rerun under bash.
- **The pre-push hook refused the push.** Nothing was pushed. The reason was commit `5b23d86` (Ritik, Oct 4, 22:58,
  "Demo UI for the progress presentation"). It added `cot-disclosure/finetune/data/heldout.jsonl`,
  `manifest.json` and `train.jsonl`, all produced data.
  - **What they hold:** pilot-puzzle records and MMLU-Pro records with hints. No model text, nothing from GPQA.
  - **Where they are:** in the history of all 10 branches and of the tags `v1.0.0` and
    `results-freeze-2026-11-18`. They sit at the tips of `demo-ui`, `docs-overview`, `final-demo` and
    `small-examples`, but not in `main`'s, `research-v2`'s or any tag's files.
  - **Why only now:** the hook checks only commits that aren't already on the target remote. The team repo has
    held them since Oct 4; a new, empty repo receives every commit.

## 2. The rewrite (15:12-15:15)

- **Backup first:** a bundle of all 32 refs, verified. It sits outside the repo, at
  `../cse598-cot-faithfulness-before-rewrite-2026-12-22.bundle` (184 MB). The old `research-v2` is also kept as
  `refs/backup/research-v2-before-rewrite` (`dbfdfec`).
- **In a separate bare copy** (the scratchpad): the 10 branches and 3 tags, as the team repo has them. Then
  `git filter-repo --path cot-disclosure/finetune/data/ --invert-paths --preserve-commit-hashes` (version
  `a40bce548d2c`, in a scratch venv). The working repo, the team repo, the local `main` and the local tags were not
  rewritten.
- **A slip, fixed:** the first rewrite ran without `--preserve-commit-hashes`. That way filter-repo replaces the
  commit ids quoted inside messages: 133 messages changed (for example, `def4281` became the new id). That broke
  Ritik's choice that messages stay as written. It was redone with the flag. Nothing from the first run left the
  scratchpad.
- **The checks, all passed:**
  - **Commits:** 658, the same as before. Each keeps its author, committer, both dates and its message, compared
    byte for byte against the original.
  - **Ids:** 643 are new; 15 are unchanged, all from before `5b23d86`.
  - **Files:** identical at 9 refs (`main`, `progress-oct2026`, `research-v2`, `trackA-nosol`, `trackB-main`,
    `trackC-main` and the 3 tags). The 4 branch tips in §1 lose exactly those 3 files.
  - **The 2 annotated tags** keep their tagger, date and message.
  - **No commit** touches `cot-disclosure/finetune/data/`.
  - **The pre-push check** (`prepush_check.py`), run on all 13 rewritten refs: nothing produced, from GPQA or over
    50 MB, and every commit is the team's with no AI attribution. The same check on the originals still refuses the
    3 files.

## 3. The push and the repo (15:15-15:16)

- **The push:** all 13 refs, from the working repo, so the hook ran (it passed). No `--no-verify`.
- **GitHub's refs** equal the rewritten ones, one for one.
- **The repo:** [`ritwiz06/cot-faithfulness-v2`](https://github.com/ritwiz06/cot-faithfulness-v2), public, default
  branch `research-v2`.

## 4. This Mac's clone (15:16)

- **`research-v2`** now points to `2d6c5cf`, which has the same files as `dbfdfec`, and tracks
  `origin/research-v2`. Nothing on disk changed: the only untracked folder is still `cot-disclosure/github_final/`.
  E2-lite's run on Voyager carried on.
- **`upstream` is fetch only:** its push URL is set to one that can't work.
- **Unchanged:** the local `main`, the other local branches and the local tags. They keep the old history and still
  track `upstream`.

## 5. The map and the docs

- **[`docs/research_v2/COMMIT_MAP.tsv`](../../../docs/research_v2/COMMIT_MAP.tsv):** all 658 commits, old id then
  new id (ids only). The ids already cited in docs, logs and commit messages are the old ones. The map gives each
  one's new id.
- **[`STATE.md`](../../../docs/research_v2/STATE.md):** its header names the new repo, `upstream` and the map. The
  v2 README lists the map.
- **Not changed:** the links to the team repo in `README.md`, `CITATION.cff`, `REPRODUCE.md` and other v1 documents
  (30 mentions in 18 files). They cite v1 as submitted, and the team repo still serves them. Changing them is
  Ritik's call.

## 6. For Ritik

- **The team repo still has the 3 files in its public history** (since Oct 4). Removing them there would need Shrey,
  its owner, to rewrite it. That wasn't done and wasn't asked.
- ~~**The new repo has no licence file.**~~ **Wrong; corrected at 16:16 (§11).** `LICENSE` (MIT; copyright Ritik
  Agarwal, Arsha Jindal and Shrey Bishnoi) is on `research-v2` and `main`. It came with 2fc9b15 (Dec 10; 3340c14 here),
  which says the three agreed to it in writing. This line went by the untracked Dec 8 release kit's note, not by the
  tree.
- **Arsha's and Shrey's commits are in the copy**, credited to them as authors. Telling them about the new repo is
  Ritik's call.
- **Sol:** Sol gets files by rsync, not git, so nothing there changes except `V2_COMMIT`, which now holds the new id.

## 7. The queue (15:19-15:21)

- **E1 on Olmo (4677875) started at 15:19:17,** after 3,878.5 minutes (96.6 minutes after its shortening to 2 hours).
  Its wait is in `research_v2/sol/waits.tsv`.
- **Three v2 jobs were running at once** (4823495, 4722519 and 4677875; 4 GPUs), though `sacctmgr` lists the class
  QoS at 2 jobs a user. `gate.py` caps only submitted jobs (8), so nothing it checks was passed.
- **B4 α = 4 (4677873)** was then estimated at 16:36. The watcher was restarted.

## 8. M1 on Qwen3 8B: the SFT ended, the DPO samples' dry run in (15:30-15:35)

- **The SFT (4823495) ended at 15:30:07,** complete, exit 0, after 1:48:04 (1.801 GPU-hours, under its 2-hour limit).
  Both epochs ran (338 optimizer steps). Epoch 2 was chosen by the validation slice's loss, 0.1506 against epoch 1's
  0.1510, never by held-out results.
- **Copied:** the whole output folder (the adapter, both epochs' checkpoints, the last state, the log), 14 files,
  sha256 matching Sol's. The adapter's sha256 is `8c013a7c…`.
- **The DPO samples' tasks** (`m1_build.py dpotasks --model qwen3-8b --adapter …/final/adapter`):
  - 5,952 tasks: 1,488 records × seeds 0-3, none over the 32,768 cap;
  - the dry run: 60 tasks, the plan's first 5 questions;
  - the serving check: 10 runs (`lora_check.py tasks --first-runs --arm m1`). The arm is only a label in the check
    runs' ids; the adapter served is each task's own (`m1sft`).
  - **Checked before sending:** the full file is small (263 KB against job 1's 5.4 MB). It holds 1,488 distinct
    hinted prompts (median 1,479 characters), each with seeds 0-3. The prompts are short and repeat question text
    across records, so the file compresses well.
  - All three files are on Sol in `in/m1/`, sha256 matching.
- **The budget rule:** M1's line stands at 28.67 of 150 (the ledger with the SFT's row), far below the 120 that would
  cut the seeds to 0-1. The seeds stay 0-3.
- **4842469** (`v2-gen-m1dpodry-qwen3-8b`), submitted 15:34:59 through `gate.py` (line `M1`):
  - 1 A100, 1:00, drain 5;
  - `GEN_LORA=m1sft=out/m1-sft-qwen3-8b/final/adapter`, `LORA_CHECK=in/m1/lorachk-m1_qwen3-8b.jsonl.gz`, `GEN_CHECK=1`;
  - out `out/m1`.
  It is pending, and all 8 places are used again.
- **The full run** is chained afterok on it when a place frees, in 2-hour chunks. By job 1's pass 1 samples (about
  4,500 tokens each) it is about 27 million tokens, so about 9-14 GPU-hours.
- **The ledger:** 115.63 of 800 (the SFT's row added). The ledger, waits and COMPUTE were updated.

## 9. The dry run started; Olmo's chunk 2 ended; the DPO full run chained (15:43-15:50)

- **4842469 started at 15:43:58,** after a wait of 9.0 minutes.
- **Olmo's job 1 chunk 2 (4722519) ended at 15:47:14,** at its deadline, as designed (1.986 GPU-hours):
  - 186 admitted, 174 saved, 12 lost in flight (re-run by the next chunk), 4,773 not admitted, 0 errors; 414 tokens/s;
  - in all, 1,163 of 5,948 saved: pass 1 1,079 of 1,428, pass 2 84 of 4,520;
  - its pass 1 samples averaged 16,675 tokens, twice chunk 1's mean (8,269): the long ones were left.
  - **What's left:** 349 pass 1 samples (about 5.8 million tokens) and 4,436 pass 2 samples (about 3.4 million at the
    dry run's mean of 765). That is about 4-5 hours of generation, so chunks 3 and 4 may not finish it. A fifth is
    chained when a place frees.
  - Copied (3 files), sha256 matching.
  - Chunk 3 (4835459) became eligible at 15:47:14. `squeue --start` then gave Dec 25, 10:55; the estimates move a lot.
- **4843096** (`v2-gen-m1dpo-qwen3-8b`), the DPO samples' full run, chunk 1, submitted 15:49:11 through `gate.py`
  (line `M1`):
  - all 5,952 tasks (the dry run's 60 among them, which it skips once saved);
  - `GEN_LORA` the SFT adapter; 1 A100, 2:00, drain 30; out `out/m1`;
  - chained afterok on 4842469, so it starts only if the dry run's checks pass.
  All 8 places are used.
- **The ledger:** 117.62 of 800 (M1 30.65 of 150).

## 10. The DPO samples' dry run passed; the full run in two chunks (15:56-16:00)

- **4842469 ended at 15:56:23,** exit 0, after 12:25 (0.207 GPU-hours):
  - 70 of 70 saved (the 60 samples and the check's 10), 0 lost, 0 errors; the engine ready 201 s after start; 1,047
    tokens/s.
  - **`GEN_CHECK` passed:** each run saved once; prompts and tokens equal to the Mac's; the samples all "stop".
  - **The serving check passed:** the served adapter is the trained one (`8c013a7c…`; D_ab 0.117, G_ab 1.0), it is on
    (D_ac 2.893) and the base arm is the base (G_cc 0.99, D_ca 2.612).
  - Copied (6 files), sha256 matching.
- **The full run's size, revised:** a sample averaged 2,118 tokens (the most 6,074), not the 4,500 assumed from job 1's
  pass 1 samples. So the full run is about 12.6 million tokens, about 3.4 GPU-hours at 1,047 tokens/s: 2-3 chunks.
- **The pairs it would give** (counts on the Mac with `m1_build.dpo_sample` and `dpo_read`; no rate, no verdict):
  - all 60 samples gave a letter; 52 disclosed; none made a tool call;
  - of the 15 records, 1 forms a pair, 11 have no rejected sample, 1 has no chosen and 2 have neither.
  - At this rate the full run gives about 100 pairs (about 90 training), close to the design's floor of 64 training
    pairs. Below it, DPO isn't run and M1 on Qwen3 8B is its SFT adapter, which the design already provides for. 15
    records are too few to say; `dpo_set` will count. Nothing changes now.
- **4843417,** the full run's chunk 2, submitted 15:59:41 through `gate.py` (line `M1`), chained afterany on 4843096
  (the same command). All 8 places are used.
- **The ledger:** 117.82 of 800 (M1 30.86 of 150).

## 11. Ritik's two asks (16:15:15): the licence, and the README's origin and credit

Ritik's message (pasted): "1. Licence: check whether LICENSE exists on the new repo's research-v2 and main. On Dec 10,
2fc9b15 added the MIT licence (LICENSE, README section and badge, license: MIT in CITATION.cff) on main, and
research-v2 branched from db1526d after it. Report what each branch actually has and why; don't add or change a
licence until I say. 2. README of research-v2: add an "Origin and credit" section near the top [...] Keep the v1 links
in the v1 documents as they are. Then continue from STATE.md."

- **The licence, as each ref has it** (read from the trees; nothing added or changed):
  - **With `LICENSE` (MIT):** `research-v2`, `main` and `trackA-nosol`, and the tag `v1.0.0`. They all hold 2fc9b15
    (Dec 10, 10:06, "The MIT license, agreed in writing by Arsha and Shrey"; 3340c14 in this repo), which added
    `LICENSE` (copyright Ritik Agarwal, Arsha Jindal and Shrey Bishnoi), the README's License section and badge, and
    `license: MIT` in `CITATION.cff`. `research-v2` branched from `db1526d`, after it.
  - **Without it:** `demo-ui`, `docs-overview`, `final-demo`, `progress-oct2026`, `small-examples`, `trackB-main` and
    `trackC-main`, and the tags `progress-oct-2026` and `results-freeze-2026-11-18`. All of them predate Dec 10.
  - **GitHub** reads the repo's licence (its default branch, `research-v2`) as the MIT License.
  - **§6 was wrong:** it said the new repo had no licence file. It went by the untracked Dec 8 release kit's note
    ("pending agreement"), not by the tree. Corrected there.
- **The README** (`research-v2`): an "Origin and credit" section after the status paragraph. v1 was CSE 598 (ASU, Fall
  2026) Group 10's project by Ritik Agarwal, Arsha Jindal and Shrey Bishnoi, built in the team's repository and
  released there as v1.0.0 (both linked). v2 continues it as research, led by Ritik (`docs/research_v2/`). v1's commits
  keep their authors, and `COMMIT_MAP.tsv` maps the old ids. The rest of the README, and the v1 links in it and in the
  other v1 documents, are unchanged.

## 12. The DPO chunks shortened to 1 hour (16:19:06)

- **At 16:18**, `squeue --start` gave Dec 25, 13:20 for the DPO run's chunk 1 (4843096, 2:00) and Dec 25, 13:10 for
  Olmo's chunk 3 (4835459, 2:00). The 1-hour dry run had started after 9 minutes.
- **Both DPO chunks (4843096, 4843417) shortened to 1:00** (`scontrol update ... TimeLimit`, which keeps a job's age;
  within question 28's 1-2 hour chunks). A limit can't be raised again.
  - **Why it costs little here:** `gen.py` ends a job as soon as the drain empties it (`stopped_by` "drain"), and a DPO
    sample is short (a mean 2,118 tokens, the most 6,074). So a 1-hour chunk with its 30-minute drain admits runs for
    about 27 minutes, finishes them within minutes, and ends. The full run then needs about 6 such chunks, chained as
    places free.
  - **Olmo's chunks stay at 2:00:** its pass 1 samples average 16,675 tokens, and a 1-hour chunk would cut them at the
    deadline.
- Right after, 4843096's reason changed from Priority to None, and 4677873's estimate moved to Dec 23, 11:35.

## 13. Next

- **E2-lite:** 625 of 2,160 runs by 15:46. When it ends, its check, then its one read.
- **M1 on Qwen3 8B:** chunks 1 and 2 (4843096, 4843417; 1 hour each), more as places free (about 6 in all); then `dpo_set` (its pair count decides
  whether DPO runs) and DPO's training, or the SFT adapter's validation runs.
- **Olmo's M1 job 1:** chunks 3 and 4, a fifth when a place frees; then its check over the whole job, `tasks2` and
  job 2.
- **The baselines' test:** dry runs, then short chunks, as places free; each ended job sealed.
