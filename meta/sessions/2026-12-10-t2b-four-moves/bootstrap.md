# Bootstrap — T2b's pre-registration carries the four moves, 2026-12-10

Filled in at arrival, 2026-12-10 at 14:15 UTC, and committed with `prompt.md` as the session's
first commit.

| Parameter | Value |
|---|---|
| Invocation | A project thread started by the project's coordinator on Emil's message of 2026-12-10 ("go through all issues … start threads for all issues and add them to decision driven design and come back for any approvals you need"). The coordinator's note: proposals only, stop at G1 |
| Principal | Emil. He rules at G1 and G2. Merging is his |
| Issue | [#99](https://github.com/mindovermachine-dev/decision-driven-design/issues/99), read in full. `prompt.md` is its body, verbatim. Commits carry `Refs #99` |
| Downstream base | `main` at `bf563f6` (`bf563f6d959259dce0d77c9bf164f4f6a1b35c3f`). The issue asks for main at or after `e334ec1` (#89, `DDD-dec-124`); `bf563f6` is after it |
| Downstream branch | `claude/project-thread-ll3s5c`, from `main` at `bf563f6` |
| Upstream | github.com/mindovermachine-dev/actor-indexed-determination, read only. Pin `v5.15.2` in `graph/upstream.yaml`, tag at `084bce7`; upstream `main` is also at `084bce7`. The project instructions' pin holds |
| Fixed pre-registration | `meta/sessions/2026-09-27-act-address/prereg-act-coordinates.md`, revision 3. SHA-256 at arrival `ef34e3bc14ab793800edd8c096e82adf0652ef8bc284d54d52efd20f8bf5f5eb`, the value the T2b design prompt records. Last commit touching that directory: `e037d8e` |
| Live card | `method/make-an-act-map.md`, last changed in `cabbc70` |
| T2b design branch | `claude/t2b-design-2026-10-26`, head `50807e0`, stopped at its Gate 0. It holds `prompt.md` and `bootstrap.md` only. **`prereg-t2b.md` does not exist on any branch of this repository** (every remote branch searched at arrival) |
| Decision ids | None filed at G1. The triage of 2026-12-10 found `DDD-dec-126` next; ids are checked again across every branch of both repositories at filing time, because parallel threads race |

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | `prompt.md` and this file committed before any other change | Claude |
| G1 | Deliverable 1: the proposals (`proposals.md`). **Stop for Emil** | Claude; Emil rules |
| G2 | Deliverable 2: the T-items recorded for the unsealed `prereg-t2b.md`, on the G1 rulings. Nothing in `meta/sessions/2026-09-27-act-address/` changes. **Stop for Emil** | Claude, after G1; Emil rules |
| Merge | Landing the branch | Emil |

## Predictions for G2's operations

Written before any G2 operation.

| # | Prediction | Kind |
|---|---|---|
| G2-1 | The SHA-256 of `prereg-act-coordinates.md` is unchanged at the G2 head, and `git diff bf563f6 -- meta/sessions/2026-09-27-act-address/` is empty | Analytic: the session writes nothing there |
| G2-2 | No file under `core/claims/` or `method/` changes | Analytic, by the issue's scope |
| G2-3 | `python3 scripts/ci.py` passes at the G2 head | Empirical |

## Read at arrival

`AGENTS.md`; `meta/way-of-working.md`; the fixed pre-registration and `rulings.md`,
`results-act-address-dry-run.md` beside it; the landing session's `gate1-rulings.md` and
`gate2-rulings.md`; `effects.md` of 2026-11-18; the T2b design branch; `falsifier-t2b.md` of the
What move; `method/make-an-act-map.md`; `DDD-dec-38`, `-40`, `-41`, `-74`, `-122`, `-124`;
`DDD-address-06`, `-07`, `-09`, `-10`, `-11`; in `2026-11-20-method-as-act-map/`:
`proposals.md` P-7, `proposals-2.md`, `rulings.md`, `breaks.md` B-10 and D-10; issues #88 and #90
to #93.
