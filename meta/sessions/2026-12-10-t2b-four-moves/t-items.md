# The T-items for the unsealed `prereg-t2b.md`

Deliverable 2 of issue #99, on the G1 rulings of 2026-12-10 (`rulings.md`), filed as
`DDD-dec-130`. These items are recorded for the T2b pre-registration, which is not yet written or
sealed. Writing and sealing it is the principal's act and a later session's work.

**Nothing in `meta/sessions/2026-09-27-act-address/` changes.** The pre-registration of
2026-09-27 (revision 3, SHA-256 `ef34e3bc14ab793800edd8c096e82adf0652ef8bc284d54d52efd20f8bf5f5eb`)
is fixed. Its predictions and falsifiers are tested on a map made by the four moves plus the
evaluation pass below (Q-2). It moves the address claims from projected to reported if they
survive. It does not move the method's register.

## The case and the seal

| | Ruled |
|---|---|
| The case | The first independent application case, as `DDD-dec-38` names it (Q-1, flagged F-1). It must not exist when the pre-registration is sealed |
| When to seal | After #90 to #93 are ruled and landed. The card is `method/make-an-act-map.md` at the commit on `main` then (P-15, option A) |
| Before sealing | If #90 to #93 change what a fixed prediction needs from the map, the evaluability table of `proposals.md` Part B is redone first |

## The items

Each row says what `prereg-t2b.md` must contain or check. T-1 to T-6 were registered on 2026-11-18
(`2026-11-18-act-map-scope-and-pull/effects.md`). They stand as text and are read as shown.

| Item | Source | What T2b must contain or check |
|---|---|---|
| T-1 | 2026-11-18; read under `DDD-dec-124` (P-11) | The finished map holds the five parts of `DDD-address-06`: scope, act sites, layers, dependencies and the index. Move 1 gives the scope, move 2 the sites, move 3 the dependencies and the index rows. Layers come from T-9. Each of the four falsifier limbs of `DDD-address-06` is searched for |
| T-2 | **Superseded** by #88 G1 P-2, P-3 and Q-2 (`DDD-dec-124`); kept on record (P-12) | In its place: from each placed act, the trace is run. Every reading is recorded as inside (naming the act), edge (with a pull statement) or unknown (a finding). Each pull statement is written in the form the live card names at the sealed commit. Each of its fields passes or fails its check, recorded per field |
| T-3 | 2026-11-18; read under `DDD-dec-124` (P-11) | If two practitioners are available, both run moves 1 to 3 from the same placed act without conferring. Their entry acts are compared |
| T-4 | 2026-11-18 | Move 1 declares the axis kinds are read on before the first kind is read. No kind is assigned by its source |
| T-5 | 2026-11-18 | "Actual" is never filled. A gap that needs a fifth state is recorded as a finding |
| T-6 | 2026-11-18; read under `DDD-dec-124` (P-11) | The pre-registration names the commit of `method/make-an-act-map.md` that produced the map |
| T-7 | #88 G1 P-7; written out (P-12) | Group A is filled for every placed act, and each field's check is recorded as pass or fail. Any pull that could be found only through a group B field is recorded, naming the field. **This record is committed when the trace closes, before T-10 begins** |
| T-8 | #88 G1 P-4 and P-7; written out (P-12) | After the trace closes for a scope, the edge pass is run. Every state crossing the edge, in or out, is listed with who outside waits on it and what they expect. An expected state that no act inside reads gets a pull statement with "none" as its entry act. The number of pulls the edge pass finds that the trace did not is recorded. Zero is reported, not hidden |
| T-9 | New (P-13) | **Composites and seams.** First, the map as the moves left it is recorded: whether it holds any composite act as a site, and any seam decision. That record is a finding about the method, for #92. Then each composite act named in any layer path is placed as a site. Each decision on how a composite's parts coordinate that the holders name is placed with its predicate |
| T-10 | New (P-13) | **The records beside the map.** After T-7's record is committed, these are kept for the whole run: B-2 (decisions and predicates), B-5 (occupancy), B-7 (derivation) and B-8 (occurrences with their time index). Verdicts are recorded as the declaration and the ground reading they were computed over (`DDD-dec-52`) |
| T-11 | New (P-13) | **Readings fixed before the map.** (a) If move 1 puts the sign-off outside the scope, T3's predictions are read on the wider map that move 4's third loop makes, and that map is made. (b) "Low-information" for the T3 address prediction is given a measure before sealing, or that prediction is named not evaluable. (c) A working reading of behaviour is stated for the seventh falsifier, pending upstream S-4, or that falsifier is named not evaluable. (d) The T3 time prediction needs two sign-offs in the run. With one, it is reported as not evaluated |

The items carried from earlier sessions stand beside these. They are F-1 and the verdict-triggered
decisions from the landing session's `gate2-rulings.md`, and the deferred What falsifier,
`2026-10-28-product-framework-what-move/falsifier-t2b.md`.

## The field report (P-14)

T2b's report records these rows, so a ruling under P-10 (#88 G2) can cite it for each move.

| Every move | Recorded |
|---|---|
| Point 1 | The case, named only as T2b's case, and that the map was made after the seal |
| Point 2 | The card's commit (T-6) |
| Point 3 | The value the practitioner says the move gave, in the words of its "Value made visible" field, or that they could not name one. Whether a junior engineer with the card alone could say which move they were in |
| Point 6 | Filed under the field-report issue template, and linked from any ruling that cites it |

| Move | Its own rows |
|---|---|
| 1. Scope | The decision list, each marked inside or outside once. Whether the holders judged it complete. The axes declared, and the kind axis. Every "axis is missing" finding the trace sent back, and whether it made a second map |
| 2. Place | For each act, group A's four fields and each check's result. **Point 5:** any pull that needed a group B field (T-7). Whether the occupant ever entered an address |
| 3. Trace | For each reading: inside, edge or unknown. Findings, by count and text. **Point 4:** two practitioners' entry acts, compared (T-3). Whether any split followed the trace's unconfirmed bullet on wider maps (#88 G2, L-2) |
| 4. Again | Which of the three loops ran. The edge pass's count of new pulls (T-8). Who judged the stop. The stop's falsifier asked: shown the map, did the holders name an act or pull it misses? |
