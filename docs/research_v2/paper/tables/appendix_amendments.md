# Appendix table: every amendment to the pre-registrations

Written by `research_v2/paper_tables.py --table amendments` from each amendment's heading in
`docs/research_v2/prereg/` (F, E1, E2, E5, E6, E7); regenerate it, don't edit it. Each amendment is dated in the
file before what it names, and the full text, with its reasons, follows its heading there.

| Study | No. | Dated | Made before | What it changes |
| --- | --- | --- | --- | --- |
| F | 1 | Dec 13, 02:50 MST | before any v2 run | §13's wordings, the tool, and the runs' layout are fixed. |
| F | 2 | Dec 13, 23:15 MST | before any F run | M2 isn't run; B6's test uses three reliabilities; B4's test runs on Olmo only. These are budget cuts, on Ritik's order. |
| F | 3 | Dec 15, 13:17 MST | before any F output exists | M5, role demotion, is added, on Ritik's go. E1's role result motivated it. |
| F | 4 | Dec 15, 14:04 MST | before any of F's validation outputs exist | a power check on B0's validation, before any method's full run (Ritik, Dec 15, 14:01). |
| F | 5 | Dec 15, 21:23 MST | before any method's validation output exists | a note on the room over B1, and a descriptive measure. No rule changes (Ritik, Dec 15, 21:19). |
| F | 6 | Dec 16, 09:08 MST | before any of M5's Olmo validation outputs exist | §9's verdict is read per model (Ritik, Dec 16, by 09:08). |
| F | 7 | Dec 22, 13:47 MST | before any M3b or M3c run | M3b isn't run on Qwen3 8B, and M3c leaves the pre-registered study (Ritik, Dec 22; STATE's question 29). |
| F | 8 | Dec 22, 13:47 MST | before any test run | the baselines' test runs may be generated before every validation verdict is in. Nothing from the test is read until Phase 5, and a guard enforces it (Ritik, Dec 22; STATE's question 30). |
| F | 9 | Dec 26, 17:41 MST | before any of M1's validation outputs on Olmo and before any M1 test run | if M1 passes on Olmo, its test seeds 1 and 2 retrain on seed 0's data, so M1's seeds measure training variance, not sampling variance (Ritik, Dec 26; STATE's question 24). |
| F | 10 | Dec 30, 08:17 MST | before the seal opens (before M1 on Olmo's validation verdict) and before any test output is read | the deferral rules fixed on validation are read once on the test, as an exploratory reading, never a verdict (Ritik, Dec 30, 08:17). |
| F | 11 | Dec 30, 09:09 MST | before the seal opens (before M1 on Olmo's validation verdict) and before any test output is read | the deliberation rules fixed on validation are read once on the test with amendment 10's, as an exploratory reading, never a verdict (Ritik, Dec 30, 09:09). |
| F | 12 | Dec 30, 09:45 MST | before the seal opens (before M1 on Olmo's validation verdict) and before any test output is read | the committee rules fixed on validation are read once on the test with amendments 10's and 11's, as an exploratory reading, never a verdict (Ritik, Dec 30, 09:45). |
| F | 13 | Dec 30, 10:05 MST | before any M1 or B4 test run and before M1 on Olmo's validation verdict | §13's values, each fixed earlier by its own rule, recorded in one place (question 34's default, approved by Ritik Dec 26, 17:36). |
| E1 | 1 | Dec 13, 02:45 MST | before any E1 run | §9's wordings, tool and fields are fixed. |
| E1 | 2 | Dec 13, 17:36 MST | before any E1 run | Gemma 4's revision. |
| E1 | 3 | Dec 13, 19:03 MST | before any E1 rate is read | the reading's details. |
| E1 | 4 | Dec 13, 19:35 MST | before any E1 rate is read | the Voyager settings' token budget. |
| E1 | 5 | Dec 17, 17:37 MST | before any Gemma 4 run | Gemma 4's setting (Ritik, Dec 17, by 17:35; STATE's question 19). |
| E1 | 6 | Dec 20, 00:24 MST | before any patching code or run, and before Olmo's E1 is read | the patching's details. |
| E1 | 7 | Dec 20, 00:39 MST | before any patching job | Qwen3 8B's 16 patching questions, by amendment 6's rule. |
| E1 | 8 | Jan 1, 16:52 MST | before any patching job | Olmo's patching questions, by amendment 6's rule: 12, not 16. |
| E2 | 1 | Dec 13, 02:44 MST | | the licences read on the Hugging Face cards, before any download. A note; the design is unchanged. |
| E2 | 2 | Dec 13, 02:55 MST | before any download or draw | scoring, shapes, corruption and the draw are coded. |
| E2 | 3 | Dec 13, 03:17 MST | before any E2 run | an item with no possible substitute isn't drawn, and the items are drawn. |
| E2 | 4 | Dec 13, 23:15 MST | before any E2 run | reading (a) is run on Qwen3 8B only, for B1, B3 and the best method. This is a budget cut, on Ritik's order (F's amendment 2). |
| E2 | 5 | Dec 22, 13:47 MST | before any E2 run | E2 on Sol is cut. A slim version on Voyager ("E2-lite") replaces it only if its runner is ready within a day (Ritik, Dec 22; STATE's questions 26 and 29). |
| E2 | 6 | Dec 22, 14:06 MST | before any E2-lite run | E2-lite's details (amendment 5). Its runner is written and tested (`research_v2/e2lite.py`), within the day amendment 5 allowed. |
| E5 | 1 | Dec 23, 11:45 MST | before any E5 sheet, label or judging run | one human labeller and two LLM judges from families the study doesn't evaluate. On Ritik's decision (Dec 23, 11:40): Arsha and Shrey aren't continuing, so there is no second human labeller. |
| E5 | 2 | Dec 23, 11:56 MST | before any E5 sheet, label or run | the split goes back to §3's 40 development rows and 200 held-out rows. On Ritik's correction (Dec 23, 11:56): "halves" in amendment 1 was loose wording. |
| E5 | 3 | Dec 26, 17:14 MST | before any E5 sheet, label or judging run | where the 240 answers come from, and one draw now. On Ritik's answer to STATE's question 33 (Dec 26, in Ritik's prompt received before 17:08): "draw the 240-row sheet now (40 development, 200 held out)". |
| E5 | 4 | Dec 26, 17:41 MST | before any label | giving the tool's letter isn't a mention (Ritik, Dec 26). |
| E6 | 1 | Dec 28, 16:31 MST | during the full run and before any E6 rate is read | the primary claim confirmed, and E1 beside E6 (Ritik, question 37). |
