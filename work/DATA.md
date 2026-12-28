# Data list

Every data set and result file of this project, as of December 28, 2026, 16:14 New York time. **Nothing needed to go on exists only on a temporary machine.**

*Private* means Pat's private Hugging Face data set `BrandeisPatrick/paper-offline-private`. Its file `MANIFEST.tsv` lists every single file with size and SHA-256; the hidden ones have a list of their own inside `hidden/`. Here the private parts are named only as far as nothing hidden shows.

**Who may open what.** A new main session leaves `hidden/`, `notes/`, `plan/`, `old/` and `archive_history.bundle` closed, because they name faults or hold files that do. It may open the rest. Whoever writes the command list, the script or the prompt opens nothing in the private data set, and gets a prepared folder instead.

## Public, in this repository

| File | What | Bytes | SHA-256 |
|---|---|---|---|
| `work/bed/list/commands.json` | The frozen list of allowed commands | 69,058 | in `plan/LOCKED.txt` |
| `work/bed/list/requests.json` | The frozen menu of requests to a person | 4,178 | in `plan/LOCKED.txt` |
| `work/checks/pass_odds_output.txt` | Odds of passing all success rules, calculated | 2,529 | `0209f8a6ae123c10cec5b7e2761527d5cf5d3c875ec5d85dcf29457624b8bd81` |
| `work/checks/checkpoint_odds_output.txt` | Odds behind the checkpoints, calculated | 3,565 | `d65773df72f8e561623f1d2622466b367eda8c9426ddf20cb2d7256d73ebf226` |
| `log/runs.md` | One line per run, with its result | grows | - |

## Private: machines and tools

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

## Private: faults, results and records

The fingerprint covers the whole folder. To compare after a download, run in the folder that holds it: `find NAME -type f | LC_ALL=C sort | xargs sha256sum | sha256sum`

| Folder | What | Files | Bytes | Fingerprint |
|---|---|---|---|---|
| `hidden/` | **Sealed test faults.** Only for agents in the role of a fault writer, and for the checking program | 222 | 486,321 | `b7860ce3c562812e3ed80c42a914afece68d0e9faac2cc5fc9736ef266f01f38` |
| `results/` | Raw outputs of the runs in `log/runs.md`. They show states that resemble hidden faults | 42 | 105,019 | `52e187311da47be3b7a49f7efea7de5ddad1b35d60ec8d7904c97ba94dbf2699` |
| `reviews/` | The critics' reviews | 11 | 31,422 | `2c65ca3a250001d800675d38ed1c12f8ddc039347589f74842c9dbc3940c71b8` |
| `notes/` | Reading notes on earlier work, with links. One names possible faults, so closed | 8 | 202,371 | `07af1253af04539bc51585c60791e08531516c89d61fccc35ff15932a60aeb40` |
| `bed/` | The test bed with its private tests | 80 | 1,301,288 | `cfc4dc5c15e31e0341c4635b0c20bc97303471bc7b6a3d08b7e5313976792e86` |
| `briefs/`, `plan/`, `checks/`, `tools/`, `old/`, `archive/` and the pages at the top | Instructions for the writers, sources of the plan pages, helper programs, log, and the full history of the private folder | 37 | about 1.1 million | in `MANIFEST.tsv` |

## From others

- **Outside data sets:** none in use, none stored. The ones compared are in `plan/approved-plan-2026-12-27.html`.
- **Models:** none downloaded, none run, none made.
- **Rival "public script":** `automatic_linux_network_repair` by johndoe6345789, MIT licence. Where to get it, with the exact commit: `work/bed/base/README.md`.

## Only on the temporary machine, and not needed

Downloaded copies of papers and other people's code (1.5 GB, links in `notes/`), six older sets of disks that newer ones replaced, a standard Ubuntu image that anyone can download, and throwaway test folders. They vanish with the machine.
