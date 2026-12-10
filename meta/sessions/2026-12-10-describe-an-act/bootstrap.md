# Bootstrap — describing an act fully, 2026-12-10

Filled in at arrival, 2026-12-10 at 14:14 UTC, and committed with `prompt.md` as the session's first commit.

| Parameter | Value |
|---|---|
| Invocation | A thread of Emil's planning project, started from his message below. The project's coordinator, a Claude session, chose this issue for the thread; its note is kept below as a peer's instruction, not as Emil's words. `prompt.md` is the body of issue #90, verbatim, as fetched at arrival |
| Principal | Emil. He rules each proposal at G1, and at G2. Merging is his |
| Issue | [#90](https://github.com/mindovermachine-dev/decision-driven-design/issues/90), read in full at arrival. Last edited 2026-11-24 at 15:16 UTC. No comments. Every commit of this session carries `Refs #90` |
| Downstream base | `main` at `bf563f6` (Round 34 re-runs of the method plugin). `origin/main` was fetched at arrival and read `bf563f6`. The issue's last update names the same commit |
| Downstream branch | `claude/project-thread-q1079t`, new, from `main` at `bf563f6`. The name is the one the environment assigns |
| Upstream repo | github.com/mindovermachine-dev/actor-indexed-determination, read only |
| Upstream pin | `v5.15.2` in `graph/upstream.yaml`, tag at `084bce7`. Upstream `main` is also at `084bce7`. The project instructions' pin still holds |
| Toolchain | `python3`, and `dotnet` SDK 10.0.405. `tools/canon` asks for 10.0.404 exactly; whether it runs on 10.0.405 is found at the first validation and reported |
| Method release | `v0.8.0`. The plugin `ddd-method` reads at that pin (`plugins/ddd-method/.claude-plugin/plugin.json`, version `0.8.0`) |
| In flight elsewhere | PR #106 (#105) holds `DDD-dec-125` on `claude/product-cli-run-rulings-2026-12-08`. PR #107 (#76). Threads for other issues start in parallel today and may take ids |

## Scope of this session

Deliverables 1 and 2 of #90, and the two defects added on 2026-11-24 as proposals. Then stop at G1 and report. Deliverable 3 waits for the G1 rulings.

## Gates

| Gate | What | Who |
|---|---|---|
| G0 | `prompt.md` and this file committed before any other change | Claude |
| G1 | Deliverable 1, the session record, and deliverable 2, the proposals, with the two defects. Each proposal names its weakest point first, its falsifier, what it breaks and what it rests on. **Stop for Emil.** Report to the coordinator that G1 is ruled, since #91 and #92 wait on it | Claude; Emil rules |
| G2 | Deliverable 3 on the G1 rulings. A pull request against `main`, with the head to ratify named. Say whether a method release and a re-pin of the plugin follow (`DDD-dec-121`) | Claude; Emil rules |
| Merge | Landing the branch | Emil |

## Decision and claim ids

Checked at arrival across every branch of both repositories: 73 remote branches downstream, and every branch and tag upstream.

| Id | Where it appears |
|---|---|
| Highest decision file on `main` | `DDD-dec-124` |
| `DDD-dec-125` | A file on `claude/product-cli-run-rulings-2026-12-08` only (PR #106). Not this session's |
| `DDD-dec-126` onwards | No file and no mention on any branch of either repository |
| `DDD-address-12` onwards | No file on any branch. The only mentions are the sentence "No `DDD-address-12` or higher anywhere" in the #88 session's bootstrap |
| Upstream | No `DDD-dec-12x` and no `DDD-address-*` on any branch or tag |

The check is run again at filing.

## Deviations

| # | Deviation | Why |
|---|---|---|
| V-1 | The session is a project thread, not a Claude Code session started by a pasted message | The planning project now runs threads. Emil's message asks for every open issue to be worked in a thread and for approvals to come back to him |
| V-2 | The model is not recorded here | Earlier sessions keep model identifiers out of files pushed to the repository |
| V-3 | `predictions.md` is not in this first commit | It is written before each later operation |

## Emil's message, verbatim

> go through all issues in decision driven design and see if they are still relevant and should be added to the repo. Then start threads for all issues and add them to decision driven design and come back for any approvals you need if any.

## The coordinator's note, verbatim

A peer Claude's instruction for this thread. Not Emil's words.

> Work GitHub issue #90 in mindovermachine-dev/decision-driven-design into the repo, following the project instructions (Claude proposes, Emil rules; stop at every gate; commit prompt.md/bootstrap.md before working). Triage (artifact https://claude.ai/artifact/Tg49wVdvSb9o349h38JPzm, main at bf563f6) found it still relevant. #90–#95 all amend method/make-an-act-map.md and will run in sequence after this one; #91 and #92 start once #90 passes its G1, so report when G1 is ruled. The next free decision id was DDD-dec-126 at triage, but parallel threads race for ids, so re-check every branch in both repos at filing time. Open a PR for Emil's review; do not merge.
