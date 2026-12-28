# 7. Does it repair kinds of faults it was never trained on?

**Status:** proposed, December 28, 2026. Not started. **Needs Pat's yes:** opening the final test, and up to $13.

## Question
The question of the paper. "Never trained on" covers our training, script and prompt. The base model may have read public reports of such faults, and the paper will say so.

## Prediction
55 to 65% repaired, no harm: a miss of the 75%.

## Test
- **Before opening:** a frozen program works out the odds from the measured scores, shown as a range. One candidate is named. Fingerprints of model, prompt, script, list, checker and faults are published. If the middle of the range is under one in three, the
  advice is not to open; Pat decides (new).
- The sealed 200 cases, twice.
- **Before publishing:** a fresh agent repeats 20 tries, drawn by a program, on a new machine from the published files; at least 16 must end the same (new). A last search for newer work. If either fails, the claims shrink.

## Pass rule
The five success rules in the goal version that counts when the test is sealed, nothing else. Pass or miss, both are reported. No second candidate, no second opening.

## Result
Empty until run.

## Decision
None yet.

## Next
Waits for 5 or 6 and for Pat.

**Weak spot it exposes:** success that came only from repairs like those in the build kinds, so both groups are shown apart. And shared habits: list, faults, script and checker all come from Claude.
