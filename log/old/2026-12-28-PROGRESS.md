# Progress

Last update: December 28, 2026, 00:50 New York time. Stage A ($0) is under way. Stages B, C and D are not approved. Spent so far: $0.

**Pat's latest word (December 28, 00:40):** don't launch; update the repository so that any agent can pick the work up. So no new step and no new agent role starts until Pat answers.
Still fine without asking: finishing the fault checks that were running, fixing errors in the test bed, and keeping these pages up to date (commit and push to `claude/stage-a`).

## Where each step of stage A stands

| Step | State | Evidence |
|---|---|---|
| Emulated machine pair, wired and Wi-Fi | Done | Start to online in 51 s with one pair, 1.3 s to restore a saved state. Wi-Fi: 25 of 25 checks, access point in the other machine |
| Test design | Done | `bed/DESIGN.md`. Two fresh critics, three rounds: "build it after the critical fixes"; the fixes are in |
| Command list | **Frozen** Dec 27, 23:00 | `bed/list/FROZEN.txt`. Written by an agent that had seen no fault |
| Filter | Done, attacked once | 83 bad lines, 0 let through; 20 good lines, 0 refused |
| Undo | Works, last test open | About 75 runs over all repair patterns: every one taken back. Cut off in the middle of a repair: 5 of 6 on the laptop came back by themselves; the one bug is fixed, its retest is queued |
| Checker | Works on the wired laptop | 14 cheats, all caught; the honest repair accepted. Not yet run on Wi-Fi and server. A fresh agent has not yet tried to fool it |
| Faults | Written, checks running | 63 kinds written (45 repairable, 18 for a person) and 5 kinds of false alarm. **Only 4 check runs have passed so far**, because one takes about 25 minutes. Needed: 40 and 16 |
| Fingerprint and split | Program ready, not drawn | `checks/split.py`, tried on made-up catalogues. Needs the checked faults |
| Strong script, prompt | Not started | Brief is written. Waits for the split and for Pat |
| Rivals without AI | Code ready, tried once | Ran to the end on one toy case |
| Critics on the first results | Not started | |

## What to know before going on

- **A question for Pat is coming.** The frozen list probably can't express the repair for about 8 of the 45 repairable kinds (writers' estimate, being tested). `GOAL.md` says: if two or more of the final kinds
  can't be repaired with it, ask Pat before any model runs. They count as misses.
- **The processor is the bottleneck.** Three to five machine pairs at once on 4 cores; a pair uses about 2 to 2.7 GB of memory (its limit is 3.5 GB). One try takes 4 to 7 minutes in real time; the stop rule is 10.
- `bed/host/slot.sh` must be used for every run. More pairs at once make every start several times slower.
- One rule for passing kinds is still to be written: random pairs of allowed commands must not cure a person-needed kind (`bed/DESIGN.md`, section 6, point 5).

## Failures and dead ends

- An access point inside the broken machine was rejected, because a helper could see or break it. The access point now runs in the other machine.
- The first undo took 76 s because it read the whole machine a dozen times. Now 5 to 25 s.
- The rule "no trace of the break" matched the word fault inside "default", and the client was started without `/etc/environment`. Both were found by a fault writer and fixed on December 27, 23:20 to 23:40.
- Trying other processor models and clocks to make the start cheaper gave no gain when repeated (98 against 102 s of processor time).

- A fresh agent read these pages on December 28 and found two errors in the code, both fixed: the draw could have let person-needed kinds of a "final only" family into the build group;
  and disks built after December 28, noon UTC, would have had certificates that are not valid yet on the machines' fixed clock.

## Next steps, in this order

1. Finish the checks of the faults, repairable kinds first.
2. Retest: cut off in the middle of a repair (server and laptop); cheat tests on Wi-Fi and server; let a fresh agent try to fool the checker.
3. Write the missing rule for person-needed kinds. Record the fingerprint of the sealed faults, then draw the split.
4. After Pat's word: let a separate agent write the strong script and the prompt from the build kinds. Run the rivals without AI on the gate kinds.
5. Two fresh critics on the first results. Then ask Pat for the $15 of stage B.
