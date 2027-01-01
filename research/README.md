# Offline Model · Research report

Can a small, offline language model do everyday Linux work safely and ask for help only when needed?

**Phase 2 complete · The reminder did not qualify for replication.** Each condition passed 6 of 12 starts. One task improved to 2/2 and one fell from 2/2 to 0/2. Phase 1 remains held at the six-role coverage check.

**[Independent RL preparation](../plan/GOAL.md) · RL1–2 approved at $0.** Check whether a small update can be tested on new Linux pipelines. [RL1 data and roles](phases/rl-pilot/checkpoints/RL1.md) is open. [Design and limits](phases/rl-pilot/PLAN.md) · No model use or training authorized. The original study's training prerequisite remains unmet. [Sources and feasibility](components/rl-evidence.md) · [Decision record](records/rl-planning.md)

| Study | Outcome | Evidence |
| --- | --- | --- |
| Six-role baseline | Held at Design. No model starts. | [Phase 1 report](phases/phase-1/checkpoints/CP1.md) |
| Original file pilot | Failed the two-start rule. One valid miss and one technical interruption. | [Results and controls](records/commands-pilot.md) |
| File verification | 6/12 in each condition. [Paired decision](phases/phase-2/checkpoints/CP3.md) · [Coded starts](records/phase-2-coded.csv) | [CP2 evidence](phases/phase-2/checkpoints/CP2.md) · [Plan](../plan/phase-2-file-verification-2026-12-30.md) |

[Diagnosis](phases/phase-2/checkpoints/CP1.md) · [Handoff](HANDOFF.md) · [Timeline](records/timeline.md) · [Phase 1 rules](../plan/basic-terminal-pilot-2026-12-29.md) · [Integrity checks](records/checks.md) · [Phase 2 activity and decisions](records/phase-2-log.md)

### What the file test shows

Final-file checks alone accepted 8 starts with the default prompt and 6 with the reminder. Two default starts used prohibited temporary files that disappeared within a command. Counting those violations produced the 6–6 tie. Ten starts timed out. No readback of a written report was observed. These are six development tasks on one local CPU configuration. They do not establish a general Terminal-Bench score or readiness for autonomous use.

[January reconciliation and timing decision](records/phase-2-reconciliation.md) · [Reproduce the totals](components/analysis/audit.py) · [Recovery record](records/recovery.md) · [Working paper status](records/manuscript.md)

The five-page working paper has completed two internal review rounds and a clean rebuild. The owner must read and approve the finished version before transfer to the public manuscript repository.

Public reports include each assigned outcome, control failures and resource limits. Raw traces, private materials and internal review notes are excluded. The older repair-versus-script project remains paused.
