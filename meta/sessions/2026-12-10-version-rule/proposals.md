# Proposals — the version rule without ten steps (G1)

Step 1 of #97. Claude proposes; Emil rules. Nothing here is filed. Every proposal names its weakest
point first, gives a falsifier and what it breaks, and says which ruling it rests on, or that it
rests on none. Reasoning Emil has not confirmed is marked `UNVERIFIED — Emil review`.

Read at `main` `bf563f6`, pin `v5.15.2`.

## The ground, briefly

| Source | What it fixes |
|---|---|
| `DDD-dec-75` | The version is the method's. A claim's status or an upstream pin moves no number by itself |
| `DDD-dec-82` | SemVer, mapped. Below 1.0 "until all ten steps are ruled". MINOR for a step card added or a register moved. PATCH for editorial. MAJOR from 1.0 for a ruled step superseded incompatibly |
| `DDD-dec-124` | The method is one card, four moves, every one `[PROPOSED]`. Steps 2 to 10 are group B of the act description. It left `DDD-dec-82`'s mapping unchanged and listed it as break B-3 |
| #88 G2, P-10 (`2026-11-20-method-as-act-map/rulings.md`) | A ruling that moves a move to ruled cites a field report from a case outside the framework's own data, with the six points of that session's `proposals-2.md`. Filed by the decision of draft D-3, which is this issue |
| `DDD-dec-111` | A decision's `basedOn` resolves to a claim, a decision, an upstream pin or a term. An issue resolves to none of them |
| `v0.8.0` | Cut under `DDD-dec-82` as it stands (Round 30 of #74: a ruled step superseded incompatibly is MINOR below 1.0) |

**The break.** `DDD-dec-82` counts steps, and there are no steps. Its 1.0 condition names nothing.
Its MINOR row names units ("a step card", "a step's register") that now map onto three different
things: a move, a card, and a field of the act description. Each release since `DDD-dec-124` has
needed a ruling to say which row applies.

---

## P-1. The mapping, over moves, cards and the act description

**Weakest point.** The test below asks whether a map made under the earlier release still passes
the new one. The repository holds one map made by the four moves, the worked example on the
lifecycle data, and Claude made it. So in practice the test is a judgement on the card's text, not
a check run on maps. The exit check of move 1 is itself partly a judgement ("whether the list is
complete").

**The test.** Ask of each change: would a map made and checked under the previous release still
pass every exit check of this one?

- No: the change is incompatible. MINOR below 1.0, MAJOR from 1.0.
- Yes, but what a practitioner does, fills in or is checked against has changed: MINOR.
- Nothing a practitioner does, fills in or is checked against has changed: PATCH.

**The table.** It is the test applied to the units the issue names.

| Change | Below 1.0 | From 1.0 |
|---|---|---|
| A move added, removed or reordered on the live card | MINOR | MAJOR |
| A ruled move superseded incompatibly | MINOR | MAJOR |
| A move's register moves, in either direction | MINOR | MINOR |
| A card made live, or made not live | MINOR | MINOR, unless it removes a move (first row) |
| A group A field added or removed, or its check tightened | MINOR | MAJOR |
| A group A field's check loosened | MINOR | MINOR |
| A group B field added, removed or changed | MINOR | MINOR |
| A move's exit check tightened (it rejects a map it accepted) | MINOR | MAJOR |
| A move's exit check loosened | MINOR | MINOR |
| Editorial: wording that changes nothing a practitioner does, fills in or is checked against; links; tooling; the worked example | PATCH | PATCH |

Group B is filled when known (`DDD-dec-124`, Q-6), so a map without a group B field still passes.
That is why group B never moves MAJOR. Group A is what move 2 needs, so adding to it is
incompatible.

`DDD-dec-75` stands unchanged. A claim's status change or a pin advance moves a number only through
a row above, by moving a move's register.

**Falsifier.** Two readers, applying the test and the table without conferring, put the same
landed change in different rows. Or a change booked PATCH turns out, in a field report, to have
changed what a practitioner does at a move.

**What it breaks.** The table. Releases would go back to a ruling per release on which row applies,
as `v0.8.0`'s did at Round 30.

**Rests on.** `DDD-dec-82`'s shape (SemVer; MINOR for content, PATCH for editorial, MAJOR from 1.0
for incompatible supersession), and `DDD-dec-124`'s units. The test, and every row's placement, rest
on no ruling. `UNVERIFIED — Emil review`: that the worked example is editorial; that a move's
register can move "back" (whether a move has a register after ruled, such as reported, is not ruled,
and the table does not depend on it).

---

## P-2. What 1.0 means

**Weakest point (of A, recommended).** The set of moves is itself `[PROPOSED]`. #93 proposes a
different order, so "every move" names a set that can still change. And under P-10 each move waits
for its own field case, so 1.0 waits on the slowest.

| Option | 1.0 is reached when | For | Against |
|---|---|---|---|
| **A (recommended)** | Every move on the live card is ruled, each by a ruling filed under the P-10 rule. Counted at the release; once cut, 1.0 is not withdrawn, and a move added later is MAJOR (P-1) | Keeps `DDD-dec-82`'s form ("1.0 when all the units are ruled") with the unit corrected. Each ruled move points at a case | Slow. The count can change under it |
| B | The principal declares it, in the release's decision. No count | Fast. No count to break | Nothing a reader can check. Ready by fiat, which `DDD-dec-74` exists to prevent |
| C | Every move is reported: the claims each rests on have met their tests | Strongest | Ties the version to claim tests again. That is the coupling `DDD-dec-124` (P-7) undid and P-10 rejected as option B |

**Falsifier (A).** 1.0 is cut, and the first independent field report after it finds a move that
cannot be run as its card says.

**What it breaks.** The meaning of 1.0 as "the moves are settled". The front door's version line.
The plugin's version, which is the pin without its `v` (`DDD-dec-121`), would carry the same 1.0;
the plugin's files are not touched here.

**Rests on.** None ruled for the 1.0 condition itself. A's form follows `DDD-dec-82`; A's evidence
follows the P-10 ruling.

**Not proposed.** Whether 1.0 also lifts "ready to try (preview)" (`DDD-dec-74`) and
`prerelease: true` in the descriptors. Claude reads them as separate: 1.0 says the moves are ruled,
and readiness is its own ruling. `UNVERIFIED — Emil review` (Q-5).

---

## P-3. Where the P-10 ruling is filed

**Weakest point.** One decision then carries two rules: the version mapping, and what a ruling that
moves a move cites. A later change to either supersedes the decision in part.

**Proposal.** File P-10 in the same decision as P-1 and P-2, verbatim from `rulings.md` (#88, G2),
with its six points restated in the resolution. The decision's statement gets one sentence for it.

**Alternative.** Two decisions, one for the version rule and one for P-10, each superseded on its
own. This departs from the ruling's words ("name it in draft D-3 as part of what that decision
files"), so Claude does not recommend it without Emil saying so.

**Falsifier.** A later change to one rule cannot be filed without superseding the other in part.

**What it breaks.** Only the filing layout. Neither rule changes.

**Rests on.** The P-10 ruling at #88's G2, which names this decision as where it is filed.

---

## P-4. How a ruling's `basedOn` shows the field report

The P-10 aim, in `proposals-2.md`: the ruling says what it rests on "so the gap shows when it is
missing". But `DDD-dec-111` lets `basedOn` name only a claim, a decision, a pin or a term. A field
report is an issue, so it cannot be a `basedOn` entry as things stand.

**Weakest point (of B, recommended).** It adds one decision per field report. The graph grows a node
whose only job is to say "this case counts", and a thin acceptance would still let a thin ruling
through.

| Option | How the edge is made | For | Against |
|---|---|---|---|
| A | The report is committed verbatim under `meta/field-reports/`. The ruling's `made:` names its path. `basedOn` names this decision and the move's claims. A later check could look for the path | No new decisions, no tool change | The edge is prose. Until a check exists, a ruling with no report passes every gate |
| **B (recommended)** | The principal's acceptance of a report is a decision: "field report #N counts as a case outside the framework's own data, for move k, at card commit c", with the six points answered in its resolution and the report committed verbatim beside it. The ruling that moves the move names that decision in `basedOn` | The edge is in the graph and checked by `DDD-dec-111` today, with no tool change. The judgement P-10's point 1 needs ("outside the framework's own data") gets an accountable principal | One decision per report |
| C | `DDD-dec-111` amended, so `basedOn` may name `field-report:#N`, with both checkers and their fixtures | One node, one edge | Changes a ruled decision and two checkers for one edge kind. Resolving an issue needs the network |

**Falsifier.** A move is ruled, and from the ruling alone a reader cannot reach the case it rests on:
the report, the card commit it ran, and the six points.

**What it breaks.** P-10's purpose. And P-2's option A, whose 1.0 counts rulings that rest on cases.

**Rests on.** The P-10 ruling, for what is cited. `DDD-dec-111`, for what `basedOn` may name. The
choice among A, B and C rests on no ruling. Confidentiality: a committed report follows the
template's rule (no customer-identifying material). Phoenix's report, if it is the first case, is
committed only in that form.

---

## P-5. How the decision stands to earlier ones

**Weakest point.** "Supersedes in part" is a reading of which parts of `DDD-dec-82` survive. The
`supersedes` field cannot say it, so a reader has to read the resolution.

| Decision | Under the new one |
|---|---|
| `DDD-dec-82` | **Superseded in part**: its 1.0 condition and its table. Its SemVer basis, `v0.5.0` as the first release, and the 4.x headings kept as history all stand. Not by the `supersedes` field, because it is not wholly replaced, as `DDD-dec-124` did for `DDD-dec-122` |
| `DDD-dec-75` | Stands, unchanged |
| `DDD-dec-74` | Stands. "Ready to try (preview)" is not touched (P-2, Q-5) |
| `DDD-dec-121` | Stands. The plugin's files are out of scope |
| Releases `v0.5.0` to `v0.8.0` | Stand. Nothing is re-classified |

**Falsifier.** A reader of `DDD-dec-82` alone, without the new decision, applies its ten-step count
to a release after it.

**What it breaks.** Only the reading of `DDD-dec-82`. Hence the superseding sections in P-6.

**Rests on.** `DDD-dec-124`'s own practice of partial supersession, and its breaks list (B-3).

---

## P-6. The three texts

**Weakest point.** Superseding sections leave the old rule on the page below them, so a reader who
skips the first lines still reads "ten steps".

**Proposal.** At step 2, `README.md`, `GOVERNANCE.md` ("Releases") and `method/README.md` each get a
superseding section above the old rule, naming the new decision. Nothing below it is reworded.
`method/README.md` line 22 ("waits on its own decision") is covered by its section. `CHANGELOG.md`
is generated (`DDD-dec-104`) and is not edited.

**Falsifier.** A reader of any of the three texts takes the ten-step rule as live.

**What it breaks.** The front door's statement of the version rule.

**Rests on.** The issue's deliverable 2 ("brought in line by superseding section"), and
`DDD-dec-124`'s P-8 practice.

---

## For Emil at G1

| # | Question | Claude recommends |
|---|---|---|
| Q-1 | The mapping: the test and the table of P-1, with the worked example as editorial? | As proposed |
| Q-2 | 1.0: option A, B or C of P-2? | A |
| Q-3 | P-10 filed in the same decision, as your G2 ruling says? | Yes |
| Q-4 | The field report's edge: option A, B or C of P-4? | B |
| Q-5 | Does 1.0 also lift "ready to try (preview)", or is that its own ruling? | Its own ruling |
| Q-6 | P-5 and P-6, the relations and the three texts, as proposed? | As proposed |

After G1, step 2 files the decision with an id checked free on every branch of both repositories,
then writes the three superseding sections and runs the whole `validate` workflow, and stops at G2.
