---
document_id: S-ATLAS-000-470
title: "000-470 — Environmental Objectives and Well-to-Wake"
code: 000-470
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

# 000-470 — Environmental Objectives and Well-to-Wake

> **Subdivision:** `000-470` of [`000-400`](../README.md) · **ATA ref:** none declared
> **Status:** draft · **Agnostic:** yes

What the aircraft must achieve for the climate and the environment, each objective with a metric, a threshold and a verification.

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
| CO₂ metric | per the standard | `source` | Analysis, test | ICAO Annex 16 Volume III and the aeroplane CO₂ standard of the certification basis |
| Noise | EPNdB | `source` | Test | ICAO Annex 16 Volume I and CS-36 |
| Engine emissions (NOx, nvPM) | per the standard | `source` | Test | ICAO Annex 16 Volume II and CS-34, where they apply to the propulsion |
| Non-CO₂ effects (contrails) | — | `ambition or decision` | Analysis | The metric the programme chooses, stated with its uncertainty |
| Well-to-wake assessment | per functional unit | `decision` | Analysis | A life-cycle assessment to ISO 14040 and 14044, with its system boundary |
| Circularity and end of life | % | `ambition or decision` | Analysis | Recovery and recycling at retirement |

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §3](../README.md#3-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

- A sustainability commitment, however it is worded, is written as an objective with a criterion, a threshold and a verification. Until it is verified it stays an `ambition`.
- State the system boundary of every well-to-wake figure; without it two figures cannot be compared.

---

*Document footprint: S-ATLAS-000-470 · v0.1.0 · 2026-12-07 · Status: draft*
