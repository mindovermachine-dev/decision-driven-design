"""Probe for #95's G1: the SDLC as the acme data holds it, against the issue's rulings.

Reads applications/pdlc/graph/acts.ttl, applications/sdlc/acts/acts.ttl and
applications/sdlc/acts/example-record.ttl, and changes none of them. Run from the repository
root: python3 meta/sessions/2026-12-10-sdlc-as-mapped/probe.py

Five questions:
1. Earlier reads. Which act sites carry lc:readsEarlier (the issue: only oG and o11)?
2. Infrastructure and shields. Does any act site's label name infrastructure, a slot, an
   environment or a swap (rulings 2 to 5)? How many state changes does o13 have?
3. Things. The issue lists 17 things by place. Which have an act site of their own in the
   data, and how many things does each act site's label name?
4. User acceptance. Where is oR placed: layer path, holder, address (rulings 1, 7)?
5. Outcomes. Which values does each occurrence of o3 and o13 carry, and is unknown possible?
"""
import collections
import rdflib

LC = rdflib.Namespace("https://decision-driven-design.dk/ns/lifecycle#")
M = rdflib.Namespace("https://decision-driven-design.dk/ns/lifecycle/map#")
g = rdflib.Graph()
for f in ("applications/pdlc/graph/acts.ttl", "applications/sdlc/acts/acts.ttl",
          "applications/sdlc/acts/example-record.ttl", "applications/pdlc/graph/ontology.ttl"):
    g.parse(f)
n = lambda u: str(u).split("#")[-1]
acts = sorted(g.subjects(rdflib.RDF.type, LC.Act), key=n)
sdlc = [a for a in acts if str(g.value(a, LC.layerPath) or "").startswith("PDLC ▸ SDLC")]

print(f"Act sites: {len(acts)} in all, {len(sdlc)} with a layer path under PDLC ▸ SDLC\n")

print("1. lc:readsEarlier")
for a in acts:
    e = sorted(n(x) for x in g.objects(a, LC.readsEarlier))
    if e:
        print(f"  {n(a):4} ({g.value(a, LC.layerPath)}) reads earlier: {', '.join(e)}")
print("  o5 reads earlier:", sorted(n(x) for x in g.objects(M.o5, LC.readsEarlier)) or "nothing")

print("\n2. Infrastructure, slots, environments, swaps")
words = ("infra", "slot", "environment", "swap", "provision", "platform", "stage")
for a in acts:
    lab = str(g.value(a, LC.label)).lower()
    hits = [w for w in words if w in lab]
    if hits:
        print(f"  {n(a):4} {hits}: {g.value(a, LC.label)}")
print("  o13 label:", g.value(M.o13, LC.label))
print("  o13 dependencies:", [n(g.value(d, LC.on)) for d in g.objects(M.o13, LC.dependency)])

print("\n3. The issue's things, against act sites in the data")
things = [  # (place, thing, act the issue names)
    ("Issue", "request", "outside/oG"), ("Issue", "plan", "o1b"), ("Issue", "allocation", "o2b"),
    ("Issue", "dispatch", "o3"), ("Issue", "run report", "o5"), ("Issue", "direction", "o6"),
    ("Issue", "approval", "o10"), ("Branch", "charter", "o4"),
    ("Branch", "code and How decisions", "o5"), ("Branch", "infrastructure declaration", "o5"),
    ("Branch", "fast-check result", "o7"), ("Candidate", "proposed SHA", "o5"),
    ("Candidate", "gate result", "o9"), ("Candidate", "agent review result", "o11"),
    ("Trunk", "main's head", "o12"), ("Production", "what the product runs on", "new"),
    ("Production", "what runs", "o13"),
]
per_act = collections.Counter(t[2] for t in things)
own = [t for t in things if per_act[t[2]] == 1 and t[2] not in ("new", "outside/oG")]
print(f"  things: {len(things)}; with an act site of their own: {len(own)}; "
      f"with no act site: {sum(1 for t in things if t[2] == 'new')}")
for act, c in per_act.most_common():
    if c > 1:
        print(f"  {act} changes {c} things: "
              + "; ".join(f'{t[1]} ({t[0]})' for t in things if t[2] == act))
print("  o5's label:", g.value(M.o5, LC.label))
print("  o5's address surface:", n(g.value(g.value(M.o5, LC.address), LC.surfaceRead)),
      "- the run report is on the issue and the SHA on the candidate")

print("\n4. User acceptance (oR) and the toggle (o16)")
for a in (M.oR, M.o16, M.o10):
    addr = g.value(a, LC.address)
    print(f"  {n(a):4} layer {g.value(a, LC.layerPath)!s:28} held by {n(g.value(a, LC.heldBy)):10}"
          f" address {n(g.value(addr, LC.surfaceRead))}·{n(g.value(addr, LC.changeLocus))}"
          f"·{n(g.value(addr, LC.authorityRead))}  recurs {g.value(a, LC.recurs)}")

print("\n5. Outcomes recorded for acts on outside systems")
occ = collections.Counter()
for o in g.subjects(rdflib.RDF.type, LC.Occurrence):
    a = n(g.value(o, LC.atAct))
    if a in ("o3", "o13"):
        occ[(a, n(g.value(o, LC.verdict)))] += 1
for (a, v), c in sorted(occ.items()):
    print(f"  {a:4} {v:7} x{c}")
vals = sorted(n(v) for v in g.subjects(rdflib.RDF.type, LC.Verdict))
print("  declared values:", ", ".join(vals), "| unknown among them:",
      any("unknown" in v.lower() for v in vals))
