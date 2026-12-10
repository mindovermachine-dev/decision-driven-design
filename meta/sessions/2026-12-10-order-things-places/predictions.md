# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss. These were written after reading the issue, the live card on #92's branch at `28eeb40` (with #90's sections), `DDD-address-06` to `-13`, `DDD-dec-52`, `DDD-dec-129` (PR #109), the acme lifecycle data, upstream terms at `v5.15.2`, and the planning project's notes of 2026-10-05 and 2026-11-21 to 2026-11-24, and before writing the record, the proposals or any probe.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, the live card at `28eeb40`, and canon at `v5.15.2`. Nothing outside `meta/sessions/2026-12-10-order-things-places/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue holds Emil's rulings of 2026-11-21, -22 and -24 as Claude's drafting, with his words quoted inside it. Rulings 2, 3 and 4 carry a quotation; ruling 1 carries one ("the issue is multiple things") || Held. R-2, R-3 and R-4 carry quotations; R-1 carries "the issue is multiple things". The footer says Claude drafted it. Put as Q-1 |
| P-1.2 | No record of the trial of 2026-11-21 and -22 exists on any branch of this repository, as #92 found for 2026-11-21 || Held. Files on all 85 branches that name 2026-11-21 or -22 quote the issues; the v0.8.0 release session found the same (F-1) |
| P-1.3 | The "ruling of 2026-10-05" that the issue cites for an open act is not in this repository. It is the planning project's modelling-the-work ruling, of which `DDD-dec-41` records another part only || Held. Only `DDD-dec-41` names 2026-10-05, for another part of that ruling. The repository's word for an open act is upstream `term:closure` (F-2) |
| P-1.4 | The principle of ruling 2 has an earlier statement on `main`: Q31 of `meta/holding-note-ground-axes-rev18.md` ("event sourcing is the split done correctly for data") || Held. Q31 of the holding note, headed "(Emil)" (F-3). Upstream `core/08-projections.md` also names event sourcing once |

## Operation 2 — the proposals (deliverable 2) and one probe

Written after operation 1. The probe reads the acme data (`applications/pdlc/graph/acts.ttl`, `applications/sdlc/acts/acts.ttl`, `applications/sdlc/acts/example-record.ttl`, `applications/pdlc/graph/ontology.ttl`) and changes none of it. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | The data's first address axis, `lc:surfaceRead`, is a list of places, not of things. At least one surface, the issue thread, holds the readings of four or more act sites, which change different things: ruling 1 on the data || Held. The issue thread is read by 7 act sites held by 3 holders, each changing a different thing by its label (F-8). And one more than foreseen: no axis names the thing (F-9) |
| P-2.2 | The occurrence record's outcome vocabulary (`lc:Verdict`) has no value for unknown, so ruling 3 cannot be recorded on the acme data. At least one act on an external system (dispatch, o3) records "done" || Held. Four values, passed, failed, refused and done; none unknown. o3 records "done", o13 "passed" (F-10) |
| P-2.3 | No act in the acme data applies infrastructure or sends a message out of the system, so the principle's first and third cases have no act on the data to carry them || Held for infrastructure. Missed in part for sending out: dispatch (o3) and deploy (o13) are acts on external systems, though neither sends a message in the outbox's sense (F-11) |
| P-2.4 | The weakest point of the issue is the place: the four things a place fixes (who changes it, who reads it, what is checked, what changes together) are members of upstream `term:arrangement`, which `DDD-address-13` keeps out of the address. Yet the data puts the surface in the address || Held, with a second limb: the data shows a place does not fix who may change what it holds, since three holders change the issue thread. The weakest point; Q-4 |
| P-2.5 | Ruling 4 makes the order a precursor inside move 1, so the four moves are not reordered or added to, and `DDD-dec-129`'s count for 1.0 is unchanged if Emil accepts that reading || Held as a proposal: Q-2, recommended. Whether it holds is Emil's ruling |
| P-2.6 | `DDD-dec-135`, `DDD-address-19` and `-20` are still free on every branch of both repositories when the proposals are written || Held. At the re-check (86 branches downstream, 28 upstream) none of the three is named anywhere. The coordinator allocated `DDD-address-19` and `-20` during the session; `DDD-dec-136` is named on another thread's branch |

## Operation 3 — filing and the card (G2)

Written after Emil's G1 ruling and before any file under `core/` or `method/` changes.

| # | Prediction | Result |
|---|---|---|
| P-3.1 | `DDD-dec-135`, `DDD-address-19` and `-20` are still free on every branch of both repositories at filing || Held. Re-checked at filing: no file or mention of any of the three on any branch of either repository, except this branch |
| P-3.2 | The card's changes are additions only: 0 lines deleted under `method/`, and no line filed by `DDD-dec-124`, `-128` or `-134` reworded || Held. `git diff --numstat` on `method/`: 223 added, 0 deleted. New text sits in one superseding section and five new sections |
| P-3.3 | `python3 scripts/ci.py` passes with the two claims and the decision filed, and `validate-claims.py`'s warning count does not grow, since both claims carry a falsifier || Held. `validate-claims.py`: 46 claims, 7 warnings, as before filing (44 claims, 7 warnings). `ci.py`: all gates passed |
| P-3.4 | Nothing under `applications/` changes. The worked example finds, on the acme data, the four findings F-8 to F-11 and nothing that contradicts a G1 ruling || Held. No file under `applications/` changed. The worked example finds F-8 to F-11 again, plus the infrastructure row the entry finds before any act |
