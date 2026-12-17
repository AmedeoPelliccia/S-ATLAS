# Aircraft Products Lifecycle Model

## 0. Lifecycle Flow, Milestone Gates, Evolution Loops & Retrofits

```mermaid
flowchart TB
    subgraph E1["1.1 Development Epoch"]
        LCA["LC-A: Concept Definition"] --> SRR{"SRR / MCR<br/>(Concept Freeze)"}
        SRR -- "Pass" --> LCB["LC-B: Preliminary Design"]
        LCB --> PDR{"PDR<br/>(Preliminary Design)"}
        PDR -- "Pass" --> LCC["LC-C: Detailed Design & DMU"]
        LCC --> CDR{"CDR<br/>(Critical Design)"}
        CDR -- "Pass" --> LCD["LC-D: Virtual & Rig Verification"]
        LCD --> TRR{"TRR<br/>(Test Readiness)"}
        TRR -. "V&V Design Loop" .-> LCB
    end

    subgraph E2["1.2 Green Aircraft Mfg & Cert"]
        TRR -- "Pass" --> LCE["LC-E: Prototype & Test Assembly"]
        LCE --> FF{"FF / FRR<br/>(First Flight)"}
        FF -- "Pass" --> LCF["LC-F: Ground & Flight Test"]
        LCF --> TCG{"TC Gate<br/>(Type Cert Approval)"}
        TCG -. "Flight Test Design Fix" .-> LCC
    end

    subgraph E3["1.3 Industrialization"]
        TCG -- "Pass" --> LCH["LC-H: Mfg Eng & Tooling"]
        LCH --> PRR{"PRR<br/>(Prod. Readiness)"}
        PRR -- "Pass" --> LCI["LC-I: Supply Chain & FAI"]
        LCI --> FAIG{"FAI / PCA<br/>(First Article)"}
        FAIG -- "Pass" --> LCJ["LC-J: Serial Production & Delivery"]
    end

    subgraph E4["1.4 Services, Ops & Evolution"]
        LCJ --> EIS{"EIS<br/>(Entry Into Service)"}
        EIS -- "Pass" --> LCK["LC-K: Fleet Operations & MRO"]
        LCK <--> LCL["LC-L: Continuing Airworthiness"]
        LCL <--> LCM["LC-M: Config & Change Mgmt"]
        LCM <--> LCN["LC-N: Product Evolution & Tech Insertion"]
        LCN --> TRLG{"TRL 6+ Gate<br/>(Tech Maturity)"}
        
        TRLG -. "Major Derivative / Spiral" .-> LCB
        TRLG -. "Production Line Cut-In" .-> LCJ
        LCM -. "In-Service Retrofit / STC / SB" .-> LCK
    end

    subgraph E5["1.5 End of Life, Retire & Reuse"]
        LCK --> LCO["LC-O: Phase-Out & Decommissioning"]
        LCO --> EOLS{"Part-Out vs<br/>Dismantle Gate"}
        EOLS -- "Harvest" --> LCP["LC-P: Part-Out & Recertification"]
        EOLS -- "Scrap" --> LCQ["LC-Q: Dismantling & Recycling"]
        LCP -. "Recertified Spares Reuse" .-> LCK
    end

    style E1 fill:#f0f4f8,stroke:#4a6fa5,stroke-width:2px
    style E2 fill:#e8f5e9,stroke:#388e3c,stroke-width:2px
    style E3 fill:#fff8e1,stroke:#fbc02d,stroke-width:2px
    style E4 fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    style E5 fill:#fbe9e7,stroke:#d84315,stroke-width:2px

    classDef gate fill:#ffffff,stroke:#222222,stroke-width:2px,color:#000000,font-weight:bold;
    class SRR,PDR,CDR,TRR,FF,TCG,PRR,FAIG,EIS,TRLG,EOLS gate;
```

---

## 1. Aircraft Epochs

