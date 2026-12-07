---
document_id: S-ATLAS-000-480
title: "000-480 — Certification Basis and Special Conditions"
code: 000-480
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

# 000-480 — Certification Basis and Special Conditions

> **Subdivision:** `000-480` of [`000-400`](../README.md) · **ATA ref:** none declared
> **Status:** draft · **Agnostic:** yes

Against which specification the aircraft is certified, and what that specification does not yet cover.

---

## What a programme states here

| Parameter | Unit | Usual basis | Verification | Note |
|---|---|---|---|---|
| Certification specification and amendment | — | `decision` | Certification plan | For example CS-25 at the amendment in force at application |
| Expected special conditions | — | `decision` | Agreement with the authority | For every technology the specification does not cover |
| Equivalent safety findings and elections | — | `decision` | Agreement with the authority | — |
| Operational rules the aircraft must allow | — | `source` | — | The air operations rules of the markets served |

Each line becomes one or more requirement records of the programme instance, with the fields of [`000-400` §3](../README.md#3-the-requirement-record). The *usual basis* is a guide; the instance declares the basis each value actually has.

## Guidance

- List what the specification does not cover as soon as it is known: those items are the long lead of the programme.
- A requirement whose verification depends on a special condition not yet agreed is marked as such.

---

*Document footprint: S-ATLAS-000-480 · v0.1.0 · 2026-12-07 · Status: draft*
