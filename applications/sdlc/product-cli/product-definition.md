# Product: product definition

<!-- ddd:doc
reader: whoever builds, reviews or changes the rewritten product-cli, the tool that authors a product's What, and the people who will author with it
act: know what the tool promises, to whom, through which surface and formats, under which guarantees, and how it is built and accepted; and change it outside-in
pin: v5.15.2
basis: [DDD-dec-113, DDD-dec-116, DDD-dec-117, DDD-dec-125, DDD-dec-140, DDD-dec-145, DDD-dec-72, DDD-dec-73, DDD-dec-63, DDD-dec-64, DDD-dec-57]
status: current
supersedes: a1d42fb:applications/sdlc/product-cli/product-definition.md
-->

This is the definition of the rewritten product-cli. It replaces the Rust workspace of the same name. It lives here, in decision-driven-design beside the What it implements; the tool, its ADRs and its tests live in `mindovermachine-dev/product-cli` (chapter 7). What carries over is listed in chapter 8; everything else is new, and "it was like that before" is not a reason for anything in this document.

Read it if you build or review the tool, or will author a What with it. It is written outside-in: the promise first, the implementation last. Chapters 1 to 6 are the product; chapter 7 is how it happens to be built and may change without the product changing.

**How settled this is.** Draft 7, of 2026-12-11. Everything here is decided, except the points marked *(open)* and listed in "Not settled yet". Where a decision replaced an earlier one, the text states the decision in force and lists the replaced ones in "Where this comes from". The tool's authority is stated in its first stage: the genesis and acceptance are here, and roles, scopes over decision kinds and grants to others wait for the authority profile's own rework ("Not settled yet"). The `sdlc:` edition it implements is edition 1, shipped in decision-driven-design `v0.6.0`. The tool is not yet built: chapter 7's order of work says how far it has got.

## 1. The promise

A machine-checkable statement of what a product does, with an executable oracle for its behaviour, exported as one graph that someone else can sign.

Four consequences follow and are the whole product:

- **The What is authored in conversation, and every step of it is a decision.** An agent proposes; the author watches the graph, its findings and its open questions change live, and adopts or rejects each proposal. Each adoption is a `dpp/1` decision record with its reason, so specification moves at the speed of the conversation and every element of the What traces to the person who adopted it.
- **The What is a graph with shapes, never prose with diagrams.** Anything that cannot be stated as a node, an edge or a shape is not yet specified, and the tool says so rather than accepting it.
- **Behaviour is executable before any code exists.** A Decider and a Projector are simulated sound and complete against scenarios drawn from the flows. The same scenarios later judge realised code through a wire protocol the tool implements.
- **What the tool puts in force is in force in the draft alone, and it decides nothing about realisation.** It records the author's decisions over the What as `dpp/1` records. An adoption is an acceptance under a grant of the draft log (chapter 3, "Authority in the draft log"), so the draft says who was entitled to adopt each change. That force ends at the draft log's edge. The tool produces a canonical document. What that document is held against, who accepts it under which grant in Writ, and from which position it is in force there, belong to Writ.

Everything below is how.

## 2. Who it is for

A product owner, a designer or an agent authoring what a product does, and an engineer who needs an oracle to realise against. Three roles, one surface.

| Role | Does | Through |
|---|---|---|
| Author (product owner, designer) | names the product, its domains and systems; models entities, events, commands, Views, UI steps, flows, journeys, subjects, quality demands; answers open questions; adopts or rejects the agent's proposals | the workbench, the CLI, or an agent session driving the same verbs |
| Agent | proposes What from an interview or a document, within a phase-gated session, writing only proposals through the tool's verbs | the MCP server |
| Realiser (engineer, or a build agent under Writ) | derives Decider and Projector signatures, reads scenarios, runs the behavioural-conformance runner against realised code | the CLI and the wire protocol |

**The author's day.** The author talks to an agent with the workbench open beside the conversation. The agent proposes; each proposal appears on the graph with its reason and its findings; the author adopts or rejects it. A flow is sketched. The tool refuses a UI step that names a dropdown or a View over an event nobody emits, and reports a command whose Decider does not yet handle it as a finding to answer. The Decider's signature is derived and its logic authored. Scenarios run. The export is handed to Writ.

**The realiser's day.** Read the accepted What at a position through Writ, build, run the runner, land.

Neither edits the other's artefact.

## 3. The surface

### Commands

A repository holds one or more products under `.product/products/<name>/`, each with its own draft log. A verb that works on a product takes `--product <name>`. It may be left out when the repository holds exactly one product; with two or more, leaving it out is a usage error that lists them. There is no "current product" file. `init` and `format list` take no product, and `product new` and `product list` take none as a flag.

| Verb | What it does |
|---|---|
| `product init [--demo]` | scaffolds `.product/`, and nothing else. With `--demo`, it also runs `product new` for the worked example |
| `product product new <name> [--from <export>]` | founds the product's draft log: mints its `system` identifier, assigns the product IRI P, and founds the genesis grant for the author ("Authority in the draft log"). With `--from`, the first write imports a canonical export ("Acts the guarantees imply") |
| `product product list\|show` | the product root (§3.0): name, purpose, owned domains and systems |
| `product domain new <kind> <label> …` | captures a What node of one of the kinds listed below. The tool mints its IRI; the operand is its label. The flags are the kind's properties in the edition's shapes ("Operands"). Refuses a change set with a violation (W1) |
| `product domain show <ref>…`, `list [--kind <kind>] [--within <ref>]`, `rm <ref>…` | inspects nodes, or removes nodes and their links in one change set, which W1 refuses if it leaves a violation ("Each write as an act") |
| `product domain validate [--strict]` | violations; with `--strict`, also the warning findings of chapter 5 (W3, W4) |
| `product domain export [--format <name\|IRI>]` | the What, written by an exporter over the canonical graph. The default is the canonical document, the format named `canonical`, which is what Writ lands. `--format` selects another registered exporter. An unknown format, or an edition the exporter does not support, is refused with a diagnostic and no output. An export is a write: it records a What-version in the draft log, once per content, with a reason (chapter 4, "The What-version record") |
| `product format list` | each registered format: name, IRI, media type, supported editions, stability. A read of the binary, not of a product |
| `product decider derive\|validate\|simulate <aggregate>` | derives a Decider's signature from the event model, checks the authored logic against it, runs its scenarios |
| `product projector derive\|validate\|simulate <view>` | the read-model peer |
| `product primitive new\|validate <id>` | a named-algorithm primitive: reference, I/O contract, oracle pairs (§3.5) |
| `product scenario new --within <ref> <file>`, `list [--within <ref>]`, `run [<ref>…]` | a given/when/then over events, a command (with a subject) and expected events or state, in the scenario format (chapter 4); drawn from flows or authored |
| `product conformance run <runner>` | drives a realised implementation through the wire protocol (§6) with the product's scenarios and reports outcomes |
| `product question new <statement> --concerns <ref>… [--blocks <phase>]`, `list`, `answer <ref> <answer> [--revise]` | open questions as authored nodes: what the graph cannot yet decide, which nodes they concern, what they block. An answered question is answered again only with `--revise`, as a new version of the answer's decision |
| `product diff [<p> <q>] [--export <file>]` | what changed between two draft positions, or between the draft and a given export |
| `product undo [<decision>]` | withdraws the author's latest decision, or the one named: a write ("Acts the guarantees imply") |
| `product session advance` | moves the authoring session to its next phase; the author's act ("Acts the guarantees imply") |
| `product proposal list\|show\|adopt\|reject\|review` | the agent's pending proposals; `adopt` and `reject` write the author's decision record, with its reason (below). `adopt` takes one or more numbers or ids, or `--all`; `show` takes one; `reject` takes one or more, with `--why`; `review` steps through pending proposals one at a time (below) |
| `product key list\|add\|rotate\|close` | the author's keys ("Keys") |
| `product vet <what-version> --feasible\|--infeasible --why <text> [--ref <decision>]` | records a vetting decision over a What-version ("Vetting") |
| `product view [--port <n>]` | the workbench: a live view of the draft log on localhost (below) |
| `product mcp [--http]` | the agent surface, same verbs, phase-gated (below); with `--http`, also starts the workbench |

**Node kinds for `domain new`:** `entity`, `value-object`, `field`, `relation`, `invariant`, `context`, `mapping`, `reference-data`, `event`, `command`, `view`, `trigger`, `ui-step`, `interaction`, `state-annotation`, `content-key`, `flow`, `system`, `context-of-use`, `declared-target`, `journey`, `subject-kind`, `quality-demand`. `subject-kind` replaces `actor-kind`, following chapter 8's term.

**Elements within an owner.** `field`, `interaction`, `state-annotation` and `content-key` are elements by the rule "anything a binding, a baseline, reads, a scope key or a wire request names is an element". Each is written with `--within <owner>`, and the write is refused without it: a field within its entity, value object, command, event, subject kind or view; an interaction and a state annotation within their UI step; a content key within the product or a system (`what.md` §3.0). `context-of-use` is `sdlc:ContextOfUse` and `declared-target` is `sdlc:DeclaredTarget` (`what.md` §3.2.2, §4.1).

