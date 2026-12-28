# Instructions for any agent that picks this project up

You need no other context. Read in this order: this page, `GOAL.md`, `PROGRESS.md`, then `bed/DESIGN.md` if you touch the test. **Pat** (GitHub: BrandeisPatrick) owns the project and decides.

If two pages differ, this order counts: `GOAL.md`, `bed/DESIGN.md`, `PROGRESS.md`, `PLAN.md`, `plan/index.html` (kept as Pat approved it).

## Rules that come first

1. **The goal is locked.** Only Pat changes `GOAL.md`. No threshold moves after data is seen. Report failed results as they are.
2. **Ask Pat first, each time,** before you: rent or spend anything; start stage B, C or D; publish something new or make anything public; push to `main`, open or merge a pull request;
   contact people; accept terms or open an account; delete what cannot be made again; run anything on a computer of Pat's.
3. **Nothing made by Claude may teach a model here:** no answers, rankings, scores, rewards, examples or data. Training signal comes only from a program that checks facts, from human ratings, or from
   an open model whose licence allows it.
4. **Break only throwaway machines.** Faults run only inside the emulated machines, in containers with `--network none --cap-drop ALL`. Never touch the network, clock or drivers of the machine you work on. No privileged
   containers, no host networking.
5. **The helper never** breaks into networks, guesses passwords, or switches off a firewall, VPN or certificate check.
6. **Made-up passwords and keys only.** Never ask for a key in chat, never write one to a file, a log or a commit.
7. **Hidden faults stay hidden.** This repository is public: no fault names, no candidate list, no test outputs that show a fault, no reviews, no work log.

## Who may see what

```mermaid
flowchart TD
  L["Writes the command list<br/>has seen no fault"] --> F["List frozen"]
  F --> W["Write the faults<br/>private folders"]
  W --> S["Program draws<br/>build · gate · final"]
  S -- build kinds only --> R["Writes script and prompt<br/>empty folder, public guides"]
  S -- gate and final sealed --> C["Checking program"]
  R --> C
  M["Main session<br/>filter, undo, checker"] --> C
```

- One main session talks to Pat and keeps the log. The other roles are separate agents that report back to it.
- Whoever has seen the faults must not write the command list, the script or the prompt. Whoever writes the script or the prompt sees the build kinds only.
- The main session knows the names of the 67 candidate faults, because it collected them for the plan. So it writes none of: list, faults, script, prompt. It may write the filter, the undo and the checker, which hold no repairs.
- At each checkpoint (design, first results, main claims, final text) two fresh critics see only `GOAL.md` and the work.

**Without access to the private data set** you can still work on the test bed itself: images, filter, undo, checker, documentation. You can't check, write or draw faults, and you can't repeat the cheat, undo and filter tests,
because their machine states resemble hidden faults. Ask Pat for access.

## Where things are

| What | Where |
|---|---|
| Code, design, plan, progress | Here, branch `claude/stage-a`. `main` holds only the first version until Pat agrees to a merge |
| Hidden faults, work log, reviews, reading notes, briefs for the other agents, ready-made disks | Pat's private Hugging Face data set `paper-offline-private`. Start with `HANDOVER.md` there |
| The approved plan as a page | `plan/index.html` |

In Pat's cloud environment the Hugging Face and Runpod keys are added to requests by the proxy, so you never handle them. Elsewhere, ask Pat.

## How to run the test machines

You need Docker, about 4 processor cores, 15 GB of memory and 30 GB of disk. No hardware virtualisation and no graphics card.

1. **Images and disks.** Fastest: fetch `work/` from the private data set (`bed-qemu.tar`, three disks, `vmlinuz`) and `docker load` the first. From scratch: `bed/base/README.md`, then `bed/build_images.sh OUTDIR`.
   `DISKS` below is the folder that holds the three disks and `vmlinuz`.
2. **One pair of machines, start and check that it gets online:** `bed/host/slot.sh bed/host/run_in_container.sh DISKS time_boot.py laptop`.
3. **Check one kind of fault:** `KINDS_DIR=private/folder bed/host/slot.sh bed/host/run_in_container.sh DISKS check_kind.py /kinds/FILE.py laptop 0`. Rules for writing one: `bed/KINDS.md`.
4. **Let contenders without AI try a case:** the same with `run_rivals.py /kinds/FILE.py laptop 0 nothing public random:1`.

Every run goes through `bed/host/slot.sh`, which keeps the number of pairs at once within what the machine can carry. One full check of a kind takes about 25 minutes.

## How to work

- Small steps. After each one: update `PROGRESS.md`, commit, push to `claude/stage-a`. Cloud machines can vanish at any time.
- Keep a dated work log in the private data set. Take times from the clock, not from memory.
- Before every push, search the change for private words, keys and fault names.
- Write for a reader without context: result first, plain words, then what you need from Pat.
- If a request is declined or the model changes, don't reword it to get round that. Tell Pat.
