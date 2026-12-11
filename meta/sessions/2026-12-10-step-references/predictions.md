# Predictions

Each prediction is written and committed before its operation runs. The result is recorded against it afterwards, and a miss is kept as a miss.

## Operation 1 — the quick start runs the four moves (deliverable 1)

Written before `method/quick-start.md` is changed. Only that file changes in this operation.

| # | Prediction | Result |
|---|---|---|
| P-1.1 | The five occurrences of the present page fit the four moves without a new act. Every one of them is inside one scope: the decisions of the person running the requests || Held. One scope, the five occurrences, no new act |
| P-1.2 | A trace from the as-of read (o4) reaches the edge on at least one reading whose source is Varve's README request, so its pull can be named from the page alone || Held. o4's reading of which position to read reaches the requester's "go back" |
| P-1.3 | The trace from o4 does not reach the delete (o2). That is the causal point the present page makes, and it carries over unchanged || Held |
| P-1.4 | At least one reading in the slice has a source the page cannot name, and stops at a finding || Held, though not on o4. The delete (o2) has no named source: the request's one line names no delete. A finding in loop 2 |
| P-1.5 | The edge pass finds no demand without an act in the slice || Held, with the reverse found: o2 answers no demand anyone named |
| P-1.6 | No other file must change for the page to be consistent with the live card. `README.md`'s quick-start paragraph still says "runs step 1", and its own superseding section already covers it || Held. `README.md:67` still says "runs step 1". Put to Emil as Q-2, not changed |

## Operation 2 — `applications/` cites moves and fields (deliverable 2)

Written before any file under `applications/` is changed. Read at `bf563f6`.

| # | Prediction | Result |
|---|---|---|
| P-2.1 | The survey's 13 rows for `applications/` still match `main` at `bf563f6`, with line numbers moved by at most a few lines. No new citation of a step has been added under `applications/` since `1ecf914` || **Half held.** No citation was added after `1ecf914`. But the survey missed one that was there: `pdlc.md:179` (the seam table's row 9, "method step 10") |
| P-2.2 | Every citation maps to one move or one field of the act description: step 7 to B-6, step 10 to B-9, step 1 to moves 1 to 3 or field A-4, step 1b's part 5 to move 3, and its part 6 to group A's A-3 or the pull statement || Held. Part 6 went to the pull statement's Kind field, on the kind axis of move 1 |
| P-2.3 | At least one citation sits in ruled text (`sdlc.md` or `what.md`), and is changed by an appended note, not a rewording || **Held, in another place.** `sdlc.md:88` and `what.md:53` were not the ruled text met: the survey reads `sdlc.md:88` as exposition, and `what.md` was left (Q-1). The ruled text met was the seam table's row 9 in `pdlc.md`, changed by a note |
| P-2.4 | The PDLC checker passes before and after with the same counts. Its output changes only in the one message || Held, more than predicted: the output is identical, because the message is printed only on a violation |
| P-2.5 | No triple other than comments, `dct:source` values and the shape message changes. No act, dependency or kind changes || Held |

## Operation 3 — the two proposals on `GOVERNANCE.md` (deliverable 3)

| # | Prediction | Result |
|---|---|---|
| P-3.1 | Both lines in `GOVERNANCE.md` restate `DDD-dec-81` (item 12 and the maturity row). Changing either needs a decision that supersedes that part of `DDD-dec-81`, not only an edit || Held. Both restate rows of `DDD-dec-81`'s resolution table (item 12, and the Maturity row). Q-3 proposes one decision |
| P-3.2 | The roadmap board as a real GitHub project is not readable from this session, so what its cards say now cannot be checked || Held. The organisation's projects API is refused to this session |
| P-3.3 | The maturity trigger's weakest point is that "reported" has no subject once step 1 is gone: no move can be reported until P-10's field report exists || Half held. The weakest point named is that "reported" is not defined for a move at all, which comes before whether P-10's report exists |

## Operation 4 — on the G1 rulings: deliverables 3 to 6 and 8

Written after the G1 ruling was recorded, before `core/` or `GOVERNANCE.md` changed.

| # | Prediction | Result |
|---|---|---|
| P-4.1 | `DDD-dec-126` is still free by file on every branch at filing | **Missed in effect.** Free by file at 15:35 UTC, and filed. Minutes later #60's branch filed it too, and the coordinator allocated `-126` to #60 and `-127` to #98. Renamed before landing |
| P-4.2 | The claim notes leave `validate-claims.py`'s warning count unchanged (7) | Held: 7 before, 7 after |
| P-4.3 | No claim beyond the five #98 names has notes naming a method step | **Missed.** `DDD-flow-02` and `-03` carry the same promotion line ("a second process mapped with the method step"). Notes appended to both |
| P-4.4 | The whole `validate` workflow passes at the G2 head | Held: `scripts/ci.py` all gates passed; canon tests 66 succeeded; changelog ok; issue-refs "Refs checked on 11, Basis on 3"; compare "every case agrees". The PDLC checker, run by hand, passes |
