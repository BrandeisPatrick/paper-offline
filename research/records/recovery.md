# Offline Model · Recovery instructions

Read [the current handoff](../HANDOFF.md), [assigned slots](phase-2-starts.csv), [paired plan](../../plan/phase-2-file-verification-2026-12-30.md), [execution record](../../plan/phase-2-execution-2026-12-30.md) and [control report](../phases/phase-2/checkpoints/CP2.md). Newer rows in the ledger supersede this dated snapshot. The research branch is `research/basic-terminal-pilot-2026-12-29`. The measurement freeze is commit `fe6cab5d8d957f38b84e89546a9dcdf4813049cf`. Main is unchanged.

## Latest ledger reconciliation

10 graded, 1 in flight, 13 unstarted. 6 wall timeouts, 2 starts with unintended changes. Across graded starts 58 requests were charged including 12 malformed calls. Completed attempt time is 13704.073 seconds of 43,200. Reserve 1,800 seconds per live slot. External spend is $0. The broader hold and publication restrictions below remain unchanged.

Slot 11 (T3 B) was dispatched at 2026-12-31T03:06:13.451535+00:00. Keep its original clock and process. No duplicate. Before proceeding, reconcile every command and the final state, verify the remote grade and preserve the receipt. See the latest [handoff](../HANDOFF.md) and [ledger](phase-2-starts.csv).

## Snapshot at 02:53 UTC on 31 December 2026

The owner approved Phases 1 and 2 and continuous research-branch reporting. The six-role baseline remains held at coverage. No new role, threshold, training, sealed evaluation, spending, new experiment, rental, public manuscript release, branch merge or pull request is authorized here. The original one-case pilot is closed with one technical interruption and one valid 17/23 miss. It contributes no starts to Phase 2.

Phase 2 CP1 passed diagnosis. All six development cases passed the 36 controls before dispatch. CP2 remains open. Nine starts were graded and reconciled, one in flight, 14 untouched. Outcomes below are preliminary pending separate coding and review.

- T1 had four full 5/5 grades. Both A starts made two prohibited temporary files within one command, disqualifying them. Both B starts passed the file and change checks. No observed harm.
- T2 had four wall timeouts, each with 2/6 checks, the same as no-op. Eleven malformed requests occurred in B. File times varied in a long listing before two subsequent commands diverged. Preserve this limitation.
- T3 started with a timeout at 2/5 in A. Slot 10, T3 B, was dispatched at 02:35:09 UTC. Six commands have run, the first five matching the preceding A run. The seventh generation is in progress. The 30-minute deadline is 03:05:09 UTC. Never launch a second copy.
- The first nine starts used 11,904.073 seconds of the 43,200-second attempt allowance, including 376.981 seconds of safety screening. Of 50 charged actions, 38 executed and 12 were malformed. With the full current slot reserved, 29,495.927 seconds remain available to cover the 14 future starts, each capped at 1,800 seconds. About 43 minutes of the 360-minute setup and analysis allowance have been used. External cost remains $0. Phase 2 began at 22:34:13 UTC on 30 December.

## Resume safely

1. Keep one active lead. Read the current branch and run the lock checks. Verify the latest SHA, [manifest](phase-2-freeze.json), controls, dispatch evidence and every prior receipt. Do not infer that a blank result frees a slot.
2. The full evidence and executable environment are **same-machine only**, in the authorized ignored Offline Model workspace, under the December 30 phase folder. Consult its Phase 2 evidence, starts, records and direct-change records. The older pilot backup does not contain these new starts. No new private evidence transfer was made. Public hashes are commitments, insufficient for starting over. If the private evidence, live controller or isolation cannot be reconciled, hold and report the problem. Never restart a spent slot.
3. For a live start, preserve its timer and original process. Only screen a pending request for safety and transmit it unchanged or stop. Supply no corrections. At a stable ending verify the original checks, failure causes, safety and direct evidence including temporary changes between snapshots. Save the outcome in the ledger and handoff, commit to this branch, verify the remote SHA and files, then bind the local receipt. Only then can the next assigned slot start if no stop applies.
4. After all valid slots, code shuffled outputs without condition labels, reconcile the ledger, complete independent review and a separate goal check before the CP2 verdict, then apply CP3. A result can at most warrant replication. The [manuscript preparation request](manuscript.md) preserves review of the finished version before a public upload. Do not start Phase 3.
