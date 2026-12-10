# Proposals — scope, demand and acts in the What (deliverable 2)

Every proposal is `[PROPOSED]`. Claude proposes; Emil rules at G1. Each gives its weakest point
first, what it rests on, a falsifier, and what it breaks. Where it rests on no filed claim or
ruling, it says so. The property names are Claude's and are not vocabulary until ruled.

## What is on `main`, and what is not

The issue says G1 follows what is on `main` and names three open issues. At `4439825`:

| Issue | State | Bearing |
|---|---|---|
| #90, describing an act fully | PR #112, open | Amends the live card's act description. P-5 reads group A against the What without it |
| #93, the order: scope, things, pull, acts | PR #128, open (`DDD-dec-135`, `DDD-address-19`, `-20`) | Its order is an entry into move 1. P-8's phase order is compatible with it; nothing here depends on it |
| #94, the audit log and the event source | PR #129, open (`DDD-dec-137`) | Where an observed origin is recorded (Q-3). Its finding that the What has no actor on Event bears on P-1 |
| #104, sdlc edition 2 | PR #111, open (`DDD-dec-131`) | Where new vocabulary goes (P-7, Q-6) |
| #60, where triggers enter | PR #108, open (`DDD-dec-126`) | An external trigger is within the receiving system; a source with no What is an external subject kind. Used by P-1 and P-4 |
| #92, map, tree and process | PR #126, open (`DDD-dec-134`; retires `DDD-address-08`) | P-6 reads flows and journeys against `DDD-address-08` as on `main`, and against `-16` if it lands |

None has landed. Every proposal below is written against `main` and says where a landing would
change it.

## Questions for Emil

