"""Probe for #96's G1: the PDLC's owners laid over the acme lifecycle tree as scopes, and every cut listed.

Reads applications/pdlc/graph/acts.ttl and applications/sdlc/acts/acts.ttl and changes neither.
Run from the repository root: python3 meta/sessions/2026-12-10-organisation-shape/probe.py

An organisation is read here as its set of scopes: one per owner that holds act sites (lc:heldBy).
The locus owner is the What owner at locus What and the How owner at locus How, so the probe runs
twice, once per locus. "AnyOwner" (o0, propose an option) is not a scope: anyone may propose.

A cut is a reading inside the PDLC tree (lc:dependency or lc:readsEarlier) whose reader and source
are held by different scopes: there the work changes hands (#92, P-c, ruled at G1 on 2026-12-10).
The probe lists the cuts. Which reason each has is a judgement, made in proposals.md, not here.

It also counts act sites that pull a component, for the fourth reason. The lc: vocabulary has no
component predicate, so the count is over the ontology's terms.
"""
import rdflib

LC = rdflib.Namespace("https://decision-driven-design.dk/ns/lifecycle#")
g = rdflib.Graph()
for f in ("applications/pdlc/graph/acts.ttl", "applications/sdlc/acts/acts.ttl"):
    g.parse(f)
n = lambda u: str(u).split("#")[-1]

within = {n(s): n(o) for s, o in g.subject_objects(LC.within)}
held = {n(a): n(g.value(a, LC.heldBy)) for a in g.subjects(rdflib.RDF.type, LC.Act)}


def under(x, c):
    while x in within:
        if x == c:
            return True
        x = within[x]
    return x == c


readings = []
for a in g.subjects(rdflib.RDF.type, LC.Act):
    for d in g.objects(a, LC.dependency):
        readings.append((n(a), n(g.value(d, LC.on)), "reads", str(g.value(d, LC.because) or "")))
    for e in g.objects(a, LC.readsEarlier):
        readings.append((n(a), n(e), "reads earlier", ""))

for locus, locus_owner in (("What", "WhatOwner"), ("How", "HowOwner")):
    scope = lambda a: locus_owner if held.get(a) == "LocusOwner" else held.get(a)
    cuts = [(r, s, k, b) for r, s, k, b in sorted(readings)
            if under(r, "PDLC") and under(s, "PDLC") and scope(r) != scope(s)]
    inside = [x for x in readings if under(x[0], "PDLC") and under(x[1], "PDLC")]
    print(f"\n== Locus {locus}: {len(cuts)} cuts of {len(inside)} readings inside the PDLC tree")
    for r, s, k, b in cuts:
        print(f"  {r} ({scope(r)}) {k} {s} ({scope(s)})" + (f": {b}" if b else ""))

onto = rdflib.Graph().parse("applications/pdlc/graph/ontology.ttl")
comp = [n(t) for t in set(onto.subjects()) | set(onto.objects())
        if isinstance(t, rdflib.URIRef) and "omponent" in n(t)]
print(f"\nTerms naming a component in the lc: ontology: {comp or 'none'}")
pulls = sum(1 for s, p, o in g if "omponent" in n(p))
print(f"Statements in the act data whose predicate names a component: {pulls}")
