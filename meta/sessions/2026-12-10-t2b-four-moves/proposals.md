# Proposals for G1 — T2b's pre-registration carries the four moves

Deliverable 1 of issue #99. Everything here is Claude's and `[PROPOSED]`, except what is quoted as
ruled. Reasoning Emil has not confirmed is `UNVERIFIED — Emil review` throughout. Nothing is filed.

## The headline, weakest point first

**On a map made by the four moves as the card stands, most of the fixed pre-registration cannot be
evaluated.** P-7's own falsifier fires, in the weak form it allowed for.

The card asks for group A, and group B "when you know it" (G1 Q-6, fewest first). Group A holds
act sites, their addresses and their dependencies. The fixed predictions need more:

- occurrences with their time index (old step 9, B-8);
- the derivation record (old step 8, B-7);
- decisions with their predicates (old step 3, B-2);
- composite acts placed as sites, which no move asks for.

Of the seven predictions the fixed §5 makes for T2b's case (T2 and T3), **one** can be evaluated on
group A alone, and only at the grain where it cannot fail (row E-1 below). With group B filled,
four are evaluable and a fifth is conditional on the scope. The two layer predictions still cannot be evaluated unless the map
holds composite acts, which is the failure P-7 named as likeliest.

The rescue proposed below (T-9, T-10) adds evaluation work the method does not ask for. That is the
weakest point of this whole deliverable. T2b would then test the address claims on a map made by
the four moves **plus** an evaluation pass, and the pre-registration must say so. Whether that is
acceptable, or whether the card should be changed first (#92 is where composites belong), is
Q-2 below.

## Part A. Questions, each answerable in a line

| # | Question | Claude's recommendation | What turns on it |
|---|---|---|---|
| Q-1 | **Which case is T2b?** `DDD-dec-38` names the first independent application case. The T2b design prompt of 2026-10-26 records a direction to run T2b on a Varve slice instead, and calls that slice "the second internal test", not the external one. That direction was never filed: the design session stopped at Gate 0, and `DDD-dec-41` went to the What session. P-10 point 1 excludes "Varve's slice as Claude mapped it". Is T2b's case still the one `DDD-dec-38` names? | Yes, unless you rule otherwise. If T2b runs on a Varve slice, it cannot be the P-10 case for the moves, and G2 of #88's "T2b can be the first such case" lapses | Whether T2b's field report can move any move's register. Whether the T2b design session's charter needs superseding before it resumes |
| Q-2 | **Evaluation beyond the card.** Do T-9 and T-10 (Part C) go into the pre-registration as an evaluation pass, or does the card change first, through #92, so that the moves themselves place composite acts and keep the records? | Both, in order: register T-9 and T-10 now as evaluation items; let #92 decide whether the card absorbs them. If it does before sealing, they become checks rather than extra work | Whether P-7's "on a map made by the four moves" stays literally true |
| Q-3 | **When to seal.** Before or after #90 to #93 land (P-15) | After #90 to #93 are ruled at G1 and landed, at the card's commit then | Which card T2b runs, and so which card its field report can support |

## Part B. The fixed predictions, read on a map made by the four moves

The exit for this deliverable: each prediction of the fixed pre-registration is shown evaluable on
a map made by the four moves, or named not evaluable. Three readings are given for each: group A
only; group A and B; and with T-9 and T-10.

The T1 column is not T2b's: it is the date validator, analytic, and held at the dry run with
correction E-1. It is not read again here.

### The predictions (fixed §5)

| Row | Case | Prediction, as fixed | Group A only | With group B | With T-9 and T-10 |
|---|---|---|---|---|---|
| E-1 | T2 | Address: every act occurrence gets exactly one address. *Empirical* | At site grain only. There A-4's check ("one address per act site") enforces it, so it cannot surprise: analytic at that grain | Evaluable at occurrence grain, from B-8 | Evaluable |
| E-2 | T2 | Layer: at least one seam decision would be unanchored under plain D and is anchored by the layer. *Empirical* | **Not evaluable.** No move places a composite act or a seam decision | **Not evaluable** unless a seam decision happens to be placed. B-2 holds predicates, but a seam needs its composite on the map | Evaluable. Read "unanchored" as "ambiguously anchored", under correction E-1 (accepted, landing G1 ruling 7), not by editing |
| E-3 | T2 | Layer: at least one component is pulled by two or more occurrences, and its fan-out is computable forward from the derivation record. *Empirical* | **Not evaluable.** The derivation record is B-7 | Evaluable if B-7 is filled. The card's worked example leaves it empty | Evaluable |
| E-4 | T2 | Time: at least two dependent acts share an address and are separated only by time. *Empirical* | **Not evaluable.** At site grain this is a dependency from a site to itself (the trace allows loops). "Separated only by time" needs occurrences | Evaluable from B-8 | Evaluable |
| E-5 | T3 | Address: the sign-off's address is declarable but low-information. *Empirical* | Evaluable **only if** move 1 puts the sign-off inside the scope. If it is outside, the sign-off is at the edge and has no address on this map. "Low-information" has no stated measure | As group A | Evaluable, with T-11's rule for scope and a stated reading of "low-information" (T-11) |
| E-6 | T3 | Layer: sign-off sits at the slice's parent layer, above the acts it approves. *Empirical* | **Not evaluable**, as E-2 | **Not evaluable**, as E-2 | Evaluable |
| E-7 | T3 | Time: successive sign-offs share one address and are distinguished by time. A ground shift shows as a behaviour change along time only if readings are recorded. *Empirical* | **Not evaluable** | Evaluable if B-8 holds two or more sign-offs and the readings are retained (`DDD-dec-52`) | Evaluable if the run has two sign-offs. A run with one is a case limit, named in advance, not a pass |
| E-8 | — | Retired candidate C fails K1 on T2 wherever an act resolves two or more decisions. *On record, not under test* | Not evaluable | Evaluable from B-2 | Evaluable |

**Count.** Group A alone: one of seven, at a grain where it is analytic. With group B: four of
seven (E-1, E-3, E-4, E-7), and E-5 conditionally. With T-9 to T-11: all seven, E-5 and E-7
conditional on the case.

### The falsifiers (fixed §6)

| Row | Falsifier, as fixed | What on the map would fire it | Needs |
|---|---|---|---|
| X-1 | An act whose governing set cannot be computed from its address plus the decision predicates, without verdict content | An act site whose governing set needs a verdict's content. The verdict-triggered item (landing G2 ruling 5) is its pressure case | A-4, B-2 |
| X-2 | Two occupants at one address that must declare different ground axes | Two occupancy records at one site whose occupants read different axes | B-5, with two occupants in the run |
| X-3 | The same act landing on two addresses through mapping choice alone, within one ruled decomposition | Two practitioners (T-3), or one practitioner's two passes, placing one act at two addresses | Group A. **Caution:** the trace's last bullet, on splitting an act in a wider map, is still `UNVERIFIED` (G2 of #88, L-2). If it is wrong, the card's own instruction could fire this falsifier. The field report must say whether any split followed that bullet |
| X-4 | Two dependent acts whose order cannot be recovered from the record | Two occurrences with a dependency and no recoverable order | B-8 |
| X-5 | A seam decision that anchors at no layer even with the layer path | A placed seam decision whose predicate matches no composite site | T-9 |
| X-6 | A component change whose affected occurrences cannot be computed forward from the derivation record | A component changed during the run whose pulling occurrences the record cannot list | B-7, and a component change in the run |
| X-7 | Two occurrences at the same ground position whose behaviour is incomparable across parents | Two such occurrences whose behaviour cannot be read on one scale | B-8, B-9, and a working reading of behaviour. The behaviour term is unfiled (upstream S-4). The pre-registration must state the reading it uses (T-11), or name X-7 not evaluable |

## Part C. The T-items, as they would be registered

### Proposals

#### P-11. T-1 and T-3 to T-6 stand as text, each with its reading under `DDD-dec-124`

**Weakest point.** "Stand as written" (G1 P-7) and "read differently" pull against each other. T-1
says the map is "built in the five parts". The moves do not build in parts. T-3 says "the
procedure", which is superseded. Reading them under `DDD-dec-124` is the same move `effects.md`
made for R-6's "tree of occurrences", and it can look like rewriting by reading (P-7's own weakest
point).

| Item | As registered on 2026-11-18 | Read under `DDD-dec-124` |
|---|---|---|
| T-1 | The map is built in the five parts: scope, act sites, layers, dependencies and the index. Each falsifier limb of `DDD-address-06` is searched for, the fourth among them | The finished map **holds** the five parts. Move 1 gives the scope, move 2 the sites, move 3 the dependencies and index rows. **Layers come only from T-9.** All four limbs are searched for |
| T-3 | Two practitioners, if available, run the procedure without conferring; their entry acts are compared | They run moves 1 to 3 from the same placed act, without conferring. `DDD-address-09`'s note already reads its test this way |
| T-4 | The axis kinds are read on is declared before the first kind is read. No kind is assigned by its source | Unchanged. Move 1 declares the kind axis, starting from built or not built |
| T-5 | "Actual" is never filled. A gap that needs a fifth state is a finding | Unchanged |
| T-6 | The pre-registration states which version of the card produced the map, by commit | "The card" is `method/make-an-act-map.md`, at the commit P-15 fixes |

**Falsifier.** A T-item whose reading under `DDD-dec-124` asks something its 2026-11-18 text
forbids. **Breaks:** nothing filed.

#### P-12. T-2 superseded; T-7 and T-8 written out

**Weakest point.** T-2 checked "every field of every pull statement". The pull statement's form
sits on a card that is not live (#90, defect 1). Until #90 lands, the item points at a not-live
card.

| Item | Text for `prereg-t2b.md` |
|---|---|
| T-2 | **Superseded** by #88 G1 P-2, P-3 and Q-2 (`DDD-dec-124`). Kept on record as registered on 2026-11-18. In its place: from each placed act, the trace is run. Every reading is recorded as inside (naming the act), edge (with a pull statement) or unknown (a finding). Each pull statement is written in the form the live card names at the sealed commit, and each of its fields passes or fails its check, recorded per field |
| T-7 | Group A is filled for every placed act, and each field's check is recorded as pass or fail. Any pull that could be found only by using a group B field is recorded, naming the field. **The record for T-7 is committed when the trace closes, before T-10's evaluation pass begins**, so that filling group B for evaluation cannot hide a pull that needed it |
| T-8 | After the trace closes for a scope, the edge pass is run (G1 P-4, option A). Every state that crosses the edge is listed, in or out. For each, who outside is waiting on it and what they expect is recorded. An expected state no act inside reads gets a pull statement with "none" as its entry act. **The number of pulls the edge pass finds that the trace did not is recorded.** Zero is the card's falsifier for the edge pass, and is reported, not hidden |

**Falsifier.** A pull found only after group B was filled, with no T-7 record committed before it.
**Breaks:** nothing filed. #90's resolution of defect 1 changes where T-2's form lives.

#### P-13. Three new items so that the fixed predictions can be evaluated

**Weakest point.** These are evaluation work beyond the card. With them, T2b tests the address
claims on a map made by the four moves and an evaluation pass. A finding that the moves alone
never place composites is itself evidence about the method, and must not be lost by T-9
supplying them.

| Item | Text for `prereg-t2b.md` | Makes evaluable |
|---|---|---|
| T-9 | **Composites and seams.** First, the map as the moves left it is recorded: does it hold any composite act as a site, or any seam decision? That record is a finding about the method, for #92. Then each composite act named in any layer path is placed as a site, and each decision on how a composite's parts coordinate that the holders name is placed with its predicate (B-2) | E-2, E-6, X-5 |
| T-10 | **The records beside the map, for evaluation.** After T-7's record is committed: B-2 (decisions and predicates), B-5 (occupancy), B-7 (derivation) and B-8 (occurrences with their time index) are kept for the whole run. Verdicts are recorded as the declaration and the reading they were computed over (`DDD-dec-52`) | E-1, E-3, E-4, E-7, E-8, X-1, X-2, X-4, X-6 |
| T-11 | **Readings fixed before the map.** (a) If move 1 puts the sign-off outside the scope, T3's predictions are read on the wider map that move 4's third loop makes, and that map is made. (b) "Low-information" for E-5 is stated as a measure before sealing, or E-5 is named not evaluable. (c) The working reading of behaviour for X-7 is stated, pending upstream S-4, or X-7 is named not evaluable. (d) E-7 needs two sign-offs in the run; with one, it is reported as not evaluated | E-5, E-7, X-7 |

All three are `UNVERIFIED — Emil review`. T-11 (a) carries a choice made before the case is seen,
so that the scope cannot be drawn afterwards to pass or dodge T3.

**Falsifier.** A fixed prediction still not evaluable on a map with T-9 to T-11 applied.
**Breaks:** P-7's "on a map made by the four moves", read literally (Q-2).

## Part D. The field report, per move

Under G2 of #88 (P-10, option A), a move leaves `[PROPOSED]` only on a field report from a case
outside the framework's own data, with six points. This is what T2b's report records for each
move, so the report can serve that ruling. Whether T2b's case qualifies is Q-1.

#### P-14. The report's rows

**Weakest point.** One case, one practitioner pair. A report can show a move gave value once. It
cannot show the move generalises. P-10's own weakest point carries over.

| Every move | Recorded |
|---|---|
| Point 1 | The case, named only as T2b's case. That the map was made after the predictions were sealed |
| Point 2 | The card's commit (T-6) |
| Point 3 | The value the practitioner says the move gave, **in the words of its "Value made visible" field**, or that they could not name one. Whether a junior engineer with the card alone could say which move they were in |
| Point 6 | Filed under the field-report issue template, linked from any ruling that cites it |

| Move | Its own rows |
|---|---|
| 1. Scope | The decision list, each marked inside or outside once. Whether the holders judged it complete. The axes declared, and the kind axis. Every "axis is missing" finding the trace sent back, and whether it made a second map |
| 2. Place | Per act: group A's four fields and each check's result. **Point 5:** any pull that needed a group B field (T-7). Whether the occupant ever entered an address |
| 3. Trace | Per reading: inside, edge or unknown. Findings by count and text. **Point 4:** two practitioners' entry acts, compared (T-3). Whether any split used the unconfirmed bullet (L-2) |
| 4. Again | Which of the three loops ran. The edge pass's count of new pulls (T-8). Who judged the stop, and the stop's falsifier asked: shown the map, did the holders name an act or pull it misses? |

**Falsifier.** A ruling that cites the report and cannot find in it one of the six points for the
move it rules. **Breaks:** nothing filed. D-3's decision (#88 `breaks.md`) files P-10 itself.

## Part E. When to seal

#### P-15. Seal after #90 to #93 land

**Weakest point.** It delays T2b behind four issues, two of which wait on #90's G1. If those
stall, the address claims wait with them, and no claim test depends on the card's wording.

| Option | What | For | Against |
|---|---|---|---|
| **A (recommended)** | Seal after #90 to #93 are ruled and landed, naming the card's commit then | The field report tests the card practitioners will use. T-2's pull statement form is on a live card by then (#90, defect 1) | Slow |
| B | Seal now, at `cabbc70`'s card. T2b runs that card even if superseded | Fast. The address claims are tested sooner | The moves' report supports a not-live card, so no live move can be ruled on it under P-10 point 2 |
| C | Seal now, with the card's commit named when the run starts | Fast and current | The card could change after sealing and before the run, which is what T-6 forbids |

Under every option, the case must not exist when the pre-registration is sealed. This session did
not read the case, so whether that still holds is for the session that seals.

**Falsifier for A.** A change in #90 to #93 that alters what a fixed prediction needs from the map.
Then the evaluability table above must be redone before sealing, and A's delay bought nothing it
could not have bought by redoing it.

## What this deliverable does not do

- Edit anything in `meta/sessions/2026-09-27-act-address/` (SHA-256 at arrival in `bootstrap.md`).
- Write `prereg-t2b.md`, seal it, or read the case.
- Change the card, any claim, or any decision. File no decision id.
- Run T2b.