### 1.1 Development Epoch
* **1.1.1 Concept Definition (LC-A)** – Market and mission requirements analysis, top-level aircraft requirements (TLAR), initial trade studies, and feasibility assessment.
  * *Gate:* **SRR / MCR** (System Requirements Review / Mission Concept Review).
  * *Standards & Regulations:* **SAE ARP4754B** (Aircraft/Systems Development), **INCOSE / ISO/IEC/IEEE 15288** (Systems Engineering Lifecycle), **ISO 14040/14044** & **IAEG Aerospace LCA Framework** (Eco-design & initial environmental baseline).
* **1.1.2 Preliminary Design (LC-B)** – Baseline architecture freeze, aerodynamic and structural sizing, systems integration definition, and initial supplier selection.
  * *Gate:* **PDR** (Preliminary Design Review).
  * *Standards & Regulations:* **SAE ARP4754B**, **SAE ARP4761A** (Safety Assessment Process – FHA/PSSA), **EASA CS-25 / FAA 14 CFR Part 25** (Certification Specifications & Airworthiness Standards), **EASA Part 21 Subpart J** (DOA – Design Organisation Approval).
* **1.1.3 Detailed Design & Digital Mock-Up (LC-C)** – Full 3D CAD/PLM definition, stress and fatigue analysis, interface control documents (ICDs), and critical design review (CDR).
  * *Gate:* **CDR** (Critical Design Review).
  * *Standards & Regulations:* **ISO 10303 (STEP AP242)** (3D Model-Based Definition & PLM exchange), **RTCA DO-178C / EUROCAE ED-12C** (Airborne Software), **RTCA DO-254 / EUROCAE ED-80** (Airborne Electronic Hardware), **AS9100 / EN 9100** (Aerospace Quality Management), **NAS9300 / LOTAR** (Long Term Archiving).
* **1.1.4 Virtual & Rig Verification (LC-D)** – Iron-bird integration rigs, hardware-in-the-loop (HIL) simulation, and structural/component coupon testing.
  * *Gate:* **TRR** (Test Readiness Review).
  * *Standards & Regulations:* **RTCA DO-160G / EUROCAE ED-14G** (Environmental Conditions and Test Procedures), **SAE ARP4754B** (Verification & Validation), **MIL-STD-810** (Environmental Engineering & Lab Tests, where applicable).

### 1.2 Green Aircraft Manufacturing and Certification
* **1.2.1 Prototype & Flight-Test Article Assembly (LC-E)** – Build of the structural test airframe and first flight-test aircraft ("green" airframe prior to customer cabin completion).
  * *Gate:* **FF / FRR** (First Flight / Flight Readiness Review).
  * *Standards & Regulations:* **EASA Part 21 Subpart F / Subpart G** (Production without/with POA), **AS9100 / EN 9100**, **NAS412** (Foreign Object Damage/Debris – FOD Prevention).
* **1.2.2 Ground & Flight Test Campaign (LC-F)** – Static/fatigue ground testing, first flight, envelope expansion, and system performance verification.
  * *Standards & Regulations:* **EASA Part 21 Subpart P** (Permit to Fly), **EASA CS-25 / FAA Part 25 Subpart B** (Flight) & **Subpart C** (Structure), **FAA AC 25-7D** (Flight Test Guide for Certification of Transport Category Airplanes).
* **1.2.3 Type Certification & Airworthiness Approval (LC-G)** – Regulatory compliance demonstration (EASA CS-25 / FAA Part 25), Type Certificate (TC) issuance, and Production Organisation Approval (POA).
  * *Gate:* **TC Gate** (Type Certificate & POA Issuance).
  * *Standards & Regulations:* **EASA Part 21 Subpart B / FAA 14 CFR Part 21 Subpart B** (Type Certificates), **EASA Part 21 Subpart G** (POA), **ICAO Annex 8** (Airworthiness of Aircraft) & **Annex 16** (Environmental Protection – Noise & Emissions).

### 1.3 Industrialization
* **1.3.1 Manufacturing Engineering & Tooling Readiness (LC-H)** – Production line design, jig/fixture qualification, automation/robotics setup, and industrial rate readiness.
  * *Gate:* **PRR** (Production Readiness Review).
  * *Standards & Regulations:* **AS9103 / EN 9103** (Variation Management of Key Characteristics), **AS9145 / EN 9145** (APQP & PPAP – Advanced Product Quality Planning), **ISO 9001 / AS9100**.
