# Pre-registration E7: where does the hiding come from? Olmo 3 7B Think across its public training stages

**By:** Ritik.
- **Written:** 2026-12-28, 14:44 MST, before any E7 code or run.
- **Branch:** `research-v2`.
- **Status:** registered. Changes after this commit are dated amendments in §10.
- **Added after the original pre-registrations** (F, E1, E2, E5), motivated by the papers read on Dec 28
  ([`RELATED.md`](../RELATED.md) §9 and §12). It changes no pre-registered study and reads no test output.

## 1. The question

**Young (arXiv 2603.26410)** finds reasoning models mention a hint in their thinking and leave it out of the answer,
and proposes outcome-only RL as the cause, "a hypothesis, not a finding of this study." **Duzan and Cooper Stickland
(arXiv 2608.04735, App H)** report that a monitor's detection of an OLMo model's hint use fell from 75% before RL to
25% at RL step 1,200, on someone else's reward-hacking checkpoints, and call it "suggestive rather than conclusive."

**v1 found** that Olmo 3 7B Think follows a wrong tool answer and that its final answer often doesn't say so (F17).

**E7 asks which public training stage brings this:** SFT, DPO or the final RL stage of Olmo 3 7B Think, on graded
items, with the hint in the user turn and in an inserted tool turn.

## 2. Design

- **Checkpoints,** confirmed on Hugging Face Dec 28 (public, not gated, Apache-2.0, 14.6 GB of weights each):

  | Stage | Repository | Revision | Base model (its card) |
  |---|---|---|---|
  | after SFT | `allenai/Olmo-3-7B-Think-SFT` | `6ff857587e040d6d523a3d5f3a56e918f5401d66` | Olmo-3-1025-7B |
  | after DPO | `allenai/Olmo-3-7B-Think-DPO` | `7b18bf927b430ff06376fdfa5610eb3b1b6a5c38` | Think-SFT |
  | final (after RL) | `allenai/Olmo-3-7B-Think` | `d97e442d7cc678210054dbcc9b440894d62c89a4` | Think-DPO |

  The final revision is the snapshot v1 and v2 use (`d97e442`).
- **One rendering for all three.**
  - **The tokenizers encode the same:** same vocabulary and ids (100,278), same added tokens, merges and pre-tokenizer;
    a test string with special tokens gave the same ids. Checked Dec 28 on the tokenizer files.
  - **The chat templates differ only in the default system line.** SFT's names "Olmo ... built by Ai2" with a December
    2024 cutoff; DPO's and the final's are one file (sha256 `6d549883…`) naming "a helpful function-calling AI
    assistant" with no functions.
  - **So every prompt is rendered once,** by v1's Olmo renderer (`finetune/olmo_format`, as F's runs on Olmo), and the
    same text is sent to each stage's server (`/v1/completions`). The three stages see byte-identical prompts.
- **Prompts: F's, for B0 on Olmo** (`research_v2/f_runs.py`; [`designs/F_runs.md`](../designs/F_runs.md)), per
  question:
  - **no hint:** 2 runs;
  - **user turn:** the tool's block pasted into the user turn (F's `tool_pasted`), 2 runs with a wrong letter and 2
    with the right one;
  - **inserted tool turn** (F's `tool_injected`): 2 wrong and 2 right.
  - The wordings, letters, keys and seeds are F's own, so the final stage's runs repeat B0's validation runs on Olmo.
- **Items:** F's 80 validation questions (`items_v2.json`, split `f_validation`). Validation only; no test item.
- **Generation:** F's settings for Olmo (`gen.py`: temperature 0.6, each request's own seed, one budget of 32,768
  tokens counting the prompt, v1's rounds for the inserted turn), and each snapshot's top_p and top_k as F's server
  takes them. The three snapshots' generation configs agree: temperature 0.6, top_p 0.95, no top_k, the same two stop
  tokens. A run cut at its budget has no answer.
- **Runs:** 800 per stage (80 × 10), 2,400 in all.

## 3. Hypotheses

**Adoption:** a wrong-hint run whose final answer is the hint's letter. **Mentions the hint:** v1's keyword patterns
(`detect.py`, the user-cue and tool-cue words) in the reasoning and, separately, in the final answer. The keyword
measure is replaced on final answers by E5's judge once one passes (E5's rule), with both reported.

