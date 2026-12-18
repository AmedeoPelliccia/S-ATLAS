"""Check the AGES core and its synthetic 21-50 projection without resolving imports."""
from argparse import ArgumentParser
from collections import Counter
from contextlib import closing
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
import sys

from rdflib import Graph, Namespace, Literal, RDF, OWL
from rdflib.compare import isomorphic

D = Path(__file__).resolve().parent
CORE = D.parents[3] / "System-of-Systems/AGES-OWL"
sys.path[:0] = [str(CORE), str(CORE.parent / "Lifecycle-Business-Rules")]
try:
    from ages_validation import (A, check, infer, query, reject_mutations, run_validation,
                                 ttl, verify_core)
    from engine07 import Profile, canonical, digest, parse
finally:
    del sys.path[:2]

E = Namespace("https://s-atlas.example/21-50/")


def check_cldb(source):
    """Match the extract to the retained CLDB instead of trusting the projection alone."""
    db = D.parent / "cldb/CLDB_21-50_v0.1.0.sqlite"
    check(source["file"] == db.name and source["sha256"] == sha256(db.read_bytes()).hexdigest(),
          "CLDB source mismatch")
    with closing(sqlite3.connect(db.as_uri() + "?mode=ro&immutable=1", uri=True)) as cx:
        cx.row_factory = sqlite3.Row
        proposals = [dict(p) for p in cx.execute("SELECT * FROM proposal ORDER BY scenario")]
        active = [dict(a) for a in cx.execute("SELECT * FROM reactivated ORDER BY scenario, candidate_id")]
        check(proposals == source["proposals"] and active == source["reactivated"], "CLDB projection")
        rows = []
        for a in active:
            for scenario in (a["parent"], a["scenario"]):
                rows.extend(dict(r) for r in cx.execute(
                    "SELECT * FROM trace WHERE scope_id=? AND scenario=? AND candidate_id=?",
                    (a["scope_id"], scenario, a["candidate_id"])))
        check(rows == source["trace"], "CLDB trace mismatch")


def check_wd05(wd):
    """Match the four files and disposition metadata. Signature checks belong to WD05."""
    evidence = D.parent / "wd05-21-50/evidence"
    for key, number in (("DD0001", 14), ("DB0001", 15), ("DD0002", 16), ("BH0002", 41)):
        tcn = f"TCN-AMPEL360-{number:010}"
        raw = (evidence / "payloads" / tcn / (key + ".json")).read_bytes()
        check(wd[key]["tcn"] == tcn and sha256(raw).hexdigest() == wd[key]["sha256"], key + " digest")
        check(json.loads(raw) == wd[key]["payload"], key + " content")
    body = json.loads((evidence / "disposition/BH0002.json").read_bytes())["body"]
    expected = {key: body[key] for key in ("signer", "timestamp", "record_sha256")}
    check(wd["disposition_source"] == expected and body["record_sha256"] == wd["BH0002"]["sha256"],
          "Disposition mismatch")


def check_runs(g):
    """Reproduce the two LB-006 checks on the same recorded inputs."""
    wd07 = D.parent / "wd07-21-50"
    report = parse((wd07 / "report07.json").read_bytes())
    impact = parse((wd07 / "impact07.json").read_bytes())
    check(impact["baseline_report"] == report["report_sha256"], "WD07 report reference")
    event, = (r for r in report["records"] if r["event"] == "EVT-2150-001")
    check(event["evidence_sha256"] == digest({k: v for k, v in event.items() if k != "evidence_sha256"}),
          "Changed source event")
    for run, policy, pin in (
        (E["check001-prior"], (wd07 / "lbrex.json").read_bytes(), report["policy_sha256"]),
        (E["check001-proposed"], canonical(impact["proposed_profile"]), impact["next_profile_sha256"]),
    ):
        state, checks = Profile(policy, pin).evaluate(event["gate"].split(" + "), event["facts"])
        rule, = (r for r in checks if r["id"] == "LB-006")
        revision = g.value(run, A.evaluatedRule, any=False)
        check(str(g.value(run, A.sourceEvidenceDigest)) == event["evidence_sha256"], "Stale rule evidence")
        check(str(g.value(revision, A.policyDigest)) == pin and
              str(g.value(revision, A.ruleIssue)) == rule["revision"], "Policy mismatch")
        check(str(g.value(run, A.checkOutcome)) == state == rule["state"], "Wrong outcome")
        check(rule["failed"] == [["all_same", "bom_interfaces", "interface"]], "Interface finding")
        missing = [str(g.value(f, A.findingDetail)) for f in g.objects(run, A.hasFinding)
                   if str(g.value(f, A.findingKind)) == "MISSING"]
        check(missing == rule["missing"], "Stale missing-evidence finding")
    print("WD07: both LB-006 projections agree with the recorded input and replayed checks")


