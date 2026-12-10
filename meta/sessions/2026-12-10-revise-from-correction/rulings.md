# Rulings

Emil's rulings that this session rests on. Rulings 1 to 5 are copied from the issue
(`prompt.md`); nothing in that part is new. The G1 ruling was given in the planning project and is
recorded here when given.

## 2026-12-05 (issue body)

1. **A separate act.** Turning corrections into changes is separate from defining constraint sets, because it is about observing and changing, not specification.
2. **Two targets.** A correction may be to the specific act being observed, or to a constraint set. It is either a change to the act or a change to a constraint set.
3. **Specified against observed is real, and stays in.** The case where the thing was specified and the outcome missed it is real, at least when humans implement. The act must handle it.
4. **Where bugs will be found.** With this approach the specified-but-missed case gets much smaller. The specification gap is where bugs are found: the edge cases.
5. **The tacit knowledge boundary is the weakest point** of making constraint sets explicit and reusable.

## G1 (2026-12-10, 18:39 UTC)

Emil, in the planning project, on the decision card "Rule G1 for #103: accept the recommendations
in proposals.md?", chose:

> Accept all recommendations

The card's consequence for that option read: "I file DDD-dec-139, DDD-address-27 (five routes) and
-28 (relocation) on PR #132 and stop at G2." It accepts every recommendation of `proposals.md` at
`7a9405d`: Q-1 to Q-7 and P1 to P9 as recommended there, the two claims, and the step card. The
choice was a tap on the card, not typed text.

## After G1: the decision id

At filing (18:40 UTC) `DDD-dec-139` was no longer free: branch `claude/project-thread-ihy6o6`
filed `core/decisions/DDD-dec-139.yaml` at 18:31 UTC, renumbered there from `-137`. The ruling
accepted the filing, and the id was the coordinator's allocation, not part of what was ruled. The
coordinator allocated **`DDD-dec-142`** in its place (18:39 UTC), and the decision is filed under it. `DDD-address-27` and `-28` were
still free and are kept.
