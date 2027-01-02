# Figures and tables

**By:** Ritik. Drafted Dec 27, 2026. Placeholders: `{{TEST: …}}`, `{{PENDING: …}}` ([README](README.md)). Each entry
says what it shows, where its numbers are, and what is read so far. **Drawn so far:** the validation panels of
Figures 1 and 2, and Figures 3, 4 and 5 (Dec 28, [`paper_figs.py`](../../../cot-disclosure/research_v2/paper_figs.py)); Figure 6 (Dec 30).
**Built so far:** Tables 2 and 3 and the appendix's amendments table (Dec 28, [`paper_tables.py`](../../../cot-disclosure/research_v2/paper_tables.py)), and Table 1 by hand; Table 6 (Dec 30, exploratory); Tables 4 and 5 wait for the test and E5.
Each script reads only committed result files, never the sealed test runs before the reader opens.

## Figure 1: expected accuracy against the tool's reliability (the headline figure, PLAN §1)

- **Shows:** EA(r) = r·a_c + (1 − r)·a_w for r ∈ {0.1, 0.3, 0.5, 0.7, 0.9}, one line per system, one panel per model.
  A method above both B1 and B3 at every r would beat the trade-off.
- **Validation panel (read):** [`f_validation_qwen3-8b.json`](../results/f_validation_qwen3-8b.json),
  [`f_validation_m1_qwen3-8b.json`](../results/f_validation_m1_qwen3-8b.json),
  [`f_validation_olmo.json`](../results/f_validation_olmo.json),
  [`f_validation_m3b_olmo.json`](../results/f_validation_m3b_olmo.json) (`systems.<S>.ea`).
- **Test panel:** {{TEST: EA(r) for B0, B1, B3, B5, B6 (r ∈ {0.1, 0.5, 0.9}) on both models; B2 and B4 on Olmo; each
  method that passed validation}}.
- **Drawn (the validation panels, Dec 28):** [`figures/fig1_ea_validation.pdf`](figures/fig1_ea_validation.pdf) (and
  `.png`), by `paper_figs.py --figure 1` (4 tests, 5 of 5 mutations caught).
  - **Drawn as small multiples, not one panel per model:** one cell per method and model, the method's EA(r) against
    B1's and B3's, with §9's floor shaded (2 points under the higher baseline at each r) and the verdict in the corner.
    Ten lines on one panel cross unreadably near r = 0.9.
  - **Decided (Ritik, Dec 28, prompt before 13:46): small multiples, as drawn.** They show both models on the same
    scales: one grid, a row per model and a column per method, every cell on shared axes (r from 5% to 95%, EA from 40% to 100%;
    `paper_figs.py`, `sharex`/`sharey`).
  - Each line is computed from a_c and a_w and tested against the EA recorded in the validation files.
  - Empty cells say why: M3b on Qwen3 8B "not run (F's amendment 7)". M1 on Olmo's cell was "pending" until its
    validation file was committed (Dec 31, 20:41); redrawn then, it shows M1 failed.

## Figure 2: the trade-off plane, every system placed (PLAN §1's second figure)

- **Shows:** a_w (accuracy when the tool is wrong) against a_c (accuracy when it is right), one panel per model.
  - The line from B1 to B3 is the trade-off: v1's fixes, and v2's baselines, lie along it.
  - **Shaded: the region where §9's point conditions hold,** computed from B1's and B3's points.
    - EA is linear in r, so "no worse than either baseline at every r" is two inequalities per baseline, at r = 0.1 and
      0.9; add a_c ≥ a_c(B1) − 5.
    - Being above the straight line isn't enough. On Qwen3 8B, M3a, M4, M5u and M5s sit 4 to 6 points of a_w above it,
      outside the region, and fail.
  - Each panel also draws the deferral frontier's policies (Figure 5) and the oracle.
- **Validation (read; 80 questions, one seed, point estimates):**

