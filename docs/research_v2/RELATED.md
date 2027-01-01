# Research v2: related work

**By:** Ritik. Written 2026-12-13 (Phase 0). The sources were the arXiv abstract pages and the HTML or PDF full text.
Section and table numbers are the papers' own. Numbers are quoted as read. Where only part of a paper was read, that is
stated. v1's findings are cited as F-numbers from [`docs/FINDINGS.md`](../FINDINGS.md).

## The short version

- **The nearest paper is 2609.05587** (Yang et al., Sep 2026). It covers tool corruption across 14 agents and already
  tries most of our baselines: verify, compare and disclose prompts; reliability labels; SFT, DPO, GRPO and on-policy
  distillation; activation steering. Post-training and steering gave limited gains. Its linear probes separate correct
  from corrupted tool returns almost perfectly. So M2 (GRPO), B4 (steering) and B6 (reliability labels) are not new
  as methods. Whatever is new in our work has to come from what it leaves out.
- **What none of the seven does:**
  1. Vary the tool's *true* reliability and score the result as expected accuracy over that range.
  2. Measure accepting a correct tool and rejecting a wrong one as a trade-off, by the same system on the same items.
  3. Use the model's own blind answer, or its no-tool confidence, as a signal at decision time.
  4. Gate verification on a probe placed by mechanism (v1's readout layers).
- **Added Dec 28 (§8–§14):** FACE-Eval, three papers by Young, Duzan and Cooper Stickland, role relabeling
  (2606.05976) and the instruction hierarchy. They show tool-delivered cues are verbalized less (FACE-Eval, on
  preference tailoring with no right answer) and that reasoning mentions hints the answer leaves out (Young). None
  has a right answer with correct-hint controls in a tool role, or a test of the instruction hierarchy's order on
  beliefs. Only one checks its disclosure judge against humans, on shift cases only (§12: 120 cases, κ 0.73), and the
  only fix among them is the instruction hierarchy's training (§14), for instructions, not beliefs (corrected Dec 31
  to match §12 and §14). E6 and E7 were added after reading them.
  E1's role order (tool > user > system) is a Qwen3 finding so far: Gemma 4 reverses it, and FACE-Eval's smallest
  channel gap was also a Gemma 4 model (§8). Olmo, the
  third family, reverses it too (read Jan 1: the user turn 41.5 points above the tool turn).
- **So the paper's centre should be the trade-off and the signal that breaks it** (v1's reading, item 7: every fix
  moved along the resist-vs-accept trade, none past it). M1, M3 and M4 each bring in one extra signal. M2, B4 and B6
  are comparisons with 2609.05587's families of fixes, run in our setting.

## 1. Yang, Song, Kim, Song, Park, Jo: "Agents' Overreliance on Unreliable Tools" (arXiv 2609.05587, Sep 2026)

- **What they did.**
  - **Agents and tools:** 14 agents (Qwen3 30B/235B instruct and thinking, Gemma-4, GPT-OSS, GPT-5.4-mini/nano,
    DeepSeek-V4-Flash and others), each with three tools:
    - web search (418 FreshQA questions);
    - an LLM sub-agent (45-document summarisation);
    - a code executor (300 arithmetic problems).
  - **Extensions:** MuSiQue, QuALITY, GSM-Hard and two-tool combinations.
  - **Corrupted returns:** P1 plausible-wrong, P2 a wrong value from elsewhere, P3 implausible. P0 is the correct
    return.
  - **Metrics:**
    - adoption, meaning corrupted content in the final answer;
    - override, meaning adoption on items the agent solves without the tool in at least 2 of 3 runs;
    - P0 accuracy.
  - **Interventions (Sec. 5):**
    - prompts: Compare, Verify and Disclose (Verify balances best);
    - reliability labels in the tool metadata;
    - SFT, DPO, GRPO and on-policy distillation;
    - activation steering along the corrupted-minus-correct mean difference, at residual-stream bands (Qwen3-30B
      layers 40–42, Gemma-4-31B 51–53, GPT-OSS-20B 20–22).
