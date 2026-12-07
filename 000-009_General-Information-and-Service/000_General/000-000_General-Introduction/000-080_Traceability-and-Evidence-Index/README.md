---
document_id: S-ATLAS-000-080
title: "000-080 — Traceability and Evidence Index"
code: 000-080
level: subdivision
group: 000-000
former_identifiers: [folder code 000-000-800, document_id S-ATLAS-000-000-008]
ata_ref: null
ata_ref_former: "00-00-08"
ata_ref_note: "The former value was assigned inside S-ATLAS and not read in an ATA source. The code is S-ATLAS numbering (x10) and declares no equivalence with ATA or JASC: an equivalence needs the ATA entry, its edition and a comparison of meaning (see 000-060)."
owner: Q-DATAGOV
agnostic: true
status: draft
status_former: "baseline (IEF anchor never stamped)"
version: "0.2.0"
date: "2026-12-07"
source: "Q-plus-A 4da4efdd, folder code 000-000-800"
ief_anchor:
  sha256: "<to-be-stamped-at-baseline>"
  stamped_at: "<ISO-8601 timestamp>"
  stamped_by: Q-DATAGOV
---

# 000-080 — Traceability and Evidence Index

> **Subdivision:** `000-080` · **ATA ref:** none declared (see `000-060`)
> **Owner:** Q-DATAGOV · **Status:** draft · **Agnostic:** yes

---

## Index

