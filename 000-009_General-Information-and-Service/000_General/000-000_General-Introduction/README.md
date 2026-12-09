---
document_id: S-ATLAS-000-000
title: "000-000 — General Introduction"
code: 000-000
level: group
agnostic: true
status: draft
version: "0.3.2"
date: "2026-12-09"
---

# 000-000 — General Introduction

**S-ATLAS group README, with the overview of the group**

> **Path**
> `000-009_General-Information-and-Service/000_General/000-000_General-Introduction/`
>
> **Band:** `000–099` S-ATLAS (Sustainable Aviation Top-Level Architecture Schema)
> **Master range:** `000–009` General Information and Service
> **Chapter:** `000` (General)
> **Group:** `000-000`
> **Status:** draft · **Agnostic:** yes (programme/product-neutral)

---

## Index

- [Subdivision Set](#subdivision-set)
- [Group Diagram](#group-diagram)
- [Governance](#governance)
- [Navigation](#navigation)
- [Glossary](#glossary)
- [References and Citations](#references-and-citations)
- [Overview](#overview)

---

## Subdivision Set

This group is the **orientation entry point** for the entire S-ATLAS data set. It tells a reader what the schema is, why it exists, how it is numbered, how it relates to ATA 100 / iSpec 2200, how it is controlled, and how every subdivision ties back to evidence — **without assuming any energy carrier or airframe geometry**.

| Code | Folder | Purpose |
|---|---|---|
| `000-000` | [Overview](#overview) (this README) | What this group is; map of the rest |
| `000-010` | [`000-010_Scope-and-Definitions/`](000-010_Scope-and-Definitions/README.md) | Scope of the master range + core terms |
| `000-020` | [`000-020_Purpose-and-Mission/`](000-020_Purpose-and-Mission/README.md) | Why the standard exists |
| `000-030` | [`000-030_Programme-and-Product-Agnosticism/`](000-030_Programme-and-Product-Agnosticism/README.md) | The neutral-standard principle |
| `000-040` | [`000-040_How-to-Use-This-Architecture-and-Data-Set/`](000-040_How-to-Use-This-Architecture-and-Data-Set/README.md) | Reading order, navigation, tags |
| `000-050` | [`000-050_Numbering-and-Structure-Orientation/`](000-050_Numbering-and-Structure-Orientation/README.md) | Master range → chapter → group → subdivision |
| `000-060` | [`000-060_Standards-Alignment-ATA-iSpec-2200/`](000-060_Standards-Alignment-ATA-iSpec-2200/README.md) | ATA / iSpec 2200 / S1000D relationship |
| `000-070` | [`000-070_Document-Control-and-Configuration/`](000-070_Document-Control-and-Configuration/README.md) | Versioning, change control, SSOT+PUB |
| `000-080` | [`000-080_Traceability-and-Evidence-Index/`](000-080_Traceability-and-Evidence-Index/README.md) | Subdivision → requirement → evidence → DMC |
| `000-090` | [`000-090_SToST-and-Node-README-Templates/`](000-090_SToST-and-Node-README-Templates/README.md) | SToST and one README template per profile |

---

## Group Diagram

```mermaid
graph LR
    README["📋 README<br/>Group Index"] --> I000["000-000<br/>Overview"]
    README --> I001["000-010<br/>Scope & Definitions"]
    README --> I002["000-020<br/>Purpose & Mission"]
    README --> I003["000-030<br/>Agnosticism"]
    README --> I004["000-040<br/>How to Use"]
    README --> I005["000-050<br/>Numbering"]
    README --> I006["000-060<br/>Standards Alignment"]
    README --> I007["000-070<br/>Document Control"]
    README --> I008["000-080<br/>Traceability Index"]
    README --> I009["000-090<br/>SToST and Templates"]

    style README fill:#0d6efd,color:#fff
    style I000 fill:#198754,color:#fff
    style I007 fill:#6f42c1,color:#fff
    style I008 fill:#6f42c1,color:#fff
```

---

## Governance

Governed under the **SSOT+PUB** doctrine. Lifecycle stages follow the Q+ATLANTIDE LC-letter model (LC-A through LC-N). This group is **SSOT**; programme CSDBs are **PUB**.

---

## Navigation

| Up | Sideways |
|---|---|
| [`000_General/README.md`](../README.md) | [`000-400_Top-Level-Aircraft-Requirements-Template/`](../000-400_Top-Level-Aircraft-Requirements-Template/) |
| [`000-009_General-Information-and-Service/README.md`](../../README.md) | The groups `000-100`, `000-200`, `000-300` and `000-900` are not yet audited: see the chapter README |
| [`S-ATLAS/README.md`](../../../README.md) | |

---

## Glossary

| Term / Acronym | Definition |
|---|---|
| **S-ATLAS** | Sustainable Aviation Top-Level Architecture Schema — agnostic architecture standard for aviation systems. |
| **SSOT** | Single Source of Truth — the authoritative S-ATLAS repository; programmes may not modify it. |
| **PUB** | Programme publication — an S1000D CSDB instance derived from SSOT via impact study. |
| **SSOT+PUB** | Two-layer publication architecture: SSOT (this standard) and PUB (programme CSDB). |
| **Group** | `NNN-S00`, a folder inside a chapter (e.g. `000-000`); the first digit of the section, the depth that ATA standardises. |
| **Subdivision** | `NNN-SD0`, a folder inside its group (e.g. `000-010`); S-ATLAS assigns the digit D, and the units digit stays 0. Each holds one file, its README. |
| **Band** | Top-level numbering block. Band `000–099` is S-ATLAS. |
| **Master range** | A ten-chapter block within a band (e.g. `000–009`). |
| **ATA** | Air Transport Association of America, now Airlines for America (A4A) — publisher of ATA Spec 100 and iSpec 2200. |
| **DMC** | Data Module Code — an S1000D identifier assigned to a PUB instance of an S-ATLAS subdivision. |
| **CSDB** | Common Source DataBase — S1000D-compliant storage for programme data modules. |
| **Q-DATAGOV** | The Q-Division responsible for S-ATLAS content governance. |
| **LC-letter stage** | Q+ATLANTIDE lifecycle maturity phase (LC-A Conceptual Design … LC-N Nature Sustainment). |
| **IEF** | Integrity Evidence Framework — the evidence anchoring scheme using SHA-256 hashes. |
| **Agnostic** | Content attribute: no programme- or product-specific assumption. |
| **iSpec 2200** | Airlines for America (formerly the Air Transport Association) information standards for aviation maintenance; they incorporate the former ATA Spec 100 and Spec 2100. |
| **S1000D** | International specification for technical publications; defines data module codes and CSDB rules. |
| **Closure group** | The group `NNN-900` of a chapter: evidence, glossary, register. |
| **Delta** | The subdivision `NNN-980` of the closure group, tagged `[G]`. In a chapter numbered after ATA it holds the topics ATA does not cover; in `060–099`, where no number carries an ATA meaning, the topics that find no place in the chapter's groups. A Delta topic that needs its own address takes another subdivision of the closure group, also tagged `[G]`, and `NNN-980` lists it. |
| **SAF** | Sustainable Aviation Fuel. |

---

## References and Citations

| # | Reference | External Link | Applicability |
|---|---|---|---|
| R1 | Model Digital Constitution | [`00_MODEL-DIGITAL-CONSTITUTION/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/00_MODEL-DIGITAL-CONSTITUTION) | Constitutional authority for all S-ATLAS content |
| R2 | ATA 100 / iSpec 2200 (Airlines for America) | <https://www.airlines.org/data/ispec-2200/> | Chapter–section–subject numbering basis |
| R3 | S1000D Issue 4.2 | <https://www.s1000d.net/> | Data module and DMC rules |
| R4 | ICAO Annex 8 — Airworthiness of Aircraft | <https://www.icao.int/safety/airnavigation/nationalitymarks/annexes_booklet/annex8.pdf> | Supreme airworthiness regulatory reference |
| R5 | S-ATLAS Band README | [`S-ATLAS/README.md`](../../../README.md) | Band governance, all master ranges |
| R6 | EASA CS-25 | <https://www.easa.europa.eu/en/document-library/certification-specifications/cs-25-large-aeroplanes> | Primary airworthiness certification basis for large aircraft (from the overview) |

---

## Overview

# 000-000 — General Introduction

> **Group:** `000-000`
> **Status:** draft · **Agnostic:** yes

This overview is the map of group `000-000`. It orients a new reader to the purpose and layout of the entire S-ATLAS data set and to this group's role within it.

---

### Index of the Overview

- [1. What S-ATLAS Is](#1-what-s-atlas-is)
- [2. Why This Group Exists](#2-why-this-group-exists)
- [3. Scope of This Data Set](#3-scope-of-this-data-set)
- [4. S-ATLAS Hierarchy](#4-s-atlas-hierarchy)
- [5. Structure of This Group](#5-structure-of-this-group)
- [6. Reading Order](#6-reading-order)
- [Glossary](#glossary)
- [References and Citations](#references-and-citations)

---

### 1. What S-ATLAS Is

**S-ATLAS** (Sustainable Aviation Top-Level Architecture Schema) is a programme- and product-**agnostic** architectural standard for aviation systems. It defines functions, limits, zones, and intervals in neutral terms — terms that hold true regardless of whether the aircraft uses battery-electric, hydrogen, ammonia, SAF, hybrid, or any other energy carrier, and regardless of airframe geometry (tube-and-wing, blended-wing-body, etc.).

S-ATLAS takes the chapter–section numbering form of **ATA 100 / iSpec 2200** (×10), so that a reader who knows ATA finds the way; an equivalence of meaning with an ATA entry is declared entry by entry, never assumed (`000-060`). Where ATA has no equivalent — primarily for novel energy carriers and sustainability accounting — S-ATLAS places the function in the **agnostic Delta** of the chapter: the subdivision `NNN-980` of the closure group `NNN-900`.

---

### 2. Why This Group Exists

Group `000-000` is the **entry point**. It exists so that any stakeholder — engineer, certifier, supplier, auditor, or programme manager — can answer the following questions before reading any other subdivision in the data set:

| Question | Subdivision that answers it |
|---|---|
| What is S-ATLAS and what does it cover? | [`000-000`](#overview) (this overview) |
| What terms and scope apply? | [`000-010`](000-010_Scope-and-Definitions/README.md) |
| Why does this standard exist? | [`000-020`](000-020_Purpose-and-Mission/README.md) |
| How is it kept neutral across programmes? | [`000-030`](000-030_Programme-and-Product-Agnosticism/README.md) |
| How do I navigate and use it? | [`000-040`](000-040_How-to-Use-This-Architecture-and-Data-Set/README.md) |
| How is it numbered? | [`000-050`](000-050_Numbering-and-Structure-Orientation/README.md) |
| How does it relate to ATA / iSpec 2200? | [`000-060`](000-060_Standards-Alignment-ATA-iSpec-2200/README.md) |
| How is it version-controlled? | [`000-070`](000-070_Document-Control-and-Configuration/README.md) |
| How does each subdivision trace to evidence? | [`000-080`](000-080_Traceability-and-Evidence-Index/README.md) |
| How do I document a node and the standards behind it? | [`000-090`](000-090_SToST-and-Node-README-Templates/README.md) |

---

### 3. Scope of This Data Set

S-ATLAS covers **band `000–099`** — the top-level architecture schema — and is organised into ten **master ranges** (`000–009` through `090–099`). This group resides in master range `000–009` (General Information and Service), chapter `000` (General), code section `000-000`.

The data set is:

- **A single-source-of-truth (SSOT)** standard. Programmes publish it into their own CSDBs (PUB) via impact studies; they do not modify the SSOT.
- **Lifecycle-governed**: artefact maturity follows the Q+ATLANTIDE LC-letter stages (LC-A Conceptual Design through LC-N Nature Sustainment).
- **Certification-ready**: every subdivision is structured to support traceability from architecture to requirement, evidence, and Data Module Code (DMC).

---

### 4. S-ATLAS Hierarchy

```mermaid
graph TD
    BAND["Band 000–099<br/><b>S-ATLAS</b><br/>this repository"]
    MR["Master range 000–009<br/>General Information &amp; Service"]
    CH["Chapter 000<br/>General"]
    GR["Group 000-000<br/>General Introduction"]
    SUB["Subdivisions 000-010 … 000-090<br/>one README each"]

    BAND --> MR
    MR --> CH
    CH --> GR
    GR --> SUB

    style BAND fill:#0d6efd,color:#fff
    style MR fill:#198754,color:#fff
    style CH fill:#6f42c1,color:#fff
    style GR fill:#fd7e14,color:#fff
    style SUB fill:#20c997,color:#fff
```

---

### 5. Structure of This Group

```text
000-000_General-Introduction/
├── README.md                                        ← this group, with its overview
├── 000-010_Scope-and-Definitions/README.md
├── 000-020_Purpose-and-Mission/README.md
├── 000-030_Programme-and-Product-Agnosticism/README.md
├── 000-040_How-to-Use-This-Architecture-and-Data-Set/README.md
├── 000-050_Numbering-and-Structure-Orientation/README.md
├── 000-060_Standards-Alignment-ATA-iSpec-2200/README.md
├── 000-070_Document-Control-and-Configuration/README.md
├── 000-080_Traceability-and-Evidence-Index/README.md
└── 000-090_SToST-and-Node-README-Templates/README.md
```

---

### 6. Reading Order

For a first-time reader: `000-000` → `000-010` → `000-020` → `000-030` → `000-050` → `000-060` → `000-040` → `000-070` → `000-080`.

For a programme integrator binding S-ATLAS to a specific product: `000-030` → `000-060` → `000-070` → `000-080`.

For an auditor or certifier: `000-070` → `000-080` → `000-060`.

```mermaid
flowchart LR
    subgraph "First-Time Reader"
        A000["000-000 Overview"] --> A001["000-010 Scope"] --> A002["000-020 Purpose"] --> A003["000-030 Agnosticism"]
        A003 --> A005["000-050 Numbering"] --> A006["000-060 Standards"] --> A004["000-040 Usage"]
        A004 --> A007["000-070 Control"] --> A008["000-080 Traceability"]
    end
```

---

*Document footprint: S-ATLAS-000-000 · v0.3.2 · 2026-12-09 · Status: draft · SHA-256: TBS*
