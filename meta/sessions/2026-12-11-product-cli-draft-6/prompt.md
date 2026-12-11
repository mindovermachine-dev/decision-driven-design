# Prompt — product-cli's definition, Draft 6, 2026-12-11

The session prompt, verbatim. Per `DDD-dec-20`, this file is committed before any other file
changes, so the session's scope is fixed at arrival.

This session did not start from a written prompt. It was opened in the claude.ai project
"Product-Cli" by the project's coordinator, a Claude session, from one message of Emil's. The
coordinator's brief is Claude's words, not Emil's, and is summarised, not reproduced. Emil's own
acts are below, verbatim.

---

**M-1 (2026-12-10, 15:01 Europe/Berlin).** In the project chat:

> Great can you get all the session's started for the total of the product framework and get it all implemented?

**The brief (the coordinator, 2026-12-10, 19:26).** One pull request against
`applications/sdlc/product-cli/product-definition.md` covering successor items S-7, S-3, S-4,
S-11 (#77) and S-13 of `meta/sessions/2026-12-08-product-cli-run-rulings/successor-items.md`; put
a recommendation on each to Emil and get his rulings first; keep #81 separate; land through
`canon` with Emil's `approve`.

Claude read `main` at `4439825` and posted thirty recommendations, Q1 to Q30, as a file in the
project (reproduced in `rulings.md`), with a decision card.

**M-2 (2026-12-11, 09:13 Europe/Berlin).** Emil's answer on the card. The card asked:

> Rule Draft 6's 30 recommendations as written?

Emil chose the option:

> All as recommended

whose stated consequence was "I write Draft 6 from Q1 to Q30 as they stand, run ci.py and open the
PR for your approve through canon."

---

*Added 2026-12-11, after the charter.* Before the pull request was opened, Claude found that
#133, from another session, already answered #77 as `DDD-dec-140` and Draft 6, ruled by Emil on
2026-12-10, and that six of its rulings contradict Q12 to Q25. Claude asked on a second card.

**M-3 (2026-12-11, 09:19 Europe/Berlin).** The card asked:

> Which #77 rulings stand: PR #133's (Dec 10) or this thread's Q12–Q25?

Emil chose the option:

> Keep #133; narrow Draft 6

whose stated consequence was "I rebase onto #133, drop Q12-Q25, renumber to DDD-dec-145, and
file only the format IRI, keys, header and vetting, adapting key loss to #133's `product new
--from`."
