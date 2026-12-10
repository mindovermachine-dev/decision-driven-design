# Bootstrap — the two open questions from the C4-style views (#60), 2026-12-10

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | Interactive, gated. A thread of the claude.ai project "Decision Driven Design", opened by the project's coordinating session on Emil's instruction of 2026-12-10 |
| Principal | Emil (sole ratifier; ratifies by landing the branch) |
| Issue | [#60](https://github.com/mindovermachine-dev/decision-driven-design/issues/60), Q-C1 and Q-C2. Every commit of the session carries `Refs #60` |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination (read only in this session) |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream repo | github.com/mindovermachine-dev/decision-driven-design |
| Downstream base | `bf563f6` — head of `main` at arrival |
| Downstream branch | `claude/project-thread-22377w` |
| Tool | Claude Code, a cloud session attached to the project thread |

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | This charter committed before any other change | Claude |
| G1 | `proposals.md`: Q-C1 and Q-C2, each with its weakest point, a falsifier and what it breaks; predictions; pushed, a pull request open | Claude; **stops for Emil's rulings** |
| G2 | The rulings recorded verbatim in `rulings.md`; the decision filed at the next free id, checked across every branch of both repositories at filing; the rulings applied to `what.md`; `scripts/ci.py` green | Claude; **stops for Emil** |
| G3 | Land the branch | **Emil** |

## Scope at arrival

In scope: the prose of `applications/sdlc/what.md` the rulings change; one decision under
`core/decisions/`; this session record, and its row in `meta/sessions/README.md`.

Out of scope:
- `applications/sdlc/what/ontology.ttl` and `shapes.ttl`. Edition 1 is tagged and read-forever
  (`DDD-dec-113` E-6); any check or vocabulary change a ruling implies is recorded as a successor
  item for the next edition, not made here.
- The pinned examples under `what/examples/`.
- product-cli's level-2 view itself, and any change to product-cli, Varve or Writ.
- Every claim.

## Decision ids

Checked across every branch of both repositories at arrival (2026-12-10 14:20 UTC).

- **Upstream** (`actor-indexed-determination`, 28 refs): the highest decision id on any branch is
  `DDD-dec-39`.
- **Downstream** (74 refs): the highest decision file is `DDD-dec-125`, on
  `claude/product-cli-run-rulings-2026-12-08` (PR #106, not landed). No branch names an id above
  it. `DDD-dec-126` was free at arrival. It is not reserved: parallel sessions race, so the id is
  checked again at G2, when it is filed.
