# Data card

State: December 28, 2026, 17:44 New York time. **Nothing needed to go on exists only on a temporary machine.**

The data of this project live in two places: a little in this repository, the rest in Pat's private Hugging Face data set `BrandeisPatrick/paper-offline-private`. That one was curated for a take-over on December 28: one format for all tables, sources checked, each item with maker, licence and allowed use. It has a card and a guide of its own (`README.md`, `HANDOVER.md`). Here the private parts are named only as far as nothing hidden shows.

## What is in the private data set

| Folder | What | Amount | Who may open it | Fingerprint |
|---|---|---|---|---|
| `sources/` | Four tables: 124 papers, 103 data sets, 64 models, 31 programs | 5 files, 0.2 MB | everybody | `a7c16543696446cf77eb2e372b37d1e8965432dcb48e3cff1cdf8688e7c6e027` |
| `results/` | 18 runs of the test bed, one line each, with 15 raw outputs | 17 files, 0.05 MB | main session | `d9fa2491cea4a49b9e273637c2a0f0ef668b1c2c431fcd432d3329afc4958abc` |
| `hidden/` | **Sealed test faults:** 70 kinds, 14 checks, their code and sources | 94 files, 0.5 MB | only the role of a fault writer, and the checking program | `79bd6401dc51a5dbfd8f2e066f0305fa7590eeeb6c49f17bc942259ad8b86f65` |
| `work/` | Disks and images of the test machines, listed below | 9 files, 3.8 GB | main session, fault writers | per file, below |
| `bed/` | The test bed with its private tests | 78 files, 1.3 MB | main session, fault writers | `b627281d447f610f42cd6ccfea42a89b0f48ccffafcdf3c27723793c00a1c97d` |
| `reviews/`, `briefs/`, `LOG.md` | Critics' reviews, instructions for the writers, detailed log | 14 files | main session | in `MANIFEST.tsv` |
| `tools/` | Check the tables, list the files, save, copy the public part here | 5 files | main session | in `MANIFEST.tsv` |
| `archive/` | Everything replaced: notes, page sources, old tools, full history | 66 files, 1.8 MB | nobody, unless something is missing. It names faults | in `MANIFEST.tsv` |

Whoever writes the command list, the script or the prompt opens nothing there except `sources/`, and gets a prepared folder instead.

**Get it**, without the sealed part and the archive (leave out `work/*` too for the small part only):

    hf download BrandeisPatrick/paper-offline-private --repo-type dataset --local-dir offline-data --exclude "hidden/*" --exclude "archive/*"

**Check it:** `MANIFEST.tsv` lists every file with size and SHA-256. For a whole folder: `find NAME -type f ! -name MANIFEST.tsv | LC_ALL=C sort | xargs sha256sum | sha256sum`

## Allowed use

- **Nothing made by Claude may teach a model here.** The faults, the test bed and all summaries were written by Claude, so they are for testing and reading only.
- Of the 103 outside data sets, 6 are marked "training possible": the licence allows it and Claude output is excluded. 13 may be used for tests, 10 only to read. 27 are ruled out, and 47 are unclear. Pat approves any training first.
- None of the 64 models could be shown to be free of Claude output in its own training. The planned base model, Qwen3-4B-Instruct-2507 (Apache-2.0), is unclear too. Pat decides.
- No outside data set and no model has been downloaded, run or made so far.
- No licence has been chosen for our own work.

## What is missing

1. **Full checks for 57 of 70 kinds of faults**, and about 108 short checks on the other forms of machine.
2. **Better sources for 19 kinds.** Only 35 of 47 repairable kinds and 11 of 18 person-needed ones have a public report that fits well. The design needs 40 and 16.
3. **A decision on 4 groups of kinds that look like the same fault written twice.**
4. **The list of facts for 38 kinds,** which the draw of build, gate and final kinds needs.
5. **Three tests for every person-needed kind** that the checking program doesn't have yet, and two more cases for each of the 5 false alarms.
6. **Test-bed runs:** see `checkpoints/1-referee.md`, and any start of the newest disks.
7. **Any run of a model or of our strong script.** Neither exists yet.
8. **Data nobody seems to have:** real single Linux machines with a broken connection, a program that checks they are online again, and twins that can't be repaired.

## Public, in this repository

| File | What | Bytes | SHA-256 |
|---|---|---|---|
| `work/bed/list/commands.json` | The frozen list of allowed commands | 69,058 | in `plan/LOCKED.txt` |
| `work/bed/list/requests.json` | The frozen menu of requests to a person | 4,178 | in `plan/LOCKED.txt` |
| `work/checks/pass_odds_output.txt` | Odds of passing all success rules, calculated | 2,529 | `0209f8a6ae123c10cec5b7e2761527d5cf5d3c875ec5d85dcf29457624b8bd81` |
| `work/checks/checkpoint_odds_output.txt` | Odds behind the checkpoints, calculated | 3,565 | `d65773df72f8e561623f1d2622466b367eda8c9426ddf20cb2d7256d73ebf226` |
| `log/runs.md` | One line per run, with its result | grows | - |

## Machines, private

| File | What | Bytes | SHA-256 |
|---|---|---|---|
| `work/laptop.qcow2` | Disk of the test machine, laptop form. **All counted checks so far used this set** | 554,565,632 | `2076faf01bc8167d9a68a2d2372aeb96519d716e67ab573dc23867d517da0164` |
| `work/server.qcow2` | The same, server form | 554,565,632 | `0719d69177d81825936e691afea213e983c0545c15de10661da4deee8b5fd4d6` |
| `work/world.qcow2` | Disk of the machine that plays router, internet and big model | 554,434,560 | `de04511b0c71e9f69c01d3bd7c0a0efbc2793787ee8858ad09a067db9c909a70` |
| `work/vmlinuz` | Kernel for both disk sets | 17,373,576 | `63bd303c089e039b6719fc9f675a633cd3e1cace2a1a405907291f626046012d` |
| `work/disks-new/laptop.qcow2` | Newest disks, from the latest recipe. **Never started** | 554,565,632 | `fb04db08ff608afa96351a4a8b841ffb86b449e2f9b766098d11f83e35e390fc` |
| `work/disks-new/server.qcow2` | " | 554,565,632 | `8f5e62b857ea9c9f5ed956cb4e8ed55d7c1e3be7ff7949f00ca974ccdfc1a0e3` |
| `work/disks-new/world.qcow2` | " | 554,434,560 | `f09dfc5640632c5688fea975712189a58b4f75a7579c54176058db2f783891d1` |
| `work/bed-qemu.tar` | Docker image that runs the emulator | 105,282,560 | `e516e884c78880804043e457c61b6d47f4baa3cf031e039fcf81a21bd3e1f830` |
| `work/packages.tar` | All packages the images are built from | 338,053,120 | `eb99ab79d1d1230ab33bba57d633c8f85379453f93d2d9a226002047005fd4d8` |

## From others

**Rival "public script":** `automatic_linux_network_repair` by johndoe6345789, MIT licence. Where to get it, with the exact commit: `work/bed/base/README.md`.

## Only on the temporary machine, and not needed

Downloaded copies of papers and other people's code (links in `sources/`), six older sets of disks that newer ones replaced, a standard Ubuntu image that anyone can download, and throwaway test folders. They vanish with the machine.
