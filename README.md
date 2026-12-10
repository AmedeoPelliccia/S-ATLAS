# S-ATLAS — Sustainable Aviation Top-Level Architecture Schema

*A programme-agnostic architecture schema for sustainable aircraft.*

> AI agents and automated contributors: read [AGENTS.md](AGENTS.md) first.

## What is S-ATLAS?

S-ATLAS is the aircraft-focused band `000–099` of Q+ATLANTIDE. It classifies aircraft functions, structures, systems and information domains, together with the interfaces through which the aircraft is serviced, operated and supported throughout its life.

It is a **guide and a template**. Each entry describes its scope and the information a programme records when using it. S-ATLAS gives a home to functions, never to molecules. It may name an architecture family, an energy carrier or an interface as an example, never as an assumption. It names no programme. Each programme owns its technology choices, parameter values, applicability and effectivity.

Chapter `000` shows how this works. Proposed group **[`000-400` — Top-Level Aircraft Requirements](000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/README.md)** defines the common TLAR template. Its nine subdivisions cover:

- safety;
- mission and payload;
- range and reserves;
- cruise and block time;
- field performance and airports;
- energy and ground infrastructure;
- environmental objectives;
- certification;
- economics, operations and maintenance.

Each programme keeps its own TLAR in its requirements breakdown structure (ReqBS), where the TLAR conditions the programme's derived requirements. A reader uses the template to find where a range requirement belongs, then the programme TLAR to find the required range, payload, reserves and means of verification.

## Why is it needed?

Comparing aircraft architectures requires a common place to describe what each must do and how its systems interact. For example, ground energy supply involves both an aircraft interface and an airport service. The same template can capture that interface across aircraft using different energy carriers.

S-ATLAS draws on ATA numbering conventions and assigns its own scope to each entry:

- the ranges `060–089` distinguish three propulsion classes;
- the range `090–099` describes type-specific architectures by referencing the functional chapters.

Programmes can share documentation templates and tools. Each programme records the configuration and conditions for which its evidence is valid.

## The schema

The proposed numbering and folder conventions are set out below.

```mermaid
graph TD
    B["S-ATLAS<br/>band 000–099"] --> R["Master range<br/>0T0–0T9"]
    R --> C["Chapter<br/>NNN"]
    C --> G["Group<br/>NNN-S00"]
    G --> S["Subdivision<br/>NNN-SD0"]
```

| Level | Code | Example |
|---|---|---|
| Master range | `0T0–0T9` | `000-009_General-Information-and-Service` |
| Chapter | `NNN` | `000_General` |
| Group | `NNN-S00` | `000-000_General-Introduction` |
| Subdivision | `NNN-SD0` | `000-050_Numbering-and-Structure-Orientation` |

- **Codes.** A master range `0T0–0T9` runs from the first to the last of ten consecutive chapters; `T` is the tens digit. Within a chapter, `S` identifies the group. Within a group, `D` runs from 1 to 9, and each subdivision sits inside its group. The final digit of a group or subdivision code is zero.
- **Folders.** Each coded folder contains one file, its `README.md`, alongside any child folders.
- **Relation to ATA.** The form `CC-SD` maps to the S-ATLAS notation `0CC-SD0`; the meaning does not follow. In `060–089` the numbers coincide with ATA propeller, rotor and engine chapters of another meaning. A correspondence in meaning is documented entry by entry, with the ATA reference and revision, in [`000-060`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-060_Standards-Alignment-ATA-iSpec-2200/README.md). Any claim about ATA coverage requires an explicit mapping. S-ATLAS stops at the subdivision: the level below, the ATA subject (as in `32-41-00`), belongs to each programme.
- **Opening, closure and Delta.** In every chapter that has a folder, group `NNN-000` opens the chapter and group `NNN-900` closes it with evidence, glossary and register. The Delta is the subdivision `NNN-980` of the closure group, tagged `[G]`. In a chapter numbered after ATA it holds the topics ATA does not cover; in `060–099`, where no number carries an ATA meaning, it holds the topics that find no place in the chapter's groups. A Delta topic that needs its own address takes another subdivision of the closure group, also tagged `[G]`, and `NNN-980` lists it. Group `NNN-900` is unrelated to ATA section `-90`, which some ATA lists reserve for airline use.

