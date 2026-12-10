"""The scramble test (#104, R-8) run once over the What's three examples, as a probe before G1.

    python3 meta/sessions/2026-12-10-rule-1/scramble-probe.py

Replaces each literal object of the "for people" properties (the audit's set as proposed in #104,
comment 1, not ruled) with "x", runs what.md §7.2's validation regime before and after, and prints
any difference in results by (severity, source shape, focus node, message). It also lists every
shape that names one of those properties, with the constraint kinds it uses on it. Exit 0 if no
verdict changes. Needs rdflib and pyshacl (scripts/requirements.txt).
"""
import os, sys
import pyshacl
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, RDFS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
WHAT = os.path.join(ROOT, "applications", "sdlc", "what")
SDLC = Namespace("https://decision-driven-design.dk/ns/sdlc#")
SH = Namespace("http://www.w3.org/ns/shacl#")
FOR_PEOPLE = [RDFS.label, RDFS.comment, SDLC.purpose, SDLC.definition, SDLC.ubiquitousTerm,
              SDLC.rationale, SDLC.waivedBecause, SDLC.specifiedByReference]
EXAMPLES = ["acme-shop.ttl", "acme-shop-4.ttl", "acme-shop-5.ttl"]

onto = Graph().parse(os.path.join(WHAT, "ontology.ttl"))
shapes = Graph().parse(os.path.join(WHAT, "shapes.ttl"))
short = lambda n: str(n).rsplit("/", 1)[-1].rsplit("#", 1)[-1]

def results(g):
    data = Graph(); data += g; data += onto
    _, rg, _ = pyshacl.validate(data, shacl_graph=shapes, inference="none", advanced=True)
    out = set()
    for r in rg.subjects(SH.resultSeverity, None):
        out.add((short(rg.value(r, SH.resultSeverity)), short(rg.value(r, SH.sourceShape)) if isinstance(rg.value(r, SH.sourceShape), URIRef) else "(blank)",
                 short(rg.value(r, SH.focusNode)), str(rg.value(r, SH.resultMessage))))
    return out

def scramble(g):
    s = Graph(); s += g; n = 0
    for p in FOR_PEOPLE:
        for subj, obj in list(s.subject_objects(p)):
            if isinstance(obj, Literal):
                s.remove((subj, p, obj)); s.add((subj, p, Literal("x"))); n += 1
    return s, n

changed = False
for name in EXAMPLES:
    g = Graph().parse(os.path.join(WHAT, "examples", name))
    before = results(g)
    s, n = scramble(g)
    after = results(s)
    vals = sorted({o.datatype and short(o.datatype) for o in g.objects(None, SDLC.value)}, key=str)
    print(f"{name}: {n} literals scrambled; results before {len(before)}, after {len(after)}; "
          f"sdlc:value datatypes {vals}")
    for r in sorted(before - after): print("  only before:", r); changed = True
    for r in sorted(after - before): print("  only after: ", r); changed = True

print("\nShapes naming a for-people property (constraint kinds on it):")
for ps, path in sorted(shapes.subject_objects(SH.path), key=lambda t: str(t[1])):
    if path in FOR_PEOPLE:
        kinds = sorted(short(p) for p, _ in shapes.predicate_objects(ps) if p not in (SH.path, SH.message, SH.severity, SH.name, RDF.type))
        print(f"  {short(path)}: {', '.join(kinds)}")
print("\nSPARQL constraints whose text names a for-people property:")
for sel in shapes.objects(None, SH.select):
    hits = [short(p) for p in FOR_PEOPLE if short(p) in str(sel)]
    if hits: print("  ", hits, "::", " ".join(str(sel).split())[:160])
print("\nverdict:", "CHANGED" if changed else "unchanged on every example")
sys.exit(1 if changed else 0)
