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
  branch. This branch merges `claude/project-thread-19rolv` at `ddc1531` (a merge, not a rebase;
  one conflict, `what.md`'s basis line, resolved by keeping both `DDD-dec-125` and `DDD-dec-131`).
  The pull request's base stays `main`, because #104's branch does not hold `4439825`: until #111
  lands, the pull request shows #111's commits too. It lands after #111.
- Q-7 puts the definition's next draft (P-8) in a second pull request, after this one lands.
  `DDD-dec-141` files P-8 as ruled; the text changes there. The coordinator reported at 18:39 UTC
  that #77 (PR #133) is writing Draft 6, so this session's draft will be the one after it,
  rebased on #133, and not also Draft 6.
