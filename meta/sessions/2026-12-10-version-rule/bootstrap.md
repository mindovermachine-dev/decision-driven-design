# Bootstrap — the version rule without ten steps, 2026-12-10

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of Emil's planning project, started from his message of 2026-12-10 (quoted below). The issue body is verbatim in `prompt.md` |
| Principal | Emil (sole ratifier; rules at each gate, ratifies by landing the branch) |
| Issue | [#97](https://github.com/mindovermachine-dev/decision-driven-design/issues/97). Every commit of the session carries `Refs #97` |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream base | `bf563f6` (`bf563f6d959259dce0d77c9bf164f4f6a1b35c3f`), the head of `main` at arrival. The issue names `e334ec1`; `main` has moved past it (#74 landed, and `v0.8.0` is tagged) |
| Downstream branch | `claude/project-thread-vof1bh`, from `main` at `bf563f6` |
| Clone | Full: unshallowed at arrival, tags fetched |
| Last release | `v0.8.0`, cut under `DDD-dec-82` as it stands (#100) |
| Model | Claude Opus 5.5 |

## The invocation

> go through all issues in decision driven design and see if they are still relevant and should be
> added to the repo. Then start threads for all issues and add them to decision driven design and
> come back for any approvals you need if any.

The triage of 2026-12-10, at `main` `bf563f6`, found #97 still relevant and independent of the
other open issues.

## Arrival facts

- `DDD-dec-121` is on `main` now (#74 landed). The issue reads it "on #74's branch only".
- `DDD-dec-82` is unchanged since its filing. Its statement still names "all ten steps".
- The three texts that restate the version rule are `README.md` (lines 62–63), `GOVERNANCE.md`
  (lines 116–119) and `method/README.md` (lines 66–67, below its superseding section). Line 22 of
  `method/README.md` says the rule "waits on its own decision".
- Decision ids at arrival: `main` holds up to `DDD-dec-124`; `DDD-dec-125` is held on #105's
  branch; upstream holds up to `DDD-dec-39`. Parallel threads may file more. The id is checked
  again on every branch of both repositories at filing, at G2, and not reserved before.

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | This charter committed before any other change | Claude |
| G1 | Step 1: proposals, each with its weakest point, a falsifier, what it breaks, and the ruling it rests on (`proposals.md`) | Claude; **stops for Emil** |
| G2 | Step 2, on the rulings: the decision filed, its id checked free; the three texts brought in line by superseding section; the whole `validate` workflow green | Claude; **stops for Emil** |
| After G2 | Land the branch | **Emil** |
