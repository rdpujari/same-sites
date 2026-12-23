# Working on Same Sites

Entry for Microscopy Hackathon 3, challenge 1.18: which atomic-column spacings survive smoothing of STEM images, and a
denoising ensemble that keeps more of them.

## Before you say you are done

Run the `verify` skill (`.claude/skills/verify/SKILL.md`) and report what ran. If a check could not run, say so.

## Do not

- Change a protocol, a lock (`*.lock.json`, `Lock.json`), a stored result or anything in `studies/benchmark/`. Missed
  rules stay in the record.
- Write a number that no file in this repository supports. Name the file behind every number you add or change.
- Widen a claim. Experimental results are agreement with fitted references, not accuracy, and `README.md` lists the limits.
- Change line endings. `.gitattributes` turns conversion off, and hashes and byte comparisons depend on the stored bytes.
- Loosen a pinned version in `requirements.txt`. Several checks compare rebuilt tables byte for byte.
- Push to `main`: the project page is published from it. Work on a branch. The owner decides on the merge.

## Good to know

- The front page, `docs/index.html`, `docs/Summary.pdf` and `Results.ipynb` repeat the same headline numbers. Change them together.
- The verifiers rebuild result files in place. After a full run, `git status` must be clean. If it is not, restore the files.
- `docs/Verify.md` explains every check, `studies/README.md` indexes the studies, `RELEASE.md` records what changed.
- The app has its own pins in `studies/app-118/requirements.txt`. Keep the two environments apart.
