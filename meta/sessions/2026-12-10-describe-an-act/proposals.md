# Proposals for G1 — describing an act fully

Deliverable 2 of #90, and the two defects added to it on 2026-11-24. Written 2026-12-10 on `main` at `bf563f6`, with canon read at `v5.15.2` (`084bce7`). Nothing here is filed, and nothing under `core/`, `method/`, `applications/` or `README.md` has changed.

Everything below is Claude's, `UNVERIFIED — Emil review`, except where a ruling is cited by its number in `rulings.md` (R-1 to R-10). The issue's "Proposed by Claude, not ruled" list is Claude's, so nothing here builds on it as a ruling.

Every proposal amends the live card, [`method/make-an-act-map.md`](../../../method/make-an-act-map.md), by supersession: a new section at the top that supersedes, where they differ, the lines it names, which stay as written. That is how `DDD-dec-122` and `DDD-dec-124` changed their cards.

## Part A. Questions to settle first

Each can be answered in a line. The recommended answer comes first.

| # | Question | Recommended | What it settles |
|---|---|---|---|
| Q-1 | **The record.** `rulings.md` holds R-1 to R-10 in the issue's wording, which Claude drafted from your rulings of 20 November. Does that wording stand as the record of your rulings? | Yes, as drafted. Give your own words for any that it gets wrong | Whether the decision at G2 can quote the issue's wording as yours |
| Q-2 | **Which five.** R-10 says "the address is the five without the occupant", and the arrangement is varied at a fixed address. The issue's unruled list says "Every one of the five questions must have at least one reading. Arrangement may answer 'none'". If the five are the six without the arrangement, the second sentence talks about a sixth question. Which reading? | **The address answers five questions: task, ground, acceptance relation, tolerance, assurance. The readings check asks all six, and only the arrangement may answer "none".** | Proposals P-d and P-e |
| Q-3 | **Occupant or arrangement.** Upstream `term:arrangement` (settled) is "executor, prior commitments, ground channels, checks, reviewers, record, and accountable principal". The occupant is one part of it, the executor. Does R-10 take the whole arrangement out of the address, or only the occupant? | **The whole arrangement.** R-10's second sentence says the arrangement is what is varied at a fixed address, and `DDD-frame-01`'s test varies the arrangement. Taking out only the occupant is what `DDD-ground-06` already says | Whether P-d removes one part of the tuple from the address or one sixth of a part |
| Q-4 | **Two senses of "change locus".** Filed text uses it for **the coordinate of the tuple a change moves**: What, How, ground or assurance (`applications/pdlc/pdlc.md` §7; `applications/sdlc/sdlc.md` §2; `lc:changeLocus`). R-2 to R-5 use it for **the thing the act acts on**: for "write code", the code files. Do both hold, at two layers? | **Yes, at two layers.** At the act of writing code, what we act on is the code in scope. One layer down, at the product's acts, that same code is the arrangement, which is why the PDLC files a code change as How-locus. The card uses "what we act on" for the act's own thing. The filed axis keeps its name and meaning; changing it is #95's | P-b's plain names, and whether this session touches `lc:changeLocus` (it does not) |
| Q-5 | **Task has no term.** Upstream registers no `term:task` at `v5.15.2` (`rulings.md`, F-1). The card will use "task" as `DDD-frame-01`'s word, unregistered. Is a successor item enough, with no upstream issue from this session? | Yes. A successor item names it for the upstream repository. Upstream canon is out of this issue's scope | Whether G2 drafts an upstream issue |

## Part B. The proposals

Each names its weakest point first, then the proposal, what it rests on, its falsifier and what it breaks. The worked lines use the acme shop's "work run: change the code" (o5 in [`applications/sdlc/acts/acts.ttl`](../../../applications/sdlc/acts/acts.ttl)), the act of writing code. The acme shop is invented; these lines are exposition, not evidence. The full example is deliverable 3, after G1.

### P-a. The act's scope, and the map's scope

**Weakest point.** One word, two things. The map's scope is a set of **decisions**: those the map's holders take without asking anyone else (`DDD-address-06`; move 1). The act's scope is a bound on **what the act acts on**: "we scope what we act on" (R-3). A reader who meets "scope" in move 2 will read the first. Calling the second something else breaks R-3's own words.

**Proposal.** Keep R-3's word, and always qualify it. The card says "the map's scope" for move 1's and "the act's scope" for R-3's, never "scope" alone after move 1.

