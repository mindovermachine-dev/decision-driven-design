# Proposals for G1 — the shape of an organisation

Deliverable 2 of #96. Written 2026-12-10 on #92's branch at `28eeb40`, and checked against its G2 head `7ede5f6` (which files `DDD-dec-134` and `DDD-address-16`) before commit. Both sit on #90's branch at `1c0d31a`, on `main` at `bf563f6`, with canon read at `v5.15.2` (`084bce7`). Nothing here is filed, and nothing under `core/`, `method/`, `applications/` or `README.md` has changed.

Everything below is Claude's, `UNVERIFIED — Emil review`, except where a ruling is cited by its number in `rulings.md` (R-1 to R-3), a #92 proposal ruled at G1 is cited by #92's label, or a filed claim or decision is cited by id. The issue's "Proposed by Claude, not ruled" list is Claude's, so nothing here builds on it as a ruling.

**The weakest point of the whole issue.** There are two, and they compound.

1. **Ruling 1 is an identity unless "optimised" is measured apart from the cuts** (F-3). "Optimised when every cut has to be there" cannot be wrong if "optimised" means "no cut that does not have to be there". It becomes a claim only if it predicts something measured another way: wait, lead time, or escapes. P-a splits the definition from the prediction for that reason.
2. **The four reasons come from one trial, and the only data to test them on is the data they came from.** `probe.py` lays the acme PDLC's owners over its tree and finds 15 cuts at locus What and 13 at locus How. Claude gives every one of them one of the first two reasons (P-b's table). That is arithmetic about where the reasons came from, not evidence for them. And the other two reasons have no instance in the data at all (K-2, K-3). The issue named this weakness; the probe confirms it and adds that half the list is untested even on its own data.

## Part A. Questions to settle first

Each can be answered in a line. The recommended answer comes first.

| # | Question | Recommended | What it settles |
|---|---|---|---|
| Q-1 | **The record.** `rulings.md` holds R-1 to R-3 in the issue's wording, which Claude drafted from your rulings of 21 November. Does that wording stand as the record of your rulings? | Yes, as drafted. Give your own words for any that it gets wrong | Whether `DDD-dec-136` can quote the issue's wording as yours |
| Q-2 | **What is a cut, when several scopes lie over one tree?** #92's P-c defines it for one map's scope (F-2) | **A reading inside one tree whose reading act site and source act site sit in different scopes.** Read over act sites, since a composite act has no holder in the data. A handoff out and back (o9 to o10 to o11) is two cuts, and each is asked for its reason; they usually share one | What the claim counts, and what `probe.py` counted |
| Q-3 | **Is ruling 1 a definition or a prediction?** (F-3) | **Both, kept apart.** The claim states the definition ("fitted to its processes") and then predicts what fitting does: removing a cut with no reason shortens flow and raises no escapes; removing a cut with a reason raises the escapes its reason guards against. The falsifier is on the prediction. `kind: empirical` | Whether the claim can be wrong |
| Q-4 | **Does independence justify a cut, or only a change of occupant?** In the acme SDLC, independence is from the occupant, met inside the How owner's scope (K-2, F-4) | **A cut only where assurance demands independence from everyone who holds the tree's decisions**, as an audit does. Independence from the occupant is met inside the scope, by another holder, and justifies no cut. So the third reason is narrower than the issue's row | Whether the acme SDLC instances reason 3 (it then does not) |
| Q-5 | **A scope is not its holder** (F-10). One person may hold the What and the When scopes. Is a cut between two scopes one person holds a cut? | **It is a cut, and it changes no hands.** The claim is about scopes, so it is still asked for its reason. Its cost is lower: no wait for another person, but the act is still recorded under each scope. The prediction (Q-3) is about cuts between different holders only | Whether the prediction counts cuts with one holder. It also bears on `DDD-address-16`'s second falsifier limb, which #92 flagged as unruled (its S-7). Ruling Q-5 here does not rule S-7 |
| Q-6 | **The locus owner.** Who holds o1 and o10 depends on the issue's locus | **Not a scope.** It resolves to the What owner at locus What and the How owner at locus How. Cuts are read per locus, as `probe.py` does | How the acme PDLC is read as a set of scopes |

## Part B. The proposals

Each names its weakest point first, then the proposal, what it rests on, its falsifier and what it breaks. Worked lines use the acme shop, which is invented; they are exposition, not evidence.

### P-a. The claim, as the fifth in `applications/organizations/`

