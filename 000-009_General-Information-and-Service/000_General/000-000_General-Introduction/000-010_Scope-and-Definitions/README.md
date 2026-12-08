---
document_id: S-ATLAS-000-010
title: "000-010 — Scope and Definitions"
code: 000-010
level: subdivision
group: 000-000
agnostic: true
status: draft
version: "0.3.1"
date: "2026-12-08"
---

# 000-010 — Scope and Definitions

> **Subdivision:** `000-010`
> **Status:** draft · **Agnostic:** yes

---

## Index

- [1. Scope](#1-scope)
  - [1.1 What Is Covered](#11-what-is-covered)
  - [1.2 What Is Not Covered](#12-what-is-not-covered)
- [2. Definitions](#2-definitions)
  - [2.1 Structural Terms](#21-structural-terms)
  - [2.2 Publication and Governance Terms](#22-publication-and-governance-terms)
  - [2.3 Doctrine Terms](#23-doctrine-terms)
  - [2.4 Evidence Terms](#24-evidence-terms)
- [Scope Boundary Diagram](#scope-boundary-diagram)
- [Glossary](#glossary)
- [References and Citations](#references-and-citations)

---

## 1. Scope

### 1.1 What Is Covered

This subdivision defines the scope of **master range `000–009` General Information and Service** and the controlled vocabulary used throughout that range and, by reference, throughout all of S-ATLAS band `000–099`.

The scope includes:

- The architectural standard layer (SSOT): S-ATLAS groups, subdivisions, and their governance.
- The programme publication layer (PUB): CSDB instances derived from the SSOT via impact studies.
- The lifecycle governance model (Q+ATLANTIDE LC-letter stages, LC-A through LC-N) as it applies to groups in this master range.
- The traceability linkage from subdivisions to requirements, evidence, and DMCs.

### 1.2 What Is Not Covered

- Programme-specific engineering requirements (these reside in programme CSDB instances).
- System-level design details (these reside in programme documentation; the master ranges `010–099` of this band hold the agnostic function slots of the systems).
- Regulatory compliance plans (these reside in each programme's certification documentation).

---

## 2. Definitions

### 2.1 Structural Terms

| Term | Definition |
|---|---|
| **Band** | The top-level numbering block of S-ATLAS. Band `000–099` is S-ATLAS. |
| **Master range** | A ten-chapter block within a band (e.g. `000–009`). Equivalent to a group of ATA chapters. |
| **Chapter** | `NNN`, a folder inside a master range (e.g. `000_General`); its number takes the form of an ATA chapter number. |
| **Group** | `NNN-S00`, a folder inside a chapter (e.g. `000-000`); the first digit of the section, the depth that ATA standardises. |
| **Subdivision** | `NNN-SD0`, a folder inside its group (e.g. `000-010`); S-ATLAS assigns the digit D, and the units digit stays 0. Each holds one file, its README. |
| **Closure group** | The group `NNN-900` of a chapter: evidence, glossary, register. |
| **Delta** | The subdivision `NNN-980` of the closure group, tagged `[G]`. In a chapter numbered after ATA it holds the topics ATA does not cover; in `060–099`, where no number carries an ATA meaning, the topics that find no place in the chapter's groups. A Delta topic that needs its own address takes another subdivision of the closure group, also tagged `[G]`, and `NNN-980` lists it. |

### 2.2 Publication and Governance Terms

| Term | Definition |
|---|---|
| **SSOT** | Single Source of Truth. The authoritative S-ATLAS repository. Programmes may not modify it; they only publish derived instances. |
| **PUB** | Programme publication. A CSDB instance derived from SSOT by impact study, containing programme-applicable DMCs. |
| **DMC** | Data Module Code. An S1000D identifier assigned to a PUB instance of an S-ATLAS subdivision. |
| **CSDB** | Common Source DataBase. The S1000D-compliant storage for programme data modules. |
| **Impact study** | The documented process by which a programme determines which S-ATLAS groups/subdivisions apply, and maps them to DMCs. |
| **LC-letter stage** | A product/CAD maturity phase in the Q+ATLANTIDE lifecycle model (LC-A Conceptual Design … LC-N Nature Sustainment), each closed by a `REV-<LC>_RELEASED` gate. |

### 2.3 Doctrine Terms

| Term | Definition |
|---|---|
| **SSOT+PUB** | The two-layer publication architecture: SSOT (this standard) and PUB (programme CSDB). |
| **Agnostic** | A content attribute meaning the subdivision contains no programme- or product-specific assumption. |
| **Baseline** | A governance status meaning the subdivision is formally approved and under change control. |

### 2.4 Evidence Terms

| Term | Definition |
|---|---|
| **IEF** | Integrity Evidence Framework. The evidence anchoring scheme used across Q+ATLANTIDE. |
| **SHA-256 anchor** | A cryptographic hash stamped at baseline to make a subdivision tamper-evident. |
| **Traceability record** | A structured link from a subdivision to its parent requirement, applicable standard, owner, and DMC. |

---

## Scope Boundary Diagram

```mermaid
graph LR
    subgraph "IN SCOPE — SSOT Layer"
        S1["S-ATLAS groups &amp; subdivisions"]
        S2["Numbering conventions"]
        S3["Governance &amp; lifecycle rules"]
        S4["Evidence &amp; traceability framework"]
        S5["ATA / iSpec 2200 / S1000D alignment"]
    end

    subgraph "OUT OF SCOPE — PUB / Programme Layer"
        O1["Programme engineering values"]
        O2["Airframe geometry / material specs"]
        O3["Operational procedures (PUB content)"]
        O4["Regulatory compliance decisions"]
        O5["Software config / detailed design"]
    end

    SSOT["S-ATLAS SSOT<br/>(this standard)"] --> S1 & S2 & S3 & S4 & S5
    PROG["Programme CSDB (PUB)"] --> O1 & O2 & O3 & O4 & O5
    SSOT -->|"impact study"| PROG

    style SSOT fill:#198754,color:#fff
    style PROG fill:#6f42c1,color:#fff
```

---

## Glossary

| Term / Acronym | Definition |
|---|---|
| **Band** | Top-level numbering block of S-ATLAS (e.g. `000–099`). |
| **Master range** | Ten-chapter block within a band (e.g. `000–009`). |
| **Chapter** | `NNN`, a folder inside a master range (e.g. `000_General`); its number takes the form of an ATA chapter number. |
| **Group** | `NNN-S00`, a folder inside a chapter (e.g. `000-000`); the first digit of the section, the depth that ATA standardises. |
| **Subdivision** | `NNN-SD0`, a folder inside its group (e.g. `000-010`); S-ATLAS assigns the digit D, and the units digit stays 0. Each holds one file, its README. |
| **Closure group** | The group `NNN-900` of a chapter: evidence, glossary, register. |
| **Delta** | The subdivision `NNN-980` of the closure group, tagged `[G]`. In a chapter numbered after ATA it holds the topics ATA does not cover; in `060–099`, where no number carries an ATA meaning, the topics that find no place in the chapter's groups. A Delta topic that needs its own address takes another subdivision of the closure group, also tagged `[G]`, and `NNN-980` lists it. |
| **SSOT** | Single Source of Truth — the authoritative S-ATLAS standard repository. |
| **PUB** | Programme publication — S1000D CSDB instance derived from SSOT. |
| **CSDB** | Common Source DataBase — S1000D-compliant programme document store. |
| **DMC** | Data Module Code — S1000D identifier for a programme data module. |
| **Impact study** | Documented process mapping S-ATLAS groups to programme DMCs. |
| **LC-letter stage** | Q+ATLANTIDE lifecycle maturity phase (LC-A … LC-N). |
| **SSOT+PUB** | Two-layer publication architecture: SSOT standard + PUB programme instances. |
| **Agnostic** | No programme- or product-specific assumption. |
| **Baseline** | Formally approved; under change control. |
| **IEF** | Integrity Evidence Framework — evidence anchoring using SHA-256. |
| **SHA-256** | Cryptographic hash algorithm used for tamper-evident content anchoring. |
| **DPP** | Digital Product Passport — lifecycle sustainability data record for a physical product. |
| **ATA** | Air Transport Association of America, now Airlines for America (A4A) — publisher of ATA Spec 100 and iSpec 2200. |
| **S1000D** | International specification for technical publications (data modules, CSDBs). |

---

## References and Citations

| # | Reference | External Link | Applicability |
|---|---|---|---|
| R1 | Model Digital Constitution | [`00_MODEL-DIGITAL-CONSTITUTION/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/00_MODEL-DIGITAL-CONSTITUTION) | Constitutional authority for S-ATLAS; parent of all governance rules |
| R2 | ATA 100 / iSpec 2200 (Airlines for America) | <https://www.airlines.org/data/ispec-2200/> | Numbering and structure reference for bands, master ranges, chapters |
| R3 | S1000D Issue 4.2 | <https://www.s1000d.net/> | DMC, CSDB, and data module rules |
| R4 | IEF (Integrity Evidence Framework) | [`01-07-04-03_EVIDENCE-AND-PROVENANCE-IEF/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/01_OPTIONS_ARCHITECTURE/01-07_STANDARDS/01-07-04-03_EVIDENCE-AND-PROVENANCE-IEF) | Evidence anchoring and SHA-256 stamping rules |
| R5 | Q+ATLANTIDE Lifecycle Model | [`02_LIFECYCLE_MODEL/README.md`](https://github.com/AmedeoPelliccia/Q-plus-A/blob/main/02_LIFECYCLE_MODEL/README.md) | LC-letter stage definitions (LC-A through LC-N) |

---

*Document footprint: S-ATLAS-000-010 · v0.3.1 · 2026-12-08 · Status: draft · SHA-256: TBS*
