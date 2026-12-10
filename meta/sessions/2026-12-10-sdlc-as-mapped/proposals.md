# Proposals for G1 — the SDLC as mapped

Deliverable 2 of #95. Written 2026-12-10 on #93's branch at `7dcc13d` (its G2: `DDD-dec-135`, `DDD-address-19` and `-20` filed), on #92's at `7ede5f6`, on #90's at `1c0d31a`, on `main` at `bf563f6`, with canon read at `v5.15.2` (`084bce7`). Nothing here is filed, and nothing under `core/`, `method/`, `applications/` or `README.md` has changed.

Everything below is Claude's, `UNVERIFIED — Emil review`, except where a ruling is cited by its number in `rulings.md` (R-1 to R-10) or a filed claim is cited by id. The issue's "Proposed by Claude, not ruled" list is Claude's, so nothing here builds on it as a ruling.

Every proposal that changes `applications/sdlc/` does it by supersession. A new section supersedes, where they differ, the lines it names, and those lines stay as written. A new decision, `DDD-dec-138`, carries the rulings; `DDD-dec-115` (the SDLC) and `DDD-dec-114` (the PDLC) are not edited.

**The weakest point of the whole issue: user acceptance is inside the SDLC, but who holds it is outside the How owner's team.** R-6 rules the scope as the issue's list, and the list puts user acceptance inside "by ruling 7". R-10 makes its holder "the one who wrote that line": the author of the intent. That is usually the What owner, or whoever asked for the change. `DDD-address-06` makes a scope "the decisions its holders take", and the issue glossed that as the decisions "the people doing the work can make without asking anyone else" (K-4). The author is not one of the people doing the work, and the work must ask them. So either the scope's holders include the author of each change, or "inside the SDLC" means inside the SDLC's tree and not inside the How owner's scope. The issue's own last line on it says the second: "With user acceptance inside, the author holds a decision inside the SDLC's scope. That is a cut through the tree." Q-2 asks which. Everything in P-a and P-c turns on it.

## Part A. Questions to settle first

Each can be answered in a line. The recommended answer comes first.

| # | Question | Recommended | What it settles |
|---|---|---|---|
| Q-1 | **The record.** `rulings.md` holds R-1 to R-10 in the issue's wording, which Claude drafted from your rulings of 21 to 23 November, with your words quoted. Does that wording stand as the record of your rulings? | Yes, as drafted. Give your own words for any that it gets wrong | Whether `DDD-dec-138` can quote the issue's wording as yours |
| Q-2 | **What does "inside the SDLC" mean in R-7?** (The weakest point.) | **Inside the SDLC's tree, held across a cut.** User acceptance is an act site in the SDLC composite act ("realise a change"), so the process runs through it (`DDD-address-16`). Its holder, the author of the intent, is outside the How owner's scope, so the map draws it as a cut, as #92 drew o10 at locus What. R-6's scope list keeps its row, marked "in the tree, across a cut". The other reading, that the author joins the scope's holders for each change, makes the scope change with every change, and `DDD-address-07` would then make a map per author | Where the user-acceptance act sits, and whether the scope list needs a third side |
| Q-3 | **R-9 and R-10: per feature, or per change?** R-9 says "per new feature". R-10, a day later, says "the new change that has to be shipped to production" | **Per change, by R-10**, read as superseding R-9 where they differ. A change is what the issue declares; a feature may take several. The act recurs "per change that leaves a decision to the author", which P-b's tolerance axis declares. It no longer recurs "per toggle" (F-8) | The act's recurrence, and its unit in the record |
| Q-4 | **Are the SDLC's address axes changed now, or at O-3?** `sdlc.md` §19 O-3 says the axes are revisited "after the first recorded issues". None has been recorded on a real product | **Now.** Under `DDD-dec-135` Q-4 and `DDD-address-13`, the first axis carries the arrangement, and no axis answers tolerance or assurance. There are no real records to migrate, so the change costs least now. O-3 then revisits the new axes on the first records | Whether P-b changes `sdlc.md` §2 and `acts.ttl` at G2, or only lists findings for O-3 |
| Q-5 | **New claims, or SDLC text only?** | **Two projected claims**, both actor-general in form and filed downstream: `DDD-address-25`, user acceptance as the author's verdict on the decisions a specification left open (P-a); `DDD-address-26`, a shield covers only the ground it does not share with what it shields (P-e). Everything else is SDLC data and text | Which of P-a and P-e are canon and which are exposition |
| Q-6 | **The sustained example.** | **The acme shop's "show stock on the product page" change**, an invented What-locus change with a one-line intent, a toggle and a schema change to the stock read model. It is carried from request to release at G2, through every new act. Not the first independent application case | Deliverable 3's example |

