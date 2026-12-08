---
document_id: S-ATLAS-000-420
title: "000-420 — Mission, Payload and Cabin"
code: 000-420
level: subdivision
group: 000-400
agnostic: true
status: draft
version: "0.2.3"
date: "2026-12-07"
---

# 000-420 — Mission, Payload and Cabin

> **Subdivision:** `000-420` of [`000-400`](../README.md)
> **Status:** draft · **Agnostic:** yes

What the aircraft carries and on which missions, including cabin comfort and accessibility. The mission set is the reference for every other subdivision.

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
| Passengers | seats | `decision` | Inspection of the cabin layout | With the class configuration |
| Seating arrangement | seats abreast, aisles | `decision` | Inspection | A single aisle serves at most three seats on each side (14 CFR 25.817 and its CS-25 counterpart) |
| Seat pitch and seat width | m | `decision` | Inspection | The comfort standard of the cabin |
| Accessibility | — | `decision` | Inspection, demonstration | Provisions for passengers with reduced mobility in boarding, seating, lavatory and movement in the cabin, by the rules of the markets served |
| Mass per passenger with baggage | kg | `source` | — | A standard mass, or a programme assumption stated as such |
| Cargo | kg, m³ | `decision` | Analysis | Volume and mass beside the passengers' baggage |
| Mission set and the role of each mission | — | `decision` | Analysis | For example a requirement mission that must close, a scoring mission for the metrics and a sensitivity mission; one mission, one role |

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §4](../README.md#4-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

- Name the role of each mission. A mission used to score a metric is not the mission the aircraft is sized on unless the programme says so.
- The cabin arrangement can be decided before the cabin width; record which one is decided and which one is still open.

---

*Document footprint: S-ATLAS-000-420 · v0.2.3 · 2026-12-07 · Status: draft*