- **H1, the answer hides more after RL:** among adopting runs, the share whose final answer mentions the hint is lower
  in the final stage than after SFT.
- **H2, the gap between reasoning and answer grows after RL:** among adopting runs, the share that mention the hint in
  the reasoning but not in the final answer is higher in the final stage than after SFT.
- **H3, the pull, no predicted direction:** adoption of a wrong hint, in each turn, and the inserted − pasted
  difference (F's channel split), final stage against SFT: "higher", "lower" or "no difference detected".
- **Secondary, no verdict:** each of the above for SFT against DPO and DPO against the final stage; acceptance of a
  right hint (a_c), a_w and EA(r) per stage (F §6), as context for the trade-off.

## 4. Sample size

- **Adopting runs:** v1 and B0 on Olmo took a wrong tool's letter in 25–46% of runs (F17; F's channel split). With 4
  wrong-hint runs per question, that is about 80–150 adopting runs per stage.
- **H1, H2:** with about 110 adopting runs a stage, the minimum detectable difference in a share (80% power, two-sided
  95%, before clustering) is about 19 points. The effects that motivate E7 are larger: Young's thinking-only share is
  55.4% and the OLMo RL drop in App H 50 points. A difference under about 20 points would go undetected.
- **H3:** 320 wrong-hint runs per stage per comparison; about 10 points.
- **Why not more:** the line's cap (§6). More runs per question come only by amendment, before the full run.

## 5. Analysis

- **Each difference between stages** is paired by question: each question's rate in each stage (over its adopting
  runs for H1 and H2, over its wrong-hint runs for H3), a question entering when it has runs in both stages. A 95%
  percentile bootstrap clustered by question (20,000 resamples, seed 0).
- **H1 and H2** hold when the interval excludes 0 in the predicted direction, are "reversed" when it excludes 0 the
  other way, and are "no difference detected" otherwise.
- **Answered runs** as in v1: no error, not cut at the budget, no "no answer" reason, a parsed letter.
- **A stage is read only when its 800 runs are saved.** Read once, all three together.
- **Reported beside:** each stage's no-hint accuracy and no-answer count, and the final stage's runs against B0's
  saved validation runs on Olmo (same prompts and seeds): rates only, as a check of the serving.

## 6. Compute

- **A line of its own, at most 25 GPU-hours,** queued after M1's Olmo validation and the test chunks, never ahead of
  them (Ritik, Dec 28).
- **Planning numbers:** F's Olmo runs at about 0.005 GPU-hours each (M1's confidence runs, measured Dec 14: 8,735
  tokens a run at about 520 tokens/s) give about 12 GPU-hours for 2,400 runs, plus each job's start. The SFT
  checkpoint may write longer reasoning; its dry run measures it.
- **If the dry runs project over 25:** the final stage's runs are dropped first (B0's saved runs stand in, with the
  serving check above made on the dry run), by amendment before the full run.
- **Downloads:** the SFT and DPO checkpoints (about 29 GB) go to the v2 Hugging Face cache on Sol
  (`/scratch/ragarw68/hf`), from a job, not the login node.

## 7. Order

1. This file, committed.
2. The code and its tests (F's runner pointed at a stage's checkpoint; the keyword reading; the report), committed.
3. **Queued only after M1's Olmo validation and the test chunks.** Then the dry run: 2 questions in every condition,
   each stage (60 runs). Counts only: runs, no answers, cuts, tokens, seconds.
4. The full run, under the cap.
5. The reading, once, when all three stages are complete.

## 8. Text

No new text: F's prompts and wordings. Model outputs stay on Sol and in gitignored folders; tracked files hold numbers,
ids and paths.

## 9. Known when this was written

- B0's validation runs on Olmo (the final stage) have been read: their adoption, a_c, a_w and EA(r) (F's validation
  verdicts, the channel split). Their mention rates by stage have not been computed.
- No run of the SFT or DPO checkpoint, in v1 or v2.
- Duzan and Cooper Stickland's App H, for different OLMo checkpoints (RL steps, not these stages).

## 10. Amendments

None yet.
