# 3. Does the small model show any sign of life?

**Status:** proposed, December 28, 2026. Not started. **Needs Pat's yes:** first run of a model. **Cost:** $0, on the processor of the test machine.

## Question
Can a model work through our filter at all? Asked before a dollar is spent, and while the prompt may still be changed.

## Prediction
Qwen3-4B alone solves about a quarter of the cases, random commands about a tenth.

## Test
Qwen3-4B-Instruct-2507 alone, without the script, against random allowed commands. The prompt is tuned on the build kinds, at most three rounds (plan), by the agent who writes the script, not by the main session. Then one last look at four fresh cases of each
build kind within reach.

## Pass rule
On the fresh cases at least 10 points above random commands (new). This is a screen, not a proof: a model at the predicted level passes about 7 times in 10, one no better than random about 2 in 10.

- **Go** if it holds.
- **If not, ask Pat** for about $1.50, part of the $15, to let a 31B model (Gemma 4) try the same cases. If it passes, the small model is the limit, and Pat chooses between stopping and going on to 4. If it fails too, no model can use our set-up, and the
  advice is to stop the model part and report test and script.

## Result
Empty until run.

## Decision
None yet.

## Next
Waits for 2 and for Pat.

**Why before 4:** checkpoint 4 opens the gate kinds. After that, prompt and output may not change any more.
**Weak spot it exposes:** the small model itself is the likeliest reason for a miss. The approved plan would have noticed that only after paying.
