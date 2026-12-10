# Quick start — make an act map of Varve's HTTP slice

> **This section supersedes the page below** (`DDD-dec-124`; issue #98). The method is making an
> act map, in four moves, and every part of it is `[PROPOSED]`. The page below runs the
> superseded step 1. It stays as written, under "As it stood at v0.8.0". Its commands, its axes,
> its act map and its causal table are still the ground this section reads.

This page makes one act map with the [live card](make-an-act-map.md), on one small system you can
start on your own machine: the HTTP part of [Varve](https://github.com/Hafeok/varve)'s own quick
start, at its release tag **`v0.1.0-preview.15`** (`DDD-dec-77`). You run the four moves once:
scope the map, place an act, trace it back to the edge and name its pull, then do it again.

**What this is, and is not.** Varve is the subject of design, not a dependency. This is
exposition, written by Claude inside the framework, not evidence: it shows how the moves are done,
not whether they work. The commands were not run while writing it. Every move is `[PROPOSED]`,
and every claim it rests on is projected.

**Weakest point.** The scope and the axes are Claude's choice, for exposition. A different scope
puts the edge somewhere else, and so finds different pulls. Treat them as a worked guess to argue
with.

## Before you start

Start Varve and declare the dataset `people`, as §1 below shows. The five requests you will map
are in §2 below. You do not need to read RDF or SPARQL: each line is an HTTP request.

## Move 1. Scope the act map

The scope is the decisions **you** take, as the person running the requests:

| Decision | Inside or outside |
|---|---|
| What to write into `people`, and what to delete from it | Inside |
| Which state to read: now, a named log position, or the list of commits | Inside |
| What the request asks for: "Then write, read, go back, and read the history" | Outside. Varve's README asks it. Whoever asks is the requester |
| How Varve stores a change, numbers commits and answers an as-of read | Outside. Varve's maintainers decide it |
| Whether the server runs with `--anonymous` | Outside. Whoever deploys the server decides it |
| That the dataset `people` exists | Outside. The set-up made it, before the slice |

Each decision is marked once. Everything outside is world: where a trace reaches it, the trace
stops.

Declare the ground axes before you place any act. Use the three of §3 below: **dataset**,
**change requested** and **state read**. Declare the kind axis too, starting from **built or not
built**.

**What you can see now.** Which choices in the slice are yours, and where every trace will stop.

## Move 2. Place an act: "read the names as commit 1 left them" (o4)

Start from an act you can see: the fourth request, the as-of read. Fill group A of the act
description.

| # | Field | o4 |
|---|---|---|
| A-1 | Inside the scope | Yes: you decide which state to read |
| A-2 | Determinable and outcomes | Which names `people` held at log position 1: "Ada Lovelace", or no rows. The two cannot both hold |
| A-3 | Ground readings, with their source | (a) The log at position 1. (b) Which position to read: `1`, sent as `Varve-As-Of: position:1` |
| A-4 | Address | people · none · position 1. Layer path: keep people ▸ read it. Whoever runs the `curl` is not in it |

**What you can see now.** What o4 settles, and the two things it reads before it can settle it.

## Move 3. Trace o4 back to the edge, and note the pull

For each reading, ask: **who made this the way it is?**

| Reading | Who made it so | Result |
|---|---|---|
| (a) The log at position 1 | You, by the write (o1): commit 1 is o1's change | **Inside.** o4 depends on o1. Place o1 next |
| (b) Which position to read | The request's "go back". The requester is outside the scope | **The edge.** Note the pull (below). Stop following this reading |

o4 does not depend on the delete (o2), although o2 runs before it by the clock. Position 1 holds
o1's change only (§4 below, the causal table). The trace shows the same thing: no reading of o4
leads to o2.

**The pull o4 takes in**, in the [pull statement](01-map-and-index-acts.md#the-pull-statement)'s
fields:

| Field | o4's pull |
|---|---|
| Scope | Move 1's table |
| Edge crossing | The request "go back" crosses in. The requester produces it, and o4 reads it |
| Determinable | Whether the requester can see the dataset as an earlier commit left it |
| Outcomes | They see it, or they do not |
| Specified | Varve's README: the as-of read names a log position (`Varve-As-Of: position:1`) |
| Observed | Not observed. The commands were not run while writing this page |
| Expected | The requester: "Ada Lovelace", as commit 1 left it |
| Actual | Not read |
| Gap | None read. Expected and specified agree, and nothing is observed yet. Run the slice, and "observed" can be filled |
| Kind | Built: Varve's as-of read exists at the tag |
| Rate of change | Once per run of the README's sequence |
| Trace and stop | o4 ← which position to read ← the request's "go back". The requester is world. Stop |
| Entry act | o4 |

**What you can see now.** Why o4 happens at all: the requester wants to go back. And which part
of the chain is yours: the write and the read, not the request.

## Move 4. Do it again

**Loop 1, the acts the trace placed.** Place o1, "write Ada's name", and trace it.

| # | Field | o1 |
|---|---|---|
| A-1 | Inside the scope | Yes: you decide what to write |
| A-2 | Determinable and outcomes | Whether `people` holds Ada's name: it does, or it does not |
| A-3 | Ground readings, with their source | (a) That the dataset `people` exists: the set-up, outside. (b) What to write: the request's "write", outside |
| A-4 | Address | people · insert · head. Layer path: keep people ▸ change it |

Both readings reach the edge, so each is a pull with o1 as its entry act. Reading (b) comes from
the requester. Reading (a) comes from the set-up: whether `people` exists is settled outside the
slice, and o1 is the first act inside that reads it.

**Loop 2, the acts no trace reached.** Place and trace the other three requests the same way.

| Act | Reads, with its source | Result |
|---|---|---|
| o2, delete Ada's name | The name o1 wrote (inside, o1). That the name should be deleted: **unknown**. The request's one line names a write, a read, going back and the history. It names no delete | **Finding**: "o2 reads 'delete Ada's name' from an unknown source". Do not guess. Ask whoever wrote the request |
| o3, read the names now | The state after o2 (inside, o2 and o1). Which state to read: the request's "read" (the edge) | o3 depends on o2 and o1. A pull, with o3 as its entry act |
| o5, list the commits | Both commits (inside, o1 and o2). Which range to read: the request's "read the history" (the edge) | o5 depends on o1 and o2. A pull, with o5 as its entry act |

**The edge pass.** List each state that crosses the edge, and ask who outside is waiting on it.

| State crossing | Who waits on it | Act inside |
|---|---|---|
| The names now (out) | The requester ("read") | o3 |
| The names as commit 1 left them (out) | The requester ("go back") | o4 |
| The list of commits (out) | The requester ("read the history") | o5 |
| That `people` exists (in) | Nobody outside waits on it | o1 reads it |
| The server's mode, `--anonymous` (in) | Nobody in this scope. Varve's README says a real deployment takes OIDC bearer tokens | None, and none needed here: it governs every act (below) |

The pass finds no demand that no act answers. It finds the reverse instead: o2 answers no demand
anyone named. That is the finding of loop 2, seen from the other side.

**Loop 3, a further scope.** Varve's maintainers' own map holds how an as-of read is computed.
Past this map's edge, the request's "go back" is a dependency in theirs. It is not mapped here.

**The stop.** Every reading ends at an act inside, the edge or a finding. The edge pass asked every
state that crosses. One finding stands: o2's reason. **Whether to stop is the principal's
judgement.** Here that is you.

**What you can see now.** Your pull sources: the requester, whose four pulls enter at o1, o3, o4
and o5, and the set-up, whose one pull enters at o1. And one act, o2, that no named demand
explains.

## Decisions on the map

Group B of the act description holds the decisions anchored at an act (field B-2). Two decisions
Varve's README states, in Claude's reading:

| Decision, as Varve's README states it | Where it anchors | Applicability, over the axes (`DDD-ground-01`) |
|---|---|---|
| "`--anonymous` is for development only: a real deployment takes OIDC bearer tokens" | The composite act "keep people", above all five | Every occurrence, wherever the deployment is not development |
| An as-of read names a log position (`Varve-As-Of: position:1`) | o4 | State read is a named position |

Each predicate is computed from the address alone, without running the act. A decision whose
predicate matches no address on the map would be a candidate escape.

## The junior-engineer test

This page is falsified by the **junior-engineer test**. A junior engineer, at first contact, with
only this page, the [live card](make-an-act-map.md) and Varve's README at `v0.1.0-preview.15`,
makes the act map of this slice. **It fails if, after any move, they cannot name the value the
move gave them.** Each move above ends with "What you can see now", which is what they should be
able to name. The test is the method draft's default falsifier for a move, and it is `[PROPOSED]`
([`method-instructions-draft.md`](../meta/sessions/2026-09-27-act-address/method-instructions-draft.md)).

**Running it is Emil's act**, and it has not been run. Passing it would show that the page teaches
the moves. It would not move any claim from projected.

If you try this and want to tell us what happened, open an issue with the field-report template.

---

## As it stood at v0.8.0

# Quick start — step 1 on Varve's HTTP slice

This page runs [step 1, map and index acts](01-map-and-index-acts.md), on one small system you can
start on your own machine: the HTTP part of [Varve](https://github.com/Hafeok/varve)'s own quick
start, at its release tag **`v0.1.0-preview.15`** (`DDD-dec-77`).

> **What this example is, and is not.**
>
> - **Varve is the subject of design, not a dependency.** Nothing in Decision-Driven Design needs
>   Varve. It is simply a real system with a short, public quick start to practise on.
> - **This is exposition, not evidence.** Claude wrote the example inside the framework. It shows
>   how the step is done. It shows nothing about whether the step works. The claims under step 1
>   stay **projected** until the first independent application case (T2b) has run.
> - **The commands were not run while writing this page.** The session that wrote it had neither
>   .NET nor Docker. Every command is copied verbatim from Varve's README at the tag.

**Weakest point.** The ground axes in §3 are Claude's choice for exposition. A different choice
gives a different map, and step 1 cannot tell you which axes you missed (`DDD-ground-06`: an
address is blind to axes nobody declared). Treat the axes as a worked guess to argue with.

## 1. Start Varve

Follow Varve's README at the tag. You need either the .NET 10 runtime or Docker:

```bash
dotnet tool install --global Varve.Server --prerelease
docker pull ghcr.io/hafeok/varve:v0.1.0-preview.15
```

```bash
varve serve --anonymous --datasets-root "$PWD/data"
```

Then declare the dataset `people`, as Varve's README shows. Starting the server and declaring the
dataset are set-up, outside the slice. They are not mapped below.

## 2. The request, and the slice

Varve's README states the request in one line: "Then write, read, go back, and read the history".
The slice is the five HTTP operations that carry it out, in the README's order:

```bash
curl -X POST http://localhost:5000/datasets/people/sparql \
  -H 'Content-Type: application/sparql-update' \
  --data 'INSERT DATA { <http://example.org/ada> <http://xmlns.com/foaf/0.1/name> "Ada Lovelace" }'
curl -X POST http://localhost:5000/datasets/people/sparql \
  -H 'Content-Type: application/sparql-update' \
  --data 'DELETE DATA { <http://example.org/ada> <http://xmlns.com/foaf/0.1/name> "Ada Lovelace" }'
curl -G http://localhost:5000/datasets/people/sparql \
  -H 'Accept: application/sparql-results+json' \
  --data-urlencode 'query=SELECT ?name WHERE { ?person <http://xmlns.com/foaf/0.1/name> ?name }'
curl -G http://localhost:5000/datasets/people/sparql \
  -H 'Accept: application/sparql-results+json' -H 'Varve-As-Of: position:1' \
  --data-urlencode 'query=SELECT ?name WHERE { ?person <http://xmlns.com/foaf/0.1/name> ?name }'
curl 'http://localhost:5000/datasets/people/commits?to=2'
```

You do not need to read RDF or SPARQL to follow this. Each line is an HTTP request: write a name,
delete it, read the names now, read them as the first commit left them, and list both commits.

## 3. Declare the ground axes first

Step 1 maps **forward from the request**, never back from Varve's code. Before any act gets a
position, declare the axes the positions are read on. These axes are Claude's, for exposition:

| Axis | Values in this slice | Why it is an axis |
|---|---|---|
| Dataset | `people` | Every act reads and changes one dataset's state |
| Change requested | `insert`, `delete`, `none` | A decision that governs deletes alone must be able to tell a delete from a write |
| State read | `head`, `position 1`, `positions 1–2` | The as-of read and the commit feed read a named point or range of the log, not the latest state |

The **layer path** is the chain of composite acts each act sits within. Here every act sits in one
composite act, "keep the people dataset", with two parts: *change it* and *read it*.

## 4. The act map

Each row is one act occurrence. The **address** is its position on the three axes plus its layer
path. **The actor is not in the address.** Whether you, a script or an agent runs the `curl`, the
address is the same, which is what lets different actors at one address be compared later.

| Occurrence | What it does | Address: dataset · change · state read | Layer path |
|---|---|---|---|
| o1 | Write Ada's name | people · insert · head | keep people ▸ change it |
| o2 | Delete Ada's name | people · delete · head | keep people ▸ change it |
| o3 | Read the names now | people · none · head | keep people ▸ read it |
| o4 | Read the names as commit 1 left them | people · none · position 1 | keep people ▸ read it |
| o5 | List the commits | people · none · positions 1–2 | keep people ▸ read it |

**The time index is causal, not wall-clock** (`DDD-address-01`). B comes after A when a state
change that A produced is in B's ground reading:

| Occurrence | Depends on | Because its ground reading contains |
|---|---|---|
| o1 | — | — |
| o2 | o1 | the name o1 wrote, which is what o2 deletes |
| o3 | o2 (and o1) | the state after o2: no rows |
| o4 | o1 **only** | the state at position 1: "Ada Lovelace". o2's change is not in it |
| o5 | o1 and o2 | both commits |

o4 runs after o2 by the clock, but it does not depend on o2. In causal order the two are
concurrent. That is the difference between the time index and a timestamp. If you run o3 again
tomorrow, the new occurrence has o3's address and is told apart from it only by the time index:
two occurrences at one address, which is what behaviour is later read over (`DDD-address-05`).

## 5. What you can see now that you could not before

The value of step 1 is that **decisions and actors get a place to be anchored** (step 1's card).
Two decisions Varve's README states, placed on the map. This is Claude's reading of the README,
for exposition:

| Decision, as Varve's README states it | Where it anchors | Applicability, over the axes (`DDD-ground-01`) |
|---|---|---|
| "`--anonymous` is for development only: a real deployment takes OIDC bearer tokens" | The composite act "keep people", above all five | every occurrence, wherever the deployment is not development |
| An as-of read names a log position (`Varve-As-Of: position:1`) | o4 | state read = a named position |

Each decision's applicability is computed from the address alone, without running the act. That is
step 1's exit check: every occurrence has exactly one address, and its governing set can be
computed from the address, its ground readings and the decisions' predicates
(`DDD-ground-06`).

## 6. The falsifier: the junior-engineer test

This example is falsified by the **junior-engineer test**. A junior engineer, at first contact,
with only this page and Varve's README at `v0.1.0-preview.15`, performs step 1 on this slice. **It
fails if they cannot name the value the step gave them.** This is the method draft's default
falsifier for a step, together with its instruction to test steps against a junior engineer's
first contact. Both are `[PROPOSED]`
([`method-instructions-draft.md`](../meta/sessions/2026-09-27-act-address/method-instructions-draft.md)).

**Running it is Emil's act**, and it has not been run. Passing it would show that the page
teaches the step. It would not move step 1's claims from projected; only T2b can do that.

If you try this and want to tell us what happened, open an issue with the field-report template.
