# Bootstrap — constraint sets, 2026-12-10

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of the planning project, opened from Emil's request of 2026-12-10 (quoted below). The issue body and its comment are verbatim in `prompt.md` |
| Principal | Emil (sole ratifier; ratifies by landing the branch) |
| Issue | [#102](https://github.com/mindovermachine-dev/decision-driven-design/issues/102). Every commit of the session carries `Refs #102` |
| Related | #104 (rule 1, which gates this issue's edition work; its P2 row 1 waits on this G1), #103 (after this), #90 (describing an act fully), #81, #62, #94 |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream base | `a59c4db`, the head of PR #111 (`claude/project-thread-19rolv`, the rule 1 session of #104), which sits on `main` at `bf563f6`. `main` has not moved from `bf563f6`. Branched from #111 because this issue builds on `DDD-dec-131` (rule 1, R-10's dimension kind), filed there and not yet landed |
| Downstream branch | `claude/project-thread-qhdqzr`, from `a59c4db` |
| Toolchain | Python with `scripts/requirements.txt`. The container's .NET SDK is not the `10.0.404` that `tools/canon/global.json` pins, so `canon` does not run here; CI's `validate` runs it |
| Ids | `DDD-dec-132` reserved for this issue by the planning project's coordinator (126 to 131 taken; 133 and 134 go to #91 and #92). A reservation is not a ruling: the id is Emil's to rule at G1, and is checked again on every branch of both repositories at filing |
| Model | Claude Opus 5.5 |

## The invocation

Emil, 2026-12-10, in the planning project:

> go through all issues in decision driven design and see if they are still relevant and should be
> added to the repo. Then start threads for all issues and add them to decision driven design and
> come back for any approvals you need if any.

The triage of 2026-12-10 found #102 relevant, after #104's G1. Emil's later "Accept all
recommendations and yes file rhe issues" (15:35 UTC) answered other sessions' proposals, not this
issue's: nothing in this session is ruled by it. The session's rules, from the project's standing
instructions: Claude proposes and Emil rules; nothing self-ratifies; predictions before operations;
stop at every gate; rulings recorded when given; decision ids checked on every branch of both
repositories at filing. The pull request is opened for Emil's review and is not merged by the
session.

## The gates, from the issue

- **G1.** Emil rules P1 to P7, where each is filed, and the ids.
- **G2.** Emil reviews the filed claims, the decision and any change to `method/make-an-act-map.md`.
- Then the merge.

This session works to G1 and stops there.
