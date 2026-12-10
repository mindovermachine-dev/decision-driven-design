# Bootstrap — the four states at each act, 2026-12-10

Filled in at arrival, 2026-12-10 at 15:45 UTC, and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of Emil's planning project, started from his message below. The project's coordinator, a Claude session, chose this issue for the thread; its note is kept below as a peer's instruction, not as Emil's words. `prompt.md` is the body of issue #91, verbatim, as fetched at arrival |
| Principal | Emil. He rules each proposal at G1, and at G2. Merging is his |
| Issue | [#91](https://github.com/mindovermachine-dev/decision-driven-design/issues/91), read in full at arrival. Last edited 2026-11-24 at 09:02 UTC. No comments. Every commit of this session carries `Refs #91` |
| Depends on | #90, as the issue says. #90 is at G2 in PR #112, head `1c0d31a`, not merged. It filed `DDD-dec-128`, `DDD-address-12` and `-13`, and amended the live card with "What we act on", "Readings", "The six questions" and "The readings check". This issue builds on those sections |
| Downstream base | `1c0d31a`, the head of #90's branch `claude/project-thread-q1079t`, which is `main` at `bf563f6` plus #90's seven commits. `origin/main` was fetched at arrival and read `bf563f6`. The issue names `1ecf914`, then `e334ec1` in its update; both are ancestors of `bf563f6` |
| Downstream branch | `claude/project-thread-srnweq`, new, from `1c0d31a`. The name is the one the environment assigns. When #112 lands, this branch is rebased onto `main` |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination, read only |
| Upstream pin | `v5.15.2` in `graph/upstream.yaml`, tag at `084bce7`. The project instructions' pin still holds |
| Toolchain | `python3` 3.13, and `dotnet` SDK 10.0.405. `tools/canon` asks for 10.0.404 exactly; #90's thread installed 10.0.404 into a scratch directory for it |
| Method release | `v0.8.0`. The plugin `ddd-method` reads at that pin |
| In flight elsewhere | #92 (map, tree and process) runs in parallel on the same file, `method/make-an-act-map.md`, so edits here are surgical and a rebase is expected. #82 (the four states verify a finished map) follows this issue. #102 holds `DDD-dec-132` by the coordinator's allocation |

## Scope of this session

Deliverables 1 and 2 of #91. Then stop at G1 and report. Deliverable 3 waits for the G1 rulings.

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | `prompt.md` and this file committed before any other change | Claude |
| G1 | Deliverable 1, the session record, and deliverable 2, the proposals. Each names its weakest point first, its falsifier, what it breaks and what it rests on. **Stop for Emil** | Claude; Emil rules |
| G2 | Deliverable 3 on the G1 rulings. A pull request against `main`, with the head to ratify named. Say whether a method release and a re-pin of the plugin follow (`DDD-dec-121`) | Claude; Emil rules |
| Merge | Landing the branch | Emil |

## Decision and claim ids

Checked at arrival across every remote branch of both repositories.

| Id | Where it appears |
|---|---|
| `DDD-dec-125` to `-131` | One file each, on seven different branches (PRs #106 to #114). Not this session's |
| `DDD-dec-132` | No file on any branch. Allocated to #102 by the coordinator |
| `DDD-dec-133` | No file on any branch. Allocated to this issue by the coordinator. A peer's allocation, not a ruling |
| `DDD-address-14` onwards | No file on any branch. `DDD-address-12` and `-13` are on #90's branch only |
| Upstream | No `DDD-dec-12x` or `-13x` on any branch |

The check is run again at filing.

## Deviations

| # | Deviation | Why |
|---|---|---|
| V-1 | The session is a project thread, not a Claude Code session started by a pasted message | As #90's session, V-1 |
| V-2 | The model is not recorded here | Earlier sessions keep model identifiers out of files pushed to the repository |
| V-3 | `predictions.md` is not in this first commit | It is written before each later operation |
| V-4 | The base is an unmerged branch, not `main` | The issue depends on #90, and the coordinator's note asks for #90's branch as the base |

## Emil's message, verbatim

> go through all issues in decision driven design and see if they are still relevant and should be added to the repo. Then start threads for all issues and add them to decision driven design and come back for any approvals you need if any.

## The coordinator's note, verbatim

A peer Claude's instruction for this thread. Not Emil's words.

> Work GitHub issue #91 in mindovermachine-dev/decision-driven-design (project instructions apply: Claude proposes, Emil rules; stop at every gate). It builds on #90 (DDD-dec-128, DDD-address-12/13, PR #112 at head 1c0d31a, not yet merged): base on that branch. Its live card's new sections "What we act on", "Readings", "The six questions", "The readings check" are your foundation. #92 runs in parallel on the same file, method/make-an-act-map.md, so keep edits surgical and expect a rebase. #82 follows yours. Decision ids 126–131 are taken; use DDD-dec-133 (132 is #102's), verifying across all branches of both repos at filing. Open a PR; do not merge.