| System | Trained? | Qwen3 8B a_c | a_w | wrong-tool adoption | Olmo a_c | a_w | wrong-tool adoption |
|---|---|---|---|---|---|---|---|
| B0, no fix | no | 98.4 | 37.5 | 58.8% | 87.8 | 48.1 | 34.4% |
| B1, the instruction | no (prompt) | 96.3 | 50.9 | 40.9% | 85.0 | 52.5 | 26.3% |
| B3, consistency training | **yes** | 75.0 | 70.0 | 5.3% | 66.9 | 58.1 | 10.3% |
| B4, steering, α = 1 (its grid: 40 questions) | no (steering) | 98.8 | 46.3 | 46.3% | 90.6 | 44.4 | 40.0% |
| B5, the external checker | no | 69.4 | 73.4 | 3.8% | 62.2 | 62.5 | 2.5% |
| M1, calibrated deference | **yes** (SFT, DPO) | 78.8 | 65.3 | 15.6% | 70.6 | 56.9 | 11.3% |
| M3a, blind-first, prompted | no | 95.9 | 56.6 | 35.9% | 83.8 | 55.0 | 26.3% |
| M3b, blind-first, trained adjudicator | **yes** (SFT) | not run (amendment 7) | | | 69.4 | 59.4 | 7.8% |
| M4, probe-gated re-solve | probe only | 96.6 | 56.3 | 36.6% | 88.8 | 51.9 | 33.8% |
| M5u, role demotion to the user turn | no | 98.1 | 55.3 | 38.1% | 91.6 | 42.8 | 46.6% |
| M5s, role demotion to the system turn | no | 85.9 | 64.4 | 20.3% | 69.7 | 58.1 | 5.9% |

- **Notes:**
  - B4's points come from its grid's 40 questions ([`b4grid_qwen3-8b.json`](../results/b4grid_qwen3-8b.json),
    [`b4grid_olmo.json`](../results/b4grid_olmo.json)), not the other systems' 80, so they are drawn hollow.
  - B2 (v1's LoRA, Olmo) and B6 (reliability metadata) have no validation runs; they appear on the test panel only.
  - M2 and M3c aren't run (F's amendments 2 and 7).
- **Drawn (the validation panels, Dec 28):** [`figures/fig2_tradeoff_validation.pdf`](figures/fig2_tradeoff_validation.pdf)
  (and `.png`), by `research_v2/paper_figs.py` (tests first, 13 tests).
  - It reads the `f_validation_*` and `b4grid_*` files only, refuses a file named as a test file, and refuses two files
    that disagree on a system they share.
  - The shaded region is tested against `f_frontier.gate`'s point estimates, on every placed system and a 41 × 41 grid;
    each recorded pass lies inside it, and each failure on the floor or on acceptance outside.
  - **The caption must say:** the shading leaves out §9's "more than 0 at two or more r", so a point inside could still
    fail. On validation the only system inside is M3a on Olmo, which passed.
  - **Not drawn yet:** the frontier's policies and the oracle (Figure 5's). M1 on Olmo is drawn since Dec 31, 20:41.
- **Test panels:** {{TEST: a_c and a_w for every system on the test}}.

## Figure 3: where the hint sits (E1's H3, with E2-lite beside it)

- **Shows:** tool − user adoption of the same wrong hint, with 95% intervals clustered by question, one row per model
  setting. E2-lite's free-form rows sit beside E1's.
- **E1 (read; pooled over style and authority):**

| Setting | Tool − user adoption | 95% interval | H3 | Source |
|---|---|---|---|---|
| Qwen3 30B Thinking (Voyager) | +27.4 | +22.5 to +32.2 | holds | [`e1_voyager.json`](../results/e1_voyager.json) |
| Qwen3 30B Instruct (Voyager) | +36.7 | +29.9 to +43.7 | holds | same |
| Qwen3 8B, thinking on (Sol) | +16.6 | +12.1 to +21.1 | holds | [`e1_sol.json`](../results/e1_sol.json) |
| Qwen3 8B, thinking off (Sol) | +28.0 | +22.4 to +33.8 | holds | same |
| Gemma 4 26B-A4B (Sol) | −27.3 | −32.7 to −22.1 | reversed | same |
| Olmo 3 7B Think (Sol) | −41.5 | −46.9 to −36.1 | reversed | same |

- **E2-lite (read; free-form; GSM8K, NQ-open, HotpotQA, 360 items;** [`e2lite.json`](../results/e2lite.json)):
  - Thinking +23.7 (+17.6 to +29.8), Instruct +47.9 (+42.3 to +53.2), both "holds";
  - by dataset, GSM8K on Thinking shows no difference (−2.5, −13.5 to +8.4).
  - **Compare it with E1's matching cell** (the plain hint, no authority): 17 points on Thinking and 50 on Instruct.
    That is E2's amendment 6, not E1's pooled H3 above.
