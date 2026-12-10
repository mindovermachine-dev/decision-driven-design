# Proposals for G1

Every row here is `[PROPOSED]`. Claude proposes; Emil rules. Each recommendation is Claude's, and
is marked `UNVERIFIED — Emil review` where canon or a ruling does not settle it. Read at `a343df5` (#102's G2 head, which adds P7's readout to the method),
pin `v5.15.2`. The rulings this rests on are the issue's 1 to 5 (Emil, 2026-12-05), verbatim in
`prompt.md`, and `DDD-dec-132` (constraint sets, #102), filed on PR #124 and not yet landed.

## Weakest point first

**P2's three landings are not enough, and the defect landing names the wrong signer.** The
repository's own corrections (F-4) hit three cases P2 has no row for: a correction to the map
itself, a correction that exposes two specifications in conflict, and a correction that one holder
makes and another holder rejects. The third is the overfitting risk the issue names, seen in the
record: at K-2 Emil withdrew a reason when the occupant caught it against canon. And in the PDLC
the defect question is already ruled as the What owner's verdict at oC (`DDD-flow-03`), not the How
owner's (F-3). Q-1 to Q-3 repair P2. If they go the other way, P2 stands as the issue wrote it, and
its first falsifier is recorded as fired on F-4.

The second weak point is the **tacit boundary's ground** (F-2). The issue reads it from a claim that
canon at the pin has retired. Q-6 restates it on `term:floor` and drops the falsifier that aims at
the retired claim.

## Questions the proposals depend on

| # | Question | Recommendation |
|---|---|---|
| Q-1 | Who signs the defect landing? | **The holder of the specification classifies; the How owner signs the fix.** In the PDLC that is the What owner's verdict at oC (`DDD-flow-03`), and a "new" verdict reaches the act's principal through o0, ordered by the When owner (F-3). Generally: whoever holds the governing decision says whether it was specified. A fix changes no specification, so it needs no principal beyond the How |
| Q-2 | A correction to the map itself (a missing act, a missing axis, a wrong scope): a fourth landing? | **Yes. The map, signed by the holder of the map's scope** (`DDD-address-06`). It is the landing #102's F-1 and F-2 and #90's two senses of "change locus" needed. It is the commonest kind early, while maps are young. `UNVERIFIED — Emil review` on the signer |
| Q-3 | Two cases that are not changes to any one specification: a correction that exposes two specifications in conflict, and a correction one holder makes and another holder's expected state contradicts | **Neither lands. Both are conflicts, routed as pulls to the holders** (`DDD-address-15`'s shape for two constraints; `DDD-address-11` keeps every holder's expected state). This is the overfitting guard in canon's terms: one reviewer's taste cannot become a rule while another holder's tolerance says otherwise. The promotion (P4) waits on the conflict being settled |
| Q-4 | Is a correction a pull? | **Yes, file it so** (F-1). A correction is a holder's rejection of an output at one act-site: the gap between that holder's expected state and the observed one. Which landing it takes is which state the gap runs to. This gives P2 its ground in canon, and it gives the meter (P9) its unit. `UNVERIFIED — Emil review` |
| Q-5 | P4 says the promoted predicate is "read off what the sites share". Is that mechanical? | **No. The person promoting writes it; the shared axis values are a suggestion.** Two sites at different positions drop every axis they disagree on, and the predicate widens to most of the map (F-6: o7 and o10 give 12 of 13). Before signing, `DDD-dec-132`'s readout shows what else the predicate binds. The threshold (two sites) and "the same correction" stay `[OPEN]` |
| Q-6 | The tacit boundary (weak point 4) | **Restate it on `term:floor` and `term:closure`.** Where a holder's acceptance does not close for the arrangement, the floor is non-zero and some tolerance stays in a head. Harvesting lowers what was merely unstated; it cannot remove the rest. **Drop the fifth falsifier**: a correction that cannot be written as a constraint is canon's non-zero floor, not a counterexample. Replace it with: a correction whose predicate is shown to close for the arrangement, and that still cannot be written as a constraint. "Transfer floor" has no term or claim at the pin; it is not cited (F-2) |
| Q-7 | P7: where is a correction recorded? | **Against the occurrence it rejects.** `lc:Occurrence` already carries the act site and the ground position (F-5). Add the holder, what was rejected, and the landing; keep a holder's rejection apart from a failed check. The vocabulary is G2's, in `applications/sdlc/acts/`, as warnings (`DDD-dec-113`) |

## P1 to P9

| # | Proposal (the issue's) | Recommendation | Filed as |
|---|---|---|---|
| P1 | The act is "revise from a correction": observe, route, propose, rule, supersede | **Adopt.** Ruling 1 makes it a separate act. Routing is reading which gap the correction is (Q-4) | `DDD-dec-139` |
| P2 | Three landings: defect, act, constraint set | **Adopt, with Q-1 to Q-3:** five routes. Defect (classified by the holder of the specification, fixed by the How). Act (the act's principal). Constraint set (the set's owner). Map (the holder of the scope). Conflict (no landing; a pull to the holders) | `DDD-address-27`, the routes; `DDD-dec-139`, the signers |
| P3 | Narrowest landing first | **Adopt.** It is the guard against promoting one observation | `DDD-dec-139` |
| P4 | Promotion at the second site; predicate read off the shared ground | **Adopt with Q-5.** A person writes the predicate; the readout shows its reach before signing; a conflict open on it blocks it (Q-3) | `DDD-dec-139` |
| P5 | A received constraint known general from its source (such as law) goes straight to a set | **Adopt.** It is ruling 1 of #102: received constraints cross the scope's edge, owned by the What | `DDD-dec-139` |
| P6 | A human principal signs every change; tools supply material; the promotion is the decision an elected constraint traces to | **Adopt.** It is the What's rule (tools never change the What) and #102's ruling 3, applied here | `DDD-dec-139` |
| P7 | Every correction is recorded against an act address | **Adopt with Q-7.** Against the occurrence, which already holds the address | `DDD-dec-139`; vocabulary at G2 |
| P8 | An edge case is a ground position at an act site that no declared tolerance and no constraint's predicate covers; a coverage gap, not the occupant's mistake | **Adopt, inside `DDD-address-27`'s region.** With `DDD-address-14` it is computable: an act-site whose effective tolerance is unbounded on the dimension the correction names | `DDD-address-27` |
| P9 | The meter: corrections counted by landing, per period | **Adopt as the test of `DDD-address-28`.** Not built here (out of scope) | `DDD-address-28` |

## The claims

| Id | Statement (draft) | Status |
|---|---|---|
| `DDD-address-27` | A correction is a pull: a holder's rejection of an output at one act-site, the gap between that holder's expected state and the observed one. It lands where the gap runs: against the specified state, a defect; against an unspecified or short specification, the act or a constraint set, the narrowest that holds; against the map's axes or scope, the map; against another holder's expected state or between two specifications, nowhere, as a conflict | Projected. Falsifier: a correction that cannot be stated as a gap between two of the four states, or that fits none of the five routes |
| `DDD-address-28` | As constraint sets grow, the share of corrections that land as defects falls and does not reach zero; corrections relocate from implementation to specification and do not vanish | Projected. Test: the meter (P9). Falsifiers: the issue's second and third |

## The step card: revise from a correction

| Field | Content |
|---|---|
| Step | Revise from a correction. After move 4 and in use; the placement is `[OPEN]` |
| Decision discharged | Where a correction lands, and whether the specification changes. Commitment: a supersession, signed |
| Ground in | The correction, recorded against the occurrence it rejects (holder, content, address); the act's own tolerance; the sets in force; the map's scope |
| Act | Read which gap it is; route by Q-1 to Q-3; propose the change at the narrowest landing; the landing's principal rules; supersede |
| Artefact out | A correction record with its landing; for a change, a decision with its basis; for a promotion, the elected constraint and the decision it traces to |
| Value made visible | The person correcting sees where the correction went and who decides it. The person signing sees whether it has recurred and what a promoted predicate would bind. The map's owner sees where the map is short |
| Cost and relocation | Every correction must be recorded against an address. Demand moves from implementation to specification (`DDD-address-28`), and from occupants to the holders who must settle conflicts |
| Exit check | Every correction has a landing or an open conflict with owners; nothing changes a specification without a signature |
| Principal | The landing's: specification holder, act's principal, set's owner, or scope holder |

## The sustained example

**This repository's own SDLC map** (the record of F-4). The 2026-11-17 session reported the gate
passing on `ci.py` alone; the correction is recorded in the 2026-11-18 pull-and-scope rulings,
against the pushes at o5 and o7 (`SessionBranch`). Read as a gap: the pipeline *specified* `Refs #N` on every commit, and the observed pushes missed it, a
defect. But R-7 point 7 also specified "no issue number on the commits". Two specifications
conflicted, and #80 superseded R-7 point 7: under Q-3 that is the conflict route, settled by the holder. Promoting
"check every workflow, not only `ci.py`" from o5 and o7 binds o4 as well, which is right: o4 also
pushes.

**Acme Shop** cannot run yet. It has no product-in-use act map (#102's F-1), so a correction to,
say, the order confirmation cannot be recorded against an address. It is the example as soon as
that map exists.

## Ids and filing

| Id | Holds | Status |
|---|---|---|
| `DDD-dec-139` | Rulings 1 to 5, and the G1 rulings on Q-1 to Q-7 and P1 to P9 | Allocated by the coordinator; Emil's to rule |
| `DDD-address-27` | The correction as a pull, and its five routes (P2, P8, Q-2 to Q-4) | Projected |
| `DDD-address-28` | Corrections relocate to the specification (the issue's prediction; P9 its test) | Projected |

Each id is checked again on every branch of both repositories at filing.

## What G1 does not settle

- The vocabulary for the correction record (Q-7): G2.
- The method text for the step card: G2, after #90 to #95 and #102's readout amend the same file.
- The promotion threshold and "the same correction": `[OPEN]`.
- Loosening: by `DDD-dec-132` a supersession by the act's principal, so it routes to the act landing. Recorded, not changed.
- Building the meter, a product-in-use act map, and upstream canon.
