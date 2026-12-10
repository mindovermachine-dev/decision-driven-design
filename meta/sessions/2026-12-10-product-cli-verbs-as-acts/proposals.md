# Proposals — product-cli's verbs as acts (#77), 2026-12-10

Claude proposes; Emil rules. Every proposal below is `[PROPOSED]`, and every ground given is
Claude's reasoning unless it cites the text. Where the reasoning goes past the text, it is marked
`UNVERIFIED — Emil review`.

Each proposal answers questions from `questions.md`, states what it would change in the
definition, and carries a falsifier and what the falsifier breaks.

## The weakest point

**The answers may be more than the definition should hold.** #77's questions come from Deed's
shapes, which demand an answer for every facet of every act. The definition is the product's
promise (ch. 1 to 6) plus how it is built (ch. 7). Per-verb operand syntax and the field list of
23 kinds are not promises a reader of the definition needs; they are the tool's reference, and
they change with the edition.

So the proposals split the answers in two:

- **Rules go in the definition.** One failure rule, one reason rule, one rule for which strings
  name an element, one exit-code table, and the acts the guarantees imply. They are few, they
  are testable as bytes (ch. 5), and a reader can check a verb against them.
- **Per-verb detail goes in product-cli.** The operand grammar of each verb and the flags of each
  kind are a reference page in `mindovermachine-dev/product-cli`, generated from the kind
  registry (ch. 7) and the edition's shapes, and checked against the rules above.

If Emil wants the per-verb detail in the definition, P-7 changes and the rest stand.

## P-1 — the draft log is founded per product, by `product product new` (F-1; Q-1, Q-13)

- `product init` scaffolds `.product/` and nothing else. With `--demo` it also runs
  `product product new` for the worked example.
- `product product new <name>` founds that product's draft log: it mints the draft log's `system`
  identifier into `.product/products/<name>/system.json`, assigns the product IRI P, and founds
  the genesis grant for the author, naming P.
- One product, one draft log, one genesis. Two products in one repository are two `dpp/1`
  systems.

**Ground.** The genesis names P (ch. 3), the file binding is per product (ch. 4), and `init` has
no product to name. Moving the founding is the reading that keeps all three sentences true.

**Falsifier.** A product whose What must reference another product's elements in the same
repository, with force. Then one log per product splits what must be one decision. **Breaks:** the
per-product genesis; the repository would need one draft log naming several P, which the
authority profile does not provide for.

## P-2 — one failure rule (Q-1 to Q-7)

**The rule.** A verb that names something that does not exist, or would create something that
already exists, is refused. A refusal:

- writes nothing to the What: the head does not move (as W1). Whether the attempt is recorded in
  a header is Draft 5's open point (F-6), and P-2 does not decide it;
- reports a diagnostic that names the operand and the reason;
- exits with the refusal code (P-9).

A command naming several things is refused whole if any one fails. Nothing is done in part.

**Applied to each question.**

| Q | Case | Outcome |
|---|---|---|
| Q-1 | `init` where `.product/` exists | refused. No repair verb: "repair" names no outcome a test can observe as bytes (ch. 5). Under P-1, `init` holds no draft log, so nothing is lost by refusing |
| Q-2 | `product new` for an existing name | refused. A second founding of one product is Draft 5's open point "One product, two foundings", and this keeps it out of the draft |
| Q-3 | `show`, `rm`, `primitive validate`, `question answer` for an unknown id | refused, reads included. A read of an unknown element is a failed command, not an empty outcome |
| Q-4 | `question answer` for an answered question | refused unless `--revise`. With it, the answer is a new version of the answer's decision, superseding the earlier, with its own `why`. Ground: the What changes by supersession, and an accidental second answer should not silently replace the first |
| Q-5 | `decider derive` for an aggregate no command targets; `projector derive` for a View no event feeds | refused, naming what is missing. A Decider with nothing to handle would be an orphan the author did not ask for. `UNVERIFIED — Emil review`: the alternative is to derive the empty signature and let W3 and W4 report it |
| Q-6 | `proposal show\|adopt\|reject` for an unknown number or id | refused whole: `adopt 3 5` with 5 unknown adopts nothing. `adopt` with neither numbers nor `--all` is a usage error |
| Q-7 | `diff` for a position the draft does not have | refused |

**Falsifier.** Dogfooding at the order of work's step 5 shows authors routinely re-running a
multi-target command after one bad operand, and losing work to whole refusal. **Breaks:** "nothing
is done in part"; the rule would become per-operand outcomes, and the exit-code table would need a
partial code.

## P-3 — W1 wins over `domain rm` (Q-8)

- `domain rm` is a change set like any other. If removing a node, and the edges incident to it,
  leaves a violation anywhere, the change set is refused (W1), and the diagnostic lists the nodes
  that would violate.
- `domain rm` takes several elements, so the author removes a node and its dependants in one
  change set.
- No `--cascade`. The tool never removes what the author did not name.

