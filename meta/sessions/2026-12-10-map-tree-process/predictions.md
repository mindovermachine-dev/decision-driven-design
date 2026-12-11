# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss. These were written after reading the issue, the live card on #90's branch, `DDD-address-06` to `-08` and `-12`, and the acme data, and before writing the record, the proposals or any probe.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, the live card at `1c0d31a`, and canon at `v5.15.2`. Nothing outside `meta/sessions/2026-12-10-map-tree-process/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue holds Emil's rulings of 2026-11-21 as Claude's drafting, not his words, except where it quotes him. The record carries them as the issue states them and asks him to confirm at G1 || Held. The issue's footer says it was drafted by Claude from Emil's rulings of 20 to 22 November. Put as Q-1 |
| P-1.2 | No record of the SDLC trial of 2026-11-21 exists on any branch of this repository || Held. No file on any of the 83 branches mentions 2026-11-21 (F-1) |
| P-1.3 | Deliverable 2a's "difference between the act's scope and the map's scope" is already filed by #90 (`DDD-address-12`'s region and the live card's "Two scopes"), so 2a reduces to map and tree || Held (K-2, F-2). 2a reduces to map and tree, and how the two scopes meet in a tree (P-a) |
| P-1.4 | Ruling 3 differs from `DDD-address-08` in more than the limit ruling 4 names: `DDD-address-08` fixes the view by norths and calls a bound optional, and ruling 3 fixes it by one act || Held (F-3). Put as Q-4 and Q-5 |

## Operation 2 — the proposals (deliverable 2) and one probe

Written after operation 1. The probe reads the acme data (`applications/pdlc/graph/acts.ttl`, `applications/sdlc/acts/acts.ttl`) and changes none of it. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | If a composite act's readings are taken as the readings its children take from outside it, both per-tree checks of ruling 2 pass on every tree by construction. They have content only where the parent's readings are declared before it is decomposed. This is the weakest point of proposal b || Held. `probe.py`: 0 failures on the SDLC, build and PDLC trees, by construction; no composite act declares a reading (F-6). The weakest point of the issue; Q-2 |
| P-2.2 | Run on the SDLC tree in the acme data, with the parent's readings derived, the per-tree checks find nothing. The scope check finds at least one reading that leaves the tree for the edge of the How owner's map: o1b's reading of oC || Held, and one more than foreseen: o1b reads oC (the edge), o2b reads o2a (the edge), and o1b reads o1 (split by locus) |
| P-2.3 | The How owner's map's scope cuts the SDLC tree in at least one place inside it: "approve" (o10), held by the locus owner || Held. o10 is the only cut inside the SDLC tree |
| P-2.4 | The live card's trace makes every reading from outside the map's scope a pull. "A cut is a handoff" makes some of those not pulls. The two meet only if the same crossing is a pull in the map and a handoff in the process view || Held. P-c's weakest point: in the map a cut is a pull at the edge, in the view a handoff |
| P-2.5 | Of `DDD-dec-130`'s evaluation items (#99, PR #110), T-9 (composites and seams) can be taken into the card by this issue. T-10 (the records beside the map) and T-11 cannot || Held in part. T-9's second half can be taken in; its first half stays as a check on the method. T-10 and T-11 stay (P-e) |
| P-2.6 | `DDD-dec-134` and `DDD-address-15` are still free on every branch of both repositories when the proposals are written || Missed in part. `DDD-dec-134` is free. `DDD-address-15` is named, with `-14`, in #102's proposals (PR #124), found at the re-check. The proposals name `DDD-address-16`, taken at filing |

## Operation 3 — filing and the card (deliverable 3)

Written 2026-12-10 after the G1 ruling was recorded, before any file under `core/` or `method/` changes.

| # | Prediction | Result |
|---|---|---|
| P-3.1 | `DDD-dec-134` and `DDD-address-16` validate first time. Retiring `DDD-address-08` needs `retired_from: projected` and passes. The validator's warning count rises by at most one, a rule-1 limb candidate on the new claim's statement || Held. Both validated first time; 44 claims, 7 warnings, as before (43 and 7). `DDD-address-16` drew no rule-1 warning |
| P-3.2 | The change to `method/make-an-act-map.md` is additions only: `git diff --numstat` against `1c0d31a` shows 0 deleted lines under `method/` || Held. `git diff --numstat 1c0d31a -- method/`: 210 added, 0 deleted |
| P-3.3 | The plugin gate passes with no re-pin, because the plugin reads at the tag `v0.8.0` || Held. `plugin` gate ok, no re-pin |
| P-3.4 | Drawn with declared readings, the SDLC composite act ("realise a change") fails at least one per-tree check at a stage composite, because the stages' readings as the lifecycle documents state them do not match their children's || Missed in its place, held in its kind. The stages declare no readings, so the checks cannot run at them at all. The failures are at the SDLC: check 1 on the product assurance, check 2 on three readings from the card's act descriptions |
| P-3.5 | No data under `applications/` changes. Every gap the example finds is a finding for #95 || Held. Nothing under `applications/` changed; findings in `successor-items.md`, S-1. Not foreseen: `DDD-address-06`'s fourth falsifier limb meets o10 at locus What (S-2) |

