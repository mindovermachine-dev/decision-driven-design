# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, the live card at `bf563f6`, and canon at `v5.15.2`. Nothing outside `meta/sessions/2026-12-10-describe-an-act/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue holds Emil's rulings of 2026-11-20 as Claude's drafting, not as his verbatim words, except where it quotes him. So the record can carry them only as the issue states them, and asks Emil to confirm that wording at G1 | |
| P-1.2 | At least one of the ten rulings is in tension with filed text at `bf563f6` or canon at `v5.15.2`. The likeliest: ruling 4 ("ground is not the change locus") against the SDLC data, which declares the change locus as an address axis (`lc:changeLocus` in `applications/sdlc/acts/acts.ttl`) | |
| P-1.3 | Ruling 10 ("the address is the five without the occupant") and the issue's own proposal "Every one of the five questions must have at least one reading. Arrangement may answer 'none'" cannot both be read with the same "five" | |
| P-1.4 | Upstream at `v5.15.2` registers no term for task, as the issue says | |

## Operation 2 — the proposals (deliverable 2 and the two defects)

Written after operation 1. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | The act's scope (proposal a) and the map's scope (`DDD-address-06`) are two different things under one word: the map's scope is a set of decisions, the act's scope is a bound on what is acted on. The weakest point of proposal a is that overload | |
| P-2.2 | Every proposal can be stated as a change to group A, the trace, or a new section of the live card, without rewording any line `DDD-dec-124` filed | |
| P-2.3 | Carried onto "work run: change the code" (o5) in the acme data, the readings list finds at least two readings the data does not declare: the code as it stands, and where its tolerance is stated | |
| P-2.4 | Defect 1 can be fixed only by copying the pull statement's form onto the live card or by keeping the link with a note. Copying it without rewording means the live card carries `[PROPOSED]` text filed by #84 under `DDD-dec-122`, so the card must cite that decision for it | |
| P-2.5 | `DDD-dec-126` and `DDD-address-12` are still free on every branch of both repositories when the proposals are written | |