**Weakest point.** The prediction needs a measure of wait at a cut, and nothing records one. The acme record measures flow from end to end (DORA's lead time, and flow time from o2b to o13: F-9), not per crossing. Without a timestamp at each crossing, the prediction can be tested only as "flow time before and after a reorganisation", which is confounded by everything else a reorganisation changes.

**Proposal.** `DDD-org-05`, `kind: empirical`, projected, on Q-2 to Q-5's recommended answers. Its statement:

> An organisation is fitted to its processes when every cut its scopes make through a process's tree is one the tree needs: a reading the tree requires that the holders of the scope it would otherwise stay in cannot supply. A cut the tree does not need is a handoff where the same people could have decided. Removing a cut the tree does not need shortens the process's flow time and raises no escapes. Removing a cut the tree needs raises the escapes its reason guards against. A reorganisation moves scopes and changes no tree, so it shortens flow only by removing a cut the tree does not need.

Its region:

- **An organisation, read here, is its set of scopes** (the issue). A scope is a set of decisions (`DDD-address-12`'s region; the live card's "Two scopes"). A scope is not its holder: one person may hold two (`DDD-dec-114`).
- **A cut** is a reading inside one tree whose reading and source act sites sit in different scopes (Q-2). Trees are as #92's P-a; where a cut falls, the work changes hands (`DDD-address-16`'s region), unless one person holds both scopes (Q-5).
- **The reasons are a starting list, not a closed one** (R-2). They are in P-b.
- **The prediction is about cuts between different holders** (Q-5), measured by flow time over the process's tree and by escapes at its acts.

Its falsifier, word for word:

> A cut that no reason on the list justifies, whose removal, with the trees unchanged, lengthens the process's flow time or raises its escapes; or a cut a listed reason justifies, whose removal, with the trees unchanged, raises no escape of the kind that reason guards against; or a reorganisation that moves no unjustified cut and still shortens the flow time of the processes it touches, with occupants and tools held fixed.

Its `breaks:` field: "The reading of an organisation's shape from its processes. `DDD-org-01` to `-04` do not rest on it and survive."

**The definition and the arithmetic.** "Fitted" is a definition: it holds of any organisation by checking its cuts against the list, and holds as arithmetic. The three predictions are the modelling claim, and only they carry the falsifier. The README says so (`meta/way-of-working.md` §6).

**Rests on.** R-1, R-2. `DDD-address-16` and `DDD-dec-134` (#92's P-a and P-c; projected, filed on #92's branch, not landed). `DDD-address-03` (projected), `-06`, `-07`, `-12`. `DDD-dec-114` (scopes, and one holder for two). `DDD-dec-05`, `DDD-dec-40` (the directory and its form).

**What it breaks.** Nothing filed. The README's title, "four predictions to test", and its opening sentence change at G2.

### P-b. The starting reasons

**Weakest point.** Half the list is untested even on its own data (K-2, K-3), and the half that is tested was drawn from that data (the weakest point above). A reason missing from the list would make the procedure remove a cut that was needed; that is the issue's weakest point, and this proposal does not remove it.

**Proposal.** The list is filed in the claim's region, marked as a starting list (R-2). Each reason is stated as a reading the tree needs and why the people inside cannot supply it. The third is narrowed on Q-4.

| # | The tree needs | Why its own people cannot supply it | Acme instance |
|---|---|---|---|
| A | Someone else's expectation | They do not bear the outcome | The What owner's verdicts: owed (oC), ready for users (oR), acceptance at locus What (o10) |
| B | A choice between trees | They see only their own | The When owner's pull (o2a) and toggle (o16) |
| C | A look from someone who holds none of the tree's decisions | Assurance demands independence from the holders, not only from the occupant (Q-4) | None. Independence from the occupant is met inside the How owner's scope (F-4) |
| D | A thing several trees pull | A change to it escapes at every tree it did not consider (`DDD-address-03`) | None in the data (F-5) |

**Candidates, untested.** Not on the list until a case shows a cut that needs them and that A to D do not cover:

| Candidate | Source | Reading |
|---|---|---|
| Permission over ground another unit owns | `DDD-dec-116`, F-1 (F-6) | Filed material already places the decision outside the tree: "What may be used from the source is the data owner's decision". It may be D with ground in place of a component. **Recommended for the list**, since a ruling already requires the cut |
| Regulation | The issue | In the acme PDLC regulation is demand, not a cut (F-7). Where it requires a cut, it may reduce to C (an independent look by law) or A (an outside expectation) |
| Confidentiality | The issue | Nothing filed (F-7) |
| Scarce expertise | Claude, at this session | A reading only a specialist can supply, and too few specialists to place one in each tree. It may be D with a scarce person in place of a component |
| Load | Claude, at this session | One scope's holders cannot carry the whole tree's decisions. Weakest: like C, it may be met by more holders inside one scope, with no cut |

**The acme cuts, given reasons.** `probe.py` lists the cuts. The reasons are Claude's judgement, not the probe's output:

| Cut, at locus What | Reason |
|---|---|
| o1 reads o2a; o1 reads earlier oS | B |
| o10 reads o9; o11 reads o10 | A (out and back, Q-2) |
| o16 reads oR | B, on A's verdict |
| o1b reads o1; o1b reads oC | A |
| o2a reads o0; o2a reads earlier o1, o13 | B |
| o2b reads o2a | B |
| oC reads earlier o13; oR reads o13 | A |
| oS reads earlier o13 | B |
| oU reads o16 | B |

At locus How, o10 and o11 are no longer cuts, and o1 reading oU earlier is one (A). No cut needs a reason outside A and B. That holds by construction, since the list came from this lifecycle.

**Rests on.** R-2. `DDD-address-03`. `sdlc.md` §5. `DDD-dec-116`.

**Falsifier.** As P-a's first two limbs: a cut no listed reason justifies whose removal costs flow or escapes, which then names a missing reason; or a listed reason whose cuts can all be removed with no escape.

**What it breaks.** The issue's row for C, as K-2 corrects it.

### P-c. The design procedure: a use of the claim, not a claim

**Weakest point.** Its first step leans on #92's soundness, which is on the card only, `[PROPOSED]`, and whose per-tree checks are identities unless a composite act's readings are declared (#92's weakest point, ruled at G1 as Q-2: declared). A procedure that checks soundness on data with no declared composite readings checks nothing.

**Proposal.** The procedure is how the claim is used, not a further claim: it has no outcome of its own to be wrong about, beyond the claim's. It goes in the README as "Using it", `[PROPOSED]`, as five steps:

| Step | Do | Value made visible |
|---|---|---|
| 1 | Take each process apart as a tree (#92's P-a) and check it is sound (#92's P-d) | A process that cannot be drawn as one act's tree shows here, before any scope is blamed |
| 2 | Lay the scopes over the trees, and mark every cut (Q-2) | Every place the work changes hands, in one drawing |
| 3 | Ask of each cut which reason it has | A cut with no reason is a handoff the same people could have decided |
| 4 | Give a thing its own scope only where several trees pull it (D) | Shared things are scoped for the trees that pull them, not for one |
| 5 | Move a scope only to remove a cut with no reason, and measure flow time before and after | The reorganisation's case and its test, stated before it is done |

**Rests on.** P-a. #92's P-a, P-c, P-d.

**Falsifier.** The claim's (P-a). If step 5 is ever run, its measurement is evidence for or against P-a's third limb.

**What it breaks.** Nothing filed. It is not a method step: the method is the live card, and organisations are a directory (`DDD-dec-05`).

### P-d. The limiting cases

**Weakest point.** Neither limiting case is stated in the terms of its own literature. Conway's law is about the structure of a system, not of a process tree, so reading it here needs reason D (a system's components are what several trees pull). And a stream-aligned organisation usually keeps a platform team, which is reason D again; so "no cut justified" fits only its idealised form.

**Proposal.** In the claim's `credits:` and one README paragraph, `[PROPOSED]`:

| Prior theory | The fixed parameter | Reading |
|---|---|---|
| Conway's law (Conway, 1968) | **The scopes** | With the scopes fixed, the trees bend until their cuts fall where the scopes are. The inverse Conway manoeuvre moves the scopes instead. Emil cited Conway at `DDD-dec-116` (F-6) |
| Organising around the value stream | **The trees**, with no cut justified | One scope per tree. It is this model with reasons A to D all absent |
| Lean (#92's P-f) | **The map's scope** | Flow inside one tree, each cut a wait to remove. This model asks first whether the cut has a reason |

**Rests on.** #92's P-f. `DDD-dec-116` (Emil's words, cited, not ruled).

**Falsifier.** A case where Conway's law holds and the cuts do not fall on scopes, with the scopes fixed.

**What it breaks.** Nothing filed. It is exposition.

### P-e. Filing, at G2

- **`DDD-dec-136`** files the G1 rulings, with `basedOn` for each claim and decision it rests on. The id was allocated by the project's coordinator and is checked again on every branch of both repositories at filing.
- **`DDD-org-05`** (P-a), projected, with the starting reasons (P-b) in its region and the limiting cases (P-d) in its credits. Its notes say "Session-authored" and cite #96, as the other four do.
- **`applications/organizations/README.md`** gains a fifth section in the form the other four take: the statement and falsifier word for word, and no new prose. "Using it" (P-c) follows as a `[PROPOSED]` section. The title and opening move from four to five. The front matter's `basis` gains `DDD-org-05@projected` and `DDD-dec-136`, and `supersedes` names the commit it replaces. "Where this comes from" gains rows.
- **Nothing in `method/`**. If `DDD-address-16` changes before it lands, this proposal is checked against it again before filing.

**Order of landing.** This branch sits on #92's (PR #126), which sits on #90's (PR #112). It is rebased onto `main` once they land.

## Part C. What G1 is asked to rule

| Item | Recommended |
|---|---|
| Q-1 to Q-6 | The recommended answer of each |
| P-a | As proposed, with its falsifier word for word |
| P-b | As proposed, with C narrowed, and permission over ground added as a fifth reason. The other candidates stay candidates |
| P-c | As proposed: a use of the claim, in the README, `[PROPOSED]` |
| P-d | As proposed, in the credits and the README |
| P-e | As proposed, with the filing ids checked at filing |
