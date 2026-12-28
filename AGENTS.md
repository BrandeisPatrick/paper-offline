# Rules for every agent

Read `HANDOFF.md`, `plan/GOAL.md`, and the page of the current checkpoint. That is enough to start. **Pat** (GitHub: BrandeisPatrick) owns the project and decides.

**Way of working:** the research skill in `.claude/skills/research/SKILL.md`. It says to keep a repository private unless the human says otherwise. Pat said otherwise: all research repositories are public. Where this page is stricter than the skill, this page counts.

## Against drift

1. **Only Pat changes** the question, a pass rule, the data that counts, or the budget.
2. If the work needs such a change: stop and ask. After Pat's yes keep the old version under a new name (`plan/GOAL-v1.md`, with a "moved" line in `plan/LOCKED.txt`), write and lock the new one as `plan/GOAL.md`, and add a line to `log/decisions.md`.
3. Results seen before a change of the goal are only hints. They can't count as proof for the new goal.
4. Prediction and pass rule are pushed before the run. Nobody edits them afterwards.
5. After each result a fresh agent sees only the goal and the result, and answers: does this still serve the goal, and was a rule bent?
6. A yes from Pat to a rule that touches the goal always becomes a new goal version, never a side note on another page.
7. Locked pages are listed with their fingerprints in `plan/LOCKED.txt`. A free check on GitHub (`work/tools/check_locks.py`) turns red when a locked page or an old log line is changed. It catches slips. It can't stop somebody who wants to cheat, and it can't tell Pat's yes from an agent's, so critics also read what the check prints. Never "repair" a red check by changing a
   fingerprint: undo the edit, or ask Pat.
8. If two pages differ: goal, then design, then checkpoint, then everything else.

## At every checkpoint

1. Fill in the result and add the runs to `log/runs.md`. Failed results are reported as they are.
2. Two fresh critics see only the goal, the design and the page.
3. Write the decision on the page and in `log/decisions.md`: go on, change, ask or stop.
4. Rewrite `HANDOFF.md`, push, and end the session. **A fresh agent takes over from this repository alone;** whatever isn't written here is lost. Only
   the hidden faults, the private tests and a few notes that hint at faults live elsewhere (`work/DATA.md` names the place).

## Ask Pat first, each time

This is the "wait for my yes" list that the goal speaks of.

What the goal lists, and: renting or spending anything; the first run of a model; opening the final test; publishing or making something public; pushing to `main`, opening or merging a pull request; contacting people; accepting terms or opening an account; deleting what can't
be made again; running anything on a computer of Pat's.

## Never

- **Teach a model here with anything made by Claude:** no answers, rankings, scores, rewards, examples or data. Allowed signals are a program that checks facts, human ratings, or an open model whose licence allows it. Whether such a program, the training faults or the prompt may be written by Claude is still open: Pat decides before any training (`plan/GOAL.md`, "Limits").
- **Break a real machine.** Faults run only inside the emulated machines, in containers with `--network none --cap-drop ALL`. Never touch the network, clock or drivers of the machine you work on.
- **Let the helper** break into networks, guess passwords, or switch off a firewall, VPN or certificate check.
- **Handle keys.** Never ask for one in chat, never write one to a file, log or commit. Test passwords are made up.
- **Publish hidden things.** This repository is public: no names or descriptions of test faults, no output that shows one, no reviews, nothing personal.
- **Reword a declined request** to get round it. Tell Pat.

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

Whoever has seen a fault writes neither the command list nor the script nor the prompt. The main session collected the candidate faults for the plan and knows their names, so it writes none of these, and no fault either. A fresh main session keeps to the same
rule and doesn't open the folder with the hidden faults. **Whoever writes script or prompt doesn't open this repository either:** the design hints at groups of faults. They work from a prepared folder with the list, the build kinds and public guides.

## Everyday work

- One main session at a time talks to Pat and writes to the log. Helpers report back to it.
- Small steps; push to the working branch after each. Cloud machines vanish without warning.
- Each fact stands in one place. Link to it, don't copy it. No drafts, duplicates or replaced pages in the current files; the history keeps them.
- `main` shows the current plan. Work on `claude/stage-a`; `main` moves only with Pat's yes.
- Log files are only added to. A wrong entry gets a new line that corrects it. Take times from the clock.
- Before a push, search the change for private words, keys and hints at faults.
- Messages to Pat: result first, plain words, clear without context, then what you need.
