# Bootstrap — the audit log and the event source, 2026-12-10

Filled in at arrival, 2026-12-10 at 17:10 UTC, and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of Emil's planning project, started from his message below. The project's coordinator, a Claude session, chose this issue for the thread; its note is kept below as a peer's instruction, not as Emil's words. `prompt.md` is the body of issue #94, verbatim, as fetched at arrival |
| Principal | Emil. He rules each proposal at G1, and at G2. Merging is his |
| Issue | [#94](https://github.com/mindovermachine-dev/decision-driven-design/issues/94), read in full at arrival. Opened 2026-11-22, last edited 2026-11-24 at 09:02 UTC. No comments. Every commit of this session carries `Refs #94` |
| Downstream base | Not `main`. The issue depends on #93, not landed. The base is #93's branch `claude/project-thread-1urlal` at `46ff5c9` (draft PR #128, G1 ruled "accept all recommendations" on 2026-12-10 at 17:05 UTC, G2 starting), which sits on #92's branch (PR #126), on #90's (PR #112), on `main` at `bf563f6`. When those land, this branch is rebased onto `main` |
| Downstream branch | `claude/project-thread-24tqpl`, from `46ff5c9`. The name is the one the environment assigns. The remote branch of that name was at `bf563f6` (`main`), with no commits of its own and no pull request |
| Parallel work | #93's G2 runs at the same time on its branch and will amend `method/make-an-act-map.md`. #95 runs in parallel. This session changes nothing outside its own directory before G1 |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination, read only |
| Upstream pin | `v5.15.2` in `graph/upstream.yaml`. The project instructions' pin still holds |
| Toolchain | `python3` 3.13 with `scripts/requirements.txt`. `rdflib` is not installed in this container; the probe reads Turtle by line |

## Scope of this session

Deliverables 1 and 2 of #94. Then stop at G1 and report. Deliverable 3 waits for the G1 rulings.

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | `prompt.md` and this file committed before any other change | Claude |
| G1 | Deliverable 1, the session record, and deliverable 2, the proposals a to e. Each names its weakest point first, its falsifier, what it breaks and what it rests on. **Stop for Emil** | Claude; Emil rules |
| G2 | Deliverable 3 on the G1 rulings. A pull request against `main`, with the head to ratify named | Claude; Emil rules |
| Merge | Landing the branch | Emil |

## Decision and claim ids

Checked at arrival across every remote branch of this repository and every branch (28) and tag of the upstream repository.

| Id | Where it appears |
|---|---|
| `DDD-dec-137` | No file and no mention anywhere. The coordinator allocated it to this issue |
| `DDD-address-23`, `-24` | No file and no mention anywhere. The coordinator allocated them to this issue, if needed |
| `DDD-address-12` to `-22` | Taken or reserved by other threads, per the coordinator. `-19` and `-20` are #93's |

The check is run again at filing.

## Deviations

| # | Deviation | Why |
|---|---|---|
| V-1 | The session is a project thread, not a Claude Code session started by a pasted message | The planning project now runs threads |
| V-2 | The model is not recorded here | Earlier sessions keep model identifiers out of files pushed to the repository |
| V-3 | `predictions.md` is not in this first commit | It is written before each later operation |
| V-4 | The base is an unlanded branch, three deep | The issue depends on #93, and the coordinator asked for #93's branch |
| V-5 | #93's G1 ruling ("accept all recommendations", 2026-12-10 at 17:05 UTC) is not yet recorded on its branch at `46ff5c9`. This session reads it from #93's thread, as Emil's choice on the decision card there. So `DDD-address-19` (the principle) and `-20` (the outcome of an outward act) are ruled for filing but not filed | #93's G2 is running at the same time |

## Emil's message, verbatim

> go through all issues in decision driven design and see if they are still relevant and should be added to the repo. Then start threads for all issues and add them to decision driven design and come back for any approvals you need if any.

## The coordinator's note, verbatim

A peer Claude's instruction for this thread. Not Emil's words.

> Work GitHub issue #94 in mindovermachine-dev/decision-driven-design (project instructions apply: Claude proposes, Emil rules; stop at every gate). It follows #93 (G1 ruled; G2 in progress on draft PR #128, filing DDD-dec-135 and DDD-address-19/-20; stacked on #92's PR #126 and #90's PR #112). Base on #93's branch; all amend method/make-an-act-map.md, expect rebases. #95 runs in parallel. Ids: use DDD-dec-137; claim ids DDD-address-23 and -24 if needed (12–22 taken/reserved). Verify across all branches of both repos at filing. Open a PR; do not merge. Note: the `agent review` CI check has been failing on every PR today.

## Added during the session

| # | What | When |
|---|---|---|
| V-6 | #93's branch moved during the session to `7dcc13d`, its G2 (`DDD-dec-135`, `DDD-address-19` and `-20` filed, the live card amended). This session's commits were rebased onto it before the push. The proposals were written at `46ff5c9` and cite `DDD-address-19` and `-20` by #93's proposal text; they now exist as files on the base | 2026-12-10, 17:40 UTC |
| V-7 | At the push, the remote branch `claude/project-thread-24tqpl` no longer existed, so it was created, not moved from `bf563f6` | 2026-12-10, 17:45 UTC |
