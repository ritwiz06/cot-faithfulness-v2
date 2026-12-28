# Session log: research v2, Dec 28, from 13:46: three checks while M1's DPO waits (job shape, holds, other GPUs); Figure 1 and the amendments table (2026-12-28 13:46 MST)

**By:** Ritik.
- **Branch:** `research-v2` (Ritik's repo, `origin`).
- **Daily:** [DAILY_2026-12-28](2026-12-28/DAILY_2026-12-28.md).
- **Previous log:** [1256](2026-12-28/2026-12-28_1256_A_research-v2-continue-queue.md) (Sol's A100 queue busy, M1's DPO waiting).
- **Time of the prompt:** before 13:46:03, the clock of this prompt's first command.

## 0. Input (Ritik)

Pasted as the prompt (the reply to send, with notes around it):

> Three things while M1's DPO waits:
>
> 1. Job shape: compare 5357317's request (GPUs, GPU type or constraint, memory, CPUs, time) with the 1-hour, 1-GPU
>    jobs that started within 30 minutes since Dec 19. If DPO asks for more, cut it to the smallest request that still
>    fits its measured peak, and resubmit with its resume chunk. Report the requests side by side.
> 2. Holds: keep a held job only if its request is at least as large as DPO's (then any gap that fits it fits DPO
>    first). Release any held job whose request is smaller, since a gap it could use wouldn't fit DPO anyway. Record
>    which.
> 3. Other GPUs (read-only): which partitions and GPU types may the CSE 598 accounts use, and could M1's DPO training
>    run on any of them with the same software? Report only; don't move any job until I say. Validation runs stay on
>    A100s.
>
> Decisions: Figure 1 stays as small multiples. Draft the amendments table in plain wording for outside readers, plus
> an anonymized copy, for me to review.
>
> I'll prompt again when a job ends or I have E5's labels.
> Continue from STATE.md.

The notes around it also said: no need to send "continue from STATE.md" while Sol waits (the watcher wakes the session
when a job ends); E5's rows 1-40 are a good use of the wait.

## 1. Job shape: DPO asks for no more than the quick starters, so nothing cut or resubmitted

All read-only (`squeue`, `scontrol show job`, `sacct` since Dec 19, 13:46-13:48).

| | M1's DPO on Olmo (5357317) | Quick starters since Dec 19 (1 h, 1 GPU, started within 30 min of eligibility) |
|---|---|---|
| GPUs | 1, `gres/gpu:a100=1` | 1, `gres/gpu:a100=1` (all 43) |
| GPU type or constraint | A100; `Features=class` (Sol adds it to every QoS `class` job) | the same (all 43) |
| Memory | 64 GB | 74 GB (32 jobs: generation) or 64 GB (11 jobs: SFT and DPO training) |
| CPUs | 8 | 8 (all 43) |
| Time | 1:00:00 | 1:00:00 (all 43) |
| Partition, QoS, account | `public`, `class`, `class_cse59888883fall2026` | the same (all 43) |

- **43 of v2's 85 started one-hour, one-GPU jobs since Dec 19 started within 30 minutes of becoming eligible.** 11 of
  the 12 shaped exactly like DPO did, among them the DPO on Qwen3 8B (5101204, 10.4 minutes, Dec 25) and ten SFT
  chunks on Olmo, M1's and M3b's (0.4 to 29.9 minutes, Dec 26); the twelfth, M1's first SFT chunk (5168156), waited
  67.3 minutes.
- **The day decides the wait, not the shape:** v2's median wait was 22 minutes on Dec 26 (23 of 36 within 30), 13 on
  Dec 27 (9 of 10) and 89 today (3 of 10). DPO had waited 143 minutes at 13:53; Slurm's estimate moved to Dec 30,
  15:25 (priority 2,048,229, against the partition's top of about 90 million, Dec 27's reading).
- **Measured peak** (DPO on Qwen3 8B, 5101204): 14.9 GiB of RAM (MaxRSS 15,581,960 K) and 37.6 GB of GPU memory
  (`memory_check`, the longest pair); 44 minutes on 156 pairs. Olmo's DPO has 97 pairs.
- **At 13:48 no working A100 in `public` was free.** Of 52 A100 nodes, the only ones with a free GPU were drained (3)
  or down (1). No node had a free A100 that only its CPUs or memory kept from an 8-CPU, 64 GB job, so a smaller
  request would have fitted no gap.