- **The act's scope** is the bound on what the act acts on. It is chosen, not found, because acts can always be decomposed and there is no smallest thing to act on (R-3).
- It is a new field of group A, **A-5, the act's scope**: what the act acts on, bounded. Check: it names a bound that a second practitioner could apply to say whether a given thing is inside it (a judgement).
- **Its relation to the map's scope.** An act is placed on a map only if it takes a decision inside the map's scope (A-1). Its act's scope may reach things whose decisions are outside the map's scope. Those things are read but not changed by decisions this map holds, so a change to them crosses the edge. The act's scope never widens the map's scope.

For o5: the act's scope is the code files and How decisions the change touches on the session branch. The map's scope is the How owner's decisions (the live card's worked example, move 1).

**Rests on.** R-3. `DDD-address-06` (the map's scope). The live card's A-1.

**Falsifier.** Two practitioners describe one act with the same A-5 and disagree about whether a named thing is inside it. Or an act whose act's scope lies wholly inside another act's, with the same determinable, so that A-5 cannot tell two act sites apart.

**What it breaks.** Group A grows from four fields to six (with P-c's A-6). The card's claim that "group A is the fewest fields that let the trace run" must then be argued again for each new field. #92 (map, tree and process) reads "scope" in both senses and will need the qualifier.

### P-b. The thing as it stands, the change we choose, the thing as changed

**Weakest point.** The three in order make one act's outcome the next act's ground. That is `DDD-address-01` (B depends on A iff a state change A produced is in B's reading), already projected. So the three in order add only names and the claim that the first reading is fixed. If the first reading is not always present (R-6's exceptions), "fixed" is false as stated.

**Proposal.** The card states R-5 as three in order, with the plain names first and the filed word after:

| Order | Plain name | What it is in canon | Where it sits in the act description |
|---|---|---|---|
| 1 | **The thing as it stands** | Ground, read | The first reading in A-3, fixed for every act whose act's scope is not empty |
| 2 | **The change we choose** | The act's decision | A-2, the determinable and its outcomes |
| 3 | **The thing as changed** | The act's outcome, which is ground for later acts | Read by later acts through `DDD-address-01` |

The act's scope (P-a) bounds all three (R-5). "What we act on" is the plain name for what the act's scope holds (R-2). The filed axis `lc:changeLocus` keeps its own meaning (Q-4).

"Fixed" is stated as R-6 bounds it: **the thing as it stands is always read, unless the tolerance is stated elsewhere.** Then the act may replace without reading, and the card says where the tolerance is stated.

For o5: (1) the code as it stands in the act's scope, (2) the change the occupant makes, (3) the pushed branch head, which o7 reads (`acts.ttl`: o7 depends on o5, "the pushed branch head"). The data declares (3) and not (1): o5's only declared reading is o4's charter.

**Rests on.** R-2, R-4, R-5, R-6. `DDD-address-01` (projected). Upstream `term:act` (settled): "an act is decisions resolved against ground".

**Falsifier.** An act that changes something it never read, and whose tolerance is stated nowhere else, and that still succeeds within tolerance as often as one that read it. That breaks R-6's "never".

**What it breaks.** Every act on the acme map whose act's scope is not empty gains an undeclared reading, as o5 does. That is a finding about the SDLC data, for #95, not a change here.

### P-c. Readings

**Weakest point.** The issue's test for a reading, "had it turned out otherwise, would the result differ?", has no tolerance in it. Almost everything an act could read would make some difference. Without a tolerance it admits too much, and the readings list grows without bound.

**Proposal.** Six rules, each a line on the card under group A.

1. **Definition.** A reading is ground the act reads before it decides. Group A's A-3 lists them.
2. **The test** is canon's admission test, not a new one: a fact is ground iff varying the world moves the outcome past tolerance (upstream `term:admission-test`, settled). This replaces the issue's wording, which drops "past tolerance".
3. **The first reading** is the thing as it stands, in the act's scope (P-b), except where the tolerance is stated elsewhere (R-6).
4. **Inside and outside the act's scope.** Inside, the thing as it stands holds decisions stated nowhere else, and what the material is. Outside, things are read in order to fit: neighbouring code, interfaces, conventions. Both are readings; only the inside ones are the first reading.
5. **Material** (R-7) is a reading of its own, **A-6**: what the thing acted on is made of. For code, the language and its version. A tool or material whose state does not change between acts is read once, when it is declared, and not at each act. A tool whose state changes, as a carpenter's chisel dulls, is read at each act (Emil's statement, not ruled).
6. **Reading before and checking after.** A cheap retry lets a check after the act stand in for the reading before it, **only where the tolerance is stated in an acceptance predicate that runs after the act**. That is R-6's "stated elsewhere" made specific, not a second rule. "500 lines rewritten until the test is green" is the case: the test states the tolerance, and a retry is cheap. The carpenter cannot retry a cut, so he must read first.

For o5: readings include the code as it stands (inside, first), neighbouring modules and interfaces (outside, to fit), the language at its pinned version (material, read once at declaration), and the plan on the issue (o1b, through o4's charter). Of these, the data declares only the charter.

**Rests on.** R-5, R-6, R-7. Upstream `term:admission-test` and `term:tolerance` (settled). Rules 4, 5's "read once" and 6 rest on no ruling: they are the issue's unruled list, reworded.

**Falsifier.** For rule 2: a reading that an occupant needed and that fails the admission test, so the test would have left it off the list. For rule 5: a tool held as "read once" whose state changed between two acts and moved one outcome past tolerance. For rule 6: a cheap retry against a mechanical check that converges on an outcome the check passes and the tolerance's holder refuses.

**What it breaks.** Rule 6 says reading can be skipped when the check states the tolerance. Where the acceptance predicate does not state the whole tolerance, that is a judgement-mediated gap (`term:closure`), and rule 6 then permits an escape. The card must say so beside rule 6.

### P-d. The six questions as the source of ground axes

**Weakest point.** R-9 derives the ground axes from the six members of the tuple, and ground is one of the six. So the ground question yields ground axes, and four other questions yield ground axes too. Either "ground axis" means something wider than "an axis of ground", or the derivation is circular for one of its members. Second: the SDLC map's three filed axes answer at most two of the questions, so R-9 makes the filed map incomplete on day one.

**Proposal.** One question per member of `DDD-frame-01`'s tuple, asked at the act. Each declared axis records which questions it answers. The address answers five of them; the arrangement is varied at a fixed address (R-10, on Q-2 and Q-3's recommended answers).

| Member | Question at the act | In the address | For o5 |
|---|---|---|---|
| Task | What do we act on, and to what end? | Yes | The code in the act's scope, to realise the plan |
| Ground | What do we read to decide? | Yes | The code as it stands, the plan, the language |
| Acceptance relation | What settles whether the outcome is acceptable? | Yes | The fast checks (o7) and the gate (o9) |
| Tolerance | Where is the acceptable deviation stated? | Yes | The What element, the How decisions, the tests |
| Assurance | How sure must we be, and how is that shown? | Yes | The implementation-assurance level on the issue |
| Arrangement | Who or what produces it, through which checks? | **No.** Varied at a fixed address | Model or human, in a session, with the harness |

**An axis may carry more than one question.** The test: an axis answers a question if two positions on it give two different answers to that question, with everything else held. The filed axis "surface read" answers ground (what is read) and acceptance relation (a check on a branch is feedback, on a candidate it is evidence; `sdlc.md` §2). Each declared axis lists the questions it answers. A question no declared axis answers is a finding for move 1: an axis is missing.

Read against the SDLC data, `lc:changeLocus` answers task, `lc:surfaceRead` answers ground and acceptance relation, and `lc:authorityRead` answers none of the six directly (it answers who may act, which is part of the arrangement's accountable principal). No filed axis answers tolerance or assurance. Under P-d that is a finding for #95, not a change here.

**Rests on.** R-9, R-10. `DDD-frame-01` (pinned, projected): "Unresolved determination is indexed by the tuple ⟨task, ground, acceptance relation, tolerance, arrangement, assurance⟩". `DDD-ground-06` (pinned, projected): the occupant is not in the address. The axis test rests on no ruling.

**Falsifier.** Two acts at one position on axes answering all five questions, with the same arrangement, whose governing decisions differ. Then the five do not fix what governs the act, and something outside the tuple does. Or an axis that answers none of the six and still separates acts that decisions govern differently, as `lc:authorityRead` may.

**What it breaks.** `lc:authorityRead` either answers a question the table does not give it, or it is an axis outside R-9's derivation. That is put to Emil here and not settled: `UNVERIFIED — Emil review`. The live card's move 1 says "Declare the ground axes" with no source for them; P-d gives one, and so changes what move 1's exit check can ask.

### P-e. The readings check

**Weakest point.** The issue's three answers per reading, "supplied, fetchable, missing", are a third vocabulary beside canon's two. `DDD-ground-02` already gives source coverage four values (covered, declared-empty, undeclared, unknown). Upstream `term:delivery` gives two modes (act-triggered, judgement-mediated). A practitioner would meet three overlapping lists.

**Proposal.** The readings list (A-3 with A-6) is the **context specification for whoever occupies the act** (R-8). The readings check is run on it at the end of move 2, before the trace. It asks one question per reading, and its answers are canon's, with the plain names beside them:

| Plain answer | Canon | Means |
|---|---|---|
| **Supplied** | Delivered act-triggered (`term:delivery`) | The act gets it without anyone recalling it: the charter o4 commits, for o5 |
| **Fetchable** | Delivered judgement-mediated (`term:delivery`) | It reaches the act only if the occupant recalls and fetches it: the How decisions in the repository, for o5 |
| **Missing** | Undelivered, or source coverage undeclared or unknown (`term:undelivered`; `DDD-ground-02`) | No source supplies it at the act. Determined by nobody (`DDD-delivery-02`). A finding |

And one check per act: **each of the six questions has at least one reading. Only the arrangement may answer "none".** A question with no reading is a finding of the same kind as a missing reading.

**Where it sits.** At the end of move 2, as part of its exit check. Move 2's exit check becomes: group A filled, each field passing its check, the occupant not in the address, and the readings check run with every "missing" written as a finding. Move 3 then traces every reading, including the missing ones, which end at a finding at once.

**Rests on.** R-8. `DDD-delivery-01`, `-02` (pinned, projected); upstream `term:delivery`, `term:undelivered` (draft at the pin). `DDD-ground-02` (pinned, projected): "Unknown is never a pass". The per-question check rests on no ruling.

**Falsifier.** An occupant given every reading marked supplied, at an act whose every question has a reading, who still needed something not on the list to stay within tolerance. Then the list is not the context specification, and R-8 is wrong for that act.

**What it breaks.** Upstream `term:delivery` and `term:undelivered` are **draft** at the pin, not settled. The card would rest a check on draft terms. That is stated on the card, beside the table.

### P-f. Defect 1: the pull statement's form is on a card marked not live

**Weakest point.** Every fix puts the form in two places or sends the reader to a card marked not live. Two places can drift. The link costs the reader a detour through "Not live" every time (the plugin's evals, finding C-1).

**Proposal.** **Carry the form on the live card.** Copy step 1's sections "The pull statement" and its gaps table onto the live card, verbatim, under a heading that says they were filed by `DDD-dec-122` and are `[PROPOSED]`. The live card's two links to `01-map-and-index-acts.md#the-pull-statement` are superseded by a pointer to the new section. Step 1's card is not reworded. Its superseding section at the top, filed by `DDD-dec-124`, says "The pull statement and the gaps table stand, and the live card cites them"; a new paragraph above it, filed by this session's decision, says the live card now carries them and the copy below is as written. The worked example's link to step 1's "#103 in brief" is replaced by the pull statement written out in deliverable 3's example.

The other option, **keep the link and say why**, adds one sentence at each link: "This section is on a card marked not live. `DDD-dec-124` left it standing, so read it." It changes no text but the live card. It leaves the detour.

**Rests on.** The 2026-11-24 ruling, "They go into #90". `DDD-dec-122` (the form, `[PROPOSED]`). `DDD-dec-124` (the cards not live, the pull statement standing). `DDD-dec-121` Rounds 33 and 34 (what the plugin may read).

**Falsifier.** After the copy, the plugin's `not-live-card` or `pull-statement` eval still reads step 1's card for the form. Or the two copies differ at any later commit.

**What it breaks.** The plugin reads the live card, so a release that carries this re-pins the plugin in the same change (`DDD-dec-121`, as amended). Its evals are re-run at the new pin. Which part of the version moves is `DDD-dec-82`'s, and #97 is rewriting that rule without ten steps. So the release waits on #97 or rules its part alone.

### P-g. Defect 2: the live card never names step 1b

**Weakest point.** Naming 1b on the live card makes the live card hold a mapping that 1b's own superseding section already holds. Two places again. And since `DDD-dec-121` Round 34 the plugin may read 1b's superseding section, so the defect no longer blocks the plugin (`rulings.md`, F-4). What remains is a human reading the live card alone.

**Proposal.** **The live card names every old card once.** A short section, "Where the numbered cards went", with one row each for step 1 and step 1b, saying in a line where their content sits on the live card. Steps 2 to 10 are not repeated: group B's "Held by" column already names them, and the section says so. Each row's content is taken from the card's own superseding section, filed by `DDD-dec-124`, with no new mapping.

| Old card | Where its content sits |
|---|---|
| Step 1 | Its scope (part 1) is move 1. Its parts 2 to 5 are moves 2 and 3. The pull statement and its gaps table are on this card (P-f). The address and the time index are A-4 and B-8 |
| Step 1b | Owners per decision and their seams: B-1, B-6, and move 1's scope, since an owner is a scope (`DDD-dec-117`). Tracing an item end to end: moves 3 and 4. Kinds: the kind axis declared in move 1. "Sighting is not entry": the pull statement. `DDD-flow-01` to `-04` stand, projected and scoped to the PDLC |
| Steps 2 to 10 | Group B, column "Held by" |

The other option, **leave it to the superseding sections**, changes nothing and relies on Round 34. It leaves the human reader of the live card without an answer.

**Rests on.** The 2026-11-24 ruling. `DDD-dec-124` (the superseding sections of steps 1 and 1b, quoted, not reworded). `DDD-dec-121` Round 34.

**Falsifier.** A reader with the live card alone, asked where the flow of demand went, cannot answer. Or the row and 1b's superseding section say different things at any commit.

**What it breaks.** As P-f: the plugin re-pins at the release that carries it.

### P-h. Filing

**Weakest point.** R-1 to R-10 were ruled in a planning conversation on 2026-11-20, three weeks before filing, and the record holds Claude's wording of them (Q-1). Filing them as claims puts that wording into canon downstream. Two of them, R-9 and R-10, are about `DDD-frame-01`, an upstream claim, and may belong upstream.

**Proposal.** One decision and two claims, all downstream.

| Id | Kind | Holds | Status |
|---|---|---|---|
| `DDD-dec-126` | Decision | R-1 to R-10 as Q-1 rules them, the G1 rulings on P-a to P-g, and the live card's change by supersession. `basedOn`: `DDD-dec-124`, `DDD-dec-122`, `DDD-address-01`, `-06`, `DDD-ground-06`, `DDD-frame-01` | Ruled at G1; ratified by the merge |
| `DDD-address-12` | Claim | P-b: an act reads the thing as it stands before it changes it, unless the tolerance is stated elsewhere; its outcome is ground for later acts. Test: P-b's falsifier | Projected |
| `DDD-address-13` | Claim | P-d: an act's address is its position on declared axes that answer five of `DDD-frame-01`'s six questions, all but the arrangement, which is varied at a fixed address. Test: P-d's falsifier | Projected |

P-a, P-c, P-e, P-f and P-g go on the card as method, `[PROPOSED]`, filed by the decision, not as claims. Under the G2 ruling on P-10 of the #88 session, a move leaves `[PROPOSED]` only on a field report from a case outside the framework's own data. The trial behind this issue used the framework's own data, so nothing here leaves `[PROPOSED]`.

A successor item names R-9 and R-10 for the upstream repository: whether the derivation of axes from the tuple is actor-general, and so canon there (with Q-5's missing `term:task`).

`DDD-dec-126`, `DDD-address-12` and `-13` were free by file on every branch of both repositories when this was written (`predictions.md`, P-2.5). Three other threads started today name `DDD-dec-126` as the next free id in their session records (for #60, #98 and #99), and none has filed it. The id is taken at filing, after the check runs again; if another thread files first, this decision takes the next free one.

**Rests on.** `meta/way-of-working.md` (the claim and decision layers). `DDD-dec-124` (the precedent: one decision, the card changed by supersession).

**Falsifier.** A claim filed here whose falsifier cannot be met by any act on any map, so it cannot be tested. Then it is a definition and belongs in the decision, not as a claim.

**What it breaks.** The canon table at the foot of the live card gains `DDD-address-12` and `-13`. The plugin's pin tree gains two claim files (`plugins/ddd-method/pin_trees.py`), at its next re-pin.

## Part C. What waits on G1

| Item | What it needs from G1 |
|---|---|
| #91 (the four states at each act) | P-b's three in order and P-e's readings check, since the four states are read per act |
| #92 (map, tree and process) | P-a's two scopes. Its per-tree check reads "every reading of the parent is taken in by a child", which uses P-c's readings |
| The method plugin | Whether P-f and P-g land in the next method release, which re-pins it |

## Part D. Deliverable 3, as planned

After G1, on the rulings: the decision and claims filed; the live card changed by supersession; "write code" (o5) in the acme shop carried through all four moves, with the readings check run and the pull statement written out on the live card; the carpenter carving a chair as the contrast case, with no retry and a tool read at each act. Then G2, with a pull request against `main` and the head to ratify named.
