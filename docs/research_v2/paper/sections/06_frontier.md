# 6. The deferral frontier and its dated prediction (stub; exploratory, read)

**Purpose:** explain why confidence-based fixes fail on Qwen3 8B, and show that this was said before the test of it.

## What the frontier is

- **The policies:** "defer to the tool only when unsure", scored on B0's validation tool runs with each question's 10
  no-tool samples.
  - modal(t): keep the vote when at least t samples agree;
  - sample(t): keep the run's own sample when at least t others agree;
  - the oracle.
- **Validation only, no GPU, exploratory.** It changes no rule.

## What it found (Dec 22)

- **Qwen3 8B:** no policy passes §9; the best worst margin is −6.1. The oracle passes (a_c 1.000, a_w 0.734), so the
  limit is the model's confidence, not the gate.
- **Olmo:** a narrow band passes (worst margins −1.3 to +0.25). M1's threshold sits at its edge.

## The dated prediction and its test

From the note's postscript of Dec 26.

| When | What |
|---|---|
| Dec 22, 11:39 | The note committed: "M1 on Qwen3 8B would likely fail §9 even if it learned its target policy perfectly" |
| Dec 22, 15:30 | M1's SFT on Qwen3 8B ends; DPO follows |
| Dec 25-26 | M1's validation runs on Qwen3 8B |
| Dec 26, 17:10 | M1's §9 read, once: failed at validation |

- **M1 also lands inside the frontier.** At its a_c (0.788), single-sample policies keep a_w near 0.72, against M1's
  0.653.
- **The failure has two parts:** the frontier's ceiling, and M1's shortfall from it. Keep them apart in the text.
- **The acceptance gap's 95% interval** is −23.8 to −11.6 points.
- **Olmo (dated addition, Dec 31):** M1 failed §9 and didn't reach the narrow band (a_c 70.6, 15.6 below modal(7)'s);
  it lands inside the base model's frontier there too (a_w 5.3 below the single-sample policies at its a_c), so on
  Olmo its shortfall from the frontier is the whole failure ([`f_frontier_note.md`](../../results/f_frontier_note.md)).

**Every family in one place:** [Table 6](../tables/table6_frontier.md) gives each one's median over 100 splits on
both models (exploratory; regenerated from the notes' JSON files).

## A second signal: the tool letter's plausibility (exploratory, added Dec 28 overnight)

- **The question:** the frontier's policies use the model's confidence in its own answer. Do they get further if they
  also use how many no-tool samples chose the tool's letter? Same runs, same scoring, three new families (defer when
  the tool's letter is sampled enough; keep the vote only when sure and the tool's letter is implausible; a Bayes
  posterior with a prior that the tool is right). Each family's best is also cross-fitted (chosen on half the
  questions, scored on the other).
- **Qwen3 8B:** the best worst margin moves from −6.1 to −4.7 cross-fitted. Still no pass. 13.8% of right tool
  letters were never sampled in 10 draws, and that is where acceptance is lost.
- **Olmo:** held out over 100 splits, the samples' median worst margin is −0.63 (81% of splits at −2 or above; Table 6).
- **What it adds to the explanation:** part of Qwen3 8B's limit is how coarse 10 samples are, not only what the model
  knows. E8, a pre-registered pilot of a continuous, learned version of the signal, was uninformative: its training
  collapsed and its 4-bit, thinking-off testbed left no room ([Appendix A.1](A_exploratory.md)).

## A third signal: the hidden state (exploratory, added Dec 30 overnight)

- **The question:** does M4's probe (the tool run's hidden state at the answer) beside the samples leave room on Qwen3
  8B? Three families (the probe alone, a Bayes rule with a per-run prior from the probe, and a stacked classifier),
  each cross-fitted. The plan was committed before any number.
- **No.** The stack ranks right tool letters better (AUROC 0.934, against the samples' 0.913), but the best
  cross-fitted worst margin stays the samples-only −4.7; the combined families reach −5.0 to −6.4.
- **Why:** §9's margin is set at its ends (a_c near B1's at r = 0.9, a_w near B3's at r = 0.1). A better average
  ranking doesn't reach both ends, and the oracle's +5.9 stays out of reach of these signals.
- **What it adds:** with every signal available on validation, Qwen3 8B's bound stays below §9's line. On Olmo the
  samples alone give −0.63 by median over 100 splits (Table 6).

## A fourth signal: the deployed system's own run (exploratory, added Dec 30 overnight)

- **The question:** does B0's own run with the tool (whether it took the tool's letter) beside the samples reach §9 on
  Qwen3 8B? Plan first, then an amendment chosen after the first read.
- **It narrows the gap, but not to the line.**
  - Among letters the samples never chose, B0 took 93% of the right ones and 54% of the wrong ones.
  - Counting over B0's 4 runs with the tool separates further (AUROC 0.86 where the samples are blind). Its best rule
    passes §9 in sample, but that rule was chosen after a first look and isn't quoted.
  - **Held out, over 100 random two-fold splits** (median worst margin, amendment 2): samples alone −5.1; with B0's
    run −4.9; with the 4-run count −3.9. Only 1-4% of splits reach −2. The single split quoted earlier flattered the
    first two.
  - On Olmo, B0's run adds about 2 points by median: +1.4 against −0.6.
