"""Probe for #93's G1: places, things and recorded outcomes in the acme lifecycle data.

Reads applications/pdlc/graph/acts.ttl, applications/sdlc/acts/acts.ttl,
applications/sdlc/acts/example-record.ttl and applications/pdlc/graph/ontology.ttl, and changes
none of them. Run from the repository root:
python3 meta/sessions/2026-12-10-order-things-places/probe.py

Three questions:
1. Places. The first address axis, lc:surfaceRead, is "the surface the act reads its ground
   from". Which act sites read from each surface, and what does each change (its label)?
   Ruling 1 says one place holds several things.
2. Things. The data's lc:changeLocus is the tuple coordinate a change moves (pdlc.md §7), not
   the thing acted on (#90's finding). How many act sites carry each value?
3. Outcomes. Which values may an occurrence's lc:verdict take, and is unknown among them
   (ruling 3)? Which values do the occurrences carry?
"""
import collections
import rdflib

LC = rdflib.Namespace("https://decision-driven-design.dk/ns/lifecycle#")
RDFS = rdflib.RDFS
g = rdflib.Graph()
for f in ("applications/pdlc/graph/acts.ttl", "applications/sdlc/acts/acts.ttl",
          "applications/sdlc/acts/example-record.ttl", "applications/pdlc/graph/ontology.ttl"):
    g.parse(f)
n = lambda u: str(u).split("#")[-1]

acts = sorted(g.subjects(rdflib.RDF.type, LC.Act), key=n)
print("1. Places: act sites by the surface they read")
by_surface = collections.defaultdict(list)
for a in acts:
    addr = g.value(a, LC.address)
    by_surface[n(g.value(addr, LC.surfaceRead))].append(a)
for s, sites in sorted(by_surface.items(), key=lambda kv: -len(kv[1])):
    print(f"  {s}: {len(sites)} act sites")
    for a in sites:
        print(f"    {n(a):4} held by {n(g.value(a, LC.heldBy)):12} {g.value(a, LC.label)}")

print("\n2. The data's lc:changeLocus over act sites")
loci = collections.Counter(n(g.value(g.value(a, LC.address), LC.changeLocus)) for a in acts)
for k, v in loci.most_common():
    print(f"  {k}: {v}")

print("\n3. Outcomes")
values = sorted(n(v) for v in g.subjects(rdflib.RDF.type, LC.Verdict))
print("  lc:Verdict values declared:", ", ".join(values))
print("  a value for unknown declared:",
      any("unknown" in (str(g.value(v, RDFS.label)) or "").lower() or "Unknown" in n(v)
          for v in g.subjects(rdflib.RDF.type, LC.Verdict)))
occ = collections.Counter()
for o in g.subjects(rdflib.RDF.type, LC.Occurrence):
    occ[(n(g.value(o, LC.atAct)), n(g.value(o, LC.verdict)))] += 1
print("  occurrences by act site and recorded value:")
for (a, v), c in sorted(occ.items()):
    print(f"    {a:4} {v:7} x{c}")
