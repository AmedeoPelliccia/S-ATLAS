---
document_id: S-ATLAS-000-060
title: "000-060 — Standards Alignment ATA / iSpec 2200"
code: 000-060
level: subdivision
group: 000-000
former_identifiers: [folder code 000-000-600, document_id S-ATLAS-000-000-006]
ata_ref: null
ata_ref_former: "00-00-06"
ata_ref_note: "The former value was assigned inside S-ATLAS and not read in an ATA source. The code is S-ATLAS numbering (x10) and declares no equivalence with ATA or JASC: an equivalence needs the ATA entry, its edition and a comparison of meaning (see 000-060)."
owner: Q-DATAGOV
agnostic: true
status: draft
status_former: "baseline (IEF anchor never stamped)"
version: "0.2.0"
date: "2026-12-07"
source: "Q-plus-A 4da4efdd, folder code 000-000-600"
---

# 000-060 — Standards Alignment ATA / iSpec 2200

> **Subdivision:** `000-060` · **ATA ref:** none declared (see `000-060`)
> **Owner:** Q-DATAGOV · **Status:** draft · **Agnostic:** yes

---

## Index

- [1. Purpose of This Subdivision](#1-purpose-of-this-subdivision)
- [2. ATA 100 Alignment](#2-ata-100-alignment)
  - [2.1 Chapter Mirror](#21-chapter-mirror)
  - [2.2 Section Mirror](#22-section-mirror)
  - [2.3 What S-ATLAS Adds](#23-what-s-atlas-adds)
  - [2.4 Chapters Reserved by ATA for Operators](#24-chapters-reserved-by-ata-for-operators)
- [3. iSpec 2200 Alignment](#3-ispec-2200-alignment)
- [4. S1000D Alignment](#4-s1000d-alignment)
  - [4.1 Data Module Codes](#41-data-module-codes)
  - [4.2 Issue Alignment](#42-issue-alignment)
  - [4.3 CSDB and SSOT+PUB](#43-csdb-and-ssotpub)
- [5. Standards Hierarchy](#5-standards-hierarchy)
- [Standards Hierarchy Diagram](#standards-hierarchy-diagram)
- [Glossary](#glossary)
- [References and Citations](#references-and-citations)

---

## 1. Purpose of This Subdivision

This subdivision documents how S-ATLAS aligns to, extends, and differs from the three principal technical publication and architecture standards used in aerospace: **ATA 100**, **iSpec 2200**, and **S1000D**.

---

## 2. ATA 100 Alignment

### 2.1 Chapter Mirror

S-ATLAS, the band `000–099` of Q+ATLANTIDE, takes the form of ATA chapter numbering: the S-ATLAS chapter `0CC` carries the number of ATA chapter `CC`. The other nine bands of Q+ATLANTIDE are not ATA chapters.

| S-ATLAS chapter | ATA chapter number (form) | S-ATLAS title |
|---|---|---|
| `000` | ATA 00 | General / Introduction |
| `001` | ATA 01 | Maintenance Policy |
| `002` | ATA 02 | Operations |
| `004` | ATA 04 | Airworthiness Limitations |
| … | … | … |

### 2.2 Section Mirror

S-ATLAS group and subdivision numbers take the form of ATA section numbers scaled by ×10. The correspondence is one of form, not of meaning. ATA standardises the chapter and the first digit of the section, and the ATA code does not reference the fourth digit (FAA, JASC code table). An S-ATLAS subdivision number can therefore coincide with an ATA or JASC code of another meaning: in the source tree, `032-410` is a main brake by wire, while JASC `3241` is the brake anti-skid section. An equivalence is declared entry by entry, with the ATA entry, its edition and a comparison of meaning.

| ATA form | S-ATLAS group |
|---|---|
| ATA 00-00 | `000-000` |
| ATA 05-10 | `005-100` |
| ATA 05-50 | `005-500` |

### 2.3 What S-ATLAS Adds

ATA 100 does not define architecture content for:
- Novel energy carriers (batteries, cryogenic hydrogen, ammonia, fuel cells)
- Digital Product Passports
- Lifecycle-phase sustainability accounting (LC-letter stages LC-A through LC-N)
- Post-retirement nature-sustainment

S-ATLAS adds **agnostic delta groups** (`NNN-900`) for each of these. These groups are formally labelled `[G]` and have no ATA equivalent.

### 2.4 Chapters Reserved by ATA for Operators

**Not verified.** The public secondary lists read on 2026-12-07 disagree on ATA chapters 01–04: some give them as reserved for airline use, others as Maintenance Policy, Operations, Support and Airworthiness Limitations. The text of iSpec 2200 has not been read. Until it is, the groups S-ATLAS defines in chapters `000`–`004` are **S-ATLAS-defined** (not ATA standard), and they are marked `†` in the group register.

---

## 3. iSpec 2200 Alignment

iSpec 2200 is the set of information standards for aviation maintenance of Airlines for America (formerly the Air Transport Association); it incorporates the former ATA Spec 100 and Spec 2100. Its relation to S1000D is not stated here from a source.

S-ATLAS aligns to iSpec 2200 by:

1. Using the form of the ATA chapter–section numbering as the basis for group and subdivision identifiers (`000-050`).
2. Structuring subdivisions as **data-module-equivalent content units**, each with a defined purpose, owner, and evidence anchor.
3. Ensuring every subdivision has a natural mapping to an S1000D System/Sub-system/Subject (SNS) code.

S-ATLAS does **not** prescribe iSpec 2200 mark-up tags within markdown files; mark-up is applied at PUB (CSDB) stage by the programme toolchain.

---

## 4. S1000D Alignment

### 4.1 Data Module Codes

Each S-ATLAS subdivision maps to a Data Module Code (DMC) in the programme CSDB. The canonical short form is:

```text
DMC-<PROGRAMME>-<code>
```

Examples:
- `DMC-<PROG>-000-010` — a programme CSDB module for subdivision `000-010`
- `DMC-<PROG>-004-900` — a programme CSDB module for the delta group `004-900`

Full S1000D Issue 4.2 DMC format adds Model Identification Code (MIC), System/Sub-system code, Disassembly Code, Information Code, and Applicability code; these are determined by the programme at PUB stage.

### 4.2 Issue Alignment

S-ATLAS is aligned to **S1000D Issue 4.2** as the baseline. Later issues may be adopted by individual programmes without requiring amendment to the SSOT, provided the SNS mapping remains valid.

*Note of 2026-12-07.* The latest released issue of S1000D is Issue 6. Whether S-ATLAS keeps Issue 4.2 as its baseline is open for the authority.

### 4.3 CSDB and SSOT+PUB

```text
S-ATLAS SSOT (this repository)
    └── impact study (programme)
        └── Programme CSDB / PUB (S1000D data modules)
```

The SSOT is not itself an S1000D CSDB. It is the upstream source that programmes transform into S1000D data modules. This separation is the **SSOT+PUB doctrine**.

---

## 5. Standards Hierarchy

```text
ICAO Annex 8 / CS-25 / Special Conditions   (regulatory, supreme for airworthiness)
    └── ATA 100 / iSpec 2200                 (documentation structure standard)
        └── S-ATLAS (SSOT)                   (agnostic architecture standard — this data set)
            └── Programme CSDB (PUB)         (programme-specific instantiation, S1000D)
```

S-ATLAS sits between iSpec 2200 and the programme CSDB. It does not override regulatory standards; it provides the architectural framework within which programme documentation is organised.

---

## Standards Hierarchy Diagram

```mermaid
graph TD
    REG["🏛️ ICAO Annex 8 / CS-25 / Special Conditions<br/>(Regulatory — supreme for airworthiness)"]
    ATA["📖 ATA 100 / iSpec 2200<br/>(Documentation structure standard)"]
    SATLAS["📐 S-ATLAS SSOT<br/>(Agnostic architecture standard)"]
    PUB["📦 Programme CSDB / PUB<br/>(S1000D data modules — programme-specific)"]

    REG -->|"airworthiness requirements"| ATA
    ATA -->|"chapter–section–subject structure"| SATLAS
    SATLAS -->|"impact study → DMC"| PUB

    style REG fill:#dc3545,color:#fff
    style ATA fill:#fd7e14,color:#fff
    style SATLAS fill:#0d6efd,color:#fff
    style PUB fill:#6f42c1,color:#fff
```

---

## Glossary

| Term / Acronym | Definition |
|---|---|
| **ATA 100** | ATA Spec 100, the former chapter-based aviation documentation specification, now incorporated in iSpec 2200. |
| **iSpec 2200** | Airlines for America (formerly the Air Transport Association) information standards for aviation maintenance; they incorporate the former ATA Spec 100 and Spec 2100. |
| **S1000D** | International specification for technical publications; defines data module codes and CSDB rules. |
| **DMC** | Data Module Code — S1000D identifier for a programme data module. |
| **MIC** | Model Identification Code — S1000D DMC component identifying the aircraft model. |
| **SNS** | System/Sub-system/Subject — S1000D code component aligning to ATA chapter-section-subject. |
| **CSDB** | Common Source DataBase — S1000D-compliant programme document store. |
| **SSOT** | Single Source of Truth — the authoritative S-ATLAS repository. |
| **PUB** | Programme publication — S1000D CSDB instance derived from SSOT via impact study. |
| **SSOT+PUB** | Two-layer publication architecture: SSOT standard + PUB programme instances. |
| **Delta group** | The group `NNN-900` of a chapter, for functions with no ATA equivalent; tagged `[G]`. |
| **DPP** | Digital Product Passport — lifecycle sustainability data record. |
| **LC-letter stage** | Q+ATLANTIDE lifecycle maturity phase (LC-A … LC-N). |
| **ICAO** | International Civil Aviation Organization — publisher of Annex 8 (Airworthiness). |
| **CS-25** | EASA Certification Specifications for Large Aeroplanes. |
| **Numbering form** | S-ATLAS numbers take the form of ATA numbers scaled by ×10; no equivalence of meaning is implied. |

---

## References and Citations

| # | Reference | External Link | Applicability |
|---|---|---|---|
| R1 | ATA 100 / iSpec 2200 (Airlines for America) | <https://www.airlines.org/data/ispec-2200/> | Primary documentation structure standard S-ATLAS mirrors |
| R2 | S1000D Issue 4.2 | <https://www.s1000d.net/> | Data module, CSDB, DMC, and SNS rules |
| R3 | ICAO Annex 8 — Airworthiness of Aircraft | <https://www.icao.int/safety/airnavigation/nationalitymarks/annexes_booklet/annex8.pdf> | Regulatory ceiling above all documentation standards |
| R4 | EASA CS-25 Large Aeroplanes | <https://www.easa.europa.eu/en/document-library/certification-specifications/cs-25-large-aeroplanes> | Primary certification basis for large aircraft programmes |
| R5 | FAA AC 25.1309-1A | <https://rgl.faa.gov/Regulatory_and_Guidance_Library/rgAdvisoryCircular.nsf/0/99c827db969ed18e852569b90069e99c/$FILE/AC25.1309-1A.pdf> | System design and analysis guidance for complex systems |
| R6 | FAA — JASC code table | <https://sdrs.faa.gov/documents/JASC_Code.pdf> | Four-digit system codes; the ATA code does not reference the fourth digit |
| R7 | S-Series — S1000D | <https://s-series.org/s1000d> | Latest released issue: Issue 6 (read 2026-12-07) |

---

*Document footprint: S-ATLAS-000-060 · v0.2.0 · 2026-12-07 · Owner: Q-DATAGOV · Status: draft · SHA-256: TBS*
