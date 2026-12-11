# Bootstrap — everything that names a numbered step points at the live card, 2026-12-10

Filled in at arrival, 2026-12-10 at 14:20 UTC, and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A Claude Code thread in Emil's planning project, started by the project's coordinator on Emil's message of 2026-12-10, 14:06 UTC (below, verbatim). `prompt.md` is the body of issue #98, verbatim |
| Principal | Emil. He rules step 3's proposals at G1, and the whole at G2. Merging is his |
| Issue | [#98](https://github.com/mindovermachine-dev/decision-driven-design/issues/98), read in full at arrival. It had no comments. Every commit of this session carries `Refs #98` |
| Dependency | #88, landed as #89 (`DDD-dec-124`, merged at `e334ec1`). Checked: `e334ec1` is an ancestor of `main` |
| Downstream base | `main` at `bf563f6`, fetched at arrival |
| Downstream branch | `claude/project-thread-74e2ds`, from `main` at `bf563f6` |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination, read only |
| Upstream pin | `v5.15.2` in `graph/upstream.yaml`. Upstream `main`'s latest tag is also `v5.15.2`. Unchanged by this session |
| Toolchain | `dotnet` and `python3` are installed, so the whole `validate` workflow can be run locally |

## Scope of this session

Deliverables 1 to 3, with deliverable 3 as proposals only. Then stop at G1 and report. Deliverables 4 to 8 wait for the G1 rulings.

**Item 7 is dropped.** The coordinator's triage of 2026-12-10 (at `bf563f6`) found it done: `README.md` line 8 names `v0.8.0`, the current release. Checked at arrival: it does. Nothing is changed for item 7.

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | `prompt.md` and this file committed before any other change | Claude |
| G1 | Deliverables 1 and 2 done; deliverable 3's two proposals, each with its weakest point first. **Stop for Emil** | Claude; Emil rules |
| G2 | Deliverables 3 (on the rulings), 4, 5, 6 and 8, with the whole `validate` workflow passing | Not this session's until G1 is ruled |
| Merge | Landing the branch | Emil |

## Decision and claim ids

Checked at arrival across every branch of both repositories: 74 remote branches downstream, 28 upstream.

| Id | Where |
|---|---|
| Highest decision file on `main` | `DDD-dec-124` |
| `DDD-dec-125` | A file on `claude/product-cli-run-rulings-2026-12-08` (PR #106, issue #105). Not this session's |
| `DDD-dec-126` onwards | No file and no mention on any branch of either repository |
| Highest upstream | `DDD-dec-39`, on any branch |

No decision is filed before G1. If one is needed after it, the check is run again before filing.

## Deviations

| # | Deviation | Why |
|---|---|---|
| V-1 | The branch name is the thread's, not a descriptive one | The environment fixes the branch this thread may push to |
| V-2 | The model is not recorded here | Earlier sessions keep model identifiers out of files pushed to the repository (2026-11-20 bootstrap, V-2) |

## The message that started this, verbatim

Emil, 2026-12-10, 14:06 UTC, in the project chat:

> go through all issues in decision driven design and see if they are still relevant and should be
> added to the repo. Then start threads for all issues and add them to decision driven design and
> come back for any approvals you need if any.

The coordinator's note to this thread: work #98 into the repository following the project instructions (Claude proposes, Emil rules; stop at every gate); item 7 is already done, so drop it; re-check every branch of both repositories for ids at filing time; open a pull request for Emil's review and do not merge.
