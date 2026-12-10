# Proposals for G1 — the audit log and the event source

Deliverable 2 of #94. Written 2026-12-10 on #93's branch at `46ff5c9` (on #92's, on #90's, on `main` at `bf563f6`), with canon read at `v5.15.2`. Nothing here is filed, and nothing under `core/`, `method/`, `applications/` or `README.md` has changed.

Everything below is Claude's, `UNVERIFIED — Emil review`, except where a ruling is cited by its number in `rulings.md` (R-1 to R-6) or a filed claim is cited by id. #93's G1 ruling ("accept all recommendations", 2026-12-10) is read from #93's thread and is not yet on its branch (bootstrap V-5). So `DDD-address-19` (the principle) and `-20` (the outcome of an outward act) are cited below as ruled for filing, by their #93 proposal text, not as files.

By the G2 ruling on P-10 of `DDD-dec-124`'s session, nothing here leaves `[PROPOSED]` or `projected` on this session's evidence. The acme shop is invented. Its lines are exposition, not evidence.

**The weakest point of the whole issue: is a pointer a record of the ground read?** R-1 says replay needs only the input given, not the ground read. `DDD-dec-52` says a dependency on a verdict needs the ground reading "recorded". The user's act depends on what they were shown. R-2 records it by pointer (the aggregates and the time) and calculates it. That meets `DDD-dec-52` only while everything the calculation reads is retained: the events up to that time, the View's logic as deployed then, the scope rule in force then, and the subject's claims then (F-6). Lose any one and what was shown becomes unknown, and by `DDD-ground-02` unknown is never a pass. Two of the four are not in either log today: the deployment in force, and the claims. And erasure of personal data deletes from the first. Q-3 asks what the entry must hold so that the pointer stays a record.

## Part A. Questions to settle first

Each can be answered in a line. The recommended answer comes first.

