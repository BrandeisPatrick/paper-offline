# Hand-off

**Written December 28, 2026, 01:30 New York time.** This page is rewritten at every hand-off; the history is in `log/`.

## Where we are

Checkpoints 1 (referee) and 2 (reach of the commands) are open, both free. No model has been run, nothing trained or rented, $0 spent. The test machines, filter, undo and command list are done. The faults are written and being checked; each full check takes about 25
minutes, and that is the bottleneck. Numbers: last lines of `log/runs.md`.

**Pat's current order: launch nothing, spend nothing, start no new step.** Finishing what was already running and repairing pages is fine.

## Next step

Wait for Pat's answers. Then, in this order:
1. Finish the checks of the faults, repairable kinds first, and count the reach (`checkpoints/2-reach.md`).
2. Finish checkpoint 1: the cut-off undo on the server, cheats on Wi-Fi and server, a fresh agent that tries to fool the checker, then the counted runs.
3. Write the one missing check for person-needed kinds: random pairs of allowed commands must not cure them (design, section 6, point 5).

## Waiting for Pat

| Question | Where | Advice |
|---|---|---|
| Finish the free stage, or pause everything? | here | Finish it |
| Are the seven checkpoints right? | `checkpoints/` | Yes |
| The rule for false alarms | `checkpoints/1-referee.md` | Yes |
| May damaged certificates or client settings be brought back to healthy? | `checkpoints/1-referee.md` | Yes |
| May this branch become `main`? Until then `main` shows the first version only | here | Yes |

Not yet to be asked: the list of commands, because its reach isn't tested yet.

## What not to do

- Don't open the hidden faults if you are the main session or will write script, prompt or command list.
- Don't add commands to the list because of a fault you have seen. Don't draw the split before the reach is counted.
- Don't start the script, a model, a rental or another cloud session. More cloud machines were asked for once and not permitted.
- Don't push the private project folder's git history to this repository.

## Traps

- More machine pairs at once make every start several times slower. Always use `host/slot.sh`; five slots is the most this machine carried.
- The clock inside the test machines starts on December 28, 2026, noon UTC. Certificates and file dates are made to fit.
- A check can fail through the test bed and not through the fault. Twice a writer found a mistake in the bed; read the reason before throwing a kind out.
- `work/bed/list/README.md` is part of the frozen list. Even a typo there turns the lock check red.
- Building the images from scratch is not tested from end to end. The ready-made disks in the private data set work.
- The disks made with the latest build recipe have not been started yet; that run is queued.

## What still runs

Only in the cloud session that wrote this page, on its own machine. If that session is gone, so are these:
- Three agents who check their faults, until 05:30 New York time on December 28 at the latest. Results are saved to the private data set about every hour.
- Two queued runs of the main session: undo cut off on the server, start of the newest disks.
- A scheduled task, "Offline helper: hourly night check", that wakes that session every hour. It must be deleted on December 28 at 10:00 New York time.

Until these end, the running copy of the test bed is in that session's private folder; `work/bed/` here is the same code without the private tests.

## Access, by name only

| What | Name | Holds |
|---|---|---|
| This repository, working branch | `claude/stage-a` | Everything public |
| Pat's private Hugging Face data set | `paper-offline-private` | Hidden faults (`hidden/`), ready disks (`work/`), reviews, detailed log, briefs for the agents. Start with `HANDOVER.md` there |
| Pat's Runpod account | needed from checkpoint 5 | Not in use. $300 is the limit for all of Pat's projects together |
| Pat's repository for manuscripts | `manuscripts` | Nothing from this project yet |

In Pat's cloud environment the keys for Hugging Face and Runpod are added on the way, so no agent handles them. Elsewhere, ask Pat.
