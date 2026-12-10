# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss.

## Operation 1 — the quick start runs the four moves (deliverable 1)

Written before `method/quick-start.md` is changed. Only that file changes in this operation.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The five occurrences of the present page fit the four moves without a new act. Every one of them is inside one scope: the decisions of the person running the requests | |
| P-1.2 | A trace from the as-of read (o4) reaches the edge on at least one reading whose source is Varve's README request, so its pull can be named from the page alone | |
| P-1.3 | The trace from o4 does not reach the delete (o2). That is the causal point the present page makes, and it carries over unchanged | |
| P-1.4 | At least one reading in the slice has a source the page cannot name, and stops at a finding | |
| P-1.5 | The edge pass finds no demand without an act in the slice | |
| P-1.6 | No other file must change for the page to be consistent with the live card. `README.md`'s quick-start paragraph still says "runs step 1", and its own superseding section already covers it | |

## Operation 2 — `applications/` cites moves and fields (deliverable 2)

Written before any file under `applications/` is changed. Read at `bf563f6`.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | The survey's 13 rows for `applications/` still match `main` at `bf563f6`, with line numbers moved by at most a few lines. No new citation of a step has been added under `applications/` since `1ecf914` | |
| P-2.2 | Every citation maps to one move or one field of the act description: step 7 to B-6, step 10 to B-9, step 1 to moves 1 to 3 or field A-4, step 1b's part 5 to move 3, and its part 6 to group A's A-3 or the pull statement | |
| P-2.3 | At least one citation sits in ruled text (`sdlc.md` or `what.md`), and is changed by an appended note, not a rewording | |
| P-2.4 | The PDLC checker passes before and after with the same counts. Its output changes only in the one message | |
| P-2.5 | No triple other than comments, `dct:source` values and the shape message changes. No act, dependency or kind changes | |

## Operation 3 — the two proposals on `GOVERNANCE.md` (deliverable 3)

| # | Prediction | Result |
|---|---|---|
| P-3.1 | Both lines in `GOVERNANCE.md` restate `DDD-dec-81` (item 12 and the maturity row). Changing either needs a decision that supersedes that part of `DDD-dec-81`, not only an edit | |
| P-3.2 | The roadmap board as a real GitHub project is not readable from this session, so what its cards say now cannot be checked | |
| P-3.3 | The maturity trigger's weakest point is that "reported" has no subject once step 1 is gone: no move can be reported until P-10's field report exists | |
