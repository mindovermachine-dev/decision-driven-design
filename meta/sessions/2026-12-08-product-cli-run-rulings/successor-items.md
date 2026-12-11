# Successor items — the rulings for product-cli's steps 1 to 8 run, 2026-12-08

Work this session's rulings require and did not do, and what the run still waits on. Each is its
own piece of work.

| # | Item | Rests on | Where |
|---|---|---|---|
| S-1 | Approve #76's plan, so that D1.21 is amended and product-cli step 1 can start | Emil's rulings of 2026-11-12 on product-cli#169 | this repository, #76 |
| S-2 | Check R-5's wire-name rule against the rule the #169 plan proposed (Q5), and state the rule in product-cli's lift ADR | DDD-dec-125 R-5; findings.md F-1 | product-cli#169 |
| S-3 | Rule the verbs for keys: add, rotate, close | DDD-dec-125 R-1; findings.md F-4 | `product-definition.md` chapter 3; before step 4 |
| S-4 | Rule the draft log's header against `authority.md` §6.1, and whether a write refused for a shape is one of its refused attempts | DDD-dec-125 R-1; findings.md F-4 | `product-definition.md`, `authority.md` §6.1; before step 4 |
| S-5 | Rule whether two logs may each found a genesis naming one product | findings.md F-3 | `authority.md` §2.2, §6.3 |
| S-6 | The authority profile's rework to roles and scopes over decision kinds; then the second stage in the definition | DDD-dec-117; DDD-dec-125 R-1 | `authority.md` §3.1, §3.2, Appendix B; S-5 of `2026-11-08-specification-feasibility` |
| S-7 | Assign the canonical document's format IRI | DDD-dec-125 R-4 | `what.md` §2.3 or §7.1; then Writ #22 |
| S-8 | The logic media type's specification page and conformance suite, from R-3's subset and grammar | DDD-dec-125 R-3 | product-cli, before step 6 |
| S-9 | product-cli ADRs: the six added kinds in the node-kind generator; the layout computed in the host; how the tool asks the author's signer under Native AOT | DDD-dec-125 R-2, R-6, R-1 | product-cli `docs/decisions/` |
| S-10 | product-cli: amend ADR-0014 for a chained run, and record its departures from the SDLC | DDD-dec-125 R-7 | product-cli `docs/decisions/` |
| S-11 | Answer #77 | findings.md F-5 | `product-definition.md` chapter 3; before step 4 |
| S-12 | Rule #81, and say whether it lands before or after product-cli's run | findings.md F-5 | this repository, #81 |
| S-13 | The unvetted state and the vetting decision in product-cli's definition | DDD-dec-116; S-3 of `2026-11-08-specification-feasibility` | `product-definition.md` |
| S-14 | The claude.ai project's instructions: hard constraint 5 | findings.md F-8 | Emil |
