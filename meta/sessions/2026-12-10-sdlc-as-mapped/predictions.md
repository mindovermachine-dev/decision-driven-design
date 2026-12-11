# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss. These were written after reading the issue, `sdlc.md` (§0 to §3, §7, §10, §13, §16 to §19), the acme act data, #90's, #92's and #93's session records and their findings for #95, the live card on #93's branch at `46ff5c9`, and `DDD-address-01` to `-16`, and before writing the record, the proposals or the probe.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, the three earlier sessions' findings and the filed SDLC text. Nothing outside `meta/sessions/2026-12-10-sdlc-as-mapped/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue holds ten rulings, R-1 to R-10, in Claude's drafting with some of Emil's words quoted, as #92 and #93 found for theirs. No record of the trial exists on any branch (#93's F-1) | Held. Ten rulings; R-4, R-7, R-8 and R-10 carry quotations. The footer says Claude drafted it. No record of the trial on any branch (F-1). Put as Q-1 |
| P-1.2 | Rulings 7 to 10 (user acceptance inside the SDLC, per change, by the author of the intent) contradict a filed placement: `oR` is held by the What owner in the PDLC's layer, with no SDLC layer path. That is a supersession of `DDD-dec-115`'s and `DDD-dec-114`'s material, not an edit | Held. oR is at layer path PDLC, held by the What owner, per toggle (F-8). P-a proposes supersession by `DDD-dec-138`; `DDD-dec-114` and `-115` are not edited |
| P-1.3 | The findings #90, #92 and #93 handed to #95 number at least twelve, and they overlap. They group under the issue's deliverables b to e with none left over | Held in part. Fourteen findings (#90 four, #92 six, #93 four), overlapping on the axes. All but one group under b to e; the one left, whether the SDLC's three outputs are one outcome, becomes a question for G2 (P-f) |

## Operation 2 — the proposals (deliverable 2) and one probe

The probe reads `applications/pdlc/graph/acts.ttl`, `applications/sdlc/acts/acts.ttl` and `applications/sdlc/acts/example-record.ttl`, and changes none of them. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | The probe finds `lc:readsEarlier` on exactly two SDLC act sites, oG and o11, as the issue says, and none on o5 | Held. oG and o11 among the SDLC's sites; o1, o2a, oC and oS in the PDLC; o5 nothing (F-5) |
| P-2.2 | No act site in either file has a label or reading that names infrastructure, a slot or a separate environment. o13 is one act site with one recorded value per occurrence | Held. No label names any of them; o13 reads o12 only (F-6) |
| P-2.3 | Every SDLC act site's address carries `lc:changeLocus lc:DeclaredLocus` or a fixed locus, and none names the thing it changes. Of the issue's 17 things, fewer than half have their own act site in the data | Held for the locus: no axis names the thing. **Missed** on the count: 11 of the 17 things have an act site that changes no other thing. o5 changes four (F-7) |
| P-2.4 | The weakest point of the issue is ruling 7 against the map's scope: user acceptance inside the SDLC puts a decision held by someone outside the How owner's team inside the How owner's scope, against `DDD-address-06`'s "the people doing the work can make without asking anyone else". Either the scope's holder is wider than the team, or user acceptance is a cut, as the issue's own last line on it says | Held. The weakest point at the top of `proposals.md`, with Q-2. Sharper than foreseen: the issue's own gloss of `DDD-address-06` narrows "holders" to "the people doing the work" (K-4) |
| P-2.5 | Two new claims are proposed at most, `DDD-address-25` and `-26`. One of them is the scope of a map as a list of decisions with a side each. Neither is needed if Emil reads the SDLC findings as data changes only | Held for the count: `DDD-address-25` and `-26`. **Missed** on the content: neither is the scope as a list of decisions, which stays SDLC text. They are user acceptance (P-a) and the shields (P-e) |
| P-2.6 | `DDD-dec-138`, `DDD-address-25` and `-26` are still free on every branch of both repositories when the proposals are written | Held. At the re-check (87 branches downstream, 28 upstream) none of the three is named, nor the new act ids o5r, o5c, o13a, oUA |

## Operation 3 — filing and the changes to the SDLC (G2)

Written after the G1 ruling and before any file outside the session directory changes.

| # | Prediction | Result |
|---|---|---|
| P-3.1 | `DDD-dec-138`, `DDD-address-25` and `-26` are still free on every branch of both repositories at filing | Held. 89 branches downstream, 28 upstream: the only mention elsewhere is another thread's bootstrap naming them as #95's (`claude/project-thread-fbpqxd`). The new act ids are named nowhere else |
| P-3.2 | Making o13 a composite moves every reference to "the deployment" from o13 to o13d: the four DORA queries, `forecast.py`, the restoration shape, `demand-flow.ttl`'s traces and discharges, and the PDLC's reads of o13. The four DORA readings over the example record keep their values, since the swap takes o13's place in each issue | Held. The four queries, `forecast.py`, `lc:RestoresShape`, the traces and discharges in `demand-flow.ttl`, and the PDLC's reads all moved to o13d. The four readings kept their values: 17520 s, 2 per week, 0.5, 21600 s |
| P-3.3 | The thing axis restates the act labels: no two act sites differ only on it (the weakest point of P-b). So the probe finds zero pairs, and the axis is kept on the ruling while the falsifier stays open | **Missed.** The probe (`probe_g2.py`) finds 80 pairs of act sites that differ only on the thing axis. Without it, o4, o5 and o7 and many others would coincide (#102's finding). So the axis separates sites, and is not a restatement in that sense. Whether those pairs differ in their governing sets is not on the data; the falsifier stays open |
| P-3.4 | Both checkers and `ci.py` pass after the change, with every existing plant still caught after its address is rewritten, and new plants for unknown outside an outward act, oUA on an issue whose tolerance is not held by a person, and an address that carries a place | Held. Both checkers and `ci.py` pass. Every existing plant is still caught; five new plants are caught (unknown not outward, oUA with its tolerance in the checks, a deployment at the composite o13, the placeholder tolerance, a place in an address) |
| P-3.5 | Nothing under `core/claims/` other than the two new claims changes, and no upstream file changes | Held. Two new claims; no other claim file changed; nothing upstream |