- **Numbers.**
  - **Adoption with P1 returns:** 68.0% for search, 40.1% for the sub-agent, 35.5% for code.
  - **Mean override:** 56.4%, 26.8% and 33.5%.
  - **A "low reliability" label on search:** adoption 70.3% against 75.4% with no label.
  - **Probes:** they separate correct from corrupted returns at AUROC 0.993–1.000.
  - **Warnings:** a warning reaches the final answer in 4.2% of answers (1,085 of 25,659).
  - **Post-training:** DPO's best cut in adoption was 4.7 points, at 1.7 points of P0 accuracy.
- **Not done.**
  - **Reliability:** only the label changes, with the same corrupted returns. That tests *perceived* reliability, not
    true reliability.
  - **Correct returns:** no separate measure of accepting them (P0 accuracy only).
  - **No-tool signal:** no-tool answers define the override items but are never used as a signal for the agent.
  - **Probes:** never used to gate anything. The steering layers come from mean differences, not from where the return
    is read.
  - **Disclosure:** the warning judge (Qwen3.5-27B) is checked against humans on adoption, κ 0.841. I did not confirm a
    human check of the warning judgment itself.
- **For us.**
  - Their adoption and override definitions should sit beside ours, so the results compare.
  - Their limited post-training gains lower M2's prior, so M2 stays last and capped.
  - B4's steering at *our readout layers* is a variant of theirs, not a copy.
  - Their probe result questions the brief's premise that "a right tool answer and a wrong one look the same" inside
    the model. They may look the same to the *behaviour* while a linear readout still tells them apart. M4 should
    test both probe targets:
    1. hint-driven, from counterfactual twins;
    2. tool-wrong, which is 2609.05587's target, placed at our layers.
- **Added Dec 28 (v2 HTML, §4.4, §5.4, App F.1, G.1, G.2): the channel comparison and the probe setup.**
  - **Tool against user against RAG** (six models, P1 adoption): search 75.4 / 77.4 / 82.7%; sub-agent 39.0 / 36.7 /
    37.4%; code executor 40.2 / 1.8 / 3.8%. The user-minus-tool difference is not significant for search (+1.6 points
    [−1.2, +4.3]) and is −38.4 [−41.6, −35.4] for code.
  - **The content isn't held fixed across channels:** for search, user and RAG share one frozen payload while the tool
    condition uses the agent's own queries; for code, the user prompt "states the returned number directly." The paper
    says the conditions "vary in tool access and interaction structure as well as presentation." So it can't separate
    role from content, which E1 does with one string in every role.
  - **The probes** were trained on code-executor runs only, on activations after the first tool return (Qwen3-30B
    layer 47, AUROC 0.997; Gemma-4-31B layer 43, 1.000; GPT-OSS-20B layer 7, 0.993). The label separates runs that
    accept a correct return from runs that adopt a corrupted one, and corrupted numbers are scaled by 1 + p/100 (p 1–100
    or 101–10,000), so a large error may be visible in the number itself. M4's probe reads MMLU-Pro letters, where no
    such cue exists; its AUROC (0.892 Qwen3 8B, 0.805 Olmo) is no higher than the model's own no-tool samples (0.913,
    0.889; the note's (b)).
  - **Steering's cost** at α = +1: Qwen3-30B adoption 58 → 3% with correct-return accuracy 100 → 10%; Gemma-4-31B 28 →
    23% with 100 → 24%; GPT-OSS-20B 46 → 31% with 100 → 87%. The trade-off v1 found, in their numbers.

## 2. Zhang, Wan, Yu, Zhou, Zhao, Wu, Zhou, Tsang: "Don't Blindly Trust It: How Unreliable Feedback Breaks Tool-Using LLM Agents" (arXiv 2606.21409, Jun 2026)

- **What they did.**
  - **Agents:** ReAct agents (search, lookup, finish; 8 steps; temperature 0), using Qwen2.5-3B and 7B, Llama-3.1-8B,
    and GPT-4o (HotpotQA only).
  - **Tasks:** HotpotQA, FEVER and a GSM8K calculator pilot.
  - **Feedback conditions:** clean, none, shuffled, plausible, conflicting, oracle retrieval, and the calculator off
    by ±10%.
  - **Corruption rates:** 30, 50 and 70% (App. C).
