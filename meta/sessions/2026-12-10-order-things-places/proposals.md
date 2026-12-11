# Proposals for G1 — the method's order, things and places

Deliverable 2 of #93. Written 2026-12-10 on #92's branch at `28eeb40` (on #90's at `1c0d31a`, on `main` at `bf563f6`), with canon read at `v5.15.2` (`084bce7`). Nothing here is filed, and nothing under `core/`, `method/`, `applications/` or `README.md` has changed.

Everything below is Claude's, `UNVERIFIED — Emil review`, except where a ruling is cited by its number in `rulings.md` (R-1 to R-4) or a filed claim is cited by id. #92's G1 ruling ("accept all recommendations", 2026-12-10) is read from #92's thread and is not yet on its branch (bootstrap V-5). The issue's "Proposed by Claude, not ruled" list is Claude's, so nothing here builds on it as a ruling.

Every proposal that changes the live card, [`method/make-an-act-map.md`](../../../method/make-an-act-map.md), does it by supersession: a new section that supersedes, where they differ, the lines it names, which stay as written. #91, #92 and #96 amend the same card, so the G2 edits go in new sections only.

**The weakest point of the whole issue: is a place in the address?** The four things the issue says a place fixes (who may change it, who can read it, what is checked when it changes, what changes together) are all members of upstream `term:arrangement`: its ground channels, checks, reviewers and record. `DDD-address-13` (#90, projected) keeps the arrangement out of the address. Yet the acme data's first address axis, `lc:surfaceRead`, is a list of places (F-8). Either a place is part of the arrangement, and the data has an arrangement member in its address, or a place is ground, and the issue's list of what a place fixes is wrong. The data also shows the list is wrong in one row as written: the issue thread is changed by three holders (F-8), so the place does not fix who *may* change it. Q-4 asks which.

## Part A. Questions to settle first

Each can be answered in a line. The recommended answer comes first.

| # | Question | Recommended | What it settles |
|---|---|---|---|
| Q-1 | **The record.** `rulings.md` holds R-1 to R-4 in the issue's wording, which Claude drafted from your rulings of 21, 22 and 24 November, with your words quoted. R-2's "what cannot be restored" is Claude's rewording of "the irreplaceable". Does that wording stand as the record of your rulings? | Yes, as drafted. Give your own words for any that it gets wrong | Whether `DDD-dec-135` can quote the issue's wording as yours |
| Q-2 | **Is the order of R-4 a move?** | **No. It is an entry into move 1**, used when no act can be placed: "start with what we act on, then we can define the ground axes". The four moves keep their number and order. Under `DDD-dec-129` (F-5) no move is added or reordered, so the count for 1.0 does not change | Whether #93 changes the set of moves, which #97 flagged for 1.0 |
| Q-3 | **Is a "thing we act on" what the act's scope holds?** Your sentence says "the change locuses" | **Yes.** A thing we act on is what an act's scope bounds (A-5; `DDD-address-12`). "Change locus" in your sentence is #90's "what we act on", not the data's `lc:changeLocus` (K-3). No new term: the card says "a thing we act on" | Whether the order needs a word the card does not have |
| Q-4 | **Is a place in the address?** (The weakest point.) | **No. A place is part of the arrangement**: where a thing is kept, and so how it reaches an act. What is read is the thing, wherever it is kept. Moving a thing to another place varies the arrangement at a fixed address. The data's `lc:surfaceRead` is then a finding for #95: it is either a stand-in for the thing, or an arrangement member in the address | Whether P-b's place is ground or arrangement, and what the SDLC data's first axis is |
| Q-5 | **Where is the principle of R-2 filed?** | **Option A.** A downstream claim, `DDD-address-19`, projected (P-d), and a successor item to propose it upstream, since nothing in it is particular to software. **Option B.** On the card only, `[PROPOSED]`. **Option C.** Upstream only, as an issue there; nothing filed here | Where the principle lives until the principle repository takes it up. Upstream canon is out of this issue's scope |
| Q-6 | **Is the recorded outcome of an outward act a claim?** `DDD-ground-02` already files "Unknown is never a pass" | **Yes, `DDD-address-20`, projected** (P-e). What it adds to `DDD-ground-02` is that the outcome is recorded where a later act reads it, and that a retry reads the outside thing first unless repeating is within tolerance | Whether R-3 is filed as a claim or only on the card |
| Q-7 | **The sustained example.** | **The acme shop's "realise a change"**, the tree #92 draws (its Q-6). The issue thread is its place with several things; dispatch (o3) and deploy (o13) are its acts on external systems | One example through #90 to #93, as the project instructions ask |

## Part B. The proposals

Each names its weakest point first, then the proposal, what it rests on, its falsifier and what it breaks. Worked lines use the acme shop, which is invented; they are exposition, not evidence. The probe (`probe.py`) reads the data and changes none of it.

### P-a. The order, and its relation to the four moves

**Weakest point.** The stop for taking a thing apart is circular. "Stop when a thing has one pull" needs the pull, and the pull is found by looking at the thing. No mechanical check breaks the circle. The stop is a judgement, like move 4's.

**Proposal.** On Q-2's recommended answer, a new section of the card, "When you cannot place an act", entered from move 1. No new claim.

1. **List the things you act on inside the map's scope.** Each is something an act inside the scope would change: what an act's scope would bound (A-5).
2. **For each thing, name its pull**: the determinable whose gap moves it (`DDD-address-09`). A thing whose pull you cannot name is a finding.
3. **Take a thing apart while its parts have different pulls.** Stop when every part you could split off is moved by the same pull. That is a judgement; write down why you stopped.
4. **Ask the six questions of each thing** (F-4). What an act on it reads to decide, where its tolerance is stated, how sure it must be. The answers give move 1 its ground axes.
5. **Then place the acts** (move 2): for each thing, the act that changes it. A thing with a pull and no act is the edge pass's "expected, with nothing specified", found before any act. Write its pull statement with "none" as its entry act.

The card says which way to use: from an act you can see (the four moves as written), or from what you act on when no act can be placed. Both end in the same map (R-4: "they compliment each other").

**An act that only judges** (K-5). Its thing is the record of the declaration it judged against and the ground reading it judged over (`DDD-dec-52`). The verdict is computed from those, never stored.

**Not carried forward.** The issue's "each pull is the gap between a thing and the one before it" (Claude's). It holds where the specified state sits in a thing of its own, as the plan does for the code. It fails where the expected state sits in a person's head and in no thing. `DDD-address-09`'s gap between two states says it without that limit.

