# Bootstrap — the integrations each act uses, in the What, 2026-12-10

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of the claude.ai project "Decision Driven Design", started by the project's coordinator. `prompt.md` carries Emil's message and the coordinator's notes verbatim |
| Principal | Emil (sole ratifier; ratifies by landing the branch) |
| Issue | [#135](https://github.com/mindovermachine-dev/decision-driven-design/issues/135). Every commit of the session carries `Refs #135` |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination (read only in this session) |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream base | `4439825`, head of `main` at arrival |
| Downstream branch | `claude/project-thread-ri4cvt` |
| Tool | Claude Code, a cloud session attached to the project thread |

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | This charter committed before any other change | Claude |
| G1 | The survey (what the What can say today about integrations and stores), predictions scored, and the proposals. Nothing under `core/`, `method/` or `applications/` changes before G1. Pushed, a draft pull request open | Claude; **stops for Emil** |
| G2 | The changes, on the rulings, by supersession | Claude; **stops for Emil** |
| Merge | Landing the branch | **Emil** |

## Scope at arrival

In scope: this session record; at G2 only, on the rulings, `what.md`, the vocabulary and shapes of
the edition the rulings name, a worked example, and the decision that files them. Out of scope:
product-cli's code and definition (#77 holds Draft 6), the How's bindings, Writ, canon in the
principle repository.

## Ids

Checked across every branch of both repositories at arrival (2026-12-10, 18:50 UTC), file names
and text both.

- **Upstream** (`actor-indexed-determination`, 28 branches): `DDD-dec-143` and `DDD-address-33`
  to `-35` are named on no branch.
- **Downstream** (92 branches): the highest decision file on any branch is `DDD-dec-142`; the
  highest claim file in the address family is `DDD-address-28`. `DDD-dec-143` and
  `DDD-address-33` to `-35` are named on no branch. `-29` to `-32` are allocated to #77 and #81.

The coordinator allocated **`DDD-dec-143`** and claim ids from **`DDD-address-33`**. They are
taken only at G2, and checked again then.
