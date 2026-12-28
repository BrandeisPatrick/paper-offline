# 6. Can it learn from its own successes?

**Status:** proposed, December 28, 2026. Only after a miss in 5. **Needs Pat's yes:** who may write training faults, checker and prompt (asking Anthropic takes time, so ask during 5), and up to $32 for training. The check before it is part of the $15.

## Question
Does training have anything to work with, and does it carry over to other kinds?

## Prediction
A coin toss for the check. Trained, it gains on familiar repairs and little on new ones.

## Test
Eight tries per build case against eight tries of random commands. After Pat's yes: two rounds of training on the model's own confirmed repairs, three repeats, tested on the gate kinds.

## Pass rule
- Check: at least 15 points above random and at least 30% of cases solved (plan).
- Training: at least 5 points better on the gate kinds, all three repeats up (plan).
- Then the goal's stop rule: if the helper, which is the middle one of the three trained repeats or else the untrained model, is still under 10 points above the best rival, **stop and report**. The final test stays closed. (The approved plan would still have opened it; the goal says stop, and the goal wins.) Otherwise **go to 7**.

## Result
Empty until run.

## Decision
None yet.

## Next
Waits for 5 and for Pat.

**Weak spot it exposes:** nothing to learn from. A model that solves a case one time in twenty has no success in eight tries two times out of three.
