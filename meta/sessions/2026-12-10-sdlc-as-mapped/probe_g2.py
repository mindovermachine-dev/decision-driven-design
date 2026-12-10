"""G2 probe for #95: the weakest point of P-b, after the change.

Reads applications/pdlc/graph/acts.ttl and applications/sdlc/acts/acts.ttl, and changes neither.
Run from the repository root: python3 meta/sessions/2026-12-10-sdlc-as-mapped/probe_g2.py

1. Pairs of act sites that differ on the thing axis and agree on every other axis. If every
   such pair has the same governing set, the thing axis only restates the labels (P-b's falsifier).
2. Pairs of act sites at the same position on all five axes (they would coincide, DDD-address-04).
3. Act sites whose thing is shared with another site.
"""
import itertools
import rdflib

LC = rdflib.Namespace("https://decision-driven-design.dk/ns/lifecycle#")
g = rdflib.Graph()
for f in ("applications/pdlc/graph/acts.ttl", "applications/sdlc/acts/acts.ttl"):
    g.parse(f)
n = lambda u: str(u).split("#")[-1]
AX = ("actsOn", "changeLocus", "authorityRead", "toleranceStated", "assuranceDeclared")
pos = {}
for a in g.subjects(rdflib.RDF.type, LC.Act):
    ad = g.value(a, LC.address)
    pos[n(a)] = tuple(n(g.value(ad, LC[x])) for x in AX)
print(f"act sites: {len(pos)}")
only_thing = [(a, b) for a, b in itertools.combinations(sorted(pos), 2)
              if pos[a][0] != pos[b][0] and pos[a][1:] == pos[b][1:]]
print(f"1. pairs differing only on the thing axis: {len(only_thing)}")
same = [(a, b) for a, b in itertools.combinations(sorted(pos), 2) if pos[a] == pos[b]]
print(f"2. pairs at one position on all five axes: {len(same)} {same}")
things = {}
for a, p in pos.items():
    things.setdefault(p[0], []).append(a)
print("3. things held by more than one site:", {t: s for t, s in things.items() if len(s) > 1})