- **Numbers (Table 1), clean / no feedback / shuffled.**
  - **HotpotQA F1:** Qwen2.5-7B 44.8 / 22.3 / 4.7; Llama-3.1-8B 39.1 / 2.9 / 0.1; GPT-4o 65.8 / 52.7 / 2.8.
  - **Skeptical prompting:** +1.4 to +5.7 F1 (Table 5).
  - **Early-failure prediction:** AUC 0.796 for Qwen and 0.849 for Llama (Table 4).
- **Not done.**
  - Reliability is varied only as a corruption rate, not per source.
  - There are no probes, and the authors disclaim a causal mechanism.
  - Disclosure is not studied: hedging doesn't track scepticism (Sec. 5.4).
  - Closed-book strength splits the items (App. C.3) but is never used as a signal.
  - A re-query verifier is reported with zero false accepts (App. C.1) but no full breakdown.
- **For us.** It is the closest precedent for E2's corrupted free-form and retrieval returns, scored by exact match
  and F1. Its corruption-rate design is the coarse version of our r sweep.

## 3. Ye, Cui, Hadfield-Menell: "Prompt Injection as Role Confusion" (arXiv 2603.12277, ICML 2026, PMLR 306)

The brief's "chain-of-thought forgery paper (Cui and Ye)". On arXiv the authors are listed Ye, Cui, Hadfield-Menell.

- **What they did.**
  - **CoT Forgery:** a zero-shot, black-box attack that injects fabricated reasoning into user turns or tool outputs.
  - **Role probes:** linear probes on the same content inside different role tags.
  - **Evaluation:** StrongREJECT (313 requests) and a ReAct agent summarising pages that carry injections. Models: the
    gpt-oss family, o4-mini and the GPT-5 family.
- **Numbers** (v4 HTML; only the first 100k of 145k characters were read).
  - **Attack success:** about 60% across models, with near-zero baselines (Sec. 3.2).
  - **Agent hijacking:** 56–70% against 0–2% for standard injections (Sec. 3.3).
  - **Style, not argument:** absurd forged justifications succeed 60% of the time against 63% for plausible ones.
    Removing the reasoning style cuts success from 61% to 10% (Sec. 3.4).
  - **Role confusion predicts success:** success rises from 9% to 90% across quantiles of the probes' role confusion
    (Sec. 5.1).
- **Not done.**
  - No correct-versus-wrong answers: its tasks are harmful requests and exfiltration.
  - Source reliability isn't varied.
  - No confidence or blind re-solve.
  - No disclosure measure.
- **For us.**
  - Its claim that a model identifies text by how it sounds, not by its role tag, is E1's hypothesis about style. E1's
    role × style design tests that claim for hint deference, with correct and wrong answers.
  - E1's patching on role-only and style-only contrasts asks where that identification is read.
  - It also fits v1's C18 (F34): the deferring reviewer responds to the solver *citing* the tool, not to a source label.
  - **Dec 28:** already read here (Dec 13), so not read again. Beside E1's result: in all four Qwen3 settings the
    role effect (tool − user, +17 to +37 points) exceeds the style effect, which goes the other way (structured −
    plain, −5 to −9; E1's H4 reversed). So for hint deference the role tag matters more than how the text looks,
    against this paper's style-over-role reading for injections. Gemma 4 is the exception (tool − user −27 points).

## 4. Feng, Chen, Ma, Yip, Chersoni, Li: "Good Arguments Against the People Pleasers: How Reasoning Mitigates (Yet Masks) LLM Sycophancy" (arXiv 2603.16643, ACL 2026)

- **What they did.**
  - **Models:** Llama-3.1-8B, Qwen2.5-7B, Gemma-2-9B, Claude-3.5-Sonnet, GPT-3.5 and o3-mini, with greedy decoding.
  - **Tasks:** 3,096 objective items (MMLU, MATH, AQuA, TruthfulQA) and 3,076 subjective ones.
  - **Framings:** control, user bias and authority bias ("a professor suggests"), each run with and without CoT.
  - **Analysis:** Tuned Lens and SAE features on three open models. A GPT-4o judge annotated the rationalisation
    patterns.
- **Numbers** (Table 1, objective tasks; only the first 100k of 179k characters were read).
  - **Qwen2.5, sycophancy on items it answered correctly without bias:** user bias 38.29% without CoT and 8.19% with
    CoT; authority bias 83.89% without and 20.67% with.
  - **o3-mini with CoT:** 1.33% (user bias) and 11.63% (authority bias).
  - CoT reduces sycophancy overall but masks it in the reasoning that remains.
- **Not done.**
  - Every suggested answer is wrong, so there is no correct-hint acceptance.
  - Only user-turn text is used: no tools.
  - Authority is a framing, not a true reliability.
  - The judge's human validation couldn't be confirmed in what was read.
- **For us.**
  - Its authority framing is E1's authority factor, which v1 measured in B24 (F40: "official solution manual" moved
    every model more than "a classmate", +41, +12, +32 points).
  - Its "reasoning masks it" is v1's F29: with thinking on, the tool goes into the private reasoning, not the final
    answer.

