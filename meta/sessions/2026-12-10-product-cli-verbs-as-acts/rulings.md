# Rulings — product-cli's verbs as acts (#77), 2026-12-10

Emil's ruling at G1, and what it accepted. The decision is `DDD-dec-140`.

## The ruling

On 2026-12-10 at 18:39 UTC, Emil answered the thread's decision card "Rule on #77's proposals P-1
to P-10 in PR 133?" by choosing its first option:

> Accept all recommendations

The card described that option this way: "I file DDD-dec-140, write Draft 6 of
product-definition.md with P-1 to P-10, and stop at G2 for you to land."

So each of P-1 to P-10 in `proposals.md` is a ruling, R-1 to R-10 in the same order, as written at
the G1 head `96f76da`. The grounds are Claude's and are recorded as given. The points marked
`UNVERIFIED — Emil review` in `proposals.md` were accepted as recommendations. That does not turn
the reasoning behind them into a ruling, so those points stay marked in the decision's notes.

| Ruling | Proposal | In short |
|---|---|---|
| R-1 | P-1 | The draft log is founded per product, by `product product new`. `init` scaffolds `.product/` only |
| R-2 | P-2 | One failure rule: refuse, write nothing, name the operand; whole refusal for several operands. `question answer --revise`; `derive` with nothing to derive is refused |
| R-3 | P-3 | W1 wins over `domain rm`; `rm` takes several elements; no `--cascade` |
| R-4 | P-4 | Every write takes `--why`; asked at a terminal, refused without one otherwise; adoption alone has a default; no generated reason |
| R-5 | P-5 | Export writes a What-version record in the draft log, once per content; `--canonical` removed; `product format list` |
| R-6 | P-6 | `--product` may be omitted with one product; no "current product" file; `init` and `format list` take none |
| R-7 | P-7 | `domain new <kind> <label>`; an element reference is an IRI, a ULID or a unique label; a kind's flags are its shapes' properties; per-verb grammar is product-cli's reference page |
| R-8 | P-8 | Import as `product product new --from`; undo is a write that withdraws a decision; the author advances a phase |
| R-9 | P-9 | Exit codes 0 clean, 1 negative verdict, 2 usage, 3 refused |
| R-10 | P-10 | One verb, two acts: the author's decision and the agent's proposal, chosen by who writes |

## What it changes in earlier rulings

R-1 replaces two clauses of `DDD-dec-125`, and nothing else in it:

- R-1 of `DDD-dec-125`: "`product init` founds the genesis grant for the author". The founding
  moves to `product product new`.
- R-4 of `DDD-dec-125`: "The draft log's `system` is minted once at `init`". It is minted once, at
  `product product new`. "Never derived from a path" stands.

`DDD-dec-125` is not superseded as a whole, so the decision does not carry `supersedes:`. This
follows `DDD-dec-120`'s practice for a clause.

R-5 removes `--canonical` from the export verb. The definition's "Where this comes from" records
it.