**Ground.** W1: "No change set enters the draft log if it carries a violation." A removal is a
change set. Making an exception for `rm` would create the one path by which the head carries a
violation, and F-5 shows `validate` relies on there being none.

**Falsifier.** An element whose dependants cannot be removed in the same change set because each
removal order passes through a violation, and the set as a whole still violates. **Breaks:**
removal would be impossible without a staged path, and the rule would need `--cascade` or a
staging area.

## P-4 — every write takes a reason, given as `--why` (Q-9)

- Every write verb takes `--why <text>`. A direct write by the author without one is refused
  when the command is not interactive. At a terminal, the tool asks for the reason in one line.
- Adoption keeps Draft 5's default (a `ref` to the proposal). It is the only write with a
  default, because it is the only one with a reason already written.
- A direct write's record has `why` the author's text, `by` the author and `status: accepted`,
  with the acceptance beside it (ch. 3).
- No generated reason. "domain new entity Order" restates the change; it is not a reason, and
  W11's non-empty `why` would hold in letter and fail in purpose.

**Ground.** W11 requires a non-empty `why` on every record. Draft 5 makes every direct write a
signed acceptance, so the author is already asked for an act; the reason is asked in the same
act.

**Weakest point of this proposal.** It costs the author a line on the most frequent CLI act.
Draft 5 says authority "costs the author nothing more", and that sentence is about signing, not
reasons, so P-4 does not contradict it, but it does add friction there.

**Falsifier.** At step 5's dogfooding, a large share of direct-write reasons are placeholders
(single characters, repeated text). **Breaks:** the rule makes noise, not reasons; the remedy would
be a session-level reason, or reasons on batches.

## P-5 — export is a write, once per content (Q-10 to Q-12)

- **The record is in the draft log.** The What-version record is a `dpp/1` record of the draft
  log, under id `what` (`what.md` §2.3), exposed through the file binding like every other
  record. W11 applies: it has a non-empty `why`, so export takes `--why` (P-4).
- **One version per content.** An export writes a new What-version only if the graph hash or the
  set of decisions in force differs from the latest What-version's. Otherwise it re-emits the
  latest record, byte for byte, and asks no reason. Exporting twice at one position is one
  version. Ground: W7, read as covering the record (F-3); and `what.md` §2.3, where equal graph
  hash and equal decisions mean the same specification. `UNVERIFIED — Emil review`: that W7 covers
  the record.
- **A What-version is not a What decision.** Writing it moves no element. Whether it is a new
  position of the draft log (ch. 3: "every verb is a commit") or a record beside the position it
  versions is left to the implementation, as long as the rule above holds. `UNVERIFIED — Emil
  review`.
- **`--canonical` goes.** The canonical document is the default, and is the format named
  `canonical` for `--format`. One act, one spelling.
- **`--list-formats` becomes `product format list`.** Listing the registered exporters is a read
  of the binary, not of a product, so it takes no `--product` (P-6).

**Falsifier.** A reader who needs two exports of the same content with different reasons (for
example, one handed to two Writ instances). **Breaks:** "one version per content"; versions would
be per export, and W7 would have to exclude the record explicitly.

## P-6 — `--product` (Q-13)

- `init` and `format list` take no product.
- `product product new <name>` takes the name as its operand. `product product list` takes none.
- Every other verb takes `--product <name>`. It may be omitted when the repository holds exactly
  one product. With two or more, omitting it is a usage error that lists them.
- No "current product" file. Hidden state that changes what a command does is a second source of
  operands.
- An MCP session fixes its product when it opens (ch. 6, "Authoring session": a product is an
  input).

**Falsifier.** An author with several products who works in one for hours and finds the flag the
main cost. **Breaks:** "no current product"; a per-session default would be needed.

## P-7 — operands: a naming rule in the definition, the grammar in product-cli (Q-14, Q-15; F-2)

**In the definition.**

- `domain new <kind> <label>`: the operand is a label. The tool mints the IRI.
- **An element reference** (`<ref>`) is one of: the element's IRI; its ULID; or a label that
  names exactly one element of the product. An ambiguous label is refused, and the diagnostic
  lists the candidates.
- Each kind's fields are the properties the edition's shapes give its class. A flag is the
  vocabulary term's local name in kebab case, unless the definition names another (ch. 4, "Terms",
  already allows that). So the field list follows the edition and is never written twice.
- The short forms the issue asks for, in the commands table:
  - `domain show <ref>…`, `domain rm <ref>…`, `domain list [--kind <kind>] [--within <ref>]`;
  - `scenario new --within <decider|projector> <file>`, in the scenario format (ch. 4),
    `scenario list [--within <ref>]`, `scenario run [<ref>…]`;
  - `question new <statement> --concerns <ref>… [--blocks <phase>]`,
    `question answer <ref> <answer> [--revise]`;
  - `proposal show <n|id>`, `proposal reject <n|id>… --why <text>`.

**In product-cli.** A reference page per verb, generated from the kind registry and the edition's
shapes, with a test that every kind's flags are its shapes' properties.

