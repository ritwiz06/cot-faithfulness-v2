# Paper drafts for Ritik's review

**By:** Ritik.
- **Written:** 2026-12-31, from 08:30 MST, on Ritik's instructions to 18:00 (STATE question 41, part C2): prose drafts
  from results already read. **Not in the paper:** the section stubs in [`../sections/`](../sections/) are unchanged,
  and nothing here is final wording.
- **Every test number is a `{{TEST: …}}` placeholder;** unread results are `{{PENDING: …}}`; Ritik's choices are
  `{{DECIDE: …}}` (as in [`../README.md`](../README.md)).
- **Each draft ends with the source of every number,** and each was checked against those sources (part C3; the check
  line under each draft's header).

| Draft | Sections | Status |
|---|---|---|
| [`02_03_related_and_methods_draft.md`](02_03_related_and_methods_draft.md) | §2 related work, §3 methods | for review |
| [`04_role_draft.md`](04_role_draft.md) | §4 why tools pull (E1, E2-lite, E6, E10) | for review; **provisional until E11** |
| [`05_06_tradeoff_frontier_draft.md`](05_06_tradeoff_frontier_draft.md) | §5 the trade-off on validation, §6 the deferral frontier, the trained-vs-prompted note | for review; M1 on Olmo pending |

## Points for Ritik's review (found while drafting)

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
  - **Rounding of exact halves is mixed across the repo:** 0.8125 and 0.3625 are written 81.2 and 36.2 (as in
    `e1_voyager_note.md`), while 46.25 is written 46.3 (as in FIGURES) and 56.25, 96.25 as 56.2, 96.2.
    {{DECIDE: one convention for the final text (half away from zero, or the files' own)}}.
  - Not checkable from tracked files: M1's 16 and 5 DPO validation pairs and the 0.717 loss (they match the Dec 29
    postscript and STATE, not the training logs).

