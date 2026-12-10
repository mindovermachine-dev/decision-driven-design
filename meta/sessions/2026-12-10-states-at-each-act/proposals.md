# Proposals for G1 — the four states at each act

Deliverable 2 of #91. Written 2026-12-10 on #90's branch at `1c0d31a` (`main` at `bf563f6` plus `DDD-dec-128`), with canon read at `v5.15.2` (`084bce7`). Nothing here is filed, and nothing under `core/`, `method/`, `applications/` or `README.md` has changed.

Everything below is Claude's, `UNVERIFIED — Emil review`, except where a ruling is cited by its number in `rulings.md` (R-1 to R-3). The issue's "Proposed by Claude, not ruled" list is Claude's, so nothing here builds on it as a ruling. Where a proposal below changes one of those lines, the change is marked as Claude correcting Claude.

Every proposal amends the live card, [`method/make-an-act-map.md`](../../../method/make-an-act-map.md), by supersession: a new section that supersedes, where they differ, the lines it names, which stay as written. #92 is amending the same card in parallel. Nothing here touches the lines #92 names (the exit checks of moves 3 and 4, and "When to stop").

## Part A. Questions to settle first

Each can be answered in a line. The recommended answer comes first.

| # | Question | Recommended | What it settles |
|---|---|---|---|
| Q-1 | **The record.** `rulings.md` holds R-1 to R-3 in the issue's wording, which Claude drafted from your rulings of 21 November. Does that wording stand as the record of your rulings? | Yes, as drafted. Give your own words for any that it gets wrong | Whether the decision at G2 can quote the issue's wording as yours |
| Q-2 | **Two senses of "expected"** (F-1). `DDD-address-11` defines expected as the tolerance each holder holds: what they require. R-3 says that before production everything is "only ever expected". Read on its face, that is what a check shows on input we chose: a prediction. Which reading? | **`DDD-address-11`'s, unchanged.** A check before production is a holder's expected, written down as an assertion, run over a copy of the world on input we chose. Its green result says the specified thing meets that expected on the copy. It is not an observation of the system. So R-3 reads: before production, we can only compare specified against expected; we cannot observe. This also agrees with #88's G1 (Q-5): while a map is made, only specified against expected can be read | Whether the four states stay four. The other reading makes "predicted" a fifth state, which is `DDD-address-11`'s falsifier |
| Q-3 | **Which thing R-3 is about** (F-2). R-3 says "the system". At "write code" (o5), the first reading is the code on `main`, read before production (`DDD-address-12`). Is the code observed there, or only expected? | **R-3 is about the running system, not about an artifact.** The code is the complete outcome of earlier acts. Whoever reads it observes it, wherever they read it. The system's behaviour is the outcome of running that code on the world's input, and that is observed only in production. Each state is always read *about* a named thing, and the card says which | Whether the first reading is an observation, and what "about which thing" in the issue means |
| Q-4 | **Where software's reading of observed is filed.** The issue proposes it "beside `DDD-address-11`, not as a change to it". As a claim of its own, as a note appended to `DDD-address-11`, or as a section of `production-as-ground.md`? | **A claim of its own, `DDD-address-17`, scoped to software, projected, plus a short note appended to `DDD-address-11` that points to it.** `production-as-ground.md` is cited, not edited | Whether the narrowing has a falsifier of its own |
| Q-5 | **No term for environment upstream** (F-6). R-2 says the definition holds outside software, so it is actor-general. Upstream canon is out of this issue's scope. Is a successor item for the principle repository enough? | Yes, as #90 did for `DDD-address-13` (its S-2) | Whether G2 drafts an upstream issue |

## Part B. The proposals

Each names its weakest point first, then the proposal, what it rests on, its falsifier and what it breaks. The worked lines use the acme shop's "work run: change the code" (o5 in [`applications/sdlc/acts/acts.ttl`](../../../applications/sdlc/acts/acts.ttl)), as #90's example does. The acme shop is invented; these lines are exposition, not evidence. The draughtsman's spare sheet is the contrast case. The full example is deliverable 3, after G1.

### P-a. The four states read at each act, and the name "specification fidelity"

**Weakest point.** One reading can be of two states at once. At o5, the code on `main` is observed (it is read as it stands), and it is also specified: inside the act's scope, the thing as it stands "holds decisions stated nowhere else" (live card, Readings, rule 4). A practitioner told to tag each reading with one state will get this wrong. So the tag is a set, and the card must say so.