## Part B. The proposals

Each names its weakest point first, then the proposal, what it rests on, its falsifier and what it breaks. Worked lines use the acme shop, which is invented. They are exposition, not evidence. The probe (`probe.py`) reads the data and changes none of it.

### P-a. The scope of the SDLC map, and user acceptance in it

**Weakest point.** The one at the top of this file. And a second: R-8 makes user acceptance conditional on a tolerance that "only exists in a human's head". Nobody can see inside a head, so who decides that a change needs it? If the author decides, every change may need it. If the How owner decides, the How owner judges the What's completeness, which the scope puts outside.

**Proposal.**

1. **The scope list, as ruled (R-6).** `sdlc.md` gains a section "The map's scope", superseding §1's "Its place" where they differ. It carries the issue's table of thirteen decisions with their side, and the two rows still open (who holds acceptance of the plan, O-8; whether an independent approver who is not the How owner is inside or at the edge). On Q-2's answer, user acceptance's side reads "in the tree, across a cut: held by the author of the intent (R-10)".
2. **User acceptance is an act site of the SDLC** (R-7). On Q-2 and Q-3's answers: a new act site, **oUA, "accept for users: the author's verdict on the decisions the implementation made for them"**, layer path PDLC ▸ SDLC ▸ land and run, at production · What · owner scope, held by the author of the intent, recurring per change that leaves a decision to the author. It reads o13 (the change in production, dark) and the run's list of decisions made where the specification was silent (item 4). It runs behind the flag, for the author only (R-1).
3. **oR is superseded in part, not moved.** oR, "ready for users", stays in the PDLC with the What owner, as the product acceptance over the software's share and the user-side share (`sdlc.md` §17's telemetry check stays with it). It gains a dependency on oUA for every change that had one. So R-1's order holds: the What does user acceptance (oUA), then the What owner finds the product ready (oR), then the When releases (o16). oR's "per toggle" is kept for oR; oUA carries R-10's per change. `UNVERIFIED — Emil review`: whether oR and oUA are one act. If they are, oR moves into the SDLC's tree whole, and the telemetry check moves with it.
4. **When oUA occurs: R-8 as a position on an axis.** The issue declares where each decision's tolerance is stated (P-b's tolerance axis): in the What, in the checks, or held by a person. oUA occurs exactly when the issue declares "held by a person". The issue's author makes the declaration at o1, and o1b may not lower it. So the author decides, and the default for a one-line intent is "held by a person". That answers the second weakest point by putting it on the issue, where every later act reads it.
5. **The run lists the decisions it made where the specification was silent.** An o5 occurrence on an issue whose tolerance is held by a person records a list of those decisions with the run report. oUA reads the list, and judges it. A decision the author accepts may then be entered into the What by a What decision anchored to a What element and signed by a human principal (the What's own rule). This is the issue's proposal, carried as the mechanism.
6. **A new claim, `DDD-address-25`, projected** (Q-5). Its statement:

   > A specification leaves some decisions of a change unmade, and the act that realises the change makes them. Only the holder of the expectation the specification left unstated can accept those decisions, so the change's acceptance includes that holder's verdict on them, and it can be removed from the work only by stating the tolerance elsewhere.

   Its region says: it rests on upstream `term:conservation` (settled): an unmade decision is made, by whoever does the work, and not removed. It is R-8 and R-10 in actor-general words. The "elsewhere" is `DDD-address-12`'s. Its limiting case is a complete specification, where the verdict is a mechanical check and the holder's act vanishes from the tree. **Arithmetic and modelling, apart:** that a decision not made in the specification is made in the implementation, if the implementation exists, is an identity. The modelling claim is that accepting it needs the holder who wrote the intent, and that without that verdict the decision escapes.

**Worked lines.** The acme "show stock on the product page" issue is one line from the What owner. The tolerance axis is declared "held by a person" at o1. o5 decides that stock below five shows as "low", and records it in its list. oUA: the What owner turns the flag on for themselves, sees "low", and refuses it: they expected a number. A refused oUA is owed work on the same issue, not a defect in production.

**Rests on.** R-1, R-6 to R-10. `DDD-address-06`, `-07`, `-12`, `-16` (projected). Upstream `term:conservation` (settled). `DDD-dec-134` (the cut at o10).

**Falsifier.** For `DDD-address-25`: changes whose specification left decisions open, shipped with no verdict from the author, that are later found to match the author's expectation no less often than changes that had one. Or a change where someone other than the author accepted the open decisions, and the author's later verdict never differed. For the placement: an oUA that cannot be drawn as one site in the SDLC's tree without a second parent (`DDD-address-06`'s first limb).

