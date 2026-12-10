# `applications/` — the survey's rows, closed or left

Deliverable 2's exit. The rows are those of `meta/sessions/2026-11-20-method-as-act-map/survey.md` for `applications/` (lines 80 to 93 of that file), read at `1ecf914`. Line numbers here are at `bf563f6`. Changed in `3b12e7b`.

| Survey row | Where | Now names | State |
|---|---|---|---|
| `applications/README.md:27, 54` | "ready to try, not ready to use" | No step is named. Nothing to change | Closed |
| `pdlc.md:46-50` (§0) | The owners mapped onto method step 7 | Accountability, field B-6 of the act description | Closed |
| `pdlc.md:275` (§5) | "method step 10" | The observed state, field B-9 | Closed |
| `pdlc.md:345-346` (§6) | "Mapped to method step 7" | "Mapped to accountability". The mapping is still said to be decided, and to have been ruled onto step 7, whose line is now field B-6 | Closed |
| `pdlc.md:571` (§11) | "the form of method step 1" | "what the method makes, in its four moves" | Closed |
| `pdlc.md:682-683` (Not settled yet) | Steps 7 and 10 | Fields B-6 and B-9 | Closed |
| `pdlc.md:701, 708, 709` (sources) | Steps 7 and 10; "the step 7 mapping" | Fields B-6 and B-9, each "(method step N until `DDD-dec-124`)". "The step 7 mapping" is kept: it is the name of Round 28's R28, and the row now adds that it is read onto field B-6 | Closed |
| `ontology.ttl:11, 34` | Step 1 | The act map of the live card; `lc:Act`'s `dct:source` names the live card's field A-4 | Closed |
| `ontology.ttl:288, 294, 329` | Step 1b, parts 5 and 6 | Moves 3 and 4; the pull statement's Kind field on the kind axis of move 1 | Closed |
| `shapes.ttl:251, 338` | Step 1b, part 5, in a comment and the one `sh:message` | Moves 3 and 4 | Closed |
| `demand-flow.ttl:7-8` | The worked example of step 1b | A worked example of moves 3 and 4, first written for the not-live step 1b card | Closed |
| `check.py:19, 122, 257` | Step 1b | Moves 3 and 4 | Closed |
| `sdlc.md:88` (§2) | The axes declared by method step 1 | Declared by the first move, scope the act map | Closed |
| `what.md:53` (§1.1) | "Step 1 of the method reads its addresses off the What" | Unchanged | **Left.** It is the What, which changes only by a decision anchored to a What element, signed by a human principal. Put to Emil as Q-1 |

## Not in the survey

| Where | What | State |
|---|---|---|
| `pdlc.md:179` (§2.1, the seam table, row 9) | "the What owner's evidence for superseding the What (method step 10)". Present at `1ecf914` too: the survey missed it | Row 9 is ruled text (Round 16), and the table's other rows are ruled as they stand by `DDD-dec-120`. So the row is not reworded. A note below the table reads its "method step 10" as field B-9. **Closed by note** |

## What did not change

No act, dependency, kind, address or occupant in the graph data. The changed triples are `lc:Act`'s `dct:source`, the `rdfs:comment` of `lc:SourceOfPull` and of `lc:Trace`, and one `sh:message`. `applications/pdlc/graph/check.py` passes, and its output is byte for byte the same before and after: the changed message is printed only when its shape is violated. `check.py` is not run by `scripts/ci.py`; it was run by hand.