**What has no kind, and why.** None of these is authored as a node:

| In the vocabulary | How it is written | Why |
|---|---|---|
| An AIO | as the value of an interaction's `--typed-as`, one of the edition's ten | AIOs are framework vocabulary, not What elements (`what.md` §3.2.2). An adopter registers none in edition 1 |
| A WCAG criterion | as a `--must-satisfy` W3C IRI on a step or an interaction | criteria are not What elements, and nothing is re-minted under P (`what.md` §3.2.3) |
| An attestation | not in this tool | it is a signed record and a ground reading, held as the authority profile says (`what.md` §3.2.3) |
| The page graph | as the transitions between UI steps (`sdlc:transitionsTo`), the system root's edges, and flows | it is one graph of UI steps and their transitions, not a node (`what.md` §3.2.4) |
| A system's root | by `domain new system`, in the same change set | each system has exactly one (`what.md` §3.2.4) |

Exporting goes through one seam: every export, the canonical one included, is written by an exporter over the canonical graph (§4, "Exports").

### The draft log

The working copy is a positioned log of its own (Varve, embedded, kept in Git). Every write is a commit; `diff` and "what changed in this session" are reads over it. Undo is a write that withdraws a decision, never a rewind ("Acts the guarantees imply"). Draft positions are local to the author and are not Writ positions. The export is a document, not a position: Writ computes its own delta when it lands it.

- **The header.** Each draft position is one Varve position and one header of the authority profile's positioned log (`authority.md` §6.1): `position`, `clock`, `previous`, `records` (the decisions, acceptances and key bindings landed there, in the order judged), `refused` and `hash`.
- **A refused write is not a refused attempt.** A write refused for a shape (W1, W5), a derivation (W2), a phase (W9), a stale adoption, or any refusal of "Each write as an act" is refused before it is staged. It gets no position and no header, and the log is unchanged. The header's `refused` is for acts of authority judged at a position.
- **In this stage `refused` is empty.** The tool is the draft log's one writer, and it judges an act of authority before it stages it. So every header writes `refused`, and in the first stage it is always empty.

### Proposals and decisions

The draft log is a `dpp/1` conformant system (`dpp/1` §8). Every change that reaches its head is a decision record (`dpp/1` §3) with a non-empty `why`.

- **The agent proposes.** An agent's write is a proposal: a change set, shape-checked (W1) and phase-gated (W9) when submitted, held beside the head and not in it.
  - Its record has `status: proposed`, `by` the agent's identity (`dpp/1` §3.4: software is `by`, never a person), `attributedTo` the author, and the agent's reason in `why`.
  - An agent may submit two or three proposals as alternatives to one another.
- **The author adopts or rejects.**
  - Adoption is a new version of the proposal's decision: `by` the author, `status: accepted`, `why` the author's reason or a `ref` to the proposal, and the change set pinned. The change set is shape-checked again against the head it lands on. With it goes the author's acceptance record ("Authority in the draft log").
  - Rejection is a new version with `status: withdrawn` and its reason.
  - Adopting one alternative withdraws its siblings, each with a `why` referring to the adopted one.
- **The author writes directly.** A CLI write by the author is a decision record with `by` the author, `status: accepted` and `why` the author's reason (`--why`, "Each write as an act"), with no proposal step, and the author's acceptance record with it.
- **What the statuses mean** is fixed by this tool's profile (`dpp/1` §9.4, chapter 4): `accepted` means adopted into this author's draft. A status carries no force, permission or grant, and no reader may infer any from it (`dpp/1` §3.4). Force in the draft comes from the acceptance record beside the decision, and from nothing else.

### Authority in the draft log

The draft log claims the authority profile ([`authority.md`](../authority.md)) for itself, in a first stage.

- **The genesis.** `product product new` founds the draft log's genesis grant, one per product. Its holder is the author, and it names the product IRI P (`authority.md` §2.2). It is unscoped within the draft, so the author passes every scope check.
- **Adoption is an acceptance.** Every adoption, and every direct write by the author, carries an `acceptance` record (`authority.md` §4.1): signed by the author, pinning the decision's version, and naming the grant it is made under.
- **A proposal is never an act of authority.** It carries `attributedTo`, and the profile refuses any record that does as an acceptance, whoever its `by` is (`authority.md` §5.1). The agent surface has no adopt verb (W12).
- **Keys.** The tool signs through the author's own signer and stores no key material. The genesis binds the author's first key (`authority.md` §2.2, §5.3); "Keys" below binds the others.
- **It costs the author nothing more.** One author holds the genesis, so no adoption waits on anyone else, and signing asks for no act beyond the adoption itself ("Adopting on the fly").
- **Force is local.** What is in force in the draft is in force in the draft log and nowhere else. An acceptance of a record in another system is never valid (`authority.md` §4.1, property A13). So nothing Writ accepts is in force here, and nothing adopted here is in force in Writ.
- **Not in this stage.** Roles, scopes over decision kinds, and grants to anyone but the author ("Not settled yet"). Until then a draft log has one author.

### Keys

`product key` binds, rotates and closes the author's keys. Each act writes a `key-binding` record of the authority profile (`authority.md` §5.3) into the draft log. A key act is an act of authority, so it is the author's alone and is not on the agent surface.

| Verb | Record | Signed by |
|---|---|---|
| `key list` | (a read) | |
| `key add <public-key> --why <text>` | `act: "add"` | a live key of the author, and the new key |
| `key rotate <old> <new> [--since <p>] --why <text>` | `act: "rotate"` | the key it closes, and the new key |
| `key close <key> [--since <p>] --why <text>` | `act: "close"` | a live key of the author other than the one closed |

- **The new key signs its binding,** so that nobody binds a key they do not hold. The profile publishes this ("Decision records and the profile").
- **`--since` on a rotation** has the meaning `authority.md` §5.3 gives it on a close: acceptances signed by the old key from that position are reported as needing re-acceptance. A rotation after a compromise is the common case.
- **The last live key cannot be closed.** Closing it is refused; the author rotates instead.
- **Losing every key ends the draft log.** In this stage there is no fallback grant, so the author founds a new draft log by `product product new --from` the last export, whose `basedOn` reaches the old decisions as provenance (`authority.md` §2.5). A fallback comes with grants to others, in the second stage.
- **The key's form is the signer's.** The definition names none. product-cli's signing ADR chooses it, and the profile publishes it.

### Vetting

A change to the What is feasible or not by a decision about the How, made by whoever holds the grant for it, by any means. The tool records that decision and holds the verdict.

- **The unit is a What-version.** It is vetted as a change: its difference from the What-version it supersedes. Every What-version is unvetted until a vetting decision pins it. "Unvetted" is derived from the records, never stored.
- **The vetting decision** is a `dpp/1` record in the draft log, `basedOn` the What-version it vets, with `verdict` `feasible` or `infeasible` in the tool's dotted member, and a `why`. In this stage only the author holds a grant in the draft log, so the author records it with `product vet`. Where the vetting was made elsewhere, by the How's owner in Writ for example, `--ref` pins that decision in `basedOn`: provenance, never force. It is not on the agent surface. In the second stage, a holder of a grant for the vetting act writes it directly.
- **Stale.** A vetting is stale once a later What-version changes, by element hash, an element its change covered. A stale vetting is shown as stale and never re-evaluated. Both are computed from the records alone.
- **Projected, never reported.** The draft shows a vetting as projected. Landing makes it reported, and landing is Writ's: a landing decision reaches the vetting by a pinned `basedOn`, and the tool never marks it.
- **Admissions are not here.** Admitting vetted ground into a system, and the violation for an element that reaches unadmitted ground, need vocabulary and a shape that edition 1 does not have ("Not settled yet").

### The workbench

`product view` serves a live, local view of the draft log in a browser. It follows the draft log rather than any one writer, so it updates on every new position whoever wrote it: the CLI, an agent over stdio MCP, or an agent over HTTP MCP. It shows:

- the structure, behaviour and surface of the What at the head;
- the session: the current phase, what the last decision changed, and who decided it (agent proposal or author);
- pending proposals with their reasons, findings and alternatives, each with adopt and reject;
- findings (W3, W4) and open questions, as what to answer next.

Its only writes are adopt and reject, and they go through the same verbs as the CLI, so W1, W9 and W12 have one enforcement point. It binds to localhost.

**The layout is the host's.** Where each element of the graph is drawn is computed by the host and served with the graph. The client draws what it is given. The layout therefore leaves the host as bytes, and a test observes it there.

**Its reads are not a format.** The HTTP reads the client makes of the host are internal to the binary: both ship together, and nothing else reads them. They are not a format of chapter 4 and are not under read-forever.

### Adopting on the fly

Adoption is the author's most frequent act, so it costs one action wherever the author is.

