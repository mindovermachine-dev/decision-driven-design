# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss. These were written after reading the issue, #93's record and proposals at `46ff5c9`, `DDD-dec-52`, `DDD-address-02` and `-12`, upstream `DDD-ground-06`, `DDD-delivery-01` and `DDD-ground-02` at `v5.15.2`, `what.md` §3.2 to §3.4 and §3.7, `how.md` §4 and §6, and Q31 of the holding note, and before writing the record, the proposals or the probe.

## Operation 1 — the session record (deliverable 1)

Written from the issue body and the files named above. Nothing outside `meta/sessions/2026-12-10-audit-log-and-event-source/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue's six rulings are Claude's drafting of Emil's rulings of 2026-11-22; only the stated line carries a quotation of his words. As for #93, the record is put to him at G1 || Held. The six rulings carry no quotation; only the stated line does. The footer says Claude drafted it. Put as Q-1 |
| P-1.2 | Ruling 1 ("the audit log does not need to state the ground read") reads against `DDD-dec-52` ("the ground reading … recorded"). The two meet only if a pointer counts as recording the reading. That is the issue's weakest point || Held. F-2, and the weakest point in `proposals.md`. Q-3 |
| P-1.3 | No file on any branch of this repository uses "audit log" before this session || Held. Only #93's prompt and proposals name it, citing this issue (F-1) |

## Operation 2 — the proposals (deliverable 2) and one probe

The probe reads the What's edition-1 vocabulary (`applications/sdlc/what/ontology.ttl`) and the acme example (`applications/sdlc/what/examples/acme-shop.ttl`), and changes neither.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | The What's vocabulary has no edge from an Event to a subject kind. The subject is an input to the Decider (`what.md` §3.3) and an edge of the Trigger, so ruling 6 cannot be stated on a What graph as it stands || Held. `sdlc:changes` is the only property on an Event; the four properties to a subject kind sit on Trigger, scenario, UI step and scope rule (F-4) |
| P-2.2 | The acme What has no "cancel". Its nearest act is "ask for the refund" on the UI step "Order detail", which also shows the View "Order summary". So the issue's example, view then cancel, is carried as view then refund, inside one UI step || Held. Commands are Place order and Refund order. "Order detail" shows "Order summary" and offers "Refund order" (F-5, K-5) |
| P-2.3 | "Order summary" is scoped by scope rules over the subject's claims. Calculating what was shown then needs the subject's claims at the time. The event source does not hold them, so the audit entry must, as an inward crossing || Held. "customers see their own orders" reads the Customer's `customer_id` (F-6) |
| P-2.4 | The What already names everything an audit entry points to: the UI step, its interactions, the View each display interaction surfaces, the command each action interaction offers, and the subject kind. No new What kind is needed for the entry's shape || Held, for the shape of the entry. What the What does not name is the deployment in force and the position read (P-b) |
| P-2.5 | `DDD-dec-137`, `DDD-address-23` and `-24` are still free on every branch of both repositories when the proposals are written || Held. Re-checked before the push: no mention of any of the three on any branch of either repository |

## Operation 3 — filing and the How (G2)

Written after Emil's G1 ruling and before any file under `core/` or `applications/` changes.

| # | Prediction | Result |
|---|---|---|
| P-3.1 | `DDD-dec-137` and `DDD-address-23` are still free on every branch of both repositories at filing || Held. At filing, the only mention of either on another branch is #95's bootstrap, saying `DDD-dec-137` is not its |
| P-3.2 | `how.md`'s changes are additions only: 0 lines deleted, apart from the `basis:` line of its header, which gains `DDD-dec-137` || Held. `git diff --numstat` on `how.md`: 128 added, 1 deleted, the deleted line being the header's `basis:` |
| P-3.3 | `python3 scripts/ci.py` passes with the claim and the decision filed, and `validate-claims.py`'s warning count does not grow, since the claim carries a falsifier || Held after one change. The first wording of `DDD-address-23` joined two limbs and raised the warning count from 7 to 8; the statement was rewritten as one proposition, with its second limb moved to the region, before commit. Then 47 claims, 7 warnings; `ci.py` all gates passed. The miss on the first draft is kept here |
| P-3.4 | Nothing under `applications/sdlc/what/` or `applications/sdlc/how-examples/` changes, so the What-edition hashes the How examples pin are untouched || Held. No file under `applications/sdlc/what/` or `how-examples/` changed |
