# Predictions — constraint sets, 2026-12-10

Written before the operations they predict, and committed before them. The outcome column is
filled in after each operation, in a later commit, and the prediction is never reworded.

The operations are probes of the issue's falsifiers against what the repository declares at
`a59c4db`. They change no file outside this folder.

| # | Operation | Prediction | Outcome |
|---|---|---|---|
| O-1 | Write `acme-shop-5.ttl`'s residency constraint as R-2 (dimension, comparator, value) with a P1 predicate over the declared ground axes of the product-in-use map | The R-2 part writes cleanly: dimension *jurisdiction of a data store*, a set of allowed values, comparator *within*, value {EU}. The predicate does not: no product-in-use act map with declared ground axes exists in the repository, and no axis says "writes personal data". Falsifier 2 fires in its second reading: a missing axis, not a break of ruling 5 || Held. The R-2 part writes as predicted. The repository has two act maps, the PDLC's (`applications/pdlc/graph/acts.ttl`) and the SDLC's (`applications/sdlc/acts/acts.ttl`), and no product-in-use map for Acme Shop or any product. No declared axis says what data an act writes. Falsifier 2 fires as a missing axis (F-1) |
| O-2 | Write ruling 2's elected constraint ("this class cannot have dependencies that are not injected") as a predicate over the SDLC act map's declared axes (`lc:surfaceRead`, `lc:changeLocus`, `lc:authorityRead`) | It cannot pick out o5 (change the code) alone. o5 shares its position with at least one other act, so the predicate matches every act at that position. Per `DDD-address-04` that is coverage, not a break, but nothing in the declared axes says "the act writes code" || Held, wider than predicted. o4 (commit the charter), o5 (change the code) and o7 (the fast checks) all sit at (`SessionBranch`, `DeclaredLocus`, `NoAuthority`). A predicate over the declared axes matches all three (F-2) |
| O-3 | Look for a declared response time anywhere in the What, the examples or the act data, to run ruling 7's 300 ms against 100 ms | None is declared. Today P4's second limb (a constraint adds a dimension the act did not declare) is the only one the repository can exercise; the "tighten" limb has no declared value to tighten || Held. No duration, millisecond value or `sdlc:RuntimeBound` instance is in the What, its examples, or either act map. `acme-shop-5.ttl` holds one quality demand, the residency constraint (F-3) |
| O-4 | Check, against #90's proposals on PR #112, whether tolerance is proposed as part of the act address | It is: #90's Q-2 recommends the address answer five questions, tolerance among them. If the address carried the effective value, applying a set would move acts, against ruling 5. This is the weakest point || Held. #90's proposals (PR #112, Q-2) put tolerance among the five questions the address answers, and its table reads tolerance as "where is the acceptable deviation stated?": a location, not a value (F-4) |
| O-5 | Check every branch of both repositories for `DDD-dec-132` and for the next free `DDD-address-*` id | `DDD-dec-132` is held by no file. `DDD-address-12` and `-13` are named by #90's proposals, so the next free claim id is `DDD-address-14` || Held. No file on any branch or tag of either repository holds `DDD-dec-132`. `DDD-address-12` and `-13` are named only on #90's branch; upstream names neither. Next free: `DDD-address-14` |

## Filing (after G1)

Written 2026-12-10 after the G1 ruling was recorded in `rulings.md`, before any file under `core/`
changes.

| # | Prediction | Outcome |
|---|---|---|
| O-6 | `DDD-dec-132`, `DDD-address-14` and `DDD-address-15` are still free on every branch and tag of both repositories at filing || Held. Free on every branch and tag of both repositories. #91's session (`claude/project-thread-1urlal`) had seen `-14` and `-15` named here and took `-16` |
| O-7 | All three validate first time. The claims validator's warning count rises by at most one, a rule-1 limb candidate on `DDD-address-14`, whose statement joins the intersection and the tighten-only rule || Held in part. All three claims and the decision's form validated first time, and the warning count stayed at 7 (41 claims to 43). The decision failed the basis gate once: `DDD-dec-128` is on #90's branch, not this one. It was taken out of `basedOn` and named in the notes |
| O-8 | `python3 scripts/ci.py` passes after filing, with nothing changed outside `core/` and this folder || Held. `python3 scripts/ci.py`: all gates passed |
