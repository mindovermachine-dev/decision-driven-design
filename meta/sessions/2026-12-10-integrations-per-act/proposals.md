# Proposals — the integrations each act uses (G1)

Every proposal is `[PROPOSED]`. Claude proposes; Emil rules at G1. Each gives its weakest point
first, what it rests on, a falsifier, and what it breaks. Property and kind names are Claude's and
are not vocabulary until ruled. Nothing under `core/`, `method/` or `applications/` changes before
G1.

**The weakest point of the whole issue.** An integration is part of the arrangement. Upstream
`term:arrangement` lists "ground channels" and "record" among its members, and a data store is a
place where a thing is kept, which `DDD-dec-135` Q-4 (PR #128, not landed) rules is arrangement,
not address. The What is ground and tolerance. So Emil's requirement puts an arrangement member
into the What. P-1 answers this with the rule the What already applies to platforms, design
systems and content stores (`DDD-dec-57`): the What declares, the How binds, and the declaration
never enters the act's address. If that answer is wrong, every proposal below is wrong with it.

## Questions for Emil

| # | Question | Options | Recommendation |
|---|---|---|---|
| Q-1 | Does the What declare integrations, although they are arrangement? | (a) yes, as declarations, never as an address axis (P-1); (b) no, they stay How facts, and the What only constrains them | (a). Your ground: without them the solution cannot be built from the specification. `DDD-dec-57` already does this for targets |
| Q-2 | One kind for every integration, or a kind per sort? | (a) one kind, `sdlc:Integration`, with a declared value for its sort: `data-store` and `service` to start (P-2); (b) separate kinds per sort | (a). Your words make a data store an integration. A third sort, such as a message broker, is added by decision when a case needs it |
| Q-3 | Is an act's integration authored on the act, or derived from where its things are kept? | (a) declared once on the thing, derived per act; only an outward call is authored on the command (P-3); (b) authored on every act; (c) both, with the authored list checked against the derived one | (a). Each act's list is still shown per act, as you asked, but is a query. Authoring it per act would let two lists drift |
| Q-4 | How does the What say "using or going to use"? | (a) it does not store it: everything declared is to be used, and "in use" is the How's report, computed (P-4); (b) a status on each integration | (a). A stored status is a verdict, and verdicts are computed, never stored (`DDD-dec-49`, `-52`) |
| Q-5 | How does this meet `DDD-dec-116` (#119)? | (a) a ground-sourced bounded context names the integration it is sourced through; the admission stays #119's (P-5); (b) fold #119 S-1 into this issue | (a). #119 also carries permission, vetting and product-cli. Linked, not folded |
| Q-6 | Can a quality demand be located at an integration? | (a) yes, an integration joins §3.6's list, and "every data store" is a predicate that needs no general encoding (P-6); (b) no, wait for #104's F-23 | (a). It resolves the residency case without inventing the general predicate encoding |
| Q-7 | Which edition carries it? | (a) edition 2, before it is tagged, as #81 Q-6 also recommends (P-8); (b) the edition after it | (a) if edition 2 is untagged at G2 |
| Q-8 | Is the buildability rule filed as a claim? | (a) yes, `DDD-address-33`, projected (P-9); (b) no, the decision alone | (a). Your sentence is a prediction about building from the specification, so it should carry a falsifier |

---

## P-1. The What declares integrations; the How binds them

**Weakest point.** A store is a place, and `DDD-dec-135` Q-4 keeps places out of the address. If
a governing decision must cover acts *because* of where their data is kept, and cannot be stated
by a predicate over the declaration, then a store belongs in the address after all, and this
proposal has the layering wrong.

**Proposal.**
1. An integration is a What element: something outside the product's own code that an act reads
   ground through, keeps state in, or acts on. A data store is one (your words).
2. The What **declares** it, "exactly as it declares iOS" (`DDD-dec-57`). The **binding** of a
   declared integration to a deployed resource (`orders-sql` in `westeurope`) is a How binding
   anchored to the integration. The technology may be named in the declaration where the
   specification needs it; the resource never is.
3. An integration is **not an axis** of the act address. It is a lens on the map: filter the map
   by it to see every act that uses it. The project's drawing rules already say "extra axes are
   lenses, not dimensions". Moving an act's data to another store varies the arrangement at a
   fixed address.

**Rests on.** `DDD-dec-57`; upstream `term:arrangement`; `DDD-ground-06`; `DDD-dec-135` Q-4 and
`DDD-address-13` (both on open pull requests, projected).

**Falsifier.** Two act sites at one address whose outcomes differ past tolerance because of the
integration they use, and not because one copy was stale or one channel failed. That is
`DDD-dec-135`'s falsifier applied to stores. It would make the integration ground.

**Breaks.** Nothing ruled. `how.md` H-4 is unchanged: an integration is not a binding target.
`what.md` gains a section beside §4.1.

## P-2. One kind, `sdlc:Integration`

**Weakest point.** `data-store` covers both our own event store and another unit's database read
directly. The second is a hard coupling that `DDD-dec-116` F-2 would refuse. One sort hides the
difference unless ownership is declared too (point 3).

**Proposal.**

| Property | Range | Card. | Meaning |
|---|---|---|---|
| `sdlc:within` | System or Product | 1 | Where it is declared. Within a system when one system's acts use it, within the product when several do |
| `sdlc:integrationKind` | `data-store` \| `service` | 1 | A declared value (edition 2's rule 1) |
| `sdlc:provider` | System of this product, or an outside owner | 0..1 | Absent: the system it is within provides it. Present and outside: another unit's |
| `sdlc:contract` | `dpp/1` reference | 0..1 | For an outside provider: its published wire contract at an edition (`DDD-dec-116` F-2, condition 1) |
| `sdlc:technology` | literal | 0..1 | Named only where the specification needs it (a vendor API; a store whose engine an invariant depends on) |
| `rdfs:label`, `sdlc:purpose` | | 1, 0..1 | As for every element |

**Rests on.** Your message; `DDD-dec-57`; `DDD-dec-116` F-1, F-2. The table is Claude's,
`UNVERIFIED — Emil review`.

**Falsifier.** A case whose solution needs an integration that is neither kept in nor called, such
as a clock or an identity provider read only at the edge, and which neither sort fits.

**Breaks.** Nothing ruled. Note: the outside owner's form is `DDD-dec-116` O-1 (whose What holds a
source belonging to no product), which is open. Until it is ruled, an outside provider is a label
and a contract reference.

## P-3. Declared once on the thing; derived per act

**Weakest point.** The derivation needs `sdlc:keptIn` on every entity and View. A What that
declares none shows every act with an empty list, which reads as "no integrations" rather than
"not specified". The checks in P-7 must say "not specified".

**Proposal.**

| Declared | On | Means |
|---|---|---|
| `sdlc:keptIn` | Bounded context or Entity → data-store Integration | Where its events are kept. An entity's declaration overrides its context's |
| `sdlc:keptIn` | View → data-store Integration | Where the View is kept |
| `sdlc:sourcedFrom` | ground-sourced Bounded context → Integration | The channel its ground arrives through (P-5) |
| `sdlc:calls` | Command → service Integration | An outward act: the command acts on another system. The only use authored on an act, because nothing else implies it (`DDD-address-20`, projected) |

An act site's integrations are then read, never authored:

| Act or component | Integration | Direction | Derived from |
|---|---|---|---|
| A command | the store of the entity it targets | write | `sdlc:targets` → `keptIn` |
| A command | each service it calls | act on | `sdlc:calls` |
| The Decider handling it | the store or source of each field it reads | read | `sdlc:reads` → field → entity or context → `keptIn` or `sourcedFrom` |
| A Projector | the stores of the events it folds; the store of its View | read; write | `sdlc:folds`; the View's `keptIn` |
| A View read at a step or by a trigger | the View's store | read | `keptIn` |

This keeps #81's finding 13 from recurring: the Decider's reads are per Decider in edition 1, so
a site's read list can over-report in the same way. Said here, not fixed here.

**Rests on.** `DDD-address-02`, `-03`: a store pulled by several acts is a component pulled by
several occurrences, so a change to it shows its fan-out before it is made. The live card's A-3
("something crossing the edge (name it)") and B-7 ("the components it pulls"). `sdlc:keptIn`
reuses the name #95 gave the place lens in the SDLC data (`lc:keptIn`, PR #130).

**Falsifier.** An act that uses an integration none of its things is kept in or sourced from, and
which it does not call. Then per-act authoring is needed (option (b)).

**Breaks.** Nothing ruled. A reader sees, per act site of #81's P-5, the integrations to wire.

## P-4. "Using or going to use" is not stored

**Weakest point.** A migration from one store to another has two declarations in force at once,
and a reader cannot tell from the What which one the running system uses.

**Proposal.**
1. Everything the What declares is what the solution is to use. There is no status property.
2. Whether a declared integration is in use is the How's: a binding exists and a reporter finds
   the resource (`sdlc:DataStore`, `how-vocabulary.md`). It is computed, never stored.
3. The How gains a report, not a shape: **a store found by a reporter that no binding ties to a
   declared integration**. In the How examples that is `assets-blob` and `exports-bucket`. An
   undeclared integration is a candidate escape, as a decision matching no address is.
4. A migration is a What change by supersession: the new integration `sdlc:succeeds` the old.

**Rests on.** `DDD-dec-49`, `-52` (verdicts computed, never stored); `DDD-dec-57`.

**Falsifier.** A builder who, given the What, cannot tell which integration to build against
without a stored status.

**Breaks.** Nothing ruled. The How report is a successor item, not this session's G2.

## P-5. The link to `DDD-dec-116` (#119)

**Weakest point.** `DDD-dec-116` F-11 makes the unit of admission the whole ground-sourced
context. If one context can arrive through two channels (an API and a nightly export), the link
must be 1..n, and admission still covers the context, not the channel.

**Proposal.**
1. A ground-sourced bounded context names the integration it arrives through, `sdlc:sourcedFrom`,
   1..n.
2. Admission, permission and vetting stay #119's. This issue supplies the element they need.
3. A check that ties them: an element reaching a ground-sourced context (F-10's rules) is read as
   using its integration. No new admission rule.

**Rests on.** `DDD-dec-116` F-8 to F-11.

**Falsifier.** An admission that must be per channel rather than per context.

**Breaks.** Nothing ruled. #119 is linked from the issue.

## P-6. Quality demands located at an integration

**Weakest point.** `acme-shop-5`'s residency rule is about personal data, and the What has no
classification of fields as personal. "Every data store" is broader than "every store of personal
data". This proposal does not close that gap.

**Proposal.**
1. §3.6's list of where a demand may be within gains **an integration**.
2. A product-wide demand over every data store is located at the product with the predicate "every
   `sdlc:Integration` whose kind is `data-store`". That is a class target, which SHACL already
   encodes. It is not the general predicate over act addresses that #104's F-23 needs.
3. Which stores hold personal data is derived from the fields kept in them, once fields carry a
   classification. That classification is a successor item.

**Rests on.** `what.md` §3.6; #104 F-23 (open); `RESID@1`.

**Falsifier.** A residency demand that must cover acts, not stores, and so needs the general
encoding after all.

**Breaks.** Nothing ruled.

## P-7. Checks, all warnings

Every check is new, so by `DDD-dec-113` E-2 each enters as `sh:Warning`.

| # | Check | Why |
|---|---|---|
| I-1 | An entity targeted by a command has `keptIn`, directly or through its context | Otherwise the command's write has nowhere to go: "not specified" |
| I-2 | A View has `keptIn` | The same, for the read side |
| I-3 | An integration is used by at least one act or component (idle) | A declaration no act uses is debt |
| I-4 | An integration with an outside provider carries `sdlc:contract` | `DDD-dec-116` F-2, condition 1 |
| I-5 | A command that `calls` a service has a scenario showing the unknown outcome | `DDD-address-20`, projected |
| I-6 | A data-store integration is not `sourcedFrom` by a context whose provider is outside | Reading another unit's store directly is the hard coupling F-2 refuses |

**Falsifier.** A What with no I-1 to I-6 warnings from which a builder still has to ask which
store or service an act uses.

## P-8. Edition and example

1. The kind, properties and checks join edition 2 if it is untagged at G2, in
   `applications/sdlc/what/edition-2/` (#104's L-1), as #81's Q-6 also recommends. Otherwise the
   next edition.
2. `acme-shop.ttl`, `-4` and `-5` do not change. The integrations go into the same new example #81
   proposes (`acme-shop-6.ttl`) if both are ruled, or into a fixture of their own: an event store
   and a read store within `shop-api`, a payment provider outside with a contract reference, and
   Refund order calling it.
3. The worked example is Acme. Never the first independent application case.

## P-9. The claim: `DDD-address-33`, projected

**Statement (proposed).** A software solution can be built from its specification without the
builder inferring its integrations only when, for every act, the integrations it reads through,
keeps state in and acts on can be read from the specification; and a declared integration is
part of the act's arrangement, never of its address.

**Kind.** Normative, with a modelling limb. Not an identity: "can be built" is measured by what
builders infer (falsifier).

**Falsifier.** On a case outside the framework's own data, builders given a What that passes I-1
to I-6 still infer an integration an act uses, at a rate not lower than before. Or the P-1
falsifier fires.

**Breaks.** Nothing ruled. It reads `DDD-dec-116` F-3 ("implementers infer the rest") at the grain
of integrations.

## What G2 would file

| Id | What |
|---|---|
| `DDD-dec-143` | The rulings on Q-1 to Q-8 |
| `DDD-address-33` | P-9, if Q-8 (a) |
| `what.md` | A section beside §4.1 (declared integrations), one line in §3.6 (P-6) |
| edition 2 | `sdlc:Integration`, its properties, I-1 to I-6 as warnings, a fixture |

Successor items, not this session's: product-cli's authoring of integrations (after #77's Draft
6); the How report of undeclared stores (P-4.3); a personal-data classification on fields (P-6.3).
