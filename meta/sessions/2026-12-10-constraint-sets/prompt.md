# Prompt — constraint sets, 2026-12-10

The body of issue [#102](https://github.com/mindovermachine-dev/decision-driven-design/issues/102)
and its one comment, verbatim, as read at arrival (2026-12-10, 15:38 UTC). Per `DDD-dec-20`, this
file is committed before any other file changes, so the session's scope is fixed at arrival. The
session's invocation is quoted in `bootstrap.md`.

---

## The issue body (Hafeok, 2026-12-05)

**Register.** Everything here is `[PROPOSED]` for filing, on Emil's rulings of 2026-12-05 given in the project conversation. Nothing is in the repository yet.

**Credit.** The starting conclusion is Emil's and pjarnhus's: we build the constraint set for a scope in an act map, and then generate the best possible architecture within that scope.

**Read at.** `main` at `bf563f6`, upstream pin `v5.15.2`. Highest ids seen on `main`: `DDD-dec-124`, `DDD-address-12`. Check every branch in both repositories before taking an id.

**Related.** #90 (describing an act fully), #62 (specification feasibility), #81 (the What starts from scope and demand).

## Why

In theory the act model already holds the constraints. In practice "constraint set" is not defined anywhere in the repository. Without a definition we cannot say what is given to architecture generation, who owns it, or when it is complete.

## Rulings to file (Emil, 2026-12-05)

1. **Two sources, not two types.** A *received* constraint crosses the scope's edge. It is tolerance and ground, owned by the What. An *elected* constraint is decided inside the scope. It is a How decision in constraint form, owned by the How.
2. **"Internal" is a constraint on a different map.** "This class cannot have dependencies that are not injected" anchors to the act of writing code, in the SDLC map. Nothing in the product-in-use map reads it.
3. **Elected constraints trace.** Each traces to a received constraint or to a recorded decision. They are outputs of one round of design and inputs to the next.
4. **All entries to a system must be mapped.** Constraints from different act maps land on the same components. An unmapped entry is a missing part of the constraint set.
5. **Acts hold their own tolerance. Constraint sets are separate and applied over acts.** A set can be added to an act map without editing any act.
6. **Performance is part of the act's tolerance.**
7. **A constraint constricts.** If the act's tolerance is 300 ms and a set arrives with 100 ms, the set's value applies.

## Proposed for G1 (not ruled)

| # | Proposal |
|---|---|
| P1 | A constraint is a decision in constraint form, anchored through an applicability predicate over act addresses. |
| P2 | A constraint set is a named group of constraints with one source, one owner and one scope. It attaches by predicate only. |
| P3 | Effective tolerance at an act site is the intersection of the act's declared tolerance and every matching constraint. It is computed, never stored. Both the declared value and the set stay on record. |
| P4 | A constraint can only tighten, or add a dimension the act did not declare. Loosening is a supersession of the act's tolerance by the act's principal. |
| P5 | An empty intersection is a conflict. It is a determinable, so it is a pull. |
| P6 | The entries of a map are the points where a reading lands on the scope's edge. "All entries" closes on the scope declaration. |
| P7 | The gap between declared and effective tolerance is shown per act before a set is adopted. |

## Open

- **"Best possible" architecture.** A constraint set gives the feasible architectures. "Best" needs an ordering. Candidate: the cheapest allocation at the declared assurance with nothing escaped. Unruled.
- **Authority.** Who may apply a set to acts they hold no authority over. This is step 2 material.
- **Where it lands in the method.** Candidate: the constraint set is what moves 1 to 4 hand to allocation and derivation. Unverified.
- **UI design.** Emil wants the same to apply to the design of UI. No ontology yet. Own issue.

## Falsifiers

- An elected constraint that traces to neither a received constraint nor a recorded decision, and is still defensible. Breaks ruling 3: there is a third source.
- A constraint that cannot be written as a predicate over the declared ground axes without adding to an act's description. Breaks ruling 5, or shows a missing axis.
- A set that can only be met by loosening another dimension of the same act, and that cannot be settled as a conflict. Breaks ruling 7: these are trade-offs, not constrictions.
- A component carrying a constraint that no mapped entry and no recorded decision accounts for. Either an entry is missing or the constraint is unowned.

## Correction on record

Claude first proposed telling tolerance from constraint by subject matter (a constraint narrows how an outcome is reached, not which outcome is correct). Emil's rulings 6 and 7 supersede that. The difference is where it is declared and which way it moves.

## Gates

- **G1.** Emil rules P1 to P7, where each is filed, and the ids.
- **G2.** Emil reviews the filed claims, the decision and any change to `method/make-an-act-map.md`.
- Then the merge.

## Out of scope

Changing any act. Generating an architecture. The UI ontology. Upstream canon.

**Successor.** How a correction changes an act or a constraint set is its own issue: #103. Ruling 3 above needs it: the promotion of a correction to a constraint is the recorded decision an elected constraint traces to.


---
_Generated by [Claude Code](https://claude.ai/code)_

---

## Comment 1 (Hafeok, 2026-12-06)

## Rulings of 2026-12-06 (Emil, in the project conversation)

**Register.** R-2 to R-5 are ruled. The "Opened" items are `[OPEN]`. Nothing is in the repository yet. Read at `main` `bf563f6`.

These follow from Emil's first rule for the implementation: nothing is in the model that is not properly specified with properties. That rule is R-1, and it has its own issue: #104.

| # | Ruling |
|---|---|
| R-2 | **A constraint is a dimension, a comparator and a value.** A dimension is a declared element. It carries its quantity kind, its unit, which direction is tighter, and whether it is measured or inspected. Fixed constraint classes per edition were the alternative, and are not taken. |
| R-3 | **A constraint set carries its name, its source and its members.** |
| R-4 | **A boolean dimension is the named weak point.** "Read audit required: true" passes rule 1 in form and is still prose, because the name carries the meaning. Each one found counts against R-2. |
| R-5 | **"Who has seen what data, at what time" is not a constraint.** It is acts and a log, held as What elements. See #94. |

## How this sits with the issue's proposals

- **P1 stands beside R-2, and neither replaces the other.** The applicability predicate says where a constraint applies. Dimension, comparator and value say what it demands. `UNVERIFIED — Emil review`.
- **P3 and P7 become computable.** With a tighter direction on the dimension, the intersection is one generic rule, not one rule per kind of constraint.
- **P4's "add a dimension the act did not declare"** now has a meaning: the act carries no value on that dimension.
- **A new set over known dimensions needs no new generator.** A generator has an emitter per dimension, and a dimension with none is where it reports that it cannot generate.

## Opened by these rulings

1. **`what.md` §3.6's two kinds.** Measured or inspected is now a property of the dimension. `sdlc:RuntimeBound` and `sdlc:ArchitecturalConstraint` look redundant. Removing them is a supersession of §3.6, not an edit.
2. **The act's own tolerance.** Ruling 5 of this issue says acts hold their own tolerance. The intersection only works if that tolerance is stated on the same dimensions. Today a command carries none.
3. **Where dimensions live.** Inside one product, or in a shared package that many products apply. Reuse across products needs the second.

## Falsifier added

A received constraint that only fits as a boolean dimension. Each one is a hole in R-2.

## Order

#104 gates this issue's edition work. product-cli changes nothing until edition 2 is tagged; its definition follows the edition.

---
_Posted from the project conversation by Claude, on Emil's instruction._


---
_Generated by [Claude Code](https://claude.ai/code)_
