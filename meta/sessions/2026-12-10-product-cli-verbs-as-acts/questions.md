# Questions — #77 re-read against Draft 5

#77 was filed against Draft 4 (`84aa466`). Draft 5 (`f3c7488`, with the D1.21 amendment at
`4439825`) has since landed. Each of the issue's questions is listed here with its id in this
session, and whether Draft 5 answers it.

None is answered by Draft 5. Two are sharpened by it (Q-9, Q-10), and one is affected by an open
point Draft 5 added (Q-1, through F-6).

| Id | #77 section | The question | Draft 5 | Proposal |
|---|---|---|---|---|
| Q-1 | Failures of writes | `product init` where `.product/` exists: refuse, or repair | unanswered; see F-1 | P-2 |
| Q-2 | Failures of writes | `product product new` for a product that exists | unanswered | P-2 |
| Q-3 | Failures of writes | `domain show\|rm`, `primitive validate`, `question answer` for an unknown id | unanswered | P-2 |
| Q-4 | Failures of writes | `question answer` for a question already answered | unanswered | P-2 |
| Q-5 | Failures of writes | `decider derive`, `projector derive` with nothing to derive from | unanswered | P-2 |
| Q-6 | Failures of writes | `proposal show\|adopt\|reject` for an unknown number or id; `adopt` with neither numbers nor `--all` | unanswered | P-2 |
| Q-7 | Failures of writes | `diff` for a position the draft does not have | unanswered | P-2 |
| Q-8 | `domain rm` against W1 | removing a node leaves a violation elsewhere: which wins | unanswered | P-3 |
| Q-9 | The reason on a direct write | what a direct write records as its `why`, and how it is given | unanswered, and sharpened: Draft 5 adds a signed acceptance to every direct write (ch. 3, "Authority in the draft log") | P-4 |
| Q-10 | `domain export` writes | export writes a What-version record with a `why`; is it kept in the draft log; is exporting twice at one position one version or two | unanswered, and sharpened: W7 makes two exports of one position byte-identical (F-3) | P-5 |
| Q-11 | `domain export` | is `--canonical` needed beside `--format` | unanswered | P-5 |
| Q-12 | `domain export` | `--list-formats` is a different act behind a flag | unanswered | P-5 |
| Q-13 | `--product` | "every verb takes `--product`" cannot hold for `init`, and is odd for `product new` and `product list`; a default for one product | unanswered | P-6 |
| Q-14 | Operands | `domain show\|list\|rm`, `scenario new\|list\|run`, `question new\|answer`, `proposal show\|reject` | unanswered; see F-2 | P-7 |
| Q-15 | Operands | the fields of `domain new <kind> …` for each kind (now 23 kinds, not 17) | unanswered | P-7 |
| Q-16 | Acts with no verb | import (W8; chapter 7's fixtures) | unanswered | P-8 |
| Q-17 | Acts with no verb | undo | unanswered; see F-4 | P-8 |
| Q-18 | Acts with no verb | advancing a session's phase | unanswered | P-8 |
| Q-19 | Exit codes | none for any verb; is `domain validate` with violations a failed command | unanswered; see F-5 | P-9 |
| Q-20 | The same verb, two acts | an author's `domain new` is a decision at the head; an agent's is a proposal beside it | the definition already separates them (ch. 3, "Proposals and decisions"; ch. 6, "Authoring session"), but names them as one verb | P-10 |

The issue counted 17 node kinds. Draft 5 lists 23: `DDD-dec-125` R-2 added six. Q-15 is asked of
23.
