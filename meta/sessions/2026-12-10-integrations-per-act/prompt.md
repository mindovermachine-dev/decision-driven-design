# Prompt — the integrations each act uses, in the What, 2026-12-10

The session prompt, verbatim. Per `DDD-dec-20`, this file is committed before any other file
changes, so the session's scope is fixed at arrival.

The work is issue [#135](https://github.com/mindovermachine-dev/decision-driven-design/issues/135),
"The What names the integrations each act uses, data stores included", opened by this session to
record Emil's words. The session was started from the claude.ai project "Decision Driven Design"
by the project's coordinator, on Emil's message below.

## Emil's message, 2026-12-10 18:40 UTC, verbatim

> So I think for the product framework - we need to have the integrations that a given  act in the
> act map is using or going to use. Without it we cant build the solution from the specification.
> And the data store is considered an integration

## The coordinator's notes, 2026-12-10 18:40 UTC, verbatim

A Claude session's words, not Emil's. They carry no ruling.

> Emil's message is a new requirement for the What (applications/sdlc, the product framework): each
> act in the act map must name the integrations it uses or will use, and data stores count as
> integrations. Without this the solution can't be built from the specification. Treat his words
> as his stated position. The exact wording of the rule and how it's modelled are for you to
> propose under project rules (Claude proposes, Emil rules; stop at gates). First open a GitHub
> issue in mindovermachine-dev/decision-driven-design that records his words verbatim. Then draft
> G1 proposals.
> Related in-flight work that you must read and not collide with:
> - #81 (PR #134): scope, demand and acts in the What. It is filing DDD-dec-141 and
>   DDD-address-31, and makes "system" a ground axis of an act site.
> - #104 (PR #111): edition 2 in what/edition-2/. It found that a residency demand can't yet say
>   which data stores it applies to, and its F-23 needs an applicability-predicate encoding.
> - #93 (PR #128): rules that place belongs to the arrangement, not the address.
> - #94 (PR #129): outside-system acts.
> - #77 (PR #133): writing product-cli Draft 6.
> Decision ids up to 142 are allocated. Use DDD-dec-143, and take claim ids from DDD-address-33.
> Verify both across all branches of both repos at filing. Open a draft PR. Do not merge.

> Context from project memory, from Emil's earlier stated positions in Nov 2026. These are working
> notes, not rulings, so check them against the repo.
> - He wants specification constraints, such as which data can be used and which integrations are
>   available, in the product framework, so that product-cli can do feasibility. He sees this as an
>   organisational (Conway) problem.
> - Each such constraint is a dependency and must be loosely coupled. It has a What layer and a How
>   layer, and the How decides feasibility.
> - Vetting is per system, not per domain. The unit is the whole ground-sourced context: if one
>   entity from an integration can be had, all of them can.
> - Integrations sit behind OAuth2, so access is the data owner's decision, separate from
>   feasibility.
> - Ground that the How has vetted becomes What entities that can be reused.
> The existing issue #119 (specification feasibility) may overlap. Check it, and link it or fold
> this work in as fits.