- [1. Purpose](#1-purpose)
- [2. Traceability Structure](#2-traceability-structure)
- [3. Subdivision Traceability Register — Group 000-000](#3-subdivision-traceability-register--group-000-000)
- [4. Evidence Anchor Protocol](#4-evidence-anchor-protocol)
- [5. DMC Mapping Notes](#5-dmc-mapping-notes)
- [6. Upstream Evidence References](#6-upstream-evidence-references)
- [Traceability Chain Diagram](#traceability-chain-diagram)
- [Glossary](#glossary)
- [References and Citations](#references-and-citations)

---

## 1. Purpose

This subdivision is the **traceability and evidence index** for group `000-000`. It records:

- The parent requirement that each subdivision satisfies.
- The applicable standard(s) each subdivision references.
- The IEF (Integrity Evidence Framework) anchor for each subdivision at baseline.
- The canonical DMC short-form for programme publications.

---

## 2. Traceability Structure

Each S-ATLAS subdivision has a four-link traceability chain:

```text
Subdivision (SSOT)
  └── Parent requirement (Model Digital Constitution / governing standard)
      └── Applicable standard reference (ATA chapter, CS-25 article, …)
          └── IEF evidence anchor (SHA-256 at baseline)
              └── Programme DMC (in programme CSDB / PUB)
```

---

## 3. Subdivision Traceability Register — Group 000-000

| Code | Folder | Parent requirement | Applicable standard | IEF anchor | DMC short-form |
|---|---|---|---|---|---|
| `000-000` | [Overview](../README.md#overview) | MDC — Orientation entry point for the data set | — | `<sha256: TBS>` | `DMC-<PROG>-000-000` |
| `000-010` | [`000-010_Scope-and-Definitions/`](../000-010_Scope-and-Definitions/README.md) | MDC — Scope and vocabulary control | — | `<sha256: TBS>` | `DMC-<PROG>-000-010` |
| `000-020` | [`000-020_Purpose-and-Mission/`](../000-020_Purpose-and-Mission/README.md) | MDC Preamble §2 — Foundational values | — | `<sha256: TBS>` | `DMC-<PROG>-000-020` |
| `000-030` | [`000-030_Programme-and-Product-Agnosticism/`](../000-030_Programme-and-Product-Agnosticism/README.md) | MDC — Agnosticism principle | — | `<sha256: TBS>` | `DMC-<PROG>-000-030` |
| `000-040` | [`000-040_How-to-Use-This-Architecture-and-Data-Set/`](../000-040_How-to-Use-This-Architecture-and-Data-Set/README.md) | MDC — Navigation and usage guide | — | `<sha256: TBS>` | `DMC-<PROG>-000-040` |
| `000-050` | [`000-050_Numbering-and-Structure-Orientation/`](../000-050_Numbering-and-Structure-Orientation/README.md) | MDC — Numbering convention | Numbering form of ATA (`000-060`) | `<sha256: TBS>` | `DMC-<PROG>-000-050` |
| `000-060` | [`000-060_Standards-Alignment-ATA-iSpec-2200/`](../000-060_Standards-Alignment-ATA-iSpec-2200/README.md) | MDC — Standards alignment | ATA 100; iSpec 2200; S1000D Issue 4.2 | `<sha256: TBS>` | `DMC-<PROG>-000-060` |
| `000-070` | [`000-070_Document-Control-and-Configuration/`](../000-070_Document-Control-and-Configuration/README.md) | MDC — Document control (article not assigned: the source cited Art. 4, which is Crossing Powers) | SSOT+PUB doctrine; IEF | `<sha256: TBS>` | `DMC-<PROG>-000-070` |
| `000-080` | (this subdivision) | MDC — Evidence index | IEF; S1000D DMC rules | `<sha256: TBS>` | `DMC-<PROG>-000-080` |

> **TBS** — To Be Stamped at formal baseline by Q-DATAGOV IEF tooling.
> **MDC** — Model Digital Constitution (`00_MODEL-DIGITAL-CONSTITUTION/`).
> **`<PROG>`** — Replaced by the programme identifier in the programme CSDB.

---

## 4. Evidence Anchor Protocol

At each formal baseline event:

1. Q-DATAGOV computes `SHA-256(<file-content>)` for each subdivision.
2. The hash is recorded in the subdivision's `ief_anchor` front-matter block.
3. The hash is also recorded in this index (column *IEF anchor*) and in the band-level evidence register.
4. The baseline timestamp and authorising officer are appended to the subdivision's change log.

Anchors marked `<sha256: TBS>` indicate the subdivision is approved in content but awaiting the formal stamping ceremony.

---

## 5. DMC Mapping Notes

| Rule | Detail |
|---|---|
| Short-form DMC | `DMC-<PROG>-<code>` — for internal cross-referencing |
| Full S1000D DMC | Constructed by the programme at PUB stage (adds MIC, disassembly code, info code, applicability) |
| Issue alignment | S1000D Issue 4.2 baseline; programme may adopt later issue in PUB without SSOT amendment |
| SNS alignment | Chapter `0CC` aligns to S1000D SNS system `CC`; sub-system and subject codes follow the group and subdivision numbers (not verified against the S1000D text: finding F-080-4) |

---

## 6. Upstream Evidence References

| Upstream artefact | Location | Relevance |
|---|---|---|
| Model Digital Constitution | [`00_MODEL-DIGITAL-CONSTITUTION/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/00_MODEL-DIGITAL-CONSTITUTION) | Constitutional authority for S-ATLAS |
| SSOT+PUB doctrine | [`000-070`](../000-070_Document-Control-and-Configuration/README.md) | Change-control and publication rules |
| IEF (Integrity Evidence Framework) | [`01-07-04-03_EVIDENCE-AND-PROVENANCE-IEF/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/01_OPTIONS_ARCHITECTURE/01-07_STANDARDS/01-07-04-03_EVIDENCE-AND-PROVENANCE-IEF) | Evidence anchoring scheme |
| ATA 100 / iSpec 2200 | [`01-07-02-02_ATA-iSpec-2200/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/01_OPTIONS_ARCHITECTURE/01-07_STANDARDS/01-07-02-02_ATA-iSpec-2200) | Numbering and structure reference |
| S1000D Issue 4.2 | [`01-07-02-01_S1000D/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/01_OPTIONS_ARCHITECTURE/01-07_STANDARDS/01-07-02-01_S1000D) | Data module and DMC rules |

---

## Traceability Chain Diagram

```mermaid
graph TD
    ITEM["🗒️ S-ATLAS Subdivision (SSOT)<br/>e.g. 000-010_Scope-and-Definitions/README.md"]
    MDC["⚖️ Parent Requirement<br/>(Model Digital Constitution)"]
    STD["📖 Applicable Standard<br/>(ATA chapter / CS-25 / S1000D)"]
    IEF["🔐 IEF Evidence Anchor<br/>SHA-256 hash at baseline"]
    DMC["📦 Programme DMC<br/>in CSDB / PUB<br/>DMC-&lt;PROG&gt;-000-010"]

    ITEM -->|"satisfies"| MDC
    ITEM -->|"references"| STD
    ITEM -->|"anchored by"| IEF
    ITEM -->|"published as"| DMC

    style ITEM fill:#0d6efd,color:#fff
    style MDC fill:#dc3545,color:#fff
    style STD fill:#fd7e14,color:#fff
    style IEF fill:#198754,color:#fff
    style DMC fill:#6f42c1,color:#fff
```

---

## Glossary

| Term / Acronym | Definition |
|---|---|
| **DMC** | Data Module Code — S1000D identifier for a programme data module. |
| **IEF** | Integrity Evidence Framework — evidence anchoring scheme using SHA-256 hashes. |
| **SHA-256** | Cryptographic hash algorithm; creates a tamper-evident content fingerprint. |
| **MDC** | Model Digital Constitution — constitutional parent of all S-ATLAS governance. |
| **SSOT** | Single Source of Truth — the authoritative S-ATLAS repository. |
| **PUB** | Programme publication — S1000D CSDB derived from SSOT via impact study. |
| **CSDB** | Common Source DataBase — S1000D document store for programme data modules. |
| **SNS** | System/Sub-system/Subject — S1000D code component. |
| **MIC** | Model Identification Code — S1000D DMC component identifying the aircraft model. |
| **TBS** | To Be Stamped — indicator that a SHA-256 anchor is pending formal baseline ceremony. |
| **Traceability chain** | Four-link structure: Subdivision → parent requirement → applicable standard → evidence → DMC. |
| **Baseline** | Formally approved; under change control; SHA-256 anchor stamped. |
| **Q-DATAGOV** | Q-Division responsible for S-ATLAS content governance and IEF stamping. |
| **Impact study** | Documented programme process mapping S-ATLAS groups to programme DMCs. |
| **ATA** | Air Transport Association of America, now Airlines for America (A4A) — publisher of ATA Spec 100 and iSpec 2200. |

---

## References and Citations

| # | Reference | External Link | Applicability |
|---|---|---|---|
| R1 | Model Digital Constitution | [`00_MODEL-DIGITAL-CONSTITUTION/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/00_MODEL-DIGITAL-CONSTITUTION) | Constitutional authority — parent requirement source for all subdivisions |
| R2 | IEF (Integrity Evidence Framework) | [`01-07-04-03_EVIDENCE-AND-PROVENANCE-IEF/`](https://github.com/AmedeoPelliccia/Q-plus-A/tree/main/01_OPTIONS_ARCHITECTURE/01-07_STANDARDS/01-07-04-03_EVIDENCE-AND-PROVENANCE-IEF) | SHA-256 anchoring and evidence stamping protocol |
| R3 | S1000D Issue 4.2 | <https://www.s1000d.net/> | DMC construction rules, SNS alignment, CSDB management |
| R4 | ATA 100 / iSpec 2200 (Airlines for America) | <https://www.airlines.org/data/ispec-2200/> | Numbering structure reference for SNS alignment |
| R5 | Document Control (subdivision 007) | [`000-070_Document-Control-and-Configuration/`](../000-070_Document-Control-and-Configuration/README.md) | IEF stamping ceremony and baseline event rules |

---

*Document footprint: S-ATLAS-000-080 · v0.2.0 · 2026-12-07 · Owner: Q-DATAGOV · Status: draft · SHA-256: TBS*