**Falsifier.** A kind whose authored form cannot be read off its shapes (for example, a property
that must be derived, or one that is a list of structured values). **Breaks:** "the field list
follows the edition"; that kind would need flags written by hand, in product-cli's reference.

## P-8 — the three acts with no verb (Q-16 to Q-18; F-4)

**Import (Q-16).** `product product new <name> --from <export>` founds a product whose first write
is the import of a canonical export.

- It goes through W1, as a direct write by the author with a `why`.
- It keeps the export's P and element IRIs, which W8's byte-identity needs.
- There is no import into a draft that already holds a What. Merging two Whats is out of scope.
- The fixtures of ch. 7 ("imports through W1") use it.

`UNVERIFIED — Emil review`: an imported product keeps the exported P, and its new draft log has a
new `system`. Then two drafts of one P exist, the case Draft 5's "One product, two foundings"
leaves open.

**Undo (Q-17).** Undo is a write (F-4).

- `product undo` withdraws the author's latest decision. It writes a new version of that
  decision, `status: withdrawn`, with a `why`, and the reverse of its change set, shape-checked
  under W1.
- It never rewinds the log. Positions are immutable; undo is a new one.
- Only the latest decision in force can be undone. An earlier one is withdrawn by
  `undo <decision>`, which W1 refuses if a later decision depends on it.
- ch. 3's sentence becomes: "`diff` and 'what changed in this session' are reads over it; undo is
  a write that withdraws a decision."

**Advancing a phase (Q-18).** The author advances, not the agent.

- `product session advance` at the CLI, an action in the workbench, and a request the agent may
  make by elicitation.
- It is refused while an open question that blocks the current phase is unanswered (ch. 3, MCP:
  "open questions … gate advancing").
- The agent cannot move its own gate, for the reason the agent cannot adopt (W12): the phase is a
  limit on the agent.
- Advancing changes no What, so it writes no decision record. It is recorded with the session.
  `UNVERIFIED — Emil review`: whether a phase change should be a `dpp/1` record of its own.

**Falsifier.** For advancing: an agent session where the author is absent by design (a batch
proposer run over a document). **Breaks:** "the author advances"; a phase could then never move,
and the rule would need a grant to the agent, which Draft 5's first stage of authority does not
have. #81 may change the phase order; the overlap is recorded, not resolved.

## P-9 — exit codes (Q-19; F-5)

| Code | Meaning | Examples |
|---|---|---|
| 0 | the command did what was asked, and its verdict, if any, is clean | a write landed; `validate` found nothing at the asked severity |
| 1 | the command ran, and its verdict is negative | `validate` found violations, or warnings with `--strict`; a scenario, simulation or conformance run failed |
| 2 | usage: the command could not be read | unknown verb or flag; `adopt` with no operand; `--product` omitted with two products |
| 3 | refused: the command was read, and nothing was written | P-2's cases; a violation at write (W1); a stale proposal; a phase-locked write (W9) |

**`domain validate`.** Findings are its outcome, and a non-empty outcome at the asked severity
exits 1. So `validate --strict` can gate a CI job, as a linter does. By F-5, without `--strict`
it exits 1 only on a draft that reached a violation outside W1.

**Ground.** 2 for usage follows the common convention of command-line parsers. Separating 1 from 3
lets a script tell "the What has findings" from "the command was wrong", which a CI job needs.
`UNVERIFIED — Emil review`: the numbers themselves are Claude's choice.

**Falsifier.** A verb whose outcome is neither clean, negative nor refused (for example, a
conformance run that could not reach the runner). **Breaks:** the four-code table; the remedy is a
fifth code, not overloading 1.

## P-10 — one verb, two acts, named as two (Q-20)

The definition already separates them. P-10 names them where the verbs are:

- ch. 3 says: every write verb is one of two acts, chosen by who is writing, never by a flag. The
  author's write is a decision at the head (accepted, signed). The agent's write is a proposal
  beside it (proposed, `attributedTo` the author, with a required reason).
- No verb is added. The session decides the act (ch. 6, "Authoring session").

**Ground.** Draft 5 holds both acts already (ch. 3, "Proposals and decisions"; W12). The change is
naming, so that a model of the verbs (Deed's, or the method's act map) reads two acts where there
are two.

**Falsifier.** An actor who is both author and agent in one session, for example an author
driving the MCP surface by hand. **Breaks:** "chosen by who is writing"; the act would need to be
chosen by the surface instead.

## What G2 would do, if all are accepted

- File `DDD-dec-140` with P-1 to P-10 as its rulings.
- Draft 6 of `product-definition.md`: ch. 3's commands table and the sentences named above; a new
  ch. 3 section, "Each write as an act", holding P-2, P-4, P-9 and P-10; ch. 4's export and
  What-version paragraphs (P-5); "Not settled yet" gains the points P-1 and P-8 leave open; "Where
  this comes from" gains the rows.
- Successor items: product-cli's reference page (P-7); the open points marked `UNVERIFIED`.
