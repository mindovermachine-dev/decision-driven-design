# Rulings

Emil's rulings that this session rests on. Rulings 1 to 7 and R-2 to R-5 are copied from the
issue (`prompt.md`), where they were posted on Emil's instruction; nothing in that part is new.
The G1 ruling was given in the planning project and is recorded here when given.

## 2026-12-05 (issue body)

1. **Two sources, not two types.** A *received* constraint crosses the scope's edge. It is tolerance and ground, owned by the What. An *elected* constraint is decided inside the scope. It is a How decision in constraint form, owned by the How.
2. **"Internal" is a constraint on a different map.** "This class cannot have dependencies that are not injected" anchors to the act of writing code, in the SDLC map. Nothing in the product-in-use map reads it.
3. **Elected constraints trace.** Each traces to a received constraint or to a recorded decision. They are outputs of one round of design and inputs to the next.
4. **All entries to a system must be mapped.** Constraints from different act maps land on the same components. An unmapped entry is a missing part of the constraint set.
5. **Acts hold their own tolerance. Constraint sets are separate and applied over acts.** A set can be added to an act map without editing any act.
6. **Performance is part of the act's tolerance.**
7. **A constraint constricts.** If the act's tolerance is 300 ms and a set arrives with 100 ms, the set's value applies.

## 2026-12-06 (issue comment 1)

| # | Ruling |
|---|---|
| R-2 | **A constraint is a dimension, a comparator and a value.** A dimension is a declared element. It carries its quantity kind, its unit, which direction is tighter, and whether it is measured or inspected. Fixed constraint classes per edition were the alternative, and are not taken. |
| R-3 | **A constraint set carries its name, its source and its members.** |
| R-4 | **A boolean dimension is the named weak point.** "Read audit required: true" passes rule 1 in form and is still prose, because the name carries the meaning. Each one found counts against R-2. |
| R-5 | **"Who has seen what data, at what time" is not a constraint.** It is acts and a log, held as What elements. See #94. |

## G1 (2026-12-10, 18:20 UTC)

Emil, in the planning project, on the decision card "Rule #102's G1: accept the recommendations
in proposals.md as written?":

> Accept all recommendations

Read as: every recommendation in `proposals.md` (at `574d2f8`) is ruled as written. That is Q-1
to Q-5, P1 to P7, the filing table, and the ids. The rows marked `UNVERIFIED — Emil review` there
are confirmed by this ruling.

| # | Ruled |
|---|---|
| Q-1 | A matching constraint is not part of the act, its address or its description. The address and description carry the act's own tolerance declaration (#90's R-10, read narrowly); a set's contribution is found by predicate at the act-site and never written on the act. Applying or removing a set moves no act |
| Q-2 | Where an act declares no value on a dimension, a matching constraint adds the dimension; the readout shows it as added, not tightened |
| Q-3 | `sdlc:RuntimeBound` and `sdlc:ArchitecturalConstraint` stay in edition 2, with a warning that a demand's kind agrees with its dimension's measured-or-inspected. Removing them is a later supersession of §3.6, by its own decision |
| Q-4 | In edition 2 the two proving dimensions (response time, data-store jurisdiction) are framework vocabulary in the `sdlc` namespace. Whether adopters may register dimensions is recorded beside the AIO question, not decided |
| Q-5 | A dimension's quantity kind and unit are QUDT IRIs. A set-valued dimension has neither |
| P1 | A constraint is a decision in constraint form: an applicability predicate (where) with a dimension, a comparator and a value (what). Received constraints held by the What are quality demands; elected ones are How decisions in constraint form. A constraint lands on components through the occurrences that pull them |
| P2 | A constraint set carries name, source and members (R-3), and also an owner (the source's principal) and a scope (the map's declared scope). It attaches by predicate only |
| P3 | Effective tolerance at an act-site is the intersection of the act's declared tolerance and every matching constraint, per dimension by R-10's meaning of tighter; computed, never stored; the declarations and sets it was computed over are recorded. Filed as a projected claim |
| P4 | A constraint only tightens or adds a dimension; loosening is a supersession of the act's tolerance by the act's principal. In the same claim as P3 |
| P5 | An empty intersection is a conflict, and a pull (`DDD-address-09`). Filed as its own projected claim |
| P6 | A map's entries are where a reading lands on the scope's edge; "all entries" closes on the scope declaration. Part of the decision |
| P7 | The gap between declared and effective tolerance is shown per act before a set is adopted, as a readout beside the durations readout, with the choices that become decisions where a tolerance tightens (F-6). The method text and the step card go to G2, written after #90 to #95 amend the same file, or as one appended section |
| Ids | `DDD-dec-132` (rulings, Q-1 to Q-5, P1, P2, P6, P7's placement); `DDD-address-14` (P3, P4); `DDD-address-15` (P5) |
