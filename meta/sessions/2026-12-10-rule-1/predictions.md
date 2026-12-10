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
| P-1.1 | On every example, the set of violations and warnings (by severity, source shape and focus node) is the same before and after the scramble || |
| P-1.2 | At least one shape reads one of the eight properties for presence only (`sh:minCount`), which R-7 allows. None reads its content: no `sh:pattern`, `sh:in`, `sh:hasValue` or SPARQL filter on its value || |
| P-1.3 | Every `sdlc:value` in the three examples is an `xsd:integer` || |
| P-1.4 | The graph hash changes under the scramble. This is arithmetic, not evidence for or against rule 1: the hash covers every literal by construction || |

## Operation 2 — the G1 proposals

Written before `proposals.md`. Nothing outside this session's directory and the sessions index
changes in this operation. No decision file is written: where rule 1 is filed is P5, Emil's to
rule at G1.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | `DDD-dec-126` is free on every branch of both repositories when the proposals are written: no file and no mention || |
| P-2.2 | At least one proposal meets an existing rule already in force that says part of what a ruling says, so that the ruling applies it rather than adds it || |
| P-2.3 | `python3 scripts/ci.py` passes after the proposals are committed || |
