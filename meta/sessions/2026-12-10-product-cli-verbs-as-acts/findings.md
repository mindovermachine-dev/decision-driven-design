# Findings — product-cli's verbs as acts (#77), 2026-12-10

What the session found in Draft 5 while answering #77. Each is a reading of the text at
`4439825`, cited by chapter, and none is a ruling.

## F-1 — the draft log is per product, but `init` founds it

Draft 5 puts the draft log's founding in `product init`, once per repository:

- ch. 3, Commands: `init` "opens the draft log, founds its genesis grant for the author".
- ch. 4, What-version record: the draft log's identifier "is minted once, at `product init`, and
  stored in the file binding's `system.json`".

It puts everything the founding produces under one product:

- ch. 3, Commands: "a repository holds one or more products under `.product/products/<name>/`".
- ch. 4, Decision records: the file binding is at `.product/products/<name>/decisions/`.
- ch. 3, Authority: the genesis "names the product IRI P". A product's P does not exist at
  `init`, which has no product operand.

So either a repository has one draft log for all its products, and the genesis cannot name one P,
or each product has its own, and `init` cannot found it. The text reads as the second, with the
founding in the wrong verb. P-1 proposes moving it to `product product new`.

## F-2 — `<id>` in `domain new <kind> <id>` is not the ruled identity

ch. 3 writes `product domain new <kind> <id> …`. The identity form (ch. 4, "The vocabulary";
`what.md` §2.2 and §2.3) mints a flat element IRI `P/what/<ULID>` when a node is first written,
with names as labels. The author cannot supply the id. The operand is a label, and every later
verb that names an element needs a rule for which strings name one. P-7 proposes it.

## F-3 — W7 already answers half of Q-10

W7: "Two exports of the same draft position are byte-identical". ch. 4: "Every export carries its
manifest as a What-version `dpp/1` record". If a second export at one position minted a new
What-version, its `version`, `supersedes`, `by` and `why` would differ, and so would the export.
Whether the record counts as part of the export's bytes under W7 is not said: W7 names "graph and
logic artefacts". P-5 proposes reading it as included. `UNVERIFIED — Emil review`.

## F-4 — undo is named as a read

ch. 3, "The draft log": "`diff`, undo and 'what changed in this session' are reads over it". Undo
changes the head, so it is a write: a change set, shape-checked under W1, with a decision record
(W11) and, for the author, an acceptance. Finding which earlier position to restore is the read.
P-8 proposes the act.

## F-5 — under W1, `validate` cannot find a violation at the head

W1 refuses every change set that carries a violation, and the edition is embedded and pinned by
hash (ch. 4). So the head of a draft never carries a violation, and `domain validate` without
`--strict` always reports none. The command's only non-empty outcome is `--strict`'s warnings,
unless a draft can reach a violation some other way. Two candidates: an edition change (a new
binary pinning a later edition over an old draft; ch. 4 says a later edition "never changes the
meaning of an earlier one", and a draft's edition is not recorded in it), and an import (P-8),
which W1 also gates. P-9 rests on this. `UNVERIFIED — Emil review`: whether a draft records its
edition, and what happens when the binary's edition is newer.

## F-6 — refused writes and the profile's refused attempts

Draft 5's "Not settled yet" leaves open whether a write refused for a shape is one of the
authority profile's refused attempts (`authority.md` §5.1, "Recorded": "A refused attempt is
recorded in the header of the position it was attempted at"). Every refusal P-2 proposes meets the
same question. P-2 says "the log is unchanged" for the What only, and leaves the header to that
open point.

## F-7 — the issue's source was not read

The map and the note in `Hafeok/Deed` (#26, `maps/product-cli/product-acts.ttl`,
`docs/findings/2026-11-16-product-cli.md`) are outside this session's reach. The questions are
taken from the issue's text alone. Where Deed's map marks a value "Assumed:", the session does not
know what it assumed, and the proposals do not try to agree with it.