**Worked lines (the acme SDLC, the How owner's scope; Claude's reading of the act labels).**

| Thing we act on | Its pull | The act that changes it |
|---|---|---|
| The plan on the issue | The framed issue's change, specified, against no plan | o1b |
| The code and the How decisions on the session branch | The plan, specified, against the branch, actual | o5 |
| What runs in production | Main's SHA, specified, against the deployed SHA, actual | o13 |
| The infrastructure the code runs on | Not on the data (F-11) | None: a finding for #95 |

**Rests on.** R-4, and your stated order (not ruled). `DDD-address-09`, `-12` (projected). `DDD-dec-128` (A-5, the six questions). `DDD-dec-52`. The edge pass (`DDD-dec-124`, G1 P-4).

**Falsifier.** Two practitioners, at the same scope, who start from the things and from the acts, and reach maps with different ground axes, neither wrong. Then the two ways do not end in the same map, and R-4's "they compliment each other" needs a rule for which map stands.

**What it breaks.** Nothing filed. `DDD-dec-129`'s count of moves is untouched on Q-2's answer. On the other answer (a move 0), the change is MINOR and 1.0 waits on one more move.

### P-b. Place and thing

**Weakest point.** The one at the top of this file. And the data shows a place does not fix who *may* change what it holds: the issue thread is changed by the locus owner, the How owner and the When owner (F-8). What the place fixes is who *can* reach it. Who may is the authority at the act's layer (B-1).

**Proposal.** On Q-4's recommended answer, a card section, `[PROPOSED]`. No new claim.

- **A place is not a thing** (R-1). It holds things. One place can hold several things, each with its own pull.
- **A place is where a thing is kept.** It is part of the arrangement, not of the address (`DDD-address-13`; upstream `term:arrangement`).
- **A place fixes four things for everything in it:**

  | A place fixes | The arrangement member (`term:arrangement`) | Not to be confused with |
  |---|---|---|
  | Who can reach it to change it | Ground channels | Who may change it: the authority (B-1) |
  | Who can read it | Ground channels | Whether it is supplied at the act (the readings check) |
  | What is checked when it changes | Checks, reviewers | The act's acceptance predicate (B-4) |
  | What changes together | Record | What one act changes (A-5) |

- **The readings check** (`DDD-dec-128`). "Fetchable" means the thing has a place the occupant can reach. "Supplied" means the place delivers it at the act. A thing with no place the occupant can reach is "missing".

**Worked lines.** The acme issue thread holds at least seven things (F-8): the framing, the plan, the allocation label, the dispatch, the directions, own-ground issues, scope-cut proposals. They have different pulls and three holders. The place fixes for all of them who can comment, who can read, that no check runs when a comment lands, and that each comment changes alone. "Approve" (o10) is a comment on the same thread, but by the authority profile only a holder of Approve for the locus may make it count.

