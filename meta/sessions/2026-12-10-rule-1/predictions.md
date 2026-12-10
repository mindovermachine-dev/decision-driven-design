# Predictions

Each prediction is written and committed before its operation runs. The result is recorded
against it afterwards, and a miss is kept as a miss.

**Disclosure.** Before this file was written, the session read the counts the issue's audit rests
on: the 24 properties ranged `xsd:string`, `sdlc:value` without a range, the classes without a
targeting shape, and the number of `sh:closed`, `sh:datatype` and `sh:pattern` in
`what/shapes.ttl`. Those are recorded as findings in `findings.md` (F-1 to F-4), not as
predictions, because they were not predicted.

## Operation 1 — the scramble test as a probe, before G1

R-8 makes the scramble test the audit's instrument. This operation runs it once over the three
pinned examples, so that G1 is ruled with a first reading of it. It changes no file outside this
session's directory. "For people" is the audit's set as proposed in comment 1, which is not ruled:
`rdfs:label`, `rdfs:comment`, `sdlc:purpose`, `sdlc:definition`, `sdlc:ubiquitousTerm`,
`sdlc:rationale`, `sdlc:waivedBecause` and `sdlc:specifiedByReference`. Each literal object of
these is replaced by `"x"`, and `what/check.py`'s validation regime runs on the result.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | On every example, the set of violations and warnings (by severity, source shape and focus node) is the same before and after the scramble | Held. Same results on all three examples: five warnings on each pinned graph, none on the third (F-5) |
| P-1.2 | At least one shape reads one of the eight properties for presence only (`sh:minCount`), which R-7 allows. None reads its content: no `sh:pattern`, `sh:in`, `sh:hasValue` or SPARQL filter on its value | Held. Eleven property shapes name a for-people property, every one with `sh:minCount` only. No SPARQL constraint names one (F-5) |
| P-1.3 | Every `sdlc:value` in the three examples is an `xsd:integer` | **Missed.** Integers and plain strings (`"c-1"`, `"DKK"`). A value's type is its bound field's type (F-7) |
| P-1.4 | The graph hash changes under the scramble. This is arithmetic, not evidence for or against rule 1: the hash covers every literal by construction | Not run. It is arithmetic: the hash covers every literal by construction (§2.3), so running it would test the hash law, not rule 1 |

## Operation 2 — the G1 proposals

Written before `proposals.md`. Nothing outside this session's directory and the sessions index
changes in this operation. No decision file is written: where rule 1 is filed is P5, Emil's to
rule at G1.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | `DDD-dec-126` is free on every branch of both repositories when the proposals are written: no file and no mention | **Half held.** No file holds `DDD-dec-126` on any branch or tag of either repository. Three parallel sessions of today mention it as free, in their bootstraps; none reserves it (`proposals.md`, Ids). The prediction's "no mention" limb missed |
| P-2.2 | At least one proposal meets an existing rule already in force that says part of what a ruling says, so that the ruling applies it rather than adds it | Held, and not blind: §7.2 had been read before this was written. R-6 applies §7.2's rule for requirements added after a pinned example (F-9) |
| P-2.3 | `python3 scripts/ci.py` passes after the proposals are committed | Held. `all gates passed`, run on the tree committed with the proposals |

## Operation 3 — file DDD-dec-131 and write `what.md` §7.3 (on the G1 rulings)

Written after the G1 rulings were recorded and before any file outside the session directory
changes.

| # | Prediction | Result |
|---|---|---|
| P-3.1 | `DDD-dec-131` is free by file on every branch of both repositories at filing; the only mention is this session's own `proposals.md` | Held. No file on any branch of either repository; the only mention is this session's `proposals.md` |
| P-3.2 | `DDD-dec-131` passes `validate-claims.py --decisions` on the first run, every `basedOn` id resolving | Held. `valid: 105 decisions, ids unique, format rules satisfied` on the first run |
| P-3.3 | `what.md` changes by additions only: §7.3 and one line in §1.3's list of rulings, if §1.3 lists decisions. No ontology or shape file changes in this operation, so the What gate's results are unchanged | Held, with three changed lines that are extensions, not rewordings: the `ddd:doc` basis list and the §1.3 row of "Where this comes from" each gain `DDD-dec-131`. §1.3's list gains one line, §7.3 and its source row are added. No ontology or shape file changed |
| P-3.4 | `python3 scripts/ci.py` passes | Held. `all gates passed` |

## Operation 4 — the edition 2 change, in `what/edition-2/` (for G2)