- **Adoption needs no typing.** By default an adoption's `why` is a `ref` to the proposal, pinned in `basedOn` (`dpp/1` §3.4): "adopted for the reason the proposal gives". The author types a reason only to add one.
- **Rejection needs one line, and the agent reads it.** `dpp/1` requires a non-empty `why`, so rejection asks for a short reason, with a few one-press reasons offered (out of scope, wrong, duplicate, not yet). The reason is returned to the agent as the outcome of its proposal, so a rejection is also the instruction for the next proposal.
- **The workbench.**
  - Each pending proposal is a card beside the graph. The change it would make is drawn on the graph in place: added, changed and removed elements marked. The card shows its reason and the findings it would add or close.
  - Keyboard: next and previous proposal, adopt, reject, and choose among alternatives. Adopting one alternative withdraws its siblings in the same action.
  - A selection, or everything pending in the current phase, can be adopted in one action after a confirmation that states the count. Each proposal still gets its own record.
  - A proposal that no longer holds against the head is marked stale, with adopt disabled and the failing shape shown.
- **The CLI.**
  - `product proposal list` numbers the pending proposals.
  - `product proposal adopt 3 5` or `adopt --all` adopts by number. `--why` adds a reason.
  - `product proposal review` steps through them one at a time, showing each change set and its reason, with single-key adopt, reject, skip and quit, in the manner of `git add -p`.
- **In the conversation.** Where the MCP client supports elicitation, the agent may ask the author to adopt its proposals inline. The tool, not the model, sends the elicitation request, and the author's answer goes from the client to the tool without passing through the model, so the adoption's `by` is the author. Where the client does not support elicitation, the agent points the author to the workbench or to `review`. The profile records that an adoption made by elicitation trusts the client to have shown the request to the author.

### Each write as an act

**One verb, two acts.** Every write verb is one of two acts, chosen by who writes and never by a flag. The author's write is a decision at the head: `status: accepted`, signed, with its acceptance. The agent's write is a proposal beside the head: `status: proposed`, `attributedTo` the author, with a required reason. The session decides which (chapter 6, "Authoring session"). No verb exists for one act and not the other, except adoption (W12), the key acts ("Keys") and vetting ("Vetting"), which are the author's alone.

**Every write has a reason.** Every write verb takes `--why <text>` (W11).
- At a terminal, a missing reason is asked for in one line. Elsewhere, a write without one is refused.
- Adoption alone has a default: a `ref` to the proposal ("Adopting on the fly"), because it is the only write whose reason is already written.
- The tool never generates a reason. "domain new entity Order" restates the change; it is not a reason.

**Refusal.** A verb that names something that does not exist, or would create something that already exists, is refused:
- nothing is written to the What, and the head does not move (as W1). The attempt is not recorded in a header ("The draft log");
- the diagnostic names the operand and the reason;
- a command naming several things is refused whole if any one fails. Nothing is done in part.

| Case | Outcome |
|---|---|
| `init` where `.product/` exists | refused; there is no repair |
| `product new` for an existing name | refused |
| any verb naming an unknown element, proposal, question, primitive or position, reads included | refused |
| `question answer` on an answered question | refused unless `--revise` |
| `decider derive` for an aggregate no command targets; `projector derive` for a View no event feeds | refused, naming what is missing |
| `adopt 3 5` where 5 is unknown | refused whole: nothing is adopted |
| `adopt` with neither numbers nor `--all` | a usage error |

**Removal does not beat W1.** `domain rm` is a change set like any other. If removing the named nodes, and the edges incident to them, leaves a violation anywhere, it is refused, and the diagnostic lists the nodes that would violate. The author names a node and its dependants in one `rm`. There is no `--cascade`: the tool never removes what the author did not name.

**Exit codes.**

| Code | Meaning | Examples |
|---|---|---|
| 0 | the command did what was asked, and its verdict, if any, is clean | a write landed; `validate` found nothing at the asked severity |
| 1 | the command ran, and its verdict is negative | `validate` found violations, or warnings with `--strict`; a scenario, simulation or conformance run failed |
| 2 | usage: the command could not be read | an unknown verb or flag; `adopt` with no operand; `--product` left out with two products |
| 3 | refused: the command was read, and nothing was written | the refusals above; a violation at write (W1); a stale proposal; a phase-locked write (W9) |

A verb whose outcome fits none of these gets a fifth code; 1 is never overloaded. Under W1 the head carries no violation, so `validate` without `--strict` exits 1 only on a draft that reached one some other way.

### Operands

- **An element reference** (`<ref>`) is the element's IRI, its ULID, or a label that names exactly one element of the product. An ambiguous label is refused, and the diagnostic lists the candidates.
- **A kind's flags** are the properties the edition's shapes give its class. A flag is the vocabulary term's local name in kebab case, unless this definition names another (chapter 4, "Terms"). The list follows the edition and is never written twice.
- **The grammar of each verb** is a reference page in `mindovermachine-dev/product-cli`, generated from the kind registry (chapter 7) and the edition's shapes, with a test that every kind's flags are its shapes' properties. It may add detail to this chapter, and may not contradict it.

### Acts the guarantees imply

- **Import.** `product product new <name> --from <export>` founds a product whose first write imports a canonical export: a direct write by the author, with a reason, through W1. It keeps the export's P and element IRIs, which W8 needs. A draft that already holds a What takes no import; merging two Whats is out of scope. Chapter 7's fixtures are imported this way.
- **Undo.** `product undo` withdraws the author's latest decision in force: a new version of that decision, `status: withdrawn`, with a reason and an acceptance, and the reverse of its change set, shape-checked under W1. `product undo <decision>` withdraws an earlier one, and W1 refuses it if a later decision depends on it. Undo never rewinds the log; it adds a position.
- **Advancing a phase.** The author advances a session's phase, never the agent: by `product session advance`, in the workbench, or by elicitation answered by the author. It is refused while an open question that blocks the current phase is unanswered. The phase is a limit on the agent, so the agent cannot move it, as it cannot adopt (W12). Advancing changes no What and writes no decision record; it is recorded with the session.

### MCP

The same verbs, over stdio or HTTP, in a phase-gated session: structure (§3.0, §3.1), then behaviour (§3.2 to §3.5), then surface (§3.2.1 to §3.2.4), because each derives from the one before.

- Read verbs from an earlier phase stay callable; writes lock to their phase.
- Every write verb of an agent session creates a proposal, and requires a reason.
- Open questions are phase-free and gate advancing. Advancing is the author's ("Acts the guarantees imply"); the agent may ask for it by elicitation.
- There is no adopt, no reject, no land, no grant, no key act, no vetting and no signing on the agent surface: adoption is the author's, in the workbench, at the CLI, or by elicitation answered by the author ("Adopting on the fly"). An agent session ends with an export, which is handed to Writ by whoever holds a grant there.

## 4. The formats

Every format has a specification page and a conformance suite before any implementation, and is under a read-forever rule from the first release.

Section numbers in this chapter and the next are `applications/sdlc/what.md`'s. The mapping from the old Framework sections is `what.md`'s appendix.

### The vocabulary (`sdlc:`)

The vocabulary is `sdlc:`, owned by decision-driven-design (`applications/sdlc/`), where the What now lives; this tool implements it and owns nothing of it. `pf:` is retired. Element identity is the What's ruled identity form (`what.md` §2.2 and §2.3): a stable product IRI P, flat element IRIs `P/what/<ULID>` with names as labels, RDFC-1.0 as the canonical form, a What-version as a `dpp/1` record. The §4 to §7 classes are not carried.

The content is the What subset of the Product Framework:
- product, domain, system, bounded context;
- entity, value object, field, relation, invariant, context mapping, reference data;
- event, command, View with its state space, trigger with its subject kind;
- UI step and interaction, AIO, context of use, page graph and application root;
- WCAG criterion and attestation;
- flow, journey;
- Decider, Projector, scenario, named-algorithm primitive;
- quality demand, subject kind and claim, scope rule, declared target;
- open question.

**Terms.** This definition and every specification page cite the vocabulary's own terms: `sdlc:subject` on a trigger, `sdlc:keyedBy` on a Projector, `sdlc:wireName` and `sdlc:within`. CLI flags may use other names. Earlier drafts' `acts_as` and `keyed_by` read as these terms.

The vocabulary is versioned by edition. An export states its edition. A later edition never changes the meaning of an earlier one; migration is a new export.

### Shapes

The shapes and rules live with the vocabulary, in decision-driven-design (`applications/sdlc/`), versioned by the same edition. The content:

- SHACL shapes for every node kind (the per-node checks);
- SPARQL rules for the graph-level checks (chapter 5).

They are the author's feedback in this tool and, at the same edition, Writ's enumerated decisions over the same graph. One artefact, two roles; never two copies.

**How the edition is carried.** The edition is pinned by `(versionIRI, hash)`, as decision-driven-design rules for its editions: `owl:versionIRI` and the sha256 over `ontology.ttl` then `shapes.ttl`, the bytes as tagged.
- The binary embeds both files byte for byte, because the version IRI does not dereference to them and the binary runs offline.
- The build fails if the embedded bytes do not hash to the pin.
- There is no edited copy, no second source and no runtime fetch.

The one hash law ("The canonical export", below) governs What graph content. The edition itself is pinned as files.

