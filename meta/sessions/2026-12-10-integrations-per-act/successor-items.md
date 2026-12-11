# Successor items — the integrations each act uses

Not this session's. Each is its own piece of work.

| # | Item | Rests on |
|---|---|---|
| S-1 | product-cli authors integrations: where in its phases, and which verbs. After #77's Draft 6 | `DDD-dec-143` |
| S-2 | The How report of stores a reporter finds that no binding ties to a declared integration (in the How examples, `assets-blob` and `exports-bucket`) | `DDD-dec-143` Q-4 |
| S-3 | A classification of fields as personal data, so that a residency demand reaches only the stores that keep personal data | `DDD-dec-143` Q-6 |
| S-4 | An outcome vocabulary for an outward call, with unknown as a value, so that I-5 can say "a scenario shows the unknown outcome" (G2 finding F-1). #81 (PR #134) adds `sdlc:Outcome` and `sdlc:shows` on a scenario, which may carry it | `DDD-dec-143`; `DDD-address-20` (PR #128) |
| S-5 | #119 S-1 uses `sdlc:sourcedFrom` for the channel of a ground-sourced context | `DDD-dec-116`; `DDD-dec-143` Q-5 |
| S-6 | Rule 1's limb warning on `DDD-address-33`: split it, or keep it as ruled | Emil's ruling |

## Overlap with #81 (PR #134)

Both pull requests stack on #111 and add to the same five edition-2 files (`ontology.ttl`,
`shapes.ttl`, `check.py`, `expected-warnings.json`, `README.md`) and to #104's build script. No
term clashes. Whichever lands second merges the first, re-runs
`meta/sessions/2026-12-10-rule-1/build-edition-2.py` (with both hand files), re-writes
`expected-warnings.json` (`acme-shop-6.ttl` will gain I-1 and I-2), and checks the diff is
additions only.
