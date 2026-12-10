# Bootstrap — landing the product-cli run's definition changes, 2026-12-10

Filled in at arrival and committed with `prompt.md` as the session's first commit on this branch.

| Parameter | Value |
|---|---|
| Invocation | Interactive, a claude.ai project thread. `prompt.md` carries Emil's messages verbatim |
| Principal | Emil (sole ratifier; ratifies by his `approve <head sha>` and the landing) |
| Issue | [#105](https://github.com/mindovermachine-dev/decision-driven-design/issues/105). Every commit carries `Refs #105` |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged |
| Downstream base | `4439825`, head of `main` at this branch's start: #106 and #107 landed through #113 before these points were applied |
| Downstream branch | `claude/project-thread-ihy6o6` |
| Identity | `Claude <noreply@anthropic.com>`, the session's own signing key, as on #106 |
| Tool | Claude Code, a cloud session attached to the claude.ai project |

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | This charter committed before any other change | Claude |
| G1 | `DDD-dec-139` filed with A-1 to A-3 (`DDD-dec-125` has landed and is not edited); the two-foundings *(open)* marks closed in `product-definition.md` and `authority.md`; `scripts/ci.py` green; pushed | Claude; **stops for Emil's `approve`** |
| G2 | `main` fast-forwarded to the approved head | Claude, on Emil's instruction "then you land it" |

## Scope at arrival

In scope: `DDD-dec-139`, ruling the three points `DDD-dec-125` left for review; the sentences of `product-definition.md`
and `authority.md` that state them as open; this record and its index row.

Out of scope: everything else in `DDD-dec-125`; D1.21 (landed); #77, #81; any claim; product-cli,
Varve and Writ.
