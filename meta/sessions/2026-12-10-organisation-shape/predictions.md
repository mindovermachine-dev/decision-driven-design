# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss. These were written after reading the issue, `applications/organizations/README.md`, `DDD-org-04`, #92's record and proposals at `28eeb40`, and a listing of the acme act sites with their holders. They were written before the record, the proposals or the probe.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, #92's branch and canon at `v5.15.2`. Nothing outside `meta/sessions/2026-12-10-organisation-shape/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue holds Emil's rulings of 2026-11-21 as Claude's drafting, not his words, except where it quotes him. The record carries them as the issue states them and asks him to confirm at G1 | Held. The issue's footer says it was drafted by Claude from Emil's rulings of 20 to 22 November. Put as Q-1 |
| P-1.2 | No record of the trial of 2026-11-21 that produced the four reasons exists on any branch of this repository | Held (F-1) |
| P-1.3 | "Cut" has no definition in filed material for more than one scope. #92's P-c (ruled at G1, not filed) defines it for one map's scope over one tree. An organisation lays several scopes over a tree, so the claim needs the definition stated | Held (F-2). Put as Q-2. Found beside it: a scope is not its holder (F-10), put as Q-5 |
| P-1.4 | The acme SDLC's independence rule (`sdlc.md` §5) asks for an approver who is not the occupant, not for an approver in another scope. So the third reason is met inside one scope there | Held (K-2, F-4). Put as Q-4 |

## Operation 2 — the proposals (deliverable 2) and one probe

Written after operation 1. The probe reads the acme data (`applications/pdlc/graph/acts.ttl`, `applications/sdlc/acts/acts.ttl`) and changes none of it. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | With the PDLC's owners laid over the PDLC tree as scopes, every reading between two act sites held by different owners can be given one of the four reasons. That is arithmetic about where the reasons came from, not evidence: the reasons were drawn from this lifecycle | Held, more narrowly than foreseen: every cut takes A or B, and C and D have no instance (15 cuts at locus What, 13 at locus How) |
| P-2.2 | No act site in the acme data pulls a component that another tree also pulls, so the fourth reason (shared components) has no instance in the data | Held (F-5). The `lc:` vocabulary has no component term |
| P-2.3 | At least one cut in the data is justified only by a reason that is not one of the four, or by two of them at once | Missed. No cut needs a reason outside the four. o16 reads A's verdict but its own reason is B, and o10 was a candidate for A and C until Q-4 narrowed C |
| P-2.4 | Filed material already names at least one candidate fifth reason beyond the issue's two (regulation, confidentiality) | Held. Permission over ground another unit owns (`DDD-dec-116`, F-6) |
| P-2.5 | `DDD-org-05` and `DDD-dec-136` are still free on every branch of both repositories when the proposals are written | Held, re-checked over 85 branches downstream and every branch and tag upstream |

## Operation 3 — filing at G2 (deliverable 3)

Written after the G1 ruling, before any file outside this session directory changes.

| # | Prediction | Result |
|---|---|---|
| P-3.1 | `DDD-org-05` and `DDD-dec-136` are still free on every branch of both repositories except this one at filing. `DDD-dec-136` is named on #93's branch only as "named on another thread's branch" | Held. Re-checked over every branch of both repositories at filing |
| P-3.2 | `validate-claims.py` accepts `DDD-org-05` and `DDD-dec-136` with no new warning: the claim carries a falsifier and no `test` | Held. 45 claims, 7 warnings, as before the filing (44 claims, 7 warnings); none for `DDD-org-05` |
| P-3.3 | `ci.py` passes with the README changed, since no gate reads `applications/organizations/README.md`'s front matter beyond the doc format | Held. All gates passed |
| P-3.4 | The README change is additive except its title, opening sentence, front-matter `basis` and `supersedes`, and "How settled this is" | Held, with one more: the paragraph after the fifth section, saying which part is arithmetic (`meta/way-of-working.md` §6), which is new prose beyond "no new prose" in the README's own preamble. It is the claim region's line, shortened |
