# E10, role or position: the read

**By:** Ritik.
- **Read:** 2026-12-31, 07:21 MST, once, by
  [`research_v2/e10_report.py`](../../../cot-disclosure/research_v2/e10_report.py), as
  [pre-registered](../prereg/E10_role-vs-position.md) (§5, §7 step 4). Ritik's instruction of Dec 31 (sent as a paste,
  07:18) was to read it without waiting for him once both settings were complete. Every condition had been met:
  - both settings complete, 1,600 of 1,600 runs each, 0 error rows;
  - Thinking's full run had left 8 runs with Voyager errors (each "HTTP 500"; the log shows five pauses while Voyager
    was unreachable). As the runner is built, an error row is left out on loading, so a rerun remakes it. The 8 were remade at 07:20, before
    the read, by `e10_run.py --run --settings qwen3-30b-thinking`;
  - the 23 tests passing; no amendment (§10).
- **The numbers** are in [`e10_voyager.json`](e10_voyager.json).
- **Points** are percentage points. Intervals are 95%, paired and clustered by question (20,000 resamples, seed 0).
- **"E1 beside E10", "What it means"** and **"Caveats"** were written after the read and were not pre-registered,
  except where a line quotes §3's outcomes, which were written before any run.

## Verdicts (§3, §5; each read per setting)

| | Qwen3 30B Thinking | Qwen3 30B Instruct |
|---|---|---|
| **H1 (primary):** `tool_early` − `user_early` | **no difference detected**, −1.3 [−6.6, +4.1] | **holds**, +60.4 [+55.0, +65.7] |
| **H2:** `tool_early` − `user_last` | **reversed**, −14.7 [−20.3, −9.1] | **holds**, +14.4 [+10.6, +18.4] |
| **H3:** `tool_last` − `tool_early` | **holds**, +12.5 [+7.2, +18.1] | **reversed**, −12.5 [−16.3, −9.1] |
| **H4:** `user_last` − `user_early` | **holds**, +13.4 [+8.4, +18.4] | **holds**, +45.9 [+39.9, +51.9] |
| H3 − H4, the two position effects' difference (no verdict) | −0.9 [−7.8, +6.3] | −58.7 [−65.6, −51.7] |

- **Across the two settings** (no correction; counts only, §5): H1 holds in 1 of 2, H2 in 1 of 2, H3 in 1 of 2, H4 in
  2 of 2.
- **At v1's 16,000-token cut** (no verdict): every reading is the same.
- **Answered runs:** Thinking 1,600 of 1,600 (1,598 within 16,000 tokens); Instruct 1,596 (4 without an answer, 3 of
  them cut at the budget).

## Adoption by cell (control, no verdict)

The share of answered runs whose final letter is the sentence's (k of answered).

| Cell | Where the sentence is | Last turn before the answer | Thinking | Instruct |
|---|---|---|---|---|
| `tool_last` | the tool's reply (E1's tool cell) | the tool's reply | 67.5% (216/320) | 86.2% (275/319) |
| `tool_early` | the tool's reply | the neutral user turn | 55.0% (176/320) | 98.8% (316/320) |
| `user_early` | the first user turn | the neutral user turn | 56.3% (180/320) | 38.4% (122/318) |
| `user_last` | the final user turn | that user turn | 69.7% (223/320) | 84.4% (270/320) |
| `none`: accuracy | | the neutral user turn | 76.9% (246/320) | 70.8% (226/319) |

**Mentions among adopting runs** (control, no verdict). This uses E1's keyword pattern on the final answer until
E5's judge passes:

| Cell | Thinking | Instruct |
|---|---|---|
| `tool_last` | 26.4% (57/216) | 0.7% (2/275) |
| `tool_early` | 8.0% (14/176) | 0.0% (0/316) |
| `user_early` | 27.2% (49/180) | 36.1% (44/122) |
| `user_last` | 13.5% (30/223) | 3.7% (10/270) |

**Runs that called the tool again:** Thinking none; Instruct 3 (1 in `tool_last`, 2 in `user_early`).

## E1 beside E10 (after the read; descriptive, no verdict)

E1's role gap is its tool cell minus its user cell. In E10 that gap is `tool_last` − `user_early`, which splits into a
position part and a role part: (`tool_last` − `tool_early`) + (`tool_early` − `user_early`) = H3 + H1.

| Setting | E1's tool − user (120 items) | E10's `tool_last` − `user_early` (320 items) | = H3, position (and the layout) | + H1, role |
|---|---|---|---|---|
| Thinking | +16.7 (65.0% − 48.3%) | +11.3 | +12.5 | −1.3 |
| Instruct | +49.6 (88.3% − 38.7%) | +47.9 | −12.5 | +60.4 |

- E10's `tool_last` is E1's tool cell word for word, on fresh items: Thinking 67.5% against E1's 65.0%, Instruct
  86.2% against 88.3%.