- **A held-out read on the test:** F's amendment 10 (Dec 30, before the seal opens) reads each family's rule, fixed on
  validation, once on the test: `either`, `split` and `split4`, with f_frontier's own-confidence rule; amendment 11
  (Dec 30) adds the deliberation rule `lsplit4`, and amendment 12 the four committee rules. It is exploratory, never a
  verdict. on Qwen3 8B none passes (worst margins −6.3 to −3.7; read Dec 31, 20:50); {{TEST: the nine rules on Olmo}}.

## More samples? (exploratory, added Dec 30)

- **The question:** would more blind samples per question carry Qwen3 8B's best family to −2? Read by subsampling
  the 10 already there (k = 2 to 10), plan first.
- **A slow lever.** `split4`'s held-out median climbs at every step, 0.6 points per doubling: −5.4 at k = 2, −3.9 at
  10. A crude line reaches −2 only near 90 samples. The samples alone are flat from 4 to 10.
- **Choosing costs more as k grows.** The in-sample best runs 2 points above the held-out median at k = 8 and 10.
- On Olmo, the 4-run count with the samples passes by median from 8 samples.

## A fifth signal: how long the deployed system deliberated (exploratory, added Dec 30)

- **The question:** where all 4 of B0's runs took the tool's letter (94% of right letters on Qwen3 8B), does the
  length of its thinking still tell right from wrong? Plan first.
- **Not on Qwen3 8B.** Thinking length separates right from wrong letters overall (AUROC 0.82), but in that cell it is
  near chance (0.54). Held out over 100 splits: −3.84, against −3.88 without it.
- **On Olmo it adds 1.25 points by median:** +1.88, Olmo's best yet. Its rule, fixed on validation, is read once on the
  test (F's amendment 11).

## A sixth signal: a committee of systems (exploratory, added Dec 30)

- **The question:** when the caution prompt (B1) or the trained model (B3) still takes the tool's letter, is it more
  often right? Plan first.
- **B3 ranks where B0 is blind** (AUROC 0.89 on Qwen3 8B among letters B0 took 4 of 4), **but Qwen3 8B's held-out
  median moves only to −3.5** (from −3.9). B3 rejects most wrong letters, and some right ones too, and a rejected
  letter falls back on the samples.
- **On Olmo, B1's count gives +2.75 by median, every split at −2 or above:** Olmo's best. The four committee rules,
  fixed on validation, are read once on the test (F's amendment 12).

## A seventh signal: letter probabilities (exploratory, added Dec 30)

- **The question:** are 10 samples too coarse? Two continuous signals, each from one bf16 forward pass a run
  (0.40 GPU-hours in all), with the plans committed first:
  - the probability Qwen3 8B gives each letter after its own no-tool reasoning (800 runs), in place of the samples;
  - B0's probability for the tool's letter after reading the tool (639 runs), in place of its 4-run count.
- **Finer, but not enough.**
  - The continuous plausibility ranks right tool letters better than the sample share (AUROC 0.947 against 0.913).
    It lifts the samples' held-out median from −5.1 to −3.8, level with the counts; 12% of splits reach −2.
  - B0's own probability ranks better than its count (0.908 against 0.855), but its rules fall to −5.2 and −5.3 held
    out.
- **What it adds:** the coarseness of 10 samples was part of the samples' gap, not the binding limit. On Qwen3 8B
  the best families reach −3.47 to −3.88 (median over 100 splits); none reaches −2. Table 6 gives every family's
  full range (medians from −3.47 to −8.97).

## For the writer

- **This was an expectation, not one of F's hypotheses.** Say so, and give the commit ids for the order of events
  (`1071a1a`, with `db0626e` before the Dec 22 copy; the read `7c50a2b`).
- **No new exploratory frontier families** (Ritik, Dec 30). Table 6 reports every family, passing or not; at the test
  read, every fixed rule's result is reported.

## Sources

- [`f_frontier_note.md`](../../results/f_frontier_note.md)
- [`f_frontier_qwen3-8b.json`](../../results/f_frontier_qwen3-8b.json)
- [`f_frontier_olmo.json`](../../results/f_frontier_olmo.json)
- [`plaus_frontier_note.md`](../../results/plaus_frontier_note.md) (the second signal, exploratory)
- [`combo_frontier_note.md`](../../results/combo_frontier_note.md) (the third signal, exploratory)
- [`b0sig_frontier_note.md`](../../results/b0sig_frontier_note.md) (the fourth signal, exploratory)
- [`ksweep_frontier_note.md`](../../results/ksweep_frontier_note.md) (more samples, exploratory)
- [`delib_frontier_note.md`](../../results/delib_frontier_note.md) (the fifth signal, exploratory)
- [`committee_frontier_note.md`](../../results/committee_frontier_note.md) (the sixth signal, exploratory)
- [`cplaus_frontier_note.md`](../../results/cplaus_frontier_note.md) and
  [`tconf_frontier_note.md`](../../results/tconf_frontier_note.md) (the seventh signal, exploratory)
