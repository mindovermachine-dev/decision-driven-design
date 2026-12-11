# Rulings — the rulings for product-cli's steps 1 to 8 run, 2026-12-08

Emil's ruling, and the eight recommendations it accepted. Each recommendation is stated here as it
stood in Claude's reply to M-4. M-5 accepted all of them:

> agreed and accepted on all lets get them into the repo

So each is a ruling. The grounds given with each are Claude's and are recorded as given. Where
Claude's reply rested on something it had not checked, that is said here, and again in
`findings.md` where the check was made afterwards.

The decision is `DDD-dec-125`.

## How they came up — M-1 to M-3

> I think we can get most tings done and implemented in one long sessions, must of the work is known

> i meant through to 8 - what do we need to reach the state where we can run that ?

Requests, not rulings. Claude read product-cli's `main` at `528a1f8` (slice 0 only) and the
definition's chapter 7, and answered that the code was not what stood in the way: rulings, two
reviews in the lift, unproven dependencies and the process were. M-3 ("yes") asked for that list
on a whiteboard. It rules nothing.

## R-1 — authority: the definition is reworked to DDD-dec-117, in two stages (M-5)

`DDD-dec-117` already superseded `[D1.11]`, so this is how the rework is done, not whether.

**Stage one, now, in the definition.**
- The draft log stays its own `dpp/1` system.
- Adoption becomes an acceptance under a grant.
- `product init` founds the genesis grant for the author.
- The agent surface still has no adopt verb. `DDD-dec-117` leaves W12 untouched.
- The tool signs through the author's own signer and stores no key material.

**Stage two, later.** Roles, and scopes over decision kinds. `authority.md` §3.1 and §3.2 are not
reworked to them yet, and the tool cannot implement a profile that is not written.

**Grounds given.** The genesis holder passes every scope check, so the single-author path costs
nothing and steps 4 and 5 of the order of work are built once. `authority.md` §6.3 says the draft
log is provenance-conformant "and never more", and that sentence has to change first.

**Said with it.** The signer rule "is my design, not a reading of the profile".

**Correction (Claude).** In its reply to M-2 Claude had suggested ruling that steps 1 to 8 build W10 as
written, with grants as a later change. That overlooked `DDD-dec-117`, which had already
superseded the rule. Claude withdrew it in its reply to M-4, before M-5.

## R-2 — kinds with no `domain new` kind: six gain kinds, the rest never do (M-5)

| Term | Ruled | Ground given |
|---|---|---|
| `sdlc:Field`, `sdlc:Interaction`, `sdlc:StateAnnotation`, `sdlc:ContentKey` | kinds, with `--within` required | they are elements with their own hashes, and scopes name them (`what.md` §5.1) |
| `sdlc:ContextOfUse`, `sdlc:DeclaredTarget` | kinds | What elements (`what.md` §3.2.2, §4.1) |
| AIO | no kind; a `--typed-as` value | "framework vocabulary, not What elements" (§3.2.2) |
| WCAG criterion | no kind; a `--must-satisfy` IRI | "nothing is re-minted under P" (§3.2.3) |
| Attestation | not authored here | a signed record and a ground reading, held as the authority profile says (§3.2.3) |
| Page graph | no kind | it is `navigate` edges and flows, and `flow` has a kind (§3.2.4) |
| Application root | written with `domain new system` | each system has one root (§3.2.4) |

## R-3 — the logic media type: the examples' YAML, unchanged (M-5)

- The bytes and the string `application/yaml` are kept. `acme-shop-5.ttl` carries both logic
  digests and that media type inside the hashed graph, so a successor format would move
  `vectors-5.json`.
- The format is a strict subset of YAML: block mappings, flow mappings and flow sequences of
  scalars, double-quoted strings, and comments. The two examples use nothing else.
- It is read by a parser written in the tool. No package is taken for it.
- The expression grammar is closed: paths under `state`, `command`, `subject` and `event`;
  integer, string and boolean literals; `+` and `-`; the six comparisons; `and`, `or` and `not`;
  membership, for the set-valued claim. Nothing else until the wire scalar alphabet grows.

## R-4 — names (M-5)

- **The tool's dotted member** is `dk.decision-driven-design.product-cli`. Ground given: it is the
  one domain the project controls, and it sits beside `dk.decision-driven-design.sdlc`.
- **The canonical document's format IRI** is owned by decision-driven-design, not by the tool.
  Ground given: Writ lands that format and may not reference the tool. product-cli names only its
  derived formats, the logic format and its profile.
- **The draft log's `system`** is minted once at `init` and stored in `system.json`, never derived
  from a path. Ground given: two drafts of one product must differ.
- **Identities in `by`** are whatever `authority.md` §5 rules, once R-1 is in the definition.

## R-5 — the step 1 decisions (M-5)

- **The wire-name rule.** kebab-case for commands, events, invariants and subject kinds;
  snake_case for fields and claims. Ground given: the acme example does this (`place-order`,
  `customer_id`), and a hyphen inside an expression is a minus.
- **Collisions** are refused, for Emil to resolve. They are never suffixed.
- **The product IRI** is under `decision-driven-design.dk`. Claude said it had not checked
  `what.md` §2.2 for constraints on its form.

**Said with it.** Claude had not been able to read Q1 to Q5 on product-cli#169, and said so:
"I cover the three decisions the #169 brief demands and not the questions as worded." See
`findings.md` F-1: Emil had already ruled Q1 to Q5 on 2026-11-12, and #76 carries them.

## R-6 — the workbench (M-5)

- The graph layout is computed in the host, not in WebAssembly. Ground given: the layout then
  leaves the host as bytes a test can observe, and the client only draws.
- The workbench's HTTP reads are not under read-forever. Ground given: the client and the host
  ship in one binary, so nothing outside reads them.

## R-7 — `sdlc.md` O-9: product-cli records its departures (M-5)

product-cli records its departures from the SDLC and amends its ADR-0014 for a chained run.
Adopting the SDLC's act map is taken up after step 5 of its order of work, when the tool is used
on itself. Ground given: changing the process under the run adds a second moving part.

## R-8 — adopter-registered AIOs: no, for edition 1 (M-5)

`what.md`'s open point is ruled no for edition 1. Ground given: it closes the base set at ten and
keeps R-2's table true.

## How they land (M-5)

Claude recommended that R-2 to R-6 go in one definition pull request, and that R-1 be its own,
behind the `authority.md` change, because R-1 gates step 4 only. M-5 accepted that with the rest,
and then said "lets get them into the repo". This session files all eight in one decision and
applies them in one pull request, R-1 and its `authority.md` change included. That departs from
the recommendation M-5 accepted. Claude's reasons: `authority.md`'s change is three passages and
is in the same pull request, so nothing waits behind it; and R-1 touches the same passages of the
definition as R-4. `UNVERIFIED — Emil review`: if Emil wants R-1 apart, the definition's R-1
passages are listed in `findings.md` F-6.

## Not ruled

- Whether the draft log's own genesis for a product P, and Writ's genesis for the same P, are two
  foundings of one product or of two systems (`findings.md` F-3).
- Anything about #76, #77 or #81.
