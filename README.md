# Offline helper

Can a small language model, already on the disk of a Linux machine that has lost its internet, find out what is wrong, repair
the connection, have a program check it, and hand over to a big model with a short, true report? And does it do that better
than a good plain script, on kinds of faults it has never seen?

**State, December 27, 2026:** the goal is approved and locked. The first step is under way: test machines, checker, undo, faults and a
plain script, all at no cost. Nothing has been trained or rented, and no model has been run.

| Where | What |
|---|---|
| `plan/index.html` | The plan, one page first and details below. Download it and open it in a browser |
| `GOAL.md` | The locked goal, pass marks and stop rules |
| `bed/` | The test bed: a pair of emulated machines in a container without network. `bed/DESIGN.md` has the rules of the test |
| `bed/list/` | The only commands a helper may use. Frozen before any fault was written; fingerprint in `bed/list/FROZEN.txt` |
| `checks/split.py` | Draws which kinds of fault go to build, gate and final test |
| `checks/pass_odds.py` | Simulation behind the odds of passing. Its output is in `checks/pass_odds_output.txt` |

**Not here:** the list of test faults, the reviews and the work log. The faults stay private until the test is done, so that
they can't leak into a script, a prompt or a model.

**Rules of the project:** nothing made by Claude may teach a model here. Broken machines exist only as throwaway virtual
machines. No real passwords or keys are used or stored.

No licence has been chosen yet.
