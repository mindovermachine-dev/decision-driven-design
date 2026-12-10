# Bootstrap — the shape of an organisation, 2026-12-10

Filled in at arrival, 2026-12-10 at 16:15 UTC, and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of Emil's planning project, started from his message below. The project's coordinator, a Claude session, chose this issue for the thread; its note is kept below as a peer's instruction, not as Emil's words. `prompt.md` is the body of issue #96, verbatim, as fetched at arrival |
| Principal | Emil. He rules each proposal at G1, and at G2. Merging is his |
| Issue | [#96](https://github.com/mindovermachine-dev/decision-driven-design/issues/96), read in full at arrival. Last edited 2026-11-24 at 09:02 UTC. No comments. Every commit of this session carries `Refs #96` |
| Downstream base | Not `main`. The issue depends on #92, which is not landed. The base is #92's branch `claude/project-thread-rx746x` at `28eeb40` (draft PR #126), which sits on #90's branch at `1c0d31a` (PR #112), which sits on `main` at `bf563f6`. #92's G1 was ruled on 2026-12-10 at 16:10 UTC ("Accept all recommendations", per #92's thread); its G2 is in progress and not yet pushed. When #92 lands, this branch is rebased onto `main` |
| Downstream branch | `claude/project-thread-pa67h7`, from `28eeb40`. The name is the one the environment assigns |
| Parallel work | #93 runs in another thread at the same time. #92's G2 amends `method/make-an-act-map.md`. This session changes nothing outside its own session directory before G1, and at G2 touches only `applications/organizations/` and `core/` |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination, read only |
| Upstream pin | `v5.15.2` in `graph/upstream.yaml`. Upstream `main` is at `084bce7`, the tag's commit. The project instructions' pin still holds |
| Toolchain | `python3` 3.13 with `scripts/requirements.txt` installed; `dotnet` SDK 10.0.405. `tools/canon` asks for 10.0.404 exactly, so canon runs in CI |

## Scope of this session

Deliverables 1 and 2 of #96. Then stop at G1 and report. Deliverable 3 waits for the G1 rulings.

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | `prompt.md` and this file committed before any other change | Claude |
| G1 | Deliverable 1, the session record, and deliverable 2, the proposals a to c. Each names its weakest point first, its falsifier, what it breaks and what it rests on. **Stop for Emil** | Claude; Emil rules |
| G2 | Deliverable 3 on the G1 rulings. A pull request against `main`, with the head to ratify named | Claude; Emil rules |
| Merge | Landing the branch | Emil |

## Decision and claim ids

Checked at arrival across every branch of both repositories: 85 remote branches downstream, every branch and tag upstream.

| Id | Where it appears |
|---|---|
| `DDD-dec-125` to `-131` | Files on open branches only |
| `DDD-dec-132` to `-135` | Allocated by the coordinator to other threads (#102, #91, #92, #93) |
| `DDD-dec-136` | No file and no mention on any branch of either repository. The coordinator allocated it to this issue |
| `DDD-org-01` to `-04` | `main`. The four claims of `applications/organizations/` |
| `DDD-org-05` | No file and no mention on any branch of either repository |

The check is run again at filing.

## Deviations

| # | Deviation | Why |
|---|---|---|
| V-1 | The session is a project thread, not a Claude Code session started by a pasted message | The planning project now runs threads |
| V-2 | The model is not recorded here | Earlier sessions keep model identifiers out of files pushed to the repository |
| V-3 | `predictions.md` is not in this first commit | It is written before each later operation |
| V-4 | The base is an unlanded branch, not `main` | The issue depends on #92, and the coordinator asked for #92's branch as base |
| V-5 | After G0 and the first predictions were committed, this branch was rebased onto #92's G2 head, `7ede5f6`, which files `DDD-dec-134` and `DDD-address-16` and retires `DDD-address-08`. The two commits were replayed unchanged; this row is the only later edit to this file | #92's thread reported its G2 filing at 16:16 UTC. The record and proposals were written against `28eeb40` and checked against `7ede5f6` before commit |

## Emil's message, verbatim

> go through all issues in decision driven design and see if they are still relevant and should be added to the repo. Then start threads for all issues and add them to decision driven design and come back for any approvals you need if any.

## The coordinator's note, verbatim

A peer Claude's instruction for this thread. Not Emil's words.

> Work GitHub issue #96 in mindovermachine-dev/decision-driven-design (project instructions apply: Claude proposes, Emil rules; stop at every gate). It follows #92 (G1 ruled, G2 in progress on draft PR #126, stacked on #90's PR #112). Base on #92's branch. #93 runs in parallel. Taken ids: DDD-dec-126 to 135; use DDD-dec-136. Claim ids DDD-address-12 to 16 are taken. Verify across all branches of both repos at filing. Open a PR; do not merge.