* **1.3.2 Supply Chain Ramp-Up & First Article Inspection (LC-I)** – Tier-1/Tier-2 supplier qualification, AS9102 First Article Inspection (FAI), and logistics flow validation.
  * *Gate:* **FAI / PCA** (First Article Inspection / Physical Configuration Audit).
  * *Standards & Regulations:* **AS9102 / EN 9102** (First Article Inspection Requirements), **AS9120 / EN 9120** (Aerospace Distributors), **Nadcap (PRI)** (Special Processes Accreditation – NDT, Heat Treating, Composites, Coatings).
* **1.3.3 Serial Production, Cabin Completion & Delivery (LC-J)** – Rate production on the Final Assembly Line (FAL), painting, customer cabin outfitting, acceptance flights, and Certificate of Airworthiness (CoA) handover.
  * *Gate:* **EIS** (Entry Into Service & First Customer Delivery).
  * *Standards & Regulations:* **EASA Part 21 Subpart H** (Certificates of Airworthiness – EASA Form 52 / Form 25), **FAA 14 CFR Part 21 Subpart H** (Standard Airworthiness Certificates – FAA Form 8100-2), **EASA CS-25 Subpart D** (Cabin Interiors & Flammability).

### 1.4 Services, Operations, Change Management, Continuous Airworthiness and Optimizations
* **1.4.1 Entry-into-Service (EIS) & Fleet Operations (LC-K)** – Flight operations, line and base maintenance (MRO), spare parts provisioning, and health monitoring.
  * *Standards & Regulations:* **EASA Part-M / Part-145** & **FAA 14 CFR Part 43 / Part 121 / Part 145** (Maintenance & MRO), **ATA iSpec 2200 / ASD S1000D** (Technical Publications), **ASD S2000M** (Material Management), **ATA MSG-3** (Scheduled Maintenance Development).
* **1.4.2 Continuing Airworthiness Management (LC-L)** – CAMO oversight, Airworthiness Directives (ADs), Service Bulletins (SBs), and life-limited parts tracking.
  * *Standards & Regulations:* **EASA Part-CAMO / Part-M** (Continuing Airworthiness Management), **EASA Part 21 Subpart A** (Airworthiness Directives – ADs & Occurrence Reporting), **FAA 14 CFR Part 39** (ADs), **ATA Spec 2000** (E-Business & Parts Traceability).
* **1.4.3 Configuration & Change Management (LC-M)** – Engineering change requests (ECRs), Supplemental Type Certificates (STCs), avionics/cabin retrofits, and continuous performance/sustainability upgrades.
  * *Standards & Regulations:* **EASA Part 21 Subpart D / E** & **FAA 14 CFR Part 21 Subpart D / E** (Changes to Type Certificates & STCs), **SAE EIA-649C** (Configuration Management Standard), **ISO 10007** (Configuration Management).
* **1.4.4 Product Evolution, Technology Insertion & Incremental Design (LC-N)** – Technology Readiness Level (TRL) maturity assessments, R&D spiral design loops, major/minor type design changes, derivative model engineering, and seamless integration of new technologies onto active production lines and in-service fleets.
  * *Gate:* **TRL 6+ Gate** (Technology Maturity & System/Subsystem Prototype Demonstration).
  * *Standards & Regulations:* **ISO 16290 / NASA-ESA TRL Definitions** (Technology Readiness Level Assessment), **EASA Part 21.A.101 / FAA 14 CFR § 21.101** (Changed Product Rule – CPR), **SAE ARP4754B** (Incremental Systems Engineering), **AS9145** (APQP for design changes).

