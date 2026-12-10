# Survey — what the What can say today about integrations and stores

Read at `main` `4439825`, with edition 2 read from PR #111's branch (`claude/project-thread-19rolv`,
head `ddc1531`) and the in-flight claims read from their branches. Canon at `v5.15.2`.

**Register.** Every reading below is Claude's, `UNVERIFIED — Emil review`, unless a decision or
claim is named. Claims named from open pull requests are projected and not landed; each is marked.

## 1. The What has no kind for an integration

| Where | What it says | Bearing |
|---|---|---|
| `what/ontology.ttl` (edition 1) | 38 kinds. None names an integration, a data store, or an act's use of either. Searched for integrat, store, persist, database, broker, endpoint, provider | Nothing to anchor Emil's requirement to |
| `what/edition-2/ontology.ttl` (PR #111) | The same 38 kinds, with declared values. `sdlc:dimensionDataStoreJurisdiction` is "where stores of data may be". `sdlc:TargetKind` has `design-system` and `content-store` | A dimension about stores exists; the stores it ranges over do not |
| `what.md` §4.1; `DDD-dec-57` | "A design system and a content store are targets the What declares, exactly as it declares iOS." The catalogue is a package; the bindings are How | **The precedent.** The What already declares things on the arrangement side and leaves their binding to the How |
| `what.md` §3.1; `DDD-dec-113` E-8 | `sdlc:ContextMapping` with `sdlc:mapsFrom` names a source's meaning | Says whose meaning a concept is. Says nothing of the channel the data comes through |
| `what.md` §3.2.0 | Trigger source `external`: "An API request from outside the system". Subject nature `external` | The inbound side of another system's integration with ours. The outbound side has no element |
| `what.md` §3.6 | An architectural constraint is "residency, security posture, fault-tolerance topology". Demands are "located, not listed": within the product, a system, a flow, a step, a Decider or a Projector | A demand cannot be located at a store, because no store is an element |
| `how.md` H-4 | "a target is a language, a design system or a content store"; it "excludes interface standards (decisions may name them)" | An integration is not a binding target in H-4's sense. Read: H-4 does not forbid a What declaration of an integration; it says the How does not bind *into* one as it binds into a language |

## 2. The How already finds stores that the What never asked for

`how-vocabulary.md` lines 93 and 94 define `sdlc:DataStore` ("a resource of a unit that holds data
at rest") and `sdlc:holdsPersonalData` as **reporter** facts. The How examples' facts read them from
deployment declarations:

| Fact file | Stores found |
|---|---|
| `facts/azure-shop-api-prod.declared.ttl` | `orders-sql` (personal data, westeurope), `assets-blob` (no personal data, eastus) |
| `facts/aws-shop-bff-prod.declared.ttl` | `sessions-db` (personal data, eu-central-1), `exports-bucket` (personal data, us-east-1) |

`RESID@1` (a contract, anchored at the residency demand) checks these facts. So today a store
enters the record only when a reporter finds it in a deployment. Nothing in the What says
`orders-sql` should exist, which acts write to it, or that `exports-bucket` was never asked for.
**This is the gap Emil names, seen from the How side:** the solution's integrations are discovered
after the build, not specified before it.

## 3. `acme-shop-5.ttl`: the integrations it reaches and cannot name

| Act site or component | Integration it reaches | Direction | Named in the What? |
|---|---|---|---|
| Place order, Refund order (Decider "Order") | where "Order placed" and "Order refunded" are kept | write | No |
| Projector "Order summary" | the event stream it folds; where the View is kept | read; write | No |
| View "Order summary", read at the step "Order detail" | where the View is kept | read | No |
| Place order | a payment source for `paid_total` | read or call | No, and no act takes payment at all: `paid_total` arrives in "Order placed" with no origin (the same gap as #81's finding 7a) |
| Refund order | a payment provider to give money back | call (an outward act) | No |
| Architectural constraint "personal data resides in the EU" | every store of personal data | — | Within the product only; its statement says "every store of personal data", and no edge can say which |

Five integrations, at least, of which two are data stores (event store, read store) and one is
another unit's service. P-2 held, and wider: the How's facts name four stores against acme's
two systems, and two of them (`assets-blob`, `exports-bucket`) answer no act in the example.

## 4. In-flight work, and where this issue meets it

| Issue, PR | State | Where it meets this issue |
|---|---|---|
| #81, PR #134 | G1, not ruled | P-5 makes the system a ground axis of an act site; the site is (command, subject kind, system). This issue reads integrations per site and adds no axis. Its finding 13 (rejections are the Decider's, not the command's) is the warning for where to author a use |
| #93, PR #128 | G2; `DDD-dec-135` filed on the branch | Q-4: "A place is part of the arrangement, not of the address." A data store is a place. `DDD-address-19` (the retained record is what cannot be restored) names the event store's special status. `DDD-address-20`: an act on an outside thing records succeeded, failed or unknown |
| #90, PR #112 | G2; `DDD-address-13` filed on the branch | The address answers five members of the tuple "and never the arrangement" |
| #104, PR #111 | G2 | Edition 2; the store dimension; F-23: "Constraint and constraint set are not written. Both need an applicability predicate over act addresses" |
| #94, PR #129 | G2 | The audit log: inward crossings as content, products as pointers. An inbound integration's call is an external trigger and is audited (its Q-2) |
| #77, PR #133 | G1 | product-cli Draft 6. Where integrations are authored in product-cli is a successor item, not this session's |
| #119 | open, not started | S-1: the ground-sourced context, admission and permission in the What (`DDD-dec-116`). This issue supplies the element a ground-sourced context is sourced through |

## 5. Canon it touches, at `v5.15.2`

- `term:arrangement`: "executor, prior commitments, **ground channels**, checks, reviewers,
  **record**, and accountable principal". An integration read from is a ground channel. A store
  written to holds the record. Both are arrangement members.
- `DDD-ground-06`: the occupant is never in the address.
- `DDD-address-02`, `-03` (projected): reuse is a derivation relation; a change to a component
  pulled by several occurrences is an escape at every one the changing decision's predicate does
  not cover. A store used by several acts is pulled in exactly this way.
- The live card (`method/make-an-act-map.md`): A-3 asks for each ground reading's source, "an act
  inside, something crossing the edge (name it), or unknown"; B-7 asks for "the components it
  pulls".

## 6. Predictions scored

| # | Result |
|---|---|
| P-1 | Held |
| P-2 | Held, wider: the How's facts show two stores no act answers |
| P-3 | Held |
| P-4 | Held. It is the weakest point of the issue, and the first question at G1 |
| P-5 | Held |
| P-6 | Held. `DDD-dec-116` F-10 gates reads (`sdlc:reads`, `sdlc:folds`, `sdlc:projects`) only |
