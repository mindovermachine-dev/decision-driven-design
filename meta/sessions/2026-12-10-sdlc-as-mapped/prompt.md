The method trial of 2026-11-20 to 2026-11-22 was run on the SDLC. It reproduced the filed act map, o1b to o13, and it also found things the filed map does not show. This issue files what was ruled about the SDLC itself and proposes the changes to `applications/sdlc/`.

Scope: the mapping of the SDLC. The method used is in #90, #91, #92 and #93. This issue depends on them.

Base when written: main at `1ecf914`, upstream pinned at v5.15.2 (`084bce7`). Check both.

## Update, 2026-11-24

#88 has landed as #89 (`DDD-dec-124`), and main is at `e334ec1`. The method's live card is `method/make-an-act-map.md`. The numbered step cards are no longer live. Where this issue says step 1's card or the method's cards, read the live card. The last decision on main is `DDD-dec-124`. By the G2 ruling on P-10 of that session, a move leaves `[PROPOSED]` only on a field report from a case outside the framework's own data. The trial behind this issue used the framework's own data.

The live card's worked example states the scope as the decisions the How owner takes. It includes the order of owed and own-ground work, which the list here lacks, and it puts every decision of the What owner outside. Ruling 7 here puts user acceptance inside. The card's example also finds that o1 should be two act sites, split on the change locus. That is the same kind of finding as taking o5 apart.

Added by the follow-up to #88, 2026-11-24. That session's worked example left two findings on the lifecycle data as findings and changed no data (`meta/sessions/2026-11-20-method-as-act-map/breaks.md`, row B-9 and draft D-9). They are this issue's to propose on, since both change `acts.ttl`:

- "Frame the issue" (o1) is held as one act site. It is inside or outside the How owner's scope depending on the change locus, so under the trace's step 3 it is two act sites at two addresses. Emil confirmed at G2 of #88 that the axis that splits an act is a ground axis, never the occupant. The data for the PDLC and the SDLC share the act, and a shared act must have one address in both maps (`DDD-address-07`). That a missing axis makes a second map is not confirmed and stays `UNVERIFIED — Emil review`.
- "Frame own-ground work" (oG) declares no reading except an earlier deployment, so its pull cannot be found. `sdlc.md` §5 names what it reads (DORA trends, dependency advisories), but the map does not hold it. This agrees with the pull entry for oG proposed below.

## Ruled by Emil (2026-11-21, and 2026-11-22 after the issue was opened)

1. User acceptance happens in production, behind a feature flag. It is the What's acceptance. The release toggle is the When's. The What does user acceptance, and then the When can release.
2. We need infrastructure as code in our SDLC.
3. The infrastructure declaration lives in the same repository as the code and changes in the same commit.
4. Applying infrastructure is its own act. "A deployment pipeline is a series of acts."
5. Deployment slots are what shields production from a deployment.
6. Added 2026-11-22. The scope of the SDLC map is the list of decisions under "The map's scope" below.
7. Added 2026-11-22. User acceptance must be inside the SDLC. "Which is a big issue but one we must handle."
8. Added 2026-11-23. User acceptance "is only needed when the tolerance can't be specified and only exists in a human's head."
9. Added 2026-11-23. User acceptance is per new feature.
10. Added 2026-11-23. The unit of user acceptance is the new change that has to be shipped to production. Emil's reasoning: "We have a specification that is a bunch of decisions that has been made or should be made. If the specification is not complete, might just be an intent written in one line, then verifying it can only be done by the one who wrote that line, because they are the ones who will be able to see if the decisions that has been made in the implementation are what they expected."

## Stated by Emil, not ruled

- This shows why we do trunk-based development.
- Said 2026-11-22 and replaced by ruling 8 the next day: user acceptance inside the SDLC "is only needed when the specification isn't complete. So only by having a complete specification can we move the UAT out of the SDLC." Asked whether that was a ruling, Emil answered no.
- There are many issues with infrastructure deployment. A separate environment to ensure it works as expected is almost always needed for deployments that change things like networking and SQL databases.
- A SQL database deployment with a schema change is one of the most dangerous deployments, because it can remove the foundation for the entire application.
- That is the specific problem with a SQL database. Event sourcing handles most of the issues.

## Proposed by Claude, not ruled

