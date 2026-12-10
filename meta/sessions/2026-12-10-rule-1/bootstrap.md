# Bootstrap — rule 1, 2026-12-10

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of the planning project, opened from Emil's request of 2026-12-10 (quoted below). The issue body and its comment are verbatim in `prompt.md` |
| Principal | Emil (sole ratifier; ratifies by landing the branch) |
| Issue | [#104](https://github.com/mindovermachine-dev/decision-driven-design/issues/104). Every commit of the session carries `Refs #104` |
| Related | #102 (constraint sets, which #104 gates), #103 (after #102), #81, #62 |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream base | `bf563f6` (`bf563f6d959259dce0d77c9bf164f4f6a1b35c3f`), the head of `main` at arrival. **`main` has not moved** from the `bf563f6` the issue reads at |
| Downstream branch | `claude/project-thread-19rolv`, from `main` at `bf563f6` |
| Clone | Full: unshallowed at arrival (the container's clone was shallow), tags fetched |
| Toolchain | Python with `scripts/requirements.txt`. The container has .NET SDK `10.0.405`, not the `10.0.404` that `tools/canon/global.json` pins with `rollForward: "disable"`, so `canon` does not run here. CI's `validate` runs it |
| Model | Claude Opus 5.5 |

## The invocation

Emil, 2026-12-10, in the planning project:

> go through all issues in decision driven design and see if they are still relevant and should be
> added to the repo. Then start threads for all issues and add them to decision driven design and
> come back for any approvals you need if any.

The planning project's triage of 2026-12-10 found #104 relevant and unblocked, with #102 and then
#103 depending on it. The session's rules, from the project's standing instructions: Claude
proposes and Emil rules; nothing self-ratifies; predictions before operations; stop at every gate;
rulings recorded when given; decision ids checked on every branch of both repositories at filing
time. The pull request is opened for Emil's review and is not merged by the session.

## The gates, from the issue

- **G1.** Emil rules P1 to P5, where each is filed, and the ids.
- **G2.** Emil reviews the audit's verdicts and the edition 2 change.
- Then the merge.

This session works to G1 and stops there.
