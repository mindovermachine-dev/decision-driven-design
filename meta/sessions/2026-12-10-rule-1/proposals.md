# Proposals for G1

Every row here is `[PROPOSED]`. Claude proposes; Emil rules. Each proposal gives a recommendation,
and each recommendation is Claude's, marked `UNVERIFIED — Emil review` where canon or a ruling
does not settle it. Read at `main` `bf563f6`, pin `v5.15.2`.

## Weakest point first

**Point 4 has no home.** Rule 1 says what cannot be typed "is an open question, never an
element". The What has no place for an open question today. `sdlc:intent` is the What's present
answer, and the audit finds it is an open question in disguise (comment 1, finding 2). If the open
questions are not held somewhere a check can count, point 4 empties the graph of meaning without
recording what was taken out, and the "tacit knowledge boundary as a count" (the issue's value)
cannot be read. Q-1 below asks where they live. Until it is ruled, P2 cannot settle `intent`,
`emphasis` or `meaning`.

## Questions that the proposals depend on

| # | Question | Recommendation |
|---|---|---|
| Q-1 | Where does an open question live, if it is never an element? | A decision-side record: an `[OPEN]` item anchored to the What element it is about, carried in the decision log and listed by the What-version record, so it is counted per position and never hashed into the What graph. `UNVERIFIED — Emil review`: no ruling says the version record may list open items |
| Q-2 | Does point 1 cover the vocabulary's enumeration classes (`AIO`, `InteractionClass`, `Nature`, `State`, `TriggerSource`), whose individuals are in the ontology, not in a What graph? | Yes. They are in the merged data graph (§7.2), so a stray property on one passes today. Each gets a closed shape admitting `rdfs:label` and `rdfs:comment` only (F-3) |
| Q-3 | Does point 1 cover untyped structural nodes: payload bindings and lists (F-8)? | Yes, by `sh:node` from the property that holds them. A binding's shape is closed over `sdlc:field` and `sdlc:value`. Otherwise point 1 has the hole it was ruled to close |
| Q-4 | How does point 2 read a plain-string value, such as a binding's `"DKK"` (F-7)? | A literal typed `xsd:string` is admitted where the field it binds declares `xsd:string`. "With a unit" applies to quantities, so a value with no quantity kind needs no unit. `UNVERIFIED — Emil review` |

## P1 to P5

| # | Proposal (the issue's) | Recommendation |
|---|---|---|
| P1 | An audit of every property in `what/ontology.ttl` whose range is `xsd:string` | **Adopt comment 1's table as the audit's draft verdicts, with three corrections, and review them at G2 as the issue says.** (a) `sdlc:value` is not "no range: the examples use integers". Its type is its field's, so it is settled by a shape, not a range (F-7). (b) The audit adds the class side of point 1: six classes without a shape (F-3), and the untyped nodes (F-8). (c) The scramble probe (F-5) is recorded as the audit's first run of R-8 on the shapes. It must be run again where a generator runs (F-6) |
| P2 | Each finding is settled by typed properties, by an open question, or kept with a reason | **Per row, as follows.** All in edition 2, as warnings (R-6). (1) `QualityDemand.statement`, `RuntimeBound.bound` and `measuredBy`, and `ArchitecturalConstraint`: typed by #102's R-2 (dimension, comparator, value) on R-10's dimension kind, proved on response time and residency. `statement` is kept as a for-people label, read for presence only. This needs #102's G1 first, so P2's row 1 waits on #102, in that order. (2) `Invariant.statement`: an invariant names at least one Decider rejection scenario that holds it, as a warning; its statement is kept for people. `UNVERIFIED — Emil review`: no property for that link exists, and the scenario vocabulary (§3.3) is not checked for one. (3) `intent` and `emphasis`: open questions under Q-1. (4) `StateAnnotation.meaning`: by `sdlc:references` to a content key, which holds authored words as binding decisions already (`DDD-dec-57`); the waiver stays. (5) The six enumerations held as strings: declared values, as `sdlc:nature` has, closed by `sh:in`. (6) The three unpatterned tokens: digest (R-9), media type and BCP 47 patterns |
| P3 | Closing the shapes per node kind, in edition 2, as warnings, with each kind's admitted properties in the same change | **Adopt, with the admitted list built from the ontology's domains and the examples, and `rdf:type`, `rdfs:label`, `rdfs:comment` and `sdlc:within` admitted on every element kind** (F-10). The edition 2 change carries a table of kind against admitted properties, for G2. A pinned example that warns under closure is a finding for that example, never a reason to widen the list without a ruling |
| P4 | Rule 1 for the What alone, or also for `acts.ttl`, the How vocabulary and the authority vocabulary | **The What now; the others each by its own decision, after an audit of its own.** The What is the only vocabulary the issue audited, and the only one edition 2 changes. The act vocabulary (`applications/sdlc/acts/`) and the PDLC's (`applications/pdlc/graph/`) are candidates, named here and not audited. `UNVERIFIED — Emil review`: a rule ruled for the What alone may read, to a reader, as a rule the others need not keep |
| P5 | Where rule 1 is filed: a decision, a claim, or a section of `what.md` §7 | **A decision, cited by a new subsection of §7 (say §7.3, "Rule 1"), and no claim.** Rule 1 is a rule about how this repository specifies the What, a decision by its principal; it is not a claim about the world that evidence could falsify, though its falsifiers (the issue's three) belong in the decision's notes as review triggers. §7.3 is where a reader of the What meets it, beside the validation regime it extends. One decision holds R-1 (as worded by R-7), R-6 (citing §7.2 and `DDD-dec-113`, F-9), R-8, R-9, R-10 and the G1 rulings |

## Ids

**No id is taken at G1.** The next free decision id was `DDD-dec-126` at 14:40 UTC: no file holds
it on any of 77 branches and 8 tags downstream, or 28 branches and 18 tags upstream. Three
parallel sessions opened today name it as free in their bootstraps (`claude/project-thread-22377w`,
`-74e2ds`, `-q1079t`), and none reserves it. The session takes its id when it files, after G1,
and records the check in the decision's notes.

**Allocation, 2026-12-10, 15:35 UTC.** To stop the race, the planning project's coordinator
allocated `DDD-dec-126` to `-130` to the sessions of #60, #98, #90, #97 and #99, and `DDD-dec-131`
to this one. That is a proposal for G1, not Emil's ruling: the ids are Emil's to rule. The
recommendation is `DDD-dec-131`, checked again on every branch of both repositories at filing.

**No claim id.** P5 recommends no claim. If Emil rules a claim, its area and id are taken at the
same time.

## What G1 does not settle

- The edition 2 change itself, and the audit's final verdicts: G2.
- #102's G1, which P2's row 1 waits on.
- Context of use on the dimension kind: a later edition, by supersession (R-10).
- product-cli: its definition follows the edition (issue, out of scope).

## Falsifiers, carried from the issue

- A What element that is needed, that a check or generator must act on, and that cannot be given
  typed properties. Point 4 is then too strict.
- A property ruled "for people" that a check or a generator later turns out to read. Point 3 is
  then not held. The scramble test (R-8) is how it is found.
- A closed shape that refuses a graph every reviewer agrees is correct. The list is wrong, or
  closure is the wrong instrument.
- R-10's: an element that reads a context-of-use value to choose between alternatives where no
  tolerance tightens. Comment 1's first look, at the How side's §4 resolution, is `UNVERIFIED —
  Emil review` and not checked further here.
