---
document_id: S-ATLAS-000-400
title: "000-400 — Top-Level Aircraft Requirements — Template"
code: 000-400
level: group
agnostic: true
status: draft
version: "0.2.3"
date: "2026-12-07"
---

# 000-400 — Top-Level Aircraft Requirements — Template

> **Group:** `000-400`
> **Status:** draft · **Agnostic:** yes

**Safety first.** The Top-Level Aircraft Requirements of a programme open with its safety objectives ([`000-410`](000-410_Safety-Objectives/README.md)). No performance, environmental or economic requirement may be traded against them.

---

## Index

- [1. What This Group Is](#1-what-this-group-is)
- [2. Boundaries with Other Chapters](#2-boundaries-with-other-chapters)
- [3. Template and Instance](#3-template-and-instance)
- [4. The Requirement Record](#4-the-requirement-record)
- [5. The Basis of a Value](#5-the-basis-of-a-value)
- [6. Rules](#6-rules)
- [7. Subdivisions](#7-subdivisions)
- [Change log](#change-log)
- [Glossary](#glossary)
- [References](#references)

---

## 1. What This Group Is

A clean-sheet aircraft programme starts from its mission and its energy carrier, not from the drawing of the airframe. The Top-Level Aircraft Requirements (TLAR) fix that start: payload, range, field performance, speed, and the objectives the aircraft must meet. Every later choice of configuration is measured against them.

This group is a **guide and a template** for writing them. It says what a TLAR covers, how each requirement is recorded and how the basis of each value is declared. **It holds no value and names no programme.**

## 2. Boundaries with Other Chapters

This group states top-level objectives only. Methods and content live in other chapters and are referenced, as rule 6 asks. The codes are those of the S-ATLAS group register kept in Q+ATLANTIDE; in this repository only chapter `000` exists so far.

| Subdivision | Methods and content live in |
|---|---|
| `000-410` | `090-700` Safety and Certification Doctrine for Novel Types; `060-400` and `070-400` safety frameworks; `079` High-Voltage Safety |
| `000-460` | `028` Energy Carrier Storage and Distribution; `012-110` Energy-Carrier Servicing; `074-500` Charging and Ground Energy Interfaces; `003-980`, the Delta of chapter `003`, for the ground infrastructure of energy replenishment (the infrastructure itself belongs to another band, still to be declared) |
| `000-470` | `000-980`, the Delta of chapter `000`, for sustainability, lifecycle and digital product passport framing; `060-500` and `070-500` environmental doctrine; `067` Exhaust, Emissions and Contrail Management; `018` Vibration, Noise and Community Noise; `017` End-of-Life, Disassembly and Recycling; `058-700` Circular Airframe Architecture |
| `000-480` | `090-700` and `090-800`; `080-600` Safety and Certification Pathfinding; `058-800` Certification Pathfinding for Novel Structural Technologies |
| `000-490` | `001` Maintenance Policy; `002` Operations; `098` Family Commonality and Derivative Provisions (growth and family) |

## 3. Template and Instance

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
- The **original** of the template is this README. Q+ATLANTIDE refers to it and keeps no maintained copy.

## 4. The Requirement Record

Each requirement of an instance is one record:

| Field | Content |
|---|---|
| ID | Assigned by the programme; this template suggests `<PROG>-TLAR-<code>-<nn>`, with `<code>` the subdivision of this group |
| Statement | One requirement, in the form *the aircraft shall …*, with one parameter |
| Parameter and unit | The quantity, in SI units, with the reference conditions it holds in |
| Value | A threshold (the least that is acceptable) and, if useful, a target (what is sought) |
| Basis | One of `decision`, `source`, `assumption`, `convention`, `ambition` or `derived` (see below) |
| Authority and act | Who stated it, in which recorded act, on which date |
| Rationale | Why this value, in one or two sentences |
| Verification | Analysis, test, inspection, demonstration or similarity, and at which lifecycle gate |
| Priority | Criticality rank deciding what yields first when the sizing loop does not close. Safety objectives are never traded. |
| Margin and sensitivity | Margin held over the threshold, and the parameters the value is most sensitive to |
| Status | `proposed`, `approved`, `superseded` or `withdrawn` |
| Trace | The act that decided it, the requirements derived from it, the evidence that verifies it |

## 5. The Basis of a Value

Every value carries its basis. The basis says how much weight the value bears:

| Basis | Meaning | Example of use |
|---|---|---|
| `decision` | Stated by the programme authority in a recorded act | The number of passengers |
| `source` | Read in a document that can be cited, with its edition | A regulatory limit |
| `assumption` | Taken to make progress, with its reason, until it is replaced | A screening value for a technology |
| `convention` | A rule adopted so that results can be compared | How a demand is counted |
| `ambition` | A goal the programme sets itself; it is not yet a requirement | A target beyond the regulation |
| `derived` | Computed from other requirements by a declared relation | Energy mass derived from range and reserves |

An `assumption` or an `ambition` is never presented as a requirement. A `derived` value is a requirement. It carries the trace to its inputs and is recomputed by the sizing loop. A value moves from one basis to another only by a recorded act.

## 6. Rules

1. **No value in this repository.** The template names the parameters; only an instance gives them values.
2. **One parameter per requirement**, with its unit and the conditions it holds in.
3. **A basis for every value** (section 5). One of the six bases must be declared.
4. **Every objective has a metric, a threshold and a verification.** A commitment that cannot be verified stays an `ambition`.
5. **The TLAR is revisited by the sizing loop.** Mass grows with energy, structure and thrust; a change in one subdivision is checked against the others before it is approved. A `derived` value is recomputed by that loop from its declared inputs.
6. **Each quantity is stated once.** Where two subdivisions, or this group and another chapter, need the same quantity, one states it and the others reference it.

## 7. Subdivisions

| Code | Folder | Covers |
|---|---|---|
| `000-410` | [`000-410_Safety-Objectives/`](000-410_Safety-Objectives/README.md) | What the aircraft must not do to the people on board and on the ground, stated before any other objective. |
| `000-420` | [`000-420_Mission-Payload-and-Cabin/`](000-420_Mission-Payload-and-Cabin/README.md) | What the aircraft carries and on which missions, including cabin comfort and accessibility. |
| `000-430` | [`000-430_Range-Reserves-and-Alternate/`](000-430_Range-Reserves-and-Alternate/README.md) | How far the aircraft flies with which payload, and what it keeps in reserve. |
| `000-440` | [`000-440_Cruise-Point-and-Block-Time/`](000-440_Cruise-Point-and-Block-Time/README.md) | At what speed and altitude the aircraft cruises, and how long the reference sectors take. |
| `000-450` | [`000-450_Field-Performance-and-Airport-Compatibility/`](000-450_Field-Performance-and-Airport-Compatibility/README.md) | From which airports the aircraft operates and how it fits them. |
| `000-460` | [`000-460_Energy-Carrier-and-Ground-Infrastructure/`](000-460_Energy-Carrier-and-Ground-Infrastructure/README.md) | Which energy carriers the programme admits or excludes, and what they need on the ground. |
| `000-470` | [`000-470_Environmental-Objectives-and-Well-to-Wake/`](000-470_Environmental-Objectives-and-Well-to-Wake/README.md) | What the aircraft must achieve for the climate (CO₂ and non-CO₂), community noise, LTO emissions and local air quality, and circularity and end of life, each objective with a metric, a threshold and a verification. |
| `000-480` | [`000-480_Certification-Basis-and-Special-Conditions/`](000-480_Certification-Basis-and-Special-Conditions/README.md) | Against which specification the aircraft is certified, and what that specification does not yet cover. |
| `000-490` | [`000-490_Economics-Operations-and-Maintenance/`](000-490_Economics-Operations-and-Maintenance/README.md) | What the aircraft costs to operate and to maintain, and how it is operated, including reliability and dispatch, and growth and family potential (stretch and derivatives). |

The nine subdivisions fill the group (`000-410` to `000-490`): a tenth topic would need a new grouping, decided by the authority.

---

## Change log

| Version | Date | Notes |
|---|---|---|
| `0.2.3` | 2026-12-07 | Boundaries with other chapters (section 2). The `derived` basis; the Priority, and the Margin and sensitivity fields of the record. Subdivisions `000-420`, `000-470` and `000-490` broadened: cabin comfort and accessibility; climate (CO₂ and non-CO₂), community noise, LTO emissions and local air quality, circularity and end of life; reliability and dispatch, growth and family. SAE references with their exact revision, and their recognition by the authorities. Rule 6 reworded: each quantity is stated once. Versions 0.2.0 to 0.2.2 were drafts reviewed outside this repository. |
| `0.1.0` | 2026-12-07 | First draft. |

## Glossary

| Term | Definition |
|---|---|
| **TLAR** | Top-Level Aircraft Requirements: the requirements a programme fixes before it chooses a configuration |
| **Template** | The classes of requirement and the record that holds them, without values (this group) |
| **Instance** | The TLAR of one programme, with values, acts and dates, kept by that programme |
| **Threshold** | The least value that is acceptable |
| **Target** | The value sought, beyond the threshold |
| **Basis** | How a value is known: `decision`, `source`, `assumption`, `convention`, `ambition` or `derived` |
| **Derived** | A value computed from other requirements by a declared relation; it carries the trace to its inputs and is recomputed by the sizing loop |
| **Priority** | Criticality rank deciding what yields first when the sizing loop does not close; safety objectives are never traded |
| **Margin and sensitivity** | Margin held over the threshold, and the parameters the value is most sensitive to |

## References

| # | Reference | Applicability |
|---|---|---|
| R1 | [`000-030`](../000-000_General-Introduction/000-030_Programme-and-Product-Agnosticism/README.md) | Why the template carries no programme |
| R2 | [`000-070`](../000-000_General-Introduction/000-070_Document-Control-and-Configuration/README.md) | Change control of the template |
| R3 | SAE ARP4754B, revised December 2023 (supersedes ARP4754A) | Development of civil aircraft and systems: requirements capture and validation |
| R4 | SAE ARP4761A, revised December 2023 (supersedes ARP4761) | Safety assessment process for civil aircraft, systems and equipment |
| R5 | FAA AC 20-174, *Development of Civil Aircraft and Systems*, issued 2011-09-30, active — <https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1019527> | Recognises ARP4754A |
| R6 | FAA Transport Airplane Issues List, Q1 2026, item T-0321 — <https://www.faa.gov/aircraft/air_cert/design_approvals/product_issues_lists/transport_issues_list_2026q1> | For Amendment 25-152 and later, states that AC 20-174 addresses required aspects of ARP4754B |
| R7 | EASA CM-DASA-002 Issue 01, 17 December 2024 — <https://easa.europa.eu/sites/default/files/dfu/cm-dasa-002_issue-1_final.pdf> | Guidance on ED-79B / ARP4754B; non-binding, not an acceptable means of compliance |

**Revisions and their recognition.** The SAE revisions run ahead of their recognition by the authorities (R5 to R7, read on 2026-12-07). The programme picks the applicable revision in its certification basis (`000-480`); the template does not fix it.

---

*Document footprint: S-ATLAS-000-400 · v0.2.3 · 2026-12-07 · Status: draft*