| # | Question | Options | Recommendation |
|---|---|---|---|
| Q-1 | Is the pull a kind of the What? | (a) yes, `sdlc:Pull`, an element (P-1); (b) no, a pull is read from purpose and triggers, never authored | (a). Without it findings 7 to 9 have nothing to be checked against |
| Q-2 | Is the system a further ground axis of an act site, so one command reached through two systems is two sites? (open under the ruling of 10:19) | (a) yes; (b) no, the site is (command, subject kind) only | (a), P-5. `DDD-dec-126` (if it lands) already has two systems each declare their own trigger for one outside call |
| Q-3 | Where is the origin of a pull declared when it is outside the scope and known? | (a) a small kind, `sdlc:Origin`, within the product (P-1); (b) a literal on the pull; (c) an external subject kind, as `DDD-dec-126` does for outside sources | (a). An origin is ground the pull arises from, not an actor and not prose |
| Q-4 | Are UI step and named algorithm moved in the role table (`survey.md` §1)? | (a) UI step is the edge, named algorithm a component; (b) as the issue had them | (a) for the UI step, on the ruling of 10:45. The named algorithm is `UNVERIFIED` |
| Q-5 | Product-cli's phase order (W9): a demand phase before structure, or a supersession of the order? | (a) scope, demand, structure, behaviour, surface (P-8); (b) the pull is phase-free, like open questions | (a) |
| Q-6 | Which edition carries the pull? | (a) edition 2, before it is tagged, stacked on #111; (b) edition 3, after #111 lands | (a), if #111 is not tagged at G2. One edition, one pin, one re-pin for product-cli |
| Q-7 | Do the What and the product definition land together or as two pull requests? (the issue's G1 question) | (a) one pull request; (b) two, the What first | (b). The definition cites the What's commit (D1.24's rule for the tool); PR #131 also edits the definition |

---

## P-1. The pull as a kind of the What

**Weakest point.** A pull states its outcomes, and the Decider produces them. The two are authored
separately and can drift. P-4's check C4 catches an outcome no scenario shows. It cannot catch a
Decider that produces an outcome the pull never named, until rejections are tied to commands
(finding 13).

**Proposal.** A pull is an element, `sdlc:Pull`, within the product or a system.

| Property | Range | Card. | Meaning | Rests on |
|---|---|---|---|---|
| `sdlc:heldBy` | SubjectKind | 1 | The actor who decides, outside the product's decisions. One holder per pull: two holders with different tolerances are two pulls | Ruling of 10:41 ("the ground should be states as well as the actor"); `DDD-address-11` (expected is held per holder) |
| `sdlc:about` | Field | 1 | The determinable: a field, within its entity | Ruling of 10:41; `DDD-address-09`; finding 11 |
| `sdlc:arisesFrom` | View or Origin | 1..n | The ground the holder read: a View of ours, or a declared origin outside the scope | Ruling of 10:47 (required); `DDD-ground-05` (projected) |
| `sdlc:Outcome` | element within the pull | 2..n | The outcomes, two or more that cannot all hold together | 2026-11-18 R-1; `DDD-address-09` |
| `sdlc:tolerates` | Outcome | 1..n | What the holder expects: the **expected** state of `DDD-address-11` | `DDD-address-11` |
| `sdlc:answers` | on a Trigger, to a Pull | 0..1 | The entry that takes the pull in | `DDD-address-06` (an entry act per determinable) |
| `sdlc:Origin` | element within the product | — | A known origin outside the scope, with a label and a definition (Q-3) | Ruling of 10:47, Claude's reading, `UNVERIFIED — Emil review` |

Derived, not authored: where the determinate lands (trigger → command → events, or the rejecting
invariants); the four states (specified: the Decider and invariants in force; expected:
`tolerates`; observed: the verdict, computed, never stored, `DDD-dec-49`, `DDD-dec-52`; actual:
not read); the flow (P-6).

Not modelled, by the ruling of 10:52: an origin that cannot be known. Where a pull actually came
from is observed and belongs to the record (#94's subject, if it lands).

**In acme.** Two pulls: "a customer wants part of an order back" (held by Customer, about
`refunded_total`, arises from "Order summary", outcomes given back and refused, tolerates given
back, answered by "customer asks for a refund"); "a consumer wants to buy" (held by Customer,
about an order existing — **no field holds it**, and it arises from no View: findings 7 and 7a).
So the worked example needs a catalogue View and a field for the buying pull, which is a change to
the example, not to the kind.

**Falsifier.** A pull whose answering trigger issues a command that targets another entity than
the one owning `about`, or whose trigger acts as another subject kind than `heldBy` (the issue's
falsifier). Or: a pull whose determinable is no field, only a composite of fields, in a product
other than acme.

**Breaks.** The closure of edition 1 (new terms need a new edition, P-7). The example: every
pinned example stays; a new one carries pulls (P-7). Product-cli: a new node kind, and a phase
(P-8).

**Open, carried from the issue.** A pull may be authored before its field exists (P-8 handles it
as an open question). A pull that arrives because time passed has no trigger source: edition 1's
three sources are `user`, `external` and `automated`. Read here: time passing is an automated
trigger reading a View that carries the clock, which needs no new source. `UNVERIFIED — Emil
review`.

## P-2. The scope of the map, and the other "scope" and "demand"

**Weakest point.** The scope ruled on 2026-11-18 (R-2) is the decisions the map's holders take
without asking anyone else. The product's boundary in `what.md` §3.0 is ownership: the domains and
systems it owns. They differ where a product references a domain across a boundary (§3.0, the
Translation): those decisions are not ours, though the What names the domain.

**Proposal.**
1. The act map of the product in use has the **product** as its scope. A **system** is a nested
   scope, so a map of one system is a second map (`DDD-address-07`). No new kind.
2. A referenced domain across a product boundary is outside the scope. Its events are ground that
   crosses the edge.
3. The other uses keep their names, which are on the wire and in pinned examples, and `what.md`
   gains one paragraph that separates them:

| Word | Use | What it is in the map |
|---|---|---|
| scope | the map's scope (product, system) | The scope of `DDD-address-06` |
| scope rule | a View's visibility, §3.7 | Tolerance on a ground reading, per subject kind |
| authoring scope | a grant over element kinds, §5 | Authority over the specification, not the product in use |
| quality demand | §3.6 | Tolerance, not demand in the sense of `DDD-address-09` and `-10` |

**Rests on.** 2026-11-18 R-2; `DDD-address-06`, `-07`. The table is Claude's reading.

**Falsifier.** A product whose map must stop inside one of its own systems, or must include
decisions in a domain it only references.

**Breaks.** Nothing ruled. One paragraph in `what.md` §3.0.

## P-3. `sdlc:purpose` and `sdlc:intent` once the pull exists

**Weakest point.** A purpose such as "Sell to consumers" names several pulls at once. Nothing can
check that the pulls in a scope add up to its purpose, so purpose stays prose.

**Proposal.**
1. `sdlc:purpose` stays, as the scope's statement. A scope with a purpose and no pull is a finding
   (C6, P-4).
2. `sdlc:intent` stays. Its debt rule stands (`what.md` §3.2.1). "A missing pull" is added to what
   intent is promoted into. The intent-reliance rate counts it.
3. A step's pull is derived, never authored: step → interaction → command ← trigger → pull. In
   acme the step "Order detail" gets the refund pull this way, and its intent then says nothing
   the model does not.

**Rests on.** `what.md` §3.2.1 (intent is debt); finding 1; finding 14. No filed claim.

**Falsifier.** A UI step whose intent states a reason that is not a pull and not any of the
existing promotion targets.

**Breaks.** Nothing ruled. One sentence in §3.2.1.

## P-4. The checks the order makes possible, and their severity

**Weakest point.** C4's second half (a reachable rejection maps to an outcome) cannot be stated
per site in edition 1 (finding 13). It is held back until rejections are tied to commands.

Every check is new, so by `DDD-dec-113` E-2's clause every one enters as `sh:Warning`. None
refuses a write.

| # | Check | Finding | Severity | Why warning |
|---|---|---|---|---|
| C1 | Every `user` or `external` trigger answers a pull | 2 | Warning | The pull may be authored later; and E-2's clause |
| C2 | Every pull is answered by a trigger. One that is not is reported as "expected, with nothing specified" | the edge pass | Warning | A finding, by definition |
| C3 | A pull and its answering act sit at one ground position: the command targets the entity that owns `about`, and the trigger's subject is `heldBy` | the issue's falsifier | Warning | E-2's clause. It may become a violation in a later edition |
| C4 | Every tolerated outcome of a pull is shown by a scenario whose subject is `heldBy` | the issue | Warning | Needs later elements |
| C5 | A `user` trigger whose subject is human has its command offered at a UI step offered to that subject | 7 | Warning | Needs later elements |
| C6 | A subject kind with ground (a scope rule) and no pull, trigger, step or scenario; a scope (product or system) with a purpose and no pull | 8 | Warning | A finding |
| C7 | A system with no trigger within it | 9 | Warning | A finding. Under `DDD-dec-126`, if it lands, `shop-api`'s callers enter through an external trigger within it |
| C8 | A pull has `arisesFrom` | 7a | Warning | Required by the ruling of 10:47. E-2's clause makes it a warning in its first edition |

**Not a shape: the residual at a step.** A rejection a human subject can reach through a UI step
is a decision the step could have encoded and left to an actor who cannot be taught. Count them
per step, as a report, not a shape. In acme, "refund within paid" is reachable through an
unbounded numeric entry. The count over-reports until finding 13 is answered (the query found
"order has lines" too).

**Rests on.** `DDD-dec-113` E-2; the ruling of 10:45 and the canon the issue checked at `v5.15.2`
(`term:encoded`, `term:conservation`, `DDD-measure-04` reported, `DDD-cost-05` projected). The
residual is the issue's reading, which canon does not state with the customer as actor.

**Falsifier.** A What with no findings under C1 to C8 whose holders, shown it, name a pull it does
not carry.

**Breaks.** acme-shop-5 gains warnings under the new edition (it has findings 7, 7a, 8, 9). Its
"no findings" is a statement about edition 1 and stays true there.

## P-5. The act site, and ownership against the layer path

**Weakest point.** If the system is a ground axis (Q-2), the act address of a command depends on
which surface reached it. That is right for the edge, and it splits a site for a command that
`automated` triggers in two systems reach for one reason.

**Proposal.**
1. The act site is (command, subject kind), as ruled on 10:19, **and the system of the trigger**
   (Q-2, recommended yes). Read: entity targeted, subject kind, system.
2. The UI step is the edge, not an act site (ruling of 10:45). The person's decision there is
   world.
3. `sdlc:within` is ownership: where an element is specified. It is not the layer path. The layer
   path of a site is read, not authored: product ▸ system (of the trigger) ▸ bounded context (of
   the command). It crosses the ownership tree's branches, as finding 10 found.
4. Group A of the live card, read on the What: A-1 is "the command is the product's" (within the
   scope); A-2 is the field the command's events change; A-3 is the Views the Decider and the
   step read, each produced inside (a Projector) or at the edge (a trigger); A-4 is the address
   above. This is the issue's group A reading, `UNVERIFIED — Emil review`, tested on acme in
   `survey.md` and holding for the refund site.

**Rests on.** The ruling of 10:19; the ruling of 10:45; `DDD-ground-06` (the occupant is not in
the address: the system is a What element, never an occupant); `DDD-address-02`; `DDD-dec-126`
Q-C1 if it lands. Q-2 rests on no filed ruling.

**Falsifier.** The ruling's: a governing decision that can be stated only about the Decider as a
whole, and about none of its sites through an applicability predicate. For Q-2: a governing
decision that must cover one command's occurrences in two systems and cannot be stated by a
predicate over both sites.

**Breaks.** Nothing ruled, if the system axis is read and not authored. Subject coverage
(`what.md` §3.7) stays a warning. A missing scenario for a site is a site with no stated
tolerance (the issue's open point); C4 covers it.

## P-6. Journey and flow: views that are also elements

**Weakest point.** A flow is more than a view. UI steps are `inFlow`, a flow has an `entryPage`,
and quality demands can be within a flow. Remove a flow and something else changes, which is the
test a journey passes and a flow fails.

**Proposal.**
1. Both stay elements: decisions and quality demands anchor to them (`DDD-dec-54`, `-55`).
2. A flow is read as the view of the map fixed by its pulls: the pulls answered by triggers whose
   commands its steps offer. Derived, not authored.
3. A flow whose steps answer no pull is a finding (an extension of C1).
4. A journey stays as ruled: it references and does not contain.

**Rests on.** `DDD-address-08` on `main` (a process is a named view fixed by one or more norths; a
north is the determinable of a pull). If #92 lands, `DDD-address-08` is retired and
`DDD-address-16` (a process is a view of one act's decomposition) governs, and point 2 must be
re-read against it before G2.

**Falsifier.** A decision that must be anchored to a flow and cannot be restated over the sites
its pulls reach.

**Breaks.** Nothing ruled. Finding 12 (the one flow is named after its pull) becomes the rule.

## P-7. A new edition, and the pinned examples

**Weakest point.** Edition 2 (#104, PR #111) is not ruled or tagged. Joining it couples two pull
requests. Waiting for it means a third edition shortly after the second.

**Proposal.**
1. The pull and its checks go into the next edition of `sdlc:`. Edition 1 does not change. If
   edition 2 is not tagged at G2, they join it (Q-6 (a)), in `applications/sdlc/what/edition-2/`
   per #104's L-1.
2. `acme-shop.ttl`, `-4` and `-5` do not change, nor their vectors. They are pinned by published
   records, and the hash law makes any change a new graph.
3. A new example, `acme-shop-6.ttl`, carries the two pulls, a catalogue View and its Projector, a
   UI step for placing an order, and resolves findings 8 and 9 (Staff's step, `shop-api`'s
   external trigger), so that it has no findings under the new edition. Its vectors are written
   once, as `vectors-6.json`.
4. The hash law (`DDD-dec-63`, `-73`) does not change. New elements are What elements under the
   product IRI.

**Rests on.** `DDD-dec-72` (the edition pin); `DDD-dec-113` E-2 and E-5; #104's L-1 (not landed).

**Falsifier.** A pinned record whose hash no longer recomputes after the change.

**Breaks.** Product-cli's pin, which names edition 1 (`DDD-dec-72`). A re-pin is a decision, made
when product-cli adopts the edition, not here.

## P-8. Product-cli's definition

**Weakest point.** A pull's `about` names a field, which is structure. A demand phase before
structure therefore authors a forward reference. P-8 carries it as an open question, which the
definition already makes phase-free and gating (chapter 3, MCP).

**Proposal.**
1. **The order of the chapters stays.** It is outside-in: the promise, who it is for, the surface,
   the formats. Chapter 1 is already the tool's pull, in prose. Renumbering would break every
   chapter reference in the basis table.
2. **Scope first.** Chapter 1 opens with the tool's scope: which decisions are the tool's, which
   are Writ's and the author's. It points to chapter 8 for the boundaries in full. Rests on R-2.
3. **A stated pull for each verb.** Chapter 3's command table gains a column, "answers": the pull
   each verb takes in, with its holder (author, agent, realiser). A verb with no pull is a
   finding.
4. **The phase order (W9).** Superseded by: scope (product, domains, systems), then demand
   (pulls), then structure, then behaviour, then surface. A pull whose field does not yet exist
   is held with an open question that gates leaving the structure phase. W9's rule, "cannot
   author a node before the nodes it derives from exist", stands: a pull derives from the scope
   only.
5. **A new draft.** Draft 6. The pull is a node kind added to `domain new`.

**Rests on.** 2026-11-18 R-2 (scope first); `DDD-dec-124` (the four moves); finding 15 (W9 cites
no ruling, so this supersedes Draft 5's text and no `D1` ruling).

**Falsifier.** An agent session that cannot propose a pull before structure without guessing a
field it later has to retract more often than not.

**Breaks.** Draft 5's chapter 3 (MCP phase order) and W9's text; D1.10's wording is read, not
changed. PR #131, if it lands first, means a rebase of the definition.

## P-9. What is filed at G2

**Weakest point.** The claim below is software-specific and projected, and its falsifier is the
issue's. A claim with no independent case adds a node and no evidence.

**Proposal.**
1. `DDD-dec-141` files the G1 rulings and names what changes at G2.
2. One claim, `DDD-address-31`, projected: "In a software product's What, every entry (a user or
   external trigger) answers one pull, held by the subject kind the trigger acts as and about a
   field of the entity its command targets." Falsifier: P-1's. Kept only if Emil wants the
   checks C1 and C3 grounded in a claim rather than a decision.
3. The ruling of 10:45's reading ("can't teach the actor, so encode the act's decisions") is
   actor-general. It belongs upstream as an issue, not here. It is listed as a successor item.

**Rests on.** The coordinator's allocation; both ids checked free on every branch at arrival.

**Breaks.** Nothing.
