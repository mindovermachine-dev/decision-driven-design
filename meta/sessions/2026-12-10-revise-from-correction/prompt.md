# Prompt — revise an act or a constraint set from a correction, 2026-12-10

The body of issue [#103](https://github.com/mindovermachine-dev/decision-driven-design/issues/103),
verbatim, as read at arrival (2026-12-10, 18:21 UTC). The issue has no comments. Per `DDD-dec-20`,
this file is committed before any other file changes, so the session's scope is fixed at arrival.
The session's invocation is quoted in `bootstrap.md`.

---

## The issue body (Hafeok, 2026-12-05)

**Register.** Everything here is `[PROPOSED]` for filing, on Emil's rulings of 2026-12-05 given in the project conversation. Nothing is in the repository yet.

**Depends on.** #102 (constraint sets: define them, and how they apply over an act map). It supplies the definitions this act changes.

**Read at.** `main` at `bf563f6`, upstream pin `v5.15.2`. Check every branch in both repositories before taking an id.

**Related.** #91 (the four states at each act), #82 (the four states verify the act map; the likely home of a fourth landing).

## Why

A constraint set is built to make explicit what an occupant would otherwise have to guess. Much of that cannot be asked for directly. The people who hold the best constraints are often the least able to state them. They can still reject an output. Each rejection shows one dimension.

So the sets, and the acts, are completed by observing corrections and changing the specification. That is a different act from defining a constraint set. It observes and changes. It does not specify from nothing.

## Rulings to file (Emil, 2026-12-05)

1. **A separate act.** Turning corrections into changes is separate from defining constraint sets, because it is about observing and changing, not specification.
2. **Two targets.** A correction may be to the specific act being observed, or to a constraint set. It is either a change to the act or a change to a constraint set.
3. **Specified against observed is real, and stays in.** The case where the thing was specified and the outcome missed it is real, at least when humans implement. The act must handle it.
4. **Where bugs will be found.** With this approach the specified-but-missed case gets much smaller. The specification gap is where bugs are found: the edge cases.
5. **The tacit knowledge boundary is the weakest point** of making constraint sets explicit and reusable.

## Proposed for G1 (not ruled)

| # | Proposal |
|---|---|
| P1 | The act is "revise from a correction". It decomposes as observe, route, propose, rule, supersede. |
| P2 | Routing has three landings. See the table below. |
| P3 | Narrowest landing first. A correction lands on the act where it was observed. |
| P4 | Promotion. When the same correction recurs at a second act site, it is promoted to a constraint. Its predicate is read off what the sites share on the ground axes. |
| P5 | Exception to P3. A received constraint known to be general from its source, such as law, goes straight to a set. |
| P6 | A human principal signs every change. Tools supply material. They never change an act or a set. The promotion is the recorded decision an elected constraint traces to. |
| P7 | Every correction is recorded against an act address. Without that, recurrence cannot be seen. |
| P8 | An edge case is a ground position at an act site that no declared tolerance and no constraint's predicate covers. It is a coverage gap, not a mistake by the occupant. |
| P9 | The meter is corrections counted by landing, per period. |

### The three landings (P2)

| Question | Landing | Who signs |
|---|---|---|
| Was it specified, and the outcome missed it? | Neither. A defect. Nothing in the specification changes. | How owner |
| Unspecified, and true of this act only? | The act: its tolerance or its description. | The act's principal |
| Unspecified, and true wherever some condition holds? | A constraint set: a new constraint, or a changed predicate. | The set's owner |

## Prediction, written before any operation

As more is encoded in explicit constraint sets:

| Landing | Expected direction |
|---|---|
| Defect | Falls. It does not reach zero. |
| Act | Rises, then falls as acts are described fully. |
| Constraint set | Rises, then falls as sets mature. |

The total does not vanish. Bugs relocate from implementation to specification.

## Weakest points

- **Overfitting.** One reviewer's taste, harvested, becomes a rule over every matching act. P3, P4 and P6 are the guard. They are untested.
- **Act or set is a counterfactual.** One observation cannot say whether a correction is general. P4 answers with recurrence, at the price of P7.
- **Models also miss what was specified.** A model has residual variance under the tightest pinning. Ruling 3 names humans. The defect landing is needed for any occupant.
- **The tacit boundary.** Where an act's acceptance closes over a human's perception, some tolerance stays in a head. Harvesting lowers what is merely uncommunicated. It does not remove what cannot be stated. UNVERIFIED — Emil review: this reads canon's transfer and intrinsic floors and the zero-floor postulate from the project record, not from the pin. Verify the ids at G1.

## Falsifiers

- A correction that fits none of the three landings. The likely case is a correction to the map itself: a missing act, a missing axis, a wrong scope. Then there is a fourth landing.
- A set that grows by harvesting while the rate of corrections does not fall. Then the harvested constraints are not the dimensions that matter, or they are not reaching the occupant.
- The defect share does not fall as sets grow. Then the sets are not reaching the occupant, or residual variance is larger than assumed.
- Edge cases keep appearing at ground positions that were covered. Then the axes are wrong, not the coverage.
- A correction on an act over digital ground that keeps recurring and cannot be written as a constraint. That hits the zero-floor postulate, not only this act.

## Open

- **The promotion threshold.** Two sites is a proposal. The cost of waiting and the cost of promoting early are both real.
- **What counts as "the same correction".** Needed before P4 can be mechanical.
- **Loosening.** A correction that says an act's tolerance is too tight. By the constraint sets issue this is a supersession by the act's principal. Confirm it routes to the act landing.

## Gates

- **G1.** Emil rules P1 to P9, where each is filed, and the ids.
- **G2.** Emil reviews the filed claims, the decision and any change to the method.
- Then the merge.

## Out of scope

Defining constraint sets. Changing any act or set. Building the meter. The UI ontology. Upstream canon.


---
_Generated by [Claude Code](https://claude.ai/code)_
