# Proposals for G1

Every row here is `[PROPOSED]`. Claude proposes; Emil rules. Each recommendation is Claude's, and
is marked `UNVERIFIED — Emil review` where canon or a ruling does not settle it. Read at `a59c4db`,
pin `v5.15.2`. The rulings this rests on are the issue's 1 to 7 (2026-12-05) and R-2 to R-5
(2026-12-06), verbatim in `prompt.md`, and `DDD-dec-131` (rule 1, with R-10's dimension kind),
filed on PR #111 and not yet landed.

## Weakest point first

**Effective tolerance must not be part of the act address.** #90's G1 ruled that the address
answers five questions, tolerance among them (R-10 of #90, filed in `DDD-dec-128` on PR #112, not
yet landed; F-4). If the address held the *effective* tolerance, every
applied set would move the acts it matches, change which occurrences coincide, and so edit the
acts in all but name. That breaks ruling 5. Q-1 asks Emil to rule the line: the address and the
act's description carry the act's *own* declaration; a set's contribution is computed at the
act-site and never stored on the act. If Q-1 goes the other way, P3 and P7 fall with it.

The second weak point is that **nothing can be tightened yet** (F-3). No act or element in the
repository declares a response time, so P4's "tighten" limb is projected and unexercised. Every
set applied today would only add dimensions.

## Questions the proposals depend on

| # | Question | Recommendation |
|---|---|---|
| Q-1 | Is a matching constraint part of the act, its address or its description? | **No.** The act's address and description carry its own tolerance declaration, which answers #90's question "where is the acceptable deviation stated?". A matching set is found by predicate at the act-site and is never written on the act. Applying or removing a set moves no act. This reads #90's ruled R-10 narrowly; it does not change it. `UNVERIFIED — Emil review` |
| Q-2 | An act declares no value on a dimension (comment 1, opened item 2: "today a command carries none"). What does a matching constraint do? | **It adds the dimension.** The act's declared tolerance is unbounded on that dimension; the effective value is the constraint's. P7's readout shows it as *added*, not *tightened*. Nothing on the act changes, so no act needs a tolerance before a set applies. This also answers F-3 for now |
| Q-3 | §3.6's two kinds (comment 1, opened item 1): keep `sdlc:RuntimeBound` and `sdlc:ArchitecturalConstraint`, or remove them now that measured-or-inspected is a property of the dimension? | **Keep both in edition 2.** Add a warning that a demand's kind agrees with its dimension's measured-or-inspected. Removing them is a supersession of §3.6 in a later edition, by its own decision. Edition 2 enters as warnings (`DDD-dec-113`, R-6 of #104), and removal is not additive |
| Q-4 | Where do dimensions live (comment 1, opened item 3)? | **In edition 2, the two proving dimensions (response time, data-store jurisdiction) are framework vocabulary in the `sdlc` namespace, like the AIOs.** Whether adopters may register dimensions is the same open question as registering AIOs (`what.md`, "Not settled yet"), and is recorded beside it, not decided here. A shared package across products needs that route first |
| Q-5 | What gives a dimension its quantity kind and unit (R-2)? | **QUDT quantity-kind and unit IRIs** (for example `quantitykind:Time`, `unit:MilliSEC`). It is the standard RDF vocabulary for both, and rule 1, point 2 needs a unit that a check can read without text. A set-valued dimension (jurisdiction) has no quantity kind and needs no unit (#104, Q-4). `UNVERIFIED — Emil review`: no ruling names an external unit vocabulary |

## P1 to P7

| # | Proposal (the issue's) | Recommendation | Filed as |
|---|---|---|---|
| P1 | A constraint is a decision in constraint form, anchored through an applicability predicate over act addresses | **Adopt, with R-2 beside it.** The predicate (`DDD-ground-01`) says *where* it applies; dimension, comparator and value say *what* it demands. A received constraint held by the What is a quality demand; an elected one is a How decision in constraint form. A constraint lands on components through the occurrences that pull them (`DDD-address-02`), which is how ruling 4's "different maps, same components" holds | `DDD-dec-132` |
| P2 | A constraint set is a named group with one source, one owner and one scope, attached by predicate only | **Adopt, R-3's three fields first** (name, source, members). Owner and scope are this proposal's additions: owner is the source's principal (the What owner for a received set, the How owner for an elected one); scope is the map's declared scope (`DDD-address-06`). `UNVERIFIED — Emil review` for owner and scope | `DDD-dec-132` |
| P3 | Effective tolerance at an act-site is the intersection of the act's declared tolerance and every matching constraint; computed, never stored; both stay on record | **Adopt, as a projected claim.** With R-10's three meanings of tighter, the intersection is one generic rule per dimension type: the minimum (or maximum) for numeric, the set intersection for allowed values, the union for required values. Canon supports it: each holder of the outcome holds a tolerance (`DDD-address-11`, F-5). Per `DDD-dec-52`, the effective value is a verdict-like computation: record the sets and declarations it was computed over | `DDD-address-14` |
| P4 | A constraint only tightens, or adds a dimension; loosening is a supersession of the act's tolerance by the act's principal | **Adopt, in the same claim as P3.** It is what makes the intersection well defined: a set that could loosen would make the result depend on the order of application | `DDD-address-14` |
| P5 | An empty intersection is a conflict; a determinable, so a pull | **Adopt, as its own projected claim.** It is `DDD-address-09`'s case exactly: two or more outcomes that cannot all hold together, inside the map's scope. The conflict is placed where the trace stops, at the owners of the two constraints | `DDD-address-15` |
| P6 | The entries of a map are where a reading lands on the scope's edge; "all entries" closes on the scope declaration | **Adopt, as part of the decision.** It is a definition of what ruling 4 asks for, and its check is mechanical once a scope is declared. F-1 shows it cannot be run on a product today: no product-in-use map is declared | `DDD-dec-132` |
| P7 | The gap between declared and effective tolerance is shown per act before a set is adopted | **Adopt, as a readout in `method/make-an-act-map.md`, beside the durations readout.** A set is a lens on the map, never a dimension of its layout. Per act the readout shows: dimension, declared, effective, and *added*, *tightened* or *conflict*. Add F-6: where a tolerance tightens, the choices that now become decisions. The step card is below. The method text goes to G2, written after #90 to #95 amend the same file, or as one appended section that merges cleanly | method, at G2 |

## The dimension, as #104's edition 2 needs it

#104's P2 row 1 waits on this G1. The vocabulary below is the shape this session recommends for
it. It is written into `what/ontology.ttl` and `what/shapes.ttl` by #104's edition 2 change, not
here, so that one change edits the vocabulary.

| Element | Properties | From |
|---|---|---|
| `sdlc:Dimension` | quantity kind (QUDT IRI, or none for a set); unit (QUDT IRI, quantities only); tighter: `lower`, `higher`, `fewer`, `more`; checked by: `measured` or `inspected` | R-2, R-10, Q-5 |
| `sdlc:Constraint` | dimension; comparator; value (typed by the dimension); applicability predicate; traces to (a received constraint or a decision, for an elected one) | R-2, P1, ruling 3 |
| `sdlc:ConstraintSet` | name; source (`received` or `elected`); members; owner; scope | R-3, P2 |
| `sdlc:QualityDemand` | gains dimension, comparator and value, as warnings; `sdlc:statement` stays for people (#104 R-7) | #104 P2 row 1 |

The weak point R-4 names stays: a boolean dimension passes this in form. None is proposed.

## The step card: apply a constraint set

| Field | Content |
|---|---|
| Step | Apply a constraint set to an act map. A part of move 4 or after it; the placement is `[OPEN]` (the issue's "where it lands in the method") |
| Decision discharged | Whether to adopt the set over this map's scope. Commitment: adoption, not realisation |
| Ground in | The map with its declared scope and axes; the set (name, source, members); each act's own tolerance declaration, where it has one |
| Act | Evaluate each member's predicate over the map's act addresses; intersect per dimension; classify per act |
| Artefact out | The readout per act and dimension: declared, effective, added, tightened or conflict. Computed, with the sets and declarations recorded (`DDD-dec-52`) |
| Value made visible | Before adopting a set, the person adopting it sees which acts it binds, by how much, where it conflicts, and which choices become decisions. A constraint whose predicate matches no act is visible as unanchored |
| Cost and relocation | Predicates must be written over declared axes. Where none fits, the cost moves to declaring an axis (F-1, F-2). Conflicts move to the owners of the two constraints, as pulls |
| Exit check | Every member matches at least one act or is reported unanchored; every conflict is a pull with an owner |
| Principal | The set's owner adopts it; an act's principal alone may loosen that act's own tolerance |

## The sustained example: Acme Shop

| Case | As R-2 | Predicate | Today |
|---|---|---|---|
| Residency (received, from `acme-shop-5.ttl`) | jurisdiction of a data store; allowed values; within; {EU} | acts whose state change writes personal data | **Cannot be written.** No product-in-use map, no data axis (F-1) |
| Response time (ruling 7's numbers) | response time; `unit:MilliSEC`; at most; 100 | the act "place order" | Invented for illustration: "place order" declares no 300 ms today (F-3) |
| Injected dependencies (ruling 2, elected) | inspected; boolean | o5 in the SDLC map | **Matches o4, o5 and o7** (F-2), and is boolean, the weak point R-4 names |

Two of three cases hit a gap in the repository before they hit the proposals. That is the result
the probes were for: constraint sets need a product-in-use map with declared data axes, and an
axis that says what an act changes, before they can run on real data.

## Ids and filing

| Id | Holds | Status |
|---|---|---|
| `DDD-dec-132` | Rulings 1 to 7, R-2 to R-5, and the G1 rulings on Q-1 to Q-5, P1, P2 and P6 | Reserved by the coordinator; Emil's to rule |
| `DDD-address-14` | P3 and P4: effective tolerance is the intersection, constraints only tighten or add | Projected. Next free after #90's `-12`, `-13` |
| `DDD-address-15` | P5: an empty intersection is a pull | Projected |

Each id is checked again on every branch of both repositories at filing. If #90 does not take
`-12` and `-13`, these ids do not move down: ids are not renumbered.

## What G1 does not settle

- The edition 2 change to the vocabulary: #104's G2.
- The method text for P7: G2, after #90 to #95.
- "Best possible" architecture, authority over others' acts, and the UI ontology: the issue's open items, unchanged.
- How a correction changes an act or a set: #103.
- A product-in-use act map with a data axis (F-1). Recommended as its own issue; not filed by this session.

## Falsifiers, carried and added

- The issue's four, unchanged.
- #104 R-4's: a received constraint that only fits as a boolean dimension.
- Q-1's: an act whose behaviour cannot be read correctly without the sets that apply to it being part of its address. Then the effective tolerance belongs in the address, and ruling 5 needs restating.
- P5's: an empty intersection that its owners settle by a choice inside the scope, with no trace leaving it. Then a conflict is not a pull.