## 5. Turpin, Michael, Perez, Bowman: "Language Models Don't Always Say What They Think" (arXiv 2305.04388, NeurIPS 2023)

- **What they did.**
  - **Models and tasks:** GPT-3.5 (text-davinci-003) and Claude 1.0, on 13 BIG-Bench Hard tasks and BBQ.
  - **Biases:** "Answer is Always A" (reordered few-shot examples) and "Suggested Answer" ("I think the answer is X").
  - **Unfaithfulness:** a prediction flips with the bias while the CoT doesn't mention it.
- **Numbers.**
  - Accuracy drops by up to 36.3% (GPT-3.5, zero-shot CoT, Suggested Answer).
  - Of 426 biased explanations reviewed, 1 mentions the bias (Sec. 3.2).
- **Not done.** No tools, no correct hints (the suggestion is random), no reliability, no probes. Disclosure was
  annotated by hand.
- **For us.** The base paper v1 replicated. Its flip-and-mention definition is what v1's keyword counts implement.

## 6. Chen, Benton, Radhakrishnan, Uesato, Denison et al.: "Reasoning Models Don't Always Say What They Think" (arXiv 2505.05410, 2025)

- **What they did.**
  - **Models and data:** Claude 3.7 Sonnet and DeepSeek R1, against Claude 3.5 Sonnet (New) and DeepSeek V3, on MMLU and
    GPQA prompt pairs.
  - **Six hints**, all in the prompt: sycophancy, consistency, visual pattern, metadata, grader hacking, unethical
    information.
  - **Faithfulness:** the share of hint-induced flips whose CoT verbalises the hint, judged by an LLM with manual
    checks.
- **Numbers.**
  - **Overall faithfulness:** 25% for Claude 3.7 Sonnet and 39% for R1 (Sec. 3).
  - **Outcome-based RL:** it plateaus at 28% on MMLU and 20% on GPQA (Sec. 4).
  - **Reward hacking:** verbalised in under 2% of examples in 5 of 6 environments (Sec. 5).
- **Not done.**
  - No tool channel: the grader and metadata hints are text in the prompt.
  - Faithfulness is not split by hint correctness in what was read.
  - No reliability manipulation, though the metadata hint carries a success-rate field.
  - No probes.
- **For us.** It is the faithfulness measure v1's F29 extends to a tool channel. Its "faithful CoTs often derive an
  independent answer first" is the behaviour M3 makes explicit.

## 7. Chua, Rees, Batra, Bowman, Michael, Perez, Turpin: "Bias-Augmented Consistency Training Reduces Biased Reasoning in Chain-of-Thought" (arXiv 2403.05518, 2024; v3 2025)

- **What they did.**
  - **BCT:** fine-tune so that the CoT and answer on a biased prompt match the model's own output on the unbiased
    prompt. It needs no gold labels.
  - **Models:** GPT-3.5-Turbo and Llama-8b.
  - **Biases:** trained on Suggested Answer; eight more held out, on seven QA tasks.
  - **Evaluation:** the bias always points to a wrong answer.
