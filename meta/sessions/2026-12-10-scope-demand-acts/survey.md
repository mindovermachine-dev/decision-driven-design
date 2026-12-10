# Survey — the What read as the act map of the product in use (deliverable 1)

Read at `4439825`. The issue's survey was read at `84aa466`. Between the two, `what.md` was
rewritten for readers with its section numbers kept (`c029b39`, `9009500`), and
`applications/sdlc/what/` did not change (`git diff --stat 84aa466 4439825 -- applications/sdlc/what/`
is empty). So the ontology lines and the example below are the issue's, checked again.

**Register.** The role of each kind is Claude's classification, `UNVERIFIED — Emil review`, except
where a ruling of 2026-11-18 is named. A role is read against the act map of the **product in
use** (the ruling of 2026-11-18, 10:19 context: "the product we are building"), not against the
work of specifying it.

## 1. The 38 kinds

`ontology.ttl` declares 39 `owl:Class` terms: the abstract `sdlc:WhatElement` and 38 kinds. Each
row gives the kind, its line in `ontology.ttl`, its `dct:source`, and the section of `what.md`
that defines it. Where the source is `schema/` or `move`, the section is the one that now carries
the kind.

| # | Kind | Line | `dct:source` | `what.md` | Role |
|---|---|---|---|---|---|
| 1 | Product | 80 | `schema/` | §3.0 | Scope |
| 2 | System | 90 | §3.2.5 | §3.2.5 | Scope (nested: a second scope, `DDD-address-07`) |
| 3 | Domain | 85 | §3.1 | §3.1 | Ground |
| 4 | BoundedContext | 124 | `schema/` | §3.1 | Ground |
| 5 | Entity | 132 | `schema/` | §3.1 | Ground axis: the thing acted on |
| 6 | ValueObject | 137 | `schema/` | §3.1 | Ground |
| 7 | Relation | 172 | `schema/` | §3.1 | Ground |
| 8 | ContextMapping | 193 | `schema/` | §3.1 | Ground |
| 9 | ReferenceData | 203 | §3.1 | §3.1 | Ground |
| 10 | SubjectKind | 433 | §3.7 | §3.7 | Ground axis: who acts. Two roles once the pull exists: see §2 |
| 11 | Nature | 438 | §3.7 | §3.7 | Ground (an enumeration on the subject axis) |
| 12 | ContextOfUse | 396 | `schema/` | §3.2.2 | Ground axis of a system's surface |
| 13 | InteractionClass | 391 | §3.2.2 | §3.2.2 | Ground (an enumeration on the surface axis) |
| 14 | DeclaredTarget | 404 | `move` | §4.1 | Ground declared outside the scope |
| 15 | Field | 147 | `schema/` | §3.1, §3.2.0 | The determinable, wherever it sits. See §2 |
| 16 | Trigger | 217 | §3.2.0 | §3.2.0 | Entry (source `user` or `external`); a dependency inside the map (source `automated`). See §2 |
| 17 | TriggerSource | 222 | §3.2.0 | §3.2.0 | Entry (an enumeration) |
| 18 | SystemRoot | 381 | `schema/` | §3.2.4 | Entry (into a system's surface) |
| 19 | Command | 238 | `schema/` | §3.2.0 | Act site, with a subject kind (ruling of 10:19) |
| 20 | UIStep | 322 | `schema/` | §3.2.1 | The edge (ruling of 10:45). The issue's table lists it as an act site. See §2 |
| 21 | NamedAlgorithm | 310 | §3.5 | §3.5 | Listed as an act site by the issue. Read here as a component the sites pull. See §2 |
| 22 | Decider | 270 | §3.3 | §3.3 | Component its act sites pull (ruling of 10:19) |
| 23 | Interaction | 327 | `schema/` | §3.2.1 | Edge of an act: one crossing at the step |
| 24 | Event | 243 | `schema/` | §3.2.0 | State change |
| 25 | View | 248 | `schema/` | §3.2.0 | Ground reading |
| 26 | State | 259 | §3.2 | §3.2.1 | Ground reading (an enumeration of a View's states) |
| 27 | Projector | 281 | §3.4 | §3.4 | Produces ground; no verdict (finding 4) |
| 28 | Invariant | 186 | `schema/` | §3.1, §3.3 | Tolerance (a governing decision anchored by predicate, ruling of 10:19) |
| 29 | Scenario | 291 | §3.3 | §3.3 | Tolerance, shown |
| 30 | QualityDemand | 418 | §3.6 | §3.6 | Tolerance (named "demand"; finding 5) |
| 31 | RuntimeBound | 422 | §3.6 | §3.6 | Tolerance |
| 32 | ArchitecturalConstraint | 424 | §3.6 | §3.6 | Tolerance |
| 33 | ScopeRule | 449 | §3.7 | §3.7 | Tolerance on a ground reading (named "scope"; finding 5) |
| 34 | StateAnnotation | 354 | §3.2.1 | §3.2.1 | Tolerance on a ground reading at the edge |
| 35 | Flow | 373 | `schema/` | §3.2.4 | View of the map, and an element. See §2 |
| 36 | Journey | 107 | §3.0.1 | §3.0.1 | View of the map, and an element. See §2 |
| 37 | AIO | 335 | `schema/` | §3.2.2 | Vocabulary only |
| 38 | ContentKey | 365 | §3.2.1 | §3.2.1 | Vocabulary only |
| — | Pull | — | — | — | **None.** No kind holds the pull (finding 1) |

Every `dct:source` names a section that exists in `what.md` at `4439825`, or `schema/` or `move`.

### Two corrections to the issue's table

| Kind | Issue's role | Read here | Why |
|---|---|---|---|
| UIStep | Act site | The edge | The ruling of 2026-11-18, 10:45: "The UI step is ours, and it is the edge". The person's decision at the step is world to the map. The issue's table was written before that ruling's consequence for the table was drawn |
| NamedAlgorithm | Act site | Component | `what.md` §3.5: a named algorithm is a primitive a Decider or Projector calls. It has no subject and no verdict of its own. By `DDD-address-02`, reuse across acts is a derivation relation, so it sits with the Decider. `UNVERIFIED — Emil review` |

## 2. Kinds with two roles, and why

The exit of deliverable 1: every kind has one role, or the record says why it has two.

| Kind | The two roles | Why it has two | Proposal |
|---|---|---|---|
| Field | The determinable, as an entity's field; a command's parameter; an event's content; a View's content; a subject's claim | The owner gives the role (finding 11). One kind, because a field's identity and wire name are the same thing in every owner (`DDD-dec-64` R-1) | None. Recorded |
| Trigger | Entry, when its source is `user` or `external`; a dependency inside the map, when `automated` | The source is the channel, and the patterns are checked by it (`what.md` §3.2.0). An automated trigger reads a View inside the scope | P-4 checks only the first role |
| SubjectKind | Ground axis (who acts); and, with a pull, the holder of the pull | The holder of a pull is an actor outside the product's decisions; the subject kind is how the product knows that actor (ruling of 10:41, "the ground should be states as well as the actor") | P-1 |
| UIStep | The edge; and the place where the human subject's act enters | The ruling of 10:45 puts both at the step: the product hands ground out and receives the pull back there | P-5 |
| Flow | A view of the map; an element with identity (decisions and quality demands anchor to it) | Finding 6 | P-6 |
| Journey | The same, across systems | Finding 6 | P-6 |

## 3. The test on `acme-shop-5.ttl`, re-run

`python3 applications/sdlc/what/check.py` at `4439825`: 87 ok or notes, 0 failures or skips. The
example conforms with no warnings, as `what.md` says.

Each finding was turned into a SPARQL query over the example merged with `ontology.ttl`, and run
with rdflib (the script is reproduced in §4). Predictions were written first (`predictions.md`,
P-3).

| Finding | Query | Result at `4439825` | Holds? |
|---|---|---|---|
| 7 | user triggers whose command no interaction offers | "customer places an order" → Place order | Yes |
| 7a | Views, and what they project | one View, "Order summary", over "Order placed" and "Order refunded": state of an order that exists | Yes: nothing a customer reads before placing an order |
| 7a | fields on "Order placed" | `customer_id`, `paid_total`. No origin | Yes |
| 8 | subject kinds with no trigger, UI step or scenario | Staff, with one scope rule | Yes |
| 9 | systems with no trigger within them | `shop-api` | Yes |
| 10 | Deciders and the commands they handle | "Order", 2 | Yes |
| 11 | field owners by kind | Entity 1 (3 fields), Command 2 (3), Event 2 (3), View 1 (1), SubjectKind 1 (1): 11 fields | Yes |
| 12 | flows | one, "refund" | Yes |
| 12 | commands no flow's step reaches | Place order | Yes |

Findings 7 to 12 hold as the issue states them. None is reported by edition 1's shapes.

### New in this re-run

13. **Rejections are the Decider's, not the command's.** `sdlc:rejects` sits on the Decider. A
    query for the rejections a person can reach through "Order detail" (which offers Refund
    order) returns all three invariants, including "order has lines", which only Place order can
    meet. The What cannot say which invariants a command can be rejected by. So the issue's
    check "every rejection a Decider can reach maps to an outcome the holder named" cannot be
    stated per act site in edition 1, and the residual count at a step over-reports. This
    follows from the ruling of 10:19: the Decider is the component, the site is (command,
    subject kind), and the edge that would tie a rejection to a site does not exist.
14. **Intent and purpose are the only "why".** Five elements carry `sdlc:purpose` or
    `sdlc:intent`: the product, the domain, both systems, and the one UI step. The step's intent
    ("The customer checks an order and asks for part of it back") is the refund pull in prose.
    No prose states the buying pull except the product's purpose ("Sell to consumers").
15. **W9 rests on no listed ruling.** `product-definition.md`'s basis table names no ruling for
    W9 or for the MCP phase order "structure, then behaviour, then surface". They came with the
    definition. A change to them supersedes Draft 5's text, not a `D1` ruling.

## 4. The query script

Run as `python3 -I q.py examples/acme-shop-5.ttl ontology.ttl` from `applications/sdlc/what/`.
It is the session's instrument, not a gate.

```python
import sys, rdflib
g = rdflib.Graph()
g.parse(sys.argv[1]); g.parse(sys.argv[2])
P = "PREFIX sdlc: <https://decision-driven-design.dk/ns/sdlc#> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> "
Q = {
"7": """SELECT ?tl ?cl WHERE { ?t a sdlc:Trigger ; sdlc:source sdlc:sourceUser ; sdlc:issues ?c ; rdfs:label ?tl . ?c rdfs:label ?cl .
  FILTER NOT EXISTS { ?i a sdlc:Interaction ; sdlc:command ?c } }""",
"7a views": """SELECT ?vl ?el WHERE { ?v a sdlc:View ; rdfs:label ?vl ; sdlc:projects ?e . ?e rdfs:label ?el }""",
"7a fields": """SELECT ?fl WHERE { ?e a sdlc:Event ; rdfs:label "Order placed" . ?f sdlc:within ?e ; rdfs:label ?fl }""",
"8": """SELECT ?sl (COUNT(?r) AS ?rules) WHERE { ?s a sdlc:SubjectKind ; rdfs:label ?sl . OPTIONAL { ?r a sdlc:ScopeRule ; sdlc:forSubject ?s }
  FILTER NOT EXISTS { ?t sdlc:subject ?s } FILTER NOT EXISTS { ?u sdlc:offeredTo ?s } FILTER NOT EXISTS { ?w sdlc:asSubject ?s } } GROUP BY ?sl""",
"9": """SELECT ?sl WHERE { ?s a sdlc:System ; rdfs:label ?sl . FILTER NOT EXISTS { ?t a sdlc:Trigger ; sdlc:within ?s } }""",
"10": """SELECT ?dl (COUNT(?c) AS ?n) WHERE { ?d a sdlc:Decider ; rdfs:label ?dl ; sdlc:handles ?c } GROUP BY ?dl""",
"11": """SELECT ?k (COUNT(DISTINCT ?o) AS ?owners) (COUNT(?f) AS ?fields) WHERE { ?f a sdlc:Field ; sdlc:within ?o . ?o a ?k } GROUP BY ?k""",
"12 flows": """SELECT ?fl WHERE { ?f a sdlc:Flow ; rdfs:label ?fl }""",
"12 unreached": """SELECT ?cl WHERE { ?c a sdlc:Command ; rdfs:label ?cl . FILTER NOT EXISTS { ?i a sdlc:Interaction ; sdlc:command ?c ; sdlc:within ?u . ?u sdlc:inFlow ?f } }""",
"13": """SELECT DISTINCT ?ul ?cl ?il WHERE { ?x a sdlc:Interaction ; sdlc:within ?u ; sdlc:command ?c . ?u rdfs:label ?ul . ?c rdfs:label ?cl .
  ?d sdlc:handles ?c ; sdlc:rejects ?inv . ?inv rdfs:label ?il }""",
"14": """SELECT ?k ?l ?p WHERE { ?e ?pp ?p ; a ?k ; rdfs:label ?l . VALUES ?pp { sdlc:purpose sdlc:intent } }""",
}
for name, q in Q.items():
    print("==", name)
    for row in g.query(P + q):
        print("  ", " | ".join(str(x).split("#")[-1] for x in row))
```
