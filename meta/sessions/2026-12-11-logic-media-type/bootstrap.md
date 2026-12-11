# Bootstrap — the logic media type's subset and alternative emissions, 2026-12-11

Filled in at arrival and committed with `prompt.md` as the session's first commit on this branch.

| Parameter | Value |
|---|---|
| Invocation | Interactive, a claude.ai project thread. `prompt.md` carries Emil's messages verbatim |
| Principal | Emil (sole ratifier; ratifies by his `approve <head sha>` and the landing) |
| Issue | [#138](https://github.com/mindovermachine-dev/decision-driven-design/issues/138). Every commit carries `Refs #138` |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged |
| Downstream base | `4439825`, head of `main` at this branch's start |
| Downstream branch | `claude/project-thread-0zyjcw` |
| Identity | `Claude (Emil) <claude+emil@okkels-klein.dk>`, the session's signing key |
| Tool | Claude Code, a cloud session attached to the claude.ai project |

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | This charter committed before any other change | Claude |
| G1 | `DDD-dec-144` filed (`DDD-dec-125` has landed and is not edited); chapter 4's logic section and its row in "Where this comes from" amended; `scripts/ci.py` green; pushed | Claude; **stops for Emil's `approve`** |
| G2 | `main` fast-forwarded to the approved head | Emil |

## Scope at arrival

In scope: `DDD-dec-144`, amending `DDD-dec-125` R-3 on two points (the YAML subset; alternative
emissions); the sentences of `product-definition.md` that state them; this record and its index row.

Out of scope: the specification page and its suite, which are product-cli's (#179); the questions
that plan left for the page (emitted payloads, unset state, names in paths, the expression's
literals); a coverage shape for declared but unsimulated emissions, which would be an edition
proposal; `what.md`; any example file, any vector, the edition pin; any claim.
