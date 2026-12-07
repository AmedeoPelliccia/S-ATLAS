---
document_id: S-ATLAS-000-430
title: "000-430 — Range, Reserves and Alternate"
code: 000-430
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

# 000-430 — Range, Reserves and Alternate

> **Subdivision:** `000-430` of [`000-400`](../README.md) · **ATA ref:** none declared
> **Status:** draft · **Agnostic:** yes

How far the aircraft flies with which payload, and what it keeps in reserve.

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
| Range at design payload | km | `decision` | Mission analysis | On the requirement mission of `000-420` |
| Payload–range points | kg, km | `decision` | Mission analysis | Further points of the payload–range diagram |
| Final reserve and contingency | min, % | `source` | Mission analysis | From the operational rules that apply; for an energy carrier they do not yet cover, the programme states its own rule as a `decision` |
| Alternate distance | km | `assumption` | Mission analysis | With the reason for the value |
| Energy at the end of the mission | kWh or kg | `decision` | Analysis | What remains, and of which carrier, when the reserves are counted |

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §3](../README.md#3-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

- Reserves for batteries or hydrogen may not be covered by today's operational rules; that gap is recorded, not filled by analogy.
- Keep range and reserves on the same missions as `000-420`.

---

*Document footprint: S-ATLAS-000-430 · v0.1.0 · 2026-12-07 · Status: draft*
