# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, the live card at `bf563f6`, and canon at `v5.15.2`. Nothing outside `meta/sessions/2026-12-10-describe-an-act/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue holds Emil's rulings of 2026-11-20 as Claude's drafting, not as his verbatim words, except where it quotes him. So the record can carry them only as the issue states them, and asks Emil to confirm that wording at G1 | Held. The issue's footer says it was drafted by Claude from Emil's rulings of 20 to 22 November. Put to Emil as Q-1 |
| P-1.2 | At least one of the ten rulings is in tension with filed text at `bf563f6` or canon at `v5.15.2`. The likeliest: ruling 4 ("ground is not the change locus") against the SDLC data, which declares the change locus as an address axis (`lc:changeLocus` in `applications/sdlc/acts/acts.ttl`) | Held, and wider than foreseen. The filed "change locus" is the tuple coordinate a change moves (`pdlc.md` §7), while R-2 to R-5 use it for the thing the act acts on. Put as Q-4: both hold at two layers, since the code acted on at o5 is the arrangement one layer down |
| P-1.3 | Ruling 10 ("the address is the five without the occupant") and the issue's own proposal "Every one of the five questions must have at least one reading. Arrangement may answer 'none'" cannot both be read with the same "five" | Held. Put as Q-2 |
| P-1.4 | Upstream at `v5.15.2` registers no term for task, as the issue says | Held. No `term:task` in `core/graph/terms.yaml` at `v5.15.2` (F-1). Not foreseen: no "acceptance relation" term either, only `term:acceptance-predicate` (F-3) |
## Operation 2 — the proposals (deliverable 2 and the two defects)

Written after operation 1. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | The act's scope (proposal a) and the map's scope (`DDD-address-06`) are two different things under one word: the map's scope is a set of decisions, the act's scope is a bound on what is acted on. The weakest point of proposal a is that overload | Held. P-a's weakest point |
| P-2.2 | Every proposal can be stated as a change to group A, the trace, or a new section of the live card, without rewording any line `DDD-dec-124` filed | Held. Each proposal is a supersession section, new group A fields (A-5, A-6), or new card sections. P-f adds a paragraph above `DDD-dec-124`'s superseding section on step 1's card, and rewords nothing below it |
| P-2.3 | Carried onto "work run: change the code" (o5) in the acme data, the readings list finds at least two readings the data does not declare: the code as it stands, and where its tolerance is stated | Held. The data declares one reading for o5 (o4's charter); the code as it stands, the material and the neighbouring code are undeclared. Where the tolerance is stated is answered by the What element and the How decisions, also undeclared on o5 |
| P-2.4 | Defect 1 can be fixed only by copying the pull statement's form onto the live card or by keeping the link with a note. Copying it without rewording means the live card carries `[PROPOSED]` text filed by #84 under `DDD-dec-122`, so the card must cite that decision for it | Held. P-f's recommended option copies the form verbatim and cites `DDD-dec-122` for it |
| P-2.5 | `DDD-dec-126` and `DDD-address-12` are still free on every branch of both repositories when the proposals are written | Held by file. Not foreseen: three parallel threads name `DDD-dec-126` as next in their records. P-h says the id is taken at filing |
## Operation 3 — filing and the card (deliverable 3)

Written 2026-12-10 after the G1 ruling was recorded, before any file under `core/` or `method/` changes.

| # | Prediction | Result |
|---|---|---|
| P-3.1 | `DDD-dec-128`, `DDD-address-12` and `-13` validate first time, and the validator's warning counts do not change, since both claims carry a falsifier | Held. Both claims and the decision validated first time; 43 claims, 7 warnings, as before (41 claims, 7 warnings) |
| P-3.2 | The change to `method/make-an-act-map.md` and `method/01-map-and-index-acts.md` is additions only: `git diff --numstat` shows 0 deleted lines under `method/` | Held. `git diff --numstat method/`: 294 added, 0 deleted on the live card; 2 added, 0 deleted on step 1's card |
| P-3.3 | The plugin gate passes with no re-pin, because the plugin reads at the tag `v0.8.0`, not at `main` | Held. `plugin` gate ok, plugin still at `0.8.0` |
| P-3.4 | Carried through the four moves, "write code" (o5) reaches the edge on at least one reading and stops at a finding on at least one other | Held. The edge on reading 3 (the stock invariant, #103's pull, entry act o1b); findings on readings 5 (the checks) and 7 (the material) |
| P-3.5 | No act or lifecycle data under `applications/` needs to change for the example to run; every gap it finds is a finding for #95 | Held. Nothing under `applications/` changed; four findings recorded for #95 (`successor-items.md`, S-4) |