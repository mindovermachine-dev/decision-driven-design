# Predictions — product-cli's definition, Draft 7, 2026-12-11

Written before each operation is run. Results are recorded against each prediction.

## P-0 — baseline

`python3 scripts/ci.py` passes on `4439825` once `openssh-client` and `scripts/requirements.txt`
are installed and tags fetched.

**Result:** passed, "all gates passed", exit 0. Run before the charter's commit; written after it,
so it is a record, not a prediction.

## P-1 — the first filing, on `4439825`, withdrawn

With Q1 to Q30 filed as `DDD-dec-140` and Draft 6 applied on `4439825`, decision validation and
`ci.py` pass.

**Result:** both passed ("valid: 106 decisions"; "all gates passed"), head `f554fa8`. Withdrawn at
M-3 (findings.md F-1); not on this branch.

## P-2 — decision validation, on #133

`python3 scripts/validate-claims.py core/decisions/ --decisions` passes with `DDD-dec-145` added on
top of #133's `DDD-dec-140`: 107 decisions, ids unique.

**Result:** passed. "valid: 107 decisions, ids unique, format rules satisfied".

## P-3 — the full gate

`python3 scripts/ci.py` passes on the working tree with every change applied. No claim, nothing
under `what/` or `how-examples/`, and no fixture changes.

**Result:** passed, "all gates passed", on the working tree with every change applied.

## P-4 — `pipeline (devcontainer)` on the pushed head

It passes, for the reason P-3 gives.

**Result:** (recorded in the pull request)