The full rules are in [`000-050` — Numbering and Structure Orientation](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md).

To document a node, start from [`000-090` — SToST and Node README Templates](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-090_SToST-and-Node-README-Templates/README.md).

## Master ranges

| Range | Name |
|---|---|
| [`000–009`](000-009_General-Information-and-Service/README.md) | General Information and Service |
| [`010–019`](010-019_Ground-Handling-and-Servicing/README.md) | Ground Handling and Servicing |
| [`020–029`](020-029_Core-Aircraft-Systems/README.md) | Core Aircraft Systems |
| [`030–039`](030-039_Protection-and-Mechanical-Systems/README.md) | Protection and Mechanical Systems |
| [`040–049`](040-049_Avionics-Information-Systems-and-APU/README.md) | Avionics, Information Systems and APU |
| [`050–059`](050-059_Primary-Structures-and-Programme-Interfaces/README.md) | Primary Structures and Programme Interfaces |
| [`060–069`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/README.md) | Sustainable Energy Carrier Combustion Propulsion |
| [`070–079`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/README.md) | Electric, Hybrid-Electric Propulsion and Propulsors |
| [`080–089`](080-089_Alternative-and-Quantum-Propulsion/README.md) | Alternative and Quantum Propulsion |
| [`090–099`](090-099_Type-Specific-Architectures-and-Expansion/README.md) | Type-Specific Architectures and Expansion |

[INDEX.md](INDEX.md) lists every folder of the tree, with a link to its README. [DEFINITIONS.md](DEFINITIONS.md) gives each chapter, group and subdivision a short definition, one table per chapter in the layout of S1000D Issue 7, Chap 8.2.5; the definitions are proposed and written chapter by chapter.

S-ATLAS is a Q+ATLANTIDE schema. ASD S-Series specifications are separate publications.

## Common sources by stage

Every chapter shares a set of external sources: the life-cycle and development processes, and the legal frames of certification, production, operation, maintenance and end of life. They are recorded once, at the root of the band, in the SToST band register. Each row names the reader, the decision, the evidence expected and its home; the reference opens the source edition, its limit and any open finding. A chapter README does not repeat these rows: it lists its own references and the band references it narrows or suppresses. The research behind them is in [SATLAS-RES-BAND-001](studies/research/band/SATLAS-RES-BAND-001_common-sources_v0.5.0_2026-12-09.md).

