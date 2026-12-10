# Bootstrap — map, tree and process, 2026-12-10

Filled in at arrival, 2026-12-10 at 15:40 UTC, and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of Emil's planning project, started from his message below. The project's coordinator, a Claude session, chose this issue for the thread; its note is kept below as a peer's instruction, not as Emil's words. `prompt.md` is the body of issue #92, verbatim, as fetched at arrival |
| Principal | Emil. He rules each proposal at G1, and at G2. Merging is his |
| Issue | [#92](https://github.com/mindovermachine-dev/decision-driven-design/issues/92), read in full at arrival. Last edited 2026-11-24 at 09:02 UTC. No comments. Every commit of this session carries `Refs #92` |
| Downstream base | Not `main`. The issue depends on #90, which is not landed. The base is #90's branch `claude/project-thread-q1079t` at `1c0d31a` (PR #112, at G2, not merged), which sits on `main` at `bf563f6`. The coordinator's note asks for that base. When #112 lands, this branch is rebased onto `main` |
| Downstream branch | `claude/project-thread-rx746x`, from `1c0d31a`. The name is the one the environment assigns |
| Parallel work on the same file | #91 amends `method/make-an-act-map.md` in another thread at the same time. This session changes nothing under `method/` before G1, and keeps its G2 edits to new sections, so the second to land rebases |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination, read only |
| Upstream pin | `v5.15.2` in `graph/upstream.yaml`, tag at `084bce7`. Upstream `main` is also at `084bce7`. The project instructions' pin still holds |
| Toolchain | `python3` 3.13, `dotnet` SDK 10.0.405. `tools/canon` asks for 10.0.404 exactly; the project's memory says to install 10.0.404 into `/tmp` if canon is needed |
| Method release | `v0.8.0`. The plugin `ddd-method` reads at that pin |

## Scope of this session

Deliverables 1 and 2 of #92. Then stop at G1 and report. Deliverable 3 waits for the G1 rulings.

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | `prompt.md` and this file committed before any other change | Claude |
| G1 | Deliverable 1, the session record, and deliverable 2, the proposals a to e. Each names its weakest point first, its falsifier, what it breaks and what it rests on. **Stop for Emil.** Report to the coordinator that G1 is ruled, since #93 and #96 follow | Claude; Emil rules |
| G2 | Deliverable 3 on the G1 rulings. A pull request against `main`, with the head to ratify named | Claude; Emil rules |
| Merge | Landing the branch | Emil |

## Decision and claim ids

Checked at arrival across every branch of both repositories: 83 remote branches downstream, 28 branches and every tag upstream.

| Id | Where it appears |
|---|---|
| Highest decision file on `main` | `DDD-dec-124` |
| `DDD-dec-125` to `-131` | Files on open branches only (#106, #108, #114, #112, #109, #110, #111) |
| `DDD-dec-132`, `-133` | No file. The coordinator says both are taken by other threads |
| `DDD-dec-134` | No file and no mention on any branch of either repository. The coordinator allocated it to this issue |
| `DDD-address-12`, `-13` | #90's branch only |
| `DDD-address-14` | No file. Named in proposal by #102's session (PR #124, `meta/sessions/2026-12-10-constraint-sets/proposals.md`). Treated as taken |
| `DDD-address-15` onwards | No file and no mention on any branch of either repository |

The check is run again at filing.

## Deviations

| # | Deviation | Why |
|---|---|---|
| V-1 | The session is a project thread, not a Claude Code session started by a pasted message | The planning project now runs threads |
| V-2 | The model is not recorded here | Earlier sessions keep model identifiers out of files pushed to the repository |
| V-3 | `predictions.md` is not in this first commit | It is written before each later operation |
| V-4 | The base is an unlanded branch, not `main` | The issue depends on #90, and the coordinator asked for #90's branch as base |

## Emil's message, verbatim

> go through all issues in decision driven design and see if they are still relevant and should be added to the repo. Then start threads for all issues and add them to decision driven design and come back for any approvals you need if any.

## The coordinator's note, verbatim

A peer Claude's instruction for this thread. Not Emil's words.

> Work GitHub issue #92 in mindovermachine-dev/decision-driven-design (project instructions apply: Claude proposes, Emil rules; stop at every gate). It builds on #90 (DDD-dec-128, DDD-address-12/13, PR #112 at head 1c0d31a, not yet merged): base on that branch and its live card sections. #91 runs in parallel on the same file, method/make-an-act-map.md, so keep edits surgical and expect a rebase. #93 and #96 follow yours; report when G1 is ruled. Note: #99's thread flagged that changing the card (T-9 to T-11) may route through #92. Decision ids up to 133 are taken; use DDD-dec-134, verifying across all branches of both repos at filing. Open a PR; do not merge.
