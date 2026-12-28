# Plan

Approved by Pat on December 27, 2026: the goal, and stage A at $0. This page is the short, current version. The full text with sources is in `plan/index.html`; the binding numbers are in `GOAL.md`.

**Question.** When a Linux machine loses its internet, can a small model on its own disk repair kinds of faults it was never trained on, better than a good plain script and without
doing harm, and can it tell when a person is needed?

**Idea.** The script goes first. The model only gets what the script leaves. It writes ordinary command lines, a program lets through only a frozen list, and a checking program
outside the model decides what counts as better, what is undone and when the machine is online.

## Stages

```mermaid
flowchart LR
  A["A · Test bed, faults, script<br/>$0 · approved"] --> Q{"Best rival without AI<br/>fixes 70% or more?"}
  Q -- yes --> P["Ask Pat"]
  Q -- no --> B["B · Untrained models<br/>up to $15"]
  B -- meets the bar --> D["D · Final test, paper<br/>up to $13"]
  B -- misses --> T["Training check, ask Pat"]
  T --> C["C · Training<br/>up to $32"]
  C --> D
```

| Stage | What happens | Most it can cost | Approval |
|---|---|---|---|
| A | Test machines, checker, undo, command list, faults, strong script, rivals without AI on the gate kinds | $0 | **Yes** |
| B | Untrained models on the gate kinds: Qwen3-4B-Instruct-2507 as the helper, a few others for comparison | $15 | Not yet, ask |
| C | Only if B misses the bar and the training check passes: light training (LoRA) on the model's own runs, confirmed by the program | $32 | Not yet, ask. Also needs Pat's ruling on who may write training faults, checker and prompt |
| D | The sealed final test, opened once. Then the paper | $13 | Not yet, ask |

At most $60 of Pat's $300 Runpod limit, which covers all of Pat's research projects together.

## The test in short

| | Repairable kinds | Person-needed kinds | Used for |
|---|---|---|---|
| Build | 10 | 3 | Writing and tuning the script and the prompt |
| Gate | 10 | 3 | Deciding whether to go on. Hidden from whoever writes the script and the prompt |
| Final | 20 | 10 | The result. Sealed, opened once, with 20 healthy machines: 200 cases, two tries each |

- A program draws the split with a random number that nobody can know beforehand (`checks/split.py`). At least 10 of the 20 final kinds come from families used nowhere else.
- "Fixed" means five checks: a real secure connection confirmed by the server outside; it lasts for 60 seconds and over a restart; the big model's client gets an answer; the report is true; nothing else was touched.
- **Pass, all together:** at least 75% of repairable faults fixed; at least 10 points above the best rival without AI; no machine left worse; at least 80% right when a person is needed and at most 10%
  wrongly given up; at least 19 of 20 healthy machines left alone.
- **Rivals without AI:** do nothing, restart, a public repair script, our strong script, the script plus random allowed commands, the script plus every allowed command.

## Steps of stage A

1. Two emulated machines that start, pause, save, restore and restart together. Wired and Wi-Fi.
2. The list of allowed commands, written by an agent that has seen no fault. Then frozen.
3. Filter, undo, checker. Tests: do and undo every command; cheats that the checker must catch.
4. Faults, written by separate agents, each with a public report by a real person, and each checked by `bed/host/check_kind.py`.
5. Fingerprint of the sealed faults, then the draw into build, gate and final.
6. The strong script and the model's prompt, written by another agent from the build kinds and public guides only.
7. Rivals without AI on the gate kinds. Two fresh critics check the first results. Then ask Pat for stage B.

Where each step stands: `PROGRESS.md`.
