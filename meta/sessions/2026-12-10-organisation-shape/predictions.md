# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss. These were written after reading the issue, `applications/organizations/README.md`, `DDD-org-04`, #92's record and proposals at `28eeb40`, and a listing of the acme act sites with their holders. They were written before the record, the proposals or the probe.

## Operation 1 — the session record (deliverable 1)

Written from the issue body, #92's branch and canon at `v5.15.2`. Nothing outside `meta/sessions/2026-12-10-organisation-shape/` changes.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The issue holds Emil's rulings of 2026-11-21 as Claude's drafting, not his words, except where it quotes him. The record carries them as the issue states them and asks him to confirm at G1 | |
| P-1.2 | No record of the trial of 2026-11-21 that produced the four reasons exists on any branch of this repository | |
| P-1.3 | "Cut" has no definition in filed material for more than one scope. #92's P-c (ruled at G1, not filed) defines it for one map's scope over one tree. An organisation lays several scopes over a tree, so the claim needs the definition stated | |
| P-1.4 | The acme SDLC's independence rule (`sdlc.md` §5) asks for an approver who is not the occupant, not for an approver in another scope. So the third reason is met inside one scope there | |

## Operation 2 — the proposals (deliverable 2) and one probe

Written after operation 1. The probe reads the acme data (`applications/pdlc/graph/acts.ttl`, `applications/sdlc/acts/acts.ttl`) and changes none of it. Nothing under `core/`, `method/`, `applications/` or `README.md` changes.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | With the PDLC's owners laid over the PDLC tree as scopes, every reading between two act sites held by different owners can be given one of the four reasons. That is arithmetic about where the reasons came from, not evidence: the reasons were drawn from this lifecycle | |
| P-2.2 | No act site in the acme data pulls a component that another tree also pulls, so the fourth reason (shared components) has no instance in the data | |
| P-2.3 | At least one cut in the data is justified only by a reason that is not one of the four, or by two of them at once | |
| P-2.4 | Filed material already names at least one candidate fifth reason beyond the issue's two (regulation, confidentiality) | |
| P-2.5 | `DDD-org-05` and `DDD-dec-136` are still free on every branch of both repositories when the proposals are written | |
