# 2. Can the allowed commands repair these faults?

**Status:** proposed, December 28, 2026. The work was approved as part of stage A and is under way. **Cost:** $0. **Today the weakest point of the project.**

## Question
Can anyone reach the goal with this list of commands?

## Prediction
About 8 of 47 repairable kinds are out of reach, and 3 or 4 of the 20 final ones. *Not a blind guess: it repeats what the writers of the faults think.*

## Test
For every kind, a known repair goes through the same filter, undo rules, 20 steps and 3 repair tries as the helper. The number out of reach is counted over all kinds first. Then a program draws build, gate and final kinds and prints how many are out of
reach in each group (`split.py` doesn't print this yet).

## Pass rule
- Before the draw: at most 3 of all repairable kinds out of reach (new; from 4 on, two or more in the final test are likelier than not).
- After the draw: at least 20 repairable and 10 person-needed final kinds, and at most 1 of the 20 out of reach (goal).
- **Go** if both hold. **Ask Pat** if not. After the draw nothing is added and nothing is drawn again, so with 2 or more Pat can only accept the lower odds or stop. With 3 out of reach in all, that still happens in 39% of draws.

| Final kinds out of reach | Best possible score | Odds of success rules 1 and 2 for a helper that repairs 90% of the rest (best rival: 55%) |
|---|---|---|
| 0 | 100% | 99% |
| 2 | 90% | 82% |
| 3 | 85% | 43% |
| 4 | 80% | 2% |
| 5 | 75% | 0%; even a perfect helper fails |

A helper that repairs 65%, nearer to the guess in 7, has about 4% at best.

**Pat's choice before the draw, if 4 or more are out of reach:**
- **(a) Keep the list.** Strictest. Likely a miss that says more about the list than about the model.
- **(b) One more blind round (advice).** A new agent who has seen no fault, and is told only that about one in six known repairs couldn't be written, may add commands. The list is frozen again, checkpoint 1 is repeated for the new commands, and every kind is checked
  again, also those that need a person. The fingerprint of the faults is recorded only after that, so nobody can know the draw beforehand. The reach of both lists is published. This departs from the design and needs a new version of it. It may not help. If 4 or more are
  still out of reach, Pat chooses between (a) and (c).
- **(c) Test only kinds within reach,** with the list's reach as a second headline number. Shows the model's skill most clearly, but it changes the data that count, so it needs version 2 of the goal; the claim is smaller, and at least one more kind must be written.
- Ruled out: adding commands after looking at a fault. Learning from build kinds wouldn't help, because the design makes every final kind need a different repair.

## Result
Not complete. The number out of reach is the writers' estimate, not yet tested for every kind. Counts so far: `log/runs.md`.

## Decision
None yet.

## Next
Finish the checks of the kinds, repairable ones first. Count the reach. Then go on or ask Pat.

**Why before 3:** kinds out of reach count as misses for everybody, so they cap every later score.
