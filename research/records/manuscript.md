# Manuscript transfer

After CP2 or a sufficiently complete result, prepare the Offline Model working paper using the common structure of the [manuscript repository](https://github.com/BrandeisPatrick/manuscripts). This is an authorized drafting task. It does not lift the hold on the wider study, permit training or approve submission.

- Keep the source and readable editions together under a stable project directory. Match the repository’s article format, modular LaTeX, PDF, reflowable text, figure values, reading guide, bibliography and clean build instructions. Link the draft to an immutable evidence revision.
- Follow the [manuscript instructions](https://github.com/BrandeisPatrick/manuscripts/blob/main/AGENTS.md) and [project publication rule](../../paper/README.md). Complete two academic review rounds with a revision between them. Check numerical and citation accuracy, all rendered pages and grayscale legibility. Keep notes private.
- Only aggregate, checked evidence is eligible. Preserve exclusions, timeouts, failed starts and the distinction between file checks and adherence to task constraints. Never present these development cases as a general terminal benchmark score.
- Show the finished text to the owner and obtain approval for that version before any public manuscript upload. Use a separate draft branch, leaving the default branch and other papers untouched.

## Destination and current status

After review and approval of the exact finished version, the destination is the public BrandeisPatrick/manuscripts repository. Use a new project draft branch and a separate paper-offline/ folder. Leave main and all other papers unchanged. Retain reviewed source, figures, PDF, reading guide and clean reproduction instructions together. Verify the remote commit and files after transfer. Until clearance, keep the manuscript itself private.

CP2 and CP3 are complete. Include the [registered negative decision](../phases/phase-2/checkpoints/CP3.md) and its limits in the working paper. No manuscript transfer has taken place. The paper distinguishes development evidence and engineering checks from formal benchmark results. The publication gate applies to a public draft branch as well.

## Draft progress

Use the [fixed evidence revision](https://github.com/BrandeisPatrick/paper-offline/commit/762fdb39220109b93ce51f92bb988aa245abb8d1) for the article. This is a separate $0 drafting task following Phase 2. The paper and its source stay in the original project's private preparation folder until the owner reads and clears the exact version. The public records do not contain the paper or any private material.

Two independent internal review rounds, separated by revision, are complete. Both pinned result tables reproduce the paper's aggregate data. The [supplemental audit](https://github.com/BrandeisPatrick/paper-offline/blob/2eef65521301f390fa0c0eae3369a19cde0027db/research/records/checks.md) separates control and event evidence from those tables. A clean build reproduced the five-page PDF byte for byte. All pages were checked in color and grayscale. All 20 packaged files and their local links were checked after extraction. No external peer review or manuscript upload has occurred.

### Owner review version · SHA-256

| Item | Digest |
| --- | --- |
| PDF | `a513df0cb9a46e39930c93af772eff030cab8a1d0f3bbb38e7412df32366c9fc` |
| Reflowable text | `0404b319fb1586c4d504c6c78c92f434d602d56aa35cd09114168d37c8a02497` |
| Source and editions archive | `aac1b3e69d93365894c5fa5082e923045b24f574f819cd565366b8e8e39281f2` |
| Separate proposed index entry | `8e53636a5647a8dfc2b4e45f125a2ddbc76edebe5b4c48157b2197b576ebecad` |

### Next step

The paper is ready for owner review. Keep the draft private until the owner has read and approved this version. After approval, recheck the manuscript repository and transfer the reviewed folder to `draft/paper-offline` under `paper-offline/` with its index entry. Verify the remote commit and files. Leave main and the other papers unchanged. No pull request or merge.
