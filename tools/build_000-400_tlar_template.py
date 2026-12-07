#!/usr/bin/env python3
# Generated 2026-12-07 - Claude Opus 5.5 - group 000-400 of S-ATLAS: a programme-agnostic template for Top-Level Aircraft Requirements
"""Writes group 000-400 (Top-Level Aircraft Requirements — Template) and its nine subdivisions.

    python3 -B tools/build_000-400_tlar_template.py .            # plan: the files it would write, and their size
    python3 -B tools/build_000-400_tlar_template.py . --apply    # write them

The template carries no value and no programme. A programme fills an instance of it in its own requirements view.
"""
import pathlib
import sys

DAY = "2026-12-07"
VERSION = "0.1.0"
GROUP = "000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template"
STATUS = "status: draft\nstatus_note: \"New in this repository on 2026-12-07; proposed by the reviewer and not ratified.\""

BASIS = """| Basis | Meaning | Example of use |
|---|---|---|
| `decision` | Stated by the programme authority in a recorded act | The number of passengers |
| `source` | Read in a document that can be cited, with its edition | A regulatory limit |
| `assumption` | Taken to make progress, with its reason, until it is replaced | A screening value for a technology |
| `convention` | A rule adopted so that results can be compared | How a demand is counted |
| `ambition` | A goal the programme sets itself; it is not yet a requirement | A target beyond the regulation |"""

RECORD = """| Field | Content |
|---|---|
| ID | Assigned by the programme; this template suggests `<PROG>-TLAR-<code>-<nn>`, with `<code>` the subdivision of this group |
| Statement | One requirement, in the form *the aircraft shall …*, with one parameter |
| Parameter and unit | The quantity, in SI units, with the reference conditions it holds in |
| Value | A threshold (the least that is acceptable) and, if useful, a target (what is sought) |
| Basis | One of `decision`, `source`, `assumption`, `convention`, `ambition` (see below) |
| Authority and act | Who stated it, in which recorded act, on which date |
| Rationale | Why this value, in one or two sentences |
| Verification | Analysis, test, inspection, demonstration or similarity, and at which lifecycle gate |
| Status | `proposed`, `approved`, `superseded` or `withdrawn` |
| Trace | The act that decided it, the requirements derived from it, the evidence that verifies it |"""

