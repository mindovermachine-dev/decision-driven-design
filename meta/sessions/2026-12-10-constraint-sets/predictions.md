# Predictions — constraint sets, 2026-12-10

Written before the operations they predict, and committed before them. The outcome column is
filled in after each operation, in a later commit, and the prediction is never reworded.

The operations are probes of the issue's falsifiers against what the repository declares at
`a59c4db`. They change no file outside this folder.

| # | Operation | Prediction | Outcome |
|---|---|---|---|
| O-1 | Write `acme-shop-5.ttl`'s residency constraint as R-2 (dimension, comparator, value) with a P1 predicate over the declared ground axes of the product-in-use map | The R-2 part writes cleanly: dimension *jurisdiction of a data store*, a set of allowed values, comparator *within*, value {EU}. The predicate does not: no product-in-use act map with declared ground axes exists in the repository, and no axis says "writes personal data". Falsifier 2 fires in its second reading: a missing axis, not a break of ruling 5 | |
| O-2 | Write ruling 2's elected constraint ("this class cannot have dependencies that are not injected") as a predicate over the SDLC act map's declared axes (`lc:surfaceRead`, `lc:changeLocus`, `lc:authorityRead`) | It cannot pick out o5 (change the code) alone. o5 shares its position with at least one other act, so the predicate matches every act at that position. Per `DDD-address-04` that is coverage, not a break, but nothing in the declared axes says "the act writes code" | |
| O-3 | Look for a declared response time anywhere in the What, the examples or the act data, to run ruling 7's 300 ms against 100 ms | None is declared. Today P4's second limb (a constraint adds a dimension the act did not declare) is the only one the repository can exercise; the "tighten" limb has no declared value to tighten | |
| O-4 | Check, against #90's proposals on PR #112, whether tolerance is proposed as part of the act address | It is: #90's Q-2 recommends the address answer five questions, tolerance among them. If the address carried the effective value, applying a set would move acts, against ruling 5. This is the weakest point | |
| O-5 | Check every branch of both repositories for `DDD-dec-132` and for the next free `DDD-address-*` id | `DDD-dec-132` is held by no file. `DDD-address-12` and `-13` are named by #90's proposals, so the next free claim id is `DDD-address-14` | |
