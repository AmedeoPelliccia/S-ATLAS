"""Reproduce the WD05 synthetic payload bytes from a registered asset and selection.

The G1 geometry and historical X21 observations are documented in PAYLOADS.md.
No published operating parameters or production permissions are implied.
"""
import csv
import inspect
import io
import json


def _json(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def _csv(*rows):
    output = io.StringIO(newline="")
    csv.writer(output, lineterminator="\n").writerows(rows)
    return output.getvalue().encode("utf-8")


def _frame():
    # G1 frame.py numbers its bottom and top nodes in pairs, starting at zero.
    stations = zip((0, 31, 66, 100, 132, 161), (70, 65, 59, 53, 48, 42))
    points = [[x, y, 0] for x, h in stations for y in (0, h)]
    bits = format(597, "010b")[::-1]
    rib_h = ["3.8", "5.4", "3.55", "5.15", "3.3", "4.9", "3.05", "4.65", "2.8", "4.4"]
    members = [[f"RAIL-{i:02}", i, i+2, "10", "5"] for i in range(10)]
    members += [[f"POST-{i:02}", i, i+1, "10", "4"] for i in range(0, 12, 2)]
    members += [[f"R{i+1:02}", i, i+(1 if i % 2 else 3), "5", rib_h[i]]
                for i, bit in enumerate(bits) if bit == "1"]
    return dict(model="SYN-FRAME-21-50-G1", layout=597, bits_r01_first=bits,
                axes=["X", "Y", "Z"], unit="mm", points=points,
                member_fields=["id", "node_a", "node_b", "width_mm", "height_mm"],
                members=members, geometry="Planar centreline network, no solid geometry")


def render_step(model):
    """Write a fixed-header STEP wireframe of the synthetic G1 centreline network."""
    if model["unit"] != "mm" or model["layout"] != 597 or model["synthetic"] is not True:
        raise ValueError("Expected the synthetic layout 597 in mm")
    lines = [
        "ISO-10303-21;", "HEADER;",
        "FILE_DESCRIPTION(('Synthetic G1 wireframe for exchange tests only'),'2;1');",
        "FILE_NAME('TB0001.step','2026-12-17T00:00:00',('WD05'),('S-ATLAS'),"
        "'FT0001 r02','G1 synthetic model','EXERCISE ONLY');",
        "FILE_SCHEMA(('AUTOMOTIVE_DESIGN'));", "ENDSEC;", "DATA;",
        "#1=APPLICATION_CONTEXT('automotive design');",
        "#2=APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#1);",
        "#3=PRODUCT_CONTEXT('',#1,'mechanical');",
        "#4=PRODUCT('SIM-2150-597','Synthetic G1 frame','Centreline only',(#3));",
        "#5=PRODUCT_DEFINITION_FORMATION('03','',#4);",
        "#6=PRODUCT_DEFINITION_CONTEXT('part definition',#1,'design');",
        "#7=PRODUCT_DEFINITION('design','',#5,#6);",
        "#8=PRODUCT_DEFINITION_SHAPE('','',#7);",
        "#9=(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.));",
        "#10=(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.));",
        "#11=(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT());",
        "#12=UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-6),#9,'distance_accuracy_value','');",
        "#13=(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#12))"
        " GLOBAL_UNIT_ASSIGNED_CONTEXT((#9,#10,#11)) REPRESENTATION_CONTEXT('','3D'));",
    ]
    for n, xyz in enumerate(model["points"], 20):
        coords = ",".join(f"{value:.1f}" for value in xyz)
        lines.append(f"#{n}=CARTESIAN_POINT('',({coords}));")
    curves = []
    for n, (name, a, b, _, _) in enumerate(model["members"], 100):
        lines.append(f"#{n}=POLYLINE('{name}',(#{20+a},#{20+b}));")
        curves.append(f"#{n}")
    lines.extend([
        "#14=GEOMETRIC_CURVE_SET('G1',(" + ",".join(curves) + "));",
        "#15=GEOMETRICALLY_BOUNDED_WIREFRAME_SHAPE_REPRESENTATION('TB0001',(#14),#13);",
        "#16=SHAPE_DEFINITION_REPRESENTATION(#8,#15);", "ENDSEC;", "END-ISO-10303-21;",
    ])
    return ("\n".join(lines) + "\n").encode("ascii")


def _exporter():
    # Deliver the exact function used by the issuer. Never run a received file on intake.
    src = inspect.getsource(render_step).replace("\r\n", "\n")
    return (src + '''

if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path
    if len(sys.argv) != 3:
        raise SystemExit("python export_step.py TB0001.json new-output.step")
    model = json.loads(Path(sys.argv[1]).read_bytes())
    with Path(sys.argv[2]).open("xb") as output:
        output.write(render_step(model))
''').encode("utf-8")


_INSTALL = dict(msn="004", bracket_serial="BRK-004", station="PACK-01",
                layout=597, series="CUSTOM", request="CR-002", support="CAB-ISO",
                support_part="SUP-L")

_COMFORT = dict(requirement="REQ-COMF-21-50-001", criterion_rev="01",
                sensor="FLOOR-P01-Z", tones_Hz=list(range(45, 76)),
                metric="Unweighted vertical acceleration RMS at each tone",
                force_N_rms="5", amplitude_factor="1.10", upper_limit_m_s2="0.250")

_PREDICTIONS = [
    # Values rounded for the historical extract, not computed from the STEP representation.
    ["CAB-STD", 597, 54, "0.388123", "FAIL", "REJECTED"],
    ["CAB-STD", 682, 45, "0.157451", "PASS", "SELECTED"],
    ["CAB-ISO", 597, 45, "0.201951", "PASS", "SELECTED"],
    ["CAB-ISO", 682, 45, "0.046106", "PASS", "RESERVE"],
]

_RECORDS = {
    "FA0001": dict(system="21-50", item="Cooling pack", function="Carry mounting loads",
                   boundary=["Pack", "Mounting path", "Cabin floor"], selection=None),
    "TA0001": dict(unit="mm", frame_centreline_bounds=[[0, 0], [161, 70]],
                   envelope="Planar concept only", service_clearance="OPEN"),
    "DB0001": _COMFORT,
    "DB0002": dict(model="SYN-FRAME-21-50-G1", axes=["X", "Y"], force_node=11,
                   illustrative_cases_N=[[0, -1250], [560, -720], [-420, 900]],
                   installation_allowables="OPEN", physical_qualification=False),
    "BQ0001": dict(requirement="DB0001@01", analysis="Compare every upper response to limit",
                   physical_evidence="Pending article, test plan approval and calibration",
                   coverage="31 single-frequency evaluations per option"),
    "LU0001": dict(station="PACK-01", position="PACK-01-SUPPORT-B",
                   series="CUSTOM", subject="SUP-L", installation_evidence=None),
    "MB0001": dict(station="PACK-01", occurrence="PACK-01-SUPPORT-B", subject="SUP-L",
                   interface="CAB-ISO", series="CUSTOM", study_msns=["004", "005"],
                   next_higher_assembly="ASSY-2150-02", load_receiver="XBM-5300-02",
                   load_receiver_name="cabin floor crossbeam",
                   product_record="SIM-PLM-2150-B@01", stress_record="SIM-STRESS-2150-B@01",
                   scope="COOLING_PACK_SUPPORT_LOADS", installation_substantiation="OPEN"),
    "RB0001": dict(hazard="Loss of restraint", consequence="Uncontrolled pack motion",
                   action="Review interfaces and protection", finding="OPEN"),
    "TB0001": _frame(),
    "FT0001": dict(source="export_step.py", input="TB0001.json", output="TB0001.step",
                   runtime="Python 3.9+ standard library", dependencies=[],
                   encoding="ASCII", units="mm", output_scope="Centreline polylines only"),
    "BH0001": dict(baseline="PACK-REF-00", stack="STACK-L",
                   changes=[["MOD-2150-L1", "SIM-2150-BASE", "SIM-2150-597"],
                            ["MOD-2150-L2", "SUP-BASE", "SUP-L"]],
                   studies=[["CR-001", "CAB-STD"], ["CR-002", "CAB-ISO"]]),
    "DA0001": dict(source="SYN-FRAME-21-50-G1", density_g_mm3="0.0027",
                   elastic_modulus_MPa="70000", temperature_range_C=None, qualified=False),
    "DB0003": dict(geometry="TB0001@03", material="DA0001@01",
                   idealisation="Planar Euler-Bernoulli frame", loads="DB0002@01",
                   restrained_nodes=[0, 1], installed_structure_verified=False),
    "DD0001": dict(source="X21 historical predictions", model="VIB-2DOF-21-50@01",
                   requirement="DB0001@01", sensor="FLOOR-P01-Z", measured=False,
                   fields=["interface", "layout", "governing_Hz", "upper_m_s2", "screen", "rank"],
                   observations=_PREDICTIONS),
    "DD0002": dict(rule="Minimum bracket mass among feasible candidates", results="DD0001@01",
                   bracket_mass_g={"597": "155.689", "682": "162.631"},
                   selected={"CAB-STD": 682, "CAB-ISO": 597},
                   rejected={"CAB-STD": [597]}, reserve={"CAB-ISO": [682]}),
    "DC0001": dict(plan="BQ0001@01", check=["Verify sensor and units", "Check 31 tones",
                   "Compare each upper estimate with DB0001"], use="Evidence review only"),
    "WT0001": dict(procedure="DC0001@01", status="NOT_RUN", calibration=None,
                   physical_article=None, observations=[]),
    "QC0001": dict(screen="PASS", requirement="DB0001@01", layout=597,
                   interface="CAB-ISO", upper_m_s2="0.201951", measured_evidence="OPEN",
                   source="DD0001@01", test_record="WT0001@01"),
    "QC0002": dict(claim="Synthetic comfort screen", review="QC0001@01",
                   finding="Physical verification outstanding", compliance_closed=False),
    "BH0002": dict(**_INSTALL, decision="SIMULATION_ONLY", publication_release=False,
                   manufacturing_release=False, evidence=["QC0002@01", "BH0001@02", "MB0001@02"],
                   limitations=["One synthetic installation", "Physical verification open"]),
    "TC0001": dict(source="TB0001@03", view="G1 frame centreline",
                   datum_nodes=[0, 1], fabrication_tolerances=None, production_ready=False),
    "PA0001": dict(properties="DA0001@01", allocation="Synthetic lot LOT-004",
                   net_study_mass_g="155.689", qualified_feedstock_quantity=None),
    "DC0002": dict(route="SIM-ROUTE-01", required=["BH0002@01", "TC0001@01", "PA0001@01"],
                   steps=["Check scope", "Record mock lot", "Request inspection"],
                   manufacturing_release=False),
    "TL0001": dict(station="PACK-01", bracket="SIM-2150-597", support="SUP-L",
                   parent="ASSY-2150-02", drawing="TC0001@01", interface="MB0001@02"),
    "DC0003": dict(task="SIM-FAL-01", scope=_INSTALL, prerequisites=["BH0002@01", "TL0001@01",
                   "QE0001@01"], use="Mock station reconciliation only"),
    "BQ0002": dict(drawing="TC0001@01", checks=["Bracket identity", "Material reference",
                   "Geometry revision"], responsible="Production quality", acceptance="OPEN"),
    "WT0002": dict(serial="BRK-004", lot="LOT-004", route="SIM-ROUTE-01",
                   material="PA0001@01", state="SIMULATED"),
    "QC0003": dict(serial="BRK-004", drawing="TC0001@01", plan="BQ0002@01",
                   status="IDENTITY_MATCH", measurements=[]),
    "QE0001": dict(serial="BRK-004", inspection="QC0003@01",
                   status="SIMULATION_ONLY", conformity_release=False),
    "WT0003": dict(**_INSTALL, task="SIM-FAL-01", occurrence="PACK-01-SUPPORT-B",
                   record="SIMULATED_INSTALLATION"),
    "QC0004": dict(**_INSTALL, basis=["WT0003@01", "PB0002@01", "DC0003@01", "BH0002@01"],
                   outcome="RECORDS_MATCH", physical_check=False),
    "QE0002": dict(**_INSTALL, check="QC0004@01", status="SIMULATION_ONLY",
                   exception="Physical checks outstanding", aircraft_approval=False),
    "BH0003": dict(**_INSTALL, intake="REVIEW_ONLY", publication_release=False,
                   sources=["PB0002@01", "WT0003@01", "BH0002@01", "MB0001@02"],
                   affected_claim="Name the load receiver separately from the assembly parent"),
}


def files_for(asset, row):
    """Return identical bytes for repeated uses of a given KAM revision and selection."""
    key = asset["kamc"]
    rev = asset["rev"]
    code = key.rsplit("-", 1)[-1]
    if (row["kamc"], row["rev"]) != (key, rev):
        raise ValueError("Asset and binding differ")
    if code == "PB0001":
        interface = row["note"]
        if interface not in {"CAB-STD", "CAB-ISO"}:
            raise ValueError("Missing or unknown cabin selection")
        return {"PB0001.csv": _csv(
            ["kamc", "rev", "kind", "part", "quantity", "interface", "synthetic"],
            [key, rev, "bracket", "SIM-2150-597", 1, interface, "true"],
            [key, rev, "support", "SUP-L", 1, interface, "true"])}
    if code == "PB0002":
        return {"PB0002.csv": _csv(
            ["kamc", "rev", "msn", "station", "part", "serial", "quantity", "interface", "synthetic"],
            [key, rev, "004", "PACK-01", "SIM-2150-597", "BRK-004", 1, "CAB-ISO", "true"],
            [key, rev, "004", "PACK-01", "SUP-L", "", 1, "CAB-ISO", "true"])}
    record = dict(kamc=key, rev=rev, synthetic=True, **_RECORDS[code])
    files = {code + ".json": _json(record)}
    if code == "TB0001":
        files["TB0001.step"] = render_step(record)
    if code == "FT0001":
        files["export_step.py"] = _exporter()
    return files