- **So, by the rule, nothing was cut or resubmitted.** One lever not used, outside the rule: shortening the time limit
  (Sol lets a user shorten a pending job's limit, and the resume chunk would cover a stop). The DPO on Qwen3 8B took
  44 minutes, but every v2 job has been 1 hour, so there is no evidence that a shorter limit starts sooner. Left for
  Ritik.

## 2. Holds: all three kept

| Held job | GPUs | Memory | CPUs | Time | At least DPO's? |
|---|---|---|---|---|---|
| B3's test chunk 6 on Qwen3 8B (5356073) | 1 A100 | 74 GB | 8 | 1:00 | yes |
| Olmo's base test dry job (5356161) | 1 A100 | 74 GB | 8 | 1:00 | yes |
| E1's chunk 7 on Olmo (5266851) | 1 A100 | 74 GB | 8 | 2:00 | yes |

Each asks for at least as much as DPO (1 A100, 8 CPUs, 64 GB, 1:00), so any gap one of them could use also fits DPO,
and holding them keeps M1 first. **None released.** Behind them, unchanged: Olmo's base test chunk 1 (5356438, afterok
on the dry job), E1's chunk 8 (5276277) and DPO's resume chunk (5357318).

## 3. Other GPUs (read-only; nothing moved)

`sacctmgr show assoc`, `sacctmgr show qos`, `scontrol show partition`, `sinfo`, `scontrol show node` (13:46-13:48);
recorded in [COMPUTE.md](../../docs/research_v2/COMPUTE.md), Accounts.

- **The CSE 598 accounts run only in `public`.** Both carry the QoS `class` only, and `public` is the only partition
  whose `AllowQos` lists `class`. The others refuse it: `general` and `highmem` (private and group QoS), `htc` and
  `lightwork` (`public`, `debug`), `arm` (GH200), `fpga`, and `gaudi` (Intel Gaudi HL-225, QoS `public` or
  `class_gaudi`, which neither account holds; it would need another software stack anyway).
- **`Features=class` restricts nothing:** all 166 of `public`'s nodes carry the feature.
- **GPU types in `public`:**

| GPU | Count | Memory | Same software? | Fits DPO's 37.6 GB peak? | Free at 13:48 |
|---|---|---|---|---|---|
| A100 | 208 on 52 nodes | 80 GB | yes (where everything runs) | yes | none working (4 nodes drained or down) |
| A100 MIG slice (`a100.20gb`) | 32 on 2 nodes | 20 GB | CUDA, yes | **no** | 5 |
| A30 | 15 on 5 nodes | 24 GB | CUDA and bf16, yes | **no** | 0 |

- **So no equivalent GPU sits idle elsewhere for the CSE 598 accounts.** The H100s, H200, L40S and RTX PRO 6000 are
  in `general`, under private and group QoS only.

## 4. Decisions applied

- **Figure 1 stays as small multiples** ([FIGURES](../../docs/research_v2/paper/FIGURES.md)): one grid, a row per model
  and a column per method, every cell on shared axes (r from 5% to 95%, EA from 40% to 100%), so both models are on the
  same scales. The DECIDE placeholder is replaced by the decision.
- **The amendments table, drafted for Ritik's review** (by hand from each amendment's full text in prereg/):
  - [`appendix_amendments_plain.md`](../../docs/research_v2/paper/tables/appendix_amendments_plain.md): 26 rows, with
    "made before", "what changed" and "why". The why says what each cut or choice used (F's amendment 7 used
    exploratory validation evidence; E1's amendment 6 was written knowing Qwen3 8B's and Gemma 4's E1 results) and
    what it loses (E5's amendments 1 and 3). F's amendment 5's late commit is stated. There are no STATE question
    numbers, PLAN sections, phases, job ids or paths, and no names: "the project lead", "two team members".
  - [`appendix_amendments_plain_anon.md`](../../docs/research_v2/paper/tables/appendix_amendments_plain_anon.md): the
    same rows, without the institution, cluster, hosted service or time zone; v1 becomes "prior work [ref]"; times are
    in UTC, since "MST" in December points to Arizona. Made from the plain draft by fixed substitutions, each checked to
    apply once.
  - **Checked:** both drafts list the generated table's 26 amendments with the same numbers and dates (the anonymized
    copy's shifted by 7 hours). A word scan of the anonymized copy finds no names, institution, course, cluster,
    service, repository, time zone or internal reference. One bare time in F's amendment 5 ("written at 21:23") was
    found by the scan and reworded.
  - **For Ritik to decide in review:** whether the camera-ready version names the project lead; whether E2's
    amendments 1-3 (setup notes) stay in the appendix; once approved, whether the plain rows move into
    `paper_tables.py`, so that a new amendment (question 34's) fails the check until it has a plain row.

## 5. Sol (the watcher)

- The watcher from 11:32 still runs (PID 20200, under caffeinate 20203). Nothing of v2's started or ended in this
  prompt. 208.68 of 800.
- (events from 14:00 go here)

## 6. Next

- **Ritik:** review the two amendment drafts. E5's rows 1-40 are Ritik's, while Sol waits.
- **When M1's DPO starts:** release the three held jobs. **When it ends:** read its learning rate and losses, copy the
  adapter, build M1's validation tasks on Olmo, then the dry run and the full run; then the §9 read with Ritik.
