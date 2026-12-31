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
