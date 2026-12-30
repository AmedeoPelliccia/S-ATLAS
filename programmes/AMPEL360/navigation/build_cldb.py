"""Read-only projection of the G1 CLDB and conditional Pareto studies."""
import csv
import hashlib
import json
from pathlib import Path


CLDB = "demonstrators/cldb"
REPORTS = f"{CLDB}/reports"
ASSESSMENTS = f"{REPORTS}/assessments.csv"
WINDOWS = "experiments/21-50-windows/derived"
STATUS = {"pareto": "On the front", "dominated": "Dominated", "reject": "Rejected"}
REASON = {"displacement": "tip deflection", "nominal_stress": "nominal stress", "access": "access"}


def _num(value, places=3):
    return f"{float(value):.{places}f}"


def _table(headers, rows):
    def line(cells):
        return "| " + " | ".join(map(str, cells)) + " |"

    return "\n".join([line(headers), line(["---"] * len(headers)), *map(line, rows)])


def _interval(window):
    if window["pareto_somewhere"] == "0":
        return "No interval"
    start = "[" if window["lower_closed"] == "1" else "("
    end = "]" if window["upper_closed"] == "1" else ")"
    lo = window["lower_bound"]
    hi = window["upper_bound"]
    return f"`{start}{lo}, {hi}{end}`"


def _window_text(w):
    if not w:
        return ("Scenario A already excludes this layout. Under the same constraints, increasing all loads "
                "proportionally cannot make it feasible. The revised limit in B requires a separate assessment.")
    text = [f"**Pareto interval** · {_interval(w)}. Number of layouts that dominate this candidate in A · {w['dominators_A']}."]
    if w["last_blockers"]:
        blockers = ", ".join(w["last_blockers"].split())
        if w["pareto_somewhere"] == "1":
            text.append(f"Layout {blockers} is the last to dominate the candidate. It remains feasible "
                        "at the lower bound. The candidate joins the front only above that bound.")
        else:
            text.append(f"Layout {blockers} dominates this candidate wherever the candidate is feasible in the study range.")
    text.append("The interval applies to load factors λ from 1 to 1.15 under the constraints of A. "
                "Square brackets indicate inclusive bounds.")
    return " ".join(text)


def _layout_body(rows, window, plan):
    a = rows["A"]
    bits = json.loads(a["definition"])["ribs_R01_first"]
    ribs = ", ".join(f"R{i:02}" for i, bit in enumerate(bits, 1) if bit == "1")
    outcomes = []
    for case, r in rows.items():
        limit = plan[case]["tip_mm"]
        reasons = ", ".join(REASON[k] for k in json.loads(r["reasons"])) or "—"
        outcomes.append([case, STATUS[r["verdict"]], _num(r["tip_mm"], 8),
                         _num(limit - float(r["tip_mm"]), 8), _num(r["stress_mpa"], 5),
                         r["obstructed"], reasons])
    table = _table(["Case", "Result", "Tip deflection (mm)", "Margin (mm)", "Nominal stress (MPa)",
                    "Blocked openings", "Violated constraints"], outcomes)
    return (f"### G1 layout\n\n`{bits}` from R01 to R10. Ribs present · {ribs or 'none'}. "
            f"Mass **{_num(a['mass_g'])} g**. Cost index **{_num(a['cost_index'])}**.\n\n"
            f"### Responses and assessments\n\n{table}\n\n"
            "The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. "
            "C increases the loads in A by 15%. This synthetic static study confers no product approval.\n\n"
            f"### Proportional loading\n\n{_window_text(window)}\n\n"
            "### SHA-256 hashes of the responses\n\n"
            f"- A and B · `{a['digest']}`\n- C · `{rows['C']['digest']}`")


