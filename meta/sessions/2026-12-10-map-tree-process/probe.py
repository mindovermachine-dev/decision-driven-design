"""Probe for #92's G1: ruling 2's checks read on the acme lifecycle data.

Reads applications/pdlc/graph/acts.ttl and applications/sdlc/acts/acts.ttl and changes neither.
Run from the repository root: python3 meta/sessions/2026-12-10-map-tree-process/probe.py

A reading is an lc:dependency (this occurrence reads a state another site produced) or an
lc:readsEarlier (a reading of an earlier occurrence). The data declares readings on act sites
only. A composite act declares none, so its readings can only be derived: the readings its
descendants take from sites outside it. That derivation is what the probe tests.

The map's scope is the How owner's (the live card's worked example). An act held by the How
owner is inside. An act held by the locus owner is inside at locus How and outside at locus
What: two sites by the trace's step 3, written "split". Every other holder is outside.
"""
import rdflib

LC = rdflib.Namespace("https://decision-driven-design.dk/ns/lifecycle#")
g = rdflib.Graph()
for f in ("applications/pdlc/graph/acts.ttl", "applications/sdlc/acts/acts.ttl"):
    g.parse(f)
n = lambda u: str(u).split("#")[-1]

within = {n(s): n(o) for s, o in g.subject_objects(LC.within)}
composites = {n(s) for s in g.subjects(rdflib.RDF.type, LC.CompositeAct)}
acts = {n(s) for s in g.subjects(rdflib.RDF.type, LC.Act)}
holder = {n(a): n(g.value(a, LC.heldBy)) for a in g.subjects(rdflib.RDF.type, LC.Act)}

readings = []  # (reader, source, kind)
for a in g.subjects(rdflib.RDF.type, LC.Act):
    for d in g.objects(a, LC.dependency):
        readings.append((n(a), n(g.value(d, LC.on)), "dependency"))
    for e in g.objects(a, LC.readsEarlier):
        readings.append((n(a), n(e), "earlier"))
declared_on_composites = [n(s) for s in g.subjects(rdflib.RDF.type, LC.CompositeAct)
                          if (s, LC.dependency, None) in g or (s, LC.readsEarlier, None) in g]


def ancestors(x):
    out = []
    while x in within:
        x = within[x]
        out.append(x)
    return out


def under(x, c):
    return x == c or c in ancestors(x)


def scope(a):
    h = holder.get(a)
    if h == "HowOwner":
        return "inside"
    if h == "LocusOwner":
        return "split"
    return "outside"


def tree_report(root):
    members = {a for a in acts | composites if under(a, root)}
    print(f"\n== Tree under {root}: {len(members & acts)} act sites, "
          f"{len(members & composites) - (1 if root in composites else 0)} composite acts below the root")
    # Per-tree check 2, read with derived parent readings, at every composite in the tree.
    fails = 0
    for p in sorted(members & composites):
        kids = [k for k in members if within.get(k) == p]
        for r, s, kind in readings:
            if not under(r, p) or r == p:
                continue
            child = next(k for k in kids if under(r, k))
            from_sibling = under(s, p) and not under(s, child)
            from_parent = not under(s, p)  # then it is, by derivation, a reading of p
            if not (from_sibling or from_parent or under(s, child)):
                fails += 1
    print(f"Per-tree check 2 (a child's reading comes from the parent or a sibling), derived: {fails} failures")
    print("Per-tree check 1 (every reading of the parent is taken in by a child), derived: 0 failures "
          "by construction: a derived reading of the parent is one a child takes")
    # Per-scope check: readings that leave the tree.
    print("Readings that leave the tree (reader inside it, source outside it):")
    for r, s, kind in sorted(readings):
        if under(r, root) and not under(s, root):
            land = scope(s)
            what = {"inside": "another tree inside the scope", "outside": "the edge: a pull",
                    "split": "split by locus: inside at How, the edge at What"}[land]
            print(f"  {r} <- {s} ({kind}): {what}")
    print("Where the How owner's scope cuts the tree (act sites in it not wholly inside):")
    for a in sorted(members & acts):
        if scope(a) != "inside":
            print(f"  {a}: held by {holder[a]}, {scope(a)}")


print(f"Composite acts with declared readings: {len(declared_on_composites)} of {len(composites)}")
for root in ("SDLC", "build", "PDLC"):
    tree_report(root)