SUBS = {
    1: ("Safety-Objectives", "Safety Objectives",
        "What the aircraft must not do to the people on board and on the ground, stated before any other objective. **Safety First sits above every other requirement of the TLAR**: no performance, environmental or economic objective may be traded against it.",
        [("Safety objective per failure condition class", "probability per flight hour", "source", "Safety assessment", "The classes and their objectives come from the certification basis (CS 25.1309 and its acceptable means)"),
         ("Development assurance approach", "—", "decision", "Plan review", "For example the process of ARP4754A, with the safety assessment of ARP4761"),
         ("Occupant protection and evacuation", "s, number of exits", "source", "Analysis, demonstration", "Emergency evacuation within the time the certification basis states"),
         ("Hazards specific to the energy carrier", "—", "decision", "Safety assessment", "Fire, thermal runaway, cryogenic or toxic release: each carrier brings its own; see `000-460`"),
         ("Crashworthiness of the energy storage", "—", "source", "Analysis, test", "Where the storage sits relative to the occupied volume")],
        ["A safety objective is never an `ambition`: it is a `source` or a `decision`.",
         "The hazards of a new energy carrier are listed even when no regulation states them yet; the certification basis then records how they are covered (`000-480`)."]),
    2: ("Mission-Payload-and-Cabin", "Mission, Payload and Cabin",
        "What the aircraft carries and on which missions. The mission set is the reference for every other subdivision.",
        [("Passengers", "seats", "decision", "Inspection of the cabin layout", "With the class configuration"),
         ("Seating arrangement", "seats abreast, aisles", "decision", "Inspection", "A single aisle serves at most three seats on each side (14 CFR 25.817 and its CS-25 counterpart)"),
         ("Seat pitch and seat width", "m", "decision", "Inspection", "The comfort standard of the cabin"),
         ("Mass per passenger with baggage", "kg", "source", "—", "A standard mass, or a programme assumption stated as such"),
         ("Cargo", "kg, m³", "decision", "Analysis", "Volume and mass beside the passengers' baggage"),
         ("Mission set and the role of each mission", "—", "decision", "Analysis", "For example a requirement mission that must close, a scoring mission for the metrics and a sensitivity mission; one mission, one role")],
        ["Name the role of each mission. A mission used to score a metric is not the mission the aircraft is sized on unless the programme says so.",
         "The cabin arrangement can be decided before the cabin width; record which one is decided and which one is still open."]),
    3: ("Range-Reserves-and-Alternate", "Range, Reserves and Alternate",
        "How far the aircraft flies with which payload, and what it keeps in reserve.",
        [("Range at design payload", "km", "decision", "Mission analysis", "On the requirement mission of `000-420`"),
         ("Payload–range points", "kg, km", "decision", "Mission analysis", "Further points of the payload–range diagram"),
         ("Final reserve and contingency", "min, %", "source", "Mission analysis", "From the operational rules that apply; for an energy carrier they do not yet cover, the programme states its own rule as a `decision`"),
         ("Alternate distance", "km", "assumption", "Mission analysis", "With the reason for the value"),
         ("Energy at the end of the mission", "kWh or kg", "decision", "Analysis", "What remains, and of which carrier, when the reserves are counted")],
        ["Reserves for batteries or hydrogen may not be covered by today's operational rules; that gap is recorded, not filled by analogy.",
         "Keep range and reserves on the same missions as `000-420`."]),
    4: ("Cruise-Point-and-Block-Time", "Cruise Point and Block Time",
        "At what speed and altitude the aircraft cruises, and how long the reference sectors take.",
        [("Cruise speed", "Mach or kt (TAS)", "decision", "Analysis, flight test", "At the reference mass and altitude"),
         ("Cruise altitude", "ft", "decision", "Analysis", "Initial and maximum"),
         ("Time to climb", "min", "decision", "Analysis", "To the initial cruise altitude"),
         ("Block time on reference sectors", "min", "decision", "Analysis", "Against a reference aircraft if the programme compares"),
         ("Buffet and manoeuvre margin", "g", "source", "Analysis, flight test", "From the certification basis")],
        ["A cruise point taken as a working reference to compare configurations is an `assumption`, not a requirement. It becomes one only by an act of the authority.",
         "A slower cruise trades block time against energy; state both sides of the trade."]),
    5: ("Field-Performance-and-Airport-Compatibility", "Field Performance and Airport Compatibility",
        "From which airports the aircraft operates and how it fits them.",
        [("Take-off field length", "m", "decision", "Analysis, flight test", "At maximum take-off mass, at sea level in standard atmosphere and at a hot and high reference"),
         ("Landing field length", "m", "decision", "Analysis, flight test", "At maximum landing mass"),
         ("One engine or one power unit inoperative", "—", "source", "Analysis, flight test", "Climb gradients of the certification basis"),
         ("Approach speed category", "—", "source", "Analysis", "ICAO aircraft approach category"),
         ("Aerodrome reference code letter and span", "letter, m", "decision", "Inspection", "ICAO Annex 14; folding wing tips change the span on the ground, not in flight"),
         ("Turnaround time", "min", "decision", "Demonstration", "Including the time to take on energy; see `000-460`"),
         ("Pavement loading", "—", "source", "Analysis", "The ICAO pavement classification the airports use")],
        ["Field length, span and turnaround often decide the airports a programme can serve more than range does.",
         "A take-off demand counted by a screening convention is a `convention`; the field length that follows from it is not verified until the take-off is computed."]),
    6: ("Energy-Carrier-and-Ground-Infrastructure", "Energy Carrier and Ground Infrastructure",
        "Which energy carriers the programme admits or excludes, and what they need on the ground. The template chooses none.",
        [("Energy carriers admitted and excluded", "—", "decision", "—", "Each exclusion with the act that decided it"),
         ("Specific energy and energy density of each carrier", "Wh/kg, Wh/l", "source or assumption", "—", "At the level that counts: cell, pack, tank and system"),
         ("Time to take on energy", "min", "decision", "Demonstration", "Within the turnaround of `000-450`"),
         ("Ground infrastructure needed", "—", "decision", "—", "Power, storage and handling at the airport"),
         ("Hazards of the carrier", "—", "decision", "Safety assessment", "Carried into `000-410`")],
        ["Quote a specific energy with its level: a laboratory cell, a certified pack and an installed system are three different numbers.",
         "The template is agnostic: it names no carrier as preferred."]),
    7: ("Environmental-Objectives-and-Well-to-Wake", "Environmental Objectives and Well-to-Wake",
        "What the aircraft must achieve for the climate and the environment, each objective with a metric, a threshold and a verification.",
        [("CO₂ metric", "per the standard", "source", "Analysis, test", "ICAO Annex 16 Volume III and the aeroplane CO₂ standard of the certification basis"),
         ("Noise", "EPNdB", "source", "Test", "ICAO Annex 16 Volume I and CS-36"),
         ("Engine emissions (NOx, nvPM)", "per the standard", "source", "Test", "ICAO Annex 16 Volume II and CS-34, where they apply to the propulsion"),
         ("Non-CO₂ effects (contrails)", "—", "ambition or decision", "Analysis", "The metric the programme chooses, stated with its uncertainty"),
         ("Well-to-wake assessment", "per functional unit", "decision", "Analysis", "A life-cycle assessment to ISO 14040 and 14044, with its system boundary"),
         ("Circularity and end of life", "%", "ambition or decision", "Analysis", "Recovery and recycling at retirement")],
        ["A sustainability commitment, however it is worded, is written as an objective with a criterion, a threshold and a verification. Until it is verified it stays an `ambition`.",
         "State the system boundary of every well-to-wake figure; without it two figures cannot be compared."]),
    8: ("Certification-Basis-and-Special-Conditions", "Certification Basis and Special Conditions",
        "Against which specification the aircraft is certified, and what that specification does not yet cover.",
        [("Certification specification and amendment", "—", "decision", "Certification plan", "For example CS-25 at the amendment in force at application"),
         ("Expected special conditions", "—", "decision", "Agreement with the authority", "For every technology the specification does not cover"),
         ("Equivalent safety findings and elections", "—", "decision", "Agreement with the authority", "—"),
         ("Operational rules the aircraft must allow", "—", "source", "—", "The air operations rules of the markets served")],
        ["List what the specification does not cover as soon as it is known: those items are the long lead of the programme.",
         "A requirement whose verification depends on a special condition not yet agreed is marked as such."]),
    9: ("Economics-Operations-and-Maintenance", "Economics, Operations and Maintenance",
        "What the aircraft costs to operate and to maintain, and how it is operated.",
        [("Operating cost metric", "per seat-km or per trip", "decision", "Analysis", "With its definition and its cost basis year"),
         ("Dispatch reliability", "%", "decision", "Analysis, service data", "—"),
         ("Maintenance programme approach", "—", "decision", "Analysis", "For example a task analysis in the MSG-3 manner"),
         ("Design service goal", "cycles, hours, years", "decision", "Analysis, test", "—"),
         ("Crew complement", "—", "decision", "Analysis", "—")],
        ["Economic values move fastest; record the date and the cost basis of each.",
         "Turnaround is stated once, in `000-450`, and referenced here."]),
}


