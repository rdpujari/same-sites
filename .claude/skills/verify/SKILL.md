---
name: verify
description: Check the Same Sites repository - archived file hashes, the audit app and the offline checks behind the front-page numbers. Use after any change, and before a commit or pull request.
---

# Verify

Use Python 3.14 with the root `requirements.txt` in its own virtual environment.

| When | Command | Time |
|---|---|---|
| Every change | `python verify.py --quick` | under half a minute |
| A number, a study or a script changed, or before a release | `python verify.py` | about eleven minutes or more |

- The full run belongs on Windows. The stored tables use Windows line endings and several checks compare bytes, so on Linux
  and macOS it can fail on line endings alone. That is a known gap (`RELEASE.md`), not a new error. The quick run works everywhere.
- `studies/evidence-118` and `studies/convergence-118` compare rebuilt floating-point files byte for byte. On another machine
  the last digits can differ (below 2e-14 when measured), and the check then fails although the result is the same. CI reports
  these two without blocking. Any larger difference is real.
- It stops at the first failure and prints the script's output. Fix the cause. Do not edit a stored result to match.
- Afterwards run `git status`. The checks rebuild files in place, so anything listed that you did not change must be restored.

Report the last line, the platform, and anything that did not run.
