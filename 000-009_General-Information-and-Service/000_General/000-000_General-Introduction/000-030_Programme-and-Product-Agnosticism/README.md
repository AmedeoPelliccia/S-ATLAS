---
document_id: S-ATLAS-000-030
title: "000-030 — Programme and Product Agnosticism"
code: 000-030
level: subdivision
group: 000-000
agnostic: true
status: draft
version: "0.3.1"
date: "2026-12-08"
---

# 000-030 — Programme and Product Agnosticism

> **Subdivision:** `000-030`
> **Status:** draft · **Agnostic:** yes

---

## Index

- [1. The Neutral-Standard Principle](#1-the-neutral-standard-principle)
- [2. What Agnosticism Means in Practice](#2-what-agnosticism-means-in-practice)
  - [2.1 Function Slots, Not Technology Slots](#21-function-slots-not-technology-slots)
  - [2.2 Programme Binding via Impact Study](#22-programme-binding-via-impact-study)
  - [2.3 The Delta for Novel Functions](#23-the-delta-for-novel-functions)
- [3. What Breaks Agnosticism](#3-what-breaks-agnosticism)
- [4. Programme Instantiations](#4-programme-instantiations)
- [Agnosticism Binding Diagram](#agnosticism-binding-diagram)
- [Glossary](#glossary)
- [References and Citations](#references-and-citations)

---

## 1. The Neutral-Standard Principle

S-ATLAS is **agnostic by design**. No group, subdivision, or definition in the standard assumes a specific energy carrier, airframe geometry, propulsion architecture, or programme identity. Every slot is defined in terms of **function, limit, zone, or interval** — not in terms of a specific technology realising it.

This principle is constitutional. It is not a preference that a programme may override.

---

## 2. What Agnosticism Means in Practice

### 2.1 Function Slots, Not Technology Slots

An S-ATLAS group defines *what* a function is and *what* must be documented about it. It does not define *how* the function is realised. Examples:

| S-ATLAS slot (agnostic) | Example binding: battery-electric architecture | Example binding: liquid-hydrogen architecture |
|---|---|---|
| `000-980` — Sustainability, lifecycle & DPP framing | Battery-electric DPP; LC-letter lifecycle accounting | Hydrogen DPP; well-to-wake H₂ lifecycle |
| `004-980` — Energy-carrier & storage airworthiness limits | Battery + power-electronics limits (CS-23/25 + SC) | Cryo-tank + fuel-cell stack limits (novel SC) |
| `008-980` — Energy-carrier mass & CG effects | Battery mass distribution; pack layout CG model | LH₂ low-density mass + boil-off CG shift |

### 2.2 Programme Binding via Impact Study

A programme **binds** each S-ATLAS slot to its real technology through an **impact study**. The impact study is stored in the programme's own documentation, outside S-ATLAS. It maps:

```text
S-ATLAS group/subdivision  ──(impact study)──►  Programme DMC
                                        Programme-specific engineering value
                                        Applicable certification basis
```

The S-ATLAS SSOT does not change when a binding is made. Only the programme's PUB (CSDB) changes.

### 2.3 The Delta for Novel Functions

Where ATA has no equivalent function slot, S-ATLAS places the function in the **agnostic Delta** of the chapter: the subdivision `NNN-980` of the closure group `NNN-900`, labelled `[G]` (green-architecture delta). In `060–099`, where no number carries an ATA meaning, the Delta holds the topics that find no place in the chapter's groups. A Delta topic that needs its own address takes another subdivision of the closure group, also tagged `[G]`, and `NNN-980` lists it. The Delta is part of the standard; programmes bind it exactly as they bind any other subdivision.

---

## 3. What Breaks Agnosticism

A subdivision is **not agnostic** if it:

- Names a specific energy carrier (battery, hydrogen, …) as an assumption rather than an example.
- Names a specific airframe geometry as a constraint.
- Contains a programme identifier in the normative body of the subdivision.
- References a specific certification special condition that is not universally applicable.

Agnosticism violations are **defects** in the SSOT and must be raised as change requests under the document-control process ([`000-070`](../000-070_Document-Control-and-Configuration/README.md)).

---

## 4. Programme Instantiations

The programmes that instantiate S-ATLAS, their energy carriers and their geometries are recorded in their own repositories, never here. An example binding in this repository names a technology, never a programme.

---

## Agnosticism Binding Diagram

```mermaid
graph LR
    subgraph "SSOT — Agnostic Standard"
        NODE["S-ATLAS Group/Subdivision<br/>(function slot — no technology assumed)"]
    end

    subgraph "Impact Studies (per programme)"
        IS1["Programme A impact study"]
        IS2["Programme B impact study"]
        IS3["Programme C impact study"]
    end

    subgraph "PUB — Programme CSDB"
        P1["Programme A DMC<br/>(battery-electric binding)"]
        P2["Programme B DMC<br/>(LH₂ binding)"]
        P3["Programme DMC<br/>(SAF / NH₃ / hybrid)"]
    end

    NODE -->|"read-only reference"| IS1 --> P1
    NODE -->|"read-only reference"| IS2 --> P2
    NODE -->|"read-only reference"| IS3 --> P3

    style NODE fill:#198754,color:#fff
    style IS1 fill:#0d6efd,color:#fff
    style IS2 fill:#0d6efd,color:#fff
    style IS3 fill:#0d6efd,color:#fff
    style P1 fill:#6f42c1,color:#fff
    style P2 fill:#6f42c1,color:#fff
    style P3 fill:#6f42c1,color:#fff
```

---

## Glossary

| Term / Acronym | Definition |
|---|---|
| **Agnostic** | No programme- or product-specific assumption; valid for any energy carrier and geometry. |
| **Function slot** | An S-ATLAS group/subdivision defined in terms of function, limit, zone, or interval — not technology. |
| **Closure group** | The group `NNN-900` of a chapter: evidence, glossary, register. |
| **Delta** | The subdivision `NNN-980` of the closure group, tagged `[G]`. In a chapter numbered after ATA it holds the topics ATA does not cover; in `060–099`, where no number carries an ATA meaning, the topics that find no place in the chapter's groups. A Delta topic that needs its own address takes another subdivision of the closure group, also tagged `[G]`, and `NNN-980` lists it. |
| **Impact study** | Documented process mapping S-ATLAS groups to programme-specific DMCs and engineering values. |
| **SSOT** | Single Source of Truth — the authoritative S-ATLAS repository; not modified by programmes. |
| **PUB** | Programme publication — S1000D CSDB instance reflecting programme-specific bindings. |
| **CSDB** | Common Source DataBase — S1000D document store for programme data modules. |
| **DMC** | Data Module Code — S1000D identifier for a programme data module. |
| **LH₂** | Liquid hydrogen — cryogenic aviation fuel. |
| **CG** | Centre of gravity. |
| **SAF** | Sustainable Aviation Fuel. |
| **NH₃** | Ammonia — alternative aviation fuel. |
| **CS-25** | EASA Certification Specifications for Large Aeroplanes. |
| **SC** | Special Condition — regulatory certification requirement beyond the standard CS. |

---

## References and Citations

| # | Reference | External Link | Applicability |
|---|---|---|---|
| R1 | Model Digital Constitution | [`00_MODEL-DIGITAL-CONSTITUTION/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/00_MODEL-DIGITAL-CONSTITUTION) | Constitutional basis for the agnosticism principle |
| R2 | ATA 100 / iSpec 2200 (Airlines for America) | <https://www.airlines.org/data/ispec-2200/> | Structure standard S-ATLAS mirrors with function-slot agnosticism |
| R3 | EASA CS-25 | <https://www.easa.europa.eu/en/document-library/certification-specifications/cs-25-large-aeroplanes> | Airworthiness basis for large-aircraft programmes (example binding) |
| R4 | Document Control subdivision 007 | [`000-070_Document-Control-and-Configuration/`](../000-070_Document-Control-and-Configuration/README.md) | Change request process for agnosticism-violation defects |

---

*Document footprint: S-ATLAS-000-030 · v0.3.1 · 2026-12-08 · Status: draft · SHA-256: TBS*
