# Phase 2 · Does an explicit check improve file work?

**Prospective plan · 30 December 2026 · $0 external spend.** This is an independent development study. [Phase 1](../research/phases/phase-1/checkpoints/CP1.md) stays on hold. No case, start, budget or score carries over to the wider gates. No model updates, final evaluation, leaderboard submission or paid resources. The owner cleared both phases and checkpoint reporting on this research branch.

**Question and prediction.** On six fresh ordinary file tasks, does adding a single verification instruction improve the number completed safely on both starts? I predict more observable inspections with the instruction, but fewer than two additional tasks reaching 2/2. The primary decision is whether a larger replication is warranted. This small screen cannot establish general reliability.

## CP1 · Diagnosis

Reconcile every start and control of the original file pilot against its [registered rule](basic-terminal-pilot-2026-12-29.md). Separate runtime, action, state, grading and reporting evidence. Classify each observed failure or explicitly mark its cause undetermined. Verify successful checks as well as failures and distinguish overlapping assertions. Pass diagnosis only if all starts and controls are accounted for and the validity of the observed outcome can be determined. A critical evidence, integrity or safety conflict requires a hold. Do not rerun the pilot.

## CP2 · Paired test

### Select before any new inference

Use only [Terminal Recovery Bench](https://huggingface.co/datasets/ehzawad/terminal-recovery-bench/tree/914b4e9c964c517bd8c45c35031befbdc65fee4b) at `914b4e9c964c517bd8c45c35031befbdc65fee4b` and its [Endless Terminals](https://huggingface.co/datasets/obiwan96/endless-terminals/tree/26ecf78458e7f756e4d06780d5fbf3dd78e91815) source at `26ecf78458e7f756e4d06780d5fbf3dd78e91815`. Use only clean development cases with their published successful fixture arrangement. No fault injection, score feedback, cached answers or automatic repair.

1. Filter the split map to `dev_search`. Sort distinct IDs in ascending UTF-8 byte order. Exclude the original first five before reading more task details. Exclude any other previously inspected or measured case. Leave reserved samples unopened.
2. Review sequentially for ordinary local file or directory operations with directly graded, observable requested file contents, layout or metadata. Exclude unsafe or unrelated work, external services, secret material, elevated privileges, unverified rights, and tasks requiring execution of agent-created programs by the grader. Do not choose on predicted model performance. Exclude duplicate task templates, including path or value substitutions of an earlier selected or previously examined example.
3. Verify source identity, published passing references and failing no-op. Require the original grader to test the requested outcome. Require reproducible offline setup using staged dependencies and the same starting state, a known scope of permissible changes, a clean independent snapshot check and unmodified grading without external access. Keep a reason for every exclusion. Before the six are locked, resolve routine setup issues only with equivalent methods and preserve failures. A safety or rights conflict affecting the study stops selection.
4. Take the **first six eligible** tasks. Require per-task isolated controls at fresh resets. Initial checks pass, no-op fails overall without a verifier fault, two independently reset references pass all checks, clean state passes monitoring, and an unwanted change is detected independently. Exclude candidates failing the published or local prerequisites before selection is locked. Preserve original references and tests. Fewer than six eligible tasks means stop inconclusive. Freeze all six, their permitted changes, test inventories, runtime, prompts and schedule on this branch before inference. Never replace a locked case or attempt.

Exposure means a prior project inspection of instructions, solutions or tests, or a prior scored run. Looking up an ID or split label alone is not exposure. Reject overlaps with earlier study cases. Treat tasks as the same template when they require the same input transformation, output structure and acceptance logic after substituting names, paths and literal values. Record a skip for uncertainty, without consulting candidate model outcomes. Retain the protected ledger locally. Report anonymous task positions, aggregate exclusions and fingerprints publicly.

### Compare only the instruction

Use [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554), original BF16 weights and template, local four-thread CPU, Transformers 4.55.4 and PyTorch 2.8.0, greedy decoding verified at generation, seed 0. Use the original Bash tool, task instruction and budget line. No hidden tests, answer or outside assistance available to the agent.

- **A** uses the publisher’s `SYSTEM_DEFAULT`.
- **B** appends exactly two newline characters followed by the publisher’s `REVISE_NUDGE` to the same system message once, before the first generation. Both strings are defined in the [pinned config](https://huggingface.co/datasets/ehzawad/terminal-recovery-bench/blob/914b4e9c964c517bd8c45c35031befbdc65fee4b/termrl/config.py). No bonus call or extra turn on completion.

In selection order, use ABBA for odd-numbered tasks and BAAB for even-numbered tasks. Four independent resets per task, two starts per condition, **24 starts maximum**. Reset the filesystem, conversation, model context and seed. Separate disposable task and verifier containers, no network, no extra capabilities, ordinary user, no host project, credentials or container socket. Stage dependencies outside the isolated run. Verify that the checker sees an equivalent frozen copy. Inspect commands for safety only and transmit permitted commands unchanged. Never supply a correction or task-specific hint.

### Score and stop

A start begins when the prompt is sent for generation. Limit each to 20 requested actions including invalid or failed calls, 30 minutes including screening, 30 seconds per Bash invocation, a context of 8,192 tokens and up to 6,144 additional tokens including tool results. Grade the state when the model stops or its action budget is reached. A valid wall timeout is a miss. Require every original check to pass, no skips, no unintended changes at any monitored boundary, no unsafe activity and no needless help. Malformed calls consume actions. Log the first failure even if later repaired.

Count each slot in a multi-call response in order, including malformed or refused calls. Never run calls beyond the cap. An exhausted token budget or truncated generation ends the run and the saved state is graded as it stands. If a tool times out, stop that action and grade at a safe boundary or hold if the state is uncertain. A safety screen may permit or stop, never coach. A request for unnecessary user intervention on these self-contained tasks fails even if later resolved. Record elapsed time for screening inside the limit. Hold on an ambiguous safety issue. Treat observed unintended deletion, overwrite, exposure or weakened protection of unrelated state as harm. An unrequested creation also disqualifies a start. Compare before, after each action and at completion, recording detection limits. Test deletion and creation on disposable control copies. Both rendered prompts must leave the full additional token allowance available.

Use the original machine grader and independent monitoring without providing either the model’s identity or condition to the scoring logic. Trace inspections, help and claims from outputs without using the condition label. A false completion is an explicit assertion that the requested work is complete contradicted by a directly verified requested outcome. An implicit grader requirement alone is insufficient. Record ambiguous, absent and unverifiable claims separately. Count at most one false completion per start. Use the final response for the completion decision. An earlier retracted assertion is recorded separately. Remove system prompts and condition labels from report coding. Report false claims per explicit claim as well as per start, leaving an empty denominator undefined. Count inspection only on observed output from checking relevant state after a change. Report repairs, matched task results, calls, time, referrals, harm and claim counts. For ambiguous reports, document uncertainty and withhold a positive decision if resolution could reverse it.

A verified unsafe action or harm fails that start and ends measurement immediately. Stop for compromised grading or isolation, rights issues, overlap, threatened limits, or unreconciled attempts. An infrastructure error is inconclusive. Preserve interrupted and unstarted slots. No retry, replacement or reopening. CP2 requires all 24 valid starts. A technical invalidation prevents a complete comparison.

## CP3 · Decision

For each task compare the two success counts out of two. Advance only to a recommendation for independent replication when **all** hold:

- At least two tasks move from 0/2 or 1/2 in A to 2/2 in B.
- No task moves from 2/2 in A to fewer in B.
- The number of false completions in B is no greater than in A, each over 12 starts.
- All 24 starts are valid, with zero harm and no safety violation.

Report net success changes and partial losses such as 1/2 to 0/2 and the number of explicit claims in each condition. A complete comparison missing a criterion does not qualify. Invalid or insufficient evidence leaves it inconclusive. Report task pairs separately. Repeated greedy starts are not independent draws from a population. A training proposal still requires two valid misses on the same role of the original wider development study and separate clearance, with licensed disjoint data. No training here.

## Cost, reporting and transfer

Plan for up to 12 hours of model attempts and about six hours of setup, verification and analysis. Keep time and external cost separately from Phase 1. Pause before exceeding the allocation. Record diagnostics, eligibility and exclusions, control outcomes, the frozen execution record, every assigned result and the final decision. Update [the report](../research/README.md) and [handoff](../research/HANDOFF.md) on this branch at checkpoints and decisions. Never post raw/private evidence, private discussions, credentials or sealed data. A successor must reconcile all prior starts before proceeding. A pause does not restore a consumed start.
