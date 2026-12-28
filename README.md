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

| Open | To find |
|---|---|
| [`HANDOFF.md`](HANDOFF.md) | **Start here to go on with the work:** where we are, the next step, traps |
| [`AGENTS.md`](AGENTS.md) | The rules, and the rules against drift |
| [`plan/goal/`](plan/goal/) | The locked goal, pass marks and stop rules. The highest version counts |
| [`plan/design/`](plan/design/) | How the test works. The highest version counts. In its text and in the code, `GOAL.md` means the goal above and `DESIGN.md` this design |
| [`plan/approved-plan-2026-12-27.html`](plan/approved-plan-2026-12-27.html) | The full plan as approved, with earlier work, data sets, prices and risks. Download it and open it in a browser |
| [`checkpoints/`](checkpoints/) | The research questions in order, one page each |
| [`log/`](log/) | Journal, runs and decisions. Only added to, never edited. `log/old/` keeps replaced pages |
| [`work/bed/`](work/bed/) | The test machines, filter, undo and checker, and how to run them |
| [`work/checks/`](work/checks/) | Calculations of odds, and the program that draws the split of faults |
| [`paper/`](paper/) | The manuscript, once there is one |

The test faults, the reviews and the detailed work log are private until the final test is done, so that they can't leak into a script, a prompt or a model. No licence has been chosen yet.
