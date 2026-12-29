# Session log: research v2, Dec 28 22:05 to Dec 29: the overnight request, the crash, recovery, the plausibility frontier and E8 pre-registered (2026-12-29 08:38 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-29](2026-12-29/DAILY_2026-12-29.md).
- **Previous log:** [2203](2026-12-28/2026-12-28_2203_A_research-v2-overnight-plan.md) (the overnight plan).
- **Time of the prompts:** the overnight request just after 22:03 on Dec 28; "continue" before 08:38:20 on Dec 29
  (the clock of that prompt's first command), and again after a session restart at about 08:42.

## 0. Input (Ritik)

- **Dec 28, just after 22:03:** "Work untill morning, keep improving and tryning and training the model, i want to do
  something novel, and new innovation, you have untill 7 AM, to work independently, without any disturbance and any
  questions from my side, i will be asleep".
- **Dec 29, 08:38 and about 08:42:** "continue" and "Continue from where you left off" (each after the session had
  restarted).

## 1. Dec 28, 22:05-22:15: the plan and the first result

- **Compute free that night:** Sol's queue held everything (M1's DPO estimated Jan 2); Voyager's four slots were all
  E6's; so the Mac (M3 Pro, 18 GB) with MLX, 4-bit.
- **The idea:** F's frontier (Dec 22) gated on the model's confidence in its **own** answer and found nothing passing
  §9 on Qwen3 8B. The untested signal: how plausible the **tool's** letter is to the model.
- **The plausibility frontier** (exploratory, F's validation runs only, labelled; `plaus_frontier.py`, tests and
  mutation checks; [note](../../docs/research_v2/results/plaus_frontier_note.md)): Qwen3 8B's best worst margin
  from −6.1 to −4.7 cross-fitted (still fails §9); Olmo's from +0.25 to +0.5; the tool letter's sample share has AUROC
  0.913 and 0.889 for right against wrong tool runs; 13.8% of right tool letters on Qwen3 8B were never sampled, which
  is where acceptance is lost.
- **E8 designed:** Bayes distillation, training the model with no answer labels to weigh the tool's letter by its own
  blind distribution (`e8.py`, written; the MLX environment installed at `~/.venvs/cse598-mlx`, outside the repo; the
  Qwen3 8B 4-bit download started). The draw's dry run was running when the session ended.

## 2. The crash

- **Dec 28, about 22:15-22:20: a kernel watchdog panic** ("no checkins from watchdogd in 90 seconds"), then a restart.
  The disk session's diagnosis from the panic log: memory exhausted (memory compression at its limit, 46 swap files),
  mainly another chat's numpy scripts (`own_eval_likelihood.py`, also running at 22:14) beside Docker's VM (4 plebench
  trials); this session's MLX install and model download had started at 22:12.
- **FileVault kept the Mac at the login window until Ritik logged in at about 08:34,** so nothing ran overnight: E6's
  two processes, the watcher and the download all stopped. E6's last writes were at 22:15 (Thinking 652, Instruct 792
  of 1,600 rows saved, whole).
- **A second out-of-memory event at 08:42** (the other chat's two scripts at 26 and 17 GB; swap 46 of 47 GB; macOS
  paused VS Code), which restarted this session and stopped E6's first resumption.

## 3. Recovery, Dec 29

- **M1's DPO had started** without the session: 5357317 ran 06:53:37-07:50:05 (COMPLETED, exit 0), and its resume chunk
  5357318 has been running since 08:31:11. **The three held jobs released at 08:40:10** (5356161, 5356073, 5266851;
  `scontrol release`, each guarded to a pending, held `v2-` job), by Ritik's Dec 28 rule (release when DPO starts). They
  should have been released at 06:53; the session was down.
- **E6 resumed** at 08:40 and again at 08:43, now detached (`nohup`, `caffeinate -i`) so a session restart can't stop
  it. The runner skipped the saved runs and found no half-written record. 0 errors; 663 and 801 rows at 08:51.
- **The watcher** is now kept in the repo (`research_v2/sol/watch_v2.sh`): the reboot cleared the scratchpad copy.
  **Sol's shared connection was lost in the 08:42 event:** an ssh at 08:44 met Duo, so no further Sol call is made until
  Ritik reconnects (`ssh -fN login.sol.rc.asu.edu`, approve Duo). That check may have sent Ritik a Duo request.
- **The disk session asked to hold any MLX model run** until the other chat's scripts have a memory limit and no
  Docker trials run. Agreed: until then only code and documents.

## 4. E8 pre-registered (f689d9a1, 08:51)

- [Pre-registration](../../docs/research_v2/prereg/E8_bayes-distilled-deference.md), written 08:50, before any E8
  model call: an exploratory pilot on the Mac, no GPU-hours.
- **Design:** Qwen3 8B 4-bit, thinking off, v1's DIRECT instruction, the letter distribution after "Answer: (". 400
  training and 160 evaluation items (`items_e8.json`, disjoint from v1's, items_v2's and items_e6's). Systems B0, B1,
  BAYES2P (two passes), CT (LoRA to q) and BD (LoRA to the Bayes target, ρ = 0.5), trained on the tool role only.
- **H1:** BD on the tool role beats the trade-off by F §8's rule (CT in B3's place). H2 BAYES2P, H3 transfer to the
  user and system roles, H4 the role gap.
- **Code:** `e8.py` (16 tests), `e8_mlx.py` (memory guard: 6 GB cap, waits below 30% free). Mutation checks with
  bytecode caching off: 10 of 10 (e8.py) and 7 of 7 (plaus_frontier.py). A first run with caching on had marked two
  survivors as caught (a stale bytecode file); two tests were added for them.
- **The commit message says 08:53; the clock read 08:51.**

## 5. Still to do

- E8's check and run, once the disk session clears memory use.
- E6 to completion, then its read on Ritik's message.
- Sol: reconnect (Ritik), then the watcher.
