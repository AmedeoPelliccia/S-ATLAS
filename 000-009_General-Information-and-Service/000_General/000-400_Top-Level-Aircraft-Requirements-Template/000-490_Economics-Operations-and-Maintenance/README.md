---
document_id: S-ATLAS-000-490
title: "000-490 — Economics, Operations and Maintenance"
code: 000-490
level: subdivision
group: 000-400
agnostic: true
status: draft
version: "0.2.3"
date: "2026-12-07"
---

# 000-490 — Economics, Operations and Maintenance

> **Subdivision:** `000-490` of [`000-400`](../README.md)
> **Status:** draft · **Agnostic:** yes

What the aircraft costs to operate and to maintain, and how it is operated, including reliability and dispatch, and growth and family potential (stretch and derivatives).

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
| Operating cost metric | per seat-km or per trip | `decision` | Analysis | With its definition and its cost basis year |
| Dispatch reliability | % | `decision` | Analysis, service data | — |
| Maintenance programme approach | — | `decision` | Analysis | For example a task analysis in the MSG-3 manner |
| Design service goal | cycles, hours, years | `decision` | Analysis, test | — |
| Crew complement | — | `decision` | Analysis | — |
| Growth and family potential | — | `decision` | Analysis | Stretch, shrink and derivative provisions the design keeps open; class-level provisions in `098` |

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §4](../README.md#4-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

- Economic values move fastest; record the date and the cost basis of each.
- Turnaround is stated once, in `000-450`, and referenced here.

---

*Document footprint: S-ATLAS-000-490 · v0.2.3 · 2026-12-07 · Status: draft*
