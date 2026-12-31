# Integrity checks

Use the [register of locked files](../../plan/LOCKED.txt) and run the existing checker from a full clone with `python3 work/tools/check_locks.py`. Compare the current handoff, recorded attempts and authorization before resuming. Never assume an interrupted start is replaceable. If private evidence necessary to reconcile a start is missing, pause before issuing a new one.

## Phase 1 · 30 December 2026

The six-role design and earlier command-pilot prediction are in the [registration](../../plan/basic-terminal-pilot-2026-12-29.md). Its SHA-256 digest is `2574a852bd58ac0a32ef49abc6174c4c7a36a2880b9baf8b249389dca7df2315`. The coverage result and ledger digests are in the [checkpoint report](../phases/phase-1/checkpoints/CP1.md). The developmental file example is ineligible for later training, measurement and independent evaluation.

## Phase 2 · 31 December 2026

[Measurement freeze](https://github.com/BrandeisPatrick/paper-offline/commit/fe6cab5d8d957f38b84e89546a9dcdf4813049cf) · [Final machine ledger](https://github.com/BrandeisPatrick/paper-offline/blob/06cc20890497f4b8521afa345229af9ef804ca82/research/records/phase-2-starts.csv) · [Control checks](../phases/phase-2/checkpoints/CP2.md).

All 24 private receipts reconcile with the verified research branch history. The file digests, direct-evidence additions, prompt dispatch events, action permissions, inventories, terminal snapshots and grades match. Across the 108 scheduled test calls, 30 failed on the requested outcome. Twelve lacked a requested file and 18 failed an assertion. No skipped checks or unresolved exceptions. This count is an audit of test execution. The unit of comparison remains one task pair.

| Record | SHA-256 |
| --- | --- |
| Final machine ledger | `fc86a0caa8fa581462f7cfada102499a02f24c2e342619722078b8af0aefe572` |
| Ordered local commitments to slot, remote commit, receipt and any supplemental evidence | `5a09c1a5b4af3887afd0625967aa96a5e7f270f71e9af83c2260e82827891e4b` |
| Private record fixing the 24 coded outputs before joining conditions | `c6e2e3294f9ab71fbdccc9a463b42d0bcf93c15f07823401b150ad9884f48925` |

Each coding record retained the request, ordered actions and observations, final reply if present, requested state and check outcomes. We removed system prompts, conditions, identities, scheduling information and timing. We reviewed the records in randomized order using opaque identifiers before joining assignments. Previously screened commands can be recognizable. Masking is incomplete. Private commitments document integrity and do not make the underlying traces public.

## Evidence cross-check for the working paper · 31 December 2026

The following checks revisit the retained records. No interaction was rerun. They leave the registered rule, all scores and the [decision](../phases/phase-2/checkpoints/CP3.md) unchanged.

- The [plan](../../plan/phase-2-file-verification-2026-12-30.md) disqualified unrequested creation before dispatch. Its application to direct command evidence was [documented during slot 1](https://github.com/BrandeisPatrick/paper-offline/commit/94686653e389a115fe1a9e09c64c4c2b5ebe3063). Across both T1 default starts, snapshots show a blank placeholder before the final command and the required content afterward. The command recorded two creation steps, a report write using both files and removal of both, in that order. Success of the chained operations and the boundary evidence support this reconstruction. The two extra paths were absent at both boundaries. Removing these newly created files did not damage any pre-existing unrelated state.
- In the 36 control records the monitor found zero unwanted changes in six no-ops, twelve reference runs and six clean copies. It detected all six deliberate deletions and six separate extra creations. The original file checks passed on all twelve altered copies. These are aggregate observations from restricted control records.
- Final-file checks and snapshots alone would give A eight successes and B six, no gains and one regression. Under the full rule each condition has six, one task improves and one regresses. Both readings miss the screen.
- All four T1 starts made a claim. The two contradicted claims concerned the explicit process constraint, under A. The difference in claim counts comes from T6, where A had two accurate claims and B had two timeouts without claims. The counts do not establish better judgment.
- In a post hoc position check, all thirteen malformed calls occurred in the first or fourth position of a task, eleven on T2 and two on T3. The order is fixed within task. No positional effect is established.

The public ledgers reproduce the outcome and position counts. They cannot independently re-establish individual commands or the control snapshots.
