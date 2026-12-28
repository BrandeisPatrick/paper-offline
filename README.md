# Offline helper

Can a small language model, already on the disk of a Linux machine that has lost its internet, find out what is wrong, repair the connection, have a program check it,
and hand over to a big model with a short, true report? And does it do that better than a good plain script, on kinds of faults it has never seen?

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

**State on December 28, 2026:** the goal is locked and stage A of four is under way, at no cost. No model has been run, nothing has been trained or rented.

## Start here

| If you want to know | Read |
|---|---|
| How to pick this project up, and the rules you must follow | [`AGENTS.md`](AGENTS.md) |
| Where things stand today, what works, what failed, what is next | [`PROGRESS.md`](PROGRESS.md) |
| The plan, stage by stage, with cost and approval | [`PLAN.md`](PLAN.md) |
| The locked goal, pass marks and stop rules | [`GOAL.md`](GOAL.md) |
| How the test works, in detail | [`bed/DESIGN.md`](bed/DESIGN.md) |
| How to run the test machines | [`bed/README.md`](bed/README.md) |

| Folder | What is in it |
|---|---|
| `bed/` | The test bed: a pair of emulated machines in a container without network, with filter, undo and checker |
| `bed/list/` | The only commands a helper may use. Frozen before any fault was written; fingerprint in `bed/list/FROZEN.txt` |
| `checks/` | Simulation behind the odds of passing; the program that draws the split of fault kinds |
| `plan/index.html` | The full approved plan as a web page, with earlier work, data sets, prices and risks. Download it and open it in a browser |

**Not here:** the test faults, the reviews and the work log. The faults stay private until the final test is done, so that they can't leak into a script, a prompt or a model.

No licence has been chosen yet.