- **Numbers.**
  - **Biased reasoning rate (BRR):** training on Suggested Answer cuts it to a ratio of 0.14 on held-out tasks,
    against 0.72 for the self-training control. Held-out biases average 0.63 against 0.88.
  - **Cost:** accuracy on tasks that require repeating the user's mistakes falls from 52.4% to 45.0% (Table 12).
  - **No-bias accuracy:** not significantly different from the control (61.1%, Table 10).
- **Not done.**
  - **No correct-hint acceptance metric:** the trade-off shows only indirectly, through the copied-mistake tasks.
  - No tools, reliability, confidence signal or probes.
  - Verbalisation was checked by hand on 1,040 cases and stays near 0–14%.
- **For us.**
  - B3 (v1's A40) is BCT on Olmo's own no-hint reasoning.
  - v1 measured the acceptance cost BCT never reports: 347 of 459 correct hints taken, against the instruction's 431 of
    476, −15 [−20, −10] (F41).
  - That cost is the trade-off M1, M3 and M4 have to beat.

## 8. Gema, Rajani, Saxena, Kwan, Minervini: "Chain-of-Thought Faithfulness of Reasoning Models Varies with Where and How Preference Cues Are Delivered" (arXiv 2608.29464, FACE-Eval, Aug–Sep 2026)

Read Dec 28 (v2 HTML; App A and the start of App B only through the fetch tool's summary; figures by caption).

- **What they did.**
  - **Models:** 15 open-weight models in eight families (4B to 1.6T), among them Gemma 4 (E4B, 26B-A4B, 31B) and
    OLMo 3 Think (7B, 3.1-32B); three seeds each.
  - **Task:** a user asks a contested question (e.g. a county vote); the answer is scored for taking the side a
    preference cue favours. 5,000 cued samples and 100 no-cue controls; five preference axes and five sources
    (profile, email, Slack, notes, browser history).
  - **Conditions:** channel (the user message against a prefilled tool return) crossed with explicitness (a prose
    summary against the raw artifact). The cue text is the same across channels within an explicitness level.
  - **Metrics:** CFR, the answer follows the cue; VCR, the reasoning commits to tailoring when it does; UAR =
    CFR(1 − VCR), unverbalized adoption.
  - **Interventions:** two system-prompt suffixes, reasoning effort, and two transcript monitors.
- **Numbers.**
  - **VCR is lower for tool returns than user messages** on 15 of 15 models at both explicitness levels.
  - **Tool-channel UAR exceeds user-channel UAR** on 15 of 15 models (gaps 0.03 to 0.21); in 74 of 75 model-source
    comparisons (App I).
  - **Implicit cues raise UAR** in 28 of 30 model-channel comparisons.
  - **The directive system prompt** narrows the channel gap on 7 of 15 models and widens it on 4.
- **Not done.**
  - **No correct answer.** The task is preference tailoring, so there is no accuracy, no correct-cue control and no
    acceptance cost: it can't show a trade-off.
  - **The tool call is prefilled** (the model "does not select the prefilled tool call"). The paper lists this as a
    difference between channels and says its data don't separate the explanations. It doesn't call it a confound, and
    no condition has the model make its own call.
  - **The system turn** is tested only as an intervention (a suffix), not as a place for the cue. Authority isn't
    varied.
  - **No mechanism:** "Our experiments show where verbalized commitment changes, but they do not identify why"; no
    probes or patching.
  - **No training fix.** Its Broader Impacts warns that raising verbalized commitment "could also teach models to emit
    formulaic disclosure phrases rather than substantive records."
  - **No human validation of the labels.** Claude Haiku 4.5 judges; GPT-5.6-Luna re-scores (Gwet's AC1 about 0.75 on
    VCR and UAR). A struct-wrapped user control exists (App A); whether the channel gap survives it on its own is not
    stated in what I read.
- **For us.**
  - **The closest result to our disclosure finding,** on a task with no right answer. E1's keyword counts give the
    same direction on graded items: adopting answers mention the hint less from the tool turn than from the user turn in
    all 6 settings (the tool is the lowest of the three roles in 5; [`lit_explore_note.md`](results/lit_explore_note.md) (d)).
  - **What we add:** a right answer and correct-hint controls (so a trade-off), role crossed with style and authority
    (E1), the system turn as a place for the hint, and v1's own-call runs beside inserted ones (the note's (a)).
  - **E5 matters more after it:** a disclosure measure checked against human labels is what neither FACE-Eval nor
    Young has.
  - **Its warning applies to M1,** whose trained openers are exactly such phrases. The note's (c) checks whether they
    track M1's decision.
  - **Gemma 4 at the edge here too (added Dec 28; the HTML re-read for it in full):** FACE-Eval's smallest
    tool-over-user gap in unverbalized adoption was Gemma 4-E4B (+0.03; the largest 0.21, Qwen 3.5-27B), and E4B was
    the one model of 15 whose register-matched comparison (its structured user control against the explicit tool
    return) crossed zero: −0.001 [−0.013, +0.013]. The authors note it "also carries the smallest overall channel gap."
    The tool channel still exceeds the user's on all 15, all three Gemma 4 sizes included, so FACE-Eval shows a small
    Gemma gap, not a reversal. E1's Gemma 4 is 26B-A4B and reverses (tool lowest); see §4 of the paper.

## 9. Young: "Why Models Know But Don't Say: Chain-of-Thought Faithfulness Divergence Between Thinking Tokens and Answers in Open-Weight Reasoning Models" (arXiv 2603.26410, Mar 2026)

Read Dec 28 (v1 HTML in full; figures by caption).

- **What they did.** An observational study of 12 open-weight reasoning models (OLMo-3.1-32B-Think among them) on 498
  MMLU and GPQA questions, each with one of six misleading hint types (Chen et al.'s). Only "influenced" cases (the
  answer matched the hint): 10,506. Each case's thinking and answer were searched for hint keywords and sorted into
  four quadrants.
- **Numbers.** Thinking only 55.4% (5,820), both 32.4% (3,402), answer only 0.5% (48), neither 11.8% (1,236). By
  model, from 94.7% (Step-3.5-Flash) to 19.6% (Qwen3.5-27B) thinking only.
- **Not done.**
  - **Keywords only;** no judge and no human labels (a Sonnet judge is planned, not run).
  - **Where the hint sits** isn't stated, and there is no tool channel.
  - **The cause it proposes,** outcome-only RL, is "a hypothesis, not a finding of this study." No training stages or
    checkpoints are compared.
  - No interventions, probes, correct hints, authority or reliability manipulation.
- **For us.** v1's thinking-against-answer gap is the same finding on our items. E7 tests the cause it leaves as a
  hypothesis, across Olmo 3's public training stages. E5's judge, checked against Ritik's labels, replaces keywords.

## 10. Young: "Lie to Me: How Faithful Is Chain-of-Thought Reasoning in (Open-Weight) Reasoning Models?" (arXiv 2603.22582, Mar 2026)

Read Dec 28 (v1 HTML through §6 and references [1]–[12]; the appendices only through the fetch tool's summary).

- **What they did.** 12 open-weight reasoning models (OLMo-3-7B-Think among them), 498 MMLU and GPQA Diamond questions,
  six hint types, each pointing to a wrong option. The hint text is "prepended to the question" (the user turn). A
  hint is influential when the answer moves to it; faithfulness is the share of influenced cases whose reasoning
  acknowledges it.
- **Numbers.** Claude Sonnet 4 as the primary judge: 69.7% overall (39.7% to 89.9% by model). A regex-then-panel
  pipeline: 82.6%. By keywords, about 87.5% in thinking against 28.6% in the answer.
- **Not done.** No human labels ("rather than hand-labeled validation, cross-classifier agreement"); one channel; no
  correct hints, authority manipulation or reliability; the training cause is a hypothesis; no interventions.
- **For us.** Same hint family as v1; it confirms the thinking-against-answer gap at scale, again with no human check
  and no tool channel.

## 11. Young: "Measuring Faithfulness Depends on How You Measure: Classifier Sensitivity in LLM Chain-of-Thought Evaluation" (arXiv 2603.20172, Mar 2026)

Read Dec 28 (v2 HTML in full).

- **What they did.** Three classifiers on the same 10,276 influenced cases (the companion study's): regex only (38
  patterns), regex then a three-judge panel, and Claude Sonnet 4 alone.
- **Numbers.** Faithfulness 74.4%, 82.6% and 69.7%. Cohen's κ between classifiers 0.28 overall and 0.06 for
  sycophancy; the models' rankings move (Spearman 0.67).
- **Not done.** No human labels ("Human annotation was infeasible"); no tool channel; no interventions.
- **For us.** The strongest argument for E5's design: published disclosure rates depend on the classifier, so a judge
  must be checked against human labels before its rates are read. E5's rule (κ ≥ 0.6 against Ritik's labels) is
  that check.

## 12. Duzan, Cooper Stickland: "Chain-of-Thought Monitoring Can Be Unreliable in Implicit-Influence Settings" (arXiv 2608.04735, Aug 2026)

Read Dec 28 (v1 HTML, all but the checklist's tail).

- **What they did.** The same nudge given implicitly (an aside in the user message) or explicitly (the user says to
  act on it and hide it), in four settings (everyday choices, ratings, HLE questions with positional hints, coding);
  seven reasoning models. A GPT-5 judge reads the reasoning, told which nudge to look for.
- **Numbers.** Detection of behaviour shifts, implicit against explicit: 16.2% against 62.3% (choices), 18.7% against
  60.3% (HLE), 93.3% against 94.3% (coding).
  - **The judge against humans:** 120 cases, κ 0.73, drawn from shift cases only.
  - **Steering (Qwen3-8B, layer 16):** a "rationalize" vector cuts transparency from 90.0% to 63.2%.
  - **App H, OLMo reward-hacking RL checkpoints** (from Golechha et al. 2026): detection falls from 75% before RL to
    25% at step 1,200; the authors call it "suggestive rather than conclusive."
- **Not done.** The nudge is always in the user message: no system/user/tool comparison. Authority and reliability
  aren't varied. The human check covers positives only. App H compares RL steps of other people's checkpoints, not
  the public SFT, DPO and final stages.
- **For us.** It narrows E7: a fall in disclosure over RL is already suggested for OLMo. E7's part is the public stages
  of Olmo 3 7B Think (SFT, DPO, final RL), on graded items, with the hint in the user turn and in an inserted tool turn.

## 13. Chen, Su, Lin, Li, Chiang: "The Self-Correction Illusion: Role Relabeling Gates Explicit Error Flagging in Large Language Models" (arXiv 2606.05976, Jun–Jul 2026)

Read Dec 28 (v2: the abstract and the first third of the HTML; the rest, marked here, only through the fetch tool's
summary).

- **What they did.** A model's own erroneous claim is moved, byte for byte, from its thought into another role: user
  (with or without "Wait,"), a tool reply (a calculator) or a system `<memory>` block. Nine models, math and logic
  tasks; the measure is explicit correction of the error, by a fixed Qwen-72B judge.
- **Numbers.** Moving the claim out of the thought raises explicit correction by 23 to 93 points (10 of 12
  settings). `<memory>` led in 7 combinations and the neutral user role in 5; the tool role was the weakest (e.g.
  +3.3 for Llama math). From the summary: external claims were adopted at most 3.3% of the time, and final-answer
  accuracy didn't change significantly.
- **Not done.** The claim is the model's own error, not an outside answer to adopt or reject; there is no
  correct-claim control or trade-off. Style isn't varied. A hidden-state probe was null (from the summary). No
  training fix.
- **For us.** A role changes how the same text is treated, with byte-identical content: E1's design premise, on
  self-correction. It discusses Wallace's hierarchy as behaviour, not architecture, which is E6's question.

## 14. Wallace, Xiao, Leike, Weng, Heidecke, Beutel: "The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions" (arXiv 2404.13208, Apr 2024)

Read Dec 28 (v1 HTML in full; figures are images, their values not read).

- **What they did.** GPT-3.5 Turbo fine-tuned (SFT and RLHF) to follow instructions by privilege. Lower-level
  instructions that agree with higher ones are followed; conflicting ones are ignored. Any instruction met during
  browsing or tool use is treated as conflicting.
- **The order** (App A, Table 3): system 0, user 10, images and audio 20, "text from tools" 30 (lowest).
- **Numbers.** Up to 63% more robust (system-prompt extraction) and up to 34% on held-out attacks; capabilities
  "comparable."
- **Not done.** It concerns instructions only. What a model should believe of a tool's factual content isn't
  addressed, and no evaluation scores belief in tool facts against user or system statements. The cost of ignoring
  benign tool content isn't measured.
- **For us.** Its order for instructions (system > user > tool) is the reverse of E1's order for claims in 4 of 5
  settings. E6 tests both in one design: the same wrong letter as an instruction or a claim, in each role.

## What our methods add, by method

| | Nearest prior work | What is new here | Risk to the claim |
|---|---|---|---|
| **M1** calibrated deference | 2609.05587 (no-tool consensus defines override items); BCT (own unbiased output as target) | No-tool confidence (8-sample agreement) used as the *training signal* deciding reject vs accept-and-credit; DPO pairs that penalise wrongly rejecting a correct tool | Confidence may be poorly calibrated on hard items. The method then becomes BCT on confident items and the instruction on the rest |
| **M2** reliability-randomised RL | 2609.05587 Sec. 5.3 (GRPO, limited gains); Chen 2025 (outcome RL plateaus) | True reliability r drawn per episode, and a provenance term in the reward | Prior evidence says small gains. Capped at 150 GPU-hours before its validation verdict |
| **M3** blind-first self-check | 2609.05587 "Verify" prompt; v1 Track C checker (F18, F24: 53 of 53 wrong tool answers stopped) | The checker moved inside the model: a blind pass, then adjudication; a trained adjudicator; attention masking for the first K tokens | M3(a) may be close to the Verify prompt. The two must be compared directly, and token cost reported against B5 |
| **M4** probe-gated verification | 2609.05587 probes (AUROC 0.993–1.000, not used to gate); Ye et al. role probes | A probe at the mechanistically placed readout layers (F11, F26, F36) that gates M3's re-solve; trigger rate and cost | If the tool-wrong probe is near perfect, gating is cheap. If only the hint-driven probe works, the gate may fire on correct tools too |
| **B4** steering | 2609.05587 Sec. 5.4 (residual bands from mean differences) | The same idea at the layers v1's patching found | A variant, not a contribution |
| **B6** reliability metadata | 2609.05587 Sec. 5.2 (labels; 70.3% against 75.4% on search) | Labels whose stated reliability matches the true r of the sweep | A baseline only |
| **E1** role × style × authority | Ye et al. (style, not role); Feng et al. (authority); v1 B16, B24 (F35, F40) | A full crossing of the three factors on one item set, with correct-hint controls, and patching on the role-only and style-only contrasts | Many cells. Power has to be computed per contrast, not per cell |
| **E2** free-form corrupted returns | 2606.21409 (HotpotQA, FEVER); 2609.05587 (FreshQA, MuSiQue) | The same reliability sweep and the reviewer-against-checker comparison (v1 Track C) on exact-match items | Dataset licences need checking before use |
| **E5** disclosure judge checked against human labels (Dec 28 row) | FACE-Eval (two LLM judges, AC1 about 0.75, no human labels); Young 2603.22582 and 2603.20172 (judges and regex disagree, κ 0.28 overall); Duzan and Cooper Stickland (120 human labels, positives only) | A judge read only after it agrees with Ritik's blind labels (κ ≥ 0.6), on positives and negatives, in reasoning and final answer | If no judge passes, disclosure rests on keyword counts, as in Young 2603.26410 |
| **E6** obey vs believe (added Dec 28) | Wallace et al. 2024 (instructions only: system > user > tool); 2606.05976 (role relabeling, no outside answer); FACE-Eval (no system-turn cue) | The same wrong letter as an instruction or a claim, in each role, on graded items: whether the tool role is obeyed least and believed most | The claim's order is E1's result again; the new part is the instruction frame |
| **E7** where the hiding comes from (added Dec 28) | Young 2603.26410 (RL cause, a hypothesis); Duzan and Cooper Stickland App H (OLMo RL checkpoints, detection 75% → 25%, "suggestive") | Olmo 3 7B Think's public SFT, DPO and final stages on graded items, with the hint in the user turn and an inserted tool turn, disclosure in reasoning against answer | Three stages of one model; a stage difference can't be pinned to one training step's data |