**The validation regime and the severities** are the edition's (`what.md` §7.2):
- **The data graph** is the What graph merged with the edition's `ontology.ttl`. Validation uses SHACL Core class semantics (`rdf:type/rdfs:subClassOf*` over that merged graph) with SHACL-SPARQL, and no RDFS or OWL entailment.
- **The ontology** is never part of a What graph's hash or of an export.
- **`sh:Violation`** refuses at write (W1, W5).
- **`sh:Warning`** is a finding (W3, W4). It is reported, never refused.

A requirement added to an edition after an example is pinned enters as `sh:Warning`, and may become a violation only in a later edition.

If the edition keeps pattern conformance (`what.md` §3.2.0, every command traces to a trigger) a violation, then `domain new command` takes its trigger in the same change set, and an agent proposes them together.

### The canonical export

**The canonical document.** The landable graph document is the RDFC-1.0 canonical N-Quads serialisation of the What graph at one draft position, in the default graph, under decision-driven-design's hash law for the What (`what.md` §2.3). It is the only graph document Writ lands. Writ must accept it as such; that is a change requested in Writ (Writ #22), not made here.

**Its format IRI is not this tool's.** Writ lands this format and references nothing of this tool (chapter 6), so the IRI that names it is decision-driven-design's: `https://decision-driven-design.dk/ns/sdlc/format/canonical/1` (`what.md` §2.3). The same section fixes its layout, a directory of `what.nq` and `logic/<hex>`, and keeps it independent of the edition. This tool names only the formats it owns: its derived exports, the logic media type and its profile.

**What the export contains.**
- **The graph.** One graph: the What nodes, with every Decider and Projector carrying `sdlc:logic` (a `sha256:` digest) and `sdlc:logicMediaType`, as the What's identity form rules (`what.md` §2.3).
- **The logic artefacts.** The authored logic itself, one file per digest, in the logic media type (below).

The canonical export is the graph document plus the artefacts its digests name. A digest in the graph with no artefact beside it is a malformed export. The graph hash and the element hashes cover the logic through the digests.

**Determinism.** Two exports of the same draft position are byte-identical, graph and artefacts alike. Element IRIs are minted when a node is first written, so two authors who independently author the same What hold different IRIs and export different bytes. Identity comes from the draft log, not from content.

**Element hashes.** Each element's hash is taken over its description, canonicalised on its own (`what.md` §2.3). The description rule is `sdlc:`-specific, so it is implemented here over Varve's canonicaliser and never put into Varve. Its vectors over decision-driven-design's examples are offered there as a further cross-check. The conforming second implementation of the canonical form that decision-driven-design is waiting for stays Varve's published vectors.

### The What-version record

Every export carries its manifest as a What-version `dpp/1` record. It is JSON, per `dpp/1` §3, not RDF; the PROV-O rendering of `dpp/1` §10 is non-normative and lossy. It has four parts.

- **The ruled shape.** It is the What-version record of `what.md` §2.3, written unchanged:
  - `id` is `what`; `version` is a sequence this system chooses, never the graph hash;
  - `supersedes` is the previous What-version;
  - the dotted member `dk.decision-driven-design.sdlc` holds `record: "what-version"`, `product` (P), `edition {versionIRI, hash}`, `canon: "rdfc-1.0"`, `graphHash`, and `elements`, an array of `{iri, hash}` sorted by IRI.

  The protocol members are this system's: `system` is the draft log's identifier, `by` the author who exported, and `why` the reason for the export. The identifier is minted once, at `product product new`, and stored in the file binding's `system.json`. It is never derived from a path, so two drafts of one product have different identifiers.
- **Where it is kept, and how often.** The record is a decision record of the draft log, under id `what`, exposed through the file binding like every other. An export writes a new What-version only when the graph hash, or the set of decisions in force, differs from the latest What-version's. Otherwise it re-emits the latest record byte for byte and asks no reason, so two exports of one position carry one record (W7). Writing it moves no element.
- **`basedOn`.** It pins every decision in force at the version: every adoption and every direct author write. A `dpp/1` §7 walk from any export therefore reaches every author decision and agent proposal behind it. At roughly 150 bytes per reference, this stays well under `dpp/1` §3.1's 1 MiB recommendation for several thousand decisions. A What past that size is a question for a later draft, not a reason to change the shape now.
- **This tool's dotted member** (`dpp/1` §3.7), `dk.decision-driven-design.product-cli`. It holds:
  - the format IRI of the canonical export;
  - the simulation status (W6);
  - the logic artefacts, as `{digest, mediaType}`, sorted by digest.

  Its values are strings, objects and arrays only, as the hash law requires.
- **`extensions` (unhashed).** These hold the draft position, its Varve header hash and the session identifier. `dpp/1` defines no positions, sessions or clocks other than `at` (§1.3), so these are this tool's, and change nothing about the decision.

### Decision records and the profile

The draft log exposes its decision records through the `dpp/1` file binding (§6.6), at `.product/products/<name>/decisions/`, so a reader with the repository can walk them without the tool. The record shapes are `dpp/1`'s.

This tool publishes a profile (`dpp/1` §9.4), and names it in its descriptor. It states:

- what `proposed`, `accepted` and `withdrawn` mean (chapter 3, "Proposals and decisions");
- that it claims the authority profile for itself in a first stage, that force in this system is local to it, and that a `basedOn` edge from another system into it carries provenance and never force;
- the dotted members and `extensions` it writes;
- the key bindings: the second signature, by the new key, on `add` and `rotate`, and `--since` on `rotate` (chapter 3, "Keys"), with the key form the signer uses;
- the positioned log's header, and that its `refused` is empty in the first stage (chapter 3, "The draft log");
- the vetting decision and its `verdict` (chapter 3, "Vetting");
- the identity schemes in `by`, which are the authority profile's (`authority.md` §5): the author is a holder; the agent's identity is self-declared by the MCP client and unauthenticated (`dpp/1` §11.4), and every record it writes carries `attributedTo`.

The profile is a format under read-forever like the others. The genesis and every acceptance are signed, as the authority profile requires. A proposal needs no signature (`dpp/1` §11.3). The tool stores no key: it asks the author's signer (W10).

### Exports

Every export is a deterministic function of the canonical graph and its logic artefacts. The canonical graph is the pinned edition plus the RDFC-labelled, sorted triple set. Exporters receive only these. They read neither the draft log nor node-record internals.

**Canonical and derived.** The canonical writer is the first exporter; its format IRI is the one Writ lands. Every other export is derived:

- deterministic from the same canonical graph and artefacts;
- not landable;
- its `dpp/1` record names the canonical content hash it was derived from (`prov:wasDerivedFrom`).

**Stability.** A derived format is under read-forever only when it has a specification page and a conformance suite. At first release: sorted Turtle, with a fixed prefix set and subjects and predicates sorted, for human review and diffs.

**Scope.** An exporter describes the What. Output that is executable, or that is parameterised by a realisation target, is code generation and is out of scope.

### Scenarios and the wire protocol

**Scenarios.** A scenario is an `sdlc:Scenario` element within its Decider or Projector (`what.md` §3.3). It has three parts:

- `given`: prior events;
- `when`: a command with its subject (`sdlc:asSubject`), or an event for a Projector;
- `then`: expected events with their payloads, or a rejection naming its invariant; or expected read-model state.

The scenario format this tool owns is the authoring and reporting form of those elements. The graph form is the vocabulary's.

**The wire protocol (`what.md` §6).** The JSON request and response shapes a runner reads on stdin and answers on stdout, over the wire scalar alphabet (boolean, 64-bit integer, string). Its four schemas are decision-driven-design's (`what/conformance/`), under `https://decision-driven-design.dk/ns/sdlc/conformance/1/`, and this tool implements them. Every name on the wire is a wire name, never a key or a label. Running the protocol against code under Writ is Writ's reporter.

### Decider and Projector logic

**The logic is an authored artefact held by digest** (`what.md` §2.3). It is not RDF and not part of the graph's triples; the graph carries its digest and media type.

The signature is in the graph and is derived:
- `sdlc:decidesFor`, `sdlc:handles`, `sdlc:reads` and `sdlc:rejects` for a Decider;
- `sdlc:projectsFor`, `sdlc:folds` and `sdlc:keyedBy` for a Projector.

W2, W3 and W4 read only these edges. The logic file must agree with them, and the simulator refuses logic that does not.

**The logic media type** is this tool's format, specified with its suite before the Decider slice. It is a closed expression grammar over:
- the Decider's state;
- the command's payload;
- the command's subject and its claims;
- for a Projector, the view state and the event.

It covers decide rules (rejections by invariant wire name, with their conditions, and emissions, which may be alternatives selected by conditions) and evolve and fold assignments. Every value is a wire scalar; set-valued claims are the one list position (`what.md` §3.3). A named-algorithm primitive is the only escape for what rules cannot express (§3.5). Logic the simulator cannot evaluate is not a Decider; it is prose.

**It is the examples' YAML, unchanged.** decision-driven-design's example logic (`what/examples/logic/*.yaml`) is the format's first version, byte for byte, and its media type string stays `application/yaml`. The pinned example graph carries those files' digests and that string inside what is hashed, so a successor format would move the edition's published vectors.

