"""Check sdlc edition 2 [PROPOSED]: rule 1 applied (#104, DDD-dec-131; what.md §7.3).

    python3 applications/sdlc/what/edition-2/check.py                    # check
    python3 applications/sdlc/what/edition-2/check.py --write-expected   # rewrite expected-warnings.json

Edition 2 lives beside edition 1, whose files are not touched (L-1, 2026-12-10). It is checked
under what.md §7.2's validation regime: the What graph merged with this edition's ontology.ttl,
no inference, SHACL-SPARQL. Rule 1 enters as warnings (R-6), so conforming means no violation.

What it checks:
  1. closure     every sdlc: term the shapes and the graphs use is defined in this edition's
                 ontology, and every class and property carries its dct:source;
  2. shapes      the three examples of edition 1 and the fixture have no violation, and exactly the
                 warnings in expected-warnings.json (by message and focus key);
  3. plants      each rule-1 shape catches its planted defect in the fixture, as a warning, and the
                 plant raises no violation; each pull check (C1 to C8, P-1, P-6; #81) catches its
                 planted defect in examples/acme-shop-6.ttl the same way;
  4. scramble    R-8: replacing every literal of the for-people properties with "x" changes no
                 result on any graph.
Needs rdflib and pyshacl. Without them the steps are reported as SKIP, and the exit is non-zero.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SDLC = "https://decision-driven-design.dk/ns/sdlc#"
GRAPHS = ["../examples/acme-shop.ttl", "../examples/acme-shop-4.ttl", "../examples/acme-shop-5.ttl",
          "fixtures/acme-shop-5-in-edition-2.ttl", "examples/acme-shop-6.ttl"]
EXPECTED = os.path.join(HERE, "expected-warnings.json")
failures, report = [], []

def ok(cond, msg):
    (report if cond else failures).append(("ok   " if cond else "FAIL ") + msg)
    return cond

try:
    import pyshacl
    from rdflib import Graph, URIRef, Literal, BNode, Namespace, RDF
    from rdflib.namespace import RDFS, OWL, DCTERMS, XSD
except ImportError:
    print("SKIP edition 2: rdflib and pyshacl are needed (pip install -r scripts/requirements.txt)")
    sys.exit(1)

S = Namespace(SDLC)
SH = Namespace("http://www.w3.org/ns/shacl#")
onto = Graph().parse(os.path.join(HERE, "ontology.ttl"))
shapes = Graph().parse(os.path.join(HERE, "shapes.ttl"))
graphs = {name: Graph().parse(os.path.join(HERE, name)) for name in GRAPHS}

# ---- 1. closure
defined = {s for s in onto.subjects() if isinstance(s, URIRef) and str(s).startswith(SDLC)}
def used(g):
    return {t for tr in g for t in tr if isinstance(t, URIRef) and str(t).startswith(SDLC)}
for label, g in [("shapes", shapes)] + list(graphs.items()):
    missing = sorted(str(t)[len(SDLC):] for t in used(g) - defined if not str(t)[len(SDLC):].endswith("Shape"))
    ok(not missing, f"closure: every sdlc: term the {label} use is defined" + (f"; missing {missing}" if missing else ""))
declared = set(onto.subjects(RDF.type, OWL.Class)) | set(onto.subjects(RDF.type, OWL.ObjectProperty)) | set(onto.subjects(RDF.type, OWL.DatatypeProperty))
nosource = sorted(str(t)[len(SDLC):] for t in declared if (t, DCTERMS.source, None) not in onto)
ok(not nosource, f"closure: every class and property carries its dct:source ({len(declared)} terms)" + (f"; missing {nosource}" if nosource else ""))
ok((URIRef("https://decision-driven-design.dk/ns/sdlc"), OWL.versionIRI, URIRef("https://decision-driven-design.dk/ns/sdlc/2")) in onto,
   "the ontology names owl:versionIRI <https://decision-driven-design.dk/ns/sdlc/2>")

# ---- 2. shapes
def key(n):
    return str(n).rsplit("/", 1)[-1] if isinstance(n, URIRef) else "(blank)"

def validate(g):
    data = Graph(); data += g; data += onto
    _, rg, _ = pyshacl.validate(data, shacl_graph=shapes, inference="none", advanced=True)
    out = {"Violation": set(), "Warning": set(), "Info": set()}
    for r in rg.subjects(SH.resultSeverity, None):
        sev = str(rg.value(r, SH.resultSeverity)).split("#")[-1]
        out[sev].add((str(rg.value(r, SH.resultMessage)), key(rg.value(r, SH.focusNode))))
    return out["Violation"], out["Warning"] | out["Info"]

results = {name: validate(g) for name, g in graphs.items()}
if "--write-expected" in sys.argv:
    json.dump({n: sorted(map(list, w)) for n, (_, w) in results.items()}, open(EXPECTED, "w"), indent=1, ensure_ascii=False)
    report.append("note expected-warnings.json written")
expected = {n: {tuple(x) for x in w} for n, w in json.load(open(EXPECTED)).items()}
for name, (violations, warnings) in results.items():
    ok(not violations, f"shapes: {name} has no violation" + "".join(f"\n       {m} ({f})" for m, f in sorted(violations)))
    want = expected.get(name, set())
    ok(warnings == want, f"shapes: {name} carries exactly its {len(want)} expected warnings"
       + "".join(f"\n       unexpected: {m} ({f})" for m, f in sorted(warnings - want))
       + "".join(f"\n       missing: {m} ({f})" for m, f in sorted(want - warnings)))

# ---- 3. plants, on the fixture
FIX = graphs["fixtures/acme-shop-5-in-edition-2.ttl"]
base_v, base_w = results["fixtures/acme-shop-5-in-edition-2.ttl"]
W = "https://acme.example/products/shop/what/"
def first(cls): return sorted(FIX.subjects(RDF.type, cls))[0]
def binding():
    return sorted(FIX.objects(None, S["with"]), key=str)[0]

def plant_undeclared(g):        # point 1: a property the kind does not admit
    g.add((first(S.Entity), S.wireName, Literal("x-entity")))
def plant_binding_extra(g):     # Q-3: a binding carries a third property
    g.add((binding(), RDFS.label, Literal("x")))
def plant_value_type(g):        # Q-4: a bound value's datatype is not its field's
    for b in g.objects(None, S["with"]):
        f = g.value(b, S.field)
        if g.value(f, S.fieldType) == XSD.integer:
            v = g.value(b, S.value); g.remove((b, S.value, v)); g.add((b, S.value, Literal(str(v)))); return
def plant_enum_string(g):       # P2 row 5: an enumeration held as a string
    s = first(S.System); g.remove((s, S.systemKind, None)); g.add((s, S.systemKind, Literal("service")))
def plant_locale(g):            # P2 row 6: a locale that is not BCP 47
    t = sorted(g.subjects(S.locale, None))[0]; g.remove((t, S.locale, None)); g.add((t, S.locale, Literal("english")))
def plant_oracle(g):            # R-9: an oracle pin that is not a digest
    n = URIRef(W + "01M6E2R1E1F1XTRE0000000002")
    g.add((n, RDF.type, S.NamedAlgorithm)); g.add((n, S.within, first(S.System)))
    g.add((n, RDFS.label, Literal("x"))); g.add((n, S.specifiedByReference, Literal("x")))
    g.add((n, S.pinnedByOracle, Literal("the oracle file")))
def plant_intent(g):            # Q-1: intent held in the graph
    g.add((first(S.UIStep), S.intent, Literal("x")))
def plant_meaning_only(g):      # P2 row 4: meaning without a content key or a waiver
    a = first(S.StateAnnotation); g.remove((a, S.references, None))
def plant_enum_class(g):        # Q-2: an enumerated value with a property beyond label and comment
    g.add((S.stateEmpty, S.wireName, Literal("empty")))
def plant_key_extra(g):         # Q-3: a scope rule's key carries a fourth property
    k = sorted(g.objects(None, S.key), key=str)[0]; g.add((k, S.value, Literal("x")))

QD = URIRef(W + "01M610JNAMGQQ2DJENWGA6MWCK")
def plant_demand_untyped(g):    # P2 row 1: a quality demand with no dimension
    g.remove((QD, S.onDimension, None))
def plant_comparator(g):        # P2 row 1: a comparator against the dimension's direction
    g.remove((QD, S.comparator, None)); g.add((QD, S.comparator, S.comparatorAtMost))
def plant_kind(g):              # #102 Q-3: a runtime bound on an inspected dimension
    g.remove((QD, RDF.type, S.ArchitecturalConstraint)); g.add((QD, RDF.type, S.RuntimeBound))
    g.add((QD, S.bound, Literal("x"))); g.add((QD, S.measuredBy, Literal("x")))
def plant_jurisdiction(g):      # P2 row 1: a jurisdiction value that is not a code
    g.remove((QD, S.demandValue, None)); g.add((QD, S.demandValue, Literal("Europe")))

PLANTS = [(plant_demand_untyped, "Rule 1 (§7.3), P2 row 1: a quality demand names one dimension"),
          (plant_comparator, "Rule 1 (§7.3), P2 row 1: the comparator agrees"),
          (plant_kind, "Rule 1 (§7.3), #102 Q-3: a demand's kind agrees"),
          (plant_jurisdiction, "Rule 1 (§7.3), P2 row 1: a data-store jurisdiction value"),
(plant_undeclared, "Rule 1 (§7.3): a Entity carries only"),
          (plant_binding_extra, "Rule 1 (§7.3), Q-3: a scenario's when is a closed node"),
          (plant_value_type, "Rule 1 (§7.3), Q-4: a bound value's datatype"),
          (plant_enum_string, "Rule 1 (§7.3), P2: a system kind is a declared value"),
          (plant_locale, "Rule 1 (§7.3), P2: a locale is a BCP 47"),
          (plant_oracle, "Rule 1 (§7.3), R-9: an oracle pin is a sha256: digest"),
          (plant_intent, "Rule 1 (§7.3), Q-1: intent is an open question"),
          (plant_meaning_only, "Rule 1 (§7.3), P2: a state annotation references a content key"),
          (plant_enum_class, "Rule 1 (§7.3): an enumerated value carries only"),
          (plant_key_extra, "Rule 1 (§7.3), Q-3: a scope rule's key is a closed node")]
for fn, expect in PLANTS:
    g = Graph(); g += FIX; fn(g)
    v, w = validate(g)
    new = w - base_w
    ok(not (v - base_v) and any(m.startswith(expect) for m, _ in new),
       f"plant {fn.__name__[6:]}: caught as a warning ({expect}…), no violation"
       + "".join(f"\n       new violation: {m} ({f})" for m, f in sorted(v - base_v))
       + ("" if any(m.startswith(expect) for m, _ in new) else "".join(f"\n       new warning: {m} ({f})" for m, f in sorted(new)) or "\n       no new warning"))

# ---- 3b. the pull's plants (#81, DDD-dec-141; what.md §3.8), on acme-shop-6.ttl, the example
# with pulls and no warnings. Each plant breaks one check, C1 to C8 and P-6.
SIX = graphs["examples/acme-shop-6.ttl"]
six_v, six_w = results["examples/acme-shop-6.ttl"]
def lab(g, label): return next(s for s in g.subjects(RDFS.label, Literal(label)))
def p6_unanswered_trigger(g):   # C1
    g.remove((lab(g, "customer asks for a refund"), S.answers, None))
def p6_unanswered_pull(g):      # C2
    g.remove((lab(g, "partner shop places an order"), S.answers, None))
def p6_wrong_holder(g):         # C3, subject
    p = lab(g, "a consumer wants to buy"); g.remove((p, S.heldBy, None)); g.add((p, S.heldBy, lab(g, "Staff")))
def p6_wrong_entity(g):         # C3, entity: the pull is about the Customer's claim, not a field of Order
    p = lab(g, "a customer wants part of an order back"); g.remove((p, S.about, None))
    g.add((p, S.about, next(f for f in g.subjects(RDFS.label, Literal("customer_id")) if g.value(f, S.within) == lab(g, "Customer"))))
def p6_unshown_outcome(g):      # C4
    g.remove((lab(g, "refund part of an order"), S.shows, None))
def p6_no_step(g):              # C5: the checkout step offers Refund order instead
    i = lab(g, "place the order"); c = g.value(lab(g, "customer asks for a refund"), S.issues)
    g.remove((i, S.command, None)); g.add((i, S.command, c))
def p6_idle_subject(g):         # C6, subject
    g.remove((lab(g, "All orders"), S.offeredTo, None))
def p6_scope_no_pull(g):        # C6, scope
    p = lab(g, "a partner shop wants to place an order for its customer"); g.remove((p, S.within, None))
    g.add((p, S.within, lab(g, "shop-bff")))
def p6_no_entry(g):             # C7
    t = lab(g, "partner shop places an order"); g.remove((t, S.within, None)); g.add((t, S.within, lab(g, "shop-bff")))
def p6_no_ground(g):            # C8
    g.remove((lab(g, "a consumer wants to buy"), S.arisesFrom, None))
def p6_one_outcome(g):          # P-1, two or more outcomes
    o = sorted(g.subjects(RDFS.label, Literal("refused")))[0]
    g.remove((o, S.within, None)); g.add((o, S.within, lab(g, "shop-bff")))
def p6_flow_no_pull(g):         # P-6
    g.remove((lab(g, "customer places an order"), S.answers, None)); g.remove((lab(g, "partner shop places an order"), S.answers, None))
PULL_PLANTS = [(p6_unanswered_trigger, "Pull (§3.8), C1:"), (p6_unanswered_pull, "Pull (§3.8), C2:"),
               (p6_wrong_holder, "Pull (§3.8), C3: a trigger acts as"), (p6_wrong_entity, "Pull (§3.8), C3: a trigger's command targets"),
               (p6_unshown_outcome, "Pull (§3.8), C4:"), (p6_no_step, "Pull (§3.8), C5:"),
               (p6_idle_subject, "Pull (§3.8), C6: a subject kind"), (p6_scope_no_pull, "Pull (§3.8), C6: a scope"),
               (p6_no_entry, "Pull (§3.8), C7:"), (p6_no_ground, "Pull (§3.8), C8:"),
               (p6_one_outcome, "Pull (§3.8), P-1: a pull has two or more outcomes"), (p6_flow_no_pull, "Pull (§3.8), P-6:")]
for fn, expect in PULL_PLANTS:
    g = Graph(); g += SIX; fn(g)
    v, w = validate(g)
    new = w - six_w
    ok(not (v - six_v) and any(m.startswith(expect) for m, _ in new),
       f"plant {fn.__name__[3:]}: caught as a warning ({expect}…), no violation"
       + "".join(f"\n       new violation: {m} ({f})" for m, f in sorted(v - six_v))
       + ("" if any(m.startswith(expect) for m, _ in new) else "".join(f"\n       new warning: {m} ({f})" for m, f in sorted(new)) or "\n       no new warning"))

# ---- 4. scramble (R-8)
FOR_PEOPLE = [RDFS.label, RDFS.comment, S.purpose, S.definition, S.ubiquitousTerm, S.rationale,
              S.waivedBecause, S.specifiedByReference, S.statement, S.meaning]
for name, g in graphs.items():
    s = Graph(); s += g
    for p in FOR_PEOPLE:
        for subj, obj in list(s.subject_objects(p)):
            if isinstance(obj, Literal): s.remove((subj, p, obj)); s.add((subj, p, Literal("x")))
    ok(validate(s) == results[name], f"scramble: {name}, every for-people literal replaced by \"x\", same results")

for line in report: print(line)
for line in failures: print(line)
print(f"\nedition 2: {'all checks passed' if not failures else f'{len(failures)} failed'}")
sys.exit(1 if failures else 0)
