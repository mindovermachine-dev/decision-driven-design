# Rulings — product-cli's definition, Draft 6, 2026-12-11

Emil's ruling, and the thirty recommendations it accepted. M-2 chose, on a decision card asking
"Rule Draft 6's 30 recommendations as written?":

> All as recommended

M-3 then kept #133's rulings on #77 (`DDD-dec-140`, ruled 2026-12-10) and narrowed this session.
So Q1 to Q11 and Q26 to Q30 are rulings, filed as `DDD-dec-145`. Q12 to Q25 were accepted at M-2
and withdrawn at M-3: they are kept below, under D, as posted, and are not filed. Where a ruling
in force named a verb of D (Q8's `init --import`, Q10's "refusal of Q15"), it reads as #133's
equivalent (`product product new --from`; the refusals of "Each write as an act"). Below, each is stated as it stood in the file Claude posted
(`plans/draft-6-recommendations.md` in the project), unchanged but for this header and the
decision id. The grounds given with each are Claude's. Where a recommendation was marked
`UNVERIFIED — Emil review`, the mark stands: accepting the recommendation accepted the answer, not
the reading it rested on. `findings.md` lists those points.

The decision is `DDD-dec-145`. S-5 (one product, two foundings) is not here: it is ruled in #131.

## Two inconsistencies in Draft 5 (resolved by #133, not by this decision)

- **`init` and `product new` both claim the product.** Chapter 3 has `init` found a genesis naming P,
  but P is only created by `product product new`, and a repository holds several products, each
  with its own `decisions/`. Recommendation: `init <name> --iri <P>` opens one product's draft log
  and founds its genesis (run once per product), and `product new` authors the product node, the
  What's root element, inside it (Q15, Q19). R-1's "`init` founds the genesis" stands.
- **`domain new <kind> <id>` names an id, but ids are minted.** Element IRIs are `P/what/<ULID>`
  and names are labels (`what.md` §2.2). Q19 makes the operand a label.

## A. The canonical document's format IRI (S-7)

**Q1. The IRI.** `https://decision-driven-design.dk/ns/sdlc/format/canonical/1`.
It sits under the `sdlc:` namespace like the wire protocol's `…/ns/sdlc/conformance/1/`, with a
version segment that never changes meaning (read-forever). It does not dereference, as the
edition's version IRI does not.

**Q2. It is not tied to an edition.** The format is RDFC-1.0 canonical N-Quads of a What graph in
the default graph, under `what.md` §2.3's canonical form. The edition a document uses is stated in
its What-version record (`edition {versionIRI, hash}`), not in the format IRI. A later edition
needs no new format IRI; a change to the canonical form does (`…/canonical/2`).

**Q3. What it names: the graph document and its artefacts, in one layout.** Writ lands both and
references nothing of product-cli (chapter 6), so the layout must be decision-driven-design's,
not the tool's. Recommendation: a directory holding `what.nq` (the canonical bytes) and
`logic/<hex>` per artefact, where `<hex>` is the `sha256:` digest's hex. A digest in the graph with
no file is a malformed document (already chapter 4). Media type of `what.nq`: `application/n-quads`.
`UNVERIFIED — Emil review`: whether Writ #22 already assumes another layout.

**Q4. Where it is written.** `what.md` §2.3, as a paragraph "The canonical document", and the
definition's chapter 4 then cites it and drops its *(open)*. The cross-repository row "format IRI"
turns **met**; Writ #22 stays open.

## B. Keys (S-3)

**Q5. One verb group, author only:** `product key list|add|rotate|close`. Each writes an
`authority.md` §5.3 `key-binding` record into the draft log. Not on the agent surface: a key act
is an act of authority, like adoption (W12).

| Verb | Record | Signed by (§5.3) |
|---|---|---|
| `key add <public-key>` | `act: "add"` | a live key of the author, and the new key (proof of possession) |
| `key rotate <old> <new> [--since <p>]` | `act: "rotate"` | the key it closes, and the new key |
| `key close <key> [--since <p>]` | `act: "close"` | the author, by a live key other than the one closed |
| `key list` | (read) | |

The "and the new key" signatures go beyond §5.3's text for `add` and `rotate`. I recommend them
so that nobody binds a key they do not hold; §2.5's genesis `add` already requires it.
`UNVERIFIED — Emil review`: whether that is an amendment to `authority.md` §5.3 or only the tool's
profile.

**Q6. `--since` on `rotate`.** §5.3 gives `since` to `close` only. A rotation after a compromise is
the common case, and rotate is add plus close, so allow it. Same reading question as Q5.