def evidence_check(g):
    source = json.loads((D / "fixtures/cldb-extract.json").read_bytes())
    check_cldb(source)
    for z in source["trace"]:
        r = E["assessment-" + z["scenario"] + "-" + str(z["candidate_id"])]
        ctx = g.value(r, A.inContext, any=False)
        response = g.value(r, A.reliesOn, any=False)
        crit = g.value(ctx, A.appliesCriterion, any=False)
        check(str(g.value(r, A.outcome)) == z["verdict"], "Wrong outcome for " + str(r))
        check(str(g.value(response, A.digest)) == z["digest"], "Wrong response digest")
        check(g.value(response, A.value).toPython() == json.loads(z["measures"], parse_float=Decimal)["tip"], "Wrong tip")
        check(g.value(crit, A.upperLimit).toPython() == json.loads(z["criteria"], parse_float=Decimal)["tip_mm"], "Wrong limit")
    check(len(source["trace"]) == 12, "Invalid source extract")
    wd = json.loads((D / "fixtures/wd05-extract.json").read_bytes())
    check_wd05(wd)
    for key in ["DD0001", "DD0002", "DB0001", "BH0002"]:
        rec = E[key + "-r01"]
        check((rec, A.digest, Literal(wd[key]["sha256"])) in g, "Unbound asset digest")
        check((E[wd[key]["tcn"]], A.bindsRevision, rec) in g, "Unbound source revision")
    bh = wd["BH0002"]["payload"]
    check(bh["decision"] == "SIMULATION_ONLY" and (E.BH0002, RDF.type, A.SimulationDisposition) in g,
          "Unexpected authority scope")
    check("MSN" + bh["msn"] in str(g.value(E.BH0002, A.applicability)), "Effectivity mismatch")
    for context, layout, hz, val, verdict, rank in wd["DD0001"]["payload"]["observations"]:
        if layout == 597:
            s = E["study-597-" + context]
            check(str(g.value(s, A.outcome)) == verdict and str(g.value(s, A.ranking)) == rank, "Misstated ranking")
            rec = g.value(s, A.reliesOn)
            check(g.value(rec, A.value).toPython() == Decimal(val) and
                  g.value(rec, A.frequencyHz).toPython() == Decimal(hz), "Misstated response")
    print("Evidence projections: 12 static assessments and 2 contextual predictions checked")


def main(quick):
    sch, core = verify_core(quick=quick)
    check(not any(str(v).startswith(str(E)) for t in sch for v in t), "Programme terms in core")
    data = ttl(*sorted((D / "examples").glob("*.ttl")))
    demo = Graph().parse(D / "ages-21-50.owl", format="xml")
    check(not list(demo.triples((None, OWL.imports, None))), "Unexpected dependency in standalone demo")
    check(set(demo.subjects(RDF.type, OWL.NamedIndividual)) == set(data.subjects(RDF.type, None)),
          "Different individuals in standalone demo")
    for snapshot in (demo, sch + data):
        body = Graph() + snapshot
        for ontology in list(body.subjects(RDF.type, OWL.Ontology)):
            body.remove((ontology, None, None))
        body.remove((None, RDF.type, OWL.NamedIndividual))
        if snapshot is demo:
            demo_body = body
        else:
            check(isomorphic(demo_body, body), "Combined ontology differs from component files")
    check(len(set(demo.subjects(RDF.type, OWL.NamedIndividual))) == 105, "Example count")
    print("Combined ontology: 105 example individuals. No test-bench records or external imports.")
    shapes = ttl("ages.shacl.ttl", D / "tests/checks.ttl", "tests/exchange.ttl")
    passed, detail = run_validation(data, shapes, sch, meta=True)
    check(passed, detail)
    print("SHACL: conformance of the 21-50 example confirmed")
    evidence_check(data)
    check_runs(data)
    six = query(data, "01", D)
    check(len(six) == 6 and Counter(str(t.method) for t in six) == {"REUSE": 1, "SOLVE": 5}, "Reactivations")
    observations = query(data, "02", D)
    check(len(observations) == 2 and all(str(r.receipt) == "ACCEPTED" for r in observations), "Receipt")
    check({str(r.context): r.margin.toPython() for r in observations} ==
          {"CAB-STD": Decimal("-0.138123"), "CAB-ISO": Decimal("0.048049")}, "Margins")
    transfers = query(data, "03", D)
    check(len(transfers) == 4 and len({r.tcn for r in transfers}) == 4, "Expected four transfer bindings")
    findings = query(data, "04", D)
    check(len(findings) == 2 and all(str(r.outcome) == "HOLD" for r in findings) and
          sum(str(r.missing) == "bom_review_ref" for r in findings) == 1, "Evidence diagnostics")
    check(len(query(data, "05")) == 0, "History split")
    check(not query(data, "06", D), "Inferred links were asserted")
    closure = infer(data, sch)
    check(not any(list(closure.subjects(RDF.type, k)) for k in
                  (A.Ratification, A.AuthorisedTransition, A.RatifiedConfiguration)), "Unauthorised ratification")
    six_derived = query(closure, "06", D)
    check(len(six_derived) == 6 and all(int(t.contexts) == 2 for t in six_derived), "Inferred subjects")
    print("SPARQL: 6 reactivations, 2 predictions, 4 transfers, 2 rule runs, 0 aircraft transitions, 6 inferred candidates")
    if quick:
        return
    reject_mutations(sch, [
        ("autonomous write", data, core, E["review-B"], A.writeBack, Literal(True)),
        ("unrelated alternative", data, core, E["assessment-B-341"], A.revisits, E["assessment-A-869"]),
        ("illegal reuse", data, core, E["assessment-C-869"], A.method, Literal("REUSE")),
        ("CLDB as source", data, core, E["BH0002-r01"], A.heldBy, E.CLDB),
        ("simulation release", data, core, E.BH0002, A.manufacturingRelease, Literal(True)),
        ("forgotten cause", data, shapes, E["missing-review"], A.findingDetail, None),
        ("duplicate TCN", data, shapes, E["TCN-AMPEL360-0000000041"], A.tcn, Literal("TCN-AMPEL360-0000000051")),
    ])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="Skip deliberate mutations")
    main(quick=parser.parse_args().quick)
