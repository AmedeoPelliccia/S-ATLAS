---
document_id: S-ATLAS-000-460
title: "000-460 — Energy Carrier and Ground Infrastructure"
code: 000-460
level: subdivision
group: 000-400
agnostic: true
status: draft
version: "0.2.3"
date: "2026-12-07"
---

# 000-460 — Energy Carrier and Ground Infrastructure

> **Subdivision:** `000-460` of [`000-400`](../README.md)
> **Status:** draft · **Agnostic:** yes

Which energy carriers the programme admits or excludes, and what they need on the ground. The template chooses none.

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
| Energy carriers admitted and excluded | — | `decision` | — | Each exclusion with the act that decided it |
| Specific energy and energy density of each carrier | Wh/kg, Wh/l | `source or assumption` | — | At the level that counts: cell, pack, tank and system |
| Time to take on energy | min | `decision` | Demonstration | Within the turnaround of `000-450` |
| Ground infrastructure needed | — | `decision` | — | Power, storage and handling at the airport |
| Hazards of the carrier | — | `decision` | Safety assessment | Carried into `000-410` |

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §4](../README.md#4-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

- Quote a specific energy with its level: a laboratory cell, a certified pack and an installed system are three different numbers.
- The template is agnostic: it names no carrier as preferred.

---

*Document footprint: S-ATLAS-000-460 · v0.2.3 · 2026-12-07 · Status: draft*