**Rests on.** R-1. Upstream `term:arrangement` (settled). `DDD-address-13` (projected). `DDD-dec-128`'s readings check.

**Falsifier.** Two acts at one address, the same in all five members, reading the same thing kept in two places, whose outcomes differ past tolerance because of where it was kept, and not because one copy was stale. Then where a thing is kept is ground, and Q-4's answer is wrong.

**What it breaks.** The SDLC data's first axis, `lc:surfaceRead`, on Q-4's answer: an arrangement member in the address, or a stand-in for the thing. A finding for #95, not changed here.

### P-c. The placement rules

**Weakest point.** None of the rules is ruled. Your sentence on "everything as code" is stated, not ruled. And placement is itself a decision. On this framework's own terms it should be a decision anchored to an act, with a principal, before it is a rule of thumb.

**Proposal.** A card section, `[PROPOSED]`, as rules for a placement decision. No new claim.

| # | Rule | What it buys |
|---|---|---|
| 1 | Things changed together live together | One act changes them in one place, so it cannot half-finish |
| 2 | Things changed often live where change is cheap, checked and recoverable | The cost of each change, and the cost of a bad one, stay low |
| 3 | Things read together live together | One reading, one place to reach |

- **The rules can pull apart.** A thing changed often (rule 2) may be changed together with a thing that is hard to change (rule 1). Then the placement is a decision with a cost on either side, and the card says to record it as one (B-2).
- **One act spread over several places can half-finish.** Where rule 1 cannot hold, because two things must live in two places, the act needs a record that says how far it got. That is the outbox (P-d).
- **One place for everything** puts every holder through one path. That is a cut, in #92's sense, and it needs a reason (#96's question).
- **A limiting case.** "Classes that change for the same reason belong together" is software design's rule 1, with the things fixed as code and the place fixed as the class.

**Worked lines.** Emil's ruling of 2026-11-21, that the infrastructure declaration lives in the same repository as the code and changes in the same commit, is rule 1 applied: the code and its infrastructure change together. That ruling is #95's to file.

**Rests on.** Your statement on "everything as code" (not ruled). P-b. Upstream `term:conservation` (settled): a placement moves where the check is paid; it does not remove it.

**Falsifier.** Across cases, things changed together but kept apart, with no half-finished acts and no more cost per change than when kept together. Then rule 1 is a preference, not a consequence.

**What it breaks.** Nothing filed.

### P-d. The principle: keep what cannot be restored small, and only ever add to it

**Weakest point.** Two. First, "cannot be restored" is relative to what is kept: anything can be restored if its history is kept. So the principle reduces to "keep the record from which the rest is restored", and "small" has no measure yet. Second, "only ever add" meets a duty to delete, such as erasing personal data on request. An append-only record cannot obey it as written.

**Proposal.** On Q-5's option A, a new claim, `DDD-address-19`, projected. Its statement:

> Where a thing can be replaced without reading it, because a retained record states what is to stand, the record is the only thing that cannot be restored. Keeping that record small, and only ever adding to it, lets every other act on the thing replace instead of read.

Its region holds the three cases:

| Case | What becomes replaceable or repeatable | The record that cannot be restored |
|---|---|---|
| Infrastructure as code | Running infrastructure | The declaration |
| Event sourcing | Stored state | The event log |
| Outbox | The sending of a message | The outbox record |

And it says:

- **It rests on `DDD-address-12`** (F-6). An act may replace without reading when the tolerance is stated elsewhere. The record is the "elsewhere".
- **Arithmetic and modelling, apart.** That stored state is a fold over its event log is an identity, true by construction. It is not evidence. The modelling claim is that keeping the record small and append-only lowers the cost and the escapes of acts on the thing.
- **The danger relocates** (`term:conservation`). It moves to the record's shape: an event kept for ever must still be read years later (Q31, raw against mapped events, F-3).
- **Two dangers, kept apart.** A thing everything reads is a danger of place (P-b). A thing that no declaration can restore is a danger of record. A SQL schema change is both, which is why it is the most dangerous deployment.
- **Not filed again.** "A record that no act is pulled by changes nothing" is `DDD-delivery-01` (upstream, projected). The audit log is #94's.

**Rests on.** R-2. `DDD-address-12` (projected). Q31 of the holding note (F-3). Upstream `term:conservation` (settled), `term:store` (settled).

**Falsifier.** A case where acts on a thing kept by this principle escape more, or cost more per change, than acts that change the same thing in place: for example, event-schema upcasting that fails more often than the schema migrations it replaced. Or a thing whose record is small and append-only and that still cannot be replaced without reading.

