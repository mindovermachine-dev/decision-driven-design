# Rulings — the method's order, things and places, 2026-12-10

Deliverable 1 of #93. Emil's rulings are recorded here as they reach the session, before any act on them. The rulings given before the session are first. G1 and G2 rulings are added below them when given, verbatim.

## Before the session: the trial of 2026-11-21 and -22

On 2026-11-21 and -22 Emil tried the four moves on the SDLC in the planning project. The wording below is the issue's, verbatim. The issue was drafted by Claude from Emil's rulings ("Drafted by Claude in the planning project, from Emil's rulings of 20 to 22 November 2026"), so it is Claude's statement of his rulings, except where it quotes him. Whether it stands as the record is put to him at G1 (`proposals.md`, Q-1). No record of the trial exists on any branch of this repository (F-1).

### Ruled, 2026-11-21, -22 and -24

| # | Ruling, as the issue states it | Emil's words, as the issue quotes them | Bears on |
|---|---|---|---|
| R-1 | A place is not a thing. One place can hold several things we act on, each with its own pull | "The issue is multiple things" | P-b; Q-3 |
| R-2 | Infrastructure as code and event sourcing are one principle: keep what cannot be restored small, and only ever add to it | "We also do it for sending messages out of the system. The outbox pattern is the same." | P-d; Q-5 |
| R-3 | An act on an external system records what came back as succeeded, failed or unknown | "Unknown is a value and it's an important distinction to make." | P-e |
| R-4 | (2026-11-24, after `DDD-dec-124` landed.) The order of 2026-11-21 and the four moves are both true | "the ruling on the 21st is a precursor to the other - if we cant find our where to place our acts start with what we act on then we can define the ground axes. they compliment each other" | P-a; Q-2 |

The planning project's notes give R-2's answer as "2. Yes - its the same", to a question that named "keep the irreplaceable small and only ever add to it". The issue's "what cannot be restored" is Claude's rewording of "the irreplaceable". Put to Emil with Q-1.

### Stated by Emil, not ruled

- The order: "identify the change locuses and the determination pull for those and place the acts". (P-a.)
- Where we place a thing is important as well. "Everything as code is an example of us wanting to have the things we change often to live together." (P-c.)
- What is usually missing: when we call an external system to do something, we keep no record of whether it succeeded, so we do not know whether to retry the act at a later stage. (P-e.)

### Proposed by Claude in the issue, not ruled

The issue's list, with its wording, is in `prompt.md`. Nothing in `proposals.md` builds on it as a ruling.

## Corrections, with attribution

| # | Correction | By | Where |
|---|---|---|---|
| K-1 | The issue says "step 1's card" and "the method's cards". Since `DDD-dec-124` the live card is `method/make-an-act-map.md` | The issue's update of 2026-11-24 | `prompt.md` |
| K-2 | Withdrawn on 2026-11-24: that the order of 2026-11-21 replaces the four moves, and that it is a way of doing move 4 | Claude, recorded in the issue | `prompt.md`, "The order" |
| K-3 | "Change locus" in Emil's sentence on the order is the thing acted on, not the SDLC data's `lc:changeLocus` (the tuple coordinate a change moves). #90 found the two senses and filed the first as "what we act on" (`DDD-dec-128`; the live card's A-5). This record reads "the change locuses" as "the things we act on" | Claude, on reading #90's branch | Q-3 |
| K-4 | The issue's "An act on an external system must be safe to repeat" (Claude's, not ruled) is narrower than `DDD-address-12`. A retry is an act. It reads the outside thing as it stands before acting again, unless the tolerance is stated elsewhere. Being safe to repeat is one way the tolerance is stated elsewhere, not the only way to retry | Claude, on reading `DDD-address-12` | P-e |
| K-5 | The issue's "An act that only judges leaves a record, and the record is the thing it acts on" (Claude's) must meet `DDD-dec-52`: a verdict is computed, never stored. What a judging act leaves is the record of the declaration and the ground reading it judged over, not the verdict | Claude, on reading `DDD-dec-52` | P-a |

## Findings on filed material, at arrival

