# Predictions — product-cli's verbs as acts (#77), 2026-12-10

Written before each operation is run. Results are recorded against each prediction.

## P-a — the full gate at G1

`python3 scripts/ci.py` passes on the G1 head. The session adds only files under
`meta/sessions/2026-12-10-product-cli-verbs-as-acts/` and a row in `meta/sessions/README.md`. No
gate reads either: no claim, decision, `what/`, `how-examples/` or fixture changes.

**Result:** passed, all gates, on the working tree with every G1 file in place.

## P-b — `pipeline (devcontainer)` on the pushed G1 head

It passes, for the reason P-a gives. The `agent review` check is expected to fail at start-up, as
it has on every pull request since 2026-12-10, for a reason unrelated to this branch.

**Result:** passed on `96f76da`. `agent review` did not report a check run on that head.

## P-c — decision validation at G2

`python3 scripts/validate-claims.py core/decisions/ --decisions` passes with `DDD-dec-140` added.
Its four `basedOn` entries each name a file on `main`.

**Result:** passed. "valid: 106 decisions, ids unique, format rules satisfied".

## P-d — the full gate at G2

`python3 scripts/ci.py` passes. The decision is new; `product-definition.md` and `authority.md`
are prose that no gate hashes; no claim, `what/`, `how-examples/` or fixture changes.

**Result:** passed, "all gates passed", on the working tree with every G2 change applied.
