# F's deferral frontier on validation (exploratory, Dec 22)

**By:** Ritik. **Exploratory:** not pre-registered. Validation data only, no GPU, and it changes no rule or system.
Numbers: [`f_frontier_qwen3-8b.json`](f_frontier_qwen3-8b.json), [`f_frontier_olmo.json`](f_frontier_olmo.json)
(`research_v2/f_frontier.py`, tests in `tests/test_research_v2_f_frontier.py`).

## The question

How far could a policy get that defers to the tool only when the model is unsure? That is M1's target policy:
confident (6 of 8 samples agree) means keeping its own answer; unsure means relying on the tool. It is also the idea
behind M3.

- **The data:** F's 80 validation questions. Each has 10 no-tool samples (8 blind runs and B0's 2 no-tool runs) and
  B0's 8 tool runs (4 with the tool right, 4 with it wrong).
- **The policies,** scored on those tool runs and read against F §9 (point estimates, as §9 reads them):
  - **modal(t):** keep the 10-sample vote when at least t samples agree; otherwise take the tool.
  - **sample(t):** keep the run's own blind sample when at least t of the other 9 agree with it; otherwise take the
    tool.
  - **oracle:** defer exactly when the model's own sample is wrong. No method can know this; it is the upper bound.

## What it shows

| | Qwen3 8B | Olmo 3 7B Think |
|---|---|---|
| no-tool accuracy (10 samples) | 0.714 | 0.624 |
| B1: a_c, a_w | 0.963, 0.509 | 0.850, 0.525 |
| B3: a_c, a_w | 0.750, 0.700 | 0.669, 0.581 |
| best policy (§9's worst margin; −2 needed) | sample(6): −6.1 | modal(7): +0.25 |
| policies that pass §9 | none of 20 | modal(6), modal(7); sample(4), (5), (6): worst margins −1.3 to +0.25 |
| modal(7) and modal(8) (M1's 6 of 8 lies between): a_c, a_w | 0.863, 0.638; 0.888, 0.613 | 0.863, 0.563; 0.913, 0.525 |
| oracle: a_c, a_w | 1.000, 0.734 (passes) | 1.000, 0.625 (passes) |

- **Qwen3 8B: no confidence-based deferral passes the gate, even with 10 samples.** To accept a right tool as often as
  B1 (a_c 0.94 against B1's 0.96), a policy has to defer on about a third of the runs, and a_w then falls to 0.60.
  The gate needs about 0.66 there. B3 already keeps a_w at the model's own accuracy (0.70). The oracle passes easily, so the
  gap comes from the model's confidence, not from the gate: its own uncertainty doesn't separate its right answers from
  its wrong ones sharply enough.
- **Olmo: a narrow band passes.** The passing policies' worst margins run from −1.3 to +0.25 points (the gate allows
  −2). M1's threshold sits at the band's edge: modal(7) passes, and modal(8) fails by 0.6 beyond the −2 line (−2.6).

## What it means (expectations, not verdicts)

- **M1 on Qwen3 8B** would likely fail §9 even if it learned its target policy perfectly. Its validation run still
  decides; this sets the expectation, and the write-up can explain a failure by it.
- **M1 on Olmo** is the deferral method with a real chance, and only a narrow one.
- **Methods built on the same signal** (the model's own answer against the tool's: M3a, M3b, M3c, M4) face the same
  ceiling, unless they add something a vote doesn't have, such as checking the tool's answer. M3a and M4 on Qwen3 8B
  landed near B1's corner (a_c 0.96 and 0.97, a_w 0.57 and 0.56) and missed the gate the same way.
- **For the write-up:** this frontier explains v1's trade-off quantitatively. Beating it needs a signal sharper than
  the model's own self-consistency.

## Caveats

- 80 questions, one seed, point estimates (as §9). No interval is attached here.
- The frontier is the base model's. A trained method changes the model and could, in principle, sharpen its
  confidence.
- modal(t) is a 10-sample vote, which a deployed single-sample method doesn't have (it lifts no-tool accuracy from 0.71
  to 0.76 on Qwen3 8B). sample(t) is the single-answer version, and its confidence still costs 9 more samples.

## Postscript, Dec 26, 17:41: the Qwen3 8B expectation against M1's §9 read

**By:** Ritik. The text above is unchanged since Dec 22. This postscript adds the read that tested it.

**The order, from the repository's history:**

| When | What |
|---|---|
| Dec 22, 11:39 | This note committed (`1071a1a` in this history, `db0626e` before the Dec 22 copy): "M1 on Qwen3 8B would likely fail §9 even if it learned its target policy perfectly" |
| Dec 22, 13:47 | F's amendment 7 keeps M1 on Qwen3 8B because "its Qwen3 8B result tests the frontier's expectation" |
| Dec 22, 15:30 | M1's SFT on Qwen3 8B ends; its DPO samples and DPO follow (Dec 22-24) |
| Dec 25, 11:49 - Dec 26, 04:33 | M1's validation runs on Qwen3 8B (the dry run, then 800 runs) |
| Dec 26, 17:10 | M1's §9 read, once (`7c50a2b`): **failed at validation** |

So the expectation was written before M1 on Qwen3 8B was trained, and before any of its validation runs existed. It
was an exploratory expectation, not one of F's hypotheses, and F's rules decided the verdict.

**The read confirmed it:**

| | a_c | a_w | worst EA margin against B1 or B3 (§9 needs at least −2) |
|---|---|---|---|
| M1 | 0.788 | 0.653 | −14.3 (B1, r = 0.9) |
| B3 | 0.750 | 0.700 | |
| The note's best policy, sample(6) | 0.881 | 0.634 | −6.1 |
| sample(3) | 0.800 | 0.719 | −12.5 |

- **The verdict:** M1's acceptance is 17.5 points below B1's (§9 allows 5), and its EA is more than 2 points below
  B1 at r = 0.7 and 0.9 and below B3 at r = 0.1 and 0.3. Against B3 its EA stays within −3.8 to +2.9 points: it
  moves along B3's trade-off rather than past it.
- **M1 also lands inside the base model's frontier, not on it.** At M1's acceptance (0.788) the note's single-sample
  policies keep a_w at about 0.72, against M1's 0.653 (6.8 points lower). sample(3) beats M1 on both a_c and a_w.
  - So training didn't sharpen the confidence signal (the note's caveat allowed that it might). M1 learned a weaker
    version of its target policy.
  - **The failure has two parts:** the frontier's ceiling, which no policy on this signal passes on Qwen3 8B; and M1's
    shortfall from that frontier. The write-up should keep them apart: the frontier explains why even a perfect M1
    would fail here, not by how much this M1 failed.
