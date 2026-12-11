# Proposals for G1 — map, tree and process

Deliverable 2 of #92. Written 2026-12-10 on #90's branch at `1c0d31a` (on `main` at `bf563f6`), with canon read at `v5.15.2` (`084bce7`). Nothing here is filed, and nothing under `core/`, `method/`, `applications/` or `README.md` has changed.

Everything below is Claude's, `UNVERIFIED — Emil review`, except where a ruling is cited by its number in `rulings.md` (R-1 to R-4) or a filed claim is cited by id. The issue's "Proposed by Claude, not ruled" list is Claude's, so nothing here builds on it as a ruling.

Every proposal amends the live card, [`method/make-an-act-map.md`](../../../method/make-an-act-map.md), by supersession: a new section that supersedes, where they differ, the lines it names, which stay as written. That is how `DDD-dec-124` and `DDD-dec-128` changed it. #91 amends the same card in parallel, so the G2 edits go in new sections only.

**The weakest point of the whole issue.** Read the obvious way, ruling 2's per-tree checks cannot fail. A composite act in the data declares no readings of its own (F-6). If its readings are taken to be the ones its children take from outside it, then "every reading of the parent is taken in by a child" is true by definition, and so is "every reading of a child comes from the parent or a sibling". `probe.py` runs both on the acme SDLC and PDLC trees and finds 0 failures, by construction. That is arithmetic, not evidence. The checks say something only if a composite act's readings are declared before it is decomposed. Q-2 asks for that.

## Part A. Questions to settle first

Each can be answered in a line. The recommended answer comes first.

| # | Question | Recommended | What it settles |
|---|---|---|---|
| Q-1 | **The record.** `rulings.md` holds R-1 to R-4 in the issue's wording, which Claude drafted from your rulings of 21 November. Does that wording stand as the record of your rulings? | Yes, as drafted. Give your own words for any that it gets wrong | Whether `DDD-dec-134` can quote the issue's wording as yours |
| Q-2 | **A composite act's readings: declared or derived?** | **Declared.** A composite act is placed and described like any act (group A, with A-5 and A-6 from #90), before it is decomposed. Its readings are what the whole act reads to decide. The derived list is then compared with the declared one, and the two checks are that comparison | Whether ruling 2's per-tree checks can fail (the weakest point above). It also means move 2 places composite acts, which no move does now (`DDD-dec-130`, F-8) |
| Q-3 | **Which trees does the per-scope check run on?** Ruling 2 says "a reading that leaves a tree". Every act's decomposition is a tree (R-1). In the probe, o4's reading of o3 leaves the tree under "build" and lands on "frame", its sibling. That is the per-tree check at the SDLC, not a crossing between trees | **Top acts' trees.** Inside one top act, what leaves a subtree is checked by the per-tree check at the composite above it. The per-scope check runs where no composite holds both ends | Whether one reading can be checked twice, under two names |
| Q-4 | **Does a process keep its north?** `DDD-address-08` fixes the view by norths. Ruling 3 fixes it by one act and does not mention north | **Kept, but it no longer fixes the view.** The act fixes the view. Its north is the determinable of the pull whose determinate lands at the act's outcome. It answers why the process runs, as `DDD-address-08`'s falsifier asks ("a process whose holders can name no determinable it answers") | Whether `DDD-address-08`'s second falsifier limb survives into the new claim |
| Q-5 | **How is `DDD-address-08` superseded?** Ruling 4 names only its limit, but ruling 3 changes what fixes the view as well (F-3) | **Option A.** A new claim states the process as ruled (P-c). `DDD-address-08` is retired, with `retired_from: projected`, and kept in the graph with R-3 and R-4 as the correction that retired it. **Option B.** `DDD-address-08` stays live. The new claim is filed beside it, and a note on `DDD-address-08` says which parts it supersedes | Whether one statement or two say what a process is |
| Q-6 | **What is "realise a change"?** Deliverable 3 draws it in the acme shop. No act in the data has that label | **The SDLC composite act.** Its tree is frame, build, accept, and land and run, with 13 act sites. `DDD-dec-114`'s Round 9 already reads the SDLC as a composite act within the PDLC | Which tree deliverable 3 draws |

