# Lifecycle Data-Base List

## 0. Data Architecture & Digital Thread Flow

```mermaid
flowchart LR
    subgraph DEV["Development & Cert (LC-A to LC-G)"]
        MBSE["1.1 Requirements & MBSE"] --> PLM["1. Lifecycle Stage Common SSOT<br/>(PLM / PDM / Digital Mock-Up)"]
        SIM["1.2 Simulation & V&V Data"] --> PLM
        CERT["1.3 Certification & Compliance Vault"] --> PLM
    end

    subgraph MFG["Industrialization (LC-H to LC-J)"]
        PLM <--> ERP["1.4 Manufacturing & As-Built DB<br/>(MES / ERP / QMS)"]
    end

    subgraph OPS["In-Service & Evolution (LC-K to LC-N)"]
        PLM --> CSDB["3. CSDB<br/>(Common Source DataBase - S1000D)"]
        ERP --> MRODB["1.5 Fleet Operations & MRO DB<br/>(CAMO / HUMS / e-Logbook)"]
        CSDB --> MRODB
        MRODB -. "In-Service Feedback & ECR" .-> PLM
    end

    subgraph RET["End of Life & Archive (LC-O to LC-Q)"]
        PLM --> CLDB["2. CLDB<br/>(Common Latent DataBase / LOTAR)"]
        ERP --> CLDB
        MRODB --> CLDB
        CLDB -. "Part-Out Traceability & Spares" .-> MRODB
        CLDB -. "Baseline Reuse for Derivatives" .-> PLM
    end

    style PLM fill:#e3f2fd,stroke:#1565c0,stroke-width:2px
    style CLDB fill:#f3e5f5,stroke:#6a1b9a,stroke-width:2px
    style CSDB fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
```

---

## 1. Lifecycle Stage Common SSOT (Single Source of Truth)
The federated repository (or central PLM/ALM/MES backbone) ensuring data uniqueness, traceability, and configuration consistency across all active lifecycle phases (`LC-A` → `LC-N`).

* **1.1 Requirements, MBSE & Architecture DB (`LC-A` – `LC-B`)**
  * *Content:* Top-Level Aircraft Requirements (TLAR), functional and logical SysML models, subsystem requirement allocations, and preliminary safety analyses (FHA).
  * *Reference Standards:* **ISO/IEC/IEEE 15288**, **OMG SysML**, **ReqIF** (Requirements Interchange Format), **SAE ARP4754B**.
* **1.2 Engineering BOM, CAD & Digital Mock-Up DB (`LC-B` – `LC-C`)**
  * *Content:* Engineering Bill of Materials (*eBOM*), native and neutral 3D CAD models (MBD/PMI), Interface Control Documents (ICDs), and airborne software/hardware configuration items.
  * *Reference Standards:* **ISO 10303 (STEP AP242)**, **RTCA DO-178C / DO-254**, **SAE EIA-649C** (Configuration Management).
* **1.3 Verification, Simulation & Certification Vault (`LC-C` – `LC-G`)**
  * *Content:* FEM/CFD simulation models, rig test results (*Iron-Bird*, *HIL*), flight test telemetry, regulatory Compliance Matrices, and DOA/CVE approved deliverables.
  * *Reference Standards:* **RTCA DO-160G**, **EASA Part 21 Subpart B/J**, **ISO 17025** (Test Laboratories).
* **1.4 Manufacturing, Supply Chain & As-Built DB (`LC-H` – `LC-J`)**
  * *Content:* Manufacturing Bill of Materials (*mBOM*), work instructions/routings, First Article Inspection (FAI) records, batch/serial number traceability (*As-Built Configuration*), and Certificates of Conformity (EASA Form 52 / Form 1).
  * *Reference Standards:* **AS9102** (FAI), **AS9145** (APQP/PPAP), **ISO 10303-239 (PLCS)**, **ISA-95** (MES-ERP integration).