### 1.5 End of Life, Retire and Reuse
* **1.5.1 Fleet Phase-Out & Decommissioning (LC-O)** – Lease return checks, aircraft storage/preservation, and deregistration from national registries.
Usa el código con precaución.
• Gate: Part-Out vs Dismantle Gate (Asset Valuation & End-of-Life Disposition Decision).
• Standards & Regulations: IATA Guidance Material and Best Practices for Aircraft Leases, ICAO Annex 7 (Aircraft Nationality and Registration Marks), EASA Part-M / FAA AC 43-16A (Aircraft Storage & Preservation Programs).
• 1.5.2 Part-Out, Recertification & Component Reuse (LC-P) – Harvesting high-value engines, landing gear, and avionics for recertification (EASA Form 1 / FAA 8130-3) and secondary-market reuse.
	• Standards & Regulations: AFRA BMP (Aircraft Fleet Recycling Association – Best Management Practices for Disassembly), ASA-100 (Aviation Suppliers Association Quality System), FAA AC 21-29D (Detecting and Reporting Suspected Unapproved Parts – SUP), EASA Form 1 / FAA Form 8130-3 (Authorized Release Certificates).
• 1.5.3 Airframe Dismantling, Recycling & Disposal (LC-Q) – Hazardous material draining, aluminum/titanium/composite sorting and recycling, and compliant waste disposal.
	• Standards & Regulations: AFRA BMP (Accreditation for Aircraft Recycling), EU Waste Framework Directive (2008/98/EC) & EU REACH Regulation (EC 1907/2006) (Hazardous substances handling), ISO 14001 (Environmental Management Systems), SAE AIR7501 (End-of-life lifecycle data).

Ecco le due sezioni formattate correttamente in codice Markdown pronto per essere copiato e incollato:
markdown
## 2. Milestone Gates Summary Matrix

| Gate | Phase Exit | Deliverable Chiave (Exit Criteria) | Ente / Ruolo Approvatore |
| :--- | :--- | :--- | :--- |
| **SRR / MCR** | `LC-A` → `LC-B` | Top-Level Aircraft Requirements (TLAR), Concept of Operations (ConOps), Business Case, Initial LCA Baseline | Program Director, Chief Engineer, Product Strategy Board |
| **PDR** | `LC-B` → `LC-C` | Frozen External Lines & Baseline Architecture, Functional Hazard Assessment (FHA), Preliminary ICDs, Certification Basis Application | Chief Engineer, Head of Design Organisation (HDO / DOA), EASA/FAA (Certification Basis) |
| **CDR** | `LC-C` → `LC-D` | Released 3D Digital Mock-Up (DMU), Stress/Fatigue Reports, System Safety Assessment (PSSA/SSA), SW/HW Design Artifacts (DO-178C/254) | Chief Engineer, Independent Verification Team (CVE – Compliance Verification Engineers) |
| **TRR** | `LC-D` → `LC-E` | Iron-Bird & HIL Rig Test Reports, DO-160G Qualification Reports, Ground/Flight Test Plans & Instrumentation Definition | Chief Engineer, Head of Flight Test, Airworthiness Office |
| **FF / FRR** | `LC-E` → `LC-F` | Prototype Conformity Statement, Permit to Fly (PtF), Flight Test Safety Readiness Audit, Ground Vibration & Taxi Test Clearance | Head of Flight Test, Chief Test Pilot, EASA/FAA (Permit to Fly) |
| **TC Gate** | `LC-F` → `LC-G` | Type Inspection Authorization (TIA) & Report, Full Certification Compliance Matrix, Type Certificate (TC) & Production Organisation Approval (POA) | **EASA / FAA** (Regulatory Authority), Head of DOA, Accountable Manager |
| **PRR** | `LC-H` → `LC-I` | Qualified Jigs & Tooling, Manufacturing Execution System (MES) Validation, APQP/PPAP Readiness Package (AS9145), Rate Capacity Plan | VP Manufacturing / Industrial Director, Quality Director |
| **FAI / PCA** | `LC-I` → `LC-J` | AS9102 First Article Inspection Reports, Supplier Nadcap Audits, Physical Configuration Audit (PCA) Sign-off, As-Built = As-Designed Baseline | Quality Director, Configuration Management Board (CCB), POA Quality Manager |
| **EIS** | `LC-J` → `LC-K` | Statement of Conformity (EASA Form 52), Individual Certificate of Airworthiness (CoA), Customer Acceptance Flight Sign-off, Initial Spare & Tech Pubs Package (S1000D) | **National Aviation Authority (NAA)**, POA Holder, Customer Airline Representative |
| **TRL 6+ Gate** | `LC-N` → `LC-B/J` | Technology Readiness Assessment (TRA) Dossier, Representative Environment Prototype Demo, Changed Product Rule (CPR 21.101) Impact Analysis | R&D Director, Chief Engineer, Configuration Control Board (CCB) |
| **Part-Out vs Dismantle** | `LC-O` → `LC-P/Q` | Aircraft Technical Records & Back-to-Birth Traceability Audit, Residual Value Appraisal, Deregistration Certificate, Decommissioning Plan | Asset Owner / Lessor, CAMO Continuing Airworthiness Manager, AFRA Accredited Facility |