**What it breaks.** `acts.ttl` (a new site; oR gains a dependency). `pdlc.md`'s oR row and `sdlc.md` §1, §7, §17, by supersession. The occurrence shape: o5 gains a list on issues whose tolerance is held by a person. The DORA queries are unchanged: oUA is after o13, so lead time (o4 to o13) does not include it. That is a choice. Flow time to the user does include it (`UNVERIFIED — Emil review`).

### P-b. The things and places, and the axes in `sdlc.md` §2

**Weakest point.** An axis for "the thing we act on" makes most act sites distinct by construction. Every act already changes one thing, so a thing axis may only restate the act's label. If so, it adds no reading that separates the governing set, and `DDD-address-13` does not need it.

**Proposal.** On Q-4's answer, `sdlc.md` §2's axes are superseded by a new section. `acts.ttl` and `shapes.ttl` change to match at G2.

| Axis | Values | Answers (`DDD-address-13`) | Replaces |
|---|---|---|---|
| **Thing acted on** | the issue's things: request · plan · allocation · dispatch · run report · direction · approval · charter · code and How decisions · infrastructure declaration · fast-check result · proposed SHA · gate result · agent review result · main's head · what the product runs on · what runs · user verdict | Task | The thing half of "surface read" |
| **Change locus** | what · how · ground · assurance, as declared on the issue | Acceptance relation: who accepts and how deep o10 goes | Kept, unchanged |
| **Authority read** | none · base identity map · approval at head | Ground: the authority the act reads | Kept, unchanged. Whether it answers one of the six is #90's open S-3 |
| **Tolerance stated** | in the What · in the checks · held by a person, as declared on the issue | Tolerance | New (R-8) |
| **Assurance** | self · independent, as declared on the issue | Assurance | New. Already in the bootstrap header (F-10) |

- **Places leave the address.** By `DDD-dec-135` Q-4, a place is part of the arrangement. The places (issue, branch, candidate, trunk, production) are kept as an arrangement lens beside the occupant lens, `lc:keptIn`, never in the address. The issue's "Things, by place" table is carried into `sdlc.md` as that lens's reading.
- **Things are the issue's table.** Seventeen things in five places, with their pulls, carried verbatim, plus the user verdict (P-a). The axis's values are the table's things.
- **The weakest point, tested at G2.** The probe at G2 checks whether any two act sites differ only on the thing axis. If none do, the axis restates the labels, and the falsifier of `DDD-address-13` fires on it: an axis that answers none of the five beyond what another already does. Then the thing stays a lens.

**Worked lines.** o5 today is at session branch · declared · none. On the new axes it splits (P-c): o5 at code and How decisions · declared · none · declared · declared. The issue thread, which the old axis made one position for seven sites, now holds seven things at seven positions.

**Rests on.** `DDD-dec-135` Q-4. `DDD-address-13` (projected). R-8 (tolerance). F-10 (assurance). #90's S-4 and #93's S-1.

**Falsifier.** Two act sites that differ only on the thing axis and are governed by the same decisions in every case. Then the axis is not ground. Or an act whose position on the tolerance axis is not declared on the issue and has to be read from the occupant.

**What it breaks.** Every address in `acts.ttl` and in the example record, and `lc:OccurrenceAgreesWithMapShape`. `../pdlc/graph/acts.ttl` shares the vocabulary, so its act sites gain positions on the two new axes. The plants in `acts/check.py` are rewritten to the new shape.

### P-c. o5 and o13 taken apart, with new act ids

**Weakest point.** o13 is what the DORA keys count (`sdlc.md` §18). Taking it apart changes which occurrence is "a deployment", and every DORA query. If the swap is the deployment, a deployment to the slot that is checked and never swapped is invisible to change failure rate. That may hide exactly the failures the slot caught.

**Proposal.** By supersession, at G2. o8 and o14 stay retired; no id is reused.

**o5, the work run, becomes a composite with three sites** (it "can half-finish"):

