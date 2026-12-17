"""Read-only local checks for the AGES draft. Run with Python 3.11+ and requirements.txt."""
from collections import Counter
import csv
from pathlib import Path

from rdflib import Graph, Namespace, Literal, RDF, OWL, URIRef, XSD
from rdflib.compare import isomorphic
from owlrl import DeductiveClosure, OWLRL_Semantics
from pyshacl import validate

D = Path(__file__).resolve().parent
A = Namespace("https://s-atlas.example/ages#")
T = Namespace("https://s-atlas.example/test/")
M = Namespace("https://s-atlas.example/ages-plcs#")


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def ttl(*files):
    g = Graph()
    for path in files:
        g.parse(D / path, format="turtle")
    return g


def schema_check():
    sch = Graph().parse(D / "ages.owl", format="xml")
    check(isomorphic(sch, ttl("ages.ttl")), "Ontology serialisations differ")
    check(not list(sch.triples((None, OWL.imports, None))), "Core must stay standalone")
    check(not list(sch.subjects(RDF.type, OWL.NamedIndividual)), "Core includes example data")
    print("Core schema:", len(sch), "triples, equivalent RDF/XML and Turtle")
    return sch


def check_plcs(sch):
    # Parse local triples only. Do not fetch any owl:imports or claim DEX conformance.
    bridge = Graph().parse(D / "plcs/ages-plcs.owl", format="xml")
    imports = {str(t) for t in bridge.objects(None, OWL.imports)}
    check(imports == {"https://s-atlas.example/ages",
                     "http://docs.oasis-open.org/plcs/ns/plcslib/v1.0/data/contexts/OASIS/refdata/plcs-rdl/plcs-rdl-en.owl"},
          "Missing import declaration")
    for p in (OWL.sameAs, OWL.equivalentClass, OWL.equivalentProperty):
        check(not list(bridge.triples((None, p, None))), "Unsupported PLCS identity claim")
    with (D / "plcs/template-map.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    check(len({row["template"] for row in rows}) == len(rows) == 83, "Template list")
    check(Counter(row["status"] for row in rows) == {"candidate": 9, "pending": 74}, "Template status")
    check(len(set(bridge.subjects(RDF.type, M.TemplateReview))) == 83, "Bridge count")
    check(len(query(bridge, "07")) == 9, "Candidate template query")
    for r in rows:
        rec = M["review-" + r["template"]]
        terms = {A[t.removeprefix("ages:")] for t in r["ages_terms"].split()}
        check(bool(terms) == (r["status"] == "candidate"), "Pending mapping has target terms")
        check(terms == set(bridge.objects(rec, M["term"])), "Bridge targets")
        check(all((t, RDF.type, None) in sch for t in terms), "Unknown AGES term")
        check((rec, M.status, Literal(r["status"])) in bridge, "Bridge status")
        check((rec, URIRef("http://www.w3.org/2000/01/rdf-schema#seeAlso"), URIRef(r["source_url"])) in bridge, "Template link")
    print("PLCS register: 83 entries, 9 candidate mappings, 74 pending. External RDL not loaded.")


def run_validation(data, shapes, sch, meta=False):
    passed, _, text = validate(data, shacl_graph=shapes, ont_graph=sch,
                               inference="rdfs", meta_shacl=meta, do_owl_imports=False)
    return passed, text


def query(g, prefix, directory=D):
    path, = (directory / "queries").glob(prefix + "-*.rq")
    return list(g.query(path.read_text(encoding="utf-8")))


def infer(g, sch):
    closure = sch + g
    DeductiveClosure(OWLRL_Semantics).expand(closure)
    check(not list(closure.subjects(RDF.type, OWL.Nothing)), "Inconsistent class membership")
    check(not list(closure.triples((None, URIRef("http://www.daml.org/2002/03/agents/agent-ont#error"), None))),
          "OWL RL diagnostic")
    return closure


def verify_core(quick=False):
    sch = schema_check()
    check_plcs(sch)
    core = ttl("ages.shacl.ttl")
    bench = ttl("tests/transition-fixture.ttl")
    passed, detail = run_validation(bench, core, sch, meta=True)
    check(passed, detail)
    check(len(query(bench, "05")) == 1, "Missing test transition")
    check((T.second, A.hasPriorConfiguration, T.first) in infer(bench, sch), "No derived lineage")
    print("Test bench: one fictional transition and one inferred predecessor")
    if not quick:
        reject_mutations(sch, [
          ("missing authority", bench, core, T.decision, A.decidedBy, None),
          ("missing evidence", bench, core, T.move, A.reliesOn, None),
          ("missing mandate", bench, core, T.person, A.mandate, None),
          ("wider scope", bench, core, T.move, A.applicability, Literal("ALL")),
          ("self transition", bench, core, T.move, A.successor, T.first),
          ("premature effectivity", bench, core, T.move, A.effectiveFrom, Literal("2025-01-01T10:00:00Z", datatype=XSD.dateTime)),
          ("other system", bench, core, T.second, A.configurationOf, T.otherSystem),
        ])
    return sch, core


def reject_mutations(sch, cases):
    for label, src, rules, subject, prop, obj in cases:
        bad = Graph() + src
        check((subject, prop, None) in bad, "Missing test subject " + label)
        bad.remove((subject, prop, None))
        if obj is not None:
            bad.add((subject, prop, obj))
        passed, detail = run_validation(bad, rules, sch)
        check(not passed and "Constraint Violation" in detail, "Mutation undetected: " + label)
        print("Rejected:", label)
    print("All", len(cases), "negative controls rejected.")
