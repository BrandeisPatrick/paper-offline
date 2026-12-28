# Hand-off

**Written December 28, 2026, 15:55 New York time.** This page is rewritten at every hand-off; the history is in `log/`.

## Where we are

Checkpoints 1 (referee) and 2 (reach of the commands) are open, both free. No model has been run, nothing trained or rented, $0 spent. The test machines, filter and command list are done; the undo is built, with one retest open. The faults are written, and about one in five has had its full check; each full check takes about 25
minutes, and that is the bottleneck. Numbers: last lines of `log/runs.md`.

**PAUSED. Pat isn't sure about the decisions of the night to December 28 and has been reviewing all research projects since that day, 15:43.** Launch nothing, spend nothing, start no run, not even a free one. That night's "yes" to the checkpoints and to two changes of the goal is provisional
(`log/decisions.md`, last rows) and was not carried out.

## Next step

Wait until Pat has reviewed the decisions and says in their own words what stands. Then, if checkpoints 1 and 2 go on, in this order:
0. Read the end of `LOG.md` in the private data set: a few points about the test bed that the writers found and nobody has looked into. Each writer's `STATE.md` there says how to go on with the faults; only an agent in that role opens it.
1. Checkpoint 1: what its page lists under "Next". Meanwhile the checks of the faults go on, repairable kinds first.
2. Write the missing checks for person-needed kinds (design, section 6, point 5): no single allowed repair, no random pair of them and not the script may cure such a kind. `check_kind.py` has none of these yet.
3. Checkpoint 2: count the reach, then go on or ask Pat.

## Waiting for Pat

| Question | Where | Advice |
|---|---|---|
| Which decisions of that night stand? Everything below hangs on it | `log/decisions.md` | - |
| Go on with free checkpoints 1 and 2? | here | Yes |
| Are the seven checkpoints right? | `checkpoints/` | Yes |
| The rule for false alarms | `checkpoints/1-referee.md` | Yes |
| The first question in section 12 of the design | `plan/DESIGN.md` | Yes |
| May agents keep `main` up to date from now on, without asking each time? | here | Yes |

Not yet to be asked: the list of commands, because its reach isn't tested yet.

## What not to do

- Don't open the hidden faults if you are the main session or will write script, prompt or command list.
- Don't add commands to the list because of a fault you have seen. Don't draw the split before the reach is counted.
- Don't start the script, a model, a rental or another cloud session. More cloud machines were asked for once and not permitted.
- Don't push the private project folder's git history to this repository.

## Traps

- More machine pairs at once make every start several times slower. Always use `host/slot.sh`.
- The clock inside the test machines starts on December 28, 2026, noon UTC. Certificates and file dates are made to fit.
- A check can fail through the test bed and not through the fault. Twice a writer found a mistake in the bed; read the reason before throwing a kind out.
- The design speaks of about 8 look and 12 repair commands. The frozen list spells them out as 31 and 39 patterns.
- `work/bed/list/README.md` is part of the frozen list. Even a typo there turns the lock check red.
- Building the images from scratch is not tested from end to end. The ready-made disks in the private data set work.
- The disks made with the latest build recipe have not been started yet.

## What still runs

Nothing. No test machine, no agent, no scheduled task. `work/bed/` is the same code as the copy that was running, without the private tests.

## Access, by name only

| What | Name | Holds |
|---|---|---|
| This repository | `main` shows the current plan, `claude/stage-a` is the working branch | Everything public |
| Pat's private Hugging Face data set | `paper-offline-private` | Hidden faults (`hidden/`), ready disks (`work/`), reviews, detailed log, briefs for the agents. Start with `HANDOVER.md` there |
| Pat's Runpod account | needed from checkpoint 5 | Not in use |
| Pat's repository for manuscripts | `manuscripts` | Nothing from this project yet |

In Pat's cloud environment the keys for Hugging Face and Runpod are added on the way, so no agent handles them. Elsewhere, ask Pat.
