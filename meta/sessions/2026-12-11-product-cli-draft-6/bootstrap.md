# Bootstrap — product-cli's definition, Draft 6, 2026-12-11

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | Interactive, from a claude.ai project thread. Rulings given on a decision card; `prompt.md` carries Emil's acts verbatim |
| Principal | Emil (sole ratifier; ratifies by landing the branch) |
| Issue | [#137](https://github.com/mindovermachine-dev/decision-driven-design/issues/137). Every commit of the session carries `Refs #137` |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream base | `4439825` — head of `main` at arrival; rebased onto #133's head `a1d42fb` after M-3 |
| Downstream branch | `claude/project-thread-azbznh` |
| Identity | `Claude (Emil) <claude+emil@okkels-klein.dk>`, signed with the key the container's environment carries; both agent emails are in `.github/identities.json`. The brief named `Claude <noreply@anthropic.com>`; the container is configured for the other, whose key GitHub verified for product-cli #194 on 2026-12-10 |
| Decision id | `DDD-dec-145`. 137 to 144 are taken by open pull requests #129 to #134, #136 and #139 (every remote branch scanned on 2026-12-11) |
| Stacked on | #133 at `a1d42fb` (`DDD-dec-140`, Draft 6), after M-3. This definition is therefore Draft 7 |
| Tool | Claude Code, a cloud session attached to the claude.ai project |

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | This charter committed before any other change | Claude |
| G1 | `rulings.md`; `DDD-dec-145` filed; the rulings applied to `product-definition.md` (Draft 7) and to `what.md` §2.3; `findings.md`, `successor-items.md`; predictions before each run; `scripts/ci.py` green; pushed, a pull request open | Claude; **stops for Emil** |
| G2 | Land the branch (`canon land`) | **Emil** |

## Scope at arrival

*Amended after M-3:* the decision is `DDD-dec-145`, the draft is Draft 7, and S-11 (#77) is out of scope, answered by #133.

In scope: `DDD-dec-145`; `applications/sdlc/product-cli/product-definition.md`; the canonical
document's paragraph in `applications/sdlc/what.md` §2.3; this session record, and its row in
`meta/sessions/README.md`.

Out of scope:
- `applications/sdlc/what/ontology.ttl` and `shapes.ttl`. The edition pin does not move. Q30
  sends admissions to an edition proposal.
- `applications/sdlc/authority.md`. Q5 and Q6 go beyond §5.3's text in the tool's profile only;
  whether §5.3 is amended is left to Emil (`findings.md`).
- S-11 (#77), ruled in #133 (`DDD-dec-140`). S-5, ruled in #131. #81. Every claim. Any change to product-cli, Varve or Writ.