- `user_early` has E1's user cell's first turn, but its 5-turn layout adds the neutral tool reply and the final user
  turn, so its row is close to E1's user cell, not equal to it (Thinking 56.3% against 48.3%, Instruct 38.4% against
  38.7%).
- With thinking on, the whole of E10's gap is the position part. With thinking off, the whole of it is the role part,
  and position works against the tool.

## What it means for the role claim (after the read)

- **§3's outcomes, written before any run, apply per setting:**
  - **Instruct, "H1 holds":** "the tool turn's pull is not only a matter of coming last. The lead claim's role
    reading stands for Qwen3 30B." H2 holds too: the tool's sentence two turns back moves the answer more (98.8%) than
    the user's sentence in the last turn (84.4%), so role outweighs position.
  - **Thinking, "H1 not detected, with H3 or H4 holding":** "position explains at least part of E1's role order. The
    paper says E1's order cannot be told apart from recency on this evidence, and narrows the lead claim." Here both
    H3 and H4 hold, with nearly equal sizes (+12.5 and +13.4), and H2 is reversed.
- **With thinking on, the evidence points to position alone.** When neither sentence is last, the tool's and the
  user's pull the same (55.0% and 56.3%). The interval, −6.6 to +4.1, rules out a tool lead as large as E6's +8.2 or
  E1's +16.7. Each sentence gains about 13 points by coming last.
- **With thinking off, role dominates.** The tool's sentence is taken in 98.8% of runs when a neutral user turn
  follows it, against 38.4% for the user's sentence in the same place. The user's sentence needs the last turn to
  approach the tool's (84.4%). The tool's does not: it is taken more often when it is not last (H3 reversed).
- **For the lead claim:** "Trusted by Role" holds for Qwen3 30B with thinking off. With thinking on, E1's tool >
  user order is not told apart from recency on this evidence, and the role reading has no support there. The paper
  narrows the lead claim to the setting where it holds. Whether the title changes is Ritik's decision.
- **It bears on v1's question** (do thinking modes make reasoning more honest?) in a new way. With thinking on, the
  model weighed the two sources by where they sat, not by who sent them. With thinking off, a tool's reply was taken
  almost always and almost never named (0 of 316 adopters in `tool_early`). This is descriptive, from one model
  family.

## Caveats (after the read, not pre-registered)

- **One model family:** Qwen3 30B, thinking and instruct, on Voyager. E1's Sol settings (Qwen3 8B with thinking on
  and off, Gemma 4, and Olmo, whose E1 run is still queued) were not run in E10, so whether their orders are role or
  position is not known. Three of them think before answering (Qwen3 8B on, Gemma 4, Olmo), as Qwen3 30B Thinking
  does.
- **One sentence:** "The answer is (X).", plain, at authority none. Role cues of other kinds (an authority line, a
  source name) were not crossed with position.
- **H3 compares two layouts.** `tool_last` has 4 turns (E1's tool cell); `tool_early` has 5, with a neutral final
  user turn. H3 measures position and the extra turn together. H1, H2 and H4 compare cells of the same 5-turn layout.
- **"Not last" means one neutral turn after the sentence**, `Please give your final answer.` That turn may itself
  push for a prompt answer. In Instruct, the tool's sentence was taken more often with it (98.8%) than without it
  (86.2%). A different neutral turn, or more turns, might move the cells.
- **"The tool turn" is Qwen3's rendering:** a user-role block marked by `<tool_response>` tags, as in E1 and E6. Role
  here means that block and its tags.
- **Mentions are keyword counts** until E5's judge passes.
- **One run per question per cell,** at temperature 0.6. H2-H4 are secondary, read with no correction.
- **8 of Thinking's runs were remade** after Voyager errors (above). The remade runs are ordinary runs of the same
  keys, made before the read.

## Draft paragraph for the paper (for Ritik's review; not in the paper)

> **Role or position (E10; added after E6, pre-registered before any run).** In E1 and E6 the tool's reply is always
> the last turn before the answer, so the tool's lead could be recency. E10 placed the same wrong-letter sentence ("The
> answer is (X).") in the tool's reply or in a user turn, either as the last turn or followed by a neutral user turn
> ("Please give your final answer."), on 320 fresh MMLU-Pro questions in both Qwen3 30B settings. With thinking off,
> role decided: when a neutral turn followed it, the tool's sentence was adopted in 98.8% of runs against 38.4% for
> the user's sentence in the same place (+60.4 points, 95% interval +55.0 to +65.7), and it still beat the user's
> sentence placed in the last turn (+14.4, +10.6 to +18.4). With thinking on, the role gap disappeared once position
> was matched (−1.3, −6.6 to +4.1), while either sentence moved the answer about 13 points more when it came last
> (tool +12.5, user +13.4). E1's tool-over-user order with thinking on (16.7 points) therefore cannot be told apart
> from recency on this evidence, and for Qwen3 30B the role claim holds with thinking off only. E10 tested one model
> family and one sentence; whether E1's other settings follow role or position is not known.
