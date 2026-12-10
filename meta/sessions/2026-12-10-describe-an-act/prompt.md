Step 1's first part says how to scope a map and find its pulls. It does not say how to describe one act fully. Without that, a practitioner cannot find the act's pulls (#88). On 2026-11-20 the four moves were tried on an SDLC map, starting from the act of writing code. This issue files what that trial ruled about a single act and proposes the rest.

Depends on #88. Its second deliverable asks for the act description and the trace back as proposals. The rulings below bear on both, and its G1 should read them. Base when written: main at `1ecf914`, upstream pinned at v5.15.2 (`084bce7`). Check both.

Scope: the method. This is the first of the issues from the same trial, and the others depend on it. Nothing here changes the SDLC map.

## Update, 2026-11-24

#88 has landed as #89 (`DDD-dec-124`), and main is at `e334ec1`. The method's live card is `method/make-an-act-map.md`. The numbered step cards are no longer live. Where this issue says step 1's card or the method's cards, read the live card. The last decision on main is `DDD-dec-124`. By the G2 ruling on P-10 of that session, a move leaves `[PROPOSED]` only on a field report from a case outside the framework's own data. The trial behind this issue used the framework's own data.

What the live card already holds: the trace begins by writing down everything the act reads, so ruling 1 here is already in it. Group A has each reading with its source (A-3) and the address with the occupant left out (A-4). What this issue adds: rulings 2 to 9, and the "five" of ruling 10. The overlap with #88 that this issue warned of is resolved. This issue now amends the live card.

## Added 2026-11-24: two defects in the live card

Ruled by Emil, 2026-11-24, in the planning project, on where these two belong: "They go into #90". Both were found by the evals of the method plugin (#74, landed at `bf563f6`) and are recorded as C-1 and C-2 in `meta/sessions/2026-11-08-method-plugin/findings.md`. Neither was fixed there. Main was at `bf563f6` when this was added.

1. **The pull statement's form sits on a card marked not live.** In `method/make-an-act-map.md`, the trace's edge step and the worked example both send the reader to "The pull statement" on step 1's card (`01-map-and-index-acts.md`). A practitioner told to write a pull statement has to read a card whose first line says it is not live.
2. **The live card never names step 1b.** Where that step's content went is said only in the superseding section at the top of `01b-map-the-flow-of-demand.md`. A reader who starts from the live card and asks about the flow of demand finds nothing.

What this adds to the deliverables: for each defect, a proposal with its weakest point first, a falsifier and what it breaks. For the first, whether the live card carries the form itself or keeps the link, and how that is done without rewording `[PROPOSED]` text filed by #84. For the second, whether the live card says where each old card's content sits, or leaves that to the superseding sections. How to fix either is not ruled.

A fix changes what the method plugin reads. Under `DDD-dec-121` as amended, a method release that carries it re-pins the plugin in the same change. Say so at the gate.

## Ruled before this issue was opened (Emil, 2026-11-20)

1. Move 3 identifies the act's readings first, and then traces them.
2. "Change locus" makes no sense to humans. Its plain name is "what we act on".
3. Acts can always be decomposed, so there is no smallest thing to act on. What we act on is therefore a scope: "we scope what we act on".
4. Ground is not the change locus. The declared axes are the ground we read in order to act on the change locus.
5. We must read what we want to change. The change locus is in both places, and it is not the same in each. In order: the thing as it stands (ground, read), the change we choose (the act's decision), the thing as changed (ground for later acts). The act's scope bounds all three. The act's own change locus is the fixed first reading.
6. We never replace without reading, unless the tolerance is stated elsewhere. Examples: 500 lines rewritten until the test is green; a redeployment from scratch.
7. Code has material: the language.
8. The readings list is the context specification for whoever occupies the act. It is what shows that something is missing.
9. Ground axes are derived from the six members of `DDD-frame-01`'s tuple, one question each: task, ground, acceptance relation, tolerance, arrangement, assurance.
10. The address is the five without the occupant. The arrangement is what is varied at a fixed address.

## Stated by Emil, not ruled

- On "an act reads where its tolerance is stated": "it's almost too clear". We read the existing code in order to know where to place our own.
- A carpenter needs to read his tool to secure his tolerance. That is not needed in code.

## Proposed by Claude, not ruled

Each needs its weakest point, falsifier and basis at G1.

- The test for a reading: had it turned out otherwise, would the result differ?
- Inside the scope, the thing as it stands holds decisions stated nowhere else and what the material is. Outside it, things are read in order to fit.
- A cheap retry lets checking after the act replace reading before it.
- A tool whose state does not change is read once, when it is declared, not at each act.
- The readings check has three answers per reading: supplied, fetchable, missing.
- Every one of the five questions must have at least one reading. Arrangement may answer "none".
- An axis may carry more than one of the six questions, and the method should say how to tell.

## Findings on filed material

- Upstream registers no term for task at the pin. Note it in the record. Do not work around it.
- What the trial found about the filed SDLC map is in the issue "The SDLC as we see it", not here.

## Already filed, not to be proposed again

- An LLM that writes code is an actor, not a tool: upstream `term:actor`, settled.
- A reading listed and not supplied is a decision made by nobody: upstream `DDD-delivery-01` and `-02`, projected. The readings check applies them.

## Deliverables

1. The session record, with the rulings above in Emil's words and Claude's corrections attributed.
2. Proposals for G1, each with its weakest point first, its falsifier, what it breaks and what it rests on:
   a. the act's scope, and its relation to the map's scope (`DDD-address-06`);
   b. the three-in-order reading of the change locus, with the plain names kept beside the filed term;
   c. readings: the definition, the test, the first reading, inside and outside the scope, and material;
   d. the six questions as the source of ground axes, and the check that each has a reading;
   e. the readings check as the occupant's context specification, and where it sits among the method's steps.
3. After G1: file the claims, change the method card by supersession, and carry "write code" in the acme shop through every part. The carpenter carving a chair is the contrast case.

## Gates

G1 after deliverable 2. Emil rules each proposal and where it is filed.
G2 after deliverable 3. A pull request against main, with the head to ratify named.

## Out of scope

Upstream canon. product-cli and Mantle. Any change to the SDLC map. Environments, the process and organisations, which have their own issues. The first independent application case is never the worked example and is never named.

---
_Drafted by Claude in the planning project, from Emil's rulings of 20 to 22 November 2026._


---
_Generated by [Claude Code](https://claude.ai/code)_