| # | Finding | Checked |
|---|---|---|
| F-1 | No file on any branch of this repository holds the trial of 2026-11-21 and -22. Files that name those dates quote the issues. The release session of 2026-11-24 found the same: "Those rulings are in issue bodies only" (`meta/sessions/2026-11-24-release-v0.8.0/findings.md`, F-6) | `git grep` over all 85 remote branches, 2026-12-10 |
| F-2 | The "ruling of 2026-10-05" that the issue cites for an open act is not in this repository. It is the planning project's modelling-the-work ruling, of which `DDD-dec-41` records one other part ("stating an act's tolerance forces the ground it needs"). The planning project's notes record the part the issue means as: "open/closed is the first thing done for an act; to describe an act you usually have to add a proxy decision in order to close it". The repository's word for it is upstream `term:closure` (settled): closed for an arrangement "when the relevant ground is observable and adequacy can be evaluated" | As F-1, and canon at `v5.15.2` |
| F-3 | The principle of R-2 has an earlier statement on `main`. Q31 of `meta/holding-note-ground-axes-rev18.md`, headed "(Emil)", says "event sourcing is the split done correctly for data", and "anything that cannot be rebuilt from retained acts is a projection whose authority was destroyed". Its status is a holding note's, not a filed claim. Upstream `core/08-projections.md` names event sourcing once, as opening "the time axis" | `main` at `bf563f6`; upstream at `v5.15.2` |
| F-4 | The live card already has a foothold for R-4. #90's six questions (`DDD-dec-128`) make move 1's axes come from questions asked at the act, and the first is "Task: What do we act on, and to what end?" R-4 asks that question before any act is placed | #92's branch at `28eeb40` |
| F-5 | `DDD-dec-129` (#97, PR #109, not landed) makes a move added, removed or reordered MINOR below 1.0 and MAJOR from 1.0, and counts 1.0 when every move on the live card is ruled. Its proposals name #93 as the reason the set of moves can still change | `claude/project-thread-vof1bh` at `a6b8d7f` |
| F-6 | `DDD-address-12` (#90, projected) is the ruling R-2's principle rests on: an act reads the thing it acts on, unless the tolerance is stated elsewhere, "as … a redeployment from scratch whose declaration states the whole of what is to stand" | #90's branch at `1c0d31a` |
| F-7 | Upstream `term:presumed-discharge` (**draft** at the pin) names the record that cannot tell "applied and satisfied" from "never reached". A recorded "done" on a call whose answer never came is that record | Canon at `v5.15.2` |
| F-8 | `probe.py`, places. The first address axis of the acme data, `lc:surfaceRead`, is "the surface the act reads its ground from". Its values are places: option pool, issue thread, session branch, candidate, trunk, production, use site. The issue thread is read by 7 act sites held by 3 holders (locus owner, How owner, When owner), each of which, by its label, changes a different thing: the framing, the plan, the allocation label, the dispatch, a direction, an own-ground issue, a scope cut | `probe.py` |
| F-9 | `probe.py`, things. The data's `lc:changeLocus` is "declared" at 13 of 21 act sites and "none" at 5. It says which coordinate a change moves, not which thing. So the address can name a place and a coordinate, and no axis names the thing | `probe.py` |
| F-10 | `probe.py`, outcomes. The outcome vocabulary is `lc:Verdict` with four values: passed, failed, refused, done. None is unknown, and `shapes.ttl` requires exactly one per occurrence. Dispatch (o3), which starts a session in another system, records "done"; deploy (o13) records "passed". The data cannot hold R-3. The class is named "verdict" and commented "An occurrence's outcome", which upstream `term:outcome` keeps apart from a verdict | `probe.py`; `applications/sdlc/acts/shapes.ttl` |
| F-11 | No act in the acme data applies infrastructure, and none sends a message out of the system other than dispatch and deploy. Emil ruled on 2026-11-21 that the SDLC needs infrastructure as code, and that applying it is its own act; that is #95's, not this issue's | `probe.py`; the issue's scope |

## G1, 2026-12-10

Given by Emil at 17:05 UTC, on a decision card in the planning project's thread for #93. The card asked "Rule #93's G1: accept the recommendations in proposals.md?". He chose, verbatim:

> Accept all recommendations

| Item | Ruled, as recommended in `proposals.md` |
|---|---|
| Q-1 | The issue's wording of R-1 to R-4 stands as the record, with "what cannot be restored" for "the irreplaceable" |
| Q-2 | The order of R-4 is an entry into move 1, used when no act can be placed. Not a fifth move |
| Q-3 | A thing we act on is what an act's scope bounds (A-5). "The change locuses" in Emil's sentence are the things we act on |
| Q-4 | A place is part of the arrangement, not of the address. The SDLC data's `lc:surfaceRead` is a finding for #95 |
| Q-5 | Option A: the principle is filed as `DDD-address-19`, projected, with a successor item for upstream |
| Q-6 | The recorded outcome of an outward act is filed as `DDD-address-20`, projected |
| Q-7 | The sustained example is the acme shop's "realise a change" |
| P-a | On the card, as proposed |
| P-b, P-c | On the card, as proposed |
| P-d | As proposed, filed as `DDD-address-19` |
| P-e | As proposed, filed as `DDD-address-20` |
| P-f | As proposed, with the filing ids checked at filing |

Every item was accepted as a recommendation. None was given in Emil's own words beyond the line above. The readings of each item are Claude's: `UNVERIFIED — Emil review` where they go past the proposal's text.