Each needs its weakest point, falsifier and basis at G1.

### The map's scope

Ruled by Emil on 2026-11-22 (rulings 6 and 7). A scope is the list of decisions the people doing the work can make without asking anyone else (`DDD-address-06`). The people are the team that builds and runs the software.

| Decision | Side | Filed act |
|---|---|---|
| How a request will be realised | Inside | o1b |
| Who does the work, a person or a model | Inside | o2b |
| What code and How decisions to write | Inside | o5 |
| What the product runs on | Inside | New |
| How sure the implementation must be | Inside | A How decision |
| Whether a candidate is accepted | Inside | o10 |
| Which dependency to use | Inside | o5 |
| Whether it is ready for users: user acceptance | Inside, by ruling 7 | oR, filed in the PDLC |
| What the product must do | Outside | The What |
| Whether a defect is owed or new | Outside | oC |
| Which work comes first | Outside | The When |
| When a feature is switched on | Outside | o16 |
| How a dependency or the language behaves | World. Nobody inside decides it | None |

Still open, not ruled:

- Who holds acceptance of the plan (filed open item O-8).
- Whether an independent approver who is not the How owner is inside the scope or at its edge.

Proposed by Claude on user acceptance, not ruled. Each is a reading of ruling 10 from the principle:

- A specification is a set of decisions. Every decision it leaves unmade is still made, in the implementation, by whoever does the work. That is the conservation principle.
- User acceptance is the author's verdict on the decisions the implementation made for them. Without it, those decisions are accepted by nobody who holds the expectation, which is escape.
- Who performs it follows from ruling 10: the one who wrote the intent. It is a named holder, not a role in general and not users at large.
- How much there is to accept depends on how many decisions the specification left open, not on whether the change is a feature or a bug.
- When every decision of the What is made before the work, nothing is left for the author to judge, and conformance can be checked mechanically. That is when user acceptance can leave the SDLC.
- The work run should list the decisions it made where the specification was silent, so the author judges a list and does not have to find them by looking.
- A decision the author accepts can then be entered into the What, by a decision anchored to a What element and signed by a human principal, as the What's own rule requires. User acceptance is then how a specification becomes complete.
- With user acceptance inside, the author holds a decision inside the SDLC's scope. That is a cut through the tree.

Withdrawn by Claude on 2026-11-23: that the unit of user acceptance is the release toggle, and that it follows the kind of demand.

### The things, by place

| Place | Thing | Pull on it | Act |
|---|---|---|---|
| Issue | The request | A need arrives | Outside, or oG |
| Issue | The plan | A request with no way to do it | o1b |
| Issue | The allocation | A plan with nobody to do it | o2b |
| Issue | The dispatch | An allocation with no session started | o3 |
| Issue | The run report | Work done that nobody outside can see | o5 |
| Issue | A direction | The session lacks a decision | o6 |
| Issue | The approval | A candidate nobody has accepted | o10 |
| Branch | The charter | A session with no committed starting point | o4 |
| Branch | Code and How decisions | The plan says what should exist, and it does not | o5 |
| Branch | The infrastructure declaration | The plan needs something the platform does not have | o5 |
| Branch | The fast-check result | Code nobody has checked | o7 |
| Candidate | The proposed SHA | Work with nothing put forward | o5 |
| Candidate | The gate result | A SHA with nothing shown about it | o9 |
| Candidate | The agent review result | An approval nobody has verified | o11 |
| Trunk | Main's head | An accepted candidate that trunk lacks | o12 |
| Production | What the product runs on | Trunk declares something not provisioned | New |
| Production | What runs | Trunk is ahead of what runs | o13 |

### Changes this suggests to the filed map

- **o5 is more than one act.** It acts on the code, the run report and the proposed SHA, in three places. It can half-finish.
- **o13 is a tree.** Apply the infrastructure; deploy to the slot; check the slot; swap. Swapping back is the same act in reverse.
- **The plan should live on the branch**, as the charter does, so that it reaches the work run and is versioned.
- **Two pulls have no act.** The plan exists and nothing accepts it: filed open item O-8. Trunk moves while a branch is open, and nothing brings the branch up to date.
- **The axes.** `sdlc.md` §2 has no axis for tolerance, acceptance relation or assurance. "Surface read" lists places, not things. It may carry both ground and acceptance relation.
- **Two pull entries beyond the three filed by kind.** o6, where the What is silent. oG, whose cause is a dependency or the language moving at the edge.

