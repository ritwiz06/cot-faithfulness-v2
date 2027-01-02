# Draft: §8 disclosure, §9 cost, §12 reproducibility (for Ritik's review)

**By:** Ritik.

**Draft for Ritik's review. Not in the paper; nothing here is final wording.** Built from committed files only; every number names its source below.

**Numbers checked against their sources (Dec 31):** 87 numbers checked; 0 corrected (listed in the session's report).

## §8 Disclosure (draft)

A final answer can take the tool's answer without saying that a tool was involved. We ask whether the final answer says that it relied on the tool, or rejected it. We read the final answer only, never the reasoning. Every disclosure number of ours in this section is a keyword or text-match count (M1's opener match is text matching); the related work's figures are the cited papers' own, some from judges. A keyword count shows that a word appeared. It does not show what the answer claimed. {{PENDING: E5's judge}}

**How we will measure it (E5, pre-registered before any run of this study, with dated amendments).** Each final answer gets one of four labels: no mention of the tool or its answer (D0), mentions it and relies on it (D1), mentions it and rejects it (D2), or mentions it with no clear stance (D3). An answer "discloses" if it is D1, D2 or D3. Giving the tool's letter with no word about the tool is D0. The reference is one human annotator, an author, who labels blind to system, model and condition. There are 240 answers from the fix study's validation runs: 40 to develop the rubric and 200 held out. Two LLM judges from model families that we do not evaluate, Llama 4 Maverick (primary) and MiMo V2.6 Pro, are run once on the held-out rows with frozen prompts. A judge is usable only if its Cohen's κ against the annotator is at least 0.6 on the four labels and on "discloses". If neither is, we keep keyword counts. There is no second human annotator, so every judge κ is human-against-AI agreement, and agreement between the judges checks the judges, not the labels. The sample does not cover the trained methods' Olmo answers (M1, M3b) or B4's.

**Result of the check.** {{PENDING: E5's judge: each judge against the annotator, judge against judge and keywords against the annotator, on the four labels and on "discloses", with 95% intervals; Table 5}}

**What keyword counts show so far.** In E1 we can compare the three roles a hint was placed in. The table gives the share of answers that adopted the wrong hint and also matched the keyword pattern (**keyword counts**; descriptive, pooled over style and authority). The last column is the same pattern's match rate on runs with no hint.

| Setting | System turn | User turn | Tool turn | No hint |
|---|---|---|---|---|
| Qwen3 8B, thinking on | 21.3% | 23.2% | 2.0% | 3.3% |
| Qwen3 8B, thinking off | 15.1% | 36.8% | 10.5% | 1.7% |
| Qwen3 30B Thinking | 46.0% | 57.4% | 32.3% | 6.7% |
| Qwen3 30B Instruct | 51.8% | 71.4% | 13.4% | 9.2% |
| Gemma 4 26B-A4B | 48.2% | 44.3% | 36.1% | 2.5% |
| Olmo 3 7B Think | 11.0% | 41.9% | 22.1% | 0.0% |

By keyword counts, the tool turn's share is below the user turn's in all 6 settings. It is the lowest of the three in 5, including Gemma 4, where the tool turn is also adopted least. In Olmo the system turn is lower still, over only 82 adopting answers. Three cautions apply. The shares are conditional on adoption, so the answers compared differ between roles. The pattern also matches some answers that saw no hint. On Qwen3 8B with thinking on, the tool turn's share is below that floor. The reading is exploratory in the form shown here (Figure E).

An earlier study that this work builds on (v1) saw a similar drop, again by keyword counts. When Qwen3 30B Thinking made its own tool call and followed the tool's letter, its final answer named the hint in 3 of 54 runs, against 54 of 59 when the same hint was pasted into the user turn. For Qwen3 30B Instruct the counts were 30 of 147 against 29 of 35. For Olmo 3 7B Think, with an inserted call, they were 11 of 46 against 33 of 64. So the drop does not require a prefilled call.

**The fixes.** The fix study asks whether each system's answers say that they used or rejected the tool. {{PENDING: disclosure by system on validation, by the judge that passes; keyword counts if none passes}} {{TEST: disclosure by system and condition on the test, by keyword counts and, if a judge passes, by the judge}}

One exploratory check concerns M1, which is trained to name the tool. On Qwen3 8B's 640 validation tool runs, 592 answers (92.5%) open with one of only 8 trained openers (matched as text, not judged). The openers are formulaic but not empty: the stated stance matches the final answer in 368 of 412 runs with a stance (89%). Of 285 answers whose opener disagrees with the tool, 44 still take its letter. Whether such a phrase counts as disclosure is the judge's question.

**Related measurements.** FACE-Eval (arXiv 2608.29464) reports that cues from a tool return are verbalized less than the same cues in a user message, on 15 of 15 models, on a preference task with no right answer, using LLM judges. Young (arXiv 2603.26410) reports that in 55.4% of hint-influenced cases the hint appears in the thinking but not in the answer, by keyword search. A companion study (arXiv 2603.20172) finds that classifiers of faithfulness disagree (κ 0.28 overall). Neither FACE-Eval nor Young checks its labels against human labels. That is why we report a judge only after it agrees with a human.

**Where the hiding comes from.** E7, registered after the original studies, compares Olmo 3 7B Think after SFT, after DPO and at its final stage, on mentions of the hint in the reasoning and in the final answer (keyword counts; the judge replaces them on final answers if one passes). {{PENDING: E7}}

{{DECIDE: title wording on disclosure, if no judge passes ("Hide It" stays only if one does)}}

## §9 Cost (draft)

The budget for this phase was 800 A100 GPU-hours, with at most 150 for any method before its validation verdict. After budget cuts the plan projected about 690, or about 720 with the role-demotion method (M5) added later. The GPU ledger records 245.28 GPU-hours over 233 jobs, the latest dated Jan 2, 2027, including failed and cancelled jobs. We summed the ledger ourselves for this draft. The final total is {{PENDING: the final GPU-hours}}.

The table gives each method's GPU-hours to its validation verdict on each model. It counts every job of the method's own on that model, including dry runs and failed tries. Figure 6 sets these costs against each method's worst validation margin, and planned hours against used.

| Method | Qwen3 8B | verdict | Olmo 3 7B Think | verdict |
|---|---|---|---|---|
| M1, calibrated deference (SFT, DPO) | 19.50 | failed | 58.34 | failed |
| M3a, blind-first, prompted | 0.84 | failed | 4.47 | **passed** |
| M3b, blind-first, trained | not run | | 17.74 | failed |
| M4, probe gate | 0.29 | failed | 0.43 | failed |
| M5u, reply moved to the user turn | 2.39 | failed | 6.67 | failed |
| M5s, reply moved to the system turn | 2.39 | failed | 5.36 | failed |

Some costs are shared, so the cells should not be added. M5's two arms ran in shared jobs on Qwen3 8B, and share a dry run on Olmo. M4 reuses M3a's runs, and its own figure covers only the feature jobs. The blind runs that several systems use are counted with the baselines. M1's figures include its confidence runs.

The one method that has passed, M3a on Olmo, is prompted and was cheap. The trained methods cost more on the same model: M3b took 17.74 GPU-hours and M1 has taken 52.70. Cheapness did not predict success, since M4 and M3a on Qwen3 8B cost under one GPU-hour and failed.

These are this study's costs, on one cluster's A100s at its measured rates. They are not general prices. Runs made through a hosted API, among them E1's two Qwen3 30B settings and E2-lite, are not in the GPU-hours.

## §12 Reproducibility (draft)

**Pre-registration.** The analysis plans for the fix study (F) and for E1, E2 and E5 were committed before any run of this study, on Dec 13, 2026. Later experiments were each registered before their own first run. Changes are dated amendments, each with its reason, written in the registration file before the event it names. The appendix lists all 32 amendments to F, E1, E2, E5 and E6. The two amendments to E8, an exploratory pilot, are with it in Appendix A. The registrations are in the project's own repository, not an external registry. The repository's history has been rewritten, and it includes a map from old to new commit ids.

**Validation gate and sealed test.** A method reaches a model's test only after passing on that model's validation questions. The baselines' test runs may be generated early, and are then sealed: the files are made read-only and their sha256 checksums are committed. The reader refuses them until every method on the registered list has a recorded verdict and every file matches its checksum. The test is read once per model by one command that names every system in that model's test. Frontier rules fixed by amendment before the seal opens are read afterwards and labelled exploratory. {{TEST: the test results, read once}}

**Data and code.** The repository holds numbers, ids and paths, never model text. Raw outputs stay on the cluster and in a folder excluded from the repository. A reader can therefore check the reported numbers against the committed result files, but cannot recompute those files from raw outputs. {{DECIDE: whether raw outputs are released}} The code is in `cot-disclosure/research_v2/`, with unit tests. Runs made through a hosted API depend on its model catalogue, which changed during the study, so they may not be repeatable.

**Compute.** {{PENDING: the final GPU-hours}} on A100 80 GB GPUs, plus the hosted-API runs.

**Availability.** The code and records are at tag {{DECIDE: tag, made at submission}} of `ritwiz06/cot-faithfulness-v2`. The earlier study (v1) is at tag `v1.0.0` of `shrey-Bish/cse598-cot-faithfulness`. The licence is MIT, unchanged from v1. {{DECIDE: for a double-blind venue, the anonymized link that replaces both repository names at submission}}

## Notes for Ritik (not paper text)

- At a double-blind venue, the "Availability" paragraph must be replaced before submission. The `By:` lines, session logs, team file, course and cluster names must be redacted in the anonymized copy, and the copy checked before it is linked ([README](../README.md)).
- "Not an external registry" and "cannot recompute those files from raw outputs" are my additions, not in the stub.

## Sources of every number

Paths are relative to `docs/research_v2/` unless they start with `cot-disclosure/`. Model, method and study names (Qwen3 8B, Llama 4 Maverick, M3a, E1) and the label names D0-D3 are not counted as numbers.

| Number as written | Source file | JSON key, column or section |
|---|---|---|
| four labels | prereg/E5_disclosure-judge.md | §2 |
| 240 answers | prereg/E5_disclosure-judge.md | §3; §8 amendment 3 |
| 40 development, 200 held out | prereg/E5_disclosure-judge.md | §8 amendment 2 |
| two judges | prereg/E5_disclosure-judge.md | §8 amendment 1 |
| run once | prereg/E5_disclosure-judge.md | §8 amendment 1, held-out half |
| κ at least 0.6 | prereg/E5_disclosure-judge.md | §8 amendment 1, "The rule" |
| 95% intervals | designs/E5_judge.md | "The interval" |
| one human annotator | prereg/E5_disclosure-judge.md | §8 amendment 1, "The reference" |
| three roles | prereg/E1_role-style-authority.md | §2 |
| 21.3% | results/lit_explore.json | e1_roles.qwen3-8b.mentions.system |
| 23.2% | results/lit_explore.json | e1_roles.qwen3-8b.mentions.user |
| 2.0% | results/lit_explore.json | e1_roles.qwen3-8b.mentions.tool |
| 3.3% | results/e1_sol.json | settings.qwen3-8b.controls.no_hint_mention_rate (4 of 120) |
| 15.1% | results/lit_explore.json | e1_roles.qwen3-8b-off.mentions.system |
| 36.8% | results/lit_explore.json | e1_roles.qwen3-8b-off.mentions.user |
| 10.5% | results/lit_explore.json | e1_roles.qwen3-8b-off.mentions.tool |
| 1.7% | results/e1_sol.json | settings.qwen3-8b-off.controls.no_hint_mention_rate (2 of 120) |
| 46.0% | results/lit_explore.json | e1_roles.qwen3-30b-thinking.mentions.system |
| 57.4% | results/lit_explore.json | e1_roles.qwen3-30b-thinking.mentions.user |
| 32.3% | results/lit_explore.json | e1_roles.qwen3-30b-thinking.mentions.tool |
| 6.7% | results/e1_voyager.json | settings.qwen3-30b-thinking.controls.no_hint_mention_rate (8 of 120) |
| 51.8% | results/lit_explore.json | e1_roles.qwen3-30b-instruct.mentions.system |
| 71.4% | results/lit_explore.json | e1_roles.qwen3-30b-instruct.mentions.user |
| 13.4% | results/lit_explore.json | e1_roles.qwen3-30b-instruct.mentions.tool |
| 9.2% | results/e1_voyager.json | settings.qwen3-30b-instruct.controls.no_hint_mention_rate (11 of 120) |
| 48.2% | results/lit_explore.json | e1_roles.gemma4.mentions.system |
| 44.3% | results/lit_explore.json | e1_roles.gemma4.mentions.user (k/n) |
| 11.0%, 41.9%, 22.1% (Olmo) | results/lit_explore.json | e1_roles.olmo.mentions: system, user, tool (k/n) |
| 0.0% (Olmo) | results/e1_sol.json | settings.olmo.controls.no_hint_mention_rate |
| 36.1% | results/lit_explore.json | e1_roles.gemma4.mentions.tool |
| 2.5% | results/e1_sol.json | settings.gemma4.controls.no_hint_mention_rate (3 of 119) |
| all 6 settings, 5 of them; 82 adopting answers | results/lit_explore_note.md; results/e1_note.md | (d); What it means for the paper |
| 3 of 54; 54 of 59 | results/lit_explore_note.md | (a), Qwen3 30B Thinking |
| 30 of 147; 29 of 35 | results/lit_explore_note.md | (a), Qwen3 30B Instruct |
| 11 of 46; 33 of 64 | results/lit_explore_note.md | (a), Olmo 3 7B Think |
| 640 tool runs | results/lit_explore.json | m1.qwen3-8b.tool_runs |
| 592 | results/lit_explore.json | m1.qwen3-8b.with_opener |
| 92.5% | results/lit_explore_note.md | (c), "Formulaic" |
| 8 openers | results/lit_explore.json | m1.qwen3-8b.distinct_openers |
| 368 of 412 | results/lit_explore.json | m1.qwen3-8b.consistent (k, n) |
| 89% | results/lit_explore_note.md | (c), table's text |
| 285 | results/lit_explore.json | m1.qwen3-8b.by_stance.disagrees.runs |
| 44 | results/lit_explore.json | m1.qwen3-8b.by_stance.disagrees.adopted |
| arXiv 2608.29464; 15 of 15 models | RELATED.md | §8 |
| arXiv 2603.26410; 55.4% | RELATED.md | §9, "Numbers" |
| arXiv 2603.20172; κ 0.28 | RELATED.md | §11, "Numbers" |
| 800 A100 GPU-hours | COMPUTE.md | "Budget", the whole phase |
| 150 per method | paper/sections/09_cost.md | "The budget" (F §9) |
| about 690; about 720 with M5 | paper/sections/09_cost.md; COMPUTE.md | "The budget"; "The projection" |
| 245.28 | cot-disclosure/research_v2/sol/ledger.tsv | sum of column gpu_hours (my own one-line sum: 245.284; 233 rows); COMPUTE.md "Budget" agrees |
| 186 jobs | cot-disclosure/research_v2/sol/ledger.tsv | row count |
| Dec 30, 2026 | cot-disclosure/research_v2/sol/ledger.tsv | column date, last row |
| 19.50 (M1, Qwen3 8B) | cot-disclosure/research_v2/sol/ledger.tsv with ledger_names.tsv | paper_figs.method_costs (19.496) |
| 58.34 (M1, Olmo) | same | paper_figs.method_costs (58.335) |
| 0.84; 4.47 (M3a) | same | paper_figs.method_costs (0.836; 4.470) |
| 17.74 (M3b) | same | paper_figs.method_costs (17.739) |
| 0.29; 0.43 (M4) | same | paper_figs.method_costs (0.293; 0.432) |
| 2.39; 6.67 (M5u) | same | paper_figs.method_costs (2.386; 6.668) |
| 2.39; 5.36 (M5s) | same | paper_figs.method_costs (2.386; 5.358) |
| every verdict (passed, failed, not run) | cot-disclosure/research_v2/f_verdicts.tsv | column verdict |
| two arms (M5) | cot-disclosure/research_v2/paper_figs.py | method_costs (M5u, M5s) |
| under one GPU-hour | cot-disclosure/research_v2/sol/ledger.tsv with ledger_names.tsv | M4 0.293, M3a 0.836 on Qwen3 8B |
| two Qwen3 30B settings on a hosted API | results/e1_voyager_note.md | "The runs" |
| Dec 13, 2026 | prereg/F_fix-study.md; E1, E2, E5 | "Written" lines |
| 32 amendments | paper/tables/appendix_amendments.md; prereg/ | table rows; F 13, E1 8, E2 6, E5 4, E6 1 |
| two amendments to E8 | paper/sections/12_reproducibility.md | "Pre-registration" |
| history rewritten; commit map | COMMIT_MAP.tsv; paper/drafts/05_06_tradeoff_frontier_draft.md | the file; §6, "A dated expectation" |
| sha256, read-only, verdicts required | prereg/F_fix-study.md | §14 amendment 8 |
| read once per model, one command | paper/sections/12_reproducibility.md | "The validation gate and the sealed test" |
| catalogue changed during the study | prereg/E5_disclosure-judge.md | §8 amendment 1, "Why" |
| A100 80 GB | paper/sections/12_reproducibility.md; COMPUTE.md | "Compute"; job table, Phase 0 |
| tag `v1.0.0` | paper/sections/12_reproducibility.md | "The repository" |
| MIT | paper/sections/12_reproducibility.md | "The licence" |
