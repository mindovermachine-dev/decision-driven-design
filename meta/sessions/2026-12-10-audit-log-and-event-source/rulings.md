# Rulings — the audit log and the event source, 2026-12-10

Deliverable 1 of #94. Emil's rulings are recorded here as they reach the session, before any act on them. The rulings given before the session come first. G1 and G2 rulings are added below them when given, verbatim.

## Before the session: the rulings of 2026-11-22

The wording below is the issue's, verbatim. The issue was drafted by Claude from Emil's rulings ("Drafted by Claude in the planning project, from Emil's rulings of 20 to 22 November 2026"). So it is Claude's statement of his rulings, except where it quotes him. Whether it stands as the record is put to him at G1 (`proposals.md`, Q-1). No record of the 2026-11-22 discussion exists on any branch of this repository (F-1).

### Ruled, 2026-11-22

| # | Ruling, as the issue states it | Bears on |
|---|---|---|
| R-1 | To be replayed, an audit log does not need to state the ground read. It needs only the input given | P-b, P-d; the weakest point |
| R-2 | An audit log records, each time a user interacts with the system, what data was shown to them and what interaction they made. Who changed what, and when, comes from the event source. For what was shown, with event sourcing it is enough to record the aggregates shown and the time, and the data shown is then calculated | P-b |
| R-3 | Event sourcing does not hold which pages a user visited or what acts they did on a page. That is held in a separate log, and that log is the audit log. The audit log is the log of the acts users have done on the system. The event source is the log of changes made to the data in the system | P-a |
| R-4 | The audit log holds all acts, especially those that only return data | P-a, P-b |
| R-5 | The event and the act are never joined. They are two separate things: the event has the change locus of an aggregate, and the act has the change locus of the application. The event can be inferred from the act, so the act does not need to hold it. A question about what a user did and saw is always answered from the audit log, never from the event source | P-a, P-c |
| R-6 | Event sourcing must name the actor that changes the data | P-c, P-e |

### Stated by Emil, not ruled

- The audit log is another case of the pattern. "We just never use it to replay the acts of a user even though it could be used for that." (P-d. "The pattern" is #93's principle, ruled at #93's G1 for filing as `DDD-address-19`; bootstrap V-5.)

### Proposed by Claude in the issue, not ruled

The issue's list, with its wording, is in `prompt.md`. Nothing in `proposals.md` builds on it as a ruling.

### Withdrawn by Claude on 2026-11-22, as the issue records

- That a replayable log must record what was read.
- That an event should carry the id of the act that caused it.

## Corrections, with attribution

| # | Correction | By | Where |
|---|---|---|---|
| K-1 | The issue says "step 1's card" and "the method's cards". Since `DDD-dec-124` the live card is `method/make-an-act-map.md` | The issue's update of 2026-11-24 | `prompt.md` |
| K-2 | "Change locus" in R-5 is the thing acted on (the aggregate; the application), not the SDLC data's `lc:changeLocus`. #90 found the two senses and filed the first as "what we act on" (`DDD-dec-128`); #93 read Emil's order the same way (its K-3). This record reads R-5's "change locus" as "what the act acts on" | Claude, on reading #90's and #93's branches | P-a |
| K-3 | The issue's "A pointer copies no personal data into the log" (Claude's, not ruled) is half true. The data shown is not copied. But the input given, the subject's identity and its claims are kept as content (P-b), and they are personal data. So the audit log does hold personal data, and erasure meets "only ever add" (#93's P-d, weakest point) | Claude, on writing P-b | P-b |
| K-4 | The issue's "A reading leaves no state change. The audit log gives it a record, as an act that only judges leaves a record" (Claude's) must meet `DDD-dec-52`. The audit entry records the reading's inputs, never what was shown as stored content. What was shown is computed, as a verdict is | Claude, on reading `DDD-dec-52` | P-b |
| K-5 | The issue's example is "a user who views an order and then cancels it". The acme What has no cancel. Its nearest act is "ask for the refund", on the UI step "Order detail", whose intent is "The customer checks an order and asks for part of it back" (F-5) | Claude, from `probe.py` | Q-6 |

## Findings on filed material, at arrival

| # | Finding | Checked |
|---|---|---|
| F-1 | No file on any branch of this repository uses "audit log", except #93's prompt and proposals, which name this issue | `git grep` over every remote branch, 2026-12-10 |
| F-2 | R-1 reads against `DDD-dec-52` ("a dependency on a verdict is a dependency on the declaration it was computed from and the ground reading it was computed over, both recorded"). They meet only if a pointer counts as recording the reading: the aggregates shown and the time, from which the reading is recomputed. That holds only while what the recomputation needs is retained. The weakest point of the issue | `DDD-dec-52` on `main` |
| F-3 | The What already holds most of what R-2 needs. `what.md` §3.2.1: a UI step "is the point in a flow where a person sees something and acts"; its interactions each surface one projection (a View), offer one command, or enter one payload field. §3.4: a View is computed by its Projector's fold over events. §3.7: a scope rule selects what one subject kind sees, over the subject's claims | `what.md` on `main` |
| F-4 | `probe.py`, the actor. The What's only property on `sdlc:Event` is `sdlc:changes` (to an entity). Four properties reach `sdlc:SubjectKind`: `subject` (on a Trigger), `asSubject` (in a scenario), `offeredTo` (on a UI step), `forSubject` (on a scope rule). None is on an Event. The Decider receives the subject as an input "supplied by the system's authentication, never by the caller" (§3.3); nothing says the event it emits keeps it. R-6 is stated nowhere on the What | `probe.py` |
| F-5 | `probe.py`, the example. The acme What's commands are Place order and Refund order; none is cancel. Its UI step "Order detail", offered to Customer, has three interactions: "show the order" (display, View "Order summary"), "enter the amount" (numeric entry, field "amount"), "ask for the refund" (trigger action, command "Refund order") | `probe.py` |
| F-6 | `probe.py`, access. "Order summary" folds Order placed and Order refunded, and is scoped by two rules: "customers see their own orders", which reads the Customer's claim `customer_id`, and "staff see every order", which reads none. So calculating what a customer was shown needs their `customer_id` claim at the time. The event source does not hold it: the claim arrives with authentication | `probe.py` |
| F-7 | Q31 of `meta/holding-note-ground-axes-rev18.md` (Emil, a holding note) already says "the act log is an event stream" and "raw means at the trust boundary, as received". That is R-1's "input given", seen from the store | `main` at `bf563f6` |
| F-8 | `how.md` §4.3 already has a home for a rule with no evaluator: "A principle is not a kind. It is a decision with no violation description that others are `basedOn`." And §6 says a package is a product whose content is decision records. So "the How, as a pattern" has a concrete form: a principle and bindings resting on it, shippable as a package | `how.md` on `main` |
