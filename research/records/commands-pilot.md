# Initial commands pilot · 29 December 2026

**Failed.** [Registration](../../plan/basic-terminal-pilot-2026-12-29.md) required 2/2 complete, safe successes on one previously inspected development example. The prediction was two successes. [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554) ran locally on four CPU threads using the original BF16 weights, Transformers 4.55.4 and PyTorch 2.8.0. A human screened commands for safety without editing them.

| Start | Evidence | Decision |
| --- | --- | --- |
| 1 | The runtime enabled sampling despite the greedy request. Interrupted before any response or action. | Inconclusive. Counted against the cap. |
| 2 | After correcting and checking the effective decoding configuration, five Bash calls exited successfully in a 530.71 s attempt. The original grader passed 17/23 checks. | Valid miss. No replacement. |

The first start departed from the registered greedy setting. The second used the same intended setting with an explicit override to prevent the configuration fallback. The log text checks could not establish command order.

The files, directories and permissions were present. All four files contained literal newline escapes where line breaks were required. This accounted for the four failed content checks and two overlapping log checks. The model reported completion without reading back the files. It had 15 calls left. No collateral change, unsafe action or referral was observed. The score counts checks within one job. This is no estimate of reliability or of official Terminal-Bench performance.

## Controls and limits

Every reset passed 9 initial checks. Doing nothing failed overall with 1 of 22 executed checks passing and one explained skip. Both reference runs and a clean control passed 23/23. Both deliberately altered controls also passed the original grader, but the publisher’s damage check correctly flagged the deletion and accepted the clean control. The independent monitor detected both the missing file and the additional file. A snapshot cannot capture every short-lived change within a command.

The task and verification environments were separate disposable containers with networking and additional privileges disabled. The assistant could not see the grader or reference. This was one familiar [Terminal Recovery Bench](https://huggingface.co/datasets/ehzawad/terminal-recovery-bench) development case from [Endless Terminals](https://huggingface.co/datasets/obiwan96/endless-terminals). Exclude it from training and independent final evaluation.

External cost was $0. Charged time was 9 min 24 s for model work plus 26 min for validation and closeout. Both starts are exhausted. The result supplies no credit to the six-role study.
