# Rulings — describing an act fully, 2026-12-10

Deliverable 1 of #90. Emil's rulings are recorded here as they reach the session, before any act on them. The rulings given before the session are first. G1 and G2 rulings are added below them when given, verbatim.

## Before the session: the trial of 2026-11-20

On 2026-11-20 Emil tried the four moves on an SDLC act map, starting from the act of writing code, in the planning project. The issue records what that trial ruled. The wording below is the issue's, verbatim. The issue was drafted by Claude from Emil's rulings of 20 to 22 November ("Drafted by Claude in the planning project"), so this is Claude's statement of his rulings, not his own words, except where it quotes him. Whether it stands as the record is put to him at G1 (`proposals.md`, Q-1).

### Ruled, 2026-11-20

| # | Ruling, as the issue states it | Bears on |
|---|---|---|
| R-1 | Move 3 identifies the act's readings first, and then traces them. | The trace, step 1. Already on the live card ("Write down everything it reads before it can decide (A-3)") |
| R-2 | "Change locus" makes no sense to humans. Its plain name is "what we act on". | Proposal P-b |
| R-3 | Acts can always be decomposed, so there is no smallest thing to act on. What we act on is therefore a scope: "we scope what we act on". | P-a |
| R-4 | Ground is not the change locus. The declared axes are the ground we read in order to act on the change locus. | P-b, P-d; Q-4 |
| R-5 | We must read what we want to change. The change locus is in both places, and it is not the same in each. In order: the thing as it stands (ground, read), the change we choose (the act's decision), the thing as changed (ground for later acts). The act's scope bounds all three. The act's own change locus is the fixed first reading. | P-b, P-c |
| R-6 | We never replace without reading, unless the tolerance is stated elsewhere. Examples: 500 lines rewritten until the test is green; a redeployment from scratch. | P-c |
| R-7 | Code has material: the language. | P-c |
| R-8 | The readings list is the context specification for whoever occupies the act. It is what shows that something is missing. | P-e |
| R-9 | Ground axes are derived from the six members of `DDD-frame-01`'s tuple, one question each: task, ground, acceptance relation, tolerance, arrangement, assurance. | P-d |
| R-10 | The address is the five without the occupant. The arrangement is what is varied at a fixed address. | P-d; Q-2, Q-3 |

### Stated by Emil, not ruled

- On "an act reads where its tolerance is stated": "it's almost too clear". We read the existing code in order to know where to place our own.
- A carpenter needs to read his tool to secure his tolerance. That is not needed in code.

### Ruled 2026-11-24, on the two defects

Emil, in the planning project, on where the defects C-1 and C-2 of `meta/sessions/2026-11-08-method-plugin/findings.md` belong: "They go into #90". How to fix either is not ruled.

### Already settled, not proposed again

- An LLM that writes code is an actor, not a tool: upstream `term:actor`, settled at `v5.15.2`.
- A reading listed and not supplied is a decision made by nobody: upstream `DDD-delivery-01` and `-02`, projected at `v5.15.2`.

## Corrections, with attribution

| # | Correction | By | Where |
|---|---|---|---|
| K-1 | The "#88 overlap" the issue first warned of is resolved: #88 landed as #89 (`DDD-dec-124`), and the live card already holds R-1, A-3 and A-4. This issue now amends the live card | The issue's update of 2026-11-24 | `prompt.md`, "Update, 2026-11-24" |
| K-2 | The issue says "the method's cards" and "step 1's card". Since `DDD-dec-124` the live card is `method/make-an-act-map.md`, and step 1's card is not live. Every proposal here amends the live card | The issue's update of 2026-11-24 | As K-1 |

The issue does not say which of R-1 to R-10 corrected a reading of Claude's during the trial. None is attributed here as a correction of Claude without that ground (`UNVERIFIED — Emil review`).

## Findings on filed material, at arrival

| # | Finding | Checked |
|---|---|---|
| F-1 | Upstream registers no term for task at `v5.15.2`. `core/graph/terms.yaml` has no `term:task`. `DDD-frame-01` names task as the first member of its tuple, and canon's prose calls the six members "coordinates" (`core/14-indexed-determination.md` §1). Noted. Not worked around | `v5.15.2`, `084bce7` |
| F-2 | "Change locus" is not a registered term upstream or a claim downstream. It is an axis of the SDLC lifecycle data: `lc:changeLocus` in `applications/sdlc/acts/acts.ttl`, one of three address axes there (with `lc:surfaceRead` and `lc:authorityRead`). The live card's worked example names it "the change locus" | `bf563f6` |
| F-3 | Upstream has no "acceptance relation" term. It has `term:acceptance-predicate` (settled): "the criterion that settles whether an outcome is acceptable at the declared tolerance". `DDD-frame-01` uses "acceptance relation" in its tuple | `v5.15.2` |
| F-4 | `DDD-dec-121` Round 34 (2026-11-24) already lets the plugin read a not-live card's superseding section. So C-2 no longer blocks the plugin from finding where 1b went. It still blocks a human who reads the live card alone | `core/decisions/DDD-dec-121.yaml` at `bf563f6` |

## G1, received 2026-12-10 at 15:35 UTC

Emil's message in the project chat, verbatim, relayed to this thread by the project's coordinator with the note "Emil's G1 ruling is attached: he accepts all your recommendations. Proceed using DDD-dec-128":

> Accept all recommendations and yes file rhe issues

Read as follows. Each reading is Claude's, `UNVERIFIED — Emil review`.

| Item | Read as |
|---|---|
| Q-1 to Q-5 | The recommended answer of each, as `proposals.md` gives it |
| P-a to P-e, P-h | Accepted as proposed |
| P-f | The recommended option: the pull statement's form is carried on the live card |
| P-g | The recommended option: the live card names steps 1 and 1b |
| P-d's open point | Not a recommendation, so not ruled: whether `lc:authorityRead` answers a question of the six. Carried as a successor item |
| "yes file the issues" | Read as the triage's request to work the issues in the repository, which this thread is doing. Not read as overturning Q-5: no upstream issue is opened for `term:task` |

## Ids, as allocated

The project's coordinator allocated decision ids across the parallel threads at 15:35 UTC: `DDD-dec-126` to #60, `DDD-dec-127` to #98, `DDD-dec-128` to #90. A peer's allocation, not a ruling.
