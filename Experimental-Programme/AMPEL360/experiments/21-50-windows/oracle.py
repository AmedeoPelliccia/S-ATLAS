"""Independent check of the AGES-21-50-001 synthetic planar frame.

No imported study code or numeric libraries. Forces in N, lengths in mm,
stresses in MPa and mass in g. This is a consistency check, not qualification.
"""
import json
import math
from pathlib import Path


def _require(ok, message):
    if not ok:
        raise ValueError(message)


def _member(nodes, i, j, width, depth, model):
    dx, dy = (b - a for a, b in zip(nodes[i], nodes[j]))
    length = math.hypot(dx, dy)
    _require(min(length, width, depth) > 0, "Degenerate member")
    c, s = dx / length, dy / length
    scale = model["E_MPa"] / length
    area = width * depth
    inertia = width * depth ** 3 / 12
    mass = area * length * model["rho_g_mm3"]

    # Three independent strain modes. If r1 and r2 are the end rotations
    # relative to the chord, twice the flexural energy is
    # EI/L * (3*(r1 + r2)**2 + (r1 - r2)**2).
    stretch = (-c, -s, 0, c, s, 0)
    together = (-2*s/length, 2*c/length, 1, 2*s/length, -2*c/length, 1)
    opposite = (0, 0, 1, 0, 0, -1)
    # Negative indices represent the clamped first station.
    dofs = [3*(node-2) + k for node in (i, j) for k in range(3)]
    terms = []
    for mode, coefficient in ((stretch, area), (together, 3*inertia), (opposite, inertia)):
        nz = [(d, v) for d, v in zip(dofs, mode) if d >= 0 and v]
        for a, x in nz:
            for b, y in nz:
                if a >= b:
                    terms.append((a, b, scale * coefficient * x * y))

    def peak(displacements):
        x1, y1, t1, x2, y2, t2 = (displacements[d] if d >= 0 else 0 for d in dofs)
        extension = c*(x2-x1) + s*(y2-y1)
        chord_angle = (c*(y2-y1) - s*(x2-x1)) / length
        # Larger absolute end moment divided by the section modulus.
        curvature = 3*abs(t1 + t2 - 2*chord_angle) + abs(t1-t2)
        return scale * (abs(extension) + depth/2 * curvature)

    return terms, mass, peak


def _solve(stiffness, loads):
    """Factor the free 30 x 30 lower triangle once and solve every load case."""
    n = len(stiffness)
    # A member links nodes at most 3 indices apart, each with three DOFs.
    band = 3*3 + 2
    lower = [row.copy() for row in stiffness]
    for i, row in enumerate(lower):
        first = max(0, i-band)
        for j in range(first, i+1):
            entry = row[j]
            for k in range(first, j):
                entry -= row[k] * lower[j][k]
            if j == i:
                _require(entry > 0, "Stiffness matrix is not positive definite")
                row[i] = math.sqrt(entry)
            else:
                row[j] = entry / lower[j][j]
    for fx, fy in loads:
        rhs = [0.0] * n
        rhs[-3:-1] = fx, fy
        u = rhs.copy()
        for i, row in enumerate(lower):
            for k in range(max(0, i-band), i):
                u[i] -= row[k]*u[k]
            u[i] /= row[i]
        for i in reversed(range(n)):
            u[i] /= lower[i][i]
            for k in range(max(0, i-band), i):
                u[k] -= lower[i][k]*u[i]
        residual = rhs.copy()
        for i, row in enumerate(stiffness):
            residual[i] -= row[i]*u[i]
            for j in range(max(0, i-band), i):
                residual[i] -= row[j]*u[j]
                residual[j] -= row[j]*u[i]
        _require(all(abs(r) < 1e-5 for r in residual), "Equilibrium residual too large")
        yield u


