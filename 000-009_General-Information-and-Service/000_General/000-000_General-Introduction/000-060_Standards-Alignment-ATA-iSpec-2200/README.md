---
document_id: S-ATLAS-000-060
title: "000-060 — Standards Alignment ATA / iSpec 2200"
code: 000-060
level: subdivision
group: 000-000
agnostic: true
status: draft
version: "0.4.2"
date: "2026-12-09"
---

# 000-060 — Standards Alignment ATA / iSpec 2200

> **Subdivision:** `000-060`
> **Status:** draft · **Agnostic:** yes

---

## Index

- [1. Purpose of This Subdivision](#1-purpose-of-this-subdivision)
- [2. ATA 100 Alignment](#2-ata-100-alignment)
  - [2.1 Chapter Mirror](#21-chapter-mirror)
  - [2.2 Section Mirror](#22-section-mirror)
  - [2.3 What S-ATLAS Adds](#23-what-s-atlas-adds)
  - [2.4 Chapters Reserved by ATA for Operators](#24-chapters-reserved-by-ata-for-operators)
  - [2.5 Propulsion Chapters in ATA and S-ATLAS](#25-propulsion-chapters-in-ata-and-s-atlas)
  - [2.6 ATA Chapters Without an S-ATLAS Home](#26-ata-chapters-without-an-s-atlas-home)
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

**Section `-90`, the closure group and the Delta.** The ×10 rule writes an ATA section `CC-90` as `0CC-900`, the number of the closure group of the chapter; its Delta is `0CC-980`. Neither is related to ATA section `-90`. An ATA extended list, marked out of date, gives `20-90` as reserved for airline use and uses `-90` for systems in other chapters, for example `49-90` (APU oil) and `57-90` (wing folding). Where an ATA `-90` section has a counterpart in S-ATLAS, an explicit mapping places it; the ×10 rule never does. Wing folding, for example, sits at `057-450`, in the wing-tip group.

### 2.3 What S-ATLAS Adds

ATA 100 does not define architecture content for:
- Novel energy carriers (batteries, cryogenic hydrogen, ammonia, fuel cells)
- Digital Product Passports
- Lifecycle-phase sustainability accounting (LC-letter stages LC-A through LC-N)
- Post-retirement nature-sustainment

S-ATLAS places them in chapters of its own or in the **agnostic Delta** of a chapter (`NNN-980`, inside the closure group `NNN-900`), labelled `[G]`. None has an ATA equivalent.

### 2.4 Chapters Reserved by ATA for Operators

**Not verified.** The public secondary lists read on 2026-12-07 disagree on ATA chapters 01–04: some give them as reserved for airline use, others as Maintenance Policy, Operations, Support and Airworthiness Limitations. The text of iSpec 2200 has not been read. Until it is, the groups S-ATLAS defines in chapters `000`–`004` are **S-ATLAS-defined** (not ATA standard), and they are marked `†` in the group register.

### 2.5 Propulsion Chapters in ATA and S-ATLAS

In `060–089` the numbers coincide with ATA chapters of another meaning. ATA uses them for propellers, rotors and engines. S-ATLAS uses them for three propulsion classes: combustion of sustainable energy carriers (`060–069`), electric and hybrid-electric with every propulsor (`070–079`), alternative and emerging (`080–089`). The table sets the two side by side for ATA chapters 60 to 85.

- ATA titles come from public secondary lists (R6, R10). The text of iSpec 2200 has not been read.
- The last column gives the home of the ATA function. Rows 61 to 67 follow the decision of 2026-12-07: chapter `077` holds every propulsor, whatever drives it, with its drives, its folding and its flight control. The other rows are candidates found by title, not ratified. No row is a declared equivalence (§2.2).

| No. | ATA chapter (secondary lists) | S-ATLAS chapter of the same number | Candidate home of the ATA function, by title |
|---|---|---|---|
| 60 | Standard practices – propeller/rotor | `060` General and Range Doctrine | `020` Standard Maintenance Practices |
| 61 | Propellers/propulsors | `061` Powerplant Installation and Nacelle Integration | `077`, whatever drives the propulsor: `077-210` propellers, `077-110` ducted fans, `077-230` open rotors |
| 62 | Main rotor(s) | `062` Combustion Machinery | `077-220` Lift Rotors and Antitorque Rotors |
| 63 | Main rotor drive(s) | `063` Combustion Systems for Sustainable Carriers | `077-610` Rotor Drives, Gearboxes and Rotor Brakes |
| 64 | Tail rotor | `064` Carrier Delivery Metering and Conditioning | `077-220` Lift Rotors and Antitorque Rotors |
| 65 | Tail rotor drive | `065` Engine Air and Thermal Management | `077-610` Rotor Drives, Gearboxes and Rotor Brakes |
| 66 | Folding blades/pylon | `066` Control Monitoring and Indicating | `077-520` Blade and Pylon Folding |
| 67 | Rotors flight control | `067` Exhaust Emissions and Contrail Management | `077-720` Rotor Flight Control, Cyclic and Collective Pitch |
| 68 | Not assigned in the ATA lists read. S1000D Issue 7 lists a system 68, integrated flight and propulsion controls, in its maintained SNS (R12), as Issue 6 did (R11) | `068` Turbogenerators and Power Offtakes | — |
| 69 | Not assigned in the ATA lists read | `069` Lubrication Ignition Starting and Accessories | — |
| 70 | Standard practices – engine | `070` General and Range Doctrine | `020` Standard Maintenance Practices |
| 71 | Power plant | `071` Propulsion Architectures and Energy Management | `061` |
| 72 | Engine (turbine/turboprop, ducted or unducted fan) | `072` Electric Machines for Propulsion | `062` |
| 73 | Engine fuel and control | `073` Power Electronics and Conversion | `064`; control in `066` |
| 74 | Ignition | `074` Propulsion Energy Storage Systems | `069` |
| 75 | Air (bleed air) | `075` Fuel Cell Electric Powertrains | `065` |
| 76 | Engine controls | `076` Propulsion Power Distribution and Protection | `066` |
| 77 | Engine indicating | `077` Propulsors Installation and Distributed Integration | `066` |
| 78 | Exhaust | `078` Thermal Management of Electric Propulsion | `067` |
| 79 | Oil | `079` High Voltage Safety and System Evidence | `069` |
| 80 | Starting | `080` General Doctrine Maturity and Graduation | `069` |
| 81 | Turbines (reciprocating engines) | `081` Pressure Gain and Detonation Combustion | `062-800` Reciprocating and Rotary Combustion Machines |
| 82 | Water injection | `082` High Speed Airbreathing Propulsion | Not identified |
| 83 | Accessory gearboxes (engine driven) | `083` Electroaerodynamic and Ionic Propulsion | `068` power offtakes; `069` accessories |
| 84 | Propulsion augmentation | `084` Beamed and Remote Energy Propulsion | Not identified |
| 85 | The lists disagree: fuel cell systems (R10) or reciprocating engine (R6) | `085` Superconducting and Cryo Electric Propulsion | `075` for a fuel cell; `062-800` for a reciprocating engine |

The two gaps found on the source tree, the rotor functions of ATA 62–67 and the propellers of combustion engines, are closed by that decision. The candidate homes were searched by folder name; a function described inside a README under another name would not have been found.

### 2.6 ATA Chapters Without an S-ATLAS Home

S-ATLAS numbers `091`–`099` carry type-specific architecture classes, not the ATA meaning of chapters 91–99. ATA chapters 115 and 116 fall outside `000–099`. None of the functions below has a declared home. The lists read disagree on chapters 92–96, 98 and 99: some give them as reserved for airline use, others as military chapters (R10).

| ATA chapter (secondary lists) | Partial match in the source tree | Candidate home, proposed |
|---|---|---|
| 91 Charts | — | Open |
| 92 Electrical system installation, or electrical power multiplexing | — | Open |
| 93 Surveillance · 94 Weapon system · 96 Missiles, drones and telemetry · 99 Electronic warfare system | — | DTTA `200–299` (defence, electronic warfare) |
| 95 Crew escape and safety | `052-200` Emergency Exits and Escape Hatches, for civil exits | DTTA `200–299` for ejection and military crew escape |
| 97 Wiring reporting | `020-620` EWIS Components Inspections | Open |
| 98 Meteorological and atmospheric research | — | Open |
| 115 Flight simulator systems · 116 Flight simulator cueing system | — | DTCEC `300–399` (digital twins, XR), or open |

Each candidate is a proposal for the authority; none is ratified.

---

## 3. iSpec 2200 Alignment

iSpec 2200 is the set of information standards for aviation maintenance of Airlines for America (formerly the Air Transport Association); it incorporates the former ATA Spec 100 and Spec 2100. Its relation to S1000D is not stated here from a source.

S-ATLAS aligns to iSpec 2200 by:

1. Using the form of the ATA chapter–section numbering as the basis for group and subdivision identifiers (`000-050`).
2. Structuring subdivisions as **data-module-equivalent content units**, each with a defined purpose, owner, and evidence anchor.
3. Ensuring every subdivision has a natural mapping to an S1000D Standard Numbering System (SNS) code (§4.1).

S-ATLAS does **not** prescribe iSpec 2200 mark-up tags within markdown files; mark-up is applied at PUB (CSDB) stage by the programme toolchain.

---

## 4. S1000D Alignment

### 4.1 Data Module Codes

The S1000D Standard Numbering System (SNS) has three blocks (R8):

1. a system code of two or three characters;
2. one sub-system character and one sub-sub-system character;
3. an assembly code of two or four characters.

In a data module code (DMC), the SNS follows the model identification code and the system difference code. After it come the disassembly code and its variant, the information code and its variant, and the item location code (R9). None of these is an applicability code.

An S-ATLAS code fills the first two SNS blocks in form:

| S-ATLAS | SNS | Example `032-410` |
|---|---|---|
| Chapter `NNN` | System code, three characters | `032` |
| Group digit `S` | Sub-system code | `4` |
| Subdivision digit `D` | Sub-sub-system code | `1` |
| Units digit `0` | No SNS position | — |
| — | Assembly code, assigned by the programme | for example `00` or `0000` |

The fit is of form, as in §2.2. The maintained SNS of S1000D for air vehicles (chapter 8.2.5 of Issue 7, R12, and of Issue 6, R11) numbers its systems with two characters and gives them meanings of its own. A programme that uses S-ATLAS codes as a project SNS declares it; the three-character system code keeps such a project SNS distinct from the maintained one. A programme that uses the maintained SNS maps each S-ATLAS entry to it explicitly. The choice between the two, and every code from the assembly code on, belongs to the programme at PUB stage.

The short form names the programme module for an S-ATLAS entry; it is not an S1000D DMC:

```text
DMC-<PROGRAMME>-<code>
```

Examples:
- `DMC-<PROG>-000-010` — a programme CSDB module for subdivision `000-010`
- `DMC-<PROG>-004-980` — a programme CSDB module for the Delta `004-980`

### 4.2 Issue Alignment

S-ATLAS is aligned to **S1000D Issue 4.2** as the baseline. Later issues may be adopted by individual programmes without requiring amendment to the SSOT, provided the SNS mapping remains valid.

*Note of 2026-12-09.* The latest released issue of S1000D is Issue 7, dated 2026-07-16 (R12). The note of 2026-12-07 named Issue 6, read on a page that does not show the release (R7). On 2026-12-09 the authority moved the band's SToST reference on information architecture, B22, to Issue 7. Whether the baseline of this section moves from Issue 4.2 is still open for the authority: Issue 4.2 is named by the doctrine of master range `000–009` in Q-plus-A and by the references of `000-000`, `000-010`, `000-020`, `000-040`, `000-050`, `000-070` and `000-080`.

The SToST reference of this node, generated from the band register:

<!-- SToST:begin node=000-060 register=studies/research/band/stost_band.yaml views=studies/research/band/stost_band_views.md -->
<!-- Generated by stost_check.py --project-apply. Edit the register, not this block. -->

| Stage | Life Cycle Stage definition | Reader | Decision | Evidence needed | Home and reference |
|---|---|---|---|---|---|
| LC-A | Conceptual Design | Technical publications lead | Which standard numbering system do the data modules of the programme use, and how are the S-ATLAS codes mapped to it? | Programme business rules that name the SNS used and map each S-ATLAS code that a data module carries. | Programme publication architecture · [B28 · S1000D](../../../../studies/research/band/stost_band_views.md#b28) |
| LC-C | Detailed Design | Technical publications lead | For a pair of codes, do the S-ATLAS meaning and the external meaning coincide, overlap or differ? | The alignment table of 000-060, with a verdict for each pair of codes: same meaning, overlap or different. | S-ATLAS 000-060 · [B31 · ATA iSpec 2200](../../../../studies/research/band/stost_band_views.md#b31) |
| LC-C | Detailed Design | Technical publications lead | For a pair of codes, do the S-ATLAS meaning and the external meaning coincide, overlap or differ? | The alignment table of 000-060, with a verdict for each pair of codes: same meaning, overlap or different. | S-ATLAS 000-060 · [B30 · S1000D](../../../../studies/research/band/stost_band_views.md#b30) |

Register [stost_band.yaml](../../../../studies/research/band/stost_band.yaml) · Views [stost_band_views.md](../../../../studies/research/band/stost_band_views.md#000-060--standards-alignment-ata-ispec-2200)
<!-- SToST:end -->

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
| **SNS** | Standard Numbering System of S1000D: the system, sub-system, sub-sub-system and assembly codes of a data module code. |
| **CSDB** | Common Source DataBase — S1000D-compliant programme document store. |
| **SSOT** | Single Source of Truth — the authoritative S-ATLAS repository. |
| **PUB** | Programme publication — S1000D CSDB instance derived from SSOT via impact study. |
| **SSOT+PUB** | Two-layer publication architecture: SSOT standard + PUB programme instances. |
| **Closure group** | The group `NNN-900` of a chapter: evidence, glossary, register. |
| **Delta** | The subdivision `NNN-980` of the closure group, tagged `[G]`. In a chapter numbered after ATA it holds the topics ATA does not cover; in `060–099`, where no number carries an ATA meaning, the topics that find no place in the chapter's groups. A Delta topic that needs its own address takes another subdivision of the closure group, also tagged `[G]`, and `NNN-980` lists it. |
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
| R7 | S-Series — S1000D | <https://s-series.org/s1000d> | Gave Issue 6 as the latest released issue when read on 2026-12-07; Issue 7 is out (R12) |
| R8 | Markup UK 2018 — Standard Numbering System | <https://markupuk.org/2018/webhelp/ar02s03s01s04.html> | The three SNS blocks and their lengths (secondary) |
| R9 | Adobe FrameMaker S1000D help — Manage data modules | <https://help.adobe.com/en_US/framemaker/s1000d/WS9ad62b8fb4f8a997-1efe24c312e148fb61b-8000.html> | The DMC elements in order (secondary) |
| R10 | Wikipedia — ATA 100 | <https://en.wikipedia.org/wiki/ATA_100> | ATA chapter titles and an extended list marked out of date (secondary) |
| R11 | S1000D Issue 6, copy published by the Australian Defence Aviation Safety Authority | <https://dasa.defence.gov.au/sites/default/files/S1000D%20Issue%206.0%20dated%2019%20June%202024%20_%20LATEST.pdf> | Chapter 8.2.5, maintained SNS for air vehicles, engines and equipment; read in its table of contents |
| R12 | S1000D Issue 7, `S1000D-B6865-01000-00`, dated 2026-07-16; publishers ASD, AIA and the ATA e-Business Program | SToST reference [B28](../../../../studies/research/band/stost_band_views.md#b28) of the band register, with edition, locator, coverage and limit. Release announcement: <https://www.s-series.org/news-and-events/news/s1000d-issue-7-now-available-on-s1000dorg/> | Latest released issue. Chapter 8.2.5, maintained SNS for air vehicles, engines and equipment, Table 51 (system 68), read on 2026-12-09 on a copy supplied by the authority. Also the source of the band decision B22 |

---

*Document footprint: S-ATLAS-000-060 · v0.4.2 · 2026-12-09 · Status: draft · SHA-256: TBS*
