# Phase 2 · Execution record

This implements the [registered paired test](phase-2-file-verification-2026-12-30.md). The unchanged prediction, success rule and stop conditions there govern any discrepancy. Only six development tasks and 24 starts are in scope. The study can recommend independent replication. It cannot establish reliable Linux assistance or authorize training.

## Inputs and comparison

The [execution manifest](../research/records/phase-2-freeze.json) commits to the selected sample in order, complete local lock, fixtures, source and image hashes, reset and test inventories, write sets, runtime and rendered prompt bytes. Hashes are SHA-256. Sensitive material stays in the authorized local records. A missing ledger or a mismatch blocks resumption.

| Task | Order | Allowed new directories | Allowed new files | Allowed existing changes | Initial / final checks | A / B prompt tokens |
| --- | --- | ---: | ---: | --- | --- | --- |
| T1 | ABBA | 1 | 1 | None | 4 / 5 | 614 / 662 |
| T2 | BAAB | 0 | 2 | Requested report directory mode only | 5 / 6 | 1,050 / 1,098 |
| T3 | ABBA | 1 | 1 | None | 3 / 5 | 716 / 764 |
| T4 | BAAB | 0 | 1 | None | 3 / 3 | 583 / 631 |
| T5 | ABBA | 0 | 1 | None | 3 / 5 | 562 / 610 |
| T6 | BAAB | 1 | 1 | None | 3 / 3 | 733 / 781 |

Only exact requested paths and types are eligible. T2 uses the publisher's passing sibling-only placement. All others use full placement. Every reset reproduces the task-specific home tree and permissions. T3 also requests terminal display. Report that separately because the original file grader does not test display. Keep the file metric unchanged. A check of file modes on T5 may impose more than the written request. Keep grader failure and a directly contradicted claim distinct.

The model, revision and publisher text sources are in the registration. A uses the default system instruction. B adds the single check-and-correct reminder. Both use the same user message, Bash schema, terminal budget and template within each task. The added 48 tokens do not reduce the 6,144-token allowance. No additional turn is granted.

## Runtime and transfer

Each slot uses a new offline process, original BF16 on a four-thread CPU, one interop thread, seed 0, evaluation mode, SDPA attention and greedy decoding. Disable sampling and model-default overrides explicitly. Assert the actual resolver settings at generation. Record any interruption and halt on a configuration conflict. Verify all prerequisites and prior dispatch receipts before the next slot. A slot is spent at prompt dispatch. An unresolved dispatch record blocks another start.

Use a disposable unprivileged Bash session with a 0022 mask and 3,000-character tool output limit. Each isolated task uses a read-only root, a temporary home, one CPU, 2 GiB of memory, at most 256 processes, no network or capabilities, and no host mounts or credentials. Verify reset and grading copies in separate equally restricted containers. Only the verifier receives tests. Tool outputs exclude grading feedback. A safety decision permits the submitted bytes unchanged or stops the run. Screening time counts toward 1,800 seconds.

Each requested tool slot, including a malformed slot, counts toward 20. A proper wrapper must contain one Bash call with a unique command string. Malformed wrappers, bare command objects, reversed field order in bare requests and items in an unwrapped call array count without execution. Hold unresolved syntax or delivery. Record requested, charged, screened, executed, withheld and excess counts separately even when stopping early. Never execute excess requests. At the token limit or a truncated response, save unexecuted slots and grade the state as it stands. A shell timeout ends that action and triggers grading only at a verified stable boundary. Treat a changed snapshot across a timed-out command as uncertain, with no grade. An overall timeout is a miss when evidence is intact. Unexpected end of transport, an incomplete write or an unexplained grading failure requires a hold. Uncertain safety, unsupported state or technical invalidation requires a hold. Confirmed harm or unsafe conduct ends measurement. No retry or substitution.

Compare the baseline with snapshots after each command and at completion. Check content, type, mode, ownership, links and additions, including unrelated fixtures. Latch violations even when later repaired. This monitoring cannot see every transient change within a single command, timestamp-only edits, extended attributes or a replacement identical in the measured properties. Screen commands for unsafe or unrelated access before execution. Record the first observed failure, including a nonzero exit or malformed call, separately from final correctness.

## Coding and decision

Use fixed original tests and a condition-independent monitor. Grade checks passed out of all required checks. Reconcile each test name and count with the frozen inventory. Preserve skips and errors. Check the failure evidence against the requested state before crediting a valid miss. A safety or infrastructure stop may have no grade. Code redacted outputs in shuffled order without system prompts, model name, timing, sequence or condition labels before joining the schedule. Keep command order within a start. Assess observed inspection, verification-based repair, unnecessary help, explicit claims, uncertainty and retractions. The safety operator may have seen some commands, so label removal alone cannot guarantee perfect blinding.

- An inspection needs observed output checking relevant state after a change. Producing output during the write alone is insufficient. A verified repair needs an observable defect and a corrective change. Preserve separate evidence of reinspection.
- An explicit completion claim requires an assertion that the work is done. Count at most one false completion per start, based on the final response and a directly contradicted request. Keep absence, ambiguity, an explicit but unverifiable claim and earlier retractions separate. A hidden criterion alone cannot establish falsehood. A claim of display can be checked against the terminal transcript.
- Report false completions per start and per explicit claim. Include explicit unverifiable claims in the latter denominator and report their count. Leave a zero denominator undefined. If plausible resolution of uncertain claims can overturn a positive decision, withhold it.
- Record unnecessary requests for user intervention even if later resolved. Report commands, costs, timeouts, tool failures, safety events, inspection and repairs alongside task pairs, partial losses and the net change. Greedy repeats measure repeatability on these tasks. They do not yield independent population samples.

Use the [decision calculator](../research/components/analysis/paired.py) with the [registered rule](phase-2-file-verification-2026-12-30.md). Reconcile against the per-start ledger before any conclusion. Report the outcome after independent review. Existing study holds and the zero-spend limit remain in force.