def compute(model: dict, factor: float) -> dict:
    """Compute every ten-bit layout from the unscaled model and a load multiplier."""
    g = model
    _require(math.isfinite(factor) and factor > 0, "Expected positive load factor")
    _require(len(g["stations_mm"]) == len(g["heights_mm"]) == 6 and
             len(g["rib_h_mm"]) == len(g["cleanup"]) == 10, "Expected five bays")
    _require(g["loads_N"] and g["E_MPa"] > 0 and g["rho_g_mm3"] > 0,
             "Missing loads or invalid material")
    loads = [(factor*x, factor*y) for x, y in g["loads_N"]]
    nodes = [(x, y) for x, h in zip(g["stations_mm"], g["heights_mm"]) for y in (0, h)]
    posts = [_member(nodes, i, i+1, *g["post_mm"], g) for i in range(0, 12, 2)]
    rails = [_member(nodes, i, i+2, *g["rail_mm"], g) for i in range(10)]
    ends = [(2*b+d, 2*b+3-d) for b in range(5) for d in (0, 1)]
    ribs = [_member(nodes, i, j, g["rib_b_mm"], h, g)
            for (i, j), h in zip(ends, g["rib_h_mm"])]
    layouts = {}
    for key in range(1024):
        active = [r for r in range(10) if key & (1 << r)]
        members = posts + rails + [ribs[r] for r in active]
        stiffness = [[0.0]*(i+1) for i in range(30)]
        for terms, _, _ in members:
            for i, j, value in terms:
                stiffness[i][j] += value
        tip = stress = 0.0
        for u in _solve(stiffness, loads):
            tip = max(tip, math.hypot(u[-3], u[-2]))
            stress = max(stress, max(peak(u) for _, _, peak in members))

        # Count extra cleanup directly from shared nodes and crossed bays.
        joints = 2*len(active) - len({node for r in active for node in ends[r]})
        crosses = len(active) - len({r//2 for r in active})
        cost = (g["base_cost"] + g["pair_cleanup"]*crosses + g["joint_cleanup"]*joints
                + sum(g["cleanup"][r] + g["per_g"]*ribs[r][1] for r in active))
        access = sum(a-1 in active and b-1 in active for a, b in g["incompatible_pairs"])
        mass = g["fittings_g"] + math.fsum(m[1] for m in members)
        _require(all(map(math.isfinite, (mass, cost, stress, tip))), "Non-finite response")
        layouts[key] = dict(mass=mass, cost=cost, tip=tip, stress=stress, access=access)
    return layouts


def classify(layouts, rule):
    """Direct pairwise minimisation. Equal points do not dominate one another."""
    failures = {}
    for i, v in layouts.items():
        failures[i] = [label for label, fail in (
            ("displacement", v["tip"] > rule["tip_mm"]),
            ("nominal_stress", v["stress"] > rule["stress_MPa"]),
            ("access", v["access"] > 0)) if fail]
    valid = {i: (v["mass"], v["cost"]) for i, v in layouts.items() if not failures[i]}
    verdicts = {i: ("reject", why) for i, why in failures.items() if why}
    for i, (m, c) in valid.items():
        dominated = any(x <= m and y <= c and (x < m or y < c) for x, y in valid.values())
        verdicts[i] = ("dominated" if dominated else "pareto", [])
    return verdicts


def check(evidence):
    """Compare fresh A/C solves and B rule replay with the archived numerical records."""
    root = Path(evidence)
    def read(name):
        return json.loads((root/name).read_text(encoding="utf-8-sig"))

    def records(name):
        rows = (root/"results"/name).read_text(encoding="utf-8-sig").splitlines()
        data = [json.loads(row) for row in rows]
        by_id = {row["idx"]: row for row in data}
        _require(len(rows) == 1024 and set(by_id) == set(range(1024)), f"Incomplete {name}")
        return by_id

    model, plan = read("model.json"), read("plan.json")
    study = read("results/study.json")
    _require(study["model"] == model and study["plan"] == plan, "Study inputs disagree")
    contexts = {s: study["scenarios"][s]["id"] for s in "ABC"}
    rules = plan["scenarios"]
    _require(contexts["A"] == contexts["B"] != contexts["C"], "Inconsistent response keys")
    _require(rules["A"]["load_factor"] == rules["B"]["load_factor"] != rules["C"]["load_factor"],
             "Inconsistent load multipliers")
    tolerance = {"mass": 1e-9, "cost": 1e-9, "access": 0, "tip": 1e-8, "stress": 1e-6}
    errors = dict.fromkeys(tolerance, 0.0)
    report = {}
    for s in "ABC":
        rule, ctx = rules[s], contexts[s]
        if s != "B":
            layouts = compute(model, rule["load_factor"])
            archive = records("response_" + ctx[:10] + ".jsonl")
            for i, result in layouts.items():
                row = archive[i]
                bits = format(i, "010b")[::-1]
                _require(row["bits"] == bits and row["spec"] == ctx and row["key"] == ctx+":"+bits,
                         f"Response identity mismatch at {s}/{i}")
                for metric, value in result.items():
                    delta = abs(value - row["values"][metric])
                    _require(delta <= tolerance[metric], f"{s}/{i}/{metric} differs by {delta}")
                    errors[metric] = max(errors[metric], delta)
        expected = records(f"verdict_{s}.jsonl")
        verdicts = classify(layouts, rule)
        for i, verdict in verdicts.items():
            row = expected[i]
            _require(row["scenario"] == s and row["response"] == archive[i]["key"]
                     and row["bits"] == archive[i]["bits"]
                     and verdict == (row["status"], row["reasons"]), f"Verdict mismatch at {s}/{i}")
        front = sorted((i for i in layouts if verdicts[i][0] == "pareto"),
                       key=lambda i: layouts[i]["mass"])
        _require(front == [p["idx"] for p in study["scenarios"][s]["front"]], f"Front mismatch {s}")
        report[s] = {"feasible": sum(v != "reject" for v, _ in verdicts.values()), "front": front}
    return {"scenarios": report, "max_abs_error": errors, "abs_tolerance": tolerance,
            "physical_responses": 2048, "verdicts": 3072}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path, help="directory with model.json, plan.json and results/")
    print(json.dumps(check(parser.parse_args().evidence), indent=2))
