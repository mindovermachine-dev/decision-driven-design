The four moves start by placing an act. The trial of 2026-11-21 and 2026-11-22 found a different order that reproduces a filed map: scope, then the things we act on, then the pull on each, then the acts. It also found that where a thing is kept is a design decision of its own, and that several familiar practices are one principle. This issue files what was ruled and proposes the rest.

Scope: the method. What this means for the SDLC map is in the issue "The SDLC as we see it". The audit log and the event source have their own issue, "The audit log and the event source".

Depends on #90 and #92. It bears on #88, which has the practitioner start from an act or a decision they can see. Base when written: main at `1ecf914`, upstream pinned at v5.15.2 (`084bce7`). Check both.

## Update, 2026-11-24

#88 has landed as #89 (`DDD-dec-124`), and main is at `e334ec1`. The method's live card is `method/make-an-act-map.md`. The numbered step cards are no longer live. Where this issue says step 1's card or the method's cards, read the live card. The last decision on main is `DDD-dec-124`. By the G2 ruling on P-10 of that session, a move leaves `[PROPOSED]` only on a field report from a case outside the framework's own data. The trial behind this issue used the framework's own data.

The live card now has an edge pass inside move 4, because a trace that starts from acts finds only the pulls that already have an act. Compare the order proposed here with it.

## Ruled before this issue was opened (Emil, 2026-11-21 and 2026-11-22)

1. A place is not a thing. "The issue is multiple things": one place can hold several things we act on, each with its own pull.
2. Infrastructure as code and event sourcing are one principle: keep what cannot be restored small, and only ever add to it. "We also do it for sending messages out of the system. The outbox pattern is the same."
3. "Unknown is a value and it's an important distinction to make." An act on an external system records what came back as succeeded, failed or unknown.
4. Added 2026-11-24, after `DDD-dec-124` landed. The order of 2026-11-21 and the four moves are both true. Emil's words: "the ruling on the 21st is a precursor to the other - if we cant find our where to place our acts start with what we act on then we can define the ground axes. they compliment each other".

## Stated by Emil, not ruled

- The order: "identify the change locuses and the determination pull for those and place the acts".
- Where we place a thing is important as well. "Everything as code is an example of us wanting to have the things we change often to live together."
- What is usually missing: when we call an external system to do something, we keep no record of whether it succeeded, so we do not know whether to retry the act at a later stage.

## Proposed by Claude, not ruled

Each needs its weakest point, falsifier and basis at G1.

### The order

- Reading of ruling 4, by Claude: the order of the 21st does not replace the four moves and needs no change to their order. It is what a practitioner does first when no act can be placed. The things we act on give the ground axes for move 1, and then acts can be placed in move 2.
- Withdrawn by Claude on 2026-11-24: that this order replaces the four moves, and that it is a way of doing move 4.
- Scope, the things we act on, the pull on each, then the acts. Each pull is the gap between a thing and the one before it.
- Stop taking a thing apart when it has one pull. Weakest point: this is circular, since the pull is found by looking at the thing.
- An act that only judges leaves a record, and the record is the thing it acts on.
- The order finds pulls that have no act. #88 raises the same gap from the other side: starting from acts finds only the pulls that already have one.

### Place

- A place fixes four things for everything in it: who may change it, who can read it, what is checked when it changes, and what changes together.
- Two rules that can pull apart: things changed together live together; things changed often live where change is cheap, checked and recoverable. A third reason to share a place is that things must be read together.
- One act spread over several places can half-finish.
- "Fetchable", in the readings check, means the thing has a place the occupant can reach.
- Putting everything in one place puts every holder through one path. That is a cut, and it needs a reason.

### The principle

- Three cases:

  | Case | What becomes replaceable or repeatable | Where the decision is kept |
  |---|---|---|
  | Infrastructure as code | Running infrastructure | The declaration |
  | Event sourcing | Stored state | The event log |
  | Outbox | The sending of a message | The outbox record |

- It rests on the ruling of 2026-11-20: we may replace without reading when the tolerance is stated elsewhere.
- The danger does not vanish. It relocates to the shape of the record: an event kept forever must still be read years later.
- Two dangers are separate: a thing everything reads, and a thing that holds what no declaration can restore.
- A retry after unknown may act twice, so an act on an external system must be safe to repeat.
- An outward call with no recorded outcome is an open act, in the sense of the ruling of 2026-10-05.
- A record that no act is pulled by changes nothing.

## Already filed, not to be proposed again

- Filing is not encoding, and a record counts only to the extent it is delivered at an act: upstream `DDD-delivery-01`, projected.
- "Unknown is never a pass": upstream `DDD-ground-02`, projected.
- A pull with no state to point at is not demand: Emil's ruling of 2026-11-18, recorded for #81.
- Classes that change for the same reason belong together is a rule of software design. It is the first placement rule with the things fixed as code.

## Deliverables

1. The session record, with the rulings above in Emil's words and Claude's corrections attributed.
2. Proposals for G1, each with its weakest point first, its falsifier, what it breaks and what it rests on:
   a. the method's order, and its relation to the four moves of #88;
   b. place and thing, and what a place fixes;
   c. the placement rules;
   d. the principle, its cases, and where it is filed;
   e. recording the outcome of an act on an external system.
3. After G1: file the claims and change the cards by supersession. Carry one sustained example through every part.

## Gates

G1 after deliverable 2. Emil rules each proposal and where it is filed.
G2 after deliverable 3. A pull request against main, with the head to ratify named.

## Out of scope

Upstream canon. Any change to the SDLC map. The audit log and the event source. product-cli, Varve and Mantle. The first independent application case is never the worked example and is never named.

---
_Drafted by Claude in the planning project, from Emil's rulings of 20 to 22 November 2026._


---
_Generated by [Claude Code](https://claude.ai/code)_
