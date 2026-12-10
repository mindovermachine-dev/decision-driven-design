# Rulings — scope, demand and acts in the What, 2026-12-10

Emil's rulings, recorded on receipt, before any act on them. The question and proposal numbers
are those of `proposals.md`.

## G1, received 2026-12-10 at 18:38 UTC

Given on the decision card in the session's claude.ai project thread. The card asked "Rule G1 for
#81 (scope, demand and acts in the What)?" with three options. Emil chose, verbatim as the card
returned it:

> Accept all recommendations

The option's consequence, as the card stated it: "I make the changes at G2 as recommended: the
pull goes into edition 2, acme-shop-6, Draft 6 in a second PR, filed as DDD-dec-141. Then I stop
again for G2."

| # | Ruled | Reading |
|---|---|---|
| Q-1 | (a) | The pull is a kind of the What, `sdlc:Pull` (P-1) |
| Q-2 | (a) | The system of the trigger is a further ground axis of an act site (P-5) |
| Q-3 | (a) | A known origin outside the scope is a small kind, `sdlc:Origin` |
| Q-4 | (a) | The UI step is the edge; the named algorithm is a component. The named algorithm's move was marked `UNVERIFIED` in the proposal and is ruled with it |
| Q-5 | (a) | Product-cli's phase order: scope, demand, structure, behaviour, surface (P-8) |
| Q-6 | (a) | The pull joins edition 2, which is not tagged: PR #111 is open at `ddc1531` |
| Q-7 | (b) | Two pull requests: the What first, then the definition |
| P-1 to P-9 | As proposed | P-9 includes `DDD-address-31`, the card's option "Accept, but no new claim" not having been chosen |

## How G2 is done

- Q-6 puts the vocabulary in `applications/sdlc/what/edition-2/`, which exists only on #104's
  branch. This branch merges `claude/project-thread-19rolv` at `ddc1531` (a merge, not a rebase),
  and the pull request's base is set to that branch, so its diff is this session's alone.
- Q-7 puts Draft 6 of `product-definition.md` (P-8) in a second pull request, after this one
  lands. `DDD-dec-141` files P-8 as ruled; the text changes there.
