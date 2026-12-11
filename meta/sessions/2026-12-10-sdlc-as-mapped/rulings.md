# Rulings — the SDLC as mapped, 2026-12-10

Deliverable 1 of #95. Emil's rulings are recorded here as they reach the session, before any act on them. The rulings given before the session are first. G1 and G2 rulings are added below them when given, verbatim.

## Before the session: the trial of 2026-11-21 to -23

On 2026-11-21 to -23 Emil tried the four moves on the SDLC in the planning project. The wording below is the issue's, verbatim. The issue was drafted by Claude from Emil's rulings ("Drafted by Claude in the planning project, from Emil's rulings of 20 to 22 November 2026"), so it is Claude's statement of his rulings, except where it quotes him. Whether it stands as the record is put to him at G1 (`proposals.md`, Q-1). No record of the trial exists on any branch of this repository (#93's F-1, checked again here).

The footer names 20 to 22 November, but rulings 8 to 10 are dated 2026-11-23 in the body. The body's dates are taken.

### Ruled

| # | Ruling, as the issue states it | Emil's words, as the issue quotes them | Bears on |
|---|---|---|---|
| R-1 | (2026-11-21.) User acceptance happens in production, behind a feature flag. It is the What's acceptance. The release toggle is the When's. The What does user acceptance, and then the When can release | — | P-a, P-c; F-12 |
| R-2 | (2026-11-21.) We need infrastructure as code in our SDLC | — | P-d |
| R-3 | (2026-11-21.) The infrastructure declaration lives in the same repository as the code and changes in the same commit | — | P-d |
| R-4 | (2026-11-21.) Applying infrastructure is its own act | "A deployment pipeline is a series of acts." | P-c, P-d |
| R-5 | (2026-11-21.) Deployment slots are what shields production from a deployment | — | P-e |
| R-6 | (2026-11-22.) The scope of the SDLC map is the list of decisions under "The map's scope" in the issue | — | P-a |
| R-7 | (2026-11-22.) User acceptance must be inside the SDLC | "Which is a big issue but one we must handle." | P-a; Q-2 |
| R-8 | (2026-11-23.) User acceptance is only needed when the tolerance cannot be specified | "is only needed when the tolerance can't be specified and only exists in a human's head." | P-a, P-b |
| R-9 | (2026-11-23.) User acceptance is per new feature | — | Q-3 |
| R-10 | (2026-11-23.) The unit of user acceptance is the new change that has to be shipped to production | "We have a specification that is a bunch of decisions that has been made or should be made. If the specification is not complete, might just be an intent written in one line, then verifying it can only be done by the one who wrote that line, because they are the ones who will be able to see if the decisions that has been made in the implementation are what they expected." | P-a; Q-3 |

### Stated by Emil, not ruled

- This shows why we do trunk-based development.
- (2026-11-22, replaced by R-8 the next day.) User acceptance inside the SDLC "is only needed when the specification isn't complete. So only by having a complete specification can we move the UAT out of the SDLC." Asked whether that was a ruling, Emil answered no.
- There are many issues with infrastructure deployment. A separate environment to ensure it works as expected is almost always needed for deployments that change things like networking and SQL databases.
- A SQL database deployment with a schema change is one of the most dangerous deployments, because it can remove the foundation for the entire application.
- That is the specific problem with a SQL database. Event sourcing handles most of the issues.

Emil confirmed at G2 of #88 that the axis that splits an act is a ground axis, never the occupant (the issue's update of 2026-11-24). That is recorded in #88's session, not here, and is cited as such.

### Proposed by Claude in the issue, not ruled

The issue's list, with its wording, is in `prompt.md`. Nothing in `proposals.md` builds on it as a ruling.

### Rulings of other sessions this one builds on

| Ruling | Where | Used for |
|---|---|---|
| #93's G1, "Accept all recommendations", 2026-12-10 at 17:05 UTC: a place is part of the arrangement, not the address (its Q-4); the principle "keep what cannot be restored small, and only ever add to it" filed as `DDD-address-19`; the recorded outcome of an outward act, with unknown, filed as `DDD-address-20` | #93's thread; being filed on `claude/project-thread-1urlal` (bootstrap V-5) | P-b, P-d, P-f |
| #92's G1, 2026-12-10: the process as a view of one act's decomposition that may run past the map's scope (`DDD-address-16`); "realise a change" is the SDLC composite act | `DDD-dec-134` | P-a |
| #90's G1, 2026-12-10: the act's scope; the address answers five of the six questions, never the arrangement (`DDD-address-13`); read before changing (`DDD-address-12`) | `DDD-dec-128` | P-b, P-c |

## Corrections, with attribution