Written after L-1 (the folder) and before any file under `what/edition-2/` exists. Edition 1's
files, the examples, the vectors and the How examples are not touched.

| # | Prediction | Result |
|---|---|---|
| P-4.1 | Edition 1's `ontology.ttl`, `shapes.ttl`, examples and vectors are byte for byte unchanged, so the `what` and `how` gates pass unchanged | Held. `git status` after the build shows `scripts/ci.py` modified and only new files besides; no file of edition 1, the examples, the vectors or the How examples changed. The `what` and `how` gates pass |
| P-4.2 | Under edition 2, each of the three examples has no violation. Rule 1 enters as warnings only (R-6) | Held. No violation on any of the four graphs |
| P-4.3 | Under edition 2, every example warns at least on its enumerations held as strings (`systemKind`, `role`, `dimension`, `operator`, `targetKind`), and `acme-shop-5.ttl` also on `intent` and `emphasis` | Held, and more than predicted. All three examples warn on the five string enumerations and also on `intent` and `emphasis`, which the pinned graphs carry too, not only `acme-shop-5.ttl`. All three also warn on the state annotation's meaning (P2 row 4) and on two invariants with no rejecting scenario (P2 row 2) |
| P-4.4 | The closed shapes, with the admitted lists built from the ontology's domains, the edition 1 shapes' paths and the examples, raise no closure warning on any example. A closure warning would mean a property used on a kind that neither the ontology nor a shape gives that kind | Held, but by construction, so it is no evidence. The admitted lists include every property the examples use (`admitted.md`). 16 kind and property pairs are admitted from the examples alone, and those are the finding (F-13) |
| P-4.5 | A conversion of `acme-shop-5.ttl` into edition 2's forms (a fixture, not a What-version) raises no warning at all except the invariant and quality-demand rows P2 leaves open, so the edition is satisfiable by a graph every reviewer would call correct (falsifier 3) | Held on the second run. On the first, closure caught `sdlc:references` on the state annotation: P2 row 4 adds a property the admitted list did not yet know. The builder then counted the rule-1 shapes' own paths. The fixture has two warnings, both invariants with no rejecting scenario (F-14). They are a finding about the example, not a row P2 leaves open, which the prediction said wrongly |
| P-4.6 | The scramble test passes under edition 2 on all four graphs | Held, on all four graphs, with `sdlc:statement` and `sdlc:meaning` added to the scrambled set |
| P-4.7 | `python3 scripts/ci.py` passes with the new gate | Held. `all gates passed`, with the new `what-e2` gate |

## Operation 5 — P2 row 1: quality demands typed by dimension, comparator and value

Written on 2026-12-10 after #102's G1 (`DDD-dec-132`, on PR #124 at `a343df5`) and before any
file changes. It writes the dimension vocabulary of #102's `proposals.md` ("The dimension, as
#104's edition 2 needs it") into `what/edition-2/`, as warnings. The link from a demand to its
dimension cannot be `sdlc:dimension`, which edition 2 gives a context of use (`DDD-dec-132`,
notes), so it is named `sdlc:onDimension`, for G2.

| # | Prediction | Result |
|---|---|---|
| P-5.1 | Each of the three examples gains warnings on its residency constraint (no dimension, comparator or value), and nothing else changes in their results. R-6's "the first to warn" then holds | Held. Each example gains exactly three warnings, all on the residency constraint (no dimension, no comparator, no value), and nothing else changes |
| P-5.2 | The fixture, with the residency constraint typed (data-store jurisdiction, within, "EU"), gains no warning. Rule 1 still leaves "personal data" in the statement's text: which stores the demand applies to is an applicability predicate, and the What has none (#102, F-1) | Held. The fixture's two warnings are unchanged, and none is added. "Personal data" stays in the statement (F-22) |
| P-5.3 | `sdlc:Constraint` and `sdlc:ConstraintSet` cannot be written in the What's vocabulary without an encoding of applicability predicates over act addresses, which no file in the repository has. They are proposed for G2, not written | Held. No file has an encoding of an applicability predicate over act addresses. `sdlc:Constraint` and `sdlc:ConstraintSet` are not written (F-23) |
| P-5.4 | `python3 scripts/ci.py` passes, the planted defects grow by at least three (a demand without a dimension, a comparator against the dimension's direction, a kind that disagrees with the dimension's check), and each is caught as a warning | Held. Fourteen plants, four of them new, each caught as a warning. `ci.py`: `all gates passed` |
