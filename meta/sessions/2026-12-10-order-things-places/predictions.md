# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss. These were written after reading the issue, the live card on #92's branch at `28eeb40` (with #90's sections), `DDD-address-06` to `-13`, `DDD-dec-52`, `DDD-dec-129` (PR #109), the acme lifecycle data, upstream terms at `v5.15.2`, and the planning project's notes of 2026-10-05 and 2026-11-21 to 2026-11-24, and before writing the record, the proposals or any probe.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, the live card at `28eeb40`, and canon at `v5.15.2`. Nothing outside `meta/sessions/2026-12-10-order-things-places/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue holds Emil's rulings of 2026-11-21, -22 and -24 as Claude's drafting, with his words quoted inside it. Rulings 2, 3 and 4 carry a quotation; ruling 1 carries one ("the issue is multiple things") | |
| P-1.2 | No record of the trial of 2026-11-21 and -22 exists on any branch of this repository, as #92 found for 2026-11-21 | |
| P-1.3 | The "ruling of 2026-10-05" that the issue cites for an open act is not in this repository. It is the planning project's modelling-the-work ruling, of which `DDD-dec-41` records another part only | |
| P-1.4 | The principle of ruling 2 has an earlier statement on `main`: Q31 of `meta/holding-note-ground-axes-rev18.md` ("event sourcing is the split done correctly for data") | |

## Operation 2 — the proposals (deliverable 2) and one probe

Written after operation 1. The probe reads the acme data (`applications/pdlc/graph/acts.ttl`, `applications/sdlc/acts/acts.ttl`, `applications/sdlc/acts/example-record.ttl`, `applications/pdlc/graph/ontology.ttl`) and changes none of it. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | The data's first address axis, `lc:surfaceRead`, is a list of places, not of things. At least one surface, the issue thread, holds the readings of four or more act sites, which change different things: ruling 1 on the data | |
| P-2.2 | The occurrence record's outcome vocabulary (`lc:Verdict`) has no value for unknown, so ruling 3 cannot be recorded on the acme data. At least one act on an external system (dispatch, o3) records "done" | |
| P-2.3 | No act in the acme data applies infrastructure or sends a message out of the system, so the principle's first and third cases have no act on the data to carry them | |
| P-2.4 | The weakest point of the issue is the place: the four things a place fixes (who changes it, who reads it, what is checked, what changes together) are members of upstream `term:arrangement`, which `DDD-address-13` keeps out of the address. Yet the data puts the surface in the address | |
| P-2.5 | Ruling 4 makes the order a precursor inside move 1, so the four moves are not reordered or added to, and `DDD-dec-129`'s count for 1.0 is unchanged if Emil accepts that reading | |
| P-2.6 | `DDD-dec-135`, `DDD-address-19` and `-20` are still free on every branch of both repositories when the proposals are written | |
