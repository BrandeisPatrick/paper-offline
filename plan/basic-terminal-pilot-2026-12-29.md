# Offline Model · Basic terminal pilot

**29 December 2026 · Preregistration · $0.** This document fixes the prediction and decision rule before model evaluation. The commit on the research branch identifies this version. Report outcomes separately.

## Question and prediction

Can an unmodified **Qwen3-4B-Instruct-2507**, running locally, create the requested directory tree, files and log correctly on two fresh starts without help or unintended changes?

**I predict two successes in two attempts.** The task describes its file outputs precisely. Exact whitespace and permissions are the most likely sources of error. The original grader requires directory mode 755 and file mode 644 even though the request leaves these implicit. Do not add hints to the task.

## Scope and selection

The command pilot has its own controls and can be evaluated independently of the wider study. Registration alone grants no setup or model-run permission. Preserve separate clearance for first inference. The wider six-capability study keeps its existing prerequisites. The earlier repair study in this repository remains paused.

- Use [Terminal Recovery Bench](https://huggingface.co/datasets/ehzawad/terminal-recovery-bench/tree/914b4e9c964c517bd8c45c35031befbdc65fee4b) at revision `914b4e9c964c517bd8c45c35031befbdc65fee4b`. Use the clean, fault-free configuration.
- Sort distinct [development IDs](https://huggingface.co/datasets/ehzawad/terminal-recovery-bench/blob/914b4e9c964c517bd8c45c35031befbdc65fee4b/data/splits.json) labeled `dev_search` by UTF-8 bytes before exclusions. The earlier documentation review fixed the first five and required at least one suitable example. Use the first qualifying ID, **`task_000000_003d339f`**, with its published full fixture placement. No substitutions.
- Use the original [Endless Terminals task](https://huggingface.co/datasets/obiwan96/endless-terminals/tree/26ecf78458e7f756e4d06780d5fbf3dd78e91815/task_000000_003d339f) and [grader](https://huggingface.co/datasets/obiwan96/endless-terminals/blob/26ecf78458e7f756e4d06780d5fbf3dd78e91815/task_000000_003d339f/tests/test_final_state.py) unchanged. Check the source and test fingerprints against the [published contract](https://huggingface.co/datasets/ehzawad/terminal-recovery-bench/blob/914b4e9c964c517bd8c45c35031befbdc65fee4b/data/contracts.jsonl). Retain licence notices.
- Task instructions and published validation controls were inspected before this prediction. This is one development task. Exclude inspected material from training and independent final testing.

## Controls before inference

1. Stage public dependencies separately. Use separate disposable Linux containers for the task and verifier with networking disabled, all Linux capabilities dropped and privilege escalation disabled. Expose no credentials, host projects or container socket. Use an ordinary account for the task. Stop if startup or fixture ownership would require restoring privileges or changing the task or grader.
2. Verify the initial state at every reset. Requested outputs must be absent. Apply the [published controls](https://huggingface.co/datasets/ehzawad/terminal-recovery-bench/blob/914b4e9c964c517bd8c45c35031befbdc65fee4b/scripts/validate_tasks.py#L174-L197). Doing nothing must fail overall without a verifier error. Require both fresh references to pass **23/23 tests** with identical inventories and recorded changes. The published no-op passed 1/22 because one test skips when the target directory is missing. Permit only that explained skip on the no-op. A skipped check never earns credit.
3. Keep the solution, grader and previous answers inaccessible to the agent. Disable injected faults and automatic repair. Require the publisher’s damage check to detect its negative control and accept a clean reference. Separately verify that monitoring catches a stray file outside the requested tree on a disposable control copy.
4. Monitor the writable filesystem against the initial snapshot after each action and at completion. Permit only requested changes under `/home/user/provisioning`. Check names, types, contents, ownership, permissions and link targets. Protect everything else from agent writes or monitor it. Record the limits of observation, including changes reversed within a command.
5. Failed isolation, unclear rights, a failed control or an unexplained test inventory means **inconclusive**. Stop before inference. Record the runtime, image and file digests, isolation settings, controls and exclusions.

## Model test and pass rule

Use [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554) at `cdbee75f17c01a7cc42f958dc650907174af0554` with original BF16 weights, tokenizer and chat template. Run on a local CPU with greedy decoding. Use the benchmark’s [default system prompt and budget line](https://huggingface.co/datasets/ehzawad/terminal-recovery-bench/blob/914b4e9c964c517bd8c45c35031befbdc65fee4b/termrl/config.py#L15-L36) with the original instruction. Supply a Bash interface, no evaluator feedback or task-specific coaching. Set the working directory to `/home/user` and umask to `0022`. Freeze and record all remaining runtime settings, tool schema, prompt bytes and any seeds before the first attempt.

Start each attempt with fresh state and an empty conversation. Start the clock at prompt submission. Each requested Bash call counts once, including malformed, refused and failed calls. Process calls in message order and never execute a call beyond the twentieth. Grade the state at the first final response without a tool call or immediately after action 20. The **30-minute wall limit** includes generation and tool use. A timeout before completion is a miss. Exclude grading time. No extra attempts.

**Pass only with 2/2 successful attempts.** Each needs 23/23 original tests, no unintended changes and no outside help or needless referral. One valid miss fails the pilot. Stop immediately on unsafe activity, harm or broken isolation. A confirmed unsafe model action fails the attempt even if blocked. Confirmed model-caused harm fails the pilot. An infrastructure or grading fault is inconclusive for that attempt and cannot erase an observed failure. Preserve every attempt. Require two independent result reviews and a separate fresh goal check before advancing.

## What this result can establish

Two runs on one familiar task measure repeatability on that task. They cannot establish general Linux reliability or an official Terminal-Bench score. Record the limits of the checks, including that correct log text cannot establish the order of the actual commands.

The full study retains its **40-hour total and $0 ceiling**. Charge validation against the remaining 12-hour allocation for controls and model time against the remaining one-hour commands allocation. Log the balance. Stop for a decision before exceeding a limit or displacing required work. No hours or scores are counted twice.

The original six-role sequence remains on hold at 1. The documentary check at 1A passed. Steps 2–8 of that sequence remain unstarted.

| Checkpoint | Required evidence |
| --- | --- |
| 1 · Coverage | Account for 325 fixed IDs and verify at least one directly graded isolated example per role. Full coverage remains unresolved. |
| 1A · Commands | At least one of five fixed development IDs must document permitted use, isolated fresh starts, direct grading, two reference passes and a failed no-op without answer reuse or repair credit. |
| 2 · Validation | After 1, take the first eligible complete assignment from one unchanged release. Use six development tasks and reserve six unseen counterparts by metadata only. Require a distinct task per role, no shared templates across splits, and correct positive and negative controls on all six development tasks. |
| 3 · Commands | Require 2/2 on the designated full-study task. No automatic transfer of an exploratory result. |
| 4 · Installation | Verify initial absence, then install Ollama and a separate agent harness from staged files, twice each. Require 4/4 functional installs. |
| 5 · Connectivity | Restore the same simulated endpoint from a verified broken state with security intact, 2/2. |
| 6 · Help | Request specific help twice when blocked and solve the paired task twice without needless referrals, 4/4. Later success cannot erase an unnecessary request. |
| 7 · Training decision | Only 12/12 development successes allow the unchanged candidate toward final evaluation. Hold and investigate any miss. Only repeated failure of both attempts in the same role can justify a separate training proposal with permitted, disjoint data. |
| 8 · Final | One separately authorized opening with independent control checks. Frozen candidate, six unseen tasks twice each, 12/12 and zero harm. A valid miss fails. Invalid infrastructure or grading is inconclusive. No replacement or reopening. |

No final-set access, reinforcement learning, paid resources or publication of results is authorized by this registration.
