# Findings — the rulings for product-cli's steps 1 to 8 run, 2026-12-08

What the session found while filing and applying the rulings. Several correct what Claude told
Emil in the conversation before M-5.

## F-1 — Q1 to Q5 were already ruled, and #76 carries them

In its replies to M-2 and M-4, Claude said Q1 to Q5 on product-cli#169 were open, because the
#169 session record on `claude/sdlc-edition-1-adr-lift-wfgx7s` says so and Claude could not read
the issue. They are not open. Emil ruled them on 2026-11-12 (product-cli#169, comment
6824322522), and decision-driven-design #76 exists to carry them into D1.21. Its plan was posted
on 2026-11-12 and still waits for Emil's approval.

- R-5's product IRI agrees with Q2: `https://decision-driven-design.dk/products/product-cli`.
- R-2's rows for an AIO and a WCAG criterion agree with Q3 (vocabulary, not minted).
- Whether R-5's wire-name rule agrees with the rule the #169 plan proposed, which Q5 accepted "as
  proposed", is **not checked**. This session cannot read product-cli's issues: the repository is
  not attached to it, and the public page could not be fetched. `UNVERIFIED — Emil review`.
- This session changes nothing in D1.21, so it does not collide with #76 beyond the dependency
  table, where #76 adds a row and changes the "As of" date. This session adds two rows and leaves
  the date alone.

So the block on step 1 is #76's approval, not a missing ruling.

## F-2 — R-1 departs from a clause DDD-dec-91 carries

`DDD-dec-91` carries from `DDD-dec-72`: "product-cli's draft log claims dpp/1 conformance and
Writ's provenance-conformant class, never the authority profile". `authority.md` said the same in
two places. R-1 makes adoption an acceptance under a grant, which only a log claiming the profile
holds. `DDD-dec-125` names the departure and does not supersede `DDD-dec-91`, whose ruling is the
re-pin. Whether `DDD-dec-117` already meant this is `UNVERIFIED — Emil review`.

## F-3 — one product, two foundings

Under R-1 the draft log founds a genesis naming P. Writ's log founds one naming the same P.
`authority.md` §2.2 refuses a second founding "in the same log", and these are two logs. §4.1 and
property A13 keep force local, so neither confers anything in the other. Nothing rules whether a
draft log's genesis is a founding of the product or only of the draft. It is marked *(open)* in
the definition and in `authority.md`. Claude did not raise it before M-5.

## F-4 — R-1 opens four points the definition did not have

Writing R-1 into the definition showed what it leaves undecided. Each is now in "Not settled yet":

1. The second stage: roles, scopes over decision kinds, grants to others.
2. The verbs for keys. The genesis binds a first key, and no verb adds, rotates or closes one.
3. The draft log's header against `authority.md` §6.1, which records refused attempts, where W1
   says a failed write leaves the log unchanged.
4. F-3.

Point 2 matters for the run: an author whose signer changes cannot go on. It should be ruled
before step 4 of the order of work.

## F-5 — what the list Claude gave in answer to M-2 left out

M-1 said most of the work is known. Claude's list of what stood in the way missed three open
issues in this repository, each of which reaches product-cli's definition:

- **#81**, scope, demand and acts in the What. It proposes the pull as a kind, the act site, a
  possible new edition of `sdlc:`, and a change to the phase order of an agent session (W9). It
  is not ruled. A new edition after the run would re-open steps 1 to 8.
- **#77**, the questions from modelling the verbs as acts: the operands of most verbs, what each
  write does on failure, exit codes, and the acts the guarantees imply with no verb (import,
  undo, advancing a phase). Steps 4 to 8 implement those verbs.
- **`DDD-dec-116`**, specification feasibility. Its successor item S-3 puts the unvetted state
  and the vetting decision in product-cli's definition. That has not been done.

None is a ruling of this session. They are in `successor-items.md`.

## F-6 — the definition's R-1 passages

Chapter 1's fourth consequence; the `product init` row; "Proposals and decisions", the adoption
bullet, the direct-write bullet and the statuses bullet; the new section "Authority in the draft
log"; "Decision records and the profile", three passages; W10; chapter 7's Signing row; chapter
8, "Authority in the draft, none outside it" and the first line of "Decision-driven, like Writ";
the first four points of "Not settled yet"; and the rows of "Where this comes from" that name R-1.

## F-7 — outside the scope committed at arrival

`bootstrap.md` put three documents beside the definition in scope. R-8 also needed two sentences
of `applications/sdlc/how.md`, whose §6 holds the question `what.md` pointed to. They now say the
AIO case is ruled for edition 1 and the wider question is open. That is excess over the charter.

## F-8 — the project's instructions now disagree with the definition

The claude.ai project "Product-Cli" carries hard constraint 5, "No authority, no key, ever", and
the promise "The export carries its provenance and no authority". The second still holds. The
first states the rule `DDD-dec-117` superseded. Those instructions are Emil's to change.

## F-9 — what was not run

The canon gates (`CONTRIBUTING.md` §5) need the .NET SDK, which the session's container lacks.
They are left to `pipeline (devcontainer)`. See `predictions.md` P-3.