| # | Correction | By | Where |
|---|---|---|---|
| K-1 | The issue says "step 1's card" and "the method's cards". Since `DDD-dec-124` the live card is `method/make-an-act-map.md` | The issue's update of 2026-11-24 | `prompt.md` |
| K-2 | Withdrawn on 2026-11-23: that the unit of user acceptance is the release toggle, and that it follows the kind of demand | Claude, recorded in the issue | `prompt.md` |
| K-3 | The issue listed who may change the SDLC's own rules as open. `sdlc.md` §10 already answers it: How, one layer up, accepted by the How owner under a stricter rule | Claude, recorded in the issue ("Claude had listed it as open without reading §10") | `prompt.md`, findings |
| K-4 | The issue's scope table reads "A scope is the list of decisions the people doing the work can make without asking anyone else (`DDD-address-06`)". `DDD-address-06`'s region says "the decisions its holders take". The issue's gloss narrows "holders" to "the people doing the work". The difference decides Q-2 | Claude, on reading `DDD-address-06` | Q-2 |
| K-5 | The issue's "The order How, What, When follows from the four states" is written before `DDD-address-11` was filed with its four states (specified, actual, observed, expected). It is read under that claim, and #91's open proposals on the states at each act (PR #125) are not built on | Claude, on reading `DDD-address-11` | P-c |
| K-6 | The issue's "Records" item, that the occurrence record "could also be replayed", is #94's (the audit log and the event source), which runs in parallel. Not proposed here | Claude, on the issue's own scope line and #93's | P-f |

## Findings on filed material, at arrival

The issue's own findings are in `prompt.md`, "Findings on filed material", and are not repeated. These are added.

| # | Finding | Checked |
|---|---|---|
| F-1 | No file on any branch of this repository holds the trial of 2026-11-21 to -23 | `git grep` over all 86 remote branches, 2026-12-10 |
| F-2 | #90 handed four findings to #95 (its S-4): no axis answers tolerance or assurance; o5 declares one reading where its description lists eight; no act on the map decides the checks (o5's reading 5); none declares the material (reading 7) | `meta/sessions/2026-12-10-describe-an-act/successor-items.md` |
| F-3 | #92 handed six (its S-1): no act reads the product assurance; o5's tests and material and oG's advisories are not readings of the SDLC; the stages declare no readings; no composite act has a position on the axes; o11's reading of o10 at locus What is a pull with no pull statement; whether the SDLC's three outputs are one outcome | `meta/sessions/2026-12-10-map-tree-process/successor-items.md` |
| F-4 | #93 handed four (its F-8 to F-11): the first address axis, `lc:surfaceRead`, is a list of places; no axis names the thing; `lc:Verdict` has no unknown and is named for an outcome; no act applies infrastructure | `meta/sessions/2026-12-10-order-things-places/rulings.md` |
| F-5 | `probe.py`, earlier reads. `lc:readsEarlier` is on oG and o11 among the SDLC's 13 act sites, and on o1, o2a, oC and oS in the PDLC. o5 reads nothing earlier, though each o5 starts from main as earlier o12 occurrences left it | `probe.py` |
| F-6 | `probe.py`, infrastructure. No label of the 21 act sites names infrastructure, a slot, an environment, a swap, provisioning or a platform. o13 is one act site, "deploy main to production, dark behind a toggle", reading o12 only | `probe.py` |
| F-7 | `probe.py`, things. Of the issue's 17 things, 11 have an act site that changes no other thing. o5 changes four, in three places: the run report (issue), the code and How decisions and the infrastructure declaration (branch), the proposed SHA (candidate). Its address names one surface, the session branch | `probe.py` |
| F-8 | `probe.py`, user acceptance. oR is at layer path PDLC, held by the What owner, at production · What · owner scope, and recurs "per toggle". R-7 puts it inside the SDLC, and R-9 and R-10 make it per change, not per toggle | `probe.py`; `applications/pdlc/graph/acts.ttl` |
| F-9 | `probe.py`, outcomes. o3 records "done" and o13 "passed" in the example record. The four values have no unknown. Same as #93's F-10 | `probe.py` |
| F-10 | `sdlc.md` §13's bootstrap header already carries "the implementation-assurance level" per issue. So assurance is declared on the issue, as the locus is, but the address does not carry it | `applications/sdlc/sdlc.md` §13, §2 |
| F-11 | `DDD-address-06` makes the scope "the decisions its holders take" and a decision outside it "world to the map", reaching the map "only as ground crossing its edge". `DDD-address-16` lets the process run past the scope, with cuts as handoffs. #92's worked example already found o10 at locus What to be a cut inside the SDLC's tree | `core/claims/DDD-address-06.yaml`, `-16`; the live card's "realise a change" |
| F-12 | `pdlc.md` §12 makes o16 refuse a turning-on without a ready-for-users verdict, and `sdlc.md` §7 makes the toggle store enforce it. R-1's order ("the What does user acceptance, and then the When can release") is already filed, at the PDLC's layer | `applications/sdlc/sdlc.md` §7; `applications/pdlc/graph/acts.ttl` (o16 depends on oR) |

## G1, 2026-12-10

Ruled by Emil on a decision card in this thread at 18:15 UTC. The card's question and the option he chose, verbatim:

> Rule #95's G1: accept the recommendations in proposals.md?
>
> **Accept all recommendations** — I file DDD-dec-138, DDD-address-25 and -26, and change applications/sdlc/ by supersession, with the acme stock change as the example.

Read as: Q-1 to Q-6 take their recommended answers, and P-a to P-f stand as proposed (`proposals.md`, Part C). That includes the items `proposals.md` marks `UNVERIFIED — Emil review` inside an accepted proposal: they are carried into the filing as written, and each keeps its mark there, since the card ruled the recommendations and did not confirm the reasoning item by item.
