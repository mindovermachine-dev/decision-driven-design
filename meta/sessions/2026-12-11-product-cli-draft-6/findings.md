# Findings — product-cli's definition, Draft 7, 2026-12-11

## F-1 — #133 already answered #77, as DDD-dec-140

After writing Draft 6 from Q1 to Q30 on `4439825`, Claude scanned every remote branch for
decision ids before opening a pull request. `DDD-dec-140` was on #133's branch, opened on
2026-12-10 by another session: it answers #77 as Draft 6, and Emil had accepted it the same day.
Six of its rulings contradicted Q12 to Q25: who founds the draft log (`product new`, not `init`),
generated reasons (none), import (`product new --from`), undo (withdraws a decision), who advances
the phase (the author only), and the exit codes (0 to 3, `validate` with findings exits 1). M-3
kept #133. This session was rebased onto #133's head `a1d42fb` and refiled as `DDD-dec-145`, and
the definition becomes Draft 7.

The session's brief came after #133 was opened (18:29 UTC against the brief's 18:26 UTC), from a
different project. Neither session saw the other. The coordinator's ids (140) were checked
against open pull requests named in the brief, not against every branch.

## F-2 — the rulings in force, read against #133

- Q8 named `init --import`. It reads as #133's `product product new <name> --from <export>`, which
  M-3's consequence named.
- Q10 named "every refusal of Q15". It reads as the refusals of #133's "Each write as an act".
  Q10 then settles the point #133 left open there: a refused write is not recorded in a header.
- #133 says no verb exists for one act and not the other, "except adoption". Q5 and Q27 keep key
  acts and vetting off the agent surface, so the exception now names three. This changes a
  sentence of #133's text, on the ground of rulings in force, not a ruling of #133.

## F-3 — readings accepted with the rulings, still open

Accepting a recommendation accepted its answer, not every reading under it.

- **Q3.** Whether Writ #22 already assumes another layout for the canonical document. Writ was not
  read from this session.
- **Q5, Q6.** The new key's signature on `add` and `rotate`, and `--since` on `rotate`, go beyond
  `authority.md` §5.3's text. Draft 7 states them in the tool's profile and lists the question in
  "Not settled yet"; `authority.md` is unchanged.
- **Q11.** That a header whose `refused` is always empty satisfies the authority profile's §8.2
  properties; and, from the slice plan, that embedded Varve gives a positioned log with a file
  backend. Neither was run.

## F-4 — the same file is open in #131 and #139

#131 (`DDD-dec-139`) and #139 (`DDD-dec-144`) also edit `product-definition.md`. Whichever lands
after another rebases. This branch is stacked on #133 and lands after it.
