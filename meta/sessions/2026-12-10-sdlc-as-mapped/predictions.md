# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss. These were written after reading the issue, `sdlc.md` (§0 to §3, §7, §10, §13, §16 to §19), the acme act data, #90's, #92's and #93's session records and their findings for #95, the live card on #93's branch at `46ff5c9`, and `DDD-address-01` to `-16`, and before writing the record, the proposals or the probe.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, the three earlier sessions' findings and the filed SDLC text. Nothing outside `meta/sessions/2026-12-10-sdlc-as-mapped/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue holds ten rulings, R-1 to R-10, in Claude's drafting with some of Emil's words quoted, as #92 and #93 found for theirs. No record of the trial exists on any branch (#93's F-1) | |
| P-1.2 | Rulings 7 to 10 (user acceptance inside the SDLC, per change, by the author of the intent) contradict a filed placement: `oR` is held by the What owner in the PDLC's layer, with no SDLC layer path. That is a supersession of `DDD-dec-115`'s and `DDD-dec-114`'s material, not an edit | |
| P-1.3 | The findings #90, #92 and #93 handed to #95 number at least twelve, and they overlap. They group under the issue's deliverables b to e with none left over | |

## Operation 2 — the proposals (deliverable 2) and one probe

The probe reads `applications/pdlc/graph/acts.ttl`, `applications/sdlc/acts/acts.ttl` and `applications/sdlc/acts/example-record.ttl`, and changes none of them. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | The probe finds `lc:readsEarlier` on exactly two SDLC act sites, oG and o11, as the issue says, and none on o5 | |
| P-2.2 | No act site in either file has a label or reading that names infrastructure, a slot or a separate environment. o13 is one act site with one recorded value per occurrence | |
| P-2.3 | Every SDLC act site's address carries `lc:changeLocus lc:DeclaredLocus` or a fixed locus, and none names the thing it changes. Of the issue's 17 things, fewer than half have their own act site in the data | |
| P-2.4 | The weakest point of the issue is ruling 7 against the map's scope: user acceptance inside the SDLC puts a decision held by someone outside the How owner's team inside the How owner's scope, against `DDD-address-06`'s "the people doing the work can make without asking anyone else". Either the scope's holder is wider than the team, or user acceptance is a cut, as the issue's own last line on it says | |
| P-2.5 | Two new claims are proposed at most, `DDD-address-25` and `-26`. One of them is the scope of a map as a list of decisions with a side each. Neither is needed if Emil reads the SDLC findings as data changes only | |
| P-2.6 | `DDD-dec-138`, `DDD-address-25` and `-26` are still free on every branch of both repositories when the proposals are written | |
