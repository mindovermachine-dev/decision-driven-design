# Organisation design — five predictions to test

<!-- ddd:doc
reader: people who design or run organisations, deciding whether the framework predicts anything about how theirs works
act: read the five organisation-design claims and the observation that would refute each, so they can test them
pin: v5.15.2
basis: [DDD-org-01@projected, DDD-org-02@projected, DDD-org-03@projected, DDD-org-04@projected, DDD-org-05@projected, DDD-dec-05, DDD-dec-40, DDD-dec-136]
status: current
supersedes: f09f303:applications/organizations/README.md
-->

Use this if you design or run an organisation and want to know what Decision-Driven Design
predicts about it. Organisation design is a **directory**, not a repository: five claims, and no
documents of its own yet. Promotion to a repository requires core-like documents and an identified
external checker, and not before.

**How settled this is.** All five claims are **projected**: predictions that have not been
tested, not findings. The first four were ratified as projected, and the fifth was filed as
projected; each was written in a session (session-authored). They rest on principle-layer claims pinned upstream. Nothing here is canon.

Below are the claims exactly as they stand in their claim files: each statement and its
falsifier, word for word, with no new prose.

## 1. Graph discipline predicts organisational outcomes

*Projected.*

> Graph discipline — status floors at the consumer boundary, manifests, correction flow to a single canon — predicts organisational outcomes: pivot cost, trust damage from shipping projected claims as established, decision-review latency after thesis change.

**It is wrong if:**

> Organisations measurably differing in graph discipline show no difference in pivot cost or correction latency after size and sector controls.

## 2. The Stable Dependency Principle, with status

*Projected.*

> The Stable Dependency Principle, statused: decisions whose reversal cost exceeds what their basis claims' hazard can absorb (high commitment level on low-status claims) concentrate pivot cost and produce incident-discovered cascades; organisations cannot see these violations because their assumption layer carries no status field.

**It is wrong if:**

> Decisions flagged by fragility (hazard × afferent decisions × reversal cost) generate no more rework or incident findings than unflagged decisions of equal size.

## 3. Priority as a governed decision

*Projected.*

> Priority as a governed decision: backlogs ordered by decisions basedOn statused value-claims — with claim priority set by value of information and decision priority by cost of delay, reversal cost, and basis readiness — churn less and predict delivered value better than intuition-ordered backlogs; roadmap churn is the cascade from silently demoted value-claims.

**It is wrong if:**

> Teams with statused value-claims and explicit basedOn priority show no less roadmap churn or no better value prediction than matched intuition-ordered teams; or churn events do not trace to value-claim status changes on audit.

## 4. Institutional discipline across industries, retrodicted

*Projected.*

> Cross-domain retrodiction: the intensity of an industry's institutionalised graph discipline — permits, licensure, stage-gates, mandatory inspection — is predicted by reversal cost and feedback latency. Construction and manufacturing evolved formal status floors because irreversibility forced them; software's informality is explained by cheap retries, and its formalisation pressure rises with consequence and with agent-generated code collapsing generation cost while verification cost stands.

**It is wrong if:**

> Industries matched on reversal cost and feedback latency showing grossly different discipline intensity, or discipline intensity tracking regulation-historical accident better than the two parameters after controls.

## 5. The shape of an organisation: every cut is one the tree needs

*Projected.*

> An organisation is fitted to its processes when every cut its scopes make through a process's tree is one the tree needs: a reading the tree requires that the holders of the scope it would otherwise stay in cannot supply. A cut the tree does not need is a handoff where the same people could have decided. Removing a cut the tree does not need shortens the process's flow time and raises no escapes. Removing a cut the tree needs raises the escapes its reason guards against. A reorganisation moves scopes and changes no tree, so it shortens flow only by removing a cut the tree does not need.

**It is wrong if:**

> A cut that no reason on the list justifies, whose removal, with the trees unchanged, lengthens the process's flow time or raises its escapes; or a cut a listed reason justifies, whose removal, with the trees unchanged, raises no escape of the kind that reason guards against; or a reorganisation that moves no unjustified cut and still shortens the flow time of the processes it touches, with occupants and tools held fixed.

"Fitted" is a definition, so whether an organisation is fitted is arithmetic. The three
predictions are the modelling claim, and only they can be wrong. The reasons a cut has to be
there, a starting list of five, are in the claim file's region.

## Using claim 5 `[PROPOSED]`

This is how claim 5 is used. It is not a further claim. Each step names what it lets you see.

| Step | Do | What you can now see |
|---|---|---|
| 1 | Take each process apart as a tree, and check that it is sound (the live card, `method/make-an-act-map.md`) | A process that cannot be drawn as one act's tree, before any scope is blamed |
| 2 | Lay the scopes over the trees, and mark every cut | Every place the work changes hands, in one drawing |
| 3 | Ask of each cut which reason it has | A cut with no reason: a handoff the same people could have decided |
| 4 | Give a thing its own scope only where several trees pull it | Shared things scoped for the trees that pull them, not for one |
| 5 | Move a scope only to remove a cut with no reason, and measure flow time before and after | The case for the reorganisation, and its test, stated before it is done |

Step 1 checks something only where each composite act's readings are written down before it is
broken into steps. Read from its children, the checks pass by construction.

Three earlier views are this model with one thing held fixed. Conway's law holds the scopes
fixed: the trees bend until their cuts fall where the scopes are. Organising around the value
stream holds the trees fixed and treats no cut as needed. Lean holds the map's scope fixed and
works on flow inside one tree.

## Where this comes from

| Section | Rests on |
|---|---|
| A directory, not a repository; the promotion criterion | `DDD-dec-05` |
| How settled this is | `DDD-dec-40` (2026-10-26): each claim ratified as projected, its claim file its exposition. Each claim file's notes say "Session-authored" |
| 1 | `core/claims/DDD-org-01.yaml` |
| 2 | `core/claims/DDD-org-02.yaml` (credit: Martin's Stable Dependency Principle) |
| 3 | `core/claims/DDD-org-03.yaml` (credits: Reinertsen; Bezos's Type 1/Type 2 doors) |
| 4 | `core/claims/DDD-org-04.yaml` |
| 5 | `core/claims/DDD-org-05.yaml` (credit: Conway's law); `DDD-dec-136` (2026-12-10); the session at `meta/sessions/2026-12-10-organisation-shape/` |
| Using claim 5 | `DDD-dec-136`, P-c and P-d; the soundness check, `DDD-dec-134` |
| Rests on principle-layer claims | `graph/upstream.yaml` |

The earlier text of this page said the claims were "flagged `UNVERIFIED — Emil review` in their
claim files". They are not: `DDD-dec-40` ratified all four as projected on 2026-10-26, and the
claim files carry no such flag. The earlier text is at
`84aa466:applications/organizations/README.md`.