| # | Question | Recommended | What it settles |
|---|---|---|---|
| Q-1 | **The record.** `rulings.md` holds R-1 to R-6 in the issue's wording, which Claude drafted from your rulings of 22 November. Does that wording stand as the record of your rulings? | Yes, as drafted. Give your own words for any it gets wrong | Whether `DDD-dec-137` can quote the issue's wording as yours |
| Q-2 | **Whose acts go in the audit log?** R-3 says "acts users have done". The What has three trigger sources: user, external, automated (`what.md` §3.2.0) | **User and external.** Both bring input across the edge, which cannot be calculated (P-a). An automated trigger reads a View and issues a command with "no business logic", so its act is calculated from the event source and the clock, and needs no entry | Whether an integration partner's calls are audited, and whether automations are |
| Q-3 | **What makes the pointer a record?** (The weakest point.) | **The entry holds, as content, everything that crossed inward: the subject and its claims, the clock, and the input given. It holds, as pointers, what we produced: the aggregates shown, and the What-version and deployment in force.** The deployment record and the What-version log are kept as long as the audit log. Where a pointer's target is lost, what was shown is recorded as unknown, never recomputed against a later state | Whether R-1 and `DDD-dec-52` agree. On this answer they do: the reading is recorded by its inputs |
| Q-4 | **The grain.** An entry per HTTP request, or per act? | **One entry per interaction of a UI step that reaches the system** (`what.md` §3.2.1), plus one per navigation that shows a step. The What's interactions fix the grain, so the log is as large as the number of user acts, not of requests. A request with no What interaction behind it (a prefetch, a health probe) is not a user act | The issue's "every act, at the grain of every request, is a large log" |
| Q-5 | **Where is it filed?** (Deliverable 2e.) | **Option A, the How**: a principle record, "two logs, never joined" (`how.md` §4.3, F-8), and two bindings resting on it: every user-facing interaction is realised with an audit write (coverage over the What's interactions), and every event record names its subject (R-6). Written in a new section of `how.md`, with the records as a package in a successor item. **Option B, the What**: a section of `what.md` saying what an audit entry points to, as an observation need. **Option C, both**: the bindings in the How, and R-6 as a What rule, since a public event's payload is "a public wire contract" (§3.2) | Where a practitioner finds it. On A, nothing in the What changes, and the What-edition hashes that the How examples pin are untouched |
| Q-6 | **The example.** The issue asks for "a user who views an order and then cancels it" | **View the order, then ask for a refund**, on the acme UI step "Order detail" (K-5, F-5). Its intent is "The customer checks an order and asks for part of it back". No cancel is added to the acme What | Whether the acme What graph changes. It is pinned by hash in `how-examples/` |
| Q-7 | **Is the inward/outward line a claim?** | **Yes, `DDD-address-23`, projected** (P-a). It says which part of #93's "what cannot be restored" is which: what crossed the edge inward. Nothing in it is particular to software, so a successor item proposes it upstream with `DDD-address-19` | Whether P-a is filed as a claim or only in the How |

## Part B. The proposals

Each names its weakest point first, then the proposal, what it rests on, its falsifier and what it breaks.

### P-a. The two logs, their subjects, and what each holds

**Weakest point.** "Input" in R-1 is wider than what a user types. The clock, an external system's answer and the subject's claims all cross the edge too, and none of them can be calculated afterwards. If "input given" means only the user's entries, R-1 is false: a replay with the user's entries and the wrong clock or the wrong claims shows different data.

**Proposal.** The two logs, as ruled (R-3, R-4, R-5), with one line that separates what each must hold as content from what it may hold as a pointer.

| | The audit log | The event source |
|---|---|---|
| Its subject | The acts of users (and, on Q-2, external systems) on the application | Changes to the data |
| What the act acts on (K-2) | The application | One aggregate |
| An entry exists for | Every act, including one that only returns data (R-4) | Every change (an act that changes nothing leaves no event) |
| It answers | What a user did and saw (R-5) | Who changed what, and when (R-2, R-6) |
| Joined to the other | Never (R-5) | Never |

`DDD-address-23`, projected (Q-7). Its statement:

> What crosses a system's edge inward is kept as content, because nothing inside can calculate it again; what the system produced is kept as a pointer to the inputs and the logic it was produced from. A record that keeps both can be replayed; a record that keeps only what was produced cannot be told apart from a calculation.

Its region:

- **It is a case of `DDD-address-19`** (#93, ruled for filing). What crossed inward is exactly "what cannot be restored". The rest can be replaced without reading, because the record states what is to stand.
- **Inward crossings**: what a user gives; what an external system answers (`DDD-address-20`, #93, records it with unknown as a value); the clock; the subject's claims from authentication.
- **Outward crossings and products**: what was shown; an event's effect on a View; a verdict (`DDD-dec-52`: computed, never stored).
- **Arithmetic and modelling, apart.** That a View is a fold over its events is true by construction, and is not evidence. The modelling claim is that keeping only inward crossings as content lets every question about what a user saw be answered without storing what they saw.

**Rests on.** R-1 to R-5. `DDD-address-19` (#93, ruled for filing). `DDD-dec-52`. Q31 of the holding note ("raw means at the trust boundary, as received", F-7). Upstream `DDD-delivery-01` (projected): a record that no act is pulled by changes nothing, which is why the audit log is earned only by the questions it answers (R-5's last sentence).

**Falsifier.** An audit entry that holds every inward crossing as content and every product as a pointer to retained inputs, whose recomputed "shown" differs from what the user's screen showed. Then something crossed the edge that the line does not name, or the logic is not a function of its inputs.

**What it breaks.** Nothing filed. #93's table of cases for `DDD-address-19` could gain the audit log as a fourth row, as Emil stated ("another case of the pattern"). That is #93's file to change, and is left to its G2 or a successor.

### P-b. What an audit entry records, and what is calculated

**Weakest point.** The time does not fix the position in the event source. Two events on one aggregate can share a timestamp at the clock's resolution, and a write can commit after the read began. So "the aggregates shown and the time" (R-2) can recompute to a state the user never saw. The fix is the store's log position, where the store has one; but R-2 ruled the time, and a position is Claude's addition.

**Proposal.** On Q-3's and Q-4's recommended answers:

| Field | Kept as | Why |
|---|---|---|
| The subject: its kind and identity | Content | Crossed inward with authentication |
| The subject's claims at the act | Content | Crossed inward; scope rules read them (F-6) |
| The time | Content | The clock crossed inward |
| The UI step and the interaction | Pointer to What elements | Produced by us; named in the What-version in force |
| The input given: payload fields entered, the navigation target | Content | Crossed inward (R-1) |
| The aggregates shown, per View the step surfaces | Pointer: aggregate ids | R-2 |
| The position read (*Claude's addition*) | Pointer: the event source's position at the read, where it has one | The weakest point above. Without it, the time stands as ruled |
| The What-version and deployment in force | Pointer, or found by the time from a retained deployment record | The View's logic and scope rules then |

Calculated, never stored: the data shown (the View's fold over the aggregates' events up to the position, filtered by the scope rule over the claims); whether the command was accepted or rejected (the Decider is pure, `what.md` §3.3, so its verdict is recomputed, per `DDD-dec-52`); the events the act caused (P-c).

**Rests on.** R-1, R-2, R-4. `DDD-dec-52`. `DDD-address-23` (P-a). `what.md` §3.2.1, §3.3, §3.4, §3.7 (F-3, F-6).

**Falsifier.** As P-a's. And: an act whose recomputed "shown" changes when recomputed later from the same entry, with nothing lost in between. Then the calculation reads something the entry does not name.

**What it breaks.** Nothing filed. K-3: the audit log holds personal data as content (the subject, the claims, the input). Erasure on request meets "only ever add". That is #93's P-d weakest point, met here in its sharpest form, and it is not resolved by this issue.

### P-c. The relation between the act and the event

**Weakest point.** Inference by aggregate, time and actor is certain only if one actor cannot cause two changes to one aggregate at the same instant. Two quick refunds from one customer, or a retry after unknown (`DDD-address-20`), can do it. R-6 removes the ambiguity between actors, not within one.

**Proposal.** As ruled (R-5): never joined, and the event inferred from the act. The inference has two halves, and only the second reads per occurrence:

1. **From the design, not per occurrence.** The act's interaction names its command (`sdlc:command`); the command names the events it may emit (`sdlc:emits`) and the aggregate it targets. So which aggregate and which events an act can change is read off the What, as the issue's "Already filed" says of layers (upstream `DDD-ground-06`).
2. **Per occurrence.** The event source, at that aggregate, near that time, with that actor (R-6), gives the event, or none. None is a rejection or a failure, recomputed by the Decider (P-b).

Where the inference is ambiguous (the weakest point), the answer is "one of these events", never a guessed join. The withdrawn proposal stays withdrawn: the event carries no act id.

R-6 on the What: today no property connects an Event to a subject (F-4). On Q-5 option A, R-6 is a How binding over every event record. On option C, it is also a What rule.

**Rests on.** R-5, R-6. `what.md` §3.2, §3.3. Upstream `DDD-ground-06` (projected). `DDD-address-02` (projected): the act and the event are different occurrences, related by design, not by identity.

**Falsifier.** A question about a user's act, asked of real logs, that the inference cannot answer and a join would have: the same actor, the same aggregate, two events at one instant, and the user's two acts showing different inputs.

**What it breaks.** Nothing filed. The What's vocabulary, on option C only: an Event gains a subject edge.

### P-d. Replay: what it reads, and its limit

**Weakest point.** The issue's limit, "up to the first point where the changed system's output would have changed the user's choice", cannot be checked. Nobody knows what the user would have chosen. A limit that cannot be checked is not a limit.

**Proposal.** A limit that can be checked. Replay a user's acts against a changed system by reading the audit log in order. At each act, compute what the changed system would have shown, and compare it with what the original showed (both recomputed, P-b). **The replay is faithful up to the first act where the two differ.** From there on, the user's recorded input is a record of a choice made over other ground, and the replay is a projection, not a record.

- Against the unchanged system, replay reproduces every act.
- The event source cannot drive this replay: it holds outcomes, not the inputs or what was shown (R-3).
- Emil stated that the audit log could be used for this and never is. This is the use.

**Rests on.** R-1, R-3, R-5. P-b. `DDD-dec-52`: a computed thing depends on its retained inputs.

**Falsifier.** A replay in which what was shown is the same at every act, and the changed system still accepts or rejects an act differently from the original. That is not a failure of replay: it is the change being tested. It falsifies the proposal only if the difference cannot be traced to the change in the Decider or the View.

**What it breaks.** Nothing filed.

### P-e. Where this is filed

**Weakest point.** A How decision anchors to a What element (`how.md` §3). "Every user-facing interaction is audited" quantifies over every interaction, so it anchors at the product node, the widest anchor, which the How examples' checker warns on. A pattern that every product should carry may be the What's, not the How's.

**Proposal.** On Q-5 option A:

- **`DDD-dec-137`** files the G1 rulings, with `basedOn` for each claim and decision it rests on.
- **`DDD-address-23`**, projected, on Q-7.
- **`how.md`** gains a section, "The audit log and the event source", holding: the principle record (two logs, never joined, R-3 to R-5); the binding "every interaction of a UI step that reaches the system is realised with an audit write holding the fields of P-b", with coverage over the What's interactions; the binding "every event record names its subject" (R-6); the replay of P-d. The acme example carried through it (below). Nothing earlier in `how.md` is reworded.
- **Not filed here**: the signed records in `how-examples/`. They are a successor item, since the checker needs fact projectors that do not exist (`how.md` §12).
- **Not changed**: the method's cards, the SDLC map, upstream canon, Varve's design (the issue's out of scope).

**The example, at G2** (acme; invented; on Q-6):

| # | The customer, c-1 | Audit log | Event source |
|---|---|---|---|
| 1 | Opens "Order detail" for order o-7 at t1 | Entry: Customer c-1, claims `customer_id = c-1`, t1, step "Order detail", interaction "show the order", input: o-7, shown: Order o-7 (View "Order summary"), What-version and deployment in force | Nothing. The act only returned data (R-4) |
| 2 | Enters 40 and asks for the refund at t2 | Entry: as above, t2, interaction "ask for the refund", input: amount 40, order o-7 | "Order refunded" on Order o-7 at t2, actor Customer c-1 (R-6) |
| 3 | Asks for 150 at t3, more than remains | Entry: as above, t3, input: amount 150 | Nothing. The Decider rejects; the rejection is recomputed, never stored |

"What did c-1 see before refunding?" reads entry 1 and recomputes "Order summary" for o-7 from its events up to t1, under "customers see their own orders" with `customer_id = c-1`. "Who refunded o-7?" reads the event source. Neither joins the other (R-5).

**Rests on.** F-8 (`how.md` §4.3, §6). R-1 to R-6.

**Falsifier.** A product that files the bindings and still cannot answer "what did this user see and do" from its audit log alone.

**What it breaks.** On option A, nothing filed. On B or C, the What's edition gains a section or a property, and the What-edition hashes that `how-examples/` pins by file must be checked.

## Part C. What G1 is asked to rule

| Item | Recommended |
|---|---|
| Q-1 to Q-7 | The recommended answer of each |
| P-a | As proposed, filed as `DDD-address-23` |
| P-b | As proposed, with the position read as Claude's addition, or the time alone as ruled |
| P-c, P-d | As proposed |
| P-e | Option A: `how.md`, with `DDD-dec-137` and `DDD-address-23` checked again on every branch of both repositories at filing |

`DDD-address-24` is not used.

**Order of landing.** This branch sits on #93's (PR #128), on #92's (PR #126), on #90's (PR #112). It is rebased onto `main` once they land. Its G2 edits are to `how.md` and `core/`, not to `method/make-an-act-map.md`, so it does not collide with #91 to #93.

**Successor items.** `DDD-address-23` upstream, with `DDD-address-19`. The signed records in `how-examples/`. Erasure of personal data against an append-only log (K-3; #93's P-d).