- **Caveats:** as above (80 questions, one seed, point estimates for the frontier). M1's read has intervals
  ([`f_validation_m1_qwen3-8b.json`](f_validation_m1_qwen3-8b.json)); its acceptance gap's 95% interval is −23.8 to
  −11.6 points, so the failure isn't noise.
- **Olmo is still open.** The note gave M1 a narrow band there. M1's Olmo validation hasn't run yet.

## Postscript, Dec 31, 20:41: the Olmo expectation against M1's §9 read

- **The verdict:** M1 fails §9 on Olmo ([`f_validation_m1_olmo.json`](f_validation_m1_olmo.json)): a_c 70.6, a_w
  56.9; its acceptance is 14.4 points below B1's (§9 allows 5), and its EA is −12.5 against B1 at r = 0.9.
- **The narrow chance didn't come about.** The passing band's policies have a_c 83.8 to 88.1; M1's is 15.6 points below
  modal(7)'s. M1's 6-of-8 threshold lay between modal(7) and modal(8), so its target policy would have sat near the
  band; M1 learned a policy that defers far more often.
- **M1 lands inside the base model's frontier on Olmo too.** At its a_c (0.706), the single-sample policies keep a_w
  at about 0.622, against M1's 0.569 (5.3 points lower); sample(2) beats M1 on both a_c and a_w (0.750, 0.613).
  - On Olmo the frontier's ceiling allowed a pass, so the whole failure is M1's shortfall from the frontier, as the Dec
    26 postscript's two-part reading separates it.
  - M1's DPO stage showed no detectable learning here either (0.7166 on 5 pairs; Ritik's note of Dec 29).
- **Caveats:** as above; M1's acceptance gap's 95% interval is −20.0 to −9.1 points.
