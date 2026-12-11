# Predictions — the version rule without ten steps, 2026-12-10

Written before each operation. Scored in the pull request.

| # | Operation | Prediction |
|---|---|---|
| 1 | `python3 scripts/ci.py` after G1's files (session record only, nothing under `core/`) | Every gate passes. No claim, decision or method file is touched |
| 2 | Decision ids at G1 | `main` up to `DDD-dec-124`; `DDD-dec-125` on #105's branch only; no other branch above it. Not reserved: checked again at G2 |

## Step 2, written before the operations

| # | Operation | Prediction |
|---|---|---|
| 3 | `validate-claims.py core/decisions/ --decisions` with `DDD-dec-129` | Passes; every `basedOn` entry resolves (`DDD-dec-111`) |
| 4 | `python3 scripts/ci.py` at the head | Every gate passes |
| 5 | canon's steps of `validate`, SDK 10.0.404, `CI=true`: tests, `changelog --check`, `issue-refs --basis`, `check --compare` | Pass. `issue-refs` finds `Refs #97` on every commit, and a `Basis:` line on the one commit that touches `core/` |
