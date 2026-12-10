Since 2026-11-17 it has been hard to place a process on the act map. The SDLC trial of 2026-11-21 gave the reason: one drawing was being asked two questions. How the work flows is answered by one act taken apart. Who decides what is answered by the scope. This issue files what was ruled and proposes the rest.

Scope: the method. Nothing here changes the SDLC map.

Depends on #90. Base when written: main at `1ecf914`, upstream pinned at v5.15.2 (`084bce7`). Check both.

## Update, 2026-11-24

#88 has landed as #89 (`DDD-dec-124`), and main is at `e334ec1`. The method's live card is `method/make-an-act-map.md`. The numbered step cards are no longer live. Where this issue says step 1's card or the method's cards, read the live card. The last decision on main is `DDD-dec-124`. By the G2 ruling on P-10 of that session, a move leaves `[PROPOSED]` only on a field report from a case outside the framework's own data. The trial behind this issue used the framework's own data.

Ruling 2's two checks would amend the live card's exit checks for moves 3 and 4, and its "When to stop". The card says dependencies between act sites may loop.

## Ruled before this issue was opened (Emil, 2026-11-21)

1. The scope gives the map. One act's decomposition is a tree in it, drawn as a view.
2. Two checks. Per tree: every reading of the parent is taken in by a child, and every reading of a child comes from the parent or a sibling. Per scope: a reading that leaves a tree lands on another tree inside the scope or on the edge, and only the second is a pull.
3. The process is the view of one act's decomposition, with the act as the node.
4. That view may run past the map's scope. This supersedes the limit in `DDD-address-08`, which keeps both ends inside the scope.

## Stated by Emil, not ruled

- The process is the act decomposed. Lean is essentially optimising for flow within one act. The map and scope give the ability to see who governs the processes.
- A process must follow the tree structure. "If it violates the structure it isn't a sound process."

## Proposed by Claude, not ruled

Each needs its weakest point, falsifier and basis at G1.

- The act's scope and the map's scope are different things. The first is about the thing: what this act may change. The second is about decision rights: what we can decide without asking.
- Where a scope cuts a tree, the work changes hands. A cut is a handoff, not a violation.
- Five conditions for a sound process:
  1. one root, with one outcome;
  2. every step has exactly one parent;
  3. a step acts only inside its parent's scope;
  4. every reading of the parent is taken in by a step;
  5. every reading of a step comes from the parent or a sibling.
- Rework loops and shared code do not break them. A loop is one step with many occurrences. Reuse is many occurrences pulling one component (`DDD-address-02`).
- A batch breaks condition 2: one occurrence with many parents. Whether that makes the process unsound or only wrongly drawn is open.
- The two checks of ruling 2 become step 1's exit check.
- Lean as a limiting case, with the scope as the fixed parameter.

## Findings on filed material

- `DDD-address-06` says the map is a decomposition of "the work inside one declared scope". `DDD-address-07` says a further top act under the same scope and axes is a further tree in the same map. Ruling 1 agrees with both.
- `acts.ttl` already puts every act within exactly one composite, and step 1's exit check requires exactly one address. Condition 2 is enforced in the data.
- On 2026-11-17 Emil agreed that a process stays a saved view with a name and is never a node. Ruling 3 keeps that: the act is the node, the process is the view. The two may share a name.
- On 2026-11-17 Emil ruled, for Mantle's view only, that a process is a composite act that holds acts directly. Ruling 3 adopts the same idea here.
- The filed drawing rule already draws per top act, with reads from other top acts as incoming dependencies.

## Deliverables

1. The session record, with the rulings above in Emil's words and Claude's corrections attributed.
2. Proposals for G1, each with its weakest point first, its falsifier, what it breaks and what it rests on:
   a. map and tree, and the difference between the act's scope and the map's scope;
   b. the two checks as step 1's exit check;
   c. the process as a view, with the supersession of `DDD-address-08`'s limit written out;
   d. soundness: the conditions, and the batch;
   e. the effect on T2b's pre-registration and on step 1b.
3. After G1: file the claims and change the cards by supersession. Draw "realise a change" in the acme shop as a tree, with the scope laid over it and each cut marked.

## Gates

G1 after deliverable 2. Emil rules each proposal and where it is filed.
G2 after deliverable 3. A pull request against main, with the head to ratify named.

## Out of scope

Upstream canon. Mantle and product-cli. Any change to an act. Organisations, which is the issue that follows. The first independent application case is never the worked example and is never named.

---
_Drafted by Claude in the planning project, from Emil's rulings of 20 to 22 November 2026._


---
_Generated by [Claude Code](https://claude.ai/code)_