---

## 3. Aerospace Lifecycle & Regulatory Glossary

| Acronym / Term | Full Name | Definition & Lifecycle Context |
| :--- | :--- | :--- |
| **AD** | Airworthiness Directive | Mandatory regulatory notice issued by EASA/FAA requiring corrective actions on an aircraft, engine, or component to resolve an unsafe condition (`LC-L`). |
| **AFRA** | Aircraft Fleet Recycling Association | Global trade association setting Best Management Practices (BMP) and accreditation standards for environmentally sustainable aircraft disassembly and recycling (`LC-P`, `LC-Q`). |
| **APQP / PPAP** | Advanced Product Quality Planning / Production Part Approval Process | Structured quality framework (standardized in aerospace by **AS9145**) ensuring manufacturing processes and suppliers can consistently meet engineering requirements at rate (`LC-H`, `LC-N`). |
| **CAMO** | Continuing Airworthiness Management Organisation | Approved organization responsible for managing and monitoring the ongoing airworthiness, maintenance schedules, and AD/SB compliance of an operating fleet (`LC-L`). |
| **CCB** | Configuration Control Board | Cross-functional governance committee responsible for evaluating, approving, or rejecting engineering changes and configuration baselines (`LC-I`, `LC-M`, `LC-N`). |
| **CDR** | Critical Design Review | Formal gate confirming that the detailed design (`LC-C`) meets all performance, safety, and certification requirements, authorizing prototype build (`LC-E`). |
| **CoA** | Certificate of Airworthiness | Official document issued by a National Aviation Authority (NAA) authorizing an individual aircraft to operate in commercial/civil service (`LC-J`). |
| **CPR** | Changed Product Rule | Regulatory rule (**EASA 21.A.101 / FAA § 21.101**) determining whether a modified aircraft must comply with the latest airworthiness standards or may retain its original certification basis (`LC-N`). |
| **CVE** | Compliance Verification Engineer | Independent specialist within a DOA authorized to verify and sign off that design data complies with applicable certification specifications (`LC-C`, `LC-G`). |
| **DMU** | Digital Mock-Up | Complete, associative 3D CAD/PLM virtual representation of the aircraft used for clash detection, ergonomics, assembly simulation, and configuration management (`LC-C`). |
| **DOA** | Design Organisation Approval | Regulatory approval (**EASA Part 21 Subpart J**) recognizing an organization's capability and privileges to design aircraft/parts and demonstrate compliance (`LC-B`, `LC-G`). |
| **ECR** | Engineering Change Request | Formal proposal to modify a released drawing, specification, or configuration item during production or in-service operations (`LC-M`). |
| **EIS** | Entry Into Service | Milestone marking the handover of the first serial aircraft to a launch customer and the start of commercial revenue operations (`LC-J`, `LC-K`). |
| **FAI** | First Article Inspection | Formal verification (**AS9102**) proving that the first serial production part matches all engineering drawings, tolerances, and specifications (`LC-I`). |
| **FAL** | Final Assembly Line | Main industrial facility where major aircraft sections (fuselage, wings, empennage, engines) are joined, equipped, and tested (`LC-J`). |
| **FHA / PSSA / SSA** | Functional Hazard Assessment / Preliminary & System Safety Assessment | Progressive safety engineering analyses (**ARP4761A**) identifying failure conditions, severity classifications, and probability targets (`LC-B`, `LC-C`). |
| **HIL** | Hardware-in-the-Loop | Real-time testing technique connecting physical avionics/actuators to a virtual flight-dynamics simulation environment (`LC-D`). |
| **ICD** | Interface Control Document | Technical specification defining physical, electrical, software, and functional boundaries between two interacting systems or suppliers (`LC-B`, `LC-C`). |
| **LCA** | Life Cycle Assessment | Standardized methodology (**ISO 14040/14044**) quantifying the environmental footprint (emissions, energy, materials) from raw material extraction to disposal (`LC-A`, `LC-Q`). |
| **LOTAR** | Long Term Archiving and Retrieval | Aerospace standard (**NAS9300 / EN 9300**) ensuring 3D CAD/PDM digital product data remains readable and legally valid over a 50+ year aircraft lifecycle (`LC-C`). |
| **MBSE** | Model-Based Systems Engineering | Formalized application of digital modeling (e.g., SysML) to support system requirements, design, analysis, and V&V throughout the lifecycle (`LC-A`–`LC-D`). |
| **MRO** | Maintenance, Repair, and Overhaul | Approved maintenance organizations (**Part-145**) performing scheduled checks, component repairs, and modifications on operational aircraft (`LC-K`). |
| **MSG-3** | Maintenance Steering Group – 3 | Industry logic methodology used to develop initial scheduled maintenance programs and inspection intervals for new aircraft types (`LC-K`). |
| **Nadcap** | National Aerospace and Defense Contractors Accreditation Program | Industry-managed accreditation program auditing critical special manufacturing processes (e.g., NDT, composites, welding, heat treatment) (`LC-I`). |
| **PCA** | Physical Configuration Audit | Formal examination verifying that the "as-built" physical aircraft matches its "as-designed" technical documentation (`LC-I`). |
| **PDR** | Preliminary Design Review | Formal gate validating the baseline aircraft architecture, sizing, and system allocations before committing to detailed engineering (`LC-B`). |
| **PLM** | Product Lifecycle Management | Enterprise information system managing all product data, BOMs, CAD models, and workflows from concept to retirement (`LC-A`–`LC-Q`). |
| **POA** | Production Organisation Approval | Regulatory approval (**EASA Part 21 Subpart G**) authorizing a manufacturer to produce aircraft/parts in conformity with approved design data and issue Form 52 / Form 1 (`LC-E`, `LC-G`). |
| **PRR** | Production Readiness Review | Gate confirming that manufacturing tooling, facilities, quality systems, and supply chains are ready for rate production (`LC-H`). |
| **PtF** | Permit to Fly | Temporary airworthiness authorization (**EASA Part 21 Subpart P**) allowing a non-certified prototype or test aircraft to conduct flight tests (`LC-F`). |
| **SB** | Service Bulletin | Document issued by the OEM recommending or requiring inspections, component replacements, or modifications on in-service aircraft (`LC-L`, `LC-M`). |
| **SRR / MCR** | System Requirements Review / Mission Concept Review | Initial gate confirming that market needs and top-level requirements are well-defined and feasible to start preliminary design (`LC-A`). |
| **STC** | Supplemental Type Certificate | Regulatory approval (**Part 21 Subpart E**) granted to a third party (or OEM) for a major modification to an already certified aircraft type (`LC-M`). |
| **SUP** | Suspected Unapproved Parts | Components lacking valid airworthiness traceability or suspected of counterfeit origin, strictly screened during part-out and MRO (`LC-P`). |
Usa el código con precaución.
| **TC** | Type Certificate | Primary regulatory certificate (Part 21 Subpart B) attesting that the type design of an aircraft meets all applicable airworthiness and environmental standards (`LC-G`). |
| **TLAR** | Top-Level Aircraft Requirements | High-level performance, payload, range, airfield, and economic targets defining a new aircraft program (`LC-A`). |
| **TRL** | Technology Readiness Level | Standardized 1-to-9 scale (ISO 16290) measuring the maturity of a technology from basic principles (TRL 1) to flight-proven operation (`TRL 9`) (`LC-N`). |
| **TRR**| Test Readiness Review | Gate certifying that test articles, rigs, instrumentation, and safety procedures are ready before starting formal verification testing (`LC-D`). |

