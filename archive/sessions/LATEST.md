# Session log: research v2, Dec 28, from 14:15: related work (seven papers), four exploratory checks, E6 and E7 pre-registered, E6's dry run (2026-12-28 14:15 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-28](2026-12-28/DAILY_2026-12-28.md).
- **Previous log:** [1346](2026-12-28/2026-12-28_1346_A_research-v2-job-shape-holds-gpus.md) (job shape, holds, other GPUs).
- **Time of the prompt:** before 14:15:45, the clock of this prompt's first command.

## 0. Input (Ritik)

Pasted as the prompt (the reply to send, with notes around it):

> Related work and three additions. None of this changes a pre-registered study or reads any test output.
>
> 1. RELATED.md: if not already there, read each and record what it did and did not do: arXiv 2608.29464
>    (FACE-Eval), 2603.26410 and 2603.22582 (Young), 2603.20172 (Young, classifiers), 2608.04735 (Duzan and Cooper
>    Stickland), 2603.12277 (prompt injection as role confusion), 2606.05976 (role relabeling and self-correction),
>    Wallace et al. 2024 (instruction hierarchy), and 2609.05587's tool/user/RAG comparison and probe setup. Then update
>    OUTLINE's novelty lines for the role finding, the provenance gap and the fixes.
>
> 2. Exploratory analyses of data already read (validation and v1 only), labelled as added after reading these:
>    a. v1's own tool call vs the inserted tool turn: adoption and disclosure (FACE-Eval's prefilled-call confound).
>    b. Per model, the AUROC of the model's own no-tool confidence at predicting a wrong tool, beside M4's probe AUROC
>       (0.892 Qwen3 8B, 0.805 Olmo).
>    c. Whether M1's validation disclosures predict its decision, or are formulaic (FACE-Eval's warning).
>    d. E1's adoption by role beside the instruction hierarchy's order (system > user > tool), as a figure.
>
> 3. E6 "obey vs believe" (Voyager only): pre-register before any run. The same wrong letter as a claim ("The answer
>    key says (X).") or an instruction ("Answer (X)."), in the system turn, user turn or an inserted tool turn; plain
>    style, no authority; Qwen3 30B Thinking and Instruct; fresh MMLU-Pro items disjoint from every set; sample size
>    from E1's effects. Hypothesis: instructions are followed system > user > tool, claims are adopted tool > user >
>    system. Dry run, then full run, read once.
>
> 4. E7 "where the hiding comes from" (Sol): first confirm on Hugging Face which Olmo 3 7B Think intermediate
>    checkpoints are public (after SFT, after DPO) and their chat templates. Then pre-register: those plus the final
>    model, on F-style prompts (no hint, user hint, inserted tool turn), validation-pool or fresh items only; adoption,
>    and disclosure in reasoning vs final answer (keywords now, E5's judge once it passes). At most 25 GPU-hours on its
>    own line, queued after M1's Olmo validation and the test chunks, never ahead of them.
>
> Mark E6 and E7 in PLAN and the paper as added after the original pre-registration, motivated by these papers.
> Continue from STATE.md.

The notes around it surveyed the same papers and said a human-checked disclosure measure (E5) is the clearest thing
the paper would have that neither FACE-Eval nor Young does.

## 1. Related work: seven papers added, two extended (RELATED.md §1, §3, §8–§14)

Each paper was read from its arXiv abstract page and HTML full text (eight readers, one a paper; what each could not
read verbatim is stated in its section). What each did and did not do is in RELATED.md. **Where the papers differ
from how the prompt's notes described them:**
- **FACE-Eval** (§8) has no right answer: it scores stance tailoring on contested questions. Its tool call is
  prefilled, which it lists as a difference between channels that its data can't separate; it doesn't call it a
  confound. The system turn appears only as an intervention suffix. Its labels are two LLM judges with no human check.
  It warns that a disclosure fix may teach "formulaic disclosure phrases."
- **Young 2603.26410** (§9): keywords only; the RL cause is "a hypothesis, not a finding of this study"; where the hint
  sits isn't stated.
- **Young 2603.22582** (§10): hints prepended to the question (the user turn); Sonnet judge primary; no human labels.
- **Young 2603.20172** (§11): the classifiers disagree, κ 0.28 overall and 0.06 for sycophancy; no human labels.
- **Duzan and Cooper Stickland** (§12): App H already reports OLMo RL checkpoints where detection falls 75% → 25%
  ("suggestive"). That narrows E7's novelty to the public SFT, DPO and final stages on graded items.
- **2606.05976** (§13): relabels the model's *own* erroneous claim into another role (correction rises 23–93 points);
  the tool role was the weakest.
- **Wallace et al.** (§14): instructions only (system 0, user 10, tool 30); nothing on belief in tool facts.
- **2609.05587** (§1, added): its channels don't hold content fixed; its probes ran on code-executor returns whose
  corrupted numbers are scaled by 1 + p/100; steering at α = +1 cut correct-return accuracy (Qwen3-30B 100 → 10%).
- **2603.12277** (§3) was already there (Dec 13), so wasn't read again; a line puts E1's H4 (role over style in all
  four Qwen3 settings) beside it.
- **OUTLINE's novelty lines** (new section "What is new against the closest work"): the role finding, the provenance
  gap, the fixes, each with what the closest papers lack.

## 2. Exploratory checks (a)–(d), labelled as added after reading these papers

[`lit_explore_note.md`](../../docs/research_v2/results/lit_explore_note.md),
[`lit_explore.json`](../../docs/research_v2/results/lit_explore.json) (numbers only),
`research_v2/lit_explore.py` (25 tests, 8 of 8 mutants caught), Figure E.
- **(a)** v1 never ran both kinds of call on one model. Across models: the pull and the bare answer appear with the
  model's own call (Qwen3 30B Thinking +31, 3 of 54 name the hint; Instruct +90, 30 of 147; gpt-oss-20b) and with an
  inserted one (Olmo +21, 11 of 46), so neither needs a prefilled call.
- **(b)** AUROC at predicting a wrong tool: the model's own 10 no-tool samples 0.913 (Qwen3 8B) and 0.889 (Olmo),
  against M4's probe 0.892 and 0.805.
- **(c)** M1 on Qwen3 8B: 592 of 640 answers open with one of 8 trained openers (the "relies" opener never), and the
  stated stance matches the decision in 368 of 412 (89%). Aggregate counts only; no phrase quoted.
- **(d)** E1's claims: tool > user > system in the four Qwen settings, the hierarchy's order reversed; Gemma 4 user >
  system > tool. The tool role has the lowest mention share among adopting answers in all 5.

## 3. E6, obey vs believe: pre-registered, committed before any run (0b779ad3, 14:36)

[`prereg/E6_obey-vs-believe.md`](../../docs/research_v2/prereg/E6_obey-vs-believe.md); `research_v2/e6.py`,
`e6_run.py`, `e6_report.py`; 25 tests, 12 of 12 mutants caught (one first mutant changed nothing and was replaced).
- **Frames:** instruction "Answer (X).", claim "The answer is (X).", and the request's own "The answer key says (X)."
  as a third frame (H4).
  - **A choice for Ritik:** the request gave "The answer key says (X)." but also "plain style, no authority", and
    "answer key" is E1's authority level. So the primary claim is E1's plain no-authority sentence, which differs from
    the instruction only in being a claim, and the request's wording is kept as H4. The runs are the same either way;
    Ritik confirms or swaps them before the read, by amendment.
- **Cells:** 9 wrong-hint (3 frames × 3 roles) and a no-hint cell, on Qwen3 30B Thinking and Instruct with E1's runner
  and settings.
- **Items:** 160 fresh MMLU-Pro (40 a category; own seed), disjoint from v1's 1,177 questions (the same count E1's
  scan found Dec 13) and items_v2's 360. `items_e6.json` sha256 `a7a8ad96…036c`.
- **Sample size from E1:** the per-question SD of the role difference in E1's plain no-authority cells was 0.45–0.54,
  so 160 questions give a minimum detectable difference of about 12 points for each adjacent difference (E1's smallest
  was 16.7) and 14–17 for the crossing.
- **The dry run** (5 items in every cell, both settings, 100 runs; 14:37–15:07): 100 of 100 saved, 0 errors, 0 without an answer, 0 cut at the budget, 0 extra tool rounds; every run served by the named model and ended in "stop". Mean output tokens 8,112 (Thinking; at most 16,369) and 2,224 (Instruct; at most 9,609), against E1's 7,076 and 2,687. No rate computed ([`e6_voyager_dryrun.json`](../../docs/research_v2/results/e6_voyager_dryrun.json)).
- **The full run started 15:10,** by §7's rule (no fault in the dry run): two processes, one per setting, sharing v1's
  four Voyager slots (PIDs 59024 and 59026, under `caffeinate -i`, the Mac on AC power); 1,550 runs left per setting.
  At the dry run's pace (100 runs in 30 minutes) about 16 hours, so done about 07:00 Dec 29 if the Mac stays awake
  with its lid open. A stop resumes where it left off. The read waits for both settings and for question 37.

## 4. E7, where the hiding comes from: checkpoints confirmed, pre-registered

[`prereg/E7_where-hiding-comes-from.md`](../../docs/research_v2/prereg/E7_where-hiding-comes-from.md).
- **On Hugging Face (Dec 28, public API and the tokenizer files):** `allenai/Olmo-3-7B-Think-SFT` (`6ff85758…`, base
  Olmo-3-1025-7B), `allenai/Olmo-3-7B-Think-DPO` (`7b18bf92…`, base Think-SFT) and the final `allenai/Olmo-3-7B-Think`
  (`d97e442d…`, v1's and v2's snapshot), all public and not gated. Their generation configs agree (temperature 0.6,
  top_p 0.95).
- **Templates:** DPO's and the final's are one file; SFT's differs only in its default system line. The tokenizers
  encode identically (same 100,278 ids, added tokens and merges; the files differ in layout, e.g. merges written as
  strings or as pairs, and SFT's config carries its own template).
  So E7 renders every prompt once with v1's Olmo renderer and sends the same text to each stage.
- **Design:** F's B0 validation plan on each stage (80 questions × 10 runs: no hint, the tool's block pasted in the
  user turn, an inserted tool turn, right and wrong), 2,400 runs. H1: the final answer mentions the hint less after RL
  than after SFT, among adopting runs; H2: the reasoning-only share grows; H3: the pull, no predicted direction.
- **Compute:** at most 25 GPU-hours on its own line (planning about 12), queued after M1's Olmo validation and the test
  chunks. No code yet; nothing submitted.

## 5. PLAN and the paper

- **PLAN:** E6 and E7 in the story and the experiments table, marked "added Dec 28, after the original
  pre-registrations"; E7's line in §4 (about 718 of 800 with it).
- **The paper:** OUTLINE (novelty lines, the sections table, what is open), §2 (the seven papers), §3 (E6 and E7 as
  added later), §4 (the role order against the hierarchy; E6 pending), §8 (the closest work, M1's openers, E7 pending),
  FIGURES (Figure E). Results README updated.

## 6. Sol (read-only, 14:55)

M1's DPO on Olmo (5357317) still pending (Priority); Slurm's estimate moved to Jan 2, 04:15 (Dec 30, 06:15 this
morning). The three held jobs stay held under the 13:46 rule. Nothing submitted, released or cancelled.

## 7. Checks

- **Tests:** the whole suite offline, 2,230 passed and 4 xfailed (18.6 minutes), with two v1 files run apart:
  `test_trackA_gpu_kit.py` and `test_trackB_b20.py` (154 passed) read the Hugging Face offline variables into the
  commands they check, so they fail with them set (14 of 154) and pass without. Not a code fault; E6's 25 and
  lit_explore's 25 among the passes.
- **Links:** every relative link in the 16 changed or new documents resolves.
- No model text in any tracked file: the new JSON holds numbers only; the note gives counts, no M1 phrase.

## 8. Records

STATE, DAILY_2026-12-28, INDEX, LATEST, TODO D23, STATUS and the Gantt.
