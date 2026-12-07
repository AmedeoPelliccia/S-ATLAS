---
document_id: S-ATLAS-000-410
title: "000-410 — Safety Objectives"
code: 000-410
level: subdivision
group: 000-400
ata_ref: null
ata_ref_note: "No ATA equivalence is declared (000-060)."
owner: to be assigned
agnostic: true
status: draft
status_note: "New in this repository on 2026-12-07; proposed by the reviewer and not ratified."
version: "0.1.0"
date: "2026-12-07"
---

# 000-410 — Safety Objectives

> **Subdivision:** `000-410` of [`000-400`](../README.md) · **ATA ref:** none declared
> **Status:** draft · **Agnostic:** yes

What the aircraft must not do to the people on board and on the ground, stated before any other objective. **Safety First sits above every other requirement of the TLAR**: no performance, environmental or economic objective may be traded against it.

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
| Safety objective per failure condition class | probability per flight hour | `source` | Safety assessment | The classes and their objectives come from the certification basis (CS 25.1309 and its acceptable means) |
| Development assurance approach | — | `decision` | Plan review | For example the process of ARP4754A, with the safety assessment of ARP4761 |
| Occupant protection and evacuation | s, number of exits | `source` | Analysis, demonstration | Emergency evacuation within the time the certification basis states |
| Hazards specific to the energy carrier | — | `decision` | Safety assessment | Fire, thermal runaway, cryogenic or toxic release: each carrier brings its own; see `000-460` |
| Crashworthiness of the energy storage | — | `source` | Analysis, test | Where the storage sits relative to the occupied volume |

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §3](../README.md#3-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

- A safety objective is never an `ambition`: it is a `source` or a `decision`.
- The hazards of a new energy carrier are listed even when no regulation states them yet; the certification basis then records how they are covered (`000-480`).

---

*Document footprint: S-ATLAS-000-410 · v0.1.0 · 2026-12-07 · Status: draft*
