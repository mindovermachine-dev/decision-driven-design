# Predictions — scope, demand and acts in the What, 2026-12-10

Written before each operation is run. Results are recorded against each prediction afterwards,
and a prediction is never edited once its operation has run.

## P-1 — the 38 kinds against `ontology.ttl` at `4439825`

The issue's survey was read at `84aa466`. Since then `what.md` was rewritten for readers
(`c029b39`, `9009500`, section numbers kept) and the product definition went to Draft 5; the
ontology, the shapes and the examples did not change.

Prediction: `ontology.ttl` declares 39 `owl:Class` terms: `sdlc:WhatElement` and 38 kinds. Every
kind in the issue's role table is one of them, each appears in exactly one row, and every kind's
`dct:source` names a section of `what.md` that still exists, or `schema/` or `move`. Weakest
point: the issue's table puts "Field" in a row of its own as "wherever it sits", which is a role
read from the owner, so the exit "every kind has one role, or the record says why it has two"
needs a reason for Field, Flow and Journey at least.

**Result:** held. 39 classes, 38 kinds, each in one row of the issue's table, every source a live
section, `schema/` or `move`. Six kinds need a reason for two roles (Field, Trigger, SubjectKind,
UIStep, Flow, Journey), three more than predicted. Two rows of the issue's table are corrected
(UIStep, NamedAlgorithm). `survey.md` §1 and §2.

## P-2 — `check.py` on `acme-shop-5.ttl`

`python3 applications/sdlc/what/check.py` passes, with `acme-shop-5.ttl` conforming and no
warnings. Already run at arrival (`bootstrap.md`), so this is a confirmation, not a prediction.

**Result:** held. 87 ok or notes, 0 failures or skips.

## P-3 — findings 7 to 12 re-run as queries

Each finding is turned into a SPARQL query over `acme-shop-5.ttl` merged with `ontology.ttl`, and
run. Prediction, per finding:

| Finding | Query | Predicted result |
|---|---|---|
| 7 | user triggers whose command no UI step's interaction offers | "customer places an order" |
| 7a | Views a subject could read before "Place order" | none: the one View projects events of an order that exists |
| 7a | fields on "Order placed" that name where the customer came from | none |
| 8 | subject kinds with a scope rule and no trigger, UI step or scenario | Staff |
| 9 | systems with no trigger within them | `shop-api` |
| 10 | Deciders that handle more than one command | "Order", with 2 |
| 11 | owners of fields, by kind | 1 entity, 2 commands, 2 events, 1 View, 1 subject kind; 11 fields |
| 12 | flows, by label, and commands no flow's UI step reaches | one flow, "refund"; "Place order" |

Weakest point: finding 7a is a reading ("what a customer reads before deciding to buy"), and a
query can show only that no View is offered at a step before "Place order", not that none is
needed.

**Result:** held on every row. One query added after the predictions, and so not predicted: the
rejections reachable through a step, which found finding 13 (`survey.md` §3).

## P-4 — the full gate before G1

`python3 scripts/ci.py` passes on the branch with deliverables 1 to 3. The session changes only
files under `meta/sessions/`, which no gate reads except the session index.
Weakest point: the releases gate needs the tags fetched; a shallow clone fails it for reasons
that are not the session's.

**Result:** held, after `git fetch --force --tags origin`: all gates passed.

## G2 — predictions and a miss

**A miss, recorded first.** The edition-2 check was first run with the pull shapes before this
section was written. Its result on the four existing graphs matched what `proposals.md` P-4
("Breaks") had said before it: acme-shop-5 gains warnings for findings 2, 7, 8 and 9. That was
written before the run, but as a consequence, not as a prediction, so it does not count.

## P-5 — acme-shop-6 and the plants (written before acme-shop-6 was first validated)

acme-shop-6.ttl validates under edition 2 with no violation and no warning. Each of the twelve
planted defects is caught by its own message and raises no violation. Weakest point: a plant that
breaks an edition-1 form (a field with no wire name, an interaction with no target) raises a
violation before it reaches the pull check.

**Result:** acme-shop-6 held at the first run: 0 violations, 0 warnings. Three of the twelve plants
failed on their first run exactly by the weakest point (new violations: a field with no wire name,
an interaction with no command, which the plants created). Each plant was rewritten to break only
the pull's relation; all twelve then caught as warnings with no violation.

## P-6 — expected warnings

`--write-expected` adds exactly nine pull warnings to each of the four existing graphs, the same
nine on each, and removes none. **Result:** held (9 added, 0 removed, 0 not of the pull, on each).

## P-7 — the full gate

`python3 scripts/ci.py` passes, including `what-e2`. Weakest point: the issue-refs and Basis
gates run only in CI. **Result:** held locally: all gates passed. CI is recorded in the pull request.
