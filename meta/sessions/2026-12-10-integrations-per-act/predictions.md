# Predictions — the integrations each act uses, 2026-12-10

Written before the survey's queries were run. Scored after, in the "Result" column.

| # | Prediction | Result |
|---|---|---|
| P-1 | No kind of edition 1 or of edition 2 (PR #111, `what/edition-2/ontology.ttl`) can name an integration, a data store, or an act's use of either. The nearest kinds are `sdlc:DeclaredTarget` (design system, content store) and `sdlc:ContextMapping` with `sdlc:mapsFrom` || Held (`survey.md` §1) |
| P-2 | `acme-shop-5.ttl` reaches at least three integrations it cannot name: where the Order Decider's events are kept, where the "Order summary" View is kept, and a payment source for `paid_total` || Held, wider (`survey.md` §3) |
| P-3 | The residency demand "personal data resides in the EU" in `acme-shop-5.ttl` sits within the product, and no edge reaches from it to a store. Edition 2's `sdlc:dimensionDataStoreJurisdiction` names stores and has no store to bind to || Held (`survey.md` §3) |
| P-4 | The weakest point of the whole issue is `DDD-dec-135` Q-4 (PR #128, not landed): a place where a thing is kept is part of the arrangement, not of the address. A data store is such a place. So Emil's requirement puts an arrangement member into the What, which `what.md` keeps to ground and tolerance || Held; Q-1 at G1 |
| P-5 | `DDD-dec-57` is the precedent that resolves P-4: the What already declares arrangement-side targets ("exactly as it declares iOS") and leaves the bindings to the How || Held (`survey.md` §1) |
| P-6 | `DDD-dec-116` F-8 to F-11 (ground-sourced context, admission per system) cover the read side of another unit's integration, and say nothing of writes, of calls that change another system, or of our own stores || Held (`survey.md` §6) |
