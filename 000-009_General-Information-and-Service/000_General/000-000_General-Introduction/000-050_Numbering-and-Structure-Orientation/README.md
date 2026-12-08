---
document_id: S-ATLAS-000-050
title: "000-050 — Numbering and Structure Orientation"
code: 000-050
level: subdivision
group: 000-000
agnostic: true
status: draft
version: "0.4.1"
date: "2026-12-08"
---

# 000-050 — Numbering and Structure Orientation

> **Subdivision:** `000-050`
> **Status:** draft · **Agnostic:** yes

---

## Index

- [1. Hierarchy](#1-hierarchy)
- [2. Level Definitions](#2-level-definitions)
  - [Level 1 — Band](#level-1--band)
  - [Level 2 — Master Range](#level-2--master-range)
  - [Level 3 — Chapter](#level-3--chapter)
  - [Level 4 — Group](#level-4--group)
  - [Level 5 — Subdivision](#level-5--subdivision)
- [3. Numbering Rule (×10)](#3-numbering-rule-10)
- [4. Naming Conventions](#4-naming-conventions)
- [5. Worked Example — Full Path](#5-worked-example--full-path)
- [Level Diagram](#level-diagram)
- [Glossary](#glossary)
- [References and Citations](#references-and-citations)

---

## 1. Hierarchy

S-ATLAS names a function by the folder that holds it. There are five levels:

```text
Band (this repository)  ──►  Master range  ──►  Chapter  ──►  Group  ──►  Subdivision
```

Each coded folder holds one file, its `README.md`. There are no flat subdivision files.

---

## 2. Level Definitions

### Level 1 — Band

| Attribute | Value |
|---|---|
| Code | `000–099` |
| Physical | This repository, one of the ten bands of Q+ATLANTIDE |

### Level 2 — Master Range

| Attribute | Value |
|---|---|
| Format | `0T0-0T9_<Title>`: ten consecutive chapters, from `0T0` to `0T9`; `T` is the tens digit |
| Example | `000-009_General-Information-and-Service` |
| Note | Previously called *code range* — that term is retired |

### Level 3 — Chapter

| Attribute | Value |
|---|---|
| Format | `NNN_<Title>` |
| Example | `000_General` |
| Numbering | The number takes the form of an ATA chapter number: ATA `CC` → `0CC` |

### Level 4 — Group

| Attribute | Value |
|---|---|
| Format | `NNN-S00_<Title>`, inside its chapter |
| Example | `000-000_General-Introduction` |
| Numbering | S is the first digit of the ATA section: the depth that ATA standardises |
| `-000` | The general group of the chapter |
| `-900` | The closure group of the chapter: evidence, glossary, register. Unrelated to ATA section `-90` (`000-060` §2.2) |
| `-980` | The Delta, a subdivision of the closure group, tagged `[G]`: in a chapter numbered after ATA, the topics ATA does not cover; in `060–099`, the topics that find no place in the chapter's groups |
| `-910` to `-970`, `-990` | Further subdivisions of the closure group. A Delta topic that needs its own address takes one of them, tagged `[G]`, and `-980` lists it |

### Level 5 — Subdivision

| Attribute | Value |
|---|---|
| Format | `NNN-SD0_<Title>`, inside its group |
| Example | `000-050_Numbering-and-Structure-Orientation` |
| Numbering | S-ATLAS assigns D, from 1 to 9; a group holds at most nine subdivisions |
| Units digit | Always 0 in the published taxonomy; the digits 1–9 are not assigned |
| Below | The unit or component level, the ATA subject (as in `32-41-00`), belongs to the programme, with the S1000D assembly code (`000-060` §4.1) |

---

## 3. Numbering Rule (×10)

An ATA chapter–section number `CC-SD`, written ×10, gives the form of the S-ATLAS number `0CC-SD0`:

| ATA form | S-ATLAS | Level |
|---|---|---|
| `00-00` | `000-000` | group |
| `05-10` | `005-100` | group |
| `05-50` | `005-500` | group |
| `32-40` | `032-400` | group |
| — (closure) | `000-900` | group |
| — (Delta) | `000-980` | subdivision |

**The rule gives the form, not the meaning.** ATA standardises the chapter and the first digit of the section; the ATA code does not reference the fourth digit (FAA, JASC code table). S-ATLAS assigns that digit to its own subdivisions, so a subdivision number can coincide with an ATA or JASC code of another meaning. An equivalence with ATA is declared only with the ATA entry, its edition and a comparison of meaning (`000-060`).

---

## 4. Naming Conventions

| Element | Rule | Example |
|---|---|---|
| Master-range folder | `<0T0-0T9>_<Title>` | `000-009_General-Information-and-Service` |
| Chapter folder | `<NNN>_<Title>` | `000_General` |
| Group folder | `<NNN-S00>_<Title>` | `000-000_General-Introduction` |
| Subdivision folder | `<NNN-SD0>_<Title>` | `000-050_Numbering-and-Structure-Orientation` |
| File | `README.md`, the only file of a coded folder | — |

The code and the title are joined by an underscore. Title words use **Title-Case-With-Hyphens** (each significant word capitalised; spaces replaced by hyphens).

---

## 5. Worked Example — Full Path

```text
S-ATLAS/                                                   ← band 000–099 (this repository)
└── 000-009_General-Information-and-Service/               ← master range
    └── 000_General/                                       ← chapter
        └── 000-000_General-Introduction/                  ← group
            └── 000-050_Numbering-and-Structure-Orientation/   ← subdivision
                └── README.md
```

---

## Level Diagram

```mermaid
graph TD
    T1["Level 1 — Band<br/>000–099<br/>this repository"]
    T2["Level 2 — Master range<br/>0T0-0T9_Title<br/>000-009_General-Information-and-Service"]
    T3["Level 3 — Chapter<br/>NNN_Title<br/>000_General"]
    T4["Level 4 — Group<br/>NNN-S00_Title<br/>000-000_General-Introduction"]
    T5["Level 5 — Subdivision<br/>NNN-SD0_Title<br/>000-050_Numbering-and-Structure-Orientation"]

    T1 -->|"10 master ranges"| T2
    T2 -->|"10 chapters"| T3
    T3 -->|"up to 10 groups"| T4
    T4 -->|"up to 9 subdivisions"| T5

    style T1 fill:#0d6efd,color:#fff
    style T2 fill:#198754,color:#fff
    style T3 fill:#6f42c1,color:#fff
    style T4 fill:#fd7e14,color:#fff
    style T5 fill:#20c997,color:#fff
```

---

## Glossary

| Term / Acronym | Definition |
|---|---|
| **Band** | Top-level S-ATLAS numbering block (e.g. `000–099`). |
| **Master range** | Ten-chapter block within a band, coded `0T0–0T9`, where `T` is the tens digit. Previously called *code range* (retired term). |
| **Chapter** | `NNN`, a folder inside a master range (e.g. `000_General`); its number takes the form of an ATA chapter number. |
| **Group** | `NNN-S00`, a folder inside a chapter (e.g. `000-000`); the first digit of the section, the depth that ATA standardises. |
| **Subdivision** | `NNN-SD0`, a folder inside its group (e.g. `000-010`); S-ATLAS assigns the digit D, and the units digit stays 0. Each holds one file, its README. |
| **Closure group** | The group `NNN-900` of a chapter: evidence, glossary, register. |
| **Delta** | The subdivision `NNN-980` of the closure group, tagged `[G]`. In a chapter numbered after ATA it holds the topics ATA does not cover; in `060–099`, where no number carries an ATA meaning, the topics that find no place in the chapter's groups. A Delta topic that needs its own address takes another subdivision of the closure group, also tagged `[G]`, and `NNN-980` lists it. |
| **Numbering rule (×10)** | ATA `CC-SD` written ×10 gives the form `0CC-SD0`; the form, not the meaning. |
| **Code range** | Retired term for *master range*. |
| **ATA** | Air Transport Association of America, now Airlines for America (A4A) — publisher of ATA Spec 100 and iSpec 2200. |
| **iSpec 2200** | Airlines for America (formerly the Air Transport Association) information standards for aviation maintenance; they incorporate the former ATA Spec 100 and Spec 2100. |
| **SNS** | Standard Numbering System of S1000D: the system, sub-system, sub-sub-system and assembly codes of a data module code. |
| **Title-Case-With-Hyphens** | S-ATLAS naming convention for folder titles. |

---

## References and Citations

| # | Reference | External Link | Applicability |
|---|---|---|---|
| R1 | ATA 100 / iSpec 2200 (Airlines for America) | <https://www.airlines.org/data/ispec-2200/> | Chapter–section–subject numbering basis and section scaling reference |
| R2 | S1000D Issue 4.2 — SNS rules | <https://www.s1000d.net/> | Standard Numbering System (SNS) and its fit with group and subdivision numbering (`000-060` §4.1) |
| R3 | S-ATLAS Band README | [`S-ATLAS/README.md`](../../../../README.md) | Band-level numbering overview and master-range register |
| R4 | Master Range README | [`000-009_.../README.md`](../../../README.md) | Chapter-level group register |
| R5 | FAA — JASC code table | <https://sdrs.faa.gov/documents/JASC_Code.pdf> | Four-digit system codes; the ATA code does not reference the fourth digit |

---

*Document footprint: S-ATLAS-000-050 · v0.4.1 · 2026-12-08 · Status: draft · SHA-256: TBS*