- **A strict subset of YAML:** block mappings and block sequences; flow mappings, and flow sequences of scalars; plain scalars that are an integer, `true`, `false`, a name or a dotted path of names; double-quoted strings; and comments. These are what the examples are written in. Anything else is refused.
- **Read by a parser written here.** The subset is small and closed, so no package is taken for it.
- **Alternative emissions.** A command's `emit` is one list of events, or alternatives: after its rejections, they are tried in order, each with a condition but the last, and the first whose condition holds is emitted. So a decide is total, and an alternative is an emission, never a rejection. Every event in every alternative is one the command declares it emits.
- **The expression grammar:** paths under `state`, `command`, `subject` and `event`; integer, string and boolean literals; `+` and `-`; the comparisons `==`, `!=`, `<`, `<=`, `>` and `>=`; `and`, `or` and `not`; and membership, for the set-valued claim. It grows only when the wire scalar alphabet does.

## 5. The guarantees

Each is a property test over generated What graphs and scenarios, and the suite is public. Every test observes bytes, in the draft log or in an export, never the return value of the verb that produced them.

W1 and W5 are the edition's violations. W3 and W4 are its warnings. The checks themselves are the edition's shapes, not code in this tool.

- **W1. Shape before storage.** No change set enters the draft log if it carries a violation. A failed write leaves the log unchanged: it gets no position, and it is not a refused attempt of the authority profile (chapter 3, "The draft log").
- **W2. Derived, not declared.** A Decider's signature (the commands it handles, the events it may emit, the state it evolves) and a Projector's (the events it folds, the fields it may produce) are computed from the graph. An authored signature, or logic, that disagrees is refused.
- **W3. Coverage.** Each gap below is a finding, never a silent pass:
  - every command targeting an aggregate is handled by its Decider;
  - every event a Projector's View projects is folded by it;
  - every (command, subject kind) pair, from a step's `sdlc:offeredTo` or a trigger's `sdlc:subject`, has a scenario showing acceptance or a reachable rejection;
  - every View a step surfaces has a scope rule for every subject kind the step is offered to, or is public;
  - every automated or external trigger acts as a subject kind (`sdlc:subject`). A user trigger's subject comes from the step's `sdlc:offeredTo` (`what.md` §3.7).
- **W4. Justification.** Orphans are findings:
  - every aggregate field is read by some Decider;
  - every projected field is consumed by some step;
  - every claim is read by some Decider or compared by a scope key;
  - every Decider has a reachable rejection.
- **W5. Type boundary.** Each of these is refused at write, not reported later:
  - a UI step references only AIOs, never concrete controls;
  - a trigger's `sdlc:subject`, when present, names a subject kind whose nature matches the trigger's `source`. An absent subject is accepted, and reported under W3 when the trigger is automated or external. A What without subjects therefore exports byte-identically;
  - a journey crosses systems only through a Translation.
- **W6. Simulation before realisation.** Every Decider and Projector with scenarios is simulated sound and complete before an export is marked ready. A What with a failing scenario exports, but says so in its What-version record.
- **W7. Canonical export.** Two exports of the same draft position are byte-identical, on every platform, graph and logic artefacts alike. Canonicalisation happens once, before any exporter runs. Every derived export is a deterministic function of the canonical graph and artefacts, and its record names that graph's canonical hash.
- **W8. Round-trip.** Importing a canonical export (`product product new --from`) yields a draft whose export is byte-identical to the input, graph and artefacts.
- **W9. Phase order.** An agent session cannot author a node before the nodes it derives from exist. The gate is the session transport, not advice in a prompt.
- **W10. Force stays in the draft, and nothing is landed.** Every acceptance in the draft log is made under a grant that chains to the draft's genesis, and is signed through the author's signer (chapter 3, "Authority in the draft log"). The tool stores no key material, holds no grant in Writ, knows no Writ position, and writes to no log but its own draft log. Nothing it records is in force outside that log. Exporters produce documents only.
- **W11. Decision-provenance conformant.** The draft log is a conformant system under `dpp/1` §8, at specification 1.0, checked by the `dpp/1` conformance suite (Appendix C):
  - every record it exposes is conformant (§3.6), has a non-empty `why`, and has `system` equal to the draft log's identifier;
  - no hashed content changes under a published triple, and no version is reused (§3.8);
  - records it no longer holds answer "not held" (§6.8).

  The export's What-version record rests on every decision in force ("The What-version record"). A Writ decision that lands the export, by naming it in its `basedOn`, therefore reaches each author decision and each agent proposal by the walk of `dpp/1` §7 alone.
- **W12. Nothing an agent wrote is in the What unless a person adopted it.** Every change at the head of the draft log is attached to a decision record whose `by` is the author: either an adoption of a proposal, or the author's own write. A proposal never reaches the head on its own, and the agent surface has no verb that adopts.

## 6. The contracts between parts

Five interfaces, each small, each expressed over the vocabulary. Exporting is not a contract: exporters are functions of the canonical-export format and add no seam over the vocabulary.

| Contract | In | Out | First implementation |
|---|---|---|---|
| **Draft store** | commits of What nodes and logic artefacts | positions, as-of reads, diffs | Varve, embedded, file backend in Git |
| **Shape engine** | a graph, and the embedded shapes and ontology of an edition | violations and warnings by node and shape | Varve's `Varve.Shacl` with `Varve.Shacl.Sparql`, under the edition's validation regime (chapter 4, "Shapes") |
| **Simulator** | a Decider or Projector, its logic artefact, scenarios | outcomes per scenario, derived signature, coverage and justification findings | an evaluator for the logic media type over the wire scalar alphabet |
| **Runner protocol** | scenarios | requests on stdin; outcomes judged by exact ordered-emit and full-state equality from stdout | `what.md` §6's JSON shapes; a C# reference runner |
| **Authoring session** | a product, a phase, an actor (agent or author) | the verbs permitted in that phase to that actor: proposals for an agent, adoption and direct writes for the author | MCP over stdio and HTTP; the workbench and the CLI for the author |

The workbench is not a contract: it reads the draft store and the shape engine, and writes only through the authoring session.

Nothing in the tool references Writ. Writ references the vocabulary by IRI and edition, never this tool's code.

## 7. Implementation

This chapter may change without chapters 1 to 6 changing.

| Part | Built from | Why |
|---|---|---|
| Draft store | Varve, embedded | positions and diffs over the draft for free; one RDF stack in the ecosystem |
| Shapes and rules | the edition's files, embedded and hash-checked at build (chapter 4, "Shapes"), evaluated by Varve's SHACL and SHACL-SPARQL | the same bytes Writ evaluates, so the author's check and the gate cannot disagree |
| Canonical form | Varve's `RdfCanonicaliser` (RDFC-1.0) | checked on 2026-11-02 to reproduce decision-driven-design's published graph hashes, and the lift input's hash, byte for byte |
| Element hashes | this tool, over Varve's canonicaliser | the description rule is `sdlc:`'s, not Varve's |
| Node kinds | one C# record per kind, with a source generator emitting the RDF writer, the parser, the kind registry and the shape binding (a product-cli ADR) | the Rust version kept five hand-maintained parallel enumerations and failed silently when one was missed |
| Exporters | one interface over the canonical graph and artefacts, registered at compile time | Native AOT forbids runtime plugins; canonicalisation in one place |
| Decision records | `dpp/1` records over the file binding, hashed by the `dpp/1` hash law (§5) | the draft log is walkable by any `dpp/1` reader, with no tool |
| Workbench | a Blazor WebAssembly client, embedded in the binary and served by it; the graph's layout is computed in the host | all C#, no Node; Blazor Server is not Native AOT compatible, static files and minimal APIs are; a layout computed in the host is bytes a test can observe |
| Logic reader | a parser written here for the logic media type's YAML subset (chapter 4) | a small closed grammar needs no package, and a general YAML reader would accept what the format refuses |
| Signing | the author's own signer, asked by the tool; no key material stored | the draft log's acceptances are signed (chapter 3), and a key at rest in the tool would be a second place to lose one |
| Hosts | one Native AOT binary: CLI, MCP and the workbench | one process; no shared or hosted server, only local hosts; the draft log is per author |

**Constraints.** 100% managed .NET, Native AOT and trimming compatible, Varve's constraints 1 to 5, every third-party package needs an ADR. Fixed layers, dependencies downward, public API baselines, every rule an analyzer that fails the build.

**Where it lives.** An earlier decision put the rewrite in a new repository; this one replaced it.
- **The definition** lives in decision-driven-design, at `applications/sdlc/product-cli/product-definition.md`. A change to it is a pull request there, ratified by merge. Outside-in therefore crosses two repositories: a definition change merges here before any product-cli change that relies on it, and the product-cli change cites the commit.
- **The tool**, its ADRs, its tests and its release descriptors live in `mindovermachine-dev/product-cli`, which `Hafeok/product-cli` redirects to. There is no new repository.
- **The Rust workspace is frozen by tag.** The tag is `rust-final`, at `70395df`.
  - The first rewrite pull request removes the Rust tree from `main`, `.decisions/` included. From then on, `main` holds the rewrite alone: one toolchain, one CI and one `AGENTS.md`.
  - Everything the rewrite reads from the Rust tool is read at the tag, and nothing at the tag changes. That covers the lift input, the framework CLI scenarios, the behaviour the old crates are read for, and the `.decisions/` ledger that `writ import` reads once.
  - The Rust binary keeps working from its published releases.