### What shields production

| Shield | Covers | Does not cover |
|---|---|---|
| The flag | Behaviour reaching users | Anything that takes effect at deploy |
| The slot | An app that will not start or run | Resources both slots share |
| A separate environment | Whether the change applies, and whether the app still stands on it | Anything its data does not resemble |
| A rule: each step works with old and new app | Makes the retry cheap again | Nothing, if it is not checked |

- The test for the strict path: does the change act on something that holds what cannot be restored? With event sourcing, a read-model change does not, and a change to the event contract does. Networking takes the strict path because everything reads it.
- What the issue acts on is declared and read by every later act. So a change of that kind can take a stricter path without changing the path for code.
- Slots belong to one platform. The general thing is a second place in production that can be swapped in.

### Verdicts and their order

- The order How, What, When follows from the four states: nothing is observed until production; the What holds expected; release is the one step users cannot be shielded from.
- For a code change, no holder of expected looks before production. o10 is held by whoever owns what the issue acts on.
- User acceptance is only partly observed, because the What owner chooses the input. Full observation begins when the toggle is on.

### Records

- Acts that call an external system, such as posting the run report, record what came back: succeeded, failed or unknown.
- The occurrence record (`sdlc.md` §13) is the SDLC's own audit log. It is used for measurement. It could also be replayed.

## Findings on filed material

- User acceptance in ruling 1 is the filed act oR, "ready for users", and the toggle is o16, which depends on oR. That mapping is Claude's. oR is filed in the PDLC. Ruling 7 puts user acceptance inside the SDLC, so the filed place of oR changes, by supersession.
- `acts.ttl` gives `lc:readsEarlier` only to oG and o11. By `DDD-address-01`, o5 also reads the code that earlier o12 occurrences produced.
- `sdlc.md` §10 already answers who may change the SDLC's own rules: the workflows, the dispatcher, the judging script and the identity map. Such a change is How, one layer up, and it is accepted by the How owner under a stricter rule. So it is inside the scope. Claude had listed it as open without reading §10.
- `sdlc.md` §7 says main deploys to production and names no other environment. A separate environment for some changes extends it.
- `sdlc.md` §7 keeps the toggle's on state outside trunk so that the When owner does not wait on the How owner's gate. That is a filed placement decision, made by who must not wait on whom.
- `how.md` §4.2 already reads an infrastructure declaration as a source of facts. The act map has no act that changes one.
- `sdlc.md` §17 says the ready-for-users verdict reads the telemetry. Whether the What owner also looks at the running change was not found.
- Questions to `sdlc.md`, not findings: whether a plan written as a comment reaches the work run, and how o7's result reaches the next run.

## Already filed, not to be proposed again

- Checks before production run over a copy of the world, and flags and real traffic outperform better staging: `production-as-ground.md` §1, §4 and §7.
- The squash was dropped and main moves by fast-forward only, so the SHA accepted is the SHA that lands.

## Deliverables

1. The session record, with the rulings above in Emil's words and Claude's corrections attributed.
2. Proposals for G1, each with its weakest point first, its falsifier, what it breaks and what it rests on:
   a. the scope of the SDLC map;
   b. the things and places, and the effect on the axes in `sdlc.md` §2;
   c. o5 and o13 taken apart, with new act ids, and the effect on `acts.ttl`, the shapes and the occurrence record;
   d. infrastructure as code in the map, and the deployment pipeline as acts;
   e. the shields, the strict path and the separate environment, with the extension of `sdlc.md` §7 written out;
   f. the findings above.
3. After G1: change `applications/sdlc/` by supersession, and carry one change in the acme shop from the request to release.

## Gates

G1 after deliverable 2. Emil rules each proposal and where it is filed.
G2 after deliverable 3. A pull request against main, with the head to ratify named.

## Out of scope

Upstream canon. The method's own cards, which the other issues change. The PDLC's acts, beyond naming where they meet the SDLC. product-cli and Mantle. The first independent application case is never the worked example and is never named.

---
_Drafted by Claude in the planning project, from Emil's rulings of 20 to 22 November 2026._


---
_Generated by [Claude Code](https://claude.ai/code)_