* **1.5 Fleet Operations, MRO & Continuing Airworthiness DB (`LC-K` – `LC-N`)**
  * *Content:* *As-Maintained* configuration per Manufacturer Serial Number (MSN), Flight Hours and Flight Cycles (FH/FC), Life-Limited Parts (LLP) status, maintenance logs, Airworthiness Directive (AD) and Service Bulletin (SB) embodiment status, and health monitoring data (HUMS/ACMS).
  * *Reference Standards:* **ATA Spec 2000**, **ASD S2000M** (Material Management), **ASD S3000L** (Logistics Support Analysis), **EASA Part-CAMO / Part-145**.

---

## 2. CLDB (Common Latent DataBase)
The repository dedicated to **long-term preservation, configuration freezing, and historical retrieval** (*Long-Term Archiving & Retrieval*) of data no longer subject to active engineering changes, but governed by legal airworthiness mandates, OEM liability, industrial reuse, or end-of-life traceability.

* **2.1 Historical Configuration & Certification Archive (`LC-G` – `LC-Q`)**
  * *Content:* Frozen snapshots of approved baselines (TC, STC, Major/Minor Changes), structural stress dossiers, and certification compliance reports retained throughout the operational life of the fleet and beyond (typically > 50–70 years).
  * *Reference Standards:* **NAS9300 / EN 9300 (LOTAR)** (Long Term Archiving and Retrieval of Digital Technical Product Documentation), **ISO 14721 (OAIS)** (Open Archival Information System).
* **2.2 Dormant / Legacy Design & R&D Knowledge Base (`LC-A` – `LC-N`)**
  * *Content:* Discarded trade studies, unproduced prototype configurations, low-maturity technology demonstrators (TRL 1–5), and *Lessons Learned* reusable for future programs or derivative aircraft.
  * *Reference Standards:* **ISO 30401** (Knowledge Management Systems), **ISO 16290** (TRL).
* **2.3 Retired Fleet & Back-to-Birth Traceability Vault (`LC-O` – `LC-Q`)**
  * *Content:* Complete *Back-to-Birth* history of components harvested from retired aircraft (*Part-Out*), dismantling/recycling certificates, end-of-life Life Cycle Assessments (LCA), and national registry deregistration records.
  * *Reference Standards:* **AFRA BMP**, **FAA AC 21-29D** (SUP Prevention), **ISO 14040/14044**, **SAE AIR7501**.

---

## 3. CSDB (Common Source DataBase)
The modular, structured database (XML/SGML-based) acting as the single source for **authoring, managing, updating, and multi-channel publishing of operational and maintenance technical publications** (`LC-K` – `LC-M`).

* **3.1 Data Modules (DM) & Illustration Repository**
  * *Content:* Granular, standalone information units (system descriptions, maintenance procedures, wiring diagrams, Illustrated Parts Catalogs – IPC, Flight Crew Operating Manuals – FCOM/AFM, vector graphics CGM/SVG, and interactive 3D models).
  * *Reference Standards:* **ASD/AIA/ATA S1000D** (International Specification for Technical Publications), **ATA iSpec 2200**.
* **3.2 Applicability & Effectivity Engine**
  * *Content:* Logical filtering rules that dynamically tailor data modules to a specific aircraft model, Manufacturer Serial Number (MSN), customer/operator, and modification state (embodied Service Bulletins or STCs).
  * *Reference Standards:* **S1000D ACT/CCT/PCT** (Applicability, Conditions, Product Cross-Reference Tables).
* **3.3 Multi-Channel Publishing & IETP Delivery**
  * *Content:* Automated generation of traditional PDF manuals and **IETP** (*Interactive Electronic Technical Publications*) deployed on Electronic Flight Bags (EFB) or MRO systems, directly linked to spare parts provisioning (S2000M) and diagnostics.
  * *Reference Standards:* **ASD S1000D** (BREX – Business Rules Exchange), **ASD S5000F** (In-Service Data Feedback), **ASD S6000T** (Training Analysis & Design).
Usa el código con precaución.
If you'd like to expand or link this data architecture further to your LC-A → LC-Q model, let me know if you want:
A CRUD Mapping Matrix (LC-Phase ↔ Database) showing which database Creates, Reads, Updates, or Freezes data at each lifecycle stageAn English Glossary of Data & ILS Standards (covering LOTAR, STEP AP242, S1000D, S2000M, S3000L, PLCS, BREX, IETP)
