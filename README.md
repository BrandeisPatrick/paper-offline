# Offline helper

Can a small language model, already on the disk of a Linux machine that has lost its internet, find out what is wrong, repair
the connection, have a program check it, and hand over to a big model with a short, true report? And does it do that better
than a good plain script, on kinds of faults it has never seen?

**State, December 27, 2026:** a proposal, waiting for the owner's approval. Nothing has been trained, rented or measured.

| Where | What |
|---|---|
| `plan/index.html` | The plan, one page first and details below. Download it and open it in a browser |
| `GOAL_DRAFT.md` | The proposed goal, pass marks and stop rules. Not approved yet |
| `checks/pass_odds.py` | Simulation behind the odds of passing. Its output is in `checks/pass_odds_output.txt` |

**Not here:** the list of test faults, the reviews and the work log. The faults stay private until the test is done, so that
they can't leak into a script, a prompt or a model.

**Rules of the project:** nothing made by Claude may teach a model here. Broken machines exist only as throwaway virtual
machines. No real passwords or keys are used or stored.

No licence has been chosen yet.
