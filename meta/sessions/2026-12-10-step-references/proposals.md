# Proposals for G1 — deliverable 3, and two questions from deliverables 1 and 2

Written 2026-12-10 at `3b12e7b`. Nothing in `GOVERNANCE.md` or `core/` is changed before Emil rules. Each proposal is Claude's, `UNVERIFIED — Emil review`.

## Questions, each answerable in a line

| # | Question | Claude's recommendation |
|---|---|---|
| Q-1 | `applications/sdlc/what.md` §1.1, line 53: "Step 1 of the method reads its addresses off the What instead of inventing them." It restates `DDD-dec-41` and `-42`. The What changes only by a decision anchored to a What element, signed by a human principal. Leave it, listed as left (as now), or append a one-sentence note reading it as moves 1 and 2 (field A-4)? | **Leave it.** A note is still a change to the What. It can ride the next decision that changes the What |
| Q-2 | `README.md`'s quick-start paragraph (lines 67 to 71) still says the quick start "runs step 1". `README.md`'s own superseding section covers it, and item 7 was the only `README.md` item in #98. Bring that paragraph in line directly, as exposition, or leave it? | **Bring it in line.** It describes a page that no longer does what it says. One paragraph, exposition, no ruled text |
| Q-3 | Proposals G-1 and G-2 below each change a line of `DDD-dec-81`'s table. File both as one decision that supersedes `DDD-dec-81` in part (items 12 and Maturity), id checked free on every branch at filing (`DDD-dec-126` at arrival)? | **Yes, one decision.** Both are the same kind of change, for the same reason |

## G-1. The roadmap board: one card per move

**Weakest point first.** The four cards will all sit at `[PROPOSED]` for a long time. So the board will answer "how far along is the method?" with "nowhere yet", four times over. It has less resolution than the ten cards had, though the ten never moved either (only step 1's did, and it moved back).

**What `GOVERNANCE.md` says now** (lines 181 to 183, exposition of `DDD-dec-81`, item 12): "The method's roadmap: one card per method step, 1 to 10. A card moves as the step's register moves, from proposed to ruled to reported."

| Option | What the board holds | Weakest point |
|---|---|---|
| **A (recommended)** | One card per move, 1 to 4. A card moves as its move's register moves: `[PROPOSED]` → ruled → reported, or back to `[OPEN]` | Low resolution while everything is `[PROPOSED]` (above) |
| B | One card for the method, the live card | The moves change register one at a time: Emil's G2 ruling on P-10 of #88 rules a move, not the method. One card cannot show that |
| C | One card per move, plus one per group of the act description (A and B) | The groups are not ruled units. Nothing rules a group's register, so two cards would never move |

**Proposed text** for `GOVERNANCE.md`, as a superseding section above "The two boards", the present text staying below it: "The method's roadmap: one card per move of the live card, 1 to 4. A card moves as its move's register moves, from proposed to ruled to reported, or back to open."

**Falsifier.** A ruling that moves the register of something smaller than a move: a field of the act description, or the trace's step 3. If that happens, the board cannot show it, and option C's grain was needed.

**What it breaks.** The board itself, on GitHub Projects. Its ten cards must be replaced by four, and that is an admin act, Emil's. This session cannot read the board (the organisation's project API is outside its access), so what the cards say now is not checked.

## G-2. The maturity trigger: when a move is reported

**Weakest point first.** "Reported" is defined for claims, not for moves. The project instructions use it for step 1 ("If T2b holds, step 1 moves to reported"), and nothing filed says what makes a move reported. And with nothing in the method waiting on T2b (#88, G1 P-7), the first report could be years away, or never come.

**What `GOVERNANCE.md` says now** (line 146, exposition of `DDD-dec-81`'s Maturity row): "`Experimental`, moving to `Incubating` when step 1 is reported."

| Option | Incubating when | Weakest point |
|---|---|---|
| **A (recommended)** | **A move is reported**: it held on a case outside the framework's own data, with a field report that carries the six points Emil ruled at G2 of #88 (P-10) | "Reported" for a move needs defining, and this would define it here. P-10 is recorded in #88's `rulings.md` but not filed: #97 files it |
| B | The first move is ruled, under P-10 | Ruled is not reported. A ruling is Emil's act on evidence. It does not say the move held more than once |
| C | Every move is ruled | It merges maturity into the version's 1.0 condition, which is #97's to restate. The property would then add nothing |

**Proposed text** for `GOVERNANCE.md`'s Maturity row, by a superseding section above "Repository settings": "`Experimental`, moving to `Incubating` when a move of the method is reported: it held on a case outside the framework's own data, per a field report." Option A keeps the original's sense. Step 1 was the one part waiting on an outside case, and a move is now the unit a ruling moves.

**Falsifier.** A move reported under this trigger whose field report a second outside case contradicts, before any other move is reported. The property would then read `Incubating` on one case that did not repeat.

**What it breaks.** The organisation property itself is not touched: it reads `Experimental`, and nothing moves it now. #97's decision must use the same meaning of "reported" for a move, or the two texts disagree. If #97 lands first with a different meaning, G-2 follows it.

## What G1 does not decide

The version rule (`DDD-dec-82`, `README.md:62`, `GOVERNANCE.md:116-119`) is #97's, out of scope here. Items 4, 5, 6 and 8 need no ruling and wait for G1 only because the gate comes first.