**Q7. The last live key cannot be closed.** `key close` of the author's only live key is refused
(rotate instead). Otherwise the author is keyless, and in stage one there is no fallback, so the
only path left is §2.5's new-product path.

**Q8. Loss of every key, stage one.** Stated, with no verb: the draft log cannot go on. The author
founds a new draft log (`init --import` of the last export, Q22), whose `basedOn` reaches the old
decisions as provenance. A fallback grant to a second key holder is stage two.

**Q9. Key form.** The definition names none; the form is the signer's, chosen in product-cli's
S-9 signing ADR, and the profile publishes it. The definition says only that a key is a public key
the author's signer can sign with, and the tool stores no private key.

## C. The draft log's header (S-4)

**Q10. A write refused for a shape is not a refused attempt.** It is refused before it is staged,
so it gets no position and no header, and W1 holds byte for byte: the log is unchanged. The same
for W2, W5, W9, a stale adoption, and every refusal of Q15. `authority.md` §6.1's `refused` is for
acts of authority judged at a position.

**Q11. The header is §6.1's, one per draft position.** `position`, `clock`, `previous`, `records`
(the decisions, acceptances and key bindings landed there, in the order judged), `refused`, `hash`.
A draft position is a Varve position and a §6.1 header, one to one. The tool judges authority
before it stages, as the single writer, so in stage one `refused` is always written and always
empty. `UNVERIFIED — Emil review`: that an always-empty `refused` satisfies the §8.2 properties;
and (from the slice plan) that embedded Varve gives a positioned log with a file backend.

## D. Verbs: operands, failures, exit codes (#77, S-11) — withdrawn at M-3, not filed

**Q12. Exit codes, the same for every verb.**

| Code | Meaning | Log |
|---|---|---|
| 0 | done | written, or nothing to write |
| 1 | the verb ran and its outcome is a failure: `validate` found violations (or warnings under `--strict`), a scenario failed in `simulate`, `scenario run` or `conformance run` | unchanged |
| 2 | usage: unknown verb, flag or malformed operand (slice 0 already exits 2 for an unknown verb) | unchanged |
| 3 | refused, or not found: a guarantee, an unknown id, number, product or position, an existing thing | unchanged |
| 4 | environment: no `.product/`, the signer is unavailable or refuses, I/O | unchanged |

`diff` exits 0 whether or not there are differences. The one line on stderr names the guarantee or
the shape; it is for a person and is not a format.

