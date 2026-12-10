# Rulings — map, tree and process, 2026-12-10

Deliverable 1 of #92. Emil's rulings are recorded here as they reach the session, before any act on them. The rulings given before the session are first. G1 and G2 rulings are added below them when given, verbatim.

## Before the session: the trial of 2026-11-21

On 2026-11-21 Emil tried the four moves on the SDLC in the planning project. The issue says the trial showed one drawing being asked two questions: how the work flows, and who decides what. The wording below is the issue's, verbatim. The issue was drafted by Claude from Emil's rulings of 20 to 22 November ("Drafted by Claude in the planning project"). So this is Claude's statement of his rulings, not his own words, except where it quotes him. Whether it stands as the record is put to him at G1 (`proposals.md`, Q-1). No record of the trial exists on any branch of this repository (F-1).

### Ruled, 2026-11-21

| # | Ruling, as the issue states it | Bears on |
|---|---|---|
| R-1 | The scope gives the map. One act's decomposition is a tree in it, drawn as a view. | P-a, P-c |
| R-2 | Two checks. Per tree: every reading of the parent is taken in by a child, and every reading of a child comes from the parent or a sibling. Per scope: a reading that leaves a tree lands on another tree inside the scope or on the edge, and only the second is a pull. | P-b; Q-2, Q-3 |
| R-3 | The process is the view of one act's decomposition, with the act as the node. | P-c; Q-4, Q-5 |
| R-4 | That view may run past the map's scope. This supersedes the limit in `DDD-address-08`, which keeps both ends inside the scope. | P-c; Q-5 |

### Stated by Emil, not ruled

- "The process is the act decomposed. Lean is essentially optimising for flow within one act. The map and scope give the ability to see who governs the processes." (The issue's wording; P-f.)
- A process must follow the tree structure. "If it violates the structure it isn't a sound process." (P-d.)

### Proposed by Claude in the issue, not ruled

The issue's list, with its wording, is in `prompt.md`. Nothing in `proposals.md` builds on it as a ruling.

## Corrections, with attribution

| # | Correction | By | Where |
|---|---|---|---|
| K-1 | The issue says "step 1's card" and "the method's cards". Since `DDD-dec-124` the live card is `method/make-an-act-map.md`. Ruling 2's two checks amend its exit checks for moves 3 and 4 and its "When to stop" | The issue's update of 2026-11-24 | `prompt.md`, "Update, 2026-11-24" |
| K-2 | The issue's deliverable 2a asks for "the difference between the act's scope and the map's scope". #90 has since filed it, at G1 on 2026-12-10: `DDD-address-12`'s region and the live card's "Two scopes" (`DDD-dec-128`). What is left of 2a is map and tree, and how the two scopes meet in a tree | Claude, on reading #90's branch at `1c0d31a` | F-2 |

The issue records one correction of Claude's earlier work by implication. On 2026-11-17 Claude proposed "a process is a composite act", withdrawn on E-2 (`DDD-address-08`, notes). Ruling 3 makes the act the node and the process its view, which is not that proposal: the act and the process stay two things. Nothing is attributed here as a correction without further ground (`UNVERIFIED — Emil review`).

## Findings on filed material, at arrival

| # | Finding | Checked |
|---|---|---|
| F-1 | No file on any of the 83 branches of this repository mentions 2026-11-21. The trial's record is the issue alone | `git grep` over every remote branch, 2026-12-10 |
| F-2 | The act's scope ("what the act acts on, bounded") and the map's scope ("a set of decisions") are already distinguished in `DDD-address-12`'s region and on the live card. The issue's wording, "what this act may change" against "what we can decide without asking", agrees with both | #90's branch, `1c0d31a` |
| F-3 | `DDD-address-08` fixes the view "by one or more norths and optionally bounded by composite acts inside the map's scope". Ruling 3 fixes it by one act. So ruling 3 changes what fixes the view, not only the limit ruling 4 names. `DDD-address-08`'s notes call Mantle's ruling of 2026-11-17 ("a process is a composite act that holds acts directly") "a view with a bound and no north"; the issue says ruling 3 adopts that idea | `main` at `bf563f6` |
| F-4 | `DDD-address-06` already says "Containment is a tree under each top act" and that dependencies are "a directed graph, not a tree … Over sites it may loop". `DDD-address-07` already says a further top act is a further tree in the same map. Ruling 1 agrees with both, as the issue says | As F-3 |
| F-5 | Condition 2 is enforced in the data: `applications/pdlc/graph/shapes.ttl` gives `lc:within` `sh:minCount 1` and `sh:maxCount 1` on every act site, with the message "An act sits within exactly one composite act". It holds over sites, not over occurrences | As F-3 |
| F-6 | No composite act in the acme data declares a reading: 0 of 6 (`probe.py`). A composite act's readings can only be derived from its children's | `probe.py` |
| F-7 | The SDLC example record holds no batch: each of its 14 occurrences carries one issue (`lc:issue`). The release tag (o14), the act most like a batch, was retired in Round 2 (`acts.ttl` header) | `applications/sdlc/acts/example-record.ttl` |
| F-8 | `DDD-dec-130` (#99, PR #110, at G2, not landed) registers T-9 (composites and seams) and T-10 (the records beside the map) as evaluation items for T2b, and leaves "whether the card takes them in" to #92 (its Q-2). The 2026-12-10 note of the project's coordinator says #99's thread flagged T-9 to T-11 | `claude/project-thread-ll3s5c` at `c1c2692` |
| F-9 | `DDD-address-08` lists what it breaks: step 1b's use of "a process" as its unit, and the promotion condition of `DDD-flow-01` to `-04` ("a second process"). Step 1b is not live (`DDD-dec-124`); the four flow claims still name "a second process" in their notes | As F-3 |

## G1, received 2026-12-10 at 16:10 UTC

Emil chose an option on a decision card in this thread. The card's question and the option's label, verbatim, as he read them:

> Rule #92's G1: accept the recommendations in proposals.md?
>
> Accept all recommendations

The option's stated consequence on the card: "I file DDD-dec-134 and the process claim, amend the live card by supersession, and draw the change process as a tree with its cuts marked."

Read as follows. Each reading is Claude's, `UNVERIFIED — Emil review`.

| Item | Read as |
|---|---|
| Q-1 | The issue's wording of R-1 to R-4 stands as the record of his rulings |
| Q-2 | A composite act's readings are declared, before it is decomposed |
| Q-3 | The per-scope check runs on top acts' trees |
| Q-4 | A process keeps its north; the act fixes the view |
| Q-5 | Option A: a new claim, and `DDD-address-08` retired |
| Q-6 | "Realise a change" is the SDLC composite act |
| P-a to P-c, P-e | Accepted as proposed |
| P-d | On the card only, not a claim. The batch: option A, a second tree |
| P-f | On the card, as one paragraph |
| P-g | As proposed. The new claim's id is taken at filing: `DDD-address-16` |
| Emil's two statements | Still stated, not ruled. P-d and P-f rest on them as statements |