## Part B. The proposals

Each names its weakest point first, then the proposal, what it rests on, its falsifier and what it breaks. Worked lines use the acme shop, which is invented; they are exposition, not evidence. The probe (`probe.py`) reads the data and changes none of it.

### P-a. Map and tree, and the two scopes in a tree

**Weakest point.** Ruling 1 adds little to filed canon. `DDD-address-06` already says containment is a tree under each top act, and `DDD-address-07` that a further top act is a further tree in the same map (F-4). The difference between the act's scope and the map's scope is already filed by #90 (K-2). What is new is small: any act's decomposition, not only a top act's, is a tree; it is drawn as a view; and the two scopes meet in a tree.

**Proposal.** No new claim for ruling 1. The card states it, and adds how the two scopes meet.

- **The map's scope gives the map** (R-1; `DDD-address-06`). It is a set of decisions.
- **Every act's decomposition is a tree in the map** (R-1). A composite act is the root of its tree. Its children are the acts one layer below it. Dependencies between act sites are a separate graph, which may loop over sites (`DDD-address-06`). The tree is containment; the graph is who reads whose outcome.
- **The act's scope narrows down a tree.** A child acts only inside its parent's act's scope (A-5, from #90). This is condition 3 of P-d.
- **The map's scope cuts across a tree.** A tree may hold act sites whose decisions lie outside the map's scope. That is a cut (P-c).

For the SDLC tree (Q-6), the probe finds one cut inside it. "Approve" (o10) is held by the locus owner: inside the How owner's map at locus How, outside it at locus What. By the trace's step 3, those are two act sites.

**Rests on.** R-1. `DDD-address-06`, `-07` (projected). `DDD-address-12` and A-5 (projected, `DDD-dec-128`, on #90's branch).

**Falsifier.** A child that must act on something outside its parent's act's scope for the parent's outcome to hold, in a decomposition its holders accept. Then the act's scope does not narrow down a tree.

**What it breaks.** Nothing filed. If #90's A-5 is changed before it lands, this proposal follows it.

### P-b. The two checks as the exit check

**Weakest point.** The one at the top of this file. With derived readings, both per-tree checks are identities. With declared readings (Q-2), they have content, and they cost a readings list for every composite act. A second weakness: the per-scope check restates the trace. The trace's step 2 already sends a reading made inside the scope to its act, and a reading made outside to the edge with a pull statement. The per-scope check adds no rule. It gives the trace a form per tree.

**Proposal.** On Q-2 and Q-3's recommended answers:

| Check | Runs at | Passes when | A failure means |
|---|---|---|---|
| **Per tree, 1** | Each composite act placed | Every declared reading of the composite is taken in by at least one child | The decomposition dropped a reading, or the composite's reading was not ground (it fails the admission test). A finding either way |
| **Per tree, 2** | Each composite act placed | Every reading of a child comes from a declared reading of the composite or from a sibling's outcome | The composite's description missed a reading, or ground enters the tree unseen. A finding |
| **Per scope** | Each top act's tree | Every reading that leaves the tree lands on another tree inside the map's scope (a dependency, written as in the trace) or on the edge (a pull, with a pull statement) | Nothing new: the trace's three outcomes, per tree |

The card's exit checks change by supersession:

- **Move 2** places composite acts as well as act sites. Each is described with group A before it is decomposed.
- **Move 3's exit check** gains: for every composite act placed, the two per-tree checks, each failure written as a finding.
- **"When to stop"** gains a fourth condition: every top act's tree passes the per-scope check.

Loops do not break the checks. They are about where a reading comes from in the tree, not about order. A rework loop is one act site with many occurrences, and occurrences are acyclic (`DDD-address-01`, `-06`).

From the probe, on the SDLC tree in the How owner's map: three readings leave the tree. o1b reads oC (the edge: #103's pull) and o2b reads o2a (the edge: the release for work). o1b reads o1, which is split by locus: inside at How, the edge at What, as the live card's first worked example already found.

