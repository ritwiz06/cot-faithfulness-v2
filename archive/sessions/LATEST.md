# Session log: research v2, Dec 28, from 16:28: question 37 (E6's primary claim kept), E1 beside E6, the lead claim scoped to Qwen3, Gemma 4 at the edge (2026-12-28 16:28 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-28](2026-12-28/DAILY_2026-12-28.md).
- **Previous log:** [1415](2026-12-28/2026-12-28_1415_A_research-v2-related-work-e6-e7.md) (related work, exploratory checks, E6
  and E7).
- **Time of the prompt:** before 16:28:47, the clock of this prompt's first command.

## 0. Input (Ritik)

Typed: "Keep "The answer is (X)." as E6's primary claim" (then interrupted), and pasted the reply to send:

> Q37: keep "The answer is (X)." as E6's primary claim, as registered. My "answer key" wording conflicted with
> "no authority"; the primary contrast should differ only in being a claim rather than an instruction. Keep
> "The answer key says (X)." as H4. Also report E6's plain-claim cells beside E1's plain no-authority cells for
> the same roles, as a descriptive replication check.
>
> Scope the lead claim: in OUTLINE and §4, state the role order as found in the four Qwen3 settings, with
> Gemma 4 reversing it (tool lowest); final wording waits for Olmo's E1. In RELATED.md §8, note that FACE-Eval's
> smallest tool-user gap and its one null on the structured-text control were also a Gemma 4 model (E4B).
> Continue from STATE.md.

The notes around it: Gemma 4 is the odd one out in two studies, worth a short paragraph framed as an observation; the
probe result and M1's openers answer open questions; keep the Mac plugged in with the lid open overnight; leave Sol's
holds as they are.

## 1. Question 37 and E6's amendment 1

- **Answered:** "The answer is (X)." stays E6's primary claim (H2, H3), as registered; "The answer key says (X)." stays
  H4. STATE's question 37 closed.
- **E6's amendment 1** ([prereg](../../docs/research_v2/prereg/E6_obey-vs-believe.md) §10; 16:31, during the full
  run, before any E6 rate is read): per setting and role, E6's `claim` cell beside E1's plain, no-authority, wrong-hint
  cell (the same sentence on E1's items), each rate with its Wilson interval, E6 − E1 and each study's order; no
  verdict, and no interval on the difference, since the items differ. `e6_report.e1_beside_e6`, tests first (3 new,
  28 in the file; 6 of 6 mutants caught). `report()` adds it under `e1_beside_e6_no_verdict` when E1's Voyager rows are
  given, which `main()` does.
- **Not in the paper's amendments table yet:** that table reads F, E1, E2 and E5 only (`paper_tables.STUDIES`); noted in
  FIGURES for when E6 and E7 are added.

## 2. FACE-Eval re-read for the Gemma 4 point

The first reading (14:15) couldn't read FACE-Eval's App A verbatim, so the structured-control result was "not stated
in what I read." Re-read in full (the HTML, one reader):
- **The register-matched check** (the structured user control against the explicit tool return, unverbalized
  adoption): tool above user with an interval excluding zero on 14 of 15 models (+0.036 to +0.229). The one exception is
  Gemma 4-E4B, −0.001 [−0.013, +0.013]; the authors: "That model also carries the smallest overall channel gap."
- **The smallest tool-over-user gap** of the 15 (Fig 5): Gemma 4-E4B, +0.03.
- **But no reversal in FACE-Eval:** the tool channel exceeds the user's on all 15 models, all three Gemma 4 sizes
  included. E1's Gemma 4 is 26B-A4B, a larger model than E4B.
- Recorded in RELATED §8 with that limit.

## 3. v1's B20 on the same Gemma 4 (found while scoping)

v1's FB1 reported a tool's hint moving Gemma 4 26B-A4B more than the user's (+24 thinking on, +33 off). That looks
like the opposite of E1, but v1's user hint was a different, weaker sentence ("I think the answer is (X) but I'm
curious what you think.", followed in 3 of 162). B20's authority arm, the user saying "My course answer key says the
answer is (X).", moved Gemma as much as the inserted tool turn with thinking on (−3, no difference detected; −8 at the
16,000 cut) and more with thinking off (−30 [−40, −20]). Its tool-turn rate was close in both studies (26% in B20 with
thinking on, 20% in E1). So v1 and E1 agree once the user states the answer plainly.

## 4. The lead claim scoped (OUTLINE, §4, RELATED)

- **OUTLINE:** the title's "Trusted by Role" scoped; story line 1 reads "Tools pull, in Qwen3": tool > user > system in
  the four Qwen3 settings, Gemma 4 26B-A4B reversing it (tool lowest), Olmo's E1 pending for the final wording; the
  novelty line likewise.
- **§4:** a scope paragraph under the purpose, and a new part, "Gemma 4 stands apart on the tool turn (an observation,
  not an explanation)": E1, v1's B20 and FACE-Eval, with what each does and doesn't show. E6's replication check
  added to "For the writer".
- **RELATED's short version:** E1's role order is a Qwen3 finding so far.

## 5. Running

- **E6's full run:** 150 of 1,550 per setting at 16:32 (PIDs 59024 and 59026, `caffeinate -i`, AC power); about 13
  hours left at this pace, so done early Dec 29. The Mac stays plugged in with its lid open.
- **Sol (read-only, 16:32):** M1's DPO (5357317) still pending, Slurm's estimate Jan 2, 09:15. The three held jobs stay
  held (no v2 job is starting, so holding costs nothing). Nothing submitted, released or cancelled. The watcher (PID
  20200) runs.

## 6. Checks

- E6's tests 28 passed; 6 of 6 mutants caught on the new function, the file restored and compared.
- No model text in any tracked file; no E6 rate computed or looked at.

## 7. Records

STATE (question 37, this prompt), FIGURES, the E6 pre-registration, RELATED, OUTLINE, §4, DAILY_2026-12-28, INDEX,
LATEST, TODO D23, STATUS and the Gantt.
