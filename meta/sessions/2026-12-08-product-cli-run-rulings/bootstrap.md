# Bootstrap — the rulings for product-cli's steps 1 to 8 run, 2026-12-08

Filled in at arrival and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | Interactive. The rulings were given in a claude.ai project conversation on 2026-12-08 and filed from the same conversation. `prompt.md` carries Emil's messages verbatim |
| Principal | Emil (sole ratifier; ratifies by landing the branch) |
| Issue | [#105](https://github.com/mindovermachine-dev/decision-driven-design/issues/105). Every commit of the session carries `Refs #105` |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination (read only in this session) |
| Upstream pin | `v5.15.2` (`graph/upstream.yaml`), unchanged by this session |
| Downstream repo | github.com/mindovermachine-dev/decision-driven-design |
| Downstream base | `bf563f6` — head of `main` at arrival |
| Downstream branch | `claude/product-cli-run-rulings-2026-12-08` |
| Read only | `mindovermachine-dev/product-cli` at `528a1f8` (main), and its branch `claude/sdlc-edition-1-adr-lift-wfgx7s` for the #169 session record |
| Identity | `Claude <noreply@anthropic.com>`, the session's own signing key. It is not the `claude+emil@okkels-klein.dk` identity the repository's other sessions sign with; both are in `.github/identities.json` |
| Tool | Claude Code, a cloud session attached to the claude.ai conversation |

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | This charter committed before any other change | Claude |
| G1 | `rulings.md`; `DDD-dec-125` filed; the rulings applied to `product-definition.md` (Draft 5) and to the sentences of `authority.md`, `sdlc.md` and `what.md` they change; `findings.md`, `successor-items.md`; predictions before each run; `scripts/ci.py` green; pushed, a pull request open | Claude; **stops for Emil** |
| G2 | Land the branch (`canon land`) | **Emil** |

## Scope at arrival

In scope: `DDD-dec-125`; `applications/sdlc/product-cli/product-definition.md`; the sentences of
`applications/sdlc/authority.md`, `applications/sdlc/sdlc.md` and `applications/sdlc/what.md` that
the rulings change; this session record, and its row in `meta/sessions/README.md`.

Out of scope:
- `applications/sdlc/what/ontology.ttl` and `shapes.ttl`. The edition pin does not move.
- #76, D1.21 and the lift. It has its own plan, which waits for Emil's approval.
- #77, the questions from modelling the verbs as acts.
- #81, scope, demand and acts in the What.
- `authority.md` §3.1, §3.2 and Appendix B, which wait for the rework `DDD-dec-117` named.
- Every claim. Any change to product-cli, Varve or Writ.

## Decision ids

Checked across every branch of both repositories at arrival (2026-12-08).

- **Upstream** (`actor-indexed-determination`, 27 branches): the highest id on any branch is
  `DDD-dec-39`.
- **Downstream** (71 `origin/*` refs): the highest decision file is `DDD-dec-124`, on `main`.
  `DDD-dec-125` is mentioned only in `meta/sessions/2026-11-20-method-as-act-map/` (bootstrap.md
  and proposals.md), as an id checked free. No session reserves it, and no open issue names it.

This session takes **`DDD-dec-125`**.

## Read at arrival

- `applications/sdlc/product-cli/product-definition.md`, in full.
- `applications/sdlc/what.md` §3.2.1 to §3.2.4, §3.3, §3.4, §4.1, §5.1, §6 and "Not settled yet";
  `what/ontology.ttl` for the AIO individuals and the element classes; `what/examples/logic/` and
  `acme-shop-5.ttl` for the logic digests and media type.
- `applications/sdlc/authority.md` §1.1, §2.1, §2.2, §2.6, §4.1, §5, §6.1, §6.3, §8 and "Not
  settled yet"; `core/decisions/DDD-dec-117.yaml`.
- `applications/sdlc/sdlc.md` §19, O-8 and O-9.
- `spec/decision-provenance/dpp-1.md` §3.3 and §3.7.
- Issues #76, #77 and #81.
- product-cli at `528a1f8`: `src/`, `docs/decisions/`, `Directory.Packages.props`, and the #169
  and #172 session records.

## The baseline

`python3 scripts/ci.py` on `bf563f6`, before any change: all eight gates pass (claims, decisions,
core-order, what, how, plugin, releases, fixtures). The releases gate needed
`git fetch --force --tags origin` first; the clone was shallow.

The canon gates of `CONTRIBUTING.md` §5 need the .NET SDK, which this session's container does not
have. They are left to CI (`pipeline (devcontainer)`), and that is said in the pull request.
