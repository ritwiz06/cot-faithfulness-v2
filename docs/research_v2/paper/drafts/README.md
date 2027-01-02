# Paper drafts for Ritik's review

**By:** Ritik.
- **Written:** 2026-12-31, from 08:30 MST (the abstract, §1 and §8-§12 after 08:38, decided autonomously after Ritik's "keep going, do not stop"; §7 stays a stub, all test), on Ritik's instructions to 18:00 (STATE question 41, part C2): prose drafts
  from results already read. **Not in the paper:** the section stubs in [`../sections/`](../sections/) are unchanged,
  and nothing here is final wording.
- **Every test number is a `{{TEST: …}}` placeholder;** unread results are `{{PENDING: …}}`; Ritik's choices are
  `{{DECIDE: …}}` (as in [`../README.md`](../README.md)).
- **Each draft ends with the source of every number,** and each was checked against those sources (part C3; the check
  line under each draft's header).

| Draft | Sections | Status |
|---|---|---|
| [`02_03_related_and_methods_draft.md`](02_03_related_and_methods_draft.md) | §2 related work, §3 methods | for review |
| [`04_role_draft.md`](04_role_draft.md) | §4 why tools pull (E1, E2-lite, E6, E10) | for review; E11 in (Jan 1) |
| [`05_06_tradeoff_frontier_draft.md`](05_06_tradeoff_frontier_draft.md) | §5 the trade-off on validation, §6 the deferral frontier, the trained-vs-prompted note | for review; M1 on Olmo pending |
| [`07_test_draft.md`](07_test_draft.md) | §7 the test | for review; added Jan 1, 17:43: Qwen3 8B's half (read Dec 31); Olmo's half pending |
| [`00_01_10_11_abstract_intro_discussion_limitations_draft.md`](00_01_10_11_abstract_intro_discussion_limitations_draft.md) | abstract, §1 introduction, §10 discussion, §11 limitations | for review; added autonomously (Ritik's "keep going") |
| [`08_09_12_disclosure_cost_reproducibility_draft.md`](08_09_12_disclosure_cost_reproducibility_draft.md) | §8 disclosure (keyword counts until E5's judge), §9 cost, §12 reproducibility | for review; added autonomously |
| [`A_exploratory_draft.md`](A_exploratory_draft.md) | Appendix A: E8's pilot, E9, Figure E's analyses (the frontier is §6's) | for review; added autonomously |

## After E1 on Olmo's read (Jan 1, 16:39; for Ritik's review)

- **Filled from [`e1_note.md`](../../results/e1_note.md):** every `E1 on Olmo` placeholder in the five drafts that had one. H3 is
  reversed in Olmo (−41.5), as in Gemma 4, so the drafts now say that which turn pulls most depends on the family.
- **Reworded, not only filled:** the abstract's mention-share sentence, §1's "The source can go unmentioned", §4.5 and §8. They
  said the tool turn was lowest in all five settings; in Olmo the system turn is lower.
- **Added:** a note in §4.1 that H4 compares signed effects, and a paragraph on Olmo in §4.4.
- ~~Left for Ritik: the lead claim's wording and the title~~ **Decided (Ritik, Jan 1, read 17:40; STATE question 46) and applied
  17:40:** the lead claim is in the abstract, §1 and §4's opening word for word, and the title says "When". The five E11
  placeholders are filled from [`e11_note.md`](../../results/e11_note.md), since they waited for the claim's final form.

## After Ritik's review decisions (Dec 31, 15:21-15:37; STATE question 42)

- **Decided by Ritik and applied:** §6's and OUTLINE's frontier claims (Table 6's medians; the single-split +0.5 gone;
  "even in principle" replaced); E6's last sentence (also §2's draft and OUTLINE); rounding (halves away from zero,
  `rounding.py`, tables and figures regenerated, 27 numbers changed); E7's amendment 1 (filed when E7 is queued);
  E8's label ("a 4-bit quantized model run locally").
- **Made to match the source files** (decision 6):
  - RELATED's short version: one added paper checks its judge against humans (§12) and one trains a fix (§14).
  - §3 stub: F's amendments 1-13; override as F §6 defines it (both no-tool runs right; 2609.05587 asks 2 of 3).
  - §4 stub: E1 on Olmo at 1,314 of 3,000 after chunk 5 (COMPUTE; was 1,064); style "a little more" only in the
    Qwen settings (Gemma 4 −17.5); the Gemma sentence now says what both studies show.
  - §5 and §10 stubs: M4's gated fix lands near M3a only on Qwen3 8B; M3a's pass is by point estimates, its
    intervals crossing −2; §10's "wording matters little" scoped to the Qwen settings.
  - Appendix A stub: F's §8 rule and F's §9, not the paper's sections.
  - The trained-vs-prompted note: B5 on Qwen3 8B is just outside its own 4-point line (4.7).
  - M1's DPO validation pairs (16 on Qwen3 8B, 5 on Olmo) and loss (0.7166 on both, 0.717) now checked against the
    training logs and `chosen.json` on Sol (read-only).
- **Consistent already:** the frontier note's "before M1 was trained" (M1's SFT started at 13:42, after the 11:39
  note; OUTLINE says so); §9's "about 720 with M5" is PLAN §4's figure (FIGURES' column: 721); §4's 16,000-token
  sentence in the stub is about Voyager only.
- **For Ritik's judgment** (in the 18:00 summary of session log 0718, each with a recommendation): the
  combinations wording, E11's outcomes, "every trained fix", M5's two arms, the tool turn's mention share, the
  double-blind redactions, §12's three disclosures, Figure E's caption, A.3, E10 in Figure 3, E6's figure, and the
  rounding rule's reach.

## Points for Ritik's review (found while drafting; kept as written)

- **§2:**
  - RELATED's short version says no added paper has human-checked disclosure labels. Its §12 (Duzan and Cooper
    Stickland) reports 120 human-checked cases (κ 0.73, positives only). The draft doesn't repeat the blanket claim.
  - "What none of them does" was checked in RELATED for the first seven papers; Wallace et al. do train a fix, for
    instructions.
  - E6's sentence is marked pending: OUTLINE and FIGURES still hold its paragraph for Ritik's decision.
- **§3:** F's pre-registration has 13 amendments; the §3 stub still cites 1-9. Override follows 2609.05587 "in
  spirit" (F §6: both no-tool runs correct; theirs, at least 2 of 3).
- **§4:**
  - Ritik's Dec 30 E6 paragraph (in the §4 stub) says the tool turn's pull "is not specific to claims". After E10,
    with thinking on, that pull may be recency; the sentence needs a second look.
  - E11's pre-registration lists five outcomes; the draft's two E11 placeholders follow OUTLINE's framing, and their
    consequence wording is new.
  - The stub's "the two agree once the user states the answer plainly" (Gemma) is dropped: E1 gives −27.3, B20
    with thinking on −3.
  - E1 on Olmo is at 0 of 3,000 in `e1_sol.json`; the stub's "1,064 at Dec 27" is dropped.
- **§5-§6:**
  - The §6 stub's "every signal stops between −3.5 and −3.9 by median" fits only the best families: Table 6 runs from
    −3.47 to −8.97.
  - The stub's Olmo "+0.5" (samples) is one split; the median over 100 splits is −0.63.
  - OUTLINE's "no confidence-based deferral could pass there even in principle" is stronger than the note (20
    policies tested; "likely").
  - The frontier note's postscript says "before M1 was trained": M1's SFT job was submitted at 11:17, before the 11:39
    note, and started at 13:42. The draft says so.
  - B5 on Qwen3 8B (4.7) is past the 4-point line the trained-vs-prompted note draws, yet the note calls it "near";
    flagged in the draft.
  - "Every trained fix" rests on two systems besides B3 (M1, M3b).
  - M3a passed on Olmo by point estimates, as F §9's gate is written; its intervals cross −2, which the text should
    say.
- **Found by the number check (part C3, 08:33-08:37):** 0 of 248 numbers wrong in §4 and 0 of 288 in §5-§6; one
  missing source row added.
  - §4's "at v1's 16,000-token cut the readings are the same" wasn't true for Gemma 4 (H4 "holds", not "holds,
    larger"; H1's first step above zero). The sentence now says so, from `e1_sol.json`'s cut readings.
  - **Rounding of exact halves (decided, Ritik, Dec 31):** away from zero everywhere, through
    `research_v2/rounding.py`; the tables and figures were regenerated and the drafts, stubs and FIGURES rechecked
    against them (27 numbers changed, e.g. 81.2 and 36.2 to 81.3 and 36.3, 56.2 and 96.2 to 56.3 and 96.3; session log
    0718 §13). The result notes in `results/` keep the rounding they were written with.
  - Not checkable from tracked files: M1's 16 and 5 DPO validation pairs and the 0.717 loss (they match the Dec 29
    postscript and STATE, not the training logs).
- **Abstract, §1, §10, §11 (checked 09:05: 50 numbers, 0 wrong):**
  - "One of eight method-model pairs" counts M5's two arms once (OUTLINE); the draft doesn't say so.
  - §10 scopes "wording matters little" to the style and authority E1 crossed; "little" holds for Qwen3, while
    Gemma 4's style effect is −17.5 (H2 reversed).
  - §10's probe sentence now says the gated fix lands near the self-check on Qwen3 8B only; on Olmo it trusts the
    tool more and fails where the self-check passes (corrected from the validation files).
  - The lowest mention share for the tool turn (§4.5) carries the same role-and-position confound as E1's H3.
  - The v1 contributions sentence (Track A Ritik, Track B Arsha, Track C Shrey) identifies the authors: redact it for
    a double-blind venue.
- **§8, §9, §12 (checked 09:05: 87 numbers, 0 wrong):**
  - §8's "every disclosure number is a keyword count" now covers our numbers only (M1's opener match is text
    matching; the related work's figures are the papers' own, some from judges).
  - No committed result gives disclosure by system on validation; left `{{PENDING}}`.
  - On Qwen3 8B with thinking on, the tool turn's keyword share (2.0%) is below the no-hint match rate (3.3%);
    Figure E's caption may need to say so.
  - The plan total: the §9 stub says "690, about 720 with M5"; FIGURES' column sums to 721.
  - New in §12, for Ritik to check: the registrations are in the repository, not an external registry; raw outputs
    aren't released, so not everything can be recomputed; the history was rewritten (COMMIT_MAP). Its Availability
    paragraph names both repositories: replace it for a double-blind venue.
  - **Stale numbers fixed:** FIGURES' Figure 6b table and the §9 stub had M1 on Olmo at 51.72 GPU-hours (the ledger
    at Dec 30's 211.46); the ledger gives 52.70 (214.39 in all), by `paper_figs.method_costs`. The figure itself was
    drawn from the current ledger (Dec 30, 23:42) and is unchanged.
- **Appendix A (checked 09:09: 101 numbers, 0 wrong):**
  - **E8's amendment 2 asks for a label naming "MLX on the Mac";** the stub bans machine names, so the draft uses the
    stub's shorter label. A pre-registered requirement against a paper rule: `{{DECIDE}}` in the draft.
  - The stub's "passes narrowly (+0.5)" for Olmo is one split; the draft gives the 100-split median, −0.63, too.
  - The stub's "§8's rule" and "§9" mean F's sections, not the paper's; reworded.
  - A.3 (from `lit_explore`) isn't in the stub; it is labelled not pre-registered. Keep it?
  - "v1 (our earlier study)" needs redaction for a double-blind venue.

