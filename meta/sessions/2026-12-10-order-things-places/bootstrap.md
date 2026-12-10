# Bootstrap — the method's order, things and places, 2026-12-10

Filled in at arrival, 2026-12-10 at 16:20 UTC, and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of Emil's planning project, started from his message below. The project's coordinator, a Claude session, chose this issue for the thread; its note is kept below as a peer's instruction, not as Emil's words. `prompt.md` is the body of issue #93, verbatim, as fetched at arrival |
| Principal | Emil. He rules each proposal at G1, and at G2. Merging is his |
| Issue | [#93](https://github.com/mindovermachine-dev/decision-driven-design/issues/93), read in full at arrival. Opened 2026-11-22, last edited 2026-11-24 at 09:11 UTC. No comments. Every commit of this session carries `Refs #93` |
| Downstream base | Not `main`. The issue depends on #90 and #92, neither landed. The base is #92's branch `claude/project-thread-rx746x` at `28eeb40` (draft PR #126, G1 ruled 2026-12-10, G2 in progress), which sits on #90's branch at `1c0d31a` (PR #112, at G2), which sits on `main` at `bf563f6`. The coordinator's note asks for #92's branch. When #126 and #112 land, this branch is rebased onto `main` |
| Downstream branch | `claude/project-thread-1urlal`, from `28eeb40`. The name is the one the environment assigns. The remote branch of that name was at `bf563f6` (`main`), with no commits of its own and no pull request |
| Parallel work on the same file | #91 (PR #125) and #92 (PR #126, at G2) amend `method/make-an-act-map.md` at the same time; #96 starts in parallel from #92's branch. This session changes nothing under `method/` before G1, and keeps its G2 edits to new sections, so whichever lands second rebases |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination, read only |
| Upstream pin | `v5.15.2` in `graph/upstream.yaml`, tag at `084bce7`. Upstream `main` is also at `084bce7`. The project instructions' pin still holds |
| Toolchain | `python3` 3.13 with `scripts/requirements.txt` installed. `tools/canon` asks for .NET SDK 10.0.404 exactly; not needed before G2 |
| Method release | `v0.8.0`. The plugin `ddd-method` reads at that pin |

## Scope of this session

Deliverables 1 and 2 of #93. Then stop at G1 and report. Deliverable 3 waits for the G1 rulings.

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | `prompt.md` and this file committed before any other change | Claude |
| G1 | Deliverable 1, the session record, and deliverable 2, the proposals a to e. Each names its weakest point first, its falsifier, what it breaks and what it rests on. **Stop for Emil.** Report to the coordinator when G1 is ruled, since #94 and #95 follow | Claude; Emil rules |
| G2 | Deliverable 3 on the G1 rulings. A pull request against `main`, with the head to ratify named | Claude; Emil rules |
| Merge | Landing the branch | Emil |

## Decision and claim ids

Checked at arrival across every branch of both repositories: 85 remote branches downstream, 28 branches and every tag upstream.

| Id | Where it appears |
|---|---|
| Highest decision file on `main` | `DDD-dec-124` |
| `DDD-dec-125` to `-134` | Files or reservations on open branches and other threads. `DDD-dec-134` is #92's (`claude/project-thread-rx746x`) |
| `DDD-dec-135` | No file and no mention on any branch of either repository. The coordinator allocated it to this issue |
| `DDD-address-12`, `-13` | #90's branch |
| `DDD-address-14`, `-15` | Named in proposal by #102 (PR #124) |
| `DDD-address-16` | Named by both #92 (PR #126, ruled at its G1 2026-12-10) and #91 (PR #125, not ruled). A collision between those two threads; not this session's |
| `DDD-address-17` | Named by #91 (PR #125) |
| `DDD-address-18` onwards | No file and no mention on any branch of either repository |

The check is run again at filing.

## Deviations

| # | Deviation | Why |
|---|---|---|
| V-1 | The session is a project thread, not a Claude Code session started by a pasted message | The planning project now runs threads |
| V-2 | The model is not recorded here | Earlier sessions keep model identifiers out of files pushed to the repository |
| V-3 | `predictions.md` is not in this first commit | It is written before each later operation |
| V-4 | The base is an unlanded branch, two deep, not `main` | The issue depends on #90 and #92, and the coordinator asked for #92's branch as base |
| V-5 | #92's G1 ruling ("accept all recommendations", 2026-12-10 at 16:10 UTC) is not yet recorded on its branch at `28eeb40`. This session reads it from #92's thread, as Emil's choice on the decision card there | #92's G2 is running at the same time |

## Emil's message, verbatim

> go through all issues in decision driven design and see if they are still relevant and should be added to the repo. Then start threads for all issues and add them to decision driven design and come back for any approvals you need if any.

## The coordinator's note, verbatim

A peer Claude's instruction for this thread. Not Emil's words.

> Work GitHub issue #93 in mindovermachine-dev/decision-driven-design (project instructions apply: Claude proposes, Emil rules; stop at every gate). It follows #92 (G1 ruled, G2 in progress on draft PR #126, stacked on #90's PR #112) and #90 (DDD-dec-128). All amend method/make-an-act-map.md; base on #92's branch and expect rebases. #97 (DDD-dec-129) noted #93 proposes a different move order, which bears on 1.0. #94 and #95 follow yours; #95 also gets four SDLC data gaps #90 found. Taken ids: DDD-dec-126 to 134; use DDD-dec-135. Claim ids DDD-address-12 to 16 are taken. Verify across all branches of both repos at filing. Open a PR; do not merge.

## Added during the session

| # | What | When |
|---|---|---|
| V-6 | The coordinator allocated `DDD-address-19` and `-20` to this session, and said `DDD-address-12` to `-18` are taken elsewhere. The id table above, written at arrival, named `-18` onwards as free | 2026-12-10, 16:15 UTC |
| V-7 | #92's branch moved during the session (to `7ede5f6`, its G2). This session's commits add files under its own directory only, so the branch is rebased onto #92's head before it is pushed | 2026-12-10 |
