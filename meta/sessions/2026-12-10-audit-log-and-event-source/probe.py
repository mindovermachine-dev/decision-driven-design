"""Probe for #94: what the What (edition 1) names that an audit entry points to.

Reads applications/sdlc/what/ontology.ttl and applications/sdlc/what/examples/acme-shop.ttl and
changes neither. Turtle is read by statement, not parsed as RDF: rdflib is not installed in the
session's container, and the two files keep one subject per statement.

Run from the repository root:  python3 meta/sessions/2026-12-10-audit-log-and-event-source/probe.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ONT = (ROOT / "applications/sdlc/what/ontology.ttl").read_text()
ACME = (ROOT / "applications/sdlc/what/examples/acme-shop.ttl").read_text()


def statements(ttl):
    """Split Turtle into top-level statements (subject ... ' .' at line end)."""
    body = "\n".join(l for l in ttl.splitlines() if not l.lstrip().startswith(("#", "@prefix")))
    return [s.strip() for s in re.split(r"\s\.\s*\n", body) if s.strip()]


def subj(st):
    return st.split()[0]


def label(st):
    m = re.search(r'rdfs:label "([^"]+)"', st)
    return m.group(1) if m else subj(st)


def objs(st, pred):
    m = re.search(re.escape(pred) + r"\s+([^;]+?)\s*(;|$)", st, re.S)
    return [o.strip() for o in m.group(1).split(",")] if m else []


ont = statements(ONT)
acme = statements(ACME)
by_id = {subj(s): s for s in acme}
out = []

# 1. Ruling 6: does any property connect an Event to a subject kind?
on_event = [subj(s) for s in ont if re.search(r"rdfs:domain\s+sdlc:Event\b", s)]
to_subject = [subj(s) for s in ont if re.search(r"rdfs:range\s+sdlc:SubjectKind\b", s)]
out.append(f"1. properties with domain sdlc:Event: {on_event or 'none'}")
out.append(f"   properties with range sdlc:SubjectKind: {to_subject}")
for p in to_subject:
    st = next(s for s in ont if subj(s) == p)
    dom = re.search(r"rdfs:domain\s+(\S+)", st)
    out.append(f"     {p}: domain {dom.group(1) if dom else 'none'}")

# 2. Is there a cancel? The UI steps, their interactions, and what each points to.
cmds = [label(s) for s in acme if " a sdlc:Command" in s]
out.append(f"2. commands: {cmds}; any 'cancel': {any('cancel' in c.lower() for c in cmds)}")
for s in acme:
    if " a sdlc:UIStep" in s:
        sid = subj(s)
        out.append(f"   UI step {label(s)!r}, offered to "
                   f"{[label(by_id[o]) for o in objs(s, 'sdlc:offeredTo')]}")
        for i in acme:
            if " a sdlc:Interaction" in i and objs(i, "sdlc:within") == [sid]:
                aio = objs(i, "sdlc:typedAs")[0]
                for pred in ("sdlc:projection", "sdlc:command", "sdlc:field"):
                    for o in objs(i, pred):
                        out.append(f"     {label(i)!r} ({aio}) -> {pred} {label(by_id[o])!r}")

# 3. The scope rules on each View that a UI step shows, and the claims they read.
shown = {o for s in acme if " a sdlc:Interaction" in s for o in objs(s, "sdlc:projection")}
for v in sorted(shown):
    out.append(f"3. View {label(by_id[v])!r} folds events "
               f"{[label(by_id[e]) for e in objs(by_id[v], 'sdlc:projects')]}")
    for r in acme:
        if " a sdlc:ScopeRule" in r and objs(r, "sdlc:within") == [v]:
            claims = re.findall(r"sdlc:claim\s+(\S+)", r)
            out.append(f"   scope rule {label(r)!r}: reads claims "
                       f"{[label(by_id[c]) + ' of ' + label(by_id[objs(by_id[c], 'sdlc:within')[0]]) for c in claims] or 'none'}")

print("\n".join(out))
sys.exit(0)
