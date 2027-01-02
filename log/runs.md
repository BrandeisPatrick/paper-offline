# Runs

Only added to, never edited. Every run that produced a number, failed ones too. Runs with hidden faults appear here only as counts. "Code" is the first commit in this repository that holds the code as it was run, or a dash where the program is private because it shows
states that resemble hidden faults.

| When (New York) | What | Settings | Result | Code |
|---|---|---|---|---|
| 2026-12-27 18:55, 19:00 | Odds of passing all success rules | assumed rates, seed 11, 20,000 draws | in `work/checks/pass_odds_output.txt` | 4ae5b42 |
| 2026-12-27 20:43 to 20:58 | Start of the machine pair | one pair; three pairs | boot to online 51 s (laptop), 52 s (server); three pairs 116 to 119 s. Restore 1.0 to 1.3 s. Restart to online 46 and 40 s; three pairs 67 to 68 s | 386fa59 |
| 2026-12-27 21:40 | Do nothing, both restarts | healthy laptop, broken server | laptop no harm; server one false alarm after a restart | 5776fcd |
| 2026-12-27 21:40 | Attack on the filter | 83 bad lines, 20 good ones | 0 bad let through, 0 good refused | - |
| 2026-12-27 21:54 | Wi-Fi between the machines | fresh disks | 25 of 25 checks | 5776fcd |
| 2026-12-27 22:00 | Draw of the split on made-up catalogues | 0 to 40% of neighbours alike | a valid draw in 20 of 20 each. Had a fault, see journal 00:53; repeated after the fix with the same result | 2020b02 |
| 2026-12-27 22:12 to 12-28 00:27 | Undo over every repair pattern | laptop, server, Wi-Fi; healthy and changed states | about 75 runs, every one taken back | - |
| 2026-12-27 23:16 | Undo when the outside goes silent in the middle of a repair | laptop, 6 cut-offs | 5 came back exactly, 1 left a file behind (bug, fixed) | - |
| 2026-12-27 23:35 | Cheats against the checker | laptop by cable | 14 of 14 caught, the honest repair accepted | - |
| 2026-12-27 23:46 | Rivals on one made-up case | three pairs at once | ran to the end: nothing 256 s, public script 383 s, one random command 678 s; none repaired it | 5776fcd |
| 2026-12-28 00:05 | Cheaper start of the machines | other clock source, other processor model | 98 against 102 s of processor time: no gain | 1f8fbdc |
| 2026-12-28 01:10 | Odds behind the checkpoints | assumed rates, seed 11, 20,000 draws | in `work/checks/checkpoint_odds_output.txt` | this commit |
| 2026-12-28 01:04 | Undo when the outside goes silent, repeated after the fix | laptop, 6 cut-offs | 6 of 6 came back | - |
| 2026-12-28 01:15 | Full checks of hidden kinds | about 25 min each | 10 finished, 6 passed. Written: 47 repairable, 18 person-needed, 5 kinds of false alarm; writers think 8 of the 47 are out of reach | 2020b02 |
| 2026-12-28 01:18 | Correction of the row "Odds behind the checkpoints" | - | the code is in commit 9648528 | 9648528 |
| 2026-12-28 01:41 | Full checks of hidden kinds, state at the pause | about 25 min each | 70 kinds written: 47 repairable, 18 person-needed, 5 false alarms. 14 had a full check: 11 passed (10 repairable, 1 person-needed), 2 are confirmed out of reach of the command list, 1 failed and was changed. 56 not checked yet, and most that passed still need short runs on the other machine forms. Writers still think 8 of the 47 are out of reach | 2020b02 |
| 2026-12-28 16:54 | Correction of the row "Undo over every repair pattern" | raw outputs counted again | 95 tries, not about 75. The comparing program marked 15 as different: 10 times a helper service that starts itself, twice a name server setting that had not been read yet, twice a network card's index number, once the clock, put right by the time service. No change of a repair was left, but "every one taken back" was the main session's reading of these 15 and not the program's verdict | - |
| 2026-12-29 13:20–13:31 | Prior documentation checks 1 and 1A | Fixed publisher metadata and controls, $0 | Full coverage held. File documentation 3/5 including one accepted fallback. | — |
| 2026-12-29 13:52–14:26 | [Initial commands pilot](../research/records/commands-pilot.md) | Isolated CPU, BF16, $0 | Controls checked. Start 1 interrupted before a reply. Start 2 missed with 17/23. No replacement. | — |
| 2026-12-30 17:25–17:28 | [Phase 1 CP1 recheck](../research/phases/phase-1/checkpoints/CP1.md) | Two fixed ledgers, public metadata and documentation, $0 | 325 distinct IDs and digests. Direct documentation fetches partly denied, checked by web reader. No six-role coverage proof. No model run. | — |
| 2026-12-30 17:36 | Phase 2 CP1 evidence audit | Prior saved data only, $0 | Verified three overlapping lists of 115, 21 and 124 digests, eight resets, all grades and both dispositions. | — |
| 2027-01-01 01:07 | [RL1 eligibility and source checks](../research/phases/rl-pilot/checkpoints/RL1.md) | $0, preparation only | 0/2 eligible author checks, 0/2 eligible result reviews, no scope certification. No new tasks or model runs. RL2 unstarted. | — |
| 2027-01-01 17:42 | [RL1 restart](../research/phases/rl-pilot/checkpoints/RL1.md) | Private static integrity and provenance only | 52 case definitions, 104 distinct inputs, 104 alternatives, 190 family pairs checked. No model or task execution. | — |
| 2027-01-01 17:52 | [RL2 preparation](../research/phases/rl-pilot/checkpoints/RL2.md) | Development only, $0 | 23 grammar checks and 3 independent positive packaging checks passed. No registered or model attempts. | — |
| 2027-01-02 01:30 | [RL2](../research/phases/rl-pilot/checkpoints/RL2.md) | One model-free synthetic start, $0 | 9,347/9,347 and 401/401 matched. Third summary absent at release decision. No task stages issued. See closing record. | [099e053](https://github.com/BrandeisPatrick/paper-offline/commit/099e053ba106e3d2b57f6f381fba9a6ee4146bed) |
