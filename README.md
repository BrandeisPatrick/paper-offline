# Offline helper

> **[Current terminal study and checkpoint reports](research/README.md)** · The following text describes the earlier paused repair study.

## Question

When a Linux machine loses its internet, can a small language model on its own disk repair kinds of faults it was never trained on, better than a good plain script and without doing harm, and can it tell when a person is needed?

## Status

**Paused since December 28, 2026, while Pat reviews the plan.** The goal is approved and locked; the seven checkpoints are proposed. No model has been run and nothing has been spent. The latest state is in [`HANDOFF.md`](HANDOFF.md).

## Plan in short

```mermaid
flowchart LR
  A["Offline machine<br/>settings saved first"] --> B["Plain script<br/>usual fixes, no AI"]
  B -- still offline --> C["Small model<br/>writes ordinary commands"]
  C --> D["Filter<br/>only the frozen list"]
  D --> E["Checking program<br/>better: keep · not better: undo"]
  E -- still offline, up to 3 repairs --> C
  E -- online --> F["Big model<br/>gets a true report"]
  B -- online --> F
  C -- needs a person --> G["One clear request<br/>to the person"]
```
*Illustration of the design, not of a finished product.*

- **Order of work:** a plain script comes first. A small model is tried only on what the script leaves broken, and trained only if the untrained one isn't enough.
- **Test:** emulated Linux machines without any network, broken on purpose. The faults of the final test stay sealed until the end, and a program decides whether a machine is online again.
- **Pass marks, stop rules and budget:** [`plan/GOAL.md`](plan/GOAL.md). **How the test works:** [`plan/DESIGN.md`](plan/DESIGN.md).

## Checkpoints

1. [Can we trust the referee?](checkpoints/1-referee.md)
2. [Can the allowed commands repair these faults?](checkpoints/2-reach.md)
3. [Does the small model show any sign of life?](checkpoints/3-sign-of-life.md)
4. [Does a good script leave room for a model?](checkpoints/4-room.md)
5. [Does the small model beat the script plus luck?](checkpoints/5-script-plus-luck.md)
6. [Can it learn from its own successes?](checkpoints/6-learning.md) Only if 5 fails.
7. [Does it repair kinds of faults it was never trained on?](checkpoints/7-final-test.md)

How they depend on each other, and what the words mean: [`checkpoints/README.md`](checkpoints/README.md).

## How to continue

Read [`AGENTS.md`](AGENTS.md), then [`HANDOFF.md`](HANDOFF.md), then [`plan/GOAL.md`](plan/GOAL.md) and the page of the current checkpoint. The way of working is the [research skill](.claude/skills/research/SKILL.md).

## Layout

| Where | What |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Rules for agents, with the rules against drift |
| [`HANDOFF.md`](HANDOFF.md) | Where we are, what comes next, traps |
| [`plan/`](plan/) | `GOAL.md` and `DESIGN.md`, both locked. `approved-plan-2026-12-27.html` is the full plan as approved, with earlier work, data sets, prices and risks (download it and open it in a browser). `LOCKED.txt` lists the locked pages with their fingerprints |
| [`checkpoints/`](checkpoints/) | One page per research question |
| [`log/`](log/) | `journal.md`, `runs.md` and `decisions.md`. Only added to, never edited |
| [`work/`](work/) | [`DATA.md`](work/DATA.md): the data card, with what exists, where it lives, who may use it and what is missing. `bed/`: the test machines, filter, undo and checker, and how to run them. `checks/`: calculations of odds, and the program that draws the split of faults. `tools/`: the check on locked pages, which GitHub runs after every push |
| [`paper/`](paper/) | The manuscript, once there is one |
| [`.claude/skills/research/`](.claude/skills/research/SKILL.md) | Pat's research skill |

The test faults, the reviews and the detailed work log are private until the final test is done, so that they can't leak into a script, a prompt or a model. No licence has been chosen yet.