**What it breaks.** Nothing filed. The SDLC data, which holds no act on infrastructure and no outbox (F-11): a finding for #95.

### P-e. Recording the outcome of an act on an external system

**Weakest point.** The outcome is not unknown. The world rendered it (`term:outcome`). What is unknown is our reading of it. So "unknown" is a value of the record, not of the outcome, and the claim must say so, or it reads as a third outcome in the world.

**Proposal.** On Q-6's recommended answer, a new claim, `DDD-address-20`, projected. Its statement:

> An act on a thing outside the map's scope records what came back, as succeeded, failed or unknown, where a later act reads it. A later act that may repeat it reads that record, and reads the outside thing as it stands before acting again, unless acting twice is within tolerance.

Its region says:

- **Unknown is a value** (R-3). It is recorded, never defaulted to succeeded or failed. "Unknown is never a pass" is already `DDD-ground-02`, and is not filed again.
- **A record that cannot tell "done" from "never reached"** is upstream's presumed discharge (`term:presumed-discharge`, draft at the pin; F-7).
- **The retry is an act** (K-4). By `DDD-address-12` it reads the thing as it stands, unless the tolerance is stated elsewhere. An outside call that is safe to repeat is one way the tolerance is stated elsewhere. Without it, the retry reads first.
- **Open until read.** An act whose outcome came back unknown is not closed for the arrangement (`term:closure`: the relevant ground is not observable) until a later act reads the outside thing. That is the issue's "open act", in canon's words (F-2).
- **The outbox is the same record** (P-d). It holds what is to be sent before the send, and what came back after.

On the card, B-8 (occurrences) gains: for an act on something outside the scope, what came back, with unknown as a value.

**Worked lines.** In the acme record, dispatch (o3) starts a session in another system and records "done"; deploy (o13) records "passed" (F-10). Neither could record unknown: the vocabulary has no such value. A dispatch whose call timed out would be recorded "done" or not at all, and the How owner could not tell whether to dispatch again.

**Rests on.** R-3, and your statement on retries (not ruled). `DDD-ground-02` (upstream, projected). `DDD-address-12` (projected). Upstream `term:outcome`, `term:closure` (settled) and `term:presumed-discharge` (draft).

**Falsifier.** Across cases, outward acts whose outcome is not recorded, or recorded without unknown, that lose or double their effect no more often than outward acts recorded this way.

**What it breaks.** The acme outcome vocabulary, `lc:Verdict`, which has no unknown and is named "verdict" for an outcome (F-10). A finding for #95, not changed here.

### P-f. Filing and the card, at G2

- **`DDD-dec-135`** files the G1 rulings, with `basedOn` for each claim and decision it rests on. The id was allocated by the project's coordinator and is checked again on every branch of both repositories at filing.
- **`DDD-address-19`** (P-d) and **`DDD-address-20`** (P-e), projected, on Q-5 and Q-6. The coordinator allocated both after this session's bootstrap (`DDD-address-12` to `-18` taken elsewhere).
- **The live card** gains a superseding section, "Amended `[PROPOSED]`: things, places and records", naming the lines it supersedes: move 1's act (the entry), B-8's row, and the readings check's "fetchable". New sections: "When you cannot place an act" (P-a), "Places" (P-b, P-c), "What cannot be restored" (P-d), "Acts on outside systems" (P-e). The canon table gains `DDD-address-19` and `-20`. No line filed by `DDD-dec-124`, `-128` or `-134` is reworded.
- **The worked example.** "Realise a change", carried through each new section with the lines above. Data under `applications/` is read and not changed. Its findings (F-8 to F-11) go to #95.
- **T2b.** `DDD-dec-130` seals after #90 to #93 land. Nothing here changes what a fixed T2b prediction needs from the map, as far as the session can see. That is checked again at G2.
- **Successor items.** The principle upstream (Q-5, option A). The plugin re-pin at the next method release (`DDD-dec-121`), as #90 recorded.

**Order of landing.** This branch sits on #92's (PR #126), which sits on #90's (PR #112). It is rebased onto `main` once both land, and again if #91 lands first.

## Part C. What G1 is asked to rule

| Item | Recommended |
|---|---|
| Q-1 to Q-7 | The recommended answer of each |
| P-a | As proposed, on the card |
| P-b, P-c | As proposed, on the card |
| P-d | As proposed, filed as `DDD-address-19` (Q-5, option A) |
| P-e | As proposed, filed as `DDD-address-20` |
| P-f | As proposed, with the filing ids checked at filing |