| Id | Act | Thing (place) | Reads |
|---|---|---|---|
| o5 | Change the code, the How decisions and the infrastructure declaration | Code, How decisions, infrastructure declaration (branch) | o4; earlier o12 (main as it stands, F-5) |
| o5r | Report the run on the issue, with the list of decisions made where the specification was silent (P-a) | Run report (issue) | o5 |
| o5c | Put the candidate forward: push `ready/<N>` | Proposed SHA (candidate) | o5 |

o5 keeps its id, narrowed. o5r is an act on an outside system (GitHub), so it records succeeded, failed or unknown (`DDD-address-20`). o9 depends on o5c, not o5.

**o13, deploy, becomes a composite, "deploy, dark"**, with the issue's four acts (R-4: "a deployment pipeline is a series of acts"), plus the strict path of P-e:

| Id | Act | Thing (place) | Reads |
|---|---|---|---|
| o13a | Apply the infrastructure declaration | What the product runs on (production) | o12 (main's declaration) |
| o13e | Apply and check in a separate environment (strict path only, P-e) | The separate environment | o12 |
| o13b | Deploy to the slot | The idle slot | o12; o13a |
| o13c | Check the slot | Slot check result | o13b |
| o13d | Swap the slot in | What runs (production) | o13c |

- **Swapping back is o13d.** Same site, with the slots reversed in the record. It is not a new act (the issue's reading).
- **DORA (the weakest point).** Deployment frequency and lead time count o13d. Change failure rate counts o13d occurrences later restored, as now, and adds a second ratio: o13c occurrences that failed, over o13b. That keeps the slot's catches visible. `UNVERIFIED — Emil review`: whether the second ratio is a fifth key or a lever (§14).
- **Two pulls with no act.** The plan with nothing accepting it is O-8, unchanged, not ruled here. Trunk moving while a branch is open: o5 reads earlier o12 (F-5), so each o5 occurrence brings the branch up to date before it changes it. That is `DDD-address-12`: read the thing as it stands. No new act.
- **The plan moves to the branch.** o1b writes the plan; o4 commits it with the charter as `.sdlc/sessions/<N>/plan.md`. So it reaches the run and is versioned. o1b's thing stays "the plan", its place changes from issue to issue-then-branch. Recorded as an arrangement change, not an address change.
- **o1 is two act sites** (the issue's update, from #88's B-9). o1 at locus What, held by the What owner, outside the scope; o1 at locus How, held by the How owner, inside. One address each, shared by the PDLC and the SDLC maps (`DDD-address-07`). That a missing axis makes a second map stays `UNVERIFIED — Emil review`, as the issue says.
- **oG's readings.** oG gains its declared readings: DORA trends from the record, and dependency advisories and language releases from outside, as a pull entry (the issue's "two pull entries"). o6's pull entry: the What is silent on a decision the run needs.

**Worked lines.** The acme change: o5 adds a `stock_view` column to the read model's declaration and the code that reads it, in one commit (R-3). o5r posts the report with "stock below five shows as low". o5c pushes `ready/212`. After o12: o13e applies the schema change in the separate environment, and the app stands on it; o13a applies it to production; o13b deploys to the idle slot; o13c checks it; o13d swaps.

**Rests on.** R-3, R-4, R-5. `DDD-address-01`, `-12`, `-20` (projected). `DDD-dec-134` (composites described before they are decomposed). #88's B-9 and D-9.

**Falsifier.** An o5 that cannot half-finish in practice: the report, the code and the candidate always land together or not at all. Then o5 is one act and the split adds sites with no difference in their governing sets. For o13: a slot check (o13c) that never fails across recorded deployments while later owed restorations do. Then the slot shields nothing the record can see.

**What it breaks.** `acts.ttl`: o5 and o13 become composites with sites below them. `shapes.ttl`: occurrences at o5r and o13a to o13e. The DORA queries in `acts/dora/`. `example-record.ttl`: the three invented issues are re-recorded at the new sites. `sdlc.md` §3, §6, §7, §13, §18, by supersession.

### P-d. Infrastructure as code in the map

**Weakest point.** R-3 puts the declaration in the same commit as the code, so a code change and an infrastructure change pass the same gate (o9, o10). But the strict path (P-e) wants infrastructure to take a different path. The same commit must then take the stricter of the two paths whenever it touches the declaration, and a small code change that touches one setting pays for the strict path.

**Proposal.**

- **The declaration lives with the code** (R-3). It is a thing on the branch, changed by o5, in the same commit as the code that needs it. That is placement rule 1 of `DDD-dec-135` (things changed together live together).
- **Applying it is its own act** (R-4): o13a, before the deploy to the slot. It reads main's declaration, at o12's SHA.
- **It is the record that cannot be restored** (`DDD-address-19`). The running infrastructure can be replaced from the declaration without reading it. So o13a may replace without reading, and `DDD-address-12`'s "unless the tolerance is stated elsewhere" holds by the declaration. The exception is a thing that holds data (P-e): it cannot be replaced from a declaration, so o13a reads it first.
- **o13a is an act on an outside system** (the platform). It records succeeded, failed or unknown (`DDD-address-20`). An unknown blocks o13b until a later o13a reads the platform as it stands.
- **The weakest point's answer.** The path is chosen per change by what the change acts on, which the issue declares (P-e), not by whether the commit touches the declaration. A declaration change that touches nothing which holds data or is read by everything takes the normal path.
- **`how.md` §4.2** already reads an infrastructure declaration as a source of facts. That stays. The act map now has the act that changes it (o5) and the act that applies it (o13a).

**Rests on.** R-2, R-3, R-4. `DDD-address-12`, `-19`, `-20` (projected). `DDD-dec-135` P-c. `how.md` §4.2.

**Falsifier.** A product whose infrastructure declaration, kept with the code and applied by its own act, drifts from what runs more often than one changed by hand. Then the declaration is not the record that states what is to stand.

**What it breaks.** `sdlc.md` §7's "main deploys to production", by supersession. The acme record gains o13a occurrences.

### P-e. The shields, the strict path and the separate environment

**Weakest point.** The rule "each step works with the old and the new app" is what makes the slot's retry cheap. It is checked by nothing. o9 cannot run the old app against the new schema without a second environment, and o10 is a human reading a diff. A shield with an unchecked condition is presumed discharge (upstream `term:presumed-discharge`, draft).

**Proposal.** `sdlc.md` gains "What shields production", extending §7 by supersession. Written out:

> **What shields production.** Four shields, each covering part of a change:
>
> | Shield | Covers | Does not cover |
> |---|---|---|
> | The flag | Behaviour reaching users | Anything that takes effect at deploy |
> | The slot (o13b to o13d) | An app that will not start or run | Resources both slots share |
> | A separate environment (o13e) | Whether the change applies, and whether the app still stands on it | Anything its data does not resemble |
> | Each step works with the old and the new app | Makes the swap back cheap | Nothing, if it is not checked |
>
> **The strict path.** A change takes o13e before o13a when what it acts on either holds what no declaration can restore, or is read by every act of the product. The issue declares what the change acts on at o1 (P-b's thing axis, at the product's layer), so every later act reads it, and o13e's applicability predicate reads it there. With event sourcing, a change to a read model takes the normal path, since it can be rebuilt from the log (`DDD-address-19`); a change to the event contract takes the strict path. Networking takes the strict path because everything reads it. A SQL schema change takes it on both counts.
>
> **The check of the fourth shield.** On the strict path, o13e runs the old app against the new state before o13a. That is the check. On the normal path it is a line in o10's acceptance, and is recorded as judgement, not as a check.
>
> **Slots belong to one platform.** The general thing is a second place in production that can be swapped in. A product on a platform without slots names its second place, or records that it has none and that the flag is its only shield.

- **A new claim, `DDD-address-26`, projected** (Q-5). Its statement:

  > A shield covers a change for the ground it does not share with what it shields, and a change that acts on ground the shield shares passes through it unshielded.

  Its region holds the table, read as cases: the slot shares resources, the separate environment shares no data, the flag shares everything taking effect at deploy. It rests on `DDD-address-12` and `-19`, and on upstream `DDD-ground-02` (unknown is never a pass). Its limiting case is staging, a shield that shares nothing and so resembles nothing, which `production-as-ground.md` §1, §4 and §7 already file; it is not filed again.

**Rests on.** R-5, and your statements on infrastructure, SQL and event sourcing (not ruled). `DDD-address-19`, `-20` (projected). `production-as-ground.md` (filed).

**Falsifier.** For `DDD-address-26`: a change that acts only on ground the slot shares (a shared database) and whose failures the slot catches anyway, across cases, because the swap is refused on symptoms. For the strict path: changes that took the normal path and acted on something that holds what cannot be restored, failing in production no more often than those that took the strict path.

**What it breaks.** `sdlc.md` §7. `production-as-ground.md` is not changed; the new section cites it.

### P-f. The findings, and where each goes

The issue's findings, and the fourteen the earlier sessions handed over (F-2 to F-4), grouped. "Here" means changed at G2 under `DDD-dec-138`.

| Finding | From | Goes |
|---|---|---|
| oR's filed place, and R-7 | Issue | Here, P-a |
| o5 reads earlier o12 | Issue; F-5 | Here, P-c (o5's readings) |
| §10 answers who changes the SDLC's rules (K-3) | Issue | Here: the scope list's row cites §10 |
| §7 names no environment besides production | Issue | Here, P-e |
| §7 keeps the toggle's state outside trunk by who must not wait on whom | Issue | Here: cited in the scope list as a placement decision, unchanged |
| `how.md` §4.2 reads a declaration that no act changes | Issue | Here, P-d |
| Whether the What owner looks at the running change (§17) | Issue | Here: oUA is that look |
| Whether a plan as a comment reaches the run; how o7's result reaches the next run | Issue | Plan: here, P-c. o7: the next o5 reads the branch head's checks as part of the thing as it stands. `UNVERIFIED — Emil review` |
| No axis answers tolerance or assurance | #90 S-4 | Here, P-b |
| o5 declares one reading where its description lists eight; no act decides the checks; none declares the material | #90 S-4 | Here: o5's readings in `acts.ttl` gain the eight. The checks and the material are decided by o5 at locus How one layer up (§10); no new act. `UNVERIFIED — Emil review` |
| No act reads the product assurance | #92 S-1 | Here: o10 reads it, beside the declared assurance (P-b) |
| The stages and composites declare no readings and no position | #92 S-1 | Here: the four stages and the two new composites are described before they are decomposed (`DDD-dec-134` Q-2) |
| o11 reads o10 at locus What with no pull statement | #92 S-1 | Here: a pull statement for it, with o10 as its entry act |
| Whether the SDLC's three outputs are one outcome | #92 S-1 | **Q for G2.** Recommended: one outcome, "the change in production, dark, recorded and observable", since the record and the telemetry are part of reaching it |
| `lc:surfaceRead` is a list of places; no axis names the thing | #93 S-1 | Here, P-b |
| `lc:Verdict` has no unknown, and is named for an outcome | #93 S-1 | Here: `lc:Unknown` is added, allowed only at acts on outside systems (o3, o5r, o13a, o13b, o13d). The class is renamed `lc:Outcome` by supersession, with `lc:Verdict` kept as a deprecated alias. `UNVERIFIED — Emil review` |
| No act applies infrastructure | #93 S-1 | Here, P-c and P-d |
| The occurrence record is the SDLC's audit log, and could be replayed | Issue | #94 (K-6) |

**Filing at G2.**

- **`DDD-dec-138`** files the G1 rulings, with `basedOn` for each claim and decision it rests on. The id was allocated by the project's coordinator and is checked again on every branch of both repositories at filing.
- **`DDD-address-25`** (P-a) and **`DDD-address-26`** (P-e), projected, on Q-5.
- **`applications/sdlc/`**: `sdlc.md` gains superseding sections for the scope, the axes, the act map, production and the shields. `acts.ttl`, `shapes.ttl`, `example-record.ttl`, `check.py` and the DORA queries change to match. `../pdlc/graph/acts.ttl` changes for oR's dependency and o1's split. Both checkers and `ci.py` pass.
- **The worked example** (Q-6). "Show stock on the product page", carried from the request through o1 to o16, with each new act's occurrence in the example record.
- **What is not changed.** Upstream canon. The method's live card, beyond a pointer from its "realise a change" example to the SDLC's new map. product-cli and Mantle. The first independent application case.

**Order of landing.** This branch sits on #93's (PR #128), on #92's (PR #126), on #90's (PR #112). It is rebased onto `main` once they land. #91 (PR #125) and #94 run beside it; whichever lands second rebases.

## Part C. What G1 is asked to rule

| Item | Recommended |
|---|---|
| Q-1 to Q-6 | The recommended answer of each |
| P-a | As proposed: the scope list, oUA in the tree across a cut, oR depending on it, `DDD-address-25` |
| P-b | As proposed, now (Q-4) |
| P-c | As proposed, with new ids o5r, o5c, o13a to o13e |
| P-d | As proposed |
| P-e | As proposed, with `DDD-address-26` |
| P-f | As proposed, with the filing ids checked at filing |
