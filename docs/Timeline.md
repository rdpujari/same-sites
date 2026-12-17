# Timeline and frame numbers

Rohitdutt Pujari · challenge 1.18 · [Front page](../README.md) · [Study index](../studies/README.md)

## Frame numbers

Frames are numbered from 1 here, in the apps and in the December 16 and 17 studies. The archived benchmark, its viewer, `check.py` and the video count from 0. Their "frame 03" is frame 4 here, file `particlelocseg-experimental-00003-original`. The archived files are hash-locked, so they keep their numbering.

## Timeline

Every row is a commit on the development branch, with its own date and subject line unaltered. The public copy is a snapshot without that history, so the commit hashes identify rows here and cannot be opened in it. Times are Central European Time. The coding launch was 15 December at 16:00.

| Commit | Date | Subject |
|---|---|---|
| `f6ad413` | 15 Dec 17:41 | Trace missing spacings from raw STEM columns to benchmark scores |
| `8993fda` | 15 Dec 17:42 | Add paired spacing audit, counterexamples and CPU replay with fixed inputs |
| `4cccead` | 15 Dec 17:47 | Test pixel evidence at fixed coverage and report failed lattice controls |
| `8429b1e` | 15 Dec 17:53 | Show six lost endpoints and test the claims in the reproduction guide |
| `018a5d1` | 15 Dec 17:59 | Clarify prior image reuse and the scope of the assignment review |
| `7e911a7` | 15 Dec 18:24 | Trace unsupported measurements to missing matches and changes in neighbour order |
| `17213bb` | 15 Dec 19:04 | Check a five-site displacement against fitted Sm-BFO cells and test which warnings transfer |
| `89b7af4` | 15 Dec 19:14 | Trace the Valency citation search to the detector count comparison |
| `b750fc1` | 15 Dec 19:43 | Predict five-site displacement errors and test the bounds on separate SrTiO3 scans |
| `e5dd24d` | 15 Dec 22:11 | Test how reference choice changes displacement coverage and add narrated demo |
| `19b4c48` | 15 Dec 22:50 | Test calibration on a separate 500-frame acquisition and quantify shift recovery |
| `e44b912` | 16 Dec 00:17 | Lead with paired STEM spacing errors, losses and the frame 03 replay |
| `a03d90f` | 16 Dec 01:04 | State what the radius transfer test shows, list limits and map the repository |
| `6d340a6` | 16 Dec 01:24 | Reword supplement labels and link the compressed prediction table |
| `0e0e841` | 16 Dec 01:57 | Measure signed response to imposed Ti and column shifts and update the experimental briefing |
| `3d49281` | 16 Dec 02:04 | Check axis sensitivity by transposing the same noiseless images and qualify the displacement response |
| `6ae30d9` | 16 Dec 16:05 | Add thermal thickness study and exploratory trust tool for 1.18 |
| `47336ee` | 16 Dec 16:30 | Add pre-registered denoiser comparison for 1.18 |
| `0552a3a` | 16 Dec 17:24 | Add smoothing check and requested evidence figures for 1.18 |
| `b0355d0` | 16 Dec 17:26 | Link the five follow-up studies from the README |
| `878903c` | 16 Dec 23:01 | Add cutoff rule study and cutoff audit app for 1.18 |
| `c689765` | 16 Dec 23:06 | Add the cutoff sweep and two new studies to the README |

No commit predates the launch. The baseline and the first evaluation ran on 14 and 15 December before it and entered the repository in the first commits above. Their own notes say so: the [evaluation protocol](../studies/benchmark/evidence/atoms/Protocol.md) and [confirmation](../studies/benchmark/evidence/atoms/Confirmation.md) are dated 15 December and marked pre-launch, and the [Valency search](Valency.md) is dated 14 December. Later paired and identity analyses reused data examined before the launch. The 500-frame check and the paired simulations followed it. Everything from `6ae30d9` on, including the cutoff finding, the thermal study and both apps, was done on 16 and 17 December. The changes of 17 December are listed in [RELEASE.md](../RELEASE.md).
