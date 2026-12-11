# Bootstrap — the SDLC as mapped, 2026-12-10

Filled in at arrival, 2026-12-10 at 17:10 UTC, and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of Emil's planning project, started from his message below. The project's coordinator, a Claude session, chose this issue for the thread; its note is kept below as a peer's instruction, not as Emil's words. `prompt.md` is the body of issue #95, verbatim, as fetched at arrival |
| Principal | Emil. He rules each proposal at G1, and at G2. Merging is his |
| Issue | [#95](https://github.com/mindovermachine-dev/decision-driven-design/issues/95), read in full at arrival. Opened 2026-11-22, last edited 2026-11-24 at 09:04 UTC. No comments. Every commit of this session carries `Refs #95` |
| Downstream base | Not `main`. The issue depends on #90 to #93, none landed. The base is #93's branch `claude/project-thread-1urlal` at `46ff5c9` (draft PR #128, G1 ruled 2026-12-10 at 17:05 UTC, G2 running), on #92's branch `claude/project-thread-rx746x` at `7ede5f6` (PR #126, at G2), on #90's branch `claude/project-thread-q1079t` at `1c0d31a` (PR #112, at G2), on `main` at `bf563f6`. #91 (PR #125) is stacked on #90's branch beside #92 and is not in this base. When the branches below land, this branch is rebased onto `main` |
| Downstream branch | `claude/project-thread-xq1v02`, from `46ff5c9`. The name is the one the environment assigns |
| Parallel work | #93's G2 files `DDD-dec-135`, `DDD-address-19` and `-20` and amends `method/make-an-act-map.md` at the same time. #94 (the audit log and the event source) starts in parallel. This session changes nothing outside its own directory before G1 |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination, read only |
| Upstream pin | `v5.15.2` in `graph/upstream.yaml`. Upstream `main` is at `084bce7`, the tag's commit. The project instructions' pin still holds |
| Toolchain | `python3` with `scripts/requirements.txt`. `tools/canon` asks for .NET SDK 10.0.404 exactly; not needed before G2 |

## Scope of this session

Deliverables 1 and 2 of #95. Then stop at G1 and report. Deliverable 3 waits for the G1 rulings.

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | `prompt.md` and this file committed before any other change | Claude |
| G1 | Deliverable 1, the session record, and deliverable 2, the proposals a to f. Each names its weakest point first, its falsifier, what it breaks and what it rests on. **Stop for Emil** | Claude; Emil rules |
| G2 | Deliverable 3 on the G1 rulings: `applications/sdlc/` changed by supersession, and one change in the acme shop carried from request to release. A pull request against `main`, with the head to ratify named | Claude; Emil rules |
| Merge | Landing the branch | Emil |

## Decision and claim ids

Checked at arrival across every remote branch of both repositories (downstream 86 branches, upstream 28 branches and its tags).

| Id | Where it appears |
|---|---|
| `DDD-dec-138` | No file and no mention on any branch of either repository. The coordinator allocated it to this issue |
| `DDD-dec-137`, `-139` | Not named anywhere either. Not this session's |
| `DDD-address-19`, `-20` | #93's, ruled at its G1, being filed on its branch |
| `DDD-address-21` to `-24` | Not named on any branch. The coordinator's allocation reserves the range below `-25` for other threads |
| `DDD-address-25`, `-26` | No file and no mention on any branch. Allocated to this issue by the coordinator, "if needed" |

The check is run again at filing.

## Deviations

| # | Deviation | Why |
|---|---|---|
| V-1 | The session is a project thread, not a Claude Code session started by a pasted message | The planning project now runs threads |
| V-2 | The model is not recorded here | Earlier sessions keep model identifiers out of files pushed to the repository |
| V-3 | `predictions.md` is not in this first commit | It is written before each later operation |
| V-4 | The base is an unlanded branch, three deep, not `main` | The issue depends on #90 to #93, and the coordinator asked for #93's branch as base |
| V-5 | #93's G1 ruling ("Accept all recommendations", chosen on a decision card, 2026-12-10 at 17:05 UTC) is not yet on its branch at `46ff5c9`. This session reads it from #93's thread | #93's G2 runs at the same time |

## Emil's message, verbatim

> go through all issues in decision driven design and see if they are still relevant and should be added to the repo. Then start threads for all issues and add them to decision driven design and come back for any approvals you need if any.

## The coordinator's note, verbatim

A peer Claude's instruction for this thread. Not Emil's words.

> Work GitHub issue #95 in mindovermachine-dev/decision-driven-design (project instructions apply: Claude proposes, Emil rules; stop at every gate). It follows #93 (G1 ruled; G2 on draft PR #128, stacked on #126 and #112). Base on #93's branch. Inputs found by earlier threads for #95: #90 (PR #112) found four gaps in the SDLC data via the "write code" (o5) example; #93 (PR #128) found no axis names the thing acted on, outcome values lack "unknown", and no act applies infrastructure. Read those session files. #94 runs in parallel. Ids: use DDD-dec-138; claim ids DDD-address-25 and -26 if needed. Verify across all branches of both repos at filing. Open a PR; do not merge.

## Added during the session

| # | What | When |
|---|---|---|
| V-6 | #93's branch moved to its G2 head `7dcc13d` (`DDD-dec-135`, `DDD-address-19` and `-20` filed, the live card amended). This session's commits add files under its own directory only, so the branch was rebased onto `7dcc13d` before the proposals were written | 2026-12-10, 17:15 UTC |
