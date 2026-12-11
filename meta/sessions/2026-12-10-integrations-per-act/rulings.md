# Rulings — the integrations each act uses, 2026-12-10

Emil's rulings, recorded as they reach the session and before any act on them.

## Before the session

Emil, 2026-12-10 18:40 UTC, verbatim (`prompt.md`; issue #135):

> So I think for the product framework - we need to have the integrations that a given  act in the
> act map is using or going to use. Without it we cant build the solution from the specification.
> And the data store is considered an integration

Recorded as his stated position. The rule's wording and model were left to the proposals.

## G1, 2026-12-10 19:21 UTC

Given on a decision card in the project thread. Question: "Rule the G1 proposals for integrations
per act (Q-1 to Q-8)?" Emil chose **"Accept all recommendations"**.

Read as: every recommendation in `proposals.md` is ruled as written. That is Q-1 to Q-8, and P-1 to
P-9 on those answers.

| # | Ruling |
|---|---|
| Q-1 | The What declares integrations, as `DDD-dec-57` declares targets. The How binds them. An integration is never an axis of the act address; it is a lens |
| Q-2 | One kind, `sdlc:Integration`, with a declared value for its sort: `data-store` and `service`. A further sort is added by decision when a case needs it |
| Q-3 | Declared once on the thing (`sdlc:keptIn`, `sdlc:sourcedFrom`); each act's integrations are derived. Only an outward call is authored on the command (`sdlc:calls`) |
| Q-4 | "Using or going to use" is not stored. Everything declared is to be used; "in use" is the How's report, computed |
| Q-5 | A ground-sourced bounded context names the integration it arrives through. Admission, permission and vetting stay #119's |
| Q-6 | A quality demand may be located at an integration. "Every data store" is a class target, not the general predicate of #104's F-23 |
| Q-7 | Edition 2, if it is untagged at G2 |
| Q-8 | The buildability rule is filed as a claim, `DDD-address-33`, projected |

The readings marked `UNVERIFIED — Emil review` in `proposals.md` are covered by this ruling only as
far as they are recommendations. The P-2 property table and the readings of `term:arrangement` are
ruled with the proposals they sit in.

## At G2

- Edition 2 was untagged at G2: PR #111 open, no tag on any ref. So Q-7 (a) applies, and this
  branch is stacked on #111's branch (`claude/project-thread-19rolv`), as #102 did.
- Filed: `DDD-dec-143`, `DDD-address-33`. `validate-claims.py` gives `DDD-address-33` a rule-1
  limb warning ("statement joins ~2 limbs"). The statement is P-9's as ruled; the split is Emil's
  (S-6).
- Found F-1: I-5 as ruled cannot be stated in edition 2 (a scenario has no outcome for an outward
  call). Filed as far as it can be stated; the rest is S-4.
