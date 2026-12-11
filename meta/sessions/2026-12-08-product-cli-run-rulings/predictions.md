# Predictions — the rulings for product-cli's steps 1 to 8 run, 2026-12-08

Written before each operation is run. Results are recorded against each prediction.

**A miss, recorded first.** P-1 and P-2 were written after their first runs, not before. The
session ran the decision validator and the full gate as it went, and wrote this file afterwards.
What is below for P-1 and P-2 is what the session expected at the time, stated after the fact, so
neither counts as a prediction. P-3 and P-4 were written before their operations.

## P-1 — decision validation

`python3 scripts/validate-claims.py core/decisions/ --decisions` passes with `DDD-dec-125` added.
Its eight `basedOn` entries each name a file in `core/decisions/`, checked by reading each before
writing.

**Result:** passed. "valid: 105 decisions, ids unique, format rules satisfied".

## P-2 — the full gate

`python3 scripts/ci.py` passes. The session changes no claim, no file under `what/` or
`how-examples/`, and no fixture. `what.md`, `how.md`, `authority.md` and `sdlc.md` are prose that
no gate hashes.

**Result:** passed, all eight gates, on the working tree with every change applied. The baseline
on `bf563f6` needed `ssh-keygen` installed and `git fetch --force --tags origin` first
(`bootstrap.md`); neither concerned a file this session changed.

## P-3 — `pipeline (devcontainer)` on the pushed head

It passes. It runs `scripts/ci.py` and the canon gates, which this session could not run (no .NET
SDK in its container).
- `canon issue-refs`: every commit carries `Refs #105`.
- `canon issue-refs --basis`: the one commit that touches `core/` carries a `Basis:` line whose
  ids resolve.
- `canon changelog --check`: no release descriptor is added, so `CHANGELOG.md` still matches.
- `canon check --compare`: the ported gates agree with `scripts/ci.py`, as on `main`.

Weakest point: a canon gate that reads the `ddd:doc` blocks or the prose of `applications/`, which
this session did not find in `tools/canon/DESIGN.md` and could not run.

**Result:** recorded in the pull request, after the run.

## P-4 — the commits show as verified on GitHub

They do. The session signs with its own SSH key as `Claude <noreply@anthropic.com>`, an address
`.github/identities.json` lists for agent sessions. Weakest point: that key may not be registered
on any GitHub account, in which case the `Signed Commits` ruleset refuses the head at landing, and
the commits have to be re-signed by a session that holds the registered key.

**Result:** recorded in the pull request, after the push.
