---
document_id: S-ATLAS-000-400
title: "000-400 — Top-Level Aircraft Requirements — Template"
code: 000-400
level: group
ata_ref: null
ata_ref_note: "No ATA equivalence is declared (000-060)."
owner: to be assigned
agnostic: true
status: draft
status_note: "New in this repository on 2026-12-07; proposed by the reviewer and not ratified."
version: "0.1.0"
date: "2026-12-07"
---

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

| Field | Content |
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
| Trace | The act that decided it, the requirements derived from it, the evidence that verifies it |

## 4. The Basis of a Value

Every value carries its basis. The basis says how much weight the value bears:

| Basis | Meaning | Example of use |
|---|---|---|
| `decision` | Stated by the programme authority in a recorded act | The number of passengers |
| `source` | Read in a document that can be cited, with its edition | A regulatory limit |
| `assumption` | Taken to make progress, with its reason, until it is replaced | A screening value for a technology |
| `convention` | A rule adopted so that results can be compared | How a demand is counted |
| `ambition` | A goal the programme sets itself; it is not yet a requirement | A target beyond the regulation |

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
| `000-410` | [`000-410_Safety-Objectives/`](000-410_Safety-Objectives/README.md) | What the aircraft must not do to the people on board and on the ground, stated before any other objective. |
| `000-420` | [`000-420_Mission-Payload-and-Cabin/`](000-420_Mission-Payload-and-Cabin/README.md) | What the aircraft carries and on which missions. |
| `000-430` | [`000-430_Range-Reserves-and-Alternate/`](000-430_Range-Reserves-and-Alternate/README.md) | How far the aircraft flies with which payload, and what it keeps in reserve. |
| `000-440` | [`000-440_Cruise-Point-and-Block-Time/`](000-440_Cruise-Point-and-Block-Time/README.md) | At what speed and altitude the aircraft cruises, and how long the reference sectors take. |
| `000-450` | [`000-450_Field-Performance-and-Airport-Compatibility/`](000-450_Field-Performance-and-Airport-Compatibility/README.md) | From which airports the aircraft operates and how it fits them. |
| `000-460` | [`000-460_Energy-Carrier-and-Ground-Infrastructure/`](000-460_Energy-Carrier-and-Ground-Infrastructure/README.md) | Which energy carriers the programme admits or excludes, and what they need on the ground. |
| `000-470` | [`000-470_Environmental-Objectives-and-Well-to-Wake/`](000-470_Environmental-Objectives-and-Well-to-Wake/README.md) | What the aircraft must achieve for the climate and the environment, each objective with a metric, a threshold and a verification. |
| `000-480` | [`000-480_Certification-Basis-and-Special-Conditions/`](000-480_Certification-Basis-and-Special-Conditions/README.md) | Against which specification the aircraft is certified, and what that specification does not yet cover. |
| `000-490` | [`000-490_Economics-Operations-and-Maintenance/`](000-490_Economics-Operations-and-Maintenance/README.md) | What the aircraft costs to operate and to maintain, and how it is operated. |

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

*Document footprint: S-ATLAS-000-400 · v0.1.0 · 2026-12-07 · Status: draft*
