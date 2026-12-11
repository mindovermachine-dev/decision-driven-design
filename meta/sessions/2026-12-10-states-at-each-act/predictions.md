# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, the live card at `1c0d31a`, and canon at `v5.15.2`. Nothing outside `meta/sessions/2026-12-10-states-at-each-act/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | As in #90, the issue holds Emil's rulings as Claude's drafting, not his verbatim words, except where it quotes him. The record carries them as the issue states them, and asks Emil to confirm the wording at G1 | Held. Put to Emil as Q-1 |
| P-1.2 | Ruling 3 uses "expected" in a sense that differs from `DDD-address-11`'s. There, expected is the tolerance held by each holder who bears the outcome. Ruling 3 reads it as what a check before production shows, on input we chose. The two must be reconciled before anything is filed, or the four states gain a fifth, which is `DDD-address-11`'s own falsifier | Held (F-1). Put as Q-2. Not foreseen: Emil's unruled statement "dev and test environments are where we can observe and see expected" reads against R-3 on its face |
| P-1.3 | Ruling 3 ("we can only ever observe the system in production") meets the first reading of `DDD-address-12` and the live card (#90): at "write code" (o5), the code as it stands is read before production. Ruling 3 holds of the running system, not of an artifact. The record must say which thing each state is about | Held (F-2). Put as Q-3 |
| P-1.4 | The SDLC data already holds the environments of ruling 2 as positions on a declared axis: surface read (issue thread, session branch, candidate, trunk, production; `applications/sdlc/sdlc.md` §2) | Held (F-3). Not foreseen: the landing already enforces "accept the very thing that will land" (F-4), and the pull statement's Observed field already carries R-2's "to whom" (F-5) |

## Operation 2 — the proposals (deliverable 2)

Written after operation 1. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | Claude's unruled line "the line between expected and observed is who chooses the input" fails on Claude's own fifth proposal: a replay before production is input we did not choose, and ruling 3 still calls it expected. The weakest point of proposal c is there | Held. P-c's weakest point. Not foreseen: it fails the other way too, on a batch job with fixed input in production |
| P-2.2 | Every proposal can be stated as a new column or section on the live card, or a claim, without rewording any line `DDD-dec-124` or `DDD-dec-128` filed, and without touching #92's sections (the trace's exit checks and "When to stop") | Held. P-a and P-d add columns and a question to move 2's readings check; P-b adds a line to move 1; nothing touches the trace's exit checks or "When to stop" |
| P-2.3 | The definition of an environment (proposal b) reduces to a position on a declared ground axis, so it needs no new kind of thing on the map. Its weakest point is that it then adds only a name | Held. P-b's weakest point |
| P-2.4 | `DDD-dec-133` and `DDD-address-14` are still free on every branch of both repositories when the proposals are written | **Missed.** No file holds `DDD-dec-132`+ or `DDD-address-14`+ on any branch of either repository, but #102's session (PR #124, branch `claude/project-thread-qhdqzr`) proposes `DDD-address-14` and `-15` in its own G1 proposals. The check read files under `core/` only, not session text. Caught by Claude from the project's notes after the first push; this session's claims are renumbered, finally to `DDD-address-17` and `-18` (correction K-3 in `rulings.md`) |
## Operation 3 — filing and the card (deliverable 3)

Written 2026-12-11 after the G1 ruling was recorded, before any file under `core/` or `method/` changes.

| # | Prediction | Result |
|---|---|---|
| P-3.1 | `DDD-dec-133`, `DDD-address-17` and `-18` validate first time, and the validator's warnings stay at 7, since both claims carry a falsifier and each states one proposition | **Missed, then fixed.** `DDD-address-18`'s first statement joined two limbs, and the validator warned (8). Its second limb moved to the region; 45 claims, 7 warnings, as before (43, 7) |
| P-3.2 | The change under `method/` is additions only: `git diff --numstat` shows 0 deleted lines | Held. `git diff --numstat method/`: 132 added, 0 deleted |
| P-3.3 | `DDD-address-11` changes only by appended notes: its statement, falsifier and credits are byte-identical | Held. 8 lines appended at the end of its notes, nothing else |
| P-3.4 | Carried through "write code" (o5), the State column finds no reading of o5 that observes the running system: o5 decides on specified against expected, and on observations of artifacts | Held. No reading of o5 observes the running system; the only observation of the basket's behaviour is #103's telemetry, reaching o5 through the plan. Not foreseen: a possible transfer between o12 and o13 (finding for #95) |
| P-3.5 | The draughtsman's spare sheet needs a transfer act (P-d), and o10 to o12 in the acme data does not | Held. The redrawing on the master is the transfer act; o10 to o12 is a fast-forward to the approved SHA |