The first column gives the stage, the second its name. S-ATLAS uses the fourteen lifecycle stages of Q+ATLANTIDE, `LC-A` to `LC-N`, to say when a decision is needed and which evidence supports it; a node may matter at several stages. The stages come from the [lifecycle model of Q+ATLANTIDE](https://github.com/AmedeoPelliccia/Q-plus-A/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/02_LIFECYCLE_MODEL/README.md#3-controlled-lc-letter-stages), and [DEFINITIONS.md](DEFINITIONS.md#6-lifecycle-stages), section 6, gives the moment and the deliverable scope of each. The architecture authority defined them, because no standard read gives one set of stages for every decision of the band: ISO/IEC/IEEE 15288:2023 ([B01](studies/research/band/stost_band_views.md#b01)) leaves the life cycle model open, ISO/IEC/IEEE 24748-1:2024 describes six stages and how to adapt them, and the standards that fix phases fix them for one activity or domain, such as the five phases of advanced product quality planning in AS9145, or the space project phases `0` and `A` to `F` of ECSS-M-ST-10C, where the customer decides each passage on the outcome of the review that closes the phase. Each programme maps these stages to its lifecycle plan and to the reviews and approval gates that its applicable standards and contracts require.

<!-- SToST:begin node=S-ATLAS register=studies/research/band/stost_band.yaml views=studies/research/band/stost_band_views.md -->
<!-- Generated by stost_check.py --project-apply. Edit the register, not this block. -->

| Stage | Life Cycle Stage definition | Reader | Decision | Evidence needed | Home and reference |
|---|---|---|---|---|---|
| LC-A | Conceptual Design | Technical publications lead | Which specifications structure the technical information that will describe this item? | Programme statement of the standard and revision used for maintenance information. | Programme publication architecture · [B23 · ATA iSpec 2200](studies/research/band/stost_band_views.md#b23) |
| LC-A | Conceptual Design | Technical publications lead | Which specifications structure the technical information that will describe this item? | Programme business rules, data module requirements list and the issue adopted. | Programme publication architecture · [B22 · S1000D](studies/research/band/stost_band_views.md#b22) |
| LC-A | Conceptual Design | Environmental objective author | Which functional unit and system boundary define the environmental objective? | Documented functional unit, boundary and comparison basis for the objective. | Programme TLAR and environmental dossier · [B25 · ISO 14040:2006](studies/research/band/stost_band_views.md#b25) |
| LC-A | Conceptual Design | Systems engineering lead | Which life-cycle processes frame the engineering of this item, and how are they tailored? | Tailored process set and life-cycle model of the programme, with the rationale of the tailoring. | Programme systems engineering management plan · [B01 · ISO/IEC/IEEE 15288:2023](studies/research/band/stost_band_views.md#b01) |
| LC-A | Conceptual Design | Requirements engineering lead | How are the requirements of this item elicited, written, validated and traced? | Requirements specification and traceability records of the item, with validation status. | Programme requirements baseline (ReqBS) · [B02 · ISO/IEC/IEEE 29148:2018](studies/research/band/stost_band_views.md#b02) |
| LC-B | Preliminary Design | Development assurance lead | Which development assurance process allocates and justifies the assurance of this function or system? | Statement in the certification plan of the revision used and the recognition relied on. | Programme certification plan · [B04 · FAA AC 20-174](studies/research/band/stost_band_views.md#b04) |
| LC-B | Preliminary Design | Development assurance lead | Which development assurance process allocates and justifies the assurance of this function or system? | Development assurance plan with function and item assurance levels and their justification. | Programme development assurance plan · [B03 · SAE ARP4754B / EUROCAE ED-79B](studies/research/band/stost_band_views.md#b03) |
| LC-B | Preliminary Design | Development assurance lead | Which development assurance process allocates and justifies the assurance of this function or system? | Mapping of the development assurance plan to the memorandum, where the programme uses it. | Programme certification plan · [B05 · EASA CM-DASA-002](studies/research/band/stost_band_views.md#b05) |
| LC-B | Preliminary Design | Safety assessment lead | Which safety assessment process identifies the failure conditions of this function or system and derives its safety requirements? | Functional hazard assessment and preliminary safety assessment with the derived safety requirements. | Programme safety assessment · [B06 · SAE ARP4761A / EUROCAE ED-135](studies/research/band/stost_band_views.md#b06) |
| LC-C | Detailed Design | Environmental analysis lead | Which legal frame sets circularity and product-information requirements for this item? | Legal review of whether any delegated act applies to the item or its parts. | Programme environmental dossier · [B26 · Regulation (EU) 2024/1781](studies/research/band/stost_band_views.md#b26) |
| LC-C | Detailed Design | Configuration manager | How is the configuration of this item identified, changed, accounted for and audited? | Configuration management plan mapped to the five functions. | Programme configuration management plan · [B09 · SAE EIA-649C](studies/research/band/stost_band_views.md#b09) |
| LC-C | Detailed Design | Configuration manager | How is the configuration of this item identified, changed, accounted for and audited? | Configuration management plan, baselines and change records of the item. | Programme configuration management plan · [B08 · ISO 10007:2017](studies/research/band/stost_band_views.md#b08) |
| LC-C | Detailed Design | Product data lead | In which neutral format is the product definition of this item exchanged and archived? | Data exchange agreement naming the edition, conformance classes and validation properties. | Programme product data management plan · [B10 · ISO 10303-242:2025](studies/research/band/stost_band_views.md#b10) |
| LC-D | Analysis / Verification Design | Modelling and simulation credibility lead | How is the credibility of a model or simulation that produces evidence about this item established? | Credibility assessment of each model whose results are used as evidence, with its intended use. | Programme verification plan · [B11 · NASA-STD-7009B](studies/research/band/stost_band_views.md#b11) |
| LC-J | Certification | Certification lead | Within which legal frame, and by which approval route, is the design of this item certified? | Certification basis and compliance programme agreed with the competent authority. | Programme certification plan · [B12 · Regulation (EU) 2018/1139](studies/research/band/stost_band_views.md#b12) |
| LC-J | Certification | Certification lead | Within which legal frame, and by which approval route, is the design of this item certified? | Application, certification basis and compliance documentation of the type design. | Programme certification plan · [B13 · Regulation (EU) No 748/2012](studies/research/band/stost_band_views.md#b13) |
| LC-J | Certification | Certification lead | Within which legal frame, and by which approval route, is the design of this item certified? | Application and certification basis agreed with the FAA, where it applies. | Programme certification plan · [B14 · 14 CFR Part 21](studies/research/band/stost_band_views.md#b14) |
| LC-J | Certification | Environmental certification lead | Which environmental certification standard applies to the aircraft class that this item helps define? | CO2 emissions evaluation for the aeroplane type, where the standard applies. | Programme environmental certification record · [B24 · ICAO Annex 16 / Volume III](studies/research/band/stost_band_views.md#b24) |
| LC-J | Certification | Certification lead | Which safety assessment evidence shows that the failure conditions of this function or system meet their objectives? | System safety assessment and its traceability to the functional hazard assessment. | Programme compliance record · [B07 · SAE ARP4761A / EUROCAE ED-135](studies/research/band/stost_band_views.md#b07) |
| LC-J | Certification | Maintenance programme lead | Which logic derives the scheduled maintenance tasks and intervals of this item? | Maintenance review board report or equivalent analysis covering the item. | Programme maintenance review board report · [B21 · A4A MSG-3](studies/research/band/stost_band_views.md#b21) |
| LC-K | First Flight and Industrialization | Production quality lead | How is the first production article of this item verified against its design definition? | First article inspection reports for the production configuration. | Production quality records · [B17 · SAE AS9102C / EN 9102:2024](studies/research/band/stost_band_views.md#b17) |
| LC-K | First Flight and Industrialization | Production quality lead | Under which production approval and quality management system is this item produced and released? | Quality management system certificate and its scope. | Supplier and production quality records · [B16 · SAE AS9100D / EN 9100:2018 / JIS Q 9100:2016](studies/research/band/stost_band_views.md#b16) |
| LC-K | First Flight and Industrialization | Production quality lead | Under which production approval and quality management system is this item produced and released? | Production organisation approval and release documentation. | Programme production plan · [B15 · Regulation (EU) No 748/2012](studies/research/band/stost_band_views.md#b15) |
| LC-L | Operations | Operator or handler procedures lead | Which operating rules frame the use of this item in service? | Operational documentation and procedures that use the item. | Operator documentation · [B18 · Regulation (EU) No 965/2012](studies/research/band/stost_band_views.md#b18) |
| LC-L | Operations | Safety management lead | Into which safety management system do the hazards and occurrences of this item flow in service? | Hazard and occurrence data of the item in the safety management system of the organisations concerned. | Safety management records of the operator and of the design and production organisations · [B19 · ICAO Annex 19](studies/research/band/stost_band_views.md#b19) |
| LC-M | MRO and Continuous Airworthiness | Continuing airworthiness lead | Which rules govern the continuing airworthiness and maintenance of this item? | Maintenance programme and continuing airworthiness records of the item. | Continuing airworthiness records · [B20 · Regulation (EU) No 1321/2014](studies/research/band/stost_band_views.md#b20) |
| LC-N | Nature Sustainment | End-of-life practitioner | Which practices govern the disassembly, reuse and recycling of this item at retirement? | End-of-life plan of the item with disassembly, parts disposition and recycling routes. | Programme end-of-life plan · [B27 · AFRA BMP for Disassembly / AFRA BMP for Recycling](studies/research/band/stost_band_views.md#b27) |

**Open**

- `B04` · G11 open
- `B03` · review open: `air4757` · G11 open
- `B05` · G11 open
- `B26` · G12 open
- `B19` · review open: `annex19-amdt2`
- `B27` · G13 open

Register [stost_band.yaml](studies/research/band/stost_band.yaml) · Views [stost_band_views.md](studies/research/band/stost_band_views.md#s-atlas)
<!-- SToST:end -->
