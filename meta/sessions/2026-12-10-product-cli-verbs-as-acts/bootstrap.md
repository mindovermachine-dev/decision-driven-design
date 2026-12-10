# Bootstrap — product-cli's verbs as acts (#77), 2026-12-10

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of the claude.ai project "Decision Driven Design", started by its coordinator. `prompt.md` carries Emil's message and the coordinator's note verbatim |
| Principal | Emil (sole ratifier; rules at G1, ratifies by landing the branch at G2) |
| Issue | [#77](https://github.com/mindovermachine-dev/decision-driven-design/issues/77). Every commit of the session carries `Refs #77` |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination (read only in this session) |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream repo | github.com/mindovermachine-dev/decision-driven-design |
| Downstream base | `4439825` — head of `main` at arrival |
| Downstream branch | `claude/project-thread-uozagy` |
| Not read | `Hafeok/Deed` (the map `maps/product-cli/product-acts.ttl` and the note the issue cites) and `mindovermachine-dev/product-cli`. Neither is in this session's reach. The issue's text is the only source for the Deed modelling |
| Identity | `Claude (Emil) <claude+emil@okkels-klein.dk>`, the session's signing key |
| Tool | Claude Code, a cloud session |

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | This charter committed before any other change | Claude |
| G1 | `questions.md` (#77's questions re-read against Draft 5); `findings.md`; `proposals.md` (one recommendation per question, weakest point first, each with a falsifier); `predictions.md`; `scripts/ci.py` green; pushed, a pull request open | Claude; **stops for Emil** |
| G2 | On Emil's ruling: `rulings.md`; `DDD-dec-140` filed; the rulings applied to `product-definition.md` (Draft 6); `successor-items.md`; `scripts/ci.py` green | Claude; stops for Emil |
| G3 | Land the branch | **Emil** |

## Scope at arrival

In scope: #77's questions; `applications/sdlc/product-cli/product-definition.md` chapter 3, and
the sentences of chapters 4, 5 and "Not settled yet" the answers change; `DDD-dec-140`; this
session record, and its row in `meta/sessions/README.md`.

*Added at G2.* `applications/sdlc/authority.md` §6.3's amendment of 2026-12-08 names `product
init` as founding the genesis. R-1 moves that, so §6.3 gains an amendment note that supersedes
that one point. Nothing else in `authority.md` changes.

Out of scope:
- #81, scope, demand and acts in the What. It may change the phase order (W9), which P-7 touches;
  the overlap is recorded, not resolved.
- The authority profile's second stage, and the open points of Draft 5's "Not settled yet" that
  #77 does not raise. One of them (refused attempts in the header) meets P-1 and is recorded.
- `applications/sdlc/what/` (ontology, shapes, examples). The edition pin does not move.
- Every claim. Any change to product-cli, Varve, Writ or Deed.

## Decision ids

Checked across every branch of both repositories at arrival (2026-12-10, 18:30 UTC).

- **Downstream** (88 `origin/*` branches): the highest decision file on any branch is
  `DDD-dec-137`. No file and no text on any branch names `DDD-dec-139` to `DDD-dec-149`, or
  `DDD-address-29` to `DDD-address-39`.
- **Upstream** (27 branches): no text names `DDD-dec-130` to `DDD-dec-149`, or `DDD-address-29`
  and above.
- The coordinator allocated `DDD-dec-126` to `DDD-dec-139` to open pull requests.

This session takes **`DDD-dec-140`**. It proposes no claim, so it takes no `DDD-address` id.

## Read at arrival

- Issue #77, in full, and its comments (none).
- `applications/sdlc/product-cli/product-definition.md` (Draft 5), in full.
- `applications/sdlc/what.md` §2.3; `applications/sdlc/authority.md` §5.1 ("Recorded");
  `spec/decision-provenance/dpp-1.md` §3.3.
- `meta/sessions/2026-12-08-product-cli-run-rulings/` (findings F-5, successor item S-11, which
  names #77 as due before the order of work's step 4).

## The baseline

`python3 scripts/ci.py` on `4439825`, before any change, after `pip install -r
scripts/requirements.txt` and `git fetch --force --tags origin`: all gates pass. The canon gates
need the .NET SDK 10.0.404 and are left to CI; this session changes no file they read.
