# Rulings — the shape of an organisation, 2026-12-10

Deliverable 1 of #96. Emil's rulings are recorded here as they reach the session, before any act on them. The rulings given before the session are first. G1 and G2 rulings are added below them when given, verbatim.

## Before the session: the trial of 2026-11-21

On 2026-11-21 Emil laid the scopes of the SDLC trial over its processes, drawn as trees. The issue says that gave a first answer to what an organisation should look like for the processes it has. The wording below is the issue's, verbatim. The issue was drafted by Claude from Emil's rulings of 20 to 22 November ("Drafted by Claude in the planning project"). So this is Claude's statement of his rulings, not his own words, except where it quotes him. Whether it stands as the record is put to him at G1 (`proposals.md`, Q-1). No record of the trial exists on any branch of this repository (F-1).

### Ruled, 2026-11-21

| # | Ruling, as the issue states it | Bears on |
|---|---|---|
| R-1 | To start with: an organisation is optimised for its processes when every cut a scope makes through a tree is one that has to be there. | P-a; Q-2, Q-3 |
| R-2 | The reasons a cut has to be there are a starting list, not a closed one. | P-b |
| R-3 | This is filed in `applications/organizations/`. | P-f |

### Stated by Emil, not ruled

- "It now also allows us an answer to what an organisation should look like to be optimised for the processes they have." (The issue quotes this as his words.)

### Proposed by Claude in the issue, not ruled

The issue's list, with its wording, is in `prompt.md`: the four reasons, "any other cut is a handoff where the same people could have decided", the design procedure, the reading of a reorganisation, the two limiting cases, and the two candidate reasons. Nothing in `proposals.md` builds on it as a ruling.

### Ruled for #92 at G1, 2026-12-10, on which this issue stands

#92's G1 was ruled on 2026-12-10 at 16:10 UTC: "Accept all recommendations" (the decision card in #92's thread). Its proposals are at `meta/sessions/2026-12-10-map-tree-process/proposals.md` on `claude/project-thread-rx746x`. This session cites them by #92's labels. #92's G2 filed them on its branch at `7ede5f6`, not landed: `DDD-dec-134` holds the rulings, `DDD-address-16` states the process, and `DDD-address-08` is retired. P-c's sentence "where the map's scope cuts the tree, the work changes hands" is in `DDD-address-16`'s region, not its statement. Those this issue rests on:

| #92 | What it gives this issue |
|---|---|
| P-a | Every act's decomposition is a tree in the map. The map's scope cuts across a tree |
| P-c | A process is the named view of one act's decomposition. "Where the map's scope cuts the tree, the work changes hands." In the map a cut is a pull at the edge; in the process view it is a handoff |
| P-d | A sound process: five conditions, on the card only, `[PROPOSED]`. A batch is the root of its own tree (option A) |
| P-f | Lean as a limiting case, with the map's scope fixed |

## Corrections, with attribution

| # | Correction | By | Where |
|---|---|---|---|
| K-1 | The issue says "step 1's card" and "the method's cards". Since `DDD-dec-124` the live card is `method/make-an-act-map.md` | The issue's update of 2026-11-24 | `prompt.md`, "Update, 2026-11-24" |
| K-2 | The issue's table gives "the independent approver" as the SDLC trial's instance of the third reason. In the acme SDLC, independence is from the occupant, not from the scope: "the approver is a holder of Approve who is neither the occupant nor a delegate the occupant holds" (`applications/sdlc/sdlc.md` §5). At locus How the approver is in the How owner's scope. So the third reason, as the SDLC states it, is met without a cut | Claude, on reading `sdlc.md` §5 at `28eeb40` | F-4; `proposals.md`, Q-4 |
| K-3 | The issue's table gives "shared components" as the trial's instance of the fourth reason. The acme act data has no component and no pull of one (F-5). The instance is from the theory (`DDD-address-03`), not from the trial's data | Claude, on `probe.py` | F-5 |

## Findings on filed material, at arrival