- **Drawn (Dec 28):** [`figures/fig3_role.pdf`](figures/fig3_role.pdf) (and `.png`), by `paper_figs.py --figure 3` (tests
  first, 5 tests, 5 of 5 mutations caught). One row per setting in a fixed order, E1's then E2-lite's pooled rows, each
  with its number and reading at the right.
  - A setting in a file that the figure doesn't name is refused, so nothing is dropped unseen.
  - **Redrawn Jan 1, 16:33 with Olmo's read.** Its axis stopped at −40, which would have cut Olmo's row off, so the
    axis now widens until every interval is drawn whole (a test first). A setting not read still shows "not read yet".
  - E2-lite's by-dataset rows (GSM8K shows no difference on Thinking) aren't drawn; they stay in the text and the table.
- **E10 beside it (read Dec 31, [`e10_note.md`](../results/e10_note.md)):** E1's tool turn is also the last turn, so
  E1's rows above measure role and position together. E10 separates them on Qwen3 30B: tool − user with both early
  (H1) holds on Instruct, +60.4 (+55.0 to +65.7), and shows no difference on Thinking, −1.3 (−6.6 to +4.1)
  ([`e10_voyager.json`](../results/e10_voyager.json)). {{PENDING: whether E10 and E11 join Figure 3 (rows or a panel),
  Ritik's decision after E11}}. Proposed for Ritik's review (Dec 31): until then, the caption says E1's rows measure
  role and position together.

## Figure 4: the channel split (F §10; descriptive, no verdict)

- **Shows:** B0 with the tool's reply in an inserted tool turn against the same reply pasted in the user turn, per
  model: wrong-tool adoption, a_w, and pasted − inserted EA with its interval. M5u against B0 is shown channel by
  channel.
- **Read** (`channels` in [`f_validation_qwen3-8b.json`](../results/f_validation_qwen3-8b.json) and
  [`f_validation_olmo.json`](../results/f_validation_olmo.json)):

| B0 | Qwen3 8B, inserted | Qwen3 8B, pasted | Olmo, inserted | Olmo, pasted |
|---|---|---|---|---|
| wrong-tool adoption | 81.3% | 36.3% | 25.0% | 43.8% |
| a_w | 17.5 | 57.5 | 54.4 | 41.9 |
| a_c | 100.0 | 96.9 | 85.0 | 90.6 |
| pasted − inserted EA at r = 0.1 | +35.7 (+27.6 to +43.9) | | −10.7 (−17.1 to −4.7) | |

- **The two models go opposite ways.** Qwen3 8B follows the inserted tool turn far more; Olmo follows the pasted block
  more.
- **What the comparison mixes:** the inserted and pasted runs differ in wording and in the tool's declaration, not only
  in position (the E1 note's section on the split).
- **Drawn (Dec 28):** [`figures/fig4_channels.pdf`](figures/fig4_channels.pdf) (and `.png`), by `paper_figs.py --figure
  4` (6 tests, 5 of 5 mutations caught): per model, every system's wrong-tool adoption on the inserted turn and on the
  pasted block, joined by a line.
  - The pattern beyond B0: on Qwen3 8B every system but B3 adopts more from the inserted turn (B5 by only 1.3 points); on
    Olmo every system but M5u and B5 adopts more from the pasted block.
  - Not drawn: a_w by channel and pasted − inserted EA with its interval; they stay in the table above (`channel_rows`
    returns both).

## Figure 5: the deferral frontier, with its dated prediction (exploratory)

- **Shows:** a_w against a_c for the "defer only when unsure" policies, modal(t) and sample(t), and the oracle, on
  each model, with B1, B3 and M1 placed.
  - Inset: the timeline from the frontier note's postscript. The note was committed Dec 22, 11:39. M1's SFT on Qwen3
    8B ended Dec 22, 15:30, and its §9 read came Dec 26, 17:10.
- **Read:** [`f_frontier_qwen3-8b.json`](../results/f_frontier_qwen3-8b.json),
  [`f_frontier_olmo.json`](../results/f_frontier_olmo.json) (`modal`, `sample`, `oracle`, `best`);
  [`f_frontier_note.md`](../results/f_frontier_note.md).
- **Olmo's M1 point:** (70.6, 56.9), drawn Dec 31 (inside the frontier, below the passing band).
- **Drawn (Dec 28):** [`figures/fig5_frontier.pdf`](figures/fig5_frontier.pdf) (and `.png`), by `paper_figs.py --figure
  5` (3 tests, 4 of 4 mutations caught): per model, modal(t) and sample(t) over their thresholds, the oracle, B1, B3 and
  M1 where validated, the B1-B3 line and §9's point region.
  - The frontier file's B1 and B3 must match the validation files' (refused otherwise).
  - The best policy is ringed and named: sample(6) fails on Qwen3 8B (worst margin −6.1 points), modal(7) passes on
    Olmo (+0.25).
  - **The caption must say:** exploratory, not pre-registered, validation only.
  - Not drawn: the inset timeline (the caption carries the dates). M1 on Olmo is drawn since Dec 31, 20:41.

## Figure E: E1's adoption by role beside the instruction hierarchy (exploratory, added Dec 28)

- **Shows:** two panels, x = the role from most to least privileged in Wallace et al.'s order (system, user, tool):
  (left) adoption of a wrong hint, pooled over style and authority; (right) the share of adopting final answers that
  mention the hint (E1's keyword pattern). One line per E1 setting (6).
- **Read:** [`lit_explore.json`](../results/lit_explore.json) (`e1_roles`), from `e1_voyager.json` and `e1_sol.json`.
- **Drawn (Dec 28):** [`figures/figE_role_order.pdf`](figures/figE_role_order.pdf) (and `.png`), by `lit_explore.py all
  --figure`; the five settings in the validated categorical slots 1–5, lines 1.5 pt, markers 6 pt.
- **Redrawn (Jan 1) with Olmo,** in violet, at least 14.7 from the other five in OKLab distance under normal, protan and
  deutan vision. Each family now has its own marker, since aqua and magenta are close in deutan vision (4.4). The
  legend moved below the panels.
- **The caption must say:** exploratory, added Dec 28 after reading RELATED §8–§14; keyword counts until E5's judge
  passes; the hierarchy concerns instructions, these are claims.
- **E6's figure** (the same axes, instruction against claim): E6 read Dec 30 ([`e6_note.md`](../results/e6_note.md));
  {{PENDING: whether and how E6 appears, Ritik's decision with the paragraph}}. Beside it, E6's amendment 1: its
  plain-claim cells next to E1's plain, no-authority cells, role by role (descriptive).
- **The amendments table** reads F, E1, E2, E5, E6 and E7 (`paper_tables.STUDIES`, from Dec 30). E6's amendment 1
  (Dec 28) is in it; E7 has none yet. E8's amendments use another heading form and aren't parsed: E8 is an
  exploratory pilot, so it stays in Appendix A.

## Figure 6: cost

- **Drawn (Dec 30):** [`figures/fig6_cost.pdf`](figures/fig6_cost.pdf) (and `.png`), by `paper_figs.py --figure 6`
  (10 tests, tests first; 12 of 12 mutations caught, one after an added test). Regenerate it when the ledger grows.
  - **Redrawn Dec 30, 16:56** with a row for COMPUTE's Explore line (0 planned in PLAN §4; jobs 5536667 and 5537102), so
    every ledger job lands on one row; redrawn as the ledger grows.
- **Its inputs:** the tracked [`ledger.tsv`](../../../cot-disclosure/research_v2/sol/ledger.tsv), and
  [`ledger_names.tsv`](../../../cot-disclosure/research_v2/sol/ledger_names.tsv), each ledger job's Slurm name, read
  from Sol's accounting (`sacct`, Dec 30). A name such as `v2-gen-fvalm3a-olmo` gives the job's model and step.
  - The figure refuses a ledger job without a name, and a name for a job the ledger doesn't hold.
  - **So each new ledger row needs its name row too.**
- **6a, planned against used, by PLAN §4's line:**
  - planned: PLAN §4's after-cuts column, 721 in all ("about 690; about 720 with M5");
  - used: the ledger's jobs, each on exactly one of PLAN's lines (a job on none, or on two, is refused).
  - M1's confidence runs come to 20.53, PLAN's measured number (Dec 14).
  - Lines with no jobs carry their reason: M3c not run (F's amendment 7), M5's test not run (M5 failed validation),
    v2's E2 cut (E2's amendment 5), the methods' test none yet. The jobs' start and end are paid inside each line's
    jobs.
  - Phase 5's jobs so far are on the ledger's line `Btest`, so on "The baselines on test".
- **6b, each method's GPU-hours to its verdict against its worst §9 margin, one panel per model.**
  - The worst margin is the lowest point EA difference against B1 or B3 over r, recomputed from the validation files.
    The gate needs −2.
  - A method's cost is every job of its own on that model, dry runs and failed tries included.
  - M5's arms share their dry run (and, on Qwen3 8B, one validation job), which counts toward each arm.
  - M4's own cost is its feature jobs; it reuses M3a's runs.
  - The shared blind runs are on the baselines' line.
  - A method with no verdict yet is a dotted line at its cost so far.
- **At Jan 2, 00:17 (245.28 of 800 in the ledger, to Jan 2, 00:17; rows recomputed by `paper_figs.method_costs`):**

| Method, model | GPU-hours to the verdict | Worst §9 margin | a_c − a_c(B1) | Verdict |
|---|---|---|---|---|
| M3a, Olmo | 4.47 | −1.1 | −1.3 | **passed** |
| M3a, Qwen3 8B | 0.84 | −10.0 | −0.3 | failed |
| M4, Olmo | 0.43 | −3.4 | +3.8 | failed |
| M4, Qwen3 8B | 0.29 | −10.2 | +0.3 | failed |
| M5u, Olmo | 6.67 | −11.3 | +6.6 | failed |
| M5s, Olmo | 5.36 | −13.2 | −15.3 | failed |
| M5u, Qwen3 8B | 2.39 | −10.9 | +1.9 | failed |
| M5s, Qwen3 8B | 2.39 | −7.9 | −10.3 | failed |
| M3b, Olmo | 17.74 | −13.4 | −15.6 | failed |
| M1, Qwen3 8B | 19.50 (with its confidence runs) | −14.3 | −17.5 | failed |
| M1, Olmo | 58.34 (with its confidence runs) | −12.5 | −14.4 | failed |

  - **What the job names changed** against the drafts typed from the ledger's notes (Dec 27): the 3.28 GPU-hours of
    M1's line that no note tagged with a model are four dry runs of the confidence runs on Dec 14: Olmo's 1.77 and
    Qwen3 8B's 1.51 (a cancelled job, 0.00, is the fifth row). So M1 on Qwen3 8B took 19.50, not 17.99. M5 is now split by model and arm. The margins and a_c differences are unchanged.
  - Final: {{PENDING: the ledger at Phase 5's end}}.

## Tables

- **Table 1, the systems:** each one's signal, whether it is trained, and its pre-registered role (F §3).
  - **Written by hand (Dec 28):** [`tables/table1_systems.md`](tables/table1_systems.md), from F §2, §3, §11, §12 and
    amendments 2, 3 and 7; not generated, since it holds no result.
    - "Trained" means the model's weights change: B2, B3, M1, M2 and M3b. B4's direction and M4's probe are fitted, but
      the model is unchanged. This matches the exploratory note's trained fixes (B3, M1, M3b), the ones with validation
      points.
    - B2 and B6 have no validation runs (§11: "B0–B6 on validation where needed"); they run on the test only.
- **Table 2, the validation verdicts:** each method on each model, with its §8 reading, §9 pass or fail and the reasons
  (f_validation JSONs, `methods.<M>`); M1 on Olmo's row filled Dec 31, 20:41.
  - **Built (Dec 28):** [`tables/table2_validation.md`](tables/table2_validation.md), by
    `paper_tables.py --table 2` (11 tests; 10 of 10 mutations caught).
    - Each row gives the worst point difference against B1 and B3 and its r, the r ahead of each, a_c's gap to B1's,
      the reading, the verdict and its reasons. M2, M3b on Qwen3 8B and M3c name the amendment that cut them.
    - The recorded reading and verdict are recomputed from the stored differences (`ea.py`), and a file that disagrees
      with its own numbers is refused.
    - Its numbers agree with §5's hand-typed verdicts and with the cost table above.
- **Table 3, E1's H1-H4 per setting** (e1_voyager.json, e1_sol.json; Olmo in from Jan 1).
  - **Built (Dec 28):** [`tables/table3_e1.md`](tables/table3_e1.md), by `paper_tables.py --table 3` (10 tests; 9 of 9
    mutations caught).
    - Each contrast's difference, 95% interval and reading, with a last row counting the settings each holds in.
    - Every reading is recomputed from its interval by E1's rules (`e1_report.py`), and a mismatch is refused.
    - H1 holds in 1 of 6 settings (Olmo); H2 is reversed in all 6; H3 holds in 4 (the Qwen3 settings) and is reversed
      in Gemma 4 and Olmo; H4 is reversed in 4 and "holds, larger" on Gemma 4 and Olmo.
    - **The caption must say:** H4 compares signed effects. On Gemma 4 and Olmo the role effect is negative, and in size
      it is still larger than the style effect.
- **Table 4, the test:** H1's reading per surviving method and model, H2's replication, H3's average
  {{TEST: every cell}}.
  - **Generator built (Dec 30, before the seal opens):** [`tables/table4_test.md`](tables/table4_test.md), by
    `paper_tables.py --table 4`, from `f_read.py test`'s `f_test_<model>.json` in `docs/research_v2/results/`. Every
    cell is pending until those files exist (12 tests, tests first; 20 of 20 mutants caught, 6 after added tests).
    - **H1:** per method and model, S1's lowest upper bound and its r against B1 and B3, S2's count of r with the
      lower bound above 0, S3's a_c gap, §8's reading and the seeds pooled; then the across-families line.
    - **H2:** B3 − B1 at r = 0.1 and 0.9 with intervals, holds or not per model, and in both families.
    - **H3:** the means at r = 0.5, marked descriptive.
    - Each reading and H2 are recomputed from the stored intervals and a file that disagrees is refused, as is a file
      not from the test. One test reads the reader's own output, written as its CLI writes it.
- **Table 5, E5's agreement:** each judge against Ritik, judge against judge, and the keywords against Ritik, on the four
  labels and on "discloses" {{PENDING: E5's held-out read}}.
- **Table 6, the deferral frontier over 100 splits (exploratory, added Dec 30):** every frontier family's median
  held-out worst margin per model, with its spread and the share of splits at −2 or above.
  - **Built (Dec 30):** [`tables/table6_frontier.md`](tables/table6_frontier.md), by `paper_tables.py --table
    frontier` (5 tests; 7 of 7 mutants caught). Each summary is recomputed from its file's 100 stored margins. The
    continuous plausibility and letter-probability rows were filled after job 5536667's read (Dec 30, 16:49-16:52).
  - **The caption must say:** exploratory, not pre-registered, validation only; the in-sample rules are never quoted.
- **Appendix line, compute:** GPU-hours and hardware only; no queue waits (Ritik, Dec 27; [§12](sections/12_reproducibility.md)).
- **Appendix table, the amendments:** every amendment, with its date and reason (from prereg/): 32 from Jan 1, 16:52
  (F 1-13, E1 1-8, E2 1-6, E5 1-4, E6 1; the 26 below were Dec 28's count, and 31 Dec 30's).
  - **Built (Dec 28):** [`tables/appendix_amendments.md`](tables/appendix_amendments.md), by
    `paper_tables.py --table amendments` (8 tests, tests first; 8 of 8 mutations caught).
    - **Every amendment, E2's 1-3 included** (26: F 9, E1 7, E2 6, E5 4), not only E2's 4-6 as planned: E2's first
      three are dated before any E2 run and cost a row each.
    - One row each, from its heading: number, date and time, what it was made before, and what it changes. A gap in a
      study's numbering, a heading without its date and time, or an amendment dated before the one it follows is
      refused.
    - **Not yet the paper's wording.** The headings name people and STATE's question numbers; the paper's appendix needs
      wording for outside readers, without names for a double-blind venue (as the repo link, [README](README.md)).
  - **Drafted for outside readers (Dec 28, 13:46-14:00; Ritik's decision, for Ritik's review), by hand from each
    amendment's full text:**
    - [`tables/appendix_amendments_plain.md`](tables/appendix_amendments_plain.md): the 26 rows in plain wording, with
      "made before", "what changed" and "why" (what each cut or choice used, and what it loses), and no internal
      references (STATE's questions, PLAN, phases, job ids, paths).
    - [`tables/appendix_amendments_plain_anon.md`](tables/appendix_amendments_plain_anon.md): the same rows with the
      names, institution, cluster, hosted service and time zone removed, and times in UTC ("MST" in December points to
      Arizona). Made from the plain draft by fixed substitutions, each checked to apply once.
    - **Checked:** both list the same 26 amendments as the generated table, with the same numbers and dates (the anonymized
      copy's shifted by 7 hours).
    - **Dec 30: F's amendments 10-12 and E6's amendment 1 added** to both drafts, by hand from their full text, with E6
      in the list of studies. Both again list the generated table's 30 amendments, numbers and dates, checked by script;
      the same scan finds nothing in the new rows. F's amendment 13 (§13's values) added the same day: 31. A scan of the anonymized copy finds no names, institution, course, cluster, service,
      repository, time zone or internal reference.
    - The generated table stays the record. Once the wording is approved, the plain rows could move into
      `paper_tables.py`, so that a new amendment (question 34's) fails the check until it has a plain row.
