# Bootstrap — scope, demand and acts in the What, 2026-12-10

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of the claude.ai project "Decision Driven Design", started by the project's coordinator. `prompt.md` carries Emil's message and the coordinator's note verbatim |
| Principal | Emil (sole ratifier; ratifies by landing the branch) |
| Issue | [#81](https://github.com/mindovermachine-dev/decision-driven-design/issues/81). Every commit of the session carries `Refs #81` |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination (read only in this session) |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream base | `4439825` — head of `main` at arrival |
| Downstream branch | `claude/project-thread-fbpqxd` |
| Tool | Claude Code, a cloud session attached to the project thread |

## Gates

The issue's gates, unchanged.

| Gate | What | Who |
|---|---|---|
| G0 | This charter committed before any other change | Claude |
| G1 | After deliverable 3: the survey checked against the files (deliverable 1), the proposals (deliverable 2) and the effect on ruled material (deliverable 3). Nothing under `core/`, `method/` or `applications/` changes before G1. Pushed, a pull request open | Claude; **stops for Emil**, who rules each proposal and whether the What and the product definition land together or as two pull requests |
| G2 | After deliverable 4: the changes made by supersession on the rulings | Claude; **stops for Emil** |
| Merge | Landing the branch | **Emil** |

## Scope at arrival

As the issue states. In scope: this session record; at G2 only, on the rulings, `what.md`, the
vocabulary and shapes, a worked example, `product-definition.md` as a new draft, and the decision
that files them. Out of scope: product-cli's code, the How, Writ, Deed, the PDLC and SDLC act maps,
canon in the principle repository, `tools/canon`.

## Ids

Checked across every branch of both repositories at arrival (2026-12-10, 18:30 UTC).

- **Upstream** (`actor-indexed-determination`, 27 branches): the highest decision file on any
  branch is `DDD-dec-39`.
- **Downstream** (88 branches): the highest id named anywhere is `DDD-dec-138` (#95, allocated,
  not filed) and `DDD-address-26` (#95). `DDD-dec-139` and `-140` are named on no branch; the
  coordinator holds them for other threads.
- Found at arrival: `DDD-dec-137` is filed on two branches, by PR #129 (#94) and PR #131. Told to
  the coordinator. Not this session's to resolve.

The coordinator allocated **`DDD-dec-141`** and claim ids from **`DDD-address-31`**. Both are
named on no branch of either repository. They are taken only at G2, and checked again then.

## What #81 says to report at G1

Which of #90, #93 and #94 have landed. At arrival none has: #90 is PR #112, #93 is PR #128, #94
is PR #129, all open. Also open and bearing on this issue: #104's sdlc edition 2 (PR #111, which
places a new edition at `applications/sdlc/what/edition-2/`), and #60's `DDD-dec-126` (PR #108,
where triggers enter).

## The baseline

`python3 applications/sdlc/what/check.py` on `4439825`, before any change: 87 ok or notes, 0
failures or skips. `acme-shop-5.ttl` conforms with no findings.
