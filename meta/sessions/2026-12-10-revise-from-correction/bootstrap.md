# Bootstrap — revise an act or a constraint set from a correction, 2026-12-10

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of the planning project, opened from Emil's request of 2026-12-10 (quoted below). The issue body is verbatim in `prompt.md` |
| Principal | Emil (sole ratifier; ratifies by landing the branch) |
| Issue | [#103](https://github.com/mindovermachine-dev/decision-driven-design/issues/103). Every commit of the session carries `Refs #103` |
| Related | #102 (constraint sets; this issue depends on it), #91 (the four states at each act), #82 (the four states verify the act map), #104 (rule 1, edition 2) |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream base | `574d2f8`, the head of PR #124 (`claude/project-thread-qhdqzr`, the constraint sets session of #102), which sits on PR #111's `a59c4db` and so on `main` at `bf563f6`. Branched from #124 because this issue changes the definitions #102 files (`DDD-dec-132`, `DDD-address-14`, `-15`), not yet filed when this session arrived. #102's G1 is ruled ("accept all"); its filing at G2 may move #124's head, and this branch is rebased onto it when it does |
| Downstream branch | `claude/project-thread-eokeql`, from `574d2f8` |
| Toolchain | Python with `scripts/requirements.txt`. The container's .NET SDK is not the `10.0.404` that `tools/canon/global.json` pins, so `canon` does not run here unless that SDK is installed into `/tmp`; CI's `validate` runs it |
| Ids | `DDD-dec-139` allocated to this issue by the planning project's coordinator; `DDD-address-27` and `-28` if claims are needed. An allocation is not a ruling: the ids are Emil's to rule at G1, and are checked again on every branch of both repositories at filing |
| Model | Claude Opus 5.5 |

## The invocation

Emil, 2026-12-10, in the planning project:

> go through all issues in decision driven design and see if they are still relevant and should be
> added to the repo. Then start threads for all issues and add them to decision driven design and
> come back for any approvals you need if any.

The triage of 2026-12-10 found #103 relevant, to be worked after #102. The session's rules, from
the project's standing instructions: Claude proposes and Emil rules; nothing self-ratifies;
predictions before operations; stop at every gate; rulings recorded when given; decision ids
checked on every branch of both repositories at filing. The pull request is opened for Emil's
review and is not merged by the session.

## The gates, from the issue

- **G1.** Emil rules P1 to P9, where each is filed, and the ids.
- **G2.** Emil reviews the filed claims, the decision and any change to the method.
- Then the merge.

This session works to G1 and stops there.