| # | Finding | Checked |
|---|---|---|
| F-1 | No file on any of the 85 branches of this repository records the trial of 2026-11-21. The only mentions of the date are session-index rows written on 2026-12-10. The trial's record is the issue alone | `git grep` over every remote branch, 2026-12-10 |
| F-2 | "Cut" is defined in filed or ruled material for one scope over one tree only: #92's P-c, "where the map's scope cuts the tree". An organisation is a set of scopes (the issue), so a tree may be cut by several. No material says what a cut is then, or whether a handoff out and back is one cut or two | #92's proposals at `28eeb40`; `DDD-address-06`, `-07`, `-12` |
| F-3 | Ruling 1 defines "optimised" by the cut test. Read alone, it cannot be wrong: an organisation with no unjustified cut is optimised by definition. It says something only if "optimised" has a measure that does not count cuts | The ruling's text |
| F-4 | The acme SDLC's independence rule asks for an approver who is not the occupant (`sdlc.md` §5, Round 28 R3). It does not ask for another scope. At locus How, o10 (approve) and o11 (agent review) are both in the How owner's scope | `sdlc.md` §5; `probe.py` |
| F-5 | The `lc:` vocabulary has no component term, and no act site in the acme data pulls a component. The fourth reason has no instance in the data | `probe.py` |
| F-6 | Filed material names a reason a cut has to be there that the issue does not list: the source of ground another unit owns. "What may be used from the source is the data owner's decision, not the How's" (`DDD-dec-116`, F-1). Emil's words there: "This is primarily a problem in organizations because of the way Conway law says that system design is directly impacted by the organization design" | `core/decisions/DDD-dec-116.yaml`; `meta/sessions/2026-11-08-specification-feasibility/rulings.md` |
| F-7 | Regulation appears in the acme PDLC only as demand: a source of options, entered at o0 by the What owner (`pdlc.md` §9, "Sources of pull"). It is not a reason for any cut there. Confidentiality appears nowhere under `applications/`, `core/claims/` or `core/decisions/` | `grep` at `28eeb40` |
| F-8 | The four claims in `applications/organizations/` are predictions about graph discipline (`DDD-org-01` to `-04`). None says what shape an organisation should take, as the issue says. Each is `kind: empirical`, projected, with a falsifier that names a measurable outcome | `core/claims/DDD-org-01.yaml` to `-04.yaml` |
| F-9 | The acme lifecycle already has two measures of flow that do not count cuts (F-3): the DORA keys, computed over the record as the How owner's answerability (Round 22), and flow time from o2b to o13, for the When owner's forecast (Round 27). Both are in `DDD-dec-114`. Neither measures wait at a cut: the record has no timestamp per crossing | `core/decisions/DDD-dec-114.yaml`; `applications/sdlc/acts/dora/` |
| F-10 | A scope is not its holder. "One person may hold both the What and the When scopes, with each act recorded under its own scope" (`DDD-dec-114`). A cut between two scopes one person holds changes no hands. #92's P-c says "where the map's scope cuts the tree, the work changes hands", and names as its own falsifier "a cut at which the work does not change hands, because one holder takes the decisions on both sides". The acme PDLC permits that case by rule | `core/decisions/DDD-dec-114.yaml`; #92's proposals, P-c. Told to #92's thread at 16:15 UTC. #92 flagged it in `DDD-address-16`'s notes as unruled, with two readings for Emil, and as its successor item S-7; the statement is unchanged |

## G1, 2026-12-10: Emil's ruling, verbatim

Given at 17:05 UTC on a decision card in this issue's thread, by a tap. The card's question and the option chosen, verbatim:

> Rule #96's G1: accept the recommendations in proposals.md?

> Accept all recommendations

The option's stated consequence on the card: "I file DDD-dec-136 and DDD-org-05, add it to the organisations README as the fifth claim, and open the PR for G2."

So every recommendation in `proposals.md` Part C is ruled: Q-1 to Q-6 on their recommended answers; P-a with its falsifier word for word; P-b with C narrowed and permission over ground added as a fifth reason, the other candidates staying candidates; P-c as a use of the claim, in the README, `[PROPOSED]`; P-d in the credits and the README; P-e as proposed, with the ids checked at filing.