**Proposal.** Applying specification fidelity to each act (Emil's statement) means three additions to the act description, all inside move 2.

1. **The name.** The card calls the four-way split, specified, actual, observed and expected, **specification fidelity**. It credits the name: "specification fidelity is pjarnhus's name for the four-way split; the four state names are his too (`DDD-address-11`)". The handle is written without an @ (R-1).
2. **A-3 gains two columns.** For each reading:
   - **State**: which of specified, observed and expected it is, one or more. Never actual. A reading tagged actual is a misreading: it is observed, and the row names who observed it.
   - **About**: the thing the state is of. The code, the running system, a holder's need. Q-3 makes this column carry the weight.
3. **"Where" is the environment** the reading is made in, as a position on the axis that P-b declares, and the row names to whom it is readable there.

The readings check (#90) then also asks, for the act: is any of its readings an observation of the thing the act's decision is about? Where none is, the act decides on specified against expected alone. That is not a defect. It is the condition of every act before production, and the card says so (P-c).

For o5, two rows as they would read:

| # | Reading | State | About | Where, to whom |
|---|---|---|---|---|
| 1 | The reorder and basket code on `main` | Observed; specified (the decisions it holds) | The code | Trunk, to the occupant |
| 3 | The stock invariant | Specified | The basket's behaviour | The What, to the occupant if the plan cites it |

**Rests on.** R-1. Emil's statement "We are applying specification fidelity to each act" (stated, not ruled). `DDD-address-11` (projected). The live card's readings, readings check and rule 4 (`DDD-dec-128`, `DDD-address-12`, projected).

**Falsifier.** A reading at a placed act that can be given none of specified, observed or expected about any named thing, so that only "actual" fits. That is also `DDD-address-11`'s falsifier, met at an act. Or two practitioners tag the same reading differently, and the card's words support both.

**What it breaks.** A-3's table grows two columns, and #90's worked example must be redrawn with them. "Specification fidelity" becomes a word on the card, credited; if pjarnhus's own definitions of the states differ from `DDD-address-11`'s mapping (its open note), the name carries that difference with it.

### P-b. An environment

**Weakest point.** Defined by R-2, an environment is a position on a declared ground axis whose positions differ in which states they make readable, and to whom. The acme data already has that axis: surface read (F-3). So the definition adds a name, not a new kind of thing. Its use is to tell a practitioner to declare the axis in move 1, and to say what its positions mean. If that is all, a claim may be more than it earns.

**Proposal.**

1. **Definition** (R-2). An environment is a position on a declared ground axis. Its positions differ in which of the four states they make readable about the act's thing, and to whom. Two places that make the same states readable to the same holders are one environment, whatever they are called.
2. **It is declared in move 1**, like any axis. By #90's six questions it answers ground (what is read) and acceptance relation (a check on a branch is feedback; the same check on a candidate is evidence). Surface read already answers those two (live card, "Worked example: write code", move 1).
3. **It appears where a retry on the real thing is expensive, and thins out where a retry is cheap.** Three cases:

   | Case | The real thing | Its environment | Retry on the real thing |
   |---|---|---|---|
   | A draughtsman's master drawing | The master sheet | A spare sheet, where a line is tried first | Expensive: an erased line marks the master |
   | A chair | The rail's blank | A trial joint on offcut wood | Impossible: a cut cannot be undone |
   | A classic release | Production | Test and staging, before a release that is hard to roll back | Expensive |

   Where a rollback is cheap, the environments before production thin out, and checks move into production. The parameter is `DDD-org-04`'s reversal cost, already projected. This part is not filed as a claim of its own. It is a note on the definition that cites `DDD-org-04`.

**Rests on.** R-2. `DDD-org-04` (projected). The live card's six questions (`DDD-address-13`, projected). F-3.

**Falsifier.** Of the definition: two places that make the same states readable to the same holders, which the holders still have to tell apart to decide. Then the definition misses what makes an environment. Of the note: an environment kept for a real thing whose retry is cheap, with no "to whom" reason, such as data the occupant may not read.

**What it breaks.** Move 1 gains a line: if the map's acts read the same thing in different places, declare where as an axis. Retry cost is not the only cause of environments. Confidentiality and regulation make them too, which is why the definition keeps R-2's "and to whom" and the note claims only a tendency.

**Filed as.** `DDD-address-16`, projected, region actor-general (R-2 says it holds outside software). A successor item for the principle repository (Q-5).

### P-c. Observed in software

**Weakest point.** R-3 gives a reason: "because we control the input". Claude's unruled line said the same: "the line between expected and observed is who chooses the input, not code against product". That line fails on Claude's other unruled line: a replay of recorded acts is input we did not choose, and the issue keeps it on the expected side. It fails the other way on a batch job that runs on fixed input in production too: there production's input is chosen, yet production is where it is observed. So the reason in R-3 is narrower than the line it draws. The proposal widens the reason, which changes Emil's ruling's wording, and needs his ruling.

**Proposal.** Software's reading of observed, filed beside `DDD-address-11` and not as a change to it:

1. **In software, the running system is observed only in production** (R-3). A verdict is an observation of the system only if it assesses the system's own outcome on the world's ground.
2. **Before production, a check is expected, not observed** (Q-2). It is a holder's expected, written as an assertion, run over a copy. Its result reads specified against expected on the copy.
3. **The line is whose ground the verdict closes over: the world's or a copy.** Controlling the input is the commonest way the ground is a copy, not the only one. That is `production-as-ground.md` §1, unchanged: "Pre-production predicates close over *substitute* ground." Claude corrects Claude here: the unruled "who chooses the input" is replaced by "whose ground", with input as its main case.
4. **A replay narrows the gap and does not close it.** A replay before production runs the world's recorded input over a copy of its state and load. It moves the copy closer to the world, so the gap between expected and observed narrows. It is still a copy. That keeps Claude's unruled line, reworded.
5. **An artifact is observed wherever it is read** (Q-3). The code on `main`, a schema, a compiled binary: these are complete outcomes of earlier acts. Static technical checks (`production-as-ground.md` §4.1, first tier) assess them, not the running system, so R-3 does not reach them.

How the three tiers of `production-as-ground.md` §4.1 sit:

| Tier | What its verdict is about | Before production |
|---|---|---|
| Static technical | The artifact | Observed (point 5) |
| Ground-dependent technical | The running system on real ground | Expected only. A replay or a load test narrows the gap |
| User response | The running system and its holders | Expected only. Nothing before production narrows it much |

For o5 and the acme shop: o7's fast checks read the branch head, and o9's required checks read the candidate. Where they check the code, they observe it. Where they run the code, they compare specified against expected on a copy. Only o13 onwards, in production, can observe the running system. #103's Observed field ("the out-of-stock line in a basket, on the team's telemetry") is an observation in production, which is why it can stand in for actual.

**Rests on.** R-3. `DDD-address-11` (projected). `production-as-ground.md` §1 and §4 (reported, partially). Upstream `term:outcome` (settled): "the world renders outcomes, never verdicts".

**Falsifier.** A running system's determinable whose ground before production is the world's in every respect the determinable reads, so that a check there is an observation and R-3 is false. The fixed-input batch job is the candidate: if its input and state before production are identical to production's, point 3 says it is observed, and R-3 as worded says it is not. Either the batch job is a counterexample to R-3's wording, or "the world's ground" includes something a copy can never have.

**What it breaks.** The pull statement's Observed field gains a reading in software: before production, it says "not observed", whatever the checks show. The live card's gaps table is read with it. #82's grid of a finished map reads the same line.

**Filed as.** `DDD-address-17`, projected, region software, with a note appended to `DDD-address-11` that points to it (Q-4).

### P-d. Accept the very thing that will land

**Weakest point.** Outside software it can never hold as worded. The draughtsman accepts a line on the spare sheet and then draws it again on the master. What lands is never what was accepted. So the rule cannot be "accept the very thing"; it can only be "where they differ, the transfer is an act".

**Proposal.** Where the thing an act accepts is not the thing a later act uses, the transfer between them is its own act. It goes on the map with its own readings, and it can escape. The readings check gains one question at an act that answers the acceptance relation: which act uses what this act accepts, and is it the same thing?

For the acme shop: o10 approves a SHA, and o12 fast-forwards `main` to that SHA. No squash stands between them (F-4), so the thing accepted is the thing landed, and there is no transfer act. Between o12 and o13 (deploy), whether what runs in production is built from that SHA, unchanged, is not said in the data. That is a finding for #95's mapping of the SDLC, not a change here.

**Rests on.** The issue's unruled line. `DDD-address-01` (a dependency is a state change in the later act's reading). The live card's A-2: an act has a determinable.

**Falsifier.** A transfer between the accepted thing and the used thing that cannot turn out more than one way. Then it has no determinable, fails A-2, and is not an act. A fast-forward of a ref to a content-addressed SHA may be such a case, which is why it is not a transfer above.

**What it breaks.** Nothing filed. It adds one question to the readings check.

**Filed as.** A line on the card only, `[PROPOSED]`. No claim.

### P-e. Filing, after G1

| What | Where |
|---|---|
| `DDD-dec-133` | The decision: R-1 to R-3 quoted, the G1 rulings, and what is filed. `DDD-dec-132` is #102's by the coordinator's allocation; both are checked again across every branch of both repositories at filing |
| `DDD-address-16` | An environment (P-b), projected |
| `DDD-address-17` | Observed in software (P-c), projected |
| `DDD-address-11` | A note appended: the name "specification fidelity" and its credit (P-a), and the pointer to `-15`. Statement, falsifier and credits not reworded |
| The live card | One new superseding section, "Amended `[PROPOSED]`: the four states at each act", below #90's. Two new sections after "The readings check": "The four states at each act" and "Environments". The canon table gains `-14` and `-15`. Nothing #92 names is touched |
| The worked example | "Write code" (o5) gains the State, About and Where columns, as a new subsection after #90's, without rewording it. The draughtsman's spare sheet is the contrast |
| Method release | A card change is what the plugin `ddd-method` reads. The method release that carries `DDD-dec-133` re-pins the plugin in the same change (`DDD-dec-121`), as #90's S-5 says for `DDD-dec-128`. Said again at G2 |

Out of scope, as the issue says: upstream canon; any change to the SDLC map, including user acceptance, the release toggle and environments in it; the process and organisations. The first independent application case is never the worked example and is never named.
