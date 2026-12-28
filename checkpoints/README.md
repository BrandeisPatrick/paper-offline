# Checkpoints

**All seven are proposed. Pat has not approved them yet.** Two independent critics read three versions and back the third. Once Pat approves a page, its rules are locked in `plan/LOCKED.txt`.

```mermaid
flowchart LR
  c1["1 Can we trust<br/>the referee?"] --> c2["2 Can the commands<br/>repair the faults?"] --> c3["3 Any sign<br/>of life?"] --> c4["4 Room above<br/>a good script?"] --> c5["5 Better than<br/>script plus luck?"]
  c5 -- yes --> c7["7 Faults never<br/>trained on?"]
  c5 -- no --> c6["6 Can it learn from<br/>its own successes?"] -- 10 points ahead --> c7
  c6 -- still under 10 --> stop["Stop and report"]
```

An answer is worth something only if the ones before it hold. The free questions come first, because each can end or change the paid part.

**Words.** *Kind*: one sort of fault. *Case*: one drawn version of a kind. *Build* kinds are for practice. *Gate* kinds are hidden from whoever writes script and prompt, and decide whether to go on. *Final* kinds stay sealed until 7. *Out of reach*: the
frozen list of allowed commands has no repair for it. *Rival*: anything without AI that the model has to beat.

**Marks on rules.** *Goal*: locked in `plan/GOAL.md`. *Plan*: from the approved plan. *New*: proposed on the page. Rules marked *goal* are repeated for reading; if they differ, the goal counts. Predictions are guesses. Those in 3 to 7 were
written before any run, those in 1 and 2 after part of the evidence, as the pages say. Odds come from `work/checks/checkpoint_odds.py`; they are calculated from assumed
rates, not measured.

**Limits on trying again.** "Change" has a fixed number of rounds on each page. The gate kinds are used three times at most: rivals, untrained models, trained model.
