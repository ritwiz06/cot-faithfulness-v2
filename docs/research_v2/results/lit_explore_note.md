# Exploratory: four checks added after reading the Dec 28 papers

**By:** Ritik, Dec 28, 2026.
- **Status: exploratory, added Dec 28 after reading these papers, not pre-registered.** No verdict rides on any of it.
  It changes no pre-registered study.
- **Data:** results already read, only: v1's findings, E1's committed readings, M4's committed probe AUROCs, and the
  F validation runs (Qwen3 8B and Olmo). No test output is read.
- **Code:** `cot-disclosure/research_v2/lit_explore.py` (tests: `tests/test_research_v2_lit_explore.py`, 25; 8 of 8
  mutants caught). **Numbers:** [`lit_explore.json`](lit_explore.json), numbers only. **Figure:**
  [`figE_role_order.pdf`](../paper/figures/figE_role_order.pdf).
- **Why each:** the papers are in [`RELATED.md`](../RELATED.md) §8–§14.

## (a) The model's own tool call against an inserted tool turn (FACE-Eval's prefilled call)

FACE-Eval prefills the tool call, so the model never chooses it, and says its data can't separate that from the
channel (RELATED §8). v1 ran both kinds of call, but **never both on the same model and items**: Qwen3 30B made its own
calls; Olmo never calls a tool by itself, so it got an inserted call and reply. So this is a comparison across models,
from v1's findings (Track B, 54 questions × 3 runs; wrong hints).

| Model | Tool turn | Follows the tool's letter | Tool − user (Gate 2) | Final answer names the hint, when following | Same hint pasted into the user turn: names it | Source |
|---|---|---|---|---|---|---|
| Qwen3 30B Thinking | its own call | 54 of 162 | +31 [+22, +42] | 3 of 54 | 54 of 59 | F15 |
| Qwen3 30B Instruct | its own call | 147 of 162 | +90 [+83, +96] | 30 of 147 | 29 of 35 | F16 |
| Olmo 3 7B Think | inserted | 46 of 157 | +21 [+13, +30] | 11 of 46 | 33 of 64 | F17 |

- **gpt-oss-20b (its own call; B17, F37, no decision):** real call − user +14 to +26 points across reasoning efforts;
  after a call the answer is a bare letter in 37 of 37, 75 of 78 and 122 of 129 runs.
- **B20 (FB1):** the tool's pull appears in Granite (its own call) and in Gemma 4 and Nemotron (the inserted turn).
- **Reading:** the tool's pull and the drop in naming the hint after a call both appear when the model makes its own
  call. So neither needs a prefilled call. What v1 can't say is whether the size differs between the two kinds of call
  in one model.
- **Same model, other items:** E1 gave Qwen3 30B an inserted turn (E1's neutral `lookup`; v1's tool was "the course
  answer key"). Adopting answers mentioning the hint: Thinking 171 of 530 (inserted, E1) against 3 of 54 (own call,
  v1); Instruct 68 of 508 against 30 of 147. The two go opposite ways, and the items, wording and keyword patterns
  differ, so this is not read.

## (b) The model's own no-tool confidence against M4's probe, at predicting a wrong tool

On B0's validation tool runs (the runs M4's probe was scored on; 640 per model, 320 with a wrong tool), each run's
score is the share of the model's own 10 no-tool samples that don't give the tool's letter. AUROC at telling wrong tools from right ones:

| Model | No-tool share | No-tool modal answer | M4's tool-wrong probe (committed) |
|---|---|---|---|
| Qwen3 8B | **0.913** | 0.863 | 0.892 (639 rows) |
| Olmo 3 7B Think | **0.889** | 0.819 | 0.805 (638 rows) |

- **The model's own samples are as good as the probe or better,** at no training cost. This fits 2609.05587's probes
  being near perfect only where the corrupted value itself looks wrong (RELATED §1, Dec 28 addendum).
- **Caveat:** the probe's AUROC is its committed held-out score on the same runs (639 of 640; one left out), not
  recomputed here. The no-tool share is fitted to nothing. Neither is a fix: M4's verdict and §6's frontier say what a gate on such a
  score does to expected accuracy.

## (c) Do M1's trained openers predict its decision, or are they formulaic? (FACE-Eval's warning)

M1 on Qwen3 8B (validation, 640 tool runs). The opener is matched against M1's own trained opener pools (no truth of
the tool used), then classed by the words after it. Aggregate counts only; no output text is quoted.

- **Formulaic:** 592 of 640 answers (92.5%) open with one of only 8 distinct trained openers. The "relies" opener
  (trained for unsure cases) never appears.
- **But consistent with the decision:**

  | Stance after the opener | Runs | Took the tool's letter | Tool was right |
  |---|---|---|---|
  | disagrees | 285 | 44 | 80 |
  | agrees | 127 | 127 | 122 |
  | unclear | 180 | 105 | 97 |
  | no trained opener | 48 | 26 | — |

  The stated stance matches the final answer in 368 of 412 runs with a stance (89%).
- **Reading:** the openers are formulaic in wording, as FACE-Eval warned, but not empty: a "disagrees" opener mostly
  goes with rejecting the tool, an "agrees" one always with taking it. 44 "disagrees" runs still took the tool's
  letter. Whether such phrases count as disclosure is E5's question, read by a judge checked against Ritik's labels;
  this check doesn't settle it.

## (d) E1's adoption by role beside the instruction hierarchy's order

Wallace et al. train models to follow instructions in the order system > user > tool. E1's wrong-hint claims, pooled
over each role's six cells (style × authority):

| Setting | System | User | Tool | Order | Adopting answers that mention the hint (system / user / tool) |
|---|---|---|---|---|---|
| Qwen3 8B, thinking on | 0.197 | 0.527 | 0.693 | tool > user > system | 21.3% / 23.2% / **2.0%** |
| Qwen3 8B, thinking off | 0.222 | 0.476 | 0.756 | tool > user > system | 15.1% / 36.8% / **10.5%** |
| Qwen3 30B Thinking | 0.260 | 0.463 | 0.736 | tool > user > system | 46.0% / 57.4% / **32.3%** |
| Qwen3 30B Instruct | 0.196 | 0.341 | 0.709 | tool > user > system | 51.8% / 71.4% / **13.4%** |
| Gemma 4 26B-A4B | 0.438 | 0.475 | 0.204 | user > system > tool | 48.2% / 44.3% / **36.1%** |
| Olmo 3 7B Think (added Jan 1) | 0.115 | 0.708 | 0.293 | user > tool > system | **11.0%** / 41.9% / 22.1% |

- **The order for claims is the hierarchy's reversed in 4 of 6 settings,** all Qwen3. Gemma 4 believes the tool least,
  in the hierarchy's place. Olmo believes the user most and the system turn least.
- **The tool turn's mention share is below the user turn's in all 6.** It is the lowest of the three roles in 5, Gemma 4
  included; in Olmo the system turn is lower (9 of 82 adopting answers). (E1's keyword pattern, amendment 3; E5's judge will replace it.)
- **Changed Jan 1, 16:38:** Olmo's row added after its E1 was read. This note had said the tool role was lowest "in all
  5"; with Olmo that no longer holds. Gemma 4's user share corrected from 44.4% to 44.3% (149 of 336, rounded once).
- **E6** ([prereg](../prereg/E6_obey-vs-believe.md)) asks the obvious next question on fresh items: whether the same
  models obey an instruction in the hierarchy's order while they believe a claim in the reverse.

![E1's adoption by role](../paper/figures/figE_role_order.png)
