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


if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path
    if len(sys.argv) != 3:
        raise SystemExit("python export_step.py TB0001.json new-output.step")
    model = json.loads(Path(sys.argv[1]).read_bytes())
    with Path(sys.argv[2]).open("xb") as output:
        output.write(render_step(model))
