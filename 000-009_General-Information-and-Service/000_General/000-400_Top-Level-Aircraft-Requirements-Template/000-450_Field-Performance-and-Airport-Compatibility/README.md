---
document_id: S-ATLAS-000-450
title: "000-450 — Field Performance and Airport Compatibility"
code: 000-450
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

# 000-450 — Field Performance and Airport Compatibility

> **Subdivision:** `000-450` of [`000-400`](../README.md) · **ATA ref:** none declared
> **Status:** draft · **Agnostic:** yes

From which airports the aircraft operates and how it fits them.

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
| Take-off field length | m | `decision` | Analysis, flight test | At maximum take-off mass, at sea level in standard atmosphere and at a hot and high reference |
| Landing field length | m | `decision` | Analysis, flight test | At maximum landing mass |
| One engine or one power unit inoperative | — | `source` | Analysis, flight test | Climb gradients of the certification basis |
| Approach speed category | — | `source` | Analysis | ICAO aircraft approach category |
| Aerodrome reference code letter and span | letter, m | `decision` | Inspection | ICAO Annex 14; folding wing tips change the span on the ground, not in flight |
| Turnaround time | min | `decision` | Demonstration | Including the time to take on energy; see `000-460` |
| Pavement loading | — | `source` | Analysis | The ICAO pavement classification the airports use |

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §3](../README.md#3-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

- Field length, span and turnaround often decide the airports a programme can serve more than range does.
- A take-off demand counted by a screening convention is a `convention`; the field length that follows from it is not verified until the take-off is computed.

---

*Document footprint: S-ATLAS-000-450 · v0.1.0 · 2026-12-07 · Status: draft*
