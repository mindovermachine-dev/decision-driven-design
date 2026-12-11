# Rulings — the four states at each act, 2026-12-10

Deliverable 1 of #91. Emil's rulings are recorded here as they reach the session, before any act on them. The rulings given before the session are first. G1 and G2 rulings are added below them when given, verbatim.

## Before the session: the trial of 2026-11-20 and 2026-11-21

In the trial of 2026-11-20 and 2026-11-21, in the planning project, the four states of `DDD-address-11` were applied to each act of an SDLC map: which states an act can read, about which thing, and from where. The issue records what that ruled. The wording below is the issue's, verbatim. The issue was drafted by Claude from Emil's rulings of 20 to 22 November ("Drafted by Claude in the planning project"), so this is Claude's statement of his rulings, not his own words, except where it quotes him. Whether it stands as the record is put to him at G1 (`proposals.md`, Q-1).

### Ruled, 2026-11-21

| # | Ruling, as the issue states it | Bears on |
|---|---|---|
| R-1 | "Specification fidelity" is pjarnhus's name, and it means the four-way split: specified, actual, observed, expected. He has agreed to the name being used. Write the handle without an @. | P-a |
| R-2 | An environment is defined by which of the states it makes readable, and to whom. It holds outside software: a spare sheet before the master drawing. | P-b |
| R-3 | In software we can only ever observe the system in production. Everything before that is only ever expected, because we control the input. | P-c; Q-2, Q-3 |

### Stated by Emil, not ruled

- "We are applying specification fidelity to each act."
- Dev and test environments are where we can observe and see expected.

The second statement and R-3 read differently on their face: the statement says dev and test environments are where we can observe, and R-3 says we can only observe in production. Q-2 and Q-3 put the reading that reconciles them.

### Already filed, not proposed again

- Checks before production run over a copy of the world: [`applications/sdlc/production-as-ground.md`](../../../applications/sdlc/production-as-ground.md) §1 and §4 ("Pre-production predicates close over *substitute* ground. Production predicates close over *real* ground."). R-3 agrees with it. That file rejects "you cannot know whether it works before production". R-3 says the narrower thing: you cannot observe it. Its three classes of check (static technical; ground-dependent technical; user response) sit either side of the line "we control the input".
- Retry cost predicts discipline: `DDD-org-04`, projected (reversal cost and feedback latency predict an industry's discipline intensity). The environment proposal is the same parameter.
- The four state names and their credit: `DDD-address-11` (projected, `DDD-dec-122`), credited to GitHub user pjarnhus, with his agreement recorded at G1-Q7 of the 2026-11-18 session. R-1 adds the name for the split, not the names of the states.
- Actual is never read directly; a deviation is found once a holder observes an outcome outside their tolerance; exposure nobody has observed is latent (`DDD-address-09`, `-11`, `DDD-dec-122`).

## Corrections, with attribution

| # | Correction | By | Where |
|---|---|---|---|
| K-1 | The issue says "step 1's card" and "the method's cards". Since `DDD-dec-124` the live card is `method/make-an-act-map.md`. Every proposal here amends the live card | The issue's update of 2026-11-24 | `prompt.md`, "Update, 2026-11-24" |
| K-2 | #82's check of a finished map by the four states and their gaps is not this issue's. This issue applies the states at each act while the map is made | The issue's update of 2026-11-24, from G1 Q-5 of `meta/sessions/2026-11-20-method-as-act-map/` | As K-1 |
| K-3 | The proposals first named `DDD-address-14` and `-15` for this session's claims. #102's session (PR #124) already proposes those two ids. This session's were renumbered `DDD-address-16` and `-17`, and then, on the coordinator's allocation of 2026-12-10 at 16:15 UTC (#92 files `-16`; a peer's allocation, not a ruling), `DDD-address-17` and `-18`. The id check at arrival read only files under `core/` on each branch, and missed ids proposed in session text | Claude, correcting Claude, after the first push | `proposals.md`, P-b, P-c, P-e; `predictions.md`, P-2.4 |

The issue does not say which of R-1 to R-3 corrected a reading of Claude's during the trial. None is attributed here as a correction of Claude without that ground (`UNVERIFIED — Emil review`).

## Findings on filed material, at arrival

| # | Finding | Checked |
|---|---|---|
| F-1 | **Two senses of "expected".** `DDD-address-11` defines expected as "the tolerance held by each holder who bears the outcome": what a holder requires. R-3 says "everything before that is only ever expected, because we control the input": read on its face, what a check before production shows. If the second is a different state, the four become five, which is `DDD-address-11`'s falsifier ("a demand item whose gap cannot be stated without a fifth state"). Put as Q-2 | `DDD-address-11` at `1c0d31a` |
| F-2 | **The thing as it stands is read before production.** The live card's first reading (`DDD-address-12`, #90) at "write code" (o5) is the code on `main`, read before anything runs in production. R-3 says "the system". The code is an artifact, the outcome of an earlier act; the system's behaviour is the outcome of running it. Which thing R-3 is about decides whether the first reading is an observation. Put as Q-3 | `method/make-an-act-map.md` at `1c0d31a`, "Worked example: write code", reading 1 |
| F-3 | **The SDLC data already has an axis of environments.** Surface read: issue thread · session branch · candidate · trunk · production (`applications/sdlc/sdlc.md` §2). "A check on a session branch is feedback. The same check on a candidate is acceptance evidence." That axis is what R-2 calls environments. Read, not changed: the SDLC map is out of this issue's scope | `applications/sdlc/sdlc.md` §2 and §3 at `1c0d31a` |
| F-4 | **"Accept the very thing that will land" is already enforced at landing.** Approval is "approve <sha>" on the candidate (o10), and the gates App fast-forwards `main` to that SHA (o12). The squash (o8) was retired by a later ruling, so no new commit stands between what is accepted and what lands. Whether the deploy (o13) runs what was accepted is not said there | `applications/sdlc/sdlc.md` §3 and §6 at `1c0d31a` |
| F-5 | **The pull statement's Observed field** passes only when "the observer is inside the scope" (live card, "The pull statement"). R-2's "and to whom" is the same condition at an environment. #82's X-1 (a customer finds the fault, and is outside the scope) stands open there and is not this issue's | Live card at `1c0d31a`; #82's body |
| F-6 | Upstream has no term for environment at `v5.15.2`. `core/graph/terms.yaml` has no entry and no alias containing "environment" | `v5.15.2`, `084bce7` |

## G1, received 2026-12-11 at 08:04 UTC

Emil's message in this thread, verbatim:

> agreed on all proposed - mark them as accepted

Read as follows. Each reading is Claude's, `UNVERIFIED — Emil review`.

| Item | Read as |
|---|---|
| Q-1 to Q-5 | The recommended answer of each, as `proposals.md` gives it |
| P-a to P-e | Accepted as proposed. P-c's widening of R-3's reason, from "we control the input" to "whose ground the verdict closes over, the world's or a copy", is accepted with it |
| "mark them as accepted" | Each proposal is filed as accepted at G1, at its register: the card's parts `[PROPOSED]` as method, the claims projected. Accepted is not reported |

## Ids, as allocated

The project's coordinator allocated `DDD-dec-133` to this issue, and on 2026-12-10 at 16:15 UTC `DDD-address-17` and `-18` (#102 holds `-14` and `-15`, #92 `-16`). A peer's allocation, not a ruling. Checked again on 2026-12-11 before filing: no file holds `DDD-dec-133`, `DDD-address-17` or `-18` on any branch of either repository, and the only mention elsewhere is #96's bootstrap naming `-17` as #91's.