- **The Rust tool's open issues** are closed as not carried, or re-filed against the rewrite, when the Rust tree leaves `main`.
- **Retirement** means that the acceptance below holds, the lift tool is deleted, and no further Rust release is made. The tag stays.

**Acceptance.** The Rust tool's export of its self-hosted What is in `pf:` and cannot be byte-identical to an `sdlc:` export. Acceptance therefore goes through a one-time lift.

**The lift.**
1. **The frozen input.** It is pinned by RDFC-1.0 graph hash, not by bytes, because the Rust tool's Turtle is not byte-stable across builds: its re-export at `70395df` differs in bytes from the committed `.product/products/product-cli/product-cli.ttl` and is isomorphic to it.
   - Repository and commit: `mindovermachine-dev/product-cli` at `70395df`, tagged `rust-final` ("Where it lives").
   - Command: `product domain export --product product-cli`. The Rust tool has no `--canonical`.
   - Size: 1,412 triples and 289 subjects, of which 32 are blank nodes.
   - Graph hash: `sha256:ad855b900abd76bdc8a26d91ce995e267856dad8c47d15e1ee509f41c5d07e06`. pyoxigraph and Varve agree on it.
2. **The lift map,** frozen, versioned and committed, never regenerated:
   - **Terms.** Every `pf:` class and predicate in the input is either mapped to an `sdlc:` term or dropped by name with a reason.
     - The How kinds are dropped: `ReificationRule`, `Cio`, design-system style and tokens, and `versionedAs`.
     - *Amended 2026-11-12 (product-cli#169, Q4, ruled in decision-driven-design#76):* `targetsPlatform` is not How, and it is mapped. Platform is a context dimension that the What declares (`what.md` §3.2.2, §4.1), and `sdlc:targetsContext` is `targets_platform` generalised to every dimension. Each `pf:targetsPlatform` literal becomes `sdlc:targetsContext` to an `sdlc:ContextOfUse` element. That element has `sdlc:dimension` `"platform"` and the literal as its `rdfs:label`, and it is `sdlc:within` the system. There is one per (system, value), it is a derived fact (below), and its ULID is stored in the map. The frozen input has one: Product View targets `"web"`.
     - The ownership edges become `sdlc:within`, the What's single containment edge: `inContext`, `ownsDomain`, `ownsSystem`, `systemOf`, `journeyOf` and `boundedBy`.
   - **IRI subjects.** *Amended 2026-11-12 (product-cli#169, Q2 and Q3):* not every IRI subject is an element.
     - Subjects that are vocabulary under `what.md` §3.2.2 and §3.2.3 map to that vocabulary and are not minted. Each `pf:Aio` maps to a base-set individual, as a reviewed row of the map. Each `pf:WcagCriterion` maps to its W3C IRI.
     - `pf:Cio`, `pf:ReificationRule` and `pf:DesignSystem` subjects are dropped as How or catalogue.
     - Every other IRI subject gets one minted `P/what/<ULID>`, with the old name as `rdfs:label`.
     - The product IRI P is `https://decision-driven-design.dk/products/product-cli`.
   - **Blank nodes.** All 32 become elements, by the same rule that makes interactions and fields elements (chapter 3), each keyed by (owning subject IRI, predicate, its own description, sorted). The key is unique over the frozen input.
     - The 15 `pf:hasAttribute` nodes become `sdlc:Field` elements: `attrName` becomes `rdfs:label`, and `attrType` becomes `sdlc:fieldType`.
     - The 7 `pf:offers` and 10 `pf:surfaces` nodes become `sdlc:Interaction` elements within their UI step.
   - **Stored, not minted.** The ULIDs and the adopted wire names are stored in the map, each wire name with the reference to the review that adopted it. Lifting again therefore reproduces the golden bytes.
   - **Wire names are authored, not carried.** The input has none. The lift ADR states the rule that proposes one for every kind that requires one (`what.md` §6), and review adopts each.
   - **Derived facts.** *Amended 2026-11-12 (product-cli#169, Q1):* where the input determines a fact the edition requires, the lift ADR states it as a rule, and the lift applies it. One example is an element's `sdlc:within` that follows from its flow or owner.
   - **Authored rows.** Where the input does not determine such a fact, the map has an `authored` section. Each row is a triple with a reason, adopted in review with a reference to that review, exactly like wire names. Examples:
     - the domain or domains;
     - where the two triggers that appear in two systems' flows sit;
     - the missing labels;
     - flow entry pages;
     - the events behind each `pf:projects` edge;
     - quality-demand statements.
   - Lifting again with the same map still reproduces the golden bytes. The golden fixture's "carries no violation under its edition" (point 3) stands unchanged.
3. **Two fixtures.**
   - **The golden fixture.** The lift produces the new tool's canonical export of the self-hosted What. It imports through W1 and carries no violation under its edition. It is reviewed and committed. Lifting again with the same map is checked to reproduce the golden bytes, once, and the result is recorded. The self-hosted What holds no Decider, Projector, scenario, subject kind or scope rule, so this fixture fixes structure and surface only.
   - **The behaviour fixture.** decision-driven-design's `what/examples/acme-shop-5.ttl` and its logic artefacts, at `v0.6.0`, imported through W1. It carries no findings under the edition. Its published element and graph hashes (`vectors-5.json`) are part of the test. It was `acme-shop-4.ttl` and `vectors-4.json` until 2026-11-06. That graph is pinned by `CUR@1` and `what@4`, and lacks the (Place order, Customer) scenario and the descriptions edition 1 asks of every domain, bounded context and subject kind; `acme-shop-5.ttl` is it plus both.
4. **Acceptance.**
   - Both fixtures round-trip byte-identically (W7, W8).
   - The conformance suite passes: the framework CLI scenarios, and the seed round-trip property.
   - The lift is a repository tool, not a product verb. It is deleted when the Rust binary is retired.

**Order of work:**

0. Slice 0, the repository skeleton:
   - the eight layer projects, each with its public API baseline and a test that the layering analyzer refuses an upward reference;
   - the Native AOT publish of the host on every supported runtime in CI, with a smoke test of the published binary;
   - the package register: Varve, the analyzers, and the test-only packages.

   It needs no `sdlc:` edition, so it does not wait for step 1's upstream.
1. Pin the `sdlc:` edition and its shapes; the lift ADR and the lift map. Edition 1 shipped in decision-driven-design `v0.6.0`.
2. The canonical graph, element hashes and the exporters (canonical N-Quads with artefacts, sorted Turtle), with their conformance suites; the What-version record; the logic media type's specification page and suite.
3. The lift and both fixtures.
4. Nodes and `validate`, each write a `dpp/1` record (W11); the genesis, the header and the keys.
5. The authoring loop: proposals and adoption, vetting, MCP with the structure phase, and the workbench. From here the main use is dogfooded.
6. Deciders, Projectors and the simulator, with the behaviour phase.
7. Scenarios and the runner protocol.
8. Open questions, and the surface phase.
9. Retire the Rust binary.

## 8. Boundaries and decisions taken

- **Scope.** The What alone: `what.md` (Product Framework §3) and its §6 wire protocol (the old §6.3.1).
  - **Not in it:**
    - the How: contracts, layout model, reification, design-system and content-store catalogues;
    - work units or seams;
    - features, releases, delivery targets or `done`.

    Those are decisions and valuations held in Writ over this tool's export.
  - **Declared targets are in it.** A system's design system and content store, declared as `sdlc:DeclaredTarget` at an edition (`what.md` §4.1), are What. Their catalogues are packages; the bindings are Writ's.
  - The framework document stays whole as an open standard; this tool implements one part of it and says which.
- **Licence.** Apache-2.0, from the commit after `rust-final` that replaced the licence (`59553ee`, merged at `53bd547`). MIT governs everything at `rust-final` and before it, and the Rust tool's releases.
- **What carries over from the Rust workspace.**
  - **Carried:**
    - the name and the verb names;
    - `what.md` and its §6;
    - the wire-protocol JSON schemas, as moved into decision-driven-design;
    - the self-hosted What, through the lift (chapter 7), as the first fixture;
    - the framework CLI scenarios and the seed round-trip property, as the conformance suite.
  - `schema/ontology/product-framework.ttl` and `schema/shapes/` are input to `sdlc:` in decision-driven-design and are not carried into this repository.
  - **Not carried:** `ddd`, `spec`, `eval`, `ledger`, codegen, the build seam, `how`, `feature`, `build`, `seam`, `preview`, `target`, `deployable-unit`, `design-system`, `scope`, and the React explorer.
- **Authority in the draft, none outside it.** The draft log carries grants as the other systems do: a genesis held by the author, and adoption as acceptance under it (chapter 3, "Authority in the draft log"). `dpp/1` leaves authority to profiles (§1.3, §9.4), and this tool's profile claims the authority profile for its own log, in a first stage. It offers no acceptance in any other system, holds no grant in Writ and knows no Writ position. The ledger that lived in the Rust repository is Writ's authority graph now; `writ import` reads the old `.decisions/` once.
- **Two systems, one protocol.** The draft log and Writ's log are two `dpp/1` systems. The draft log holds the author's decisions over the What; Writ's log holds what is in force. They share no position, grant or key; they are joined only by `basedOn` references with pins, which carry provenance and never force. The tool never learns about Writ positions or grants; the moment it does, the boundary has leaked.
- **Decision-driven, like Writ.** The tool stores no key. The project signs with its own.
  - Writ has no implementation yet: its embedded log arrives with Writ #7, and `land` with #8.
  - **Until #7,** this repository's ADRs are files under `docs/decisions/`, under Writ's interim rule for ADRs: ADR-level discipline is kept by review, and `main` is fast-forwarded only at an approved, checked head.
  - **From #7,** `writ import` reads them once, with a baseline, and the repository is governed by its embedded `writ`.
  - **From #8,** code lands through `writ land`.

  This is the path Writ takes for its own ADRs.
- **Subjects are What (`what.md` §3.7, adopted from the Product Framework's unmerged v1.11.0; the term is `SubjectKind`, since "actor" is canon's and "principal" is authority's).**
  - Subject kinds have a nature (human, process, external) and claims.
  - A trigger's `sdlc:subject` sits beside its unchanged `source`, nature matching source, so a What without subjects exports byte-identically.
  - The subject is a fourth argument of `decide`, beside `when` on the wire, never a payload field.
  - Steps offer commands to subject kinds (`sdlc:offeredTo`).
  - A View scope is one rule per subject kind; an absent rule means the kind sees nothing.
  - `sdlc:keyedBy` on the Projector makes scoping a keyed fold at the seam, not a filter over a shared one.
  - Authentication, and with it provider coverage, belongs to the How.
  - Authority within the product stays separate from authority over the specification, which is why Writ's grants are not `sdlc:`.
  - The checks this tool needs for subjects, the subject half of W3 and claim justification, are in edition 1 as warning shapes (`what.md` §3.7), and are built here only by importing that edition.
- **Not in scope.** Code generation of any kind, including verification shells; delivery practice; any model inside a check. The proposer that turns an interview into nodes is an agent driving the verbs, outside the tool, and its output is judged by the same shapes as a human's.

## Cross-repository dependencies

As of 2026-12-11.

| Needed for | Needs | Where | State |
|---|---|---|---|
| The validation regime (ch. 4, "Shapes") | the validation regime, and violations separated from warnings | decision-driven-design #49 | **met**: ruled for edition 1, landed by mindovermachine-dev/decision-driven-design#59 |
| The validation regime; W3, W4 | the five §3.4 and §3.7 shapes not yet in `shapes.ttl` | decision-driven-design #50 | **met**: in edition 1 |
| The vocabulary; how the edition is carried | `sdlc:` edition 1 tagged; until then its file hash moves | decision-driven-design | **met**: `v0.6.0`, tag object `bb47a720832c77f6a53c82b90388cd4a2c5c23bf` on `1ab1de005eb60ce2ea019e9942cd52b790aab0e7`, edition hash `sha256:a2006d9da588586bbf7ac19b3eec4861ff5a1aec0006a61784e9e0d842672f29` |
| The canonical export; the What-version record | Writ lands the canonical document (`what.md` §2.3) as the What document, and holds the guest graph under `sdlc:` instead of `pf:` | Writ #22 | open |
| Decision-driven, like Writ (ch. 8) | the embedded log (#7) and `land` (#8) | Writ | open |
| Element hashes | product-cli's element-hash vectors, offered as a cross-check beside Varve's | decision-driven-design (a further cross-check beside the canonical form's second implementation, not a substitute for it) | to deliver at step 2 |
| The canonical export | RDFC-1.0 in Varve | Varve | **met**: `RdfCanonicaliser` reproduces decision-driven-design's graph hashes |
| The validation regime | SHACL Core with SHACL-SPARQL, AOT-compatible | Varve | **met**: `Varve.Shacl` and `Varve.Shacl.Sparql` agree with pyshacl on both examples |
| The vocabulary | the What's identity form on `main`, and the What half of `sdlc:` published | decision-driven-design | **met** |
| The What-version record | the What-version record's dotted member | decision-driven-design | **met**: fixed by the identity form (`what.md` §2.3) |
| Decider and Projector logic | an RDF form of the logic | decision-driven-design | **withdrawn**: the logic is held by digest, not as RDF |
| Where it lives (ch. 7) | the tag `rust-final` at `70395df` | product-cli | **met**: tag object `d0cf1f1ec40eb55c271b8d4dadfefcd260c03312` |
| Where it lives (ch. 7) | the Rust tree removed from `main` | product-cli | **met**: mindovermachine-dev/product-cli#166, merged at `53bd54758ba71f7a810f91ddf3a6c83d5e653145` |
| The lift (ch. 7) | the lift's rules amended for product-cli step 1: derived facts and authored rows, vocabulary subjects, the product IRI, `targetsPlatform` | decision-driven-design #76 | **met**: landed by mindovermachine-dev/decision-driven-design#107 |
| Order of work, step 0 | slice 0, the repository skeleton | product-cli | **met**: `4ce90e9` |
| The canonical export | the canonical document's format IRI, assigned here and not by the tool (added 2026-12-08) | decision-driven-design | **met**: `what.md` §2.3, with its layout (2026-12-11) |
| Vetting (ch. 3) | vocabulary and a shape for admissions and ground-sourced contexts (added 2026-12-11) | decision-driven-design, an `sdlc:` edition | open |
| Authority in the draft log, beyond the first stage | roles and scopes over decision kinds worked into `authority.md` §3.1 and §3.2 (added 2026-12-08) | decision-driven-design | open |
| Operands (ch. 3) | a reference page per verb, generated from the kind registry and the edition's shapes (added 2026-12-10, `DDD-dec-140` R-7) | product-cli | open |
| — | `applications/sdlc/README.md` points to the Rust product-cli as the reference implementation | decision-driven-design | amended with this definition's arrival; the Rust tool is the reference until retirement |

## Not settled yet

- **The second stage of the tool's authority** (chapter 3, "Authority in the draft log"). Roles,
  scopes over decision kinds, and grants to anyone but the author are not here. The authority
  profile's own text on scopes has not yet been reworked to them. Deciding them adds verbs to
  chapter 3 and ends "one author per draft log".
- **The key bindings against the authority profile** (chapter 3, "Keys") *(open)*. The tool's
  profile adds the new key's signature to `add` and `rotate`, and `--since` to `rotate`.
  `authority.md` §5.3 has neither. Whether §5.3 takes them is not decided; until it does they
  are the tool's profile only.
- **Admissions** (chapter 3, "Vetting") *(open)*. Admitting vetted ground into a system, and the
  check that an element reaches no ground-sourced context without an admission, need vocabulary
  that edition 1 does not have. That is an edition proposal in decision-driven-design.
- **One product, two foundings** (chapter 3, chapter 8) *(open)*. The draft log founds a genesis
  naming P, and Writ's log founds one naming the same P. Force is local to each, so neither
  reaches the other. Whether the authority profile means two logs to found one product is not
  ruled.
- **A What-version as a position** (chapter 4, "The What-version record") *(open)*. Whether
  writing the record is a new position of the draft log or a record beside the position it
  versions is left to the implementation, as long as one content gives one record. That W7's
  byte-identity covers the record is the reading `DDD-dec-140` R-5 rests on.
- **An imported product's P** (chapter 3, "Acts the guarantees imply") *(open)*. An import keeps
  the export's P in a new draft log, so two draft logs found geneses naming one P. It is the case
  of "One product, two foundings" above.
- **A phase change as a record** (chapter 3, "Acts the guarantees imply") *(open)*. Advancing
  writes no `dpp/1` record. Whether it should is not decided.

The cross-repository dependencies still open (Writ #22, Writ #7 and #8, the element-hash
vectors due at step 2, admissions and the authority profile's rework) are listed with their
state in the table above.

## Where this comes from

**Drafts.** Draft 1, 2026-10-21; Draft 2, 2026-10-30; Draft 3, 2026-10-30; Draft 4, 2026-11-03;
Draft 5, 2026-12-08; Draft 6, 2026-12-10; Draft 7, 2026-12-11.
Draft 2 added the rulings D1.2 to D1.9. Draft 3 added D1.10 to D1.15, ruled with product-cli's
ADR-0010, ADR-0011 and ADR-0012; they rest on `dpp/1` (specification 1.0, draft of 2026-10-27,
decision-driven-design `spec/decision-provenance/dpp-1.md`). Draft 4 added D1.16 to D1.25, ruled
on 2026-11-03. D1.16 to D1.23 come from the gate checks of 2026-11-02 (A1 to A8), run against
decision-driven-design `c7424ad`, Varve `c0a776b`, Writ `6737ac9` and the Rust tool `70395df`.
D1.24 supersedes D1.23, and D1.25 adds step 0 to the order of work. A superseded ruling keeps its
number, and the text states the ruling in force. Draft 5, 2026-12-08, added no `D1` ruling: it
works in the eight rulings of `DDD-dec-125` (R-1 to R-8), and with R-1 the first stage of
`DDD-dec-117`. Draft 6, 2026-12-10, works in the ten rulings of `DDD-dec-140` (R-1 to R-10),
the answers to #77's questions from modelling the verbs as acts. Its R-1 moves the draft log's
founding from `init` to `product new`, replacing two clauses of `DDD-dec-125` (R-1, R-4), and R-5
removes the `--canonical` flag. Draft 7, 2026-12-11, works in the sixteen rulings of
`DDD-dec-145` (Q1 to Q11, Q26 to Q30): the canonical document's format IRI, the verbs for keys,
the draft log's header and vetting.

| Chapter, section | Rests on |
|---|---|
| Opening, where the definition lives | D1.24 (2026-11-03) |
| 1. The promise: authored in conversation | D1.10 (2026-10-30) |
| 1. The promise: force in the draft alone | `DDD-dec-117` (2026-11-08), superseding D1.11 (2026-10-30); its first stage, `DDD-dec-125` R-1 (2026-12-08) |
| 3. Commands: `domain validate` | D1.19 (2026-11-03) |
| 3. Commands: `proposal` | D1.12 (2026-10-30); `adopt` by number or `--all`, and `review`, D1.15 (2026-10-30) |
| 3. Commands: `view` | D1.13 (2026-10-30) |
| 3. Node kinds: `subject-kind` replaces `actor-kind` | D1.8 (2026-10-30) |
| 3. Node kinds: elements | `DDD-dec-64` P-3 |
| 3. Node kinds: the six added kinds, and what has no kind | `DDD-dec-125` R-2 and R-8 (2026-12-08) |
| 3. Authority in the draft log | `DDD-dec-117`; `DDD-dec-125` R-1; the founding per product, by `product new`, `DDD-dec-140` R-1 |
| 3. Commands: `--product`; `init` and `product new`; operands of `domain`, `scenario`, `question`, `proposal`; `format list`; `undo`; `session advance` | `DDD-dec-140` R-1, R-5 to R-8 |
| 3. Each write as an act; Operands; Acts the guarantees imply | `DDD-dec-140` R-2 to R-4 and R-7 to R-10 |
| 3. The draft log: undo is a write | `DDD-dec-140` R-8 |
| 3. The draft log: the header, refused writes; Each write as an act: the attempt not recorded | `DDD-dec-145` Q10, Q11 |
| 3. Keys | `DDD-dec-145` Q5 to Q9 |
| 3. Vetting | `DDD-dec-116` F-3, F-4, F-6; `DDD-dec-145` Q26 to Q30 |
| 3. Each write as an act: key acts and vetting are the author's alone | `DDD-dec-145` Q5, Q27 |
| 3. The workbench: the layout is the host's; its reads are not a format | `DDD-dec-125` R-6 |
| 3. Exporting through one seam | D1.2 (2026-10-27) |
| 3. Proposals and decisions | D1.12 (2026-10-30) |
| 3. The workbench | D1.13 (2026-10-30) |
| 3. Adopting on the fly; MCP's "by elicitation" | D1.15 (2026-10-30) |
| 4. The vocabulary | D1.1 (2026-10-28); the identity form, `DDD-dec-63` |
| 4. Terms | D1.18 (2026-11-03) |
| 4. Shapes | D1.9 (2026-10-30), amended by D1.20 |
| 4. How the edition is carried | D1.20 (2026-11-03); the edition pin, `DDD-dec-72` |
| 4. The validation regime and the severities; the warning clause for later requirements | D1.19 (2026-11-03); `DDD-dec-113`, E-1 and E-2 |
| 4. The canonical document | D1.3 (2026-10-30), amended by D1.16; the hash law, `DDD-dec-73` |
| 4. The canonical document's format IRI; the draft log's `system`; the dotted member's name; identities in `by` | `DDD-dec-125` R-4; `system` minted at `product new`, `DDD-dec-140` R-1; the IRI assigned, `DDD-dec-145` Q1 to Q4 |
| 4. What the export contains | D1.16 (2026-11-03), superseding the logic clause of D1.3 and the whole of D1.7; `DDD-dec-63` §6 |
| 4. Determinism | D1.5 (2026-10-30) |
| 4. Element hashes | `DDD-dec-63` §4; the second implementation, successor item M-12 of `DDD-dec-73`, kept by `DDD-dec-113` E-3 |
| 4. The What-version record | D1.17 (2026-11-03), superseding D1.14 (2026-10-30); `DDD-dec-63` §6; where it is kept and once per content, `DDD-dec-140` R-5 |
| 4. Decision records and the profile | D1.12 (2026-10-30); what is signed, `DDD-dec-125` R-1 |
| 4. Exports | D1.2 (2026-10-27), amended by D1.16 |
| 4. Decider and Projector logic | D1.16 (2026-11-03), superseding D1.7 (2026-10-30); `DDD-dec-63` §6; the media type, `DDD-dec-125` R-3, amended by `DDD-dec-144` (the subset, alternative emissions) |
| 5. Severities of the guarantees | D1.19 (2026-11-03); `DDD-dec-113` |
| 5. W3, automated and external triggers act as a subject kind | D1.4 (2026-10-30), amended by D1.18 (2026-11-03) |
| 5. W5, a trigger's subject matches its source | D1.4 (2026-10-30), amended by D1.18 |
| 5. W10 | `DDD-dec-117` (2026-11-08), superseding D1.11 (2026-10-30); `DDD-dec-125` R-1 |
| 5. W11, W12 | D1.12 (2026-10-30); W11's What-version clause, D1.17 |
| 5. W1: a refused write is not a refused attempt | `DDD-dec-145` Q10 |
| 6. Shape engine | D1.19 |
| 7. Shapes and rules, embedded and hash-checked | D1.20 |
| 7. Node kinds, by source generator | product-cli ADR-0005 |
| 7. Where it lives | D1.24 (2026-11-03), superseding D1.23 (2026-11-03), which put the rewrite in a new repository |
| 7. Acceptance | D1.4 (2026-10-30), amended by D1.21 |
| 7. The lift | D1.21 (2026-11-03), amended 2026-11-12 by Emil's rulings on product-cli#169 (Q1 to Q4), carried by decision-driven-design #76: derived facts and authored rows; vocabulary subjects not minted, and `targetsPlatform` mapped, on `DDD-dec-57` and `DDD-dec-63`; the product IRI. `sdlc:within` as the single containment edge, `DDD-dec-64` P-2; blank nodes as elements, P-3; wire names, `what.md` §6 with `DDD-dec-64` R-1 and R-2 |
| 7. The behaviour fixture, moved to `acme-shop-5.ttl` | Amended 2026-11-06 by decision-driven-design `DDD-dec-113`, E-5 (the new graph) and E-7 (the descriptions) |
| 7. Order of work, step 0 | D1.25 (2026-11-03); product-cli ADR-0002, ADR-0003, ADR-0004 |
| 7. Order of work, step 1 | Edition 1, `DDD-dec-113` |
| 7. Order of work, step 5 | D1.13 (2026-10-30) |
| 8. Declared targets | `DDD-dec-57` |
| 8. `schema/` not carried | D1.9 (2026-10-30) |
| 7. The workbench's layout, the logic reader, signing | `DDD-dec-125` R-6, R-3 (amended by `DDD-dec-144`) and R-1 |
| 8. Authority in the draft, none outside it | `DDD-dec-117` (2026-11-08), superseding D1.11 (2026-10-30); `DDD-dec-125` R-1 |
| 8. Decision-driven, like Writ | D1.22 (2026-11-03), amending Draft 3's clause "governed by an embedded `writ` from its first commit"; the interim rule is Writ ADR 0008 |
| 8. Subjects are What | adopted from the Product Framework's v1.11.0 by ruling, 2026-10-28 |
| 8. The subject checks, in edition 1 | `DDD-dec-113`, E-4 |
| Cross-repository dependencies | as of 2026-11-06; the validation regime, `DDD-dec-113` E-1 and E-2; the five shapes, E-4; element hashes, `DDD-dec-73` and `DDD-dec-113` E-3; the What-version record's member, `DDD-dec-63` §6; the logic's RDF form withdrawn with D1.7 (D1.16) |

The text Draft 7 replaces is `a1d42fb:applications/sdlc/product-cli/product-definition.md`. Draft 6
replaced `4439825:applications/sdlc/product-cli/product-definition.md`. Draft 5
replaced `84aa466:applications/sdlc/product-cli/product-definition.md`, and one statement there was stale and was corrected: chapter 8 said `what.md` §3.7 "still marks `[OPEN]`"
the subject half of W3 and claim justification. Edition 1 put those checks in `shapes.ttl`, and
`what.md` §3.7 has carried no open mark since.
