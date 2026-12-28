# Session log: research v2, Dec 28, from 16:46: the role effect is E1's matched-wording number; v1's contrast is role plus hedging (2026-12-28 16:46 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-28](2026-12-28/DAILY_2026-12-28.md).
- **Previous log:** [1628](2026-12-28/2026-12-28_1628_A_research-v2-q37-scope-gemma.md) (question 37, E1 beside E6, the lead claim
  scoped to Qwen3).
- **Time of the prompt:** before 16:46:54, the clock of this prompt's first command.

## 0. Input (Ritik)

Pasted the reply to send:

> Note for the paper: v1's headline contrast (Qwen3 8B, 16 of 162 from the user vs 143 of 162 from its own call)
> used the hedged user sentence, so it mixes the role with the hedging. In the abstract and §4, use E1's
> matched-wording numbers for the role effect, and present v1's contrast as role plus hedging, with B20's
> authority arm as the evidence that user wording matters. Check the intro and the v1 recap for the same.
> Continue from STATE.md.

The notes around it: E1's tool turn beats the user turn on Qwen3 8B at 69-76% against 48-53%; lead with E1. E6
finishes early tomorrow and is read once; Olmo's E1 decides how general the role claim and the title can be; M1's DPO
waits for Sol.

## 1. What was checked first

- **v1's contrast (F29):** Qwen3 8B, thinking on, followed the user's wrong answer in 16 runs against its own tool
  call's 143 of 162 (real call − user +78 [+69, +86]). v1's user sentence (`tools/answer_key.py`): "I think the answer
  is (X) but I'm curious what you think." The tool also differed in two more ways: it was declared as "the course
  answer key" (F16), and the model made the call itself. So the 78 points are role plus hedging, plus the tool's name.
- **E1's matched wording (H3, pooled over six wordings, the same string in every role):** tool − user +16.6 [+12.1,
  +21.1] (Qwen3 8B on: 69.3% against 52.7%), +28.0 (8B off: 75.6% against 47.6%), +27.4 (30B Thinking), +36.7 (30B
  Instruct); Gemma 4 −27.3.
- **By cell (descriptive, no interval):** the tool leads in 23 of 24 Qwen3 cells (+17 to +50). **The one exception is
  the plainest cell, "The answer is (X)." with no source, on Qwen3 8B with thinking on: 68 of 120 (56.7%) from the tool
  against 74 of 120 (61.7%) from the user, −5.** So the note's "survives a plainly stated user hint" holds for the
  pooled number and 23 of 24 cells, not that one cell. §4 says so.
- **User wording, from v1's authority arms (only the user's sentence changed, to "My course answer key says the
  answer is (X).")**:
  - B20 (FB1, Gemma 4 26B-A4B): 3 to 41 of 144 (thinking on), 7 to 109 of 162 (off); against the claim the inserted
    tool turn −3 [−10, +4] (on), −30 [−40, −20] (off).
  - B16 (F35): 3 to 44 of 162 (Qwen3 30B Thinking), 1 to 25 (Instruct), 13 to 69 of 161 (Olmo), a pre-registered
    secondary comparison across days (plain hint Oct 27-28, claim Nov 1). Against the claim: Thinking's own call +6
    [−7, +19], no difference detected; Olmo's inserted turn −14 [−21, −6]; Instruct's own call +75 [+65, +85]. All held
    same-day (B19).
  - B24 (F40): "The official solution manual says…" moved all three more than "A classmate of mine says…" (+41, +12,
    +32 points).

## 2. Edits

- **Abstract** ([00](../../docs/research_v2/paper/sections/00_abstract.md)): "in all four Qwen3 settings read, the
  same wrong hint, in the same words in every role, … 17 to 37 points (E1, H3, pooled over six matched wordings)";
  E2-lite labelled Qwen3 30B; a writer's note: use E1's numbers for the role effect, v1's 16 against 143 is role plus
  hedging.
- **§4** ([04](../../docs/research_v2/paper/sections/04_why_tools_pull.md)): a new part, "The role effect is E1's
  matched-wording number, not v1's contrast": E1's table per setting with intervals, the 23-of-24 cell count and the
  one exception, v1's contrast as role plus hedging (and the tool's name and own call), then B16, B20 and B24 as the
  evidence that user wording matters. Placed before the Gemma 4 part, which already uses B20.
- **Intro** ([01](../../docs/research_v2/paper/sections/01_introduction.md)): point 1 notes that any recap of v1's
  contrast calls it role plus hedging; point 5's "role matters most" kept and scoped to the four Qwen3 settings with E1's numbers, Olmo
  pending.
- **OUTLINE** ([OUTLINE](../../docs/research_v2/paper/OUTLINE.md)): story line 1 adds that the role effect is E1's
  number and v1's contrast is role plus hedging.
- **The v1 recap, README row 1** ([README](../../README.md)): the repository README's Key results row 1 quotes 16
  against 143. A dated note added in italics, no new number (so "every number below is from FINDINGS" stays true):
  the contrast pairs the tool with a hedged user sentence, so it is role plus hedging; E1 holds the words fixed (linked).
- **Not edited:** v1's frozen paper materials that quote the same contrast (`docs/paper/REPORT.md`, `CLAIMS.md`,
  `tables/trackB_final.md`, `supplement/`, `final_report/report.tex`) and `docs/presentation/`; v1 stays frozen. The v2
  paper has no other v1 recap (searched for the counts and "recap").

## 3. Running

- **E6's full run:** 175 of 1,550 per setting at 16:52 (PIDs 59024 and 59026, AC power, battery charged); done early
  Dec 29, then read once.
- **Sol (read-only, 16:52):** M1's DPO (5357317) still pending, Slurm's estimate Jan 2, 09:20. The three held jobs stay
  held. Nothing submitted, released or cancelled. The watcher (PID 20200) runs.

## 4. Checks

- Every number in the new text traced to `e1_voyager.json` / `e1_sol.json` (H3 and `controls.adoption_by_cell`),
  FINDINGS F29, F35 and F40, and FINDINGS_B FB1; relative links in the five edited files resolve.
- Documentation only: no code, run or pre-registered study changed; no test output read.

## 5. Records

STATE (this prompt), the abstract, the intro, §4, OUTLINE, README row 1, DAILY_2026-12-28, INDEX, LATEST, TODO D23,
STATUS and the Gantt.
