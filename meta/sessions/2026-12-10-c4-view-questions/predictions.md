# Predictions — the two open questions from the C4-style views (#60), 2026-12-10

Written before each operation is run. Results are recorded against each prediction.

## P-1 — the full gate at G1

`python3 scripts/ci.py` passes on the G1 head. The session has added only files under
`meta/sessions/`, which no gate reads.

**Result:** passed, "all gates passed", on the working tree with `proposals.md` added.

## P-2 — the gates at G2

`python3 scripts/validate-claims.py core/decisions/ --decisions` passes with `DDD-dec-126`: its
three `basedOn` ids each name a file on `main`. `python3 scripts/ci.py` passes: `what.md` is prose
no gate hashes, and nothing under `what/` changed.

**Result:** passed. "valid: 105 decisions, ids unique, format rules satisfied"; `scripts/ci.py` "all gates passed".
