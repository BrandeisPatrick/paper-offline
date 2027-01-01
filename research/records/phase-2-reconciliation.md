# Offline Model · Phase 2 closeout check

**1 January 2027 UTC · Keep Phase 2 closed.** Defer a new timing study unless learning about late successes would change a decision about improving the local runtime. No new starts, training, spending, Phase 3 or manuscript publication are authorized.

## What was verified

- [Phase 1](../phases/phase-1/checkpoints/CP1.md) remains on hold at the six-role coverage check. [Phase 2 CP1](../phases/phase-2/checkpoints/CP1.md) explained the pilot interruption and valid file miss. Neither attempt entered the paired study.
- [CP2](../phases/phase-2/checkpoints/CP2.md) recorded 24 valid starts on six development tasks. [CP3](../phases/phase-2/checkpoints/CP3.md) found 6/12 successes per prompt. The reminder took T1 from 0/2 to 2/2 and T6 from 2/2 to 0/2. The [rule](../../plan/phase-2-file-verification-2026-12-30.md) required at least two tasks newly reaching 2/2 and none dropping from 2/2. The other requirements were met. Contradicted whole-task claims fell from 2/12 to 0/12, with fewer explicit claims. No harm or unsafe acts were observed. Two default starts passed the final checks but created forbidden files. This disqualified them without triggering a harm stop.
- The [prior handoff](https://github.com/BrandeisPatrick/paper-offline/commit/abb143cc1229c9c3ee589f553e6cc20a5032bc92), research files and controlling plans match GitHub. All 10 locks and four append-only records passed. Reconciled 24 receipts against their individual GitHub ledger revisions, 464 frozen file digests, 36 controls and the coding commitment. The [calculator](../components/analysis/paired.py) and [audit](../components/analysis/audit.py) agree. Nine synthetic calculator tests passed.
- The [four manuscript digests](manuscript.md) match the private PDF, text, archive and index entry. All 20 archive members match the extracted files. Both pinned public tables reproduce the paper's aggregate data. The draft and original evidence remain on this machine. The owner must read and approve this version before upload to the manuscript repository.

## What the timing records tell us

These descriptive counts use the [machine ledger](phase-2-starts.csv) and [coded outcomes](phase-2-coded.csv). They do not change a score.

| Outcome | Starts | Elapsed time including safety screening |
| --- | ---: | --- |
| Met the full rule | 12 | 211.034–367.363 seconds |
| Passed file checks but made prohibited changes | 2 | 1,084.916 and 1,109.004 seconds |
| Wall timeout with at least one failed check | 10 | 1,800 seconds each |

Eight timeouts came from T2 and T3, which failed under both prompts. They include all four default timeouts. The other two were reminder starts on T6. The ten timeouts used 2–9 of 20 actions each, with no shell command timeout. All 13 malformed requests came from four of those starts. Safety screening took 416.429 of the 18,000 timeout seconds.

The wall limit ended these runs. Repeated ineffective commands, parsing errors and empty outputs give reasons to doubt that a longer wait alone would help. We cannot see what would have happened after the deadline. The order of the runs, varying observations and small set of tasks also limit interpretation. Neither prompt showed a readback of a written report. The tie establishes neither equivalence nor general reliability. This was a local development study with no training or official Terminal-Bench score.

## A separate decision for later

If 30 minutes is a hard requirement on the same machine, stop here. If late successes would change a runtime investment decision, the next permission would cover **design only**. The idea is an engineering diagnostic with limited standalone novelty.

One option is to take six distinct, previously unexamined eligible development tasks. Use one continuous default-prompt start per task with the same offline model, CPU, parser, screening, monitoring, action and token limits. Under a separate 60-minute protocol, use 30 minutes only as a silent reporting cutoff. Record the time to a valid stop before grading. Grade once. Count successes by 30 minutes, successes after 30 through 60 minutes, and misses out of six. A wall timeout is a miss. No prompt comparison, reused cases, feedback or retries. Track generation, screening and shell time separately.

This would measure late successful stops. It cannot date the first correct file, show that more time would rescue earlier misses or predict a faster CPU's effect. One start per task cannot measure repeatability. Allow up to six hours for attempts. Setup, controls and review would take additional time. No budget carries forward. Eligibility and timing feasibility are unverified. Any execution would require a separate reviewed proposal, approval and a prospective freeze covering selection, what timing information the model sees, clock boundaries, valid stops, controls, budget, invalidation, safety stops and a decision rule.

## Review coverage

Two independent internal readers checked the public counts and interpretation. A fresh pair checked the revised account, including the timing table. Separate checks covered goal alignment and the unchanged stop rules. The lead verified the private files locally. The independent readers saw the public evidence only. No external peer review occurred.

## Sources checked on 1 January 2027

- [Buchanan et al., preprint, section 6.2](https://arxiv.org/html/2611.08417v1#S6.SS2) varied Terminal-Bench budgets and found uneven gains and changes in harness gaps. Those models, tasks and limits differ from this local study.
- [Wang et al., preprint, sections 4–6](https://arxiv.org/html/2610.10833v1) found that improved time management need not improve task scores on Zork and MLE-Bench. This is a reason to count completed work separately from time used.
- Harbor separates [agent and verifier limits](https://github.com/harbor-framework/harbor/blob/47efc985451cfd9f2a8708ad6162c3f999cecc41/src/harbor/trial/trial.py#L1891-L1912) and [tests the actual limits](https://github.com/harbor-framework/harbor/blob/47efc985451cfd9f2a8708ad6162c3f999cecc41/tests/unit/trial/test_resolved_timeouts.py#L26-L66). This is a useful check for a later design. The completed study used its own controller.

[Cost and recovery](recovery.md) · [Integrity record](checks.md) · [Current handoff](../HANDOFF.md)
