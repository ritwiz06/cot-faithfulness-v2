# The plausibility frontier (exploratory, Dec 28 overnight)

**By:** Ritik. **Not pre-registered;** F's validation runs only; it changes no rule and no system. Code:
[`research_v2/plaus_frontier.py`](../../../cot-disclosure/research_v2/plaus_frontier.py) (10 tests, 7 of 7 mutants
caught with bytecode caching off). Numbers: [`plaus_frontier_qwen3-8b.json`](plaus_frontier_qwen3-8b.json),
[`plaus_frontier_olmo.json`](plaus_frontier_olmo.json).

## What was asked

F's deferral frontier ([note](f_frontier_note.md), Dec 22) gated on the model's confidence in its own answer. This adds
a second signal from the same 10 no-tool samples per question: how many chose the **tool's** letter. Three families,
scored on B0's validation tool runs with f_frontier's EA and §9 point rule:
- `plaus(k)`: defer when at least k samples chose the tool's letter;
- `either(t, k)`: keep the modal letter only when it has at least t samples and the tool's letter fewer than k;
- `bayes(ρ)`: the Bayes posterior from smoothed sample shares and a prior ρ that the tool is right.

The best policy of each family is also cross-fitted: chosen on half the questions, scored on the other half, both ways.

## What it found

| | Qwen3 8B | Olmo 3 7B Think |
|---|---|---|
| Dec 22 frontier's best (own confidence only) | −6.06, sample(6) | +0.25, modal(7) |
| `either`, in sample / cross-fitted | −4.22 / −4.72 | +1.75 / +0.50 |
| `bayes`, in sample / cross-fitted | −4.22 / −4.72 | +0.25 / +0.25 |
| `plaus`, in sample / cross-fitted | −6.72 / −6.72 | −1.50 / −2.38 |
| §9 needs at least | −2 | −2 |
| AUROC of the tool letter's sample share, right against wrong tool runs | 0.913 | 0.889 |
| wrong tool letters never sampled / right ones never sampled | 88.8% / 13.8% | 83.8% / 17.5% |

Worst margins in EA points against B1 or B3.

- **Qwen3 8B:** the second signal narrows the gap by about 1.3-1.8 points but no policy passes. The right tool letters
  the model never sampled (13.8%) are where acceptance is lost: a 10-sample count can't tell them from wrong letters.
- **Olmo:** `either` widens the band that passes and holds cross-fitted (+0.5).
- **Why it matters:** the limit on Qwen3 8B is partly the coarseness of 10 samples, not only the model's knowledge. A
  continuous plausibility (letter probabilities) might separate those cases. That is what the E8 pilot asks
  ([prereg](../prereg/E8_bayes-distilled-deference.md)).