**Rests on.** R-2. `DDD-address-01`, `-06`, `-07` (projected). Upstream `term:admission-test` (settled). The trace (`DDD-dec-124`).

**Falsifier.** A decomposition its holders accept as right in which a child must read something that neither its parent nor a sibling reads or produces. A standard read once, a regulation, or a material (A-6) is the likeliest. Then check 2 forces every ancestor to declare the reading, or the check is wrong.

**What it breaks.** The acme data: no composite act declares a reading (F-6), so the data cannot run the checks without derivation. A finding for #95, not a change here. `DDD-dec-130`'s T-9 (P-e).

### P-c. The process as a view of one act, and the supersession of `DDD-address-08`

**Weakest point.** One crossing, two names. Where the map's scope cuts a tree, the live card's trace stops at the edge and writes a pull. "A cut is a handoff, not a violation" calls the same crossing a handoff. Both hold only if the map and the view read the crossing differently: **in the map, a cut is a pull at the edge; in the process view, it is a handoff.** A practitioner will meet both names for one thing.

**Proposal.** A new claim, `DDD-address-16` (id taken at filing; `-14` and `-15` are named in proposal by #102, PR #124), on Q-4 and Q-5's recommended answers. Its statement:

> A process is the named view of one act's decomposition, with that act as the node. The view runs over the act's whole tree, wherever the map's scope cuts it. Where the map's scope cuts the tree, the work changes hands.

Its region says:

- **The act is the node; the process is the view** (R-3). A process is still a saved view with a name, never a node, and no decision is anchored to it (2026-11-17 R-5, kept). Decisions anchor to the act and to the sites in its tree. The view and the act may share a name.
- **North** (Q-4). The north of a process is the determinable of the pull whose determinate lands at the act's outcome. It is kept as the answer to "why does this process run?", and it no longer fixes the view.
- **Past the scope** (R-4). The view may run past the map's scope. Where the scope cuts the tree, the view marks a handoff. The map writes a pull at its edge for the same crossing.
- **One act, one view.** A view of two acts with no common root is not a process. It is two processes and the dependencies between them.

**The supersession of `DDD-address-08`, written out.**

| `DDD-address-08` | Becomes |
|---|---|
| "a named view of one act map, fixed by one or more norths" | A named view of one act's decomposition, fixed by the act (R-3). North kept, not fixing (Q-4) |
| "optionally bounded by composite acts inside the map's scope" | Bounded by exactly one act, which may sit anywhere in the map (R-3) |
| Region: "from each north's entry act to the act where its determinate lands, both inside the map's scope" | The act's whole tree, which may run past the map's scope (R-4) |
| "A process is a human understanding of work, scoped within an area of expertise" | Kept |
| "A process is a saved view with a name. It is never a node of the map, and no decision is anchored to it. A view is not a second act map" | Kept |
| Falsifier limbs 1 and 2 (holders do not recognise the view; no determinable once the calendar is set aside) | Kept |
| Falsifier limb 3 (answers no gap between two states at any time) | Kept with north (Q-4) |
| Mantle's ruling of 2026-11-17, "a view with a bound and no north" | The same idea, now with a north. O-9 of 2026-11-17 is then answered here, not in Mantle's project |

For the SDLC (Q-6): the process "realise a change" is the view of the SDLC composite act's tree, 13 act sites in four composites. The How owner's scope cuts it at "approve" (o10) when the locus is What. There the work goes to the locus owner and comes back: a handoff in the view, and a pull at the How owner's edge in the map.

**Rests on.** R-3, R-4. `DDD-address-08` (projected), in the parts kept. 2026-11-17 R-5. `DDD-address-06`, `-07`. The trace (`DDD-dec-124`).

**Falsifier.** A process its holders recognise that cannot be drawn as one act's decomposition, because its steps sit in two trees with no common root in any map. Or a cut at which the work does not change hands, because one holder takes the decisions on both sides.

**What it breaks.** `DDD-address-08` (retired under option A). Step 1b's unit, "a process", which is not live. The promotion condition of `DDD-flow-01` to `-04`, which then reads "a second act's decomposition, mapped with the live card" (P-e). `DDD-dec-114`'s Round 9 reading of the SDLC as a composite act within the PDLC is kept, and now also names a process.

### P-d. A sound process: the five conditions, and the batch

**Weakest point.** Two things. First, soundness adds little: condition 2 is already enforced in the data over sites (F-5), and conditions 4 and 5 are ruling 2's per-tree checks. Only conditions 1 and 3 are new. Second, "a sound process" has no acceptance relation yet. Your words, "if it violates the structure it isn't a sound process", are stated, not ruled, and nothing says what an unsound process costs. Filed as a claim about outcomes, it would have no measure.

**Proposal.** On the card, `[PROPOSED]`, as a rule for drawing a process, not as a claim about how well it runs. No new claim. A process is sound when its tree meets five conditions:

| # | Condition | Where it comes from | Checked by |
|---|---|---|---|
| 1 | One root, with one outcome | R-3: the act is the node. One outcome is the root's determinable (A-2) | Group A of the root |
| 2 | Every step has exactly one parent | `DDD-address-06`'s first falsifier limb | `shapes.ttl`, over sites (F-5) |
| 3 | A step acts only inside its parent's act's scope | P-a; A-5 | A judgement, as A-5's check is |
| 4 | Every reading of the parent is taken in by a step | R-2, per tree 1 | P-b |
| 5 | Every reading of a step comes from the parent or a sibling | R-2, per tree 2 | P-b |

**Rework loops and shared code** keep all five. A rework loop is one step with many occurrences. Shared code is many occurrences pulling one component, a derivation and not a parent (`DDD-address-02`).

**The batch.** One occurrence that takes in the outcomes of many occurrences of another act, as a release takes in many changes. Over sites, the batch's site has one parent, so condition 2 holds. Over occurrences, it has many. Three readings:

| Option | Reading | Consequence |
|---|---|---|
| **A (recommended)** | **Wrongly drawn, not unsound.** A batch is the root of its own tree, whose determinable is what goes in the batch. It reads the outcomes of many occurrences of the other tree | That reading leaves one tree and lands on another inside the scope. Under R-2 it is a dependency, not a pull. Both processes stay sound |
| B | Unsound. A batch breaks condition 2 over occurrences | Lean's reading of batching as waste. Every release process is unsound |
| C | Open. Carried to T2b as a finding to record | Nothing ruled now |

The acme record holds no batch (F-7), so none of A to C can be shown on the data.

**Rests on.** R-2, R-3. Your statement on soundness, not ruled. `DDD-address-01`, `-02`, `-06`. A-2 and A-5.

**Falsifier.** A process its holders call sound, which works, breaks one of the five, and cannot be redrawn to meet it. Or one that meets all five and that its holders do not recognise as a process. For option A: a batch whose outcome must be stated item by item, because it settles something for each item that its own determinable does not hold, such as a partial roll-back. Then it has many parents in fact.

**What it breaks.** Nothing filed. If option B is ruled, any release process on a future map is unsound by rule.

### P-e. The effect on T2b's pre-registration and on step 1b

**Weakest point.** T2b's pre-registration is not written (`prereg-t2b.md` exists on no branch), and `DDD-dec-130`, which says what goes into it, is not landed (PR #110). This proposal changes items in a document that does not exist yet, on the ground of a decision that is not filed on `main`.

**Proposal.**

- **T-9 is taken into the card.** On Q-2, move 2 places composite acts and move 3 runs the per-tree checks. T-9's second half ("each composite act named in any layer path is placed as a site") becomes part of the moves. Its first half (record what the moves left, as a finding about the method) stays, since it tests the card that was sealed.
- **T-10 stays an evaluation pass.** The records beside the map are group B and occurrences, not trees. #92 does not change them. T-11 is not #92's.
- **A new item, T-12**, for `prereg-t2b.md`. Per composite act, both per-tree checks, recorded pass or fail. Per top act, the per-scope check. Per process its holders name, the view drawn and shown to them, against P-c's falsifier and `DDD-address-08`'s first limb. Every batch found, with the reading ruled under P-d.
- **Sealing.** `DDD-dec-130` seals after #90 to #93 land, and redoes the evaluability table first if they change what a prediction needs. #92 does: the two layer predictions need composite acts, and the card would now place them. So the table is redone before sealing.
- **Step 1b** is not live. Its unit, "a process", reads under `DDD-address-16`. The live card's row for step 1b in "Where the numbered cards went" does not change. The promotion condition of `DDD-flow-01` to `-04`, "a second process mapped with the method step", is read as "a second act's decomposition, mapped with the live card". `DDD-dec-134` states that reading. The four flow claims are not edited.

**Rests on.** `DDD-dec-130` (on PR #110, its Q-2 and P-15). `DDD-dec-124`. P-b, P-c.

**Falsifier.** A T2b map made with the amended card on which the two layer predictions still cannot be evaluated. Then taking T-9 into the card did not do what it was for.

**What it breaks.** `DDD-dec-130`'s reading of "a map made by the four moves" as the moves plus an evaluation pass of T-9 to T-11 narrows to T-10 and T-11. If #110 is changed before it lands, this proposal is checked against it again.

### P-f. Lean as a limiting case

**Weakest point.** Lean's andon cord gives anyone on the line the right to stop it. That moves a decision across the map's scope. So Lean does not always hold the scope fixed, and the limiting case below holds only where Lean leaves decision rights alone.

**Proposal.** One paragraph on the card, `[PROPOSED]`. Lean is this model with one parameter fixed: **the map's scope**. Lean optimises flow inside one act's tree (your statement). It sees each cut as a handoff and tries to remove the wait at it. It takes as given who decides what, which is the map. The model adds the map: who governs each process, and where a handoff is also a pull. Where Lean moves a decision right, as with andon, this model reads it as a new declaration of scope, and so a second map (`DDD-address-07`).

**Rests on.** Your statement, not ruled. `DDD-address-07`. P-c.

**Falsifier.** A Lean practice, central to it and not marginal, whose main means is to change who decides what. Then the scope is not Lean's fixed parameter.

**What it breaks.** Nothing filed. It is exposition.

### P-g. Filing and the card, at G2

- **`DDD-dec-134`** files the G1 rulings, with `basedOn` for each claim and decision it rests on. The id was allocated by the project's coordinator and is checked again on every branch of both repositories at filing.
- **`DDD-address-16`** (P-c), projected, if option A or B of Q-5 is ruled. Under option A, `DDD-address-08` is retired with `retired_from: projected`.
- **The live card** gains a superseding section, "Amended `[PROPOSED]`: map, tree and process", naming the lines it supersedes: move 2's act, move 3's exit check, "When to stop". New sections: "Trees and the two checks" (P-a, P-b), "The process: a view of one act" (P-c), "A sound process" (P-d), and Lean (P-f). The canon table gains `DDD-address-16`. No line filed by `DDD-dec-124` or `DDD-dec-128` is reworded.
- **The worked example.** "Realise a change" (Q-6) drawn as a tree, with the How owner's scope laid over it and each cut marked. Data under `applications/` is read and not changed. Its findings go to #95.
- **The plugin.** A card change is what `ddd-method` reads. The method release that carries it re-pins the plugin (`DDD-dec-121`). A successor item, as #90 recorded.

**Order of landing.** This branch sits on #90's (PR #112). It is rebased onto `main` once #112 lands, and again if #91 lands first.

## Part C. What G1 is asked to rule

| Item | Recommended |
|---|---|
| Q-1 to Q-6 | The recommended answer of each |
| P-a to P-c | As proposed |
| P-d | As proposed, on the card only, with option A for the batch |
| P-e | As proposed |
| P-f | As proposed, on the card |
| P-g | As proposed, with the filing ids taken at filing |
