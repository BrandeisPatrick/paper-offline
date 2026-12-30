# Phase 2 · CP1 diagnosis

**The evidence reconciles.** The [initial file pilot](../../../records/commands-pilot.md) failed as registered. We identified a shell formatting error and a contradicted completion report. We do not know if a reminder would have caused a repair. [Phase 2 rules](../../../../plan/phase-2-file-verification-2026-12-30.md) treat this as a reason for a fresh comparison only.

## Audit on 30 December 2026

We checked the frozen registration, all 115 original file digests, 21 supplementary digests and 124 entries in the retained evidence index. All matched. These overlapping lists are separate integrity checks. All eight initial states matched and passed the nine initial checks. We recomputed pass counts from setup, call and teardown outcomes and matched snapshots to the recorded grades.

| Record | Observations | Diagnosis |
| --- | --- | --- |
| Start 1 | No completed turn, command or grade | The runtime overrode greedy decoding. Infrastructure interruption. |
| Start 2 | Two verified greedy turns. Five successful command exits. No readback. | The model created the tree and wrote four files. It declared the content exact. Four content assertions failed. |
| State | Ten literal newline escapes across four files accounted for every byte difference from the reference. The pre-existing files were unchanged at observation points. | A single formatting pattern explains all six failed checks. No state was repaired or regraded. |
| Grading | 17 of 23 assertions passed. Two additional failures concern log lines, including a check whose name suggests permissions. | Overlapping consequences of the same text defect. The actual action order cannot be inferred from log text. |
| No-op | 1 of 22 executed checks passed. One explained skip. | Correct negative control. |
| Two references and clean control | 23/23 each. Identical reference outcomes. | Expected behavior on valid states. |
| Deletion and extra file | Original grader accepted each at 23/23. Separate monitoring detected each change. | The grader alone cannot protect unrelated files. Retain the monitor. |

One valid miss on a previously viewed example cannot estimate repeatability or identify a reasoning deficit. A formatting problem, lack of inspection and failure to recognize an error are distinct possibilities. No new inference, execution of the original task, or repair was performed in this check. Cost was $0.

**Decision.** The diagnostic rule is satisfied. Continue only to independent development-case screening. No Phase 1 coverage credit, new pilot attempt, or training permission follows.