def front(code, title, level):
    lines = [f"document_id: S-ATLAS-{code}", f'title: "{code} — {title}"', f"code: {code}", f"level: {level}"]
    if level == "subdivision":
        lines.append("group: 000-400")
    lines += ["ata_ref: null", 'ata_ref_note: "No ATA equivalence is declared (000-060)."', "owner: to be assigned", "agnostic: true", STATUS,
              f'version: "{VERSION}"', f'date: "{DAY}"']
    return "---\n" + "\n".join(lines) + "\n---\n"


def sub_name(n):
    return f"000-4{n}0_{SUBS[n][0]}"


def group_readme():
    rows = "\n".join(f"| `000-4{n}0` | [`{sub_name(n)}/`]({sub_name(n)}/README.md) | {SUBS[n][2].split('.')[0]}. |" for n in SUBS)
    return front("000-400", "Top-Level Aircraft Requirements — Template", "group") + f"""
# 000-400 — Top-Level Aircraft Requirements — Template

> **Group:** `000-400` · **ATA ref:** none declared (see [`000-060`](../000-000_General-Introduction/000-060_Standards-Alignment-ATA-iSpec-2200/README.md))
> **Status:** draft · **Agnostic:** yes

**Safety first.** The Top-Level Aircraft Requirements of a programme open with its safety objectives ([`000-410`](000-410_Safety-Objectives/README.md)). No performance, environmental or economic requirement may be traded against them.

---

## Index

- [1. What This Group Is](#1-what-this-group-is)
- [2. Template and Instance](#2-template-and-instance)
- [3. The Requirement Record](#3-the-requirement-record)
- [4. The Basis of a Value](#4-the-basis-of-a-value)
- [5. Rules](#5-rules)
- [6. Subdivisions](#6-subdivisions)
- [Glossary](#glossary)
- [References](#references)

---

## 1. What This Group Is

A clean-sheet aircraft programme starts from its mission and its energy carrier, not from the drawing of the airframe. The Top-Level Aircraft Requirements (TLAR) fix that start: payload, range, field performance, speed, and the objectives the aircraft must meet. Every later choice of configuration is measured against them.

This group is a **guide and a template** for writing them. It says what a TLAR covers, how each requirement is recorded and how the basis of each value is declared. **It holds no value and names no programme.**

## 2. Template and Instance

```mermaid
graph LR
    T["S-ATLAS 000-400<br/>TLAR template<br/>(classes, no values)"] -->|"instantiated by"| I["Programme TLAR<br/>(values, acts, dates)"]
    I -->|"conditions"| R["Programme requirements<br/>(derived requirements)"]
    R -->|"verified by"| E["Programme evidence"]
    I -.->|"a gap or an excess of the template<br/>is raised as a change request"| T
```

- The **template** lives here and changes only by the change control of [`000-070`](../000-000_General-Introduction/000-070_Document-Control-and-Configuration/README.md).
- The **instance** lives in the programme, in its own requirements view, with its values, acts and dates. It conditions the programme's derived requirements.
- An instance that finds a field missing or useless raises a change request against the template; it does not change the template itself.

## 3. The Requirement Record

Each requirement of an instance is one record:

{RECORD}

## 4. The Basis of a Value

Every value carries its basis. The basis says how much weight the value bears:

{BASIS}

An `assumption` or an `ambition` is never presented as a requirement. A value moves from one basis to another only by a recorded act.

## 5. Rules

1. **No value in this repository.** The template names the parameters; only an instance gives them values.
2. **One parameter per requirement**, with its unit and the conditions it holds in.
3. **A basis for every value** (section 4).
4. **Every objective has a metric, a threshold and a verification.** A commitment that cannot be verified stays an `ambition`.
5. **The TLAR is revisited by the sizing loop.** Mass grows with energy, structure and thrust; a change in one subdivision is checked against the others before it is approved.
6. **Each subdivision is stated once.** Where two subdivisions need the same quantity, one states it and the other references it.

## 6. Subdivisions

| Code | Folder | Covers |
|---|---|---|
{rows}

The nine subdivisions fill the group (`000-410` to `000-490`): a tenth topic would need a new grouping, decided by the authority.

---

## Glossary

| Term | Definition |
|---|---|
| **TLAR** | Top-Level Aircraft Requirements: the requirements a programme fixes before it chooses a configuration |
| **Template** | The classes of requirement and the record that holds them, without values (this group) |
| **Instance** | The TLAR of one programme, with values, acts and dates, kept by that programme |
| **Threshold** | The least value that is acceptable |
| **Target** | The value sought, beyond the threshold |
| **Basis** | How a value is known: `decision`, `source`, `assumption`, `convention` or `ambition` |

## References

| # | Reference | Applicability |
|---|---|---|
| R1 | [`000-030`](../000-000_General-Introduction/000-030_Programme-and-Product-Agnosticism/README.md) | Why the template carries no programme |
| R2 | [`000-070`](../000-000_General-Introduction/000-070_Document-Control-and-Configuration/README.md) | Change control of the template |
| R3 | SAE ARP4754A | Development of civil aircraft and systems: requirements capture and validation |

---

*Document footprint: S-ATLAS-000-400 · v{VERSION} · {DAY} · Status: draft*
"""


def sub_readme(n):
    folder, title, purpose, params, notes = SUBS[n]
    code = f"000-4{n}0"
    table = "\n".join(f"| {p} | {u} | `{b}` | {v} | {c} |" for p, u, b, v, c in params)
    tips = "\n".join(f"- {t}" for t in notes)
    return front(code, title, "subdivision") + f"""
# {code} — {title}

> **Subdivision:** `{code}` of [`000-400`](../README.md) · **ATA ref:** none declared
> **Status:** draft · **Agnostic:** yes

{purpose}

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
{table}

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §3](../README.md#3-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

{tips}

---

*Document footprint: S-ATLAS-{code} · v{VERSION} · {DAY} · Status: draft*
"""


def main(argv):
    root = pathlib.Path(argv[1]).resolve()
    files = {root / GROUP / "README.md": group_readme()}
    files.update({root / GROUP / sub_name(n) / "README.md": sub_readme(n) for n in SUBS})
    for f, t in files.items():
        print(f"{'WRITE' if '--apply' in argv else 'PLAN '} {f.relative_to(root)} ({len(t.splitlines())} lines)")
        if "--apply" in argv:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(t, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