def build(root):
    """Return navigation nodes and directed edges without changing the source files."""
    root = Path(root)
    nodes, edges = [], []

    def data(source):
        return json.loads((root / source).read_text(encoding="utf-8-sig"))

    def records(source):
        with (root / source).open(encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))

    def add(key, kind, title, summary, body, source):
        nodes.append(dict(id=key, type=kind, title=title, summary=summary, body=body,
                          source=source, sns="21-50", msns=[]))

    def connect(start, end, label):
        edges.append({"from": start, "to": end, "label": label})

    # Do not silently mix an updated assessment export with the older interval study.
    study = data(f"{WINDOWS}/summary.json")
    if hashlib.sha256((root / ASSESSMENTS).read_bytes()).hexdigest() != study["inputs"]["assessments.csv"]:
        raise ValueError("G1: assessments.csv differs from the interval study input")
    cases = "ABC"
    plan = data(f"{CLDB}/evidence/plan.json")["scenarios"]
    stats = {r["scenario"]: r for r in data(f"{REPORTS}/summary.json")["scenarios"]}
    rows = {i: {} for i in range(1024)}
    for r in records(ASSESSMENTS):
        group = rows[int(r["candidate_id"])]
        if r["scenario"] in group:
            raise ValueError("G1: duplicate assessment")
        group[r["scenario"]] = r
    if any(set(group) != set(cases) for group in rows.values()):
        raise ValueError("G1: incomplete scenario coverage")
    windows = {int(w["id"]): w for w in records(f"{WINDOWS}/windows.csv")}
    if set(windows) != {i for i, group in rows.items() if group["A"]["verdict"] != "reject"}:
        raise ValueError("G1: windows must cover exactly the feasible designs in A")
    fronts = {case: sorted((i for i in rows if rows[i][case]["verdict"] == "pareto"),
                           key=lambda i: float(rows[i][case]["mass_g"])) for case in cases}

    counts = study["counts"]
    family_table = _table(
        ["Case", "Load factor λ", "Deflection limit (mm)", "Feasible", "On the front", "Minimum mass (g)"],
        [[s, _num(plan[s]["load_factor"]), _num(plan[s]["tip_mm"]), stats[s]["feasible"],
          len(fronts[s]), _num(rows[fronts[s][0]][s]["mass_g"])] for s in cases])
    add("FAMILY-G1", "family", "G1 · Cooling pack bracket",
        "Ten optional ribs, 1,024 layouts and 3,072 static assessments.",
        "### How to read a layout\n\n"
        "The leftmost bit represents R01 and has a weight of 1. The last bit represents R10 and has a weight of 512. "
        "The layout ID is the sum of the bit weights for the ribs present.\n\n"
        f"### Independent scenarios based on A\n\n{family_table}\n\n"
        "The study minimises mass and cost index across all feasible layouts. "
        "A layout dominates another if it improves at least one objective without worsening any other.\n\n"
        "### What an endpoint comparison misses\n\n"
        f"Between A and C, {counts['union']} layouts reach the Pareto front. "
        f"Of these, {counts['interior_only']} appear only at intermediate loads. "
        f"Of the feasible layouts in A, {counts['no_window_feasible_A']} never reach the front in this study. "
        "The linear model uses the same population, objectives and constraints as A to calculate these intervals. "
        "B changes a constraint and requires a separate assessment. "
        "The results apply to the synthetic G1 model. They do not qualify a bracket for flight.",
        f"{CLDB}/README.md")
    for start, end, verb in [
        ("CLDB", "FAMILY-G1", "retains"), ("AGES", "FAMILY-G1", "reassesses"),
        ("SNS-21-50", "FAMILY-G1", "includes"), ("FAMILY-G1", "REPORT-CLDB", "refers to"),
        ("FAMILY-G1", "REPORT-AGES", "refers to"), ("FAMILY-G1", "REPORT-WINDOWS", "refers to"),
        ("QAOA", "FAMILY-G1", "explores"), ("X21", "LAYOUT-597", "compares"),
        ("X21", "LAYOUT-682", "compares")]:
        connect(start, end, verb)

    titles = {"A": "Reference", "B": "Higher deflection limit", "C": "15% higher loads"}
    explanations = {
        "A": "The first calculation establishes the baseline for two independent changes.",
        "B": "B reuses the physical responses from A. The revised limit makes layout 341 feasible.",
        "C": "C recalculates all responses. All 19 layouts on the original Pareto front now fail. "
             "Five previously dominated alternatives form the new front."}
    for s in cases:
        key, p, stat = f"SCENARIO-{s}", plan[s], stats[s]
        front = fronts[s]
        if len(front) != stat["front"]:
            raise ValueError(f"G1: inconsistent front count for {s}")
        table = _table(["Layout", "Mass (g)", "Cost index", "Tip deflection (mm)", "Nominal stress (MPa)"],
                       [[i, _num(r["mass_g"]), _num(r["cost_index"]), _num(r["tip_mm"], 8),
                         _num(r["stress_mpa"], 5)] for i in front for r in [rows[i][s]]])
        add(key, "scenario", f"Scenario {s} · {titles[s]}",
            f"{stat['feasible']} feasible layouts, {len(front)} on the front. Layout {front[0]} is the lightest.",
            f"### Conditions\n\n{explanations[s]}\n\n"
            f"Load factor λ **{_num(p['load_factor'])}**, tip deflection ≤ **{_num(p['tip_mm'])} mm**, "
            f"nominal stress ≤ **{p['stress_MPa']} MPa**, no blocked openings. "
            f"Of the {stat['assessed']:,} layouts assessed, {stat['rejected']:,} fail the constraints and {stat['dominated']:,} are dominated.\n\n"
            f"### Pareto front in ascending order of mass\n\n{table}\n\n"
            f"Operation `{stat['execution']}` · Result `{stat['outcome']}`. "
            "The assessment grants no configuration approval.",
            f"{CLDB}/events/{s}.json")
        connect("FAMILY-G1", key, "assesses")
        if s != "A":
            connect(key, "SCENARIO-A", "varies from")
        for i in front:
            connect(key, f"LAYOUT-{i}", "includes on the front")

    for i, group in rows.items():
        key = f"LAYOUT-{i}"
        w = windows.get(i)
        if group["A"]["digest"] != group["B"]["digest"] or (w and w["parent_digest"] != group["A"]["digest"]):
            raise ValueError(f"G1: inconsistent physical response for {i}")
        summary = " · ".join(f"{s} {STATUS[group[s]['verdict']].lower()}" for s in cases)
        add(key, "layout", f"Bracket {i} · G1", summary, _layout_body(group, w, plan), ASSESSMENTS)
        connect(key, "FAMILY-G1", "belongs to")
        if w:
            for blocker in w["last_blockers"].split():
                connect(key, f"LAYOUT-{blocker}", "has as its last dominating layout")

    add("REVIEW-341", "review", "341 · Revisiting a decision when the limit changes",
        "The same physical response leads to two different verdicts.",
        "### From A to B\n\n"
        f"The tip deflection of layout 341 is **{_num(rows[341]['A']['tip_mm'], 8)} mm**. "
        "It exceeds the 0.550 mm limit in A. With the 0.650 mm limit in B, "
        "layout 341 becomes the lightest feasible design. "
        "Retaining only the feasible layouts from A would exclude it from the review.\n\n"
        "Proposal B awaits review. The change in limit is an experimental assumption.",
        f"{REPORTS}/proposal_B.json")
    connect("REVIEW-341", "LAYOUT-341", "reassesses")
    connect("REVIEW-341", "SCENARIO-B", "reconstructs")
    sweep = {r["factor"]: r for r in records(f"{WINDOWS}/sweep.csv")}
    for entering, leaving, before, after, note in [
        (405, 597, "1.002", "1.003",
         "Layout 597 exceeds the deflection limit. In the separate test D, the same replacement occurs "
         "when 597 is removed from the population without changing the loads."),
        (921, 933, "1.146", "1.147",
         "A search restricted to a Hamming distance of two or less from the front in A misses layout 921. "
         "The full comparison recovers it when layout 933 leaves the front.")]:
        key = f"REVIEW-{entering}"
        w = windows[entering]
        table = _table(["λ", "Feasible", "On the front", f"Bracket {leaving}", f"Bracket {entering}"],
                       [[f, sweep[f]["feasible"], sweep[f]["pareto"],
                         *["On the front" if str(i) in sweep[f]["ids"].split() else "Off the front"
                           for i in (leaving, entering)]] for f in (before, after)])
        add(key, "review", f"{leaving} → {entering} · Change in Pareto front membership",
            f"In A, {w['dominators_A']} layouts dominate {entering}. Layout {leaving} is the last of these to leave."
            if w["dominators_A"] != "1" else f"Layout {leaving} is the only one that dominates {entering} in A.",
            f"### Two closely spaced load factors\n\n{table}\n\n{note}\n\n"
            f"### Interval for layout {entering}\n\n{_window_text(w)}\n\n"
            "This comparison illustrates when to reopen the analysis. It records no product decision.",
            f"{WINDOWS}/sweep.csv")
        connect(key, f"LAYOUT-{entering}", "reassesses")
        connect(key, f"LAYOUT-{leaving}", "compares")
        connect(key, "REPORT-WINDOWS", "refers to")
    for number in (341, 405, 921):
        connect("FAMILY-G1", f"REVIEW-{number}", "illustrates")
    return nodes, edges