**Q13. `domain validate` (#77's question).** A successful command whose findings are listed, exit 0,
unless what it was asked to check fails: violations always, warnings with `--strict`. Then exit 1.

**Q14. Refuse, never repair.** No verb repairs state it finds.

**Q15. The failures #77 lists.** All exit 3, log unchanged, unless stated:

| Case | Outcome |
|---|---|
| `init` where the product's draft log exists | refused: a second founding in one log (`authority.md` §2.2) |
| `product new` where the product node exists | refused: one product root per draft log |
| `domain show\|rm`, `primitive validate`, `question answer` with an unknown id | refused, not found |
| `question answer` on an answered question | refused. A changed answer is `question answer <id> --revise`, a new version superseding the old |
| `decider\|projector derive` with nothing to derive | not a failure: an unchanged signature writes nothing (exit 0); an empty one is a W3/W4 finding |
| `proposal show\|adopt\|reject` with an unknown number or id | refused, not found |
| `proposal adopt` with no number and no `--all` | usage, exit 2 |
| `diff` for a position the draft does not have | refused, not found |

**Q16. Proposal numbers are stable.** Assigned at submission, per draft log, never reused, so
`adopt 3` means the same proposal whoever listed it and whatever the agent submitted since.

**Q17. `domain rm` against W1: W1 wins.** `rm` removes the node, the elements `sdlc:within` it
(transitively; they cannot exist without their owner, chapter 3), and every edge to or from them.
Nothing else cascades. If the result carries a violation anywhere, the write is refused and the
diagnostic names the dependents. `rm` takes several ids as one change set, so the author can remove
a node with its dependents at once.

**Q18. The reason on a direct write.** Every direct author write takes `--why <text>` and is
refused (exit 2) without it, except where the content is fully determined and the tool writes the
reason:
- `init`: the founding;
- `derive`: "derived from the graph at position p", with `basedOn` pinning the head;
- `question answer`: the answer is the reason;
- `export`: Q20.

Adoption keeps its default (a `ref` to the proposal). On the agent surface the reason is already
required.

**Q19. Operands.** The definition states the synopsis; the per-kind fields are the edition's.

| Verb | Synopsis |
|---|---|
| `init` | `product init <name> --iri <P> [--demo]`, or `--import <dir>` (Q22) |
| `domain new` | `domain new <kind> <label> [--within <owner>] [--<property> <value>]…`; the flags of each kind are generated from the node-kind record and the edition's shape for it (`domain new <kind> --help`), never listed in the definition |
| `domain show` | `domain show <ref>` |
| `domain list` | `domain list [<kind>] [--within <owner>]` |
| `domain rm` | `domain rm <ref>… --why <text>` |
| `scenario new\|list\|run` | `scenario new --within <decider\|projector> <file>` (the scenario format, chapter 4); `scenario list [--within <owner>]`; `scenario run [<ref>…\|--within <owner>]` |
| `question new\|answer` | `question new <text> --concerns <ref>… [--blocks <ref>…]`; `question answer <ref> <text> [--revise]` |
| `proposal show\|reject` | `proposal show <n\|id>`; `proposal reject <n\|id>… [--why <text>]` |

A `<ref>` is an element IRI, its ULID, or a label unique in the product (an ambiguous label exits 3).

**Q20. `export` writes the What-version record, once per What.** The record is a `dpp/1` record of
this system, so it is kept in the draft log. Exporting at a head whose decisions in force are those
the latest What-version pins writes nothing and emits that record again; so two exports at one
position are byte-identical whole, record included (W7). A changed What gets a new What-version,
superseding the last; its `why` is `--why` or, by default, "the What at position p".

**Q21. `--canonical` and `--list-formats`.** Drop `--canonical`: the default is the canonical
document, and `--format canonical` names it. Move `--list-formats` to its own verb,
`product format list`.

**Q22. Import.** `product init <name> --import <dir>`: founds a new draft log for the export's P
(read from its What-version record) and writes the graph and artefacts as one direct author write,
shape-checked (W1), `basedOn` the imported What-version as provenance. Into an existing draft log:
refused. This is what W8 and chapter 7's "imported through W1" need, with no second founding verb.

**Q23. Undo.** Not a rewind: the log is append-only (`dpp/1` §3.8). `product revert <position>
--why <text>` writes the inverse of that position's change set as a new author decision,
shape-checked against the head. Chapter 3's "undo is a read" is corrected to this.

**Q24. Advancing a phase.** Phase is session state, not a decision; it is not in the draft log.
The agent advances by an MCP tool, `phase advance`, refused while an open question of the current
phase blocks. The author may set the phase back from the workbench or the CLI. A session starts at
structure.

**Q25. `--product`.** Optional when the repository holds exactly one product; required with
several (exit 2). Not taken by `init` (the name is its operand) or `product list`.

#77's last point (the same verb as two acts, author write and agent proposal) needs no ruling: the
definition already says so in "Proposals and decisions".

## E. Vetting (S-13, `DDD-dec-116`)

**Q26. The unit is a What-version.** `DDD-dec-116` F-6: "a proposed change to the What at a pinned
version". The change is the What-version's diff against the one it supersedes. Every What-version
is unvetted until a vetting decision pins it. Unvetted is derived, never stored.

**Q27. The vetting decision.** A `dpp/1` record in the draft log, `basedOn` the pinned
What-version, with `verdict: "feasible" | "infeasible"` in the tool's dotted member and a `why`.
Stage one: only the author holds a grant in the draft log, so the author records it:
`product vet <what-version> --feasible|--infeasible --why <text> [--ref <decision>]`. When the How
owner vetted elsewhere (in Writ, say), `--ref` pins that decision in `basedOn`: provenance, no
force. Not on the agent surface. In stage two, a holder of a grant for the vetting act writes it
directly.

**Q28. Stale.** A vetting is stale once a later What-version changes an element the vetted change
covered, by element hash. Shown as stale, never re-evaluated (F-4). Computed from the records alone.

**Q29. Projected, never reported.** The draft shows a vetting as projected. Landing makes it
reported, and that is Writ's; the tool never marks it. A landing decision in Writ reaches it by a
pinned `basedOn`.

**Q30. Admissions are not in Draft 6.** F-9's admission element and its violation need vocabulary
(`sdlc:` has no admission or ground-sourced context) and a shape. That is an `sdlc:` edition
proposal here, with #81's G7 path, not a definition change. Draft 6 lists it in "Not settled yet".
