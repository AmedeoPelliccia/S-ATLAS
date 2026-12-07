---
document_id: S-ATLAS-000-440
title: "000-440 — Cruise Point and Block Time"
code: 000-440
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

# 000-440 — Cruise Point and Block Time

> **Subdivision:** `000-440` of [`000-400`](../README.md) · **ATA ref:** none declared
> **Status:** draft · **Agnostic:** yes

At what speed and altitude the aircraft cruises, and how long the reference sectors take.

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
| Cruise speed | Mach or kt (TAS) | `decision` | Analysis, flight test | At the reference mass and altitude |
| Cruise altitude | ft | `decision` | Analysis | Initial and maximum |
| Time to climb | min | `decision` | Analysis | To the initial cruise altitude |
| Block time on reference sectors | min | `decision` | Analysis | Against a reference aircraft if the programme compares |
| Buffet and manoeuvre margin | g | `source` | Analysis, flight test | From the certification basis |

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §3](../README.md#3-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

- A cruise point taken as a working reference to compare configurations is an `assumption`, not a requirement. It becomes one only by an act of the authority.
- A slower cruise trades block time against energy; state both sides of the trade.

---

*Document footprint: S-ATLAS-000-440 · v0.1.0 · 2026-12-07 · Status: draft*
