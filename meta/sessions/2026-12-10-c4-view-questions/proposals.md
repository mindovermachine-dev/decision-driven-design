# Proposals — the two open questions from the C4-style views (#60), 2026-12-10

Claude proposes; Emil rules. Nothing here is in force until it is ruled at G1 and filed at G2.
Every section reference is to `applications/sdlc/what.md` at `bf563f6`.

Both proposals change prose only. Neither changes `ontology.ttl`, `shapes.ttl` or a pinned
example, so the edition pin does not move. Each check a proposal implies is listed as a successor
item for the next edition, under `DDD-dec-113` E-2's clause: a requirement added after an example
is pinned enters as `sh:Warning`.

---

## Q-C1 — where an external trigger enters

**The question (#60).** product-cli's level-2 view draws an edge from an external subject kind
into the system that receives its call. That needs the trigger to be placed in a system.

**What the text already says.** The What answers this, but only implicitly.

| Where | What it says |
|---|---|
| §3.2.5 | A system "owns its page graph, its flows, its UI steps and its triggers" |
| §3.1 | The event model within a domain is "commands, events, views, Deciders and Projectors". Triggers are not on the list |
| §3.2.0 | A Translation runs from events in system A to events in system B; a trigger is on one side of a system line |
| Examples | Every trigger in `acme-shop.ttl`, `-4` and `-5` is `sdlc:within` the system `shop-bff` |
| `shapes.ttl` | Nothing checks it. `KindNeedsContainerShape` asks only for some container |

### P-1 (recommended). A trigger is within a system, whatever its source

- A trigger is within exactly one system, read through `sdlc:within*`. This holds for `user`,
  `automated` and `external` triggers alike.
- An external trigger's system is the system that receives the call. Two systems that receive
  the same outside call each declare their own trigger.
- The command a trigger issues stays domain-level. The trigger is the system's surface onto it.
- §3.2.5 gains one sentence saying this. §3.1 is unchanged, because it already leaves triggers
  out.
- Successor item, next edition: a warning-level shape, "a trigger is within* a System".

**The weakest point.** One outside call, received once, that by its meaning lands in two systems
at once. P-1 makes the author either duplicate the trigger or name a gateway as a system of its
own. If a gateway is How, not What, neither choice is honest.

**Falsifier.** A What where an external trigger cannot be placed in one system without the
placement being a deployment fact. Example: the receiving endpoint is shared infrastructure, and
which system "owns" the call changes when the deployment changes.

**What it breaks.** If it fires, §3.2.5's "system identity is What; deployment identity is How"
line is drawn in the wrong place for triggers. The level-2 edge would then be a How view, not a
What view.

### P-2 (not recommended). Triggers may sit within the domain

An external trigger within a domain names no system, so the level-2 edge cannot be drawn. It also
contradicts §3.2.5 and the examples. It is listed only because #60 names it.

---

## Q-C2 — outside systems that have no What

**The question (#60).** `sdlc:translatesFrom` ranges over `sdlc:System`, so a Translation's source
must have a What of its own. A product that *reads from* an outside system with no What, such as a
national registry it polls, has no form.

**What the text already says.**

| Where | What it says |
|---|---|
| §3.2.0 | A Translation's read side "reads events from exactly one source system" |
| §3.7 | Subject nature `external` is "an outside system through an API call". Delegation is "an external subject kind whose claims carry the delegating principal" |
| §3.7 | "Authentication is How": the binding of a subject kind to a provider is per deployment |
| §3.1 | Reference data is instance data the system's meaning depends on, and it is What |

### P-3 (recommended). Push or pull is How; what arrives is an external trigger or reference data

- **The direction of the connection is How.** Whether the outside system calls us or we call it
  is transport, as authentication is. The What records only that a fact arrives from outside.
- **So a polled source is an external subject kind.** Data from it enters through a trigger with
  source `external`, within the system that receives it (P-1), acting as that subject kind.
- **Unless it is reference data.** If changing the datum changes what the product means (the
  §3.1 test), it is reference data, and it is What as reference data. The registry is then its
  declared provenance, not a trigger.
- **Translation stays between products with a What.** `sdlc:translatesFrom` is unchanged. A
  registry publishes state, not events, so a Translation was the wrong shape for it anyway.
- §3.7's line on `external` changes from "through an API call" to "whichever side opens the
  connection". The same reading goes into §3.2.0.
- Successor item, next edition: the `rdfs:comment` on `sdlc:sourceExternal` and
  `sdlc:natureExternal` says "An API request from outside the system". It is read-forever in
  edition 1, so it is corrected in edition 2.

**The weakest point.** A read made *during* a decision. Example: an order is accepted only if the
registry confirms the customer's address at that moment. A Decider is pure (§3.3), so it cannot
call the registry. Under P-3 the reading must arrive with the command, as a parameter, recorded
with the ground it was read over (`DDD-dec-52`). That is a claim about how such products are
built, and it is `UNVERIFIED — Emil review`.

**Falsifier.** A product whose meaning requires the outside read to happen inside the decision,
where carrying the reading on the command changes what the product decides.

**What it breaks.** If it fires, a read of an outside source needs its own building block. That is
a fifth block beside Trigger, Command, Event and View, and so a vocabulary change in a new
edition.

### P-4 (not recommended). A new kind for an outside source

Add `sdlc:OutsideSource` and widen `sdlc:translatesFrom` to `System ∪ OutsideSource`. This is a
vocabulary change, so it cannot enter edition 1. It also keeps the Translation pattern, which
reads events, for a source that publishes none.

### P-5 (not recommended). Not What at all

Treat the poller and its data as How and production data. Then the commands the poller issues
trace to no trigger, and pattern conformance (§3.2.0) warns on every one. The What would also hide
that the product depends on an outside party.

---

## Summary for the ruling

| Item | Proposal | Changes |
|---|---|---|
| Q-C1 | P-1: a trigger is within a system, whatever its source | one sentence in §3.2.5; a successor item for a warning shape |
| Q-C2 | P-3: push or pull is How; outside data arrives as an external trigger, or is reference data | §3.2.0 and §3.7 wording; a successor item for the ontology comments |
