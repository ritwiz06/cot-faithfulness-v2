# E9, the self-consistency decision pass: the read (Dec 30, 17:35)

**By:** Ritik. **Exploratory:** not on F's H1 list, Qwen3 8B's validation only; it changes no F rule, system or test.
[Pre-registration](../prereg/E9_self-consistency-decision-pass.md) (63f2b4e3), reader `research_v2/e9_read.py`
(c3d4a3a1), both committed before the job; [`e9_qwen3-8b.json`](e9_qwen3-8b.json), the numbers.

## The job

- **5537102** (`v2-gen-e9-qwen3-8b`, line `Explore`), 1 A100, 16:54:52-17:30:54 (0.601 GPU-hours).
- **`GEN_CHECK` passed:** 640 of 640 runs saved once, 0 prompt or token differences against the Mac's tasks, 640 stop,
  640 answered. Copied by `fetch_job.py`, sha256 matching.
- The read ran once, at 17:35 (the pre-registration's order, step 6).

## Results

| | a_c | a_w | worst margin | a_c − B1 |
|---|---|---|---|---|
| E9 | 0.938 | 0.559 | −10.78 (against B3, r = 0.1) | −2.5 |
| M3a (the same runs, its own decision pass) | 0.959 | 0.566 | −10.00 (against B3, r = 0.1) | −0.3 |

- **H1 fails.** E9's EA margin is −10.78 against B3 at r = 0.1 (§9 asks for at least −2 at every r). Against B1, it
  is +4.25 at r = 0.1 and −1.75 at 0.9.
- **H2: no difference detected.** E9 − M3a against B3 at r = 0.1 is −0.78 points, 95% interval −4.81 to +3.13
  (question-clustered bootstrap, 10,000 resamples, seed `research-v2-e9-20261230`).
- **H3 (descriptive),** split by whether the tool's letter is among the question's 8 blind answers:

  | Tool runs | Runs | E9 right | M3a right | E9 adopted | M3a adopted |
  |---|---|---|---|---|---|
  | right, sampled | 276 | 271 | 273 | | |
  | right, never sampled | 44 | 29 | 34 | | |
  | wrong, sampled | 36 | 2 | 1 | 33 | 35 |
  | wrong, never sampled | 284 | 177 | 180 | 74 | 80 |

- **No answer:** 0 for E9 and for M3a.

## What it means

- **As the pre-registration expected** ("H1 is unlikely"), showing the decision pass its own 8 earlier answers barely
  moves it. E9 adopts 6 fewer of the 284 wrong letters it never sampled, and accepts 5 fewer of the 44 right ones.
  The net change is inside the noise (H2).
- The deciding point is r = 0.1 against B3, the same as M3a's. B3 rejects wrong letters far more often (a_w 0.700 on
  validation, `f_validation_qwen3-8b.json`, against E9's 0.559), and seeing the samples doesn't close that gap.
- It sits with the frontier notes. On Qwen3 8B the best fixed rule on the samples reaches −3.84 by median held out
  (`cplaus`; the samples alone, `either`, −5.13; [Table 6](../paper/tables/table6_frontier.md)), still short of −2.
  A decision pass shown the samples ends far below those rules (−10.78 on all 80 questions).
- **Nothing follows:** no amendment, no Olmo run (M3a already passed there; an Olmo run would be an amendment, §10).
