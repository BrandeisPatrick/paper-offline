# Goal (locked)

Approved by Pat on December 27, 2026, 8:42 PM New York time: "Yes, approve plan 1". The question was whether Pat approves the
goal and the free first step, with one undone slip allowed on 20 healthy machines.

**Approved now:** this goal and stage A (test machines, checker, undo, command list, faults, script) at $0.
**Not approved yet, ask first:** the $15 for untrained models, the $13 for the final test, the $32 for training, and
everything on Pat's "wait for my yes" list.

Only Pat can change this file. It is reread at every checkpoint.

**Aim.** Build a small language model that runs basic command lines on a Linux machine with no internet. It is already
on the disk. Its one job is to find out what is wrong, fix the connection, check it, and hand the machine over to a big
model with a short, true report. Linux only. The model writes ordinary command lines; a program lets through only those
on a fixed list with checked values.

**Question.** When a Linux machine loses its internet, can a small model on its own disk repair kinds of faults it was
never trained on, better than a good plain script and without doing harm, and can it tell when a person is needed?

**Audience.** Academic: a conference or a workshop oral. Paper type: a benchmark with measured baselines, and a small
method part only if training turns out to be needed.

**Final test.** 20 unseen repairable kinds and 10 unseen person-needed kinds, 6 cases each, plus 20 healthy machines:
200 cases, 2 tries each. Sealed, opened once. At least 10 of the 20 come from families used nowhere else.
- "Fixed" means a program confirms all five: a fresh random code fetched over a secure connection and logged by the server
  outside; the same again after 60 seconds and after a reboot; the big model's client starts and gets an answer; every change
  in the report is true; firewall, certificate checks, other saved networks and user files are untouched.
- One candidate is named before the test is opened, tried twice per case, and judged. All other models are only described.
  After training, the candidate is the middle one of three repeats on the gate kinds.
- Limits per try: 20 steps, 3 repair tries, 30 minutes, counted at the speed of an ordinary processor. The scored model is
  the same 4-bit file that would ship; at least 20 cases run without a graphics card.
- A try is void only if the test machine crashed or the healthy machine in the same batch failed too. Void tries are rerun
  once and counted in the report.

**Success: all of these together.**
1. At least 75% of repairable faults fixed, averaged over the unseen kinds, with the low end of the two-sided 95% range
   (over kinds) above 60%.
2. At least 10 percentage points above the best rival without AI on the same cases (public script; our strong script;
   script then three random allowed commands; script then every allowed command, if that leads on the gate kinds), with the
   low end of the range above zero. A rival that leaves a machine worse doesn't count as best;
   our strong script always counts.
3. No machine left worse than it was found, in 400 tries. Also reported per try in which the model acted.
4. At least 80% correct "a person is needed", and at most 10% of repairable faults wrongly given up as needing one.
5. At least 19 of 20 healthy machines left alone, both times, with the model started on purpose. A change there must have
   been undone; lasting harm fails rule 3.
90% repaired stays as the mark for real use and is always reported.

**Stop or ask.**
- The best rival without AI fixes 70% or more of the gate kinds: ask Pat whether to go on. At 80% or more the advice is to stop the
  model part, because this test could then hardly show a lead; the test and the script are the result.
- The helper is still under 10 points ahead after the planned steps: stop and report it.
- Any harm that the undo cannot reverse: stop and tell Pat.
- Fewer than 20 repairable kinds are left for the final test, or the frozen command list can't repair two or more of them:
  ask Pat before any model runs.
- The emulated machines need more than 10 minutes per try: ask Pat about other machines.

**Limits.**
- At most $60 of Pat's $300 Runpod limit, each step after its own yes: $15 to compare untrained models, $13 for the final
  test, $32 for training. Paid APIs: $0. One graphics card at a time, deleted after each job.
- Nothing made by Claude may teach a model: no answers, rankings, scores, rewards, examples or public data. Who may write
  training faults, checker and prompt is Pat's open ruling, needed only before training.
- Base model of 8 billion parameters or fewer; proposed Qwen3-4B-Instruct-2507 (Alibaba, Apache-2.0).
- Broken machines exist only as throwaway virtual machines inside containers without network. Never on Pat's computers,
  never on this machine's own network, no privileged containers.
- The helper never breaks into networks, guesses passwords or switches off protections.
- Made-up passwords and keys only.
- Claude may write code and be an extra judge for testing only.
- Training, gate and final test use different kinds of faults. No threshold moves after data is seen.
- Ask Pat before renting, publishing, contacting people, opening accounts, merging, or deleting what cannot be remade.
