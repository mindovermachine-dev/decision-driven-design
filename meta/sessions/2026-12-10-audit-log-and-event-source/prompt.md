A product that is event sourced keeps a log of every change to its data. That log does not say which pages a user visited, what they were shown, or what they did that changed nothing. On 2026-11-22 Emil ruled what each log holds and how they relate. This issue files those rulings and proposes where they belong.

Scope: a pattern for the products we build, found while applying the method. It is not a change to the method's steps and not a change to the SDLC map. Where it is filed is for G1. The candidates are the How, as a pattern, and the What's observation needs.

Depends on #93, which holds the principle this is a case of. Base when written: main at `1ecf914`, upstream pinned at v5.15.2 (`084bce7`). Check both.

## Update, 2026-11-24

#88 has landed as #89 (`DDD-dec-124`), and main is at `e334ec1`. The method's live card is `method/make-an-act-map.md`. The numbered step cards are no longer live. Where this issue says step 1's card or the method's cards, read the live card. The last decision on main is `DDD-dec-124`. By the G2 ruling on P-10 of that session, a move leaves `[PROPOSED]` only on a field report from a case outside the framework's own data. The trial behind this issue used the framework's own data.

## Ruled before this issue was opened (Emil, 2026-11-22)

1. To be replayed, an audit log does not need to state the ground read. It needs only the input given.
2. An audit log records, each time a user interacts with the system, what data was shown to them and what interaction they made. Who changed what, and when, comes from the event source. For what was shown, with event sourcing it is enough to record the aggregates shown and the time, and the data shown is then calculated.
3. Event sourcing does not hold which pages a user visited or what acts they did on a page. That is held in a separate log, and that log is the audit log. The audit log is the log of the acts users have done on the system. The event source is the log of changes made to the data in the system.
4. The audit log holds all acts, especially those that only return data.
5. The event and the act are never joined. They are two separate things: the event has the change locus of an aggregate, and the act has the change locus of the application. The event can be inferred from the act, so the act does not need to hold it. A question about what a user did and saw is always answered from the audit log, never from the event source.
6. Event sourcing must name the actor that changes the data.

## Stated by Emil, not ruled

- The audit log is another case of the pattern. "We just never use it to replay the acts of a user even though it could be used for that."

## Proposed by Claude, not ruled

Each needs its weakest point, falsifier and basis at G1.

- An act that changes data appears in both logs: once as something a user did, once as what it changed. An act that only returns data appears in the audit log alone.
- Inferring the event from the act uses the aggregate, the time and the actor. Ruling 6 is what makes the match certain.
- "Input" means everything that crosses the edge inward: what a user gives, what an external system answers, and the clock. An inward crossing is stored as content, because it cannot be calculated. An outward crossing is stored as a pointer, because we produced it and can calculate it again.
- The page shown is the ground supplied for the user's decision. Recording it by pointer satisfies `DDD-dec-52` for that decision.
- Calculating what was shown also needs the view and the user's access at that time. Time gives both if the deployment record and the toggle record are kept.
- A replay of a user's acts against a changed system reads the audit log, since the event source holds only outcomes. It is faithful only up to the first point where the changed system's output would have changed the user's choice.
- A reading leaves no state change. The audit log gives it a record, as an act that only judges leaves a record.
- A pointer copies no personal data into the log.
- Every act, at the grain of every request, is a large log. A record that no act is pulled by changes nothing.

## Withdrawn by Claude on 2026-11-22

- That a replayable log must record what was read.
- That an event should carry the id of the act that caused it.

## Already filed, not to be proposed again

- A dependency on a verdict is a dependency on the ground reading it was computed over, both recorded: `DDD-dec-52`.
- The decision that creates a pull is outside the scope, and the step we give the user is ours and is the edge: Emil's ruling of 2026-11-18, recorded for #81.
- Every occurrence is its own act, and what acts share is derivation, never identity: `DDD-address-02`, projected.
- Layers are acts decomposed. Emil, 2026-11-22: "The layers are already ruled as decomposing acts." The layer path is the chain of composite acts an act sits within (upstream `DDD-ground-06`, projected). So the relation between the act and the event is not a proposal here: the user's act on the application contains the change to the aggregate, and that is known from the design, not recorded per occurrence.

## Deliverables

1. The session record, with the rulings above in Emil's words and Claude's corrections attributed.
2. Proposals for G1, each with its weakest point first, its falsifier, what it breaks and what it rests on:
   a. the two logs, their subjects and what each holds;
   b. what an audit log entry records, and what is calculated;
   c. the relation between the act and the event;
   d. replay: what it reads, and its limit;
   e. where this is filed: the How, the What, or elsewhere.
3. After G1: file it where ruled, by supersession where it changes ruled material. Carry one example in the acme shop: a user who views an order and then cancels it.

## Gates

G1 after deliverable 2. Emil rules each proposal and where it is filed.
G2 after deliverable 3. A pull request against main, with the head to ratify named.

## Out of scope

Upstream canon. The method's cards. The SDLC map. Varve's own design. product-cli and Mantle. The first independent application case is never the worked example and is never named.

---
_Drafted by Claude in the planning project, from Emil's rulings of 20 to 22 November 2026._


---
_Generated by [Claude Code](https://claude.ai/code)_
