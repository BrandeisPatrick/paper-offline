# Hand-off

> **[Current terminal study handoff](research/HANDOFF.md)** · Earlier repair study below. Its instructions remain paused.

**Written December 28, 2026, 17:44 New York time.** This page is rewritten at every hand-off; the history is in `log/`.

## Where we are

Checkpoints 1 (referee) and 2 (reach of the commands) are open, both free. No model has been run, nothing trained or rented, $0 spent. The test machines, filter and command list are done; the undo is built, with one retest open. The faults are written, and about one in five has had its full check; each full check takes about 25
minutes, and that is the bottleneck. Numbers: last lines of `log/runs.md`.

**PAUSED. Pat isn't sure about the decisions of the night to December 28 and has been reviewing all research projects since that day, 15:43.** Launch nothing, spend nothing, start no run, not even a free one. That night's "yes" to the checkpoints and to two changes of the goal is provisional
(`log/decisions.md`, last rows) and was not carried out.

## Next step

**First: go through the review with Pat.** Pat hands this project to a new agent for that. Read `AGENTS.md`, this page, `plan/GOAL.md` and `checkpoints/`, then ask Pat for the open decisions below, one after the other. Write each answer into `log/decisions.md`, in Pat's own words if it is short and holds nothing private. Start nothing before that.

If checkpoints 1 and 2 go on afterwards, in this order:

1. Read the end of `LOG.md` in the private data set: a few points about the test bed that the writers found and nobody has looked into. How to go on with the faults, across all writers, stands in `hidden/README.md` there; only an agent in the role of a writer opens it.
2. Checkpoint 1: what its page lists under "Next". Meanwhile the checks of the faults go on, repairable kinds first.
3. Write the missing checks for person-needed kinds (design, section 6, point 5): no single allowed repair, no random pair of them and not the script may cure such a kind. `check_kind.py` has none of these yet.
4. Put the collection of faults in order, in the role of a writer: better sources for 19 kinds, a decision on 4 groups that look like the same fault twice, the missing lists of facts. Without this the design's 40 repairable and 16 person-needed kinds aren't reached (`work/DATA.md`, "What is missing").
5. Checkpoint 2: count the reach, then go on or ask Pat.

## Open decisions, all Pat's

| Question | Where | Advice |
|---|---|---|
| Go on with the project at all? The guess is that the small model repairs 55 to 65% and misses the mark of 75% | `plan/GOAL.md`, `checkpoints/7-final-test.md` | Yes for the two free checkpoints. They show cheaply whether the paid part is worth it |
| Are the seven checkpoints right? | `checkpoints/` | Yes |
| Replay a possible false alarm before counting it as harm? Becomes version 2 of the goal | `checkpoints/1-referee.md` | Yes |
| May the helper bring damaged certificates or client settings back to their healthy state? Becomes version 2 of the goal | `plan/DESIGN.md`, section 12, first question | Yes |
| Finish free checkpoints 1 and 2, or stay paused? | here | Finish them, and repair the collection of faults on the way |
| Which base model? None could be shown to be free of Claude output in its own training; Anthropic names the family of the best-scoring one, Qwen3.5 | `work/DATA.md`, "Allowed use" | Stay with Qwen3-4B-Instruct-2507: its family isn't named. Needed before checkpoint 3 |
| The public pages hint at the hidden faults: the approved plan lists the ten families with their counts, and the design names one group: damaged certificates and client settings. Leave it, or take it out, which means rewriting the history? | `plan/approved-plan-2026-12-27.html`, `plan/DESIGN.md` | Leave it. The hints are broad, and whoever writes the script never opens this repository |
| May agents keep `main` up to date without asking each time? Pat allowed it once so far, for the data card, the hand-off and the logs | here | Yes |

Not yet to be asked: the list of commands, because its reach isn't tested yet.

## Contradictions found, not settled

A fresh agent found these on December 28. Settle each when its step comes; where the design would change, ask Pat.

- **Person-needed kinds and the strong script.** The design (section 6, point 5) wants every such kind tested against our strong script before the split is drawn. But the script is written after the draw, from the build kinds. Proposal: test the other two conditions before the draw, and the script on the build and gate kinds once it is frozen. What happens with a final kind that the script cures must be decided before the draw.
- **The one person-needed kind that passed** was checked without those three tests. It doesn't count as finished.
- **Damaged certificates and client settings.** The design (section 3) and `work/bed/host/check.py` already let the helper restore them, while the goal says "untouched". If Pat says no, both must change.
- **The draw** doesn't yet print the reach per group or split twin pairs, which checkpoint 2 and the design ask for. Add it to `work/checks/split.py` before the draw, because the draw is done once.
- **After a version 2 of the goal** earlier results are only hints. Propose to Pat, together with the new version, which of the 14 checked kinds must be checked again.

## What not to do

- Don't open the hidden faults if you are the main session or will write script, prompt or command list.
- Don't add commands to the list because of a fault you have seen. Don't draw the split before the reach is counted.
- Don't start the script, a model, a rental or another cloud session. More cloud machines were asked for once and not permitted.
- Don't push the private project folder's git history to this repository. One repository for this project; private files go to the private data set, and nothing there is made public.

## Traps

- More machine pairs at once make every start several times slower. Always use `host/slot.sh`.
- The clock inside the test machines starts on December 28, 2026, noon UTC. Certificates and file dates are made to fit.
- A check can fail through the test bed and not through the fault. Twice a writer found a mistake in the bed; read the reason before throwing a kind out.
- The design speaks of about 8 look and 12 repair commands. The frozen list spells them out as 31 and 39 patterns.
- `work/bed/list/README.md` is part of the frozen list. Even a typo there turns the lock check red.
- Building the images from scratch is not tested from end to end. The ready-made disks in the private data set work.
- Go on with the older set of disks, so that all kinds are checked on the same one. The newest set has never been started; before any use it needs a healthy machine that stays online in all three forms. `work/DATA.md` tells them apart.
- `work/bed/list/README.md` says that four helper commands don't exist yet. They do, in `target/gate.py`. That page is locked, so it stays.
- The design speaks of one writer of faults. Three did the work, in separate folders.

## What still runs

Nothing. No test machine, no agent, no scheduled task. `work/bed/` is the same code as the copy that was running, without the private tests.

## Access, by name only

| What | Name | Holds |
|---|---|---|
| This repository | `main` shows the current plan, `claude/stage-a` is the working branch | Everything public |
| Pat's private Hugging Face data set | `paper-offline-private` | Curated hand-over data: sources, results, sealed faults, ready disks, reviews, log. Data card with sizes, checksums and what is missing: `work/DATA.md`. Start with `README.md` and `HANDOVER.md` there |
| Pat's Runpod account | needed from checkpoint 5 | Not in use |
| Pat's repository for manuscripts | `manuscripts` | Nothing from this project yet |

In Pat's cloud environment the keys for Hugging Face and Runpod are added on the way, so no agent handles them. Elsewhere, ask Pat.
