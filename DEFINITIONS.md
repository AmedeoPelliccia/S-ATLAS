---
document_id: SATLAS-DEF-001
title: "S-ATLAS — Breakdown and Definitions"
version: "0.2.0"
date: "2026-12-09"
status: proposed
agnostic: true
---

# S-ATLAS — Breakdown and Definitions

Every chapter, group and subdivision of S-ATLAS, with a short definition of what it covers. The layout follows the tables of definitions of a maintained SNS in S1000D Issue 7, Chap 8.2.5 (DMC-S1000D-A-50-50-0000-00A-017A-D, 2026-07-16), from its Table 3: one table per chapter, the chapter first, then its groups and subdivisions. Only the layout is taken; no text of S1000D is reproduced. [INDEX.md](INDEX.md) gives the same tree with a link to every README.

[`tools/build_definitions.py`](tools/build_definitions.py) writes the codes, titles and order from the folders, and lint T11 checks them. The definitions are written by hand in this file, their only home. Every definition is plane 2, doctrine of the authority, and stays proposed until it is ratified at merge. A blank definition is not yet written.

## 1. Writing a definition

1. One sentence, two at most: what the node covers at its level, a function, a subject or a record, and its boundary.
2. A chapter covers its groups, a group covers its subdivisions, and a subdivision narrows its group.
3. Programme-agnostic: no programme, configuration, heritage aircraft, value, applicability or effectivity. A zone is effectivity, not an address.
4. Functions, not molecules: say what the node does or holds; name a technology only where the title of the node already binds it.
5. Draft from the doctrine of the node, which the source line of its stub opens, and record the sources in section 4. A definition drafted without a doctrine source says so there. Never copy the text of S1000D, ATA or any other standard.
6. Current terms only: S-ATLAS, Energy-Carrier, stages LC-A to LC-N; no TRL. No `|` inside a definition.
7. A node's README expands its definition and agrees with it. Report a disagreement; do not settle it in either file.

## 2. Top level breakdown

Table 1. Master ranges and chapters

| Master range | Chapter | Title |
|---|---|---|
| 000–009 | | General Information and Service |
| | 000 | General |
| | 001 | Maintenance Policy |
| | 002 | Operations |
| | 003 | Support |
| | 004 | Airworthiness Limitations |
| | 005 | Time Limits and Maintenance Checks |
| | 006 | Dimensions and Areas |
| | 007 | Lifting and Shoring |
| | 008 | Levelling and Weighing |
| | 009 | Towing and Taxiing |
| 010–019 | | Ground Handling and Servicing |
| | 010 | Parking Mooring Storage and Return to Service |
| | 011 | Placards and Markings |
| | 012 | Servicing |
| | 017 | End of Life Disassembly and Recycling |
| | 018 | Vibration Noise and Community Noise |
| 020–029 | | Core Aircraft Systems |
| | 020 | Standard Maintenance Practices |
| | 021 | Air Conditioning Environmental Control |
| | 022 | Auto Flight |
| | 023 | Communications |
| | 024 | Electrical Power |
| | 025 | Equipment Furnishings |
| | 026 | Fire Protection |
| | 027 | Flight Control |
| | 028 | Energy Carrier Storage and Distribution |
| | 029 | Actuation and Utility Power |
| 030–039 | | Protection and Mechanical Systems |
| | 030 | Ice and Rain Protection |
| | 031 | Indicating and Recording Systems |
| | 032 | Landing Gear |
| | 033 | Lights |
| | 034 | Navigation |
| | 035 | Oxygen |
| | 036 | Pneumatic |
| | 037 | Vacuum |
| | 038 | Water and Waste |
| | 039 | Electrical and Electronic Panels and Multipurpose Components |
| 040–049 | | Avionics Information Systems and APU |
| | 040 | Multisystem |
| | 041 | Mass Balance and CG Management |
| | 042 | Integrated Modular Avionics |
| | 043 | Aircraft Energy Management System |
| | 044 | Cabin Systems |
| | 045 | Onboard Maintenance Systems |
| | 046 | Information Systems |
| | 047 | Inerting and Protective Atmospheres |
| | 048 | In flight Environmental Monitoring and Contrail Mitigation |
| | 049 | Auxiliary Power Module |
| 050–059 | | Primary Structures and Programme Interfaces |
| | 050 | Cargo and Accessory Compartments |
| | 051 | Standard Practices Structures |
| | 052 | Doors |
| | 053 | Fuselage |
| | 054 | Nacelles Pylons and Propulsion Integration Structures |
| | 055 | Stabilizers |
| | 056 | Windows |
| | 057 | Wings |
| | 058 | Advanced and Green Structural Systems |
| | 059 | Programme Structural Interfaces |
| 060–069 | | Sustainable Energy Carrier Combustion Propulsion |
| | 060 | General and Range Doctrine |
| | 061 | Powerplant Installation and Nacelle Integration |
| | 062 | Combustion Machinery |
| | 063 | Combustion Systems for Sustainable Carriers |
| | 064 | Carrier Delivery Metering and Conditioning |
| | 065 | Engine Air and Thermal Management |
| | 066 | Control Monitoring and Indicating |
| | 067 | Exhaust Emissions and Contrail Management |
| | 068 | Turbogenerators and Power Offtakes |
| | 069 | Lubrication Ignition Starting and Accessories |
| 070–079 | | Electric Hybrid Electric Propulsion and Propulsors |
| | 070 | General and Range Doctrine |
| | 071 | Propulsion Architectures and Energy Management |
| | 072 | Electric Machines for Propulsion |
| | 073 | Power Electronics and Conversion |
| | 074 | Propulsion Energy Storage Systems |
| | 075 | Fuel Cell Electric Powertrains |
| | 076 | Propulsion Power Distribution and Protection |
| | 077 | Propulsors Installation and Distributed Integration |
| | 078 | Thermal Management of Electric Propulsion |
| | 079 | High Voltage Safety and System Evidence |
| 080–089 | | Alternative and Quantum Propulsion |
| | 080 | General Doctrine Maturity and Graduation |
| | 081 | Pressure Gain and Detonation Combustion |
| | 082 | High Speed Airbreathing Propulsion |
| | 083 | Electroaerodynamic and Ionic Propulsion |
| | 084 | Beamed and Remote Energy Propulsion |
| | 085 | Superconducting and Cryo Electric Propulsion |
| | 086 | Quantum Enabled Propulsion Analysis and Design |
| | 087 | Quantum Sensing and Control for Propulsion |
| | 088 | Quantum Propulsion Hypotheses |
| | 089 | Horizon Scanning and Hypothesis Register |
| 090–099 | | Type Specific Architectures and Expansion |
| | 090 | General and Type Architecture Doctrine |
| | 091 | Blended and Hybrid Wing Body Class |
| | 092 | Advanced Tube and Wing Class |
| | 093 | Regional and Commuter Class |
| | 094 | Rotorcraft and Powered Lift Class |
| | 095 | Dedicated Cargo and Logistics Class |
| | 096 | High Speed and Supersonic Transport Class |
| | 097 | Stratospheric Platform and HAPS Class |
| | 098 | Family Commonality and Derivative Provisions |
| | 099 | Expansion Register and Class Intake |

## 3. Definitions

### 3.1 Master range [`000–009`](000-009_General-Information-and-Service/README.md) — General Information and Service

#### 3.1.1 Chapter [`000`](000-009_General-Information-and-Service/000_General/README.md) — General

Table 2. Chapter 000 — General

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 000 | | | General | What S-ATLAS is and how it is used: orientation, the boundary of applicability and effectivity, identification, vocabulary and reference frames, and the template of top-level aircraft requirements. |
| | 000-000 | | General Introduction | Orientation to S-ATLAS: what the schema is and why it exists, how it is numbered, how it aligns with external standards, how it is controlled and how each subdivision ties to evidence. |
| | | 000-010 | Scope and Definitions | The scope of master range 000–009 and the controlled vocabulary used across it and, by reference, across the band. |
| | | 000-020 | Purpose and Mission | Why S-ATLAS exists: one programme-neutral architectural standard that any programme instantiates without changing it. |
| | | 000-030 | Programme and Product Agnosticism | The principle that no node assumes an energy carrier, an airframe geometry, a propulsion architecture or a programme: every slot is a function, a limit, a zone or an interval. |
| | | 000-040 | How to Use This Architecture and Data Set | How a reader finds and uses a node of S-ATLAS: the paths of the repository and its indices. |
| | | 000-050 | Numbering and Structure Orientation | How S-ATLAS names a function by the folder that holds it: the levels, the grammar of codes, the closure groups and the Delta. |
| | | 000-060 | Standards Alignment ATA iSpec 2200 | How S-ATLAS aligns with, extends and differs from ATA 100, iSpec 2200 and S1000D. |
| | | 000-070 | Document Control and Configuration | How the content of S-ATLAS is controlled in version, change and configuration under the SSOT+PUB doctrine. |
| | | 000-080 | Traceability and Evidence Index | The index of traceability and evidence of group `000-000`: the parent requirement and the evidence of each subdivision. |
| | | 000-090 | SToST and Node README Templates | What SToST is and which README template a node takes, with the entry to the proposals of the method and the templates. |
| | 000-100 | | Applicability and Effectivity Boundary | The boundary between the agnostic schema and the applicability and effectivity that a programme declares downstream. |
| | 000-200 | | Identification and Designation | Identification and designation of the aircraft and its items. |
| | 000-300 | | Vocabulary Units and Reference Frames | The vocabulary, the units of measure and the reference frames used across S-ATLAS. |
| | 000-400 | | Top Level Aircraft Requirements Template | A guide and template for the top-level aircraft requirements of a programme: mission, payload, range, field performance, speed and objectives, each line a requirement record of the programme instance. |
| | | 000-410 | Safety Objectives | What the aircraft must not do to the people on board and on the ground, stated before any other objective and never traded against one. |
| | | 000-420 | Mission Payload and Cabin | What the aircraft carries and on which missions, cabin comfort and accessibility included. |
| | | 000-430 | Range Reserves and Alternate | How far the aircraft flies with which payload, and what it keeps in reserve. |
| | | 000-440 | Cruise Point and Block Time | At which speed and altitude the aircraft cruises, and how long the reference sectors take. |
| | | 000-450 | Field Performance and Airport Compatibility | From which airports the aircraft operates and how it fits them. |
| | | 000-460 | Energy Carrier and Ground Infrastructure | Which energy carriers a programme admits or excludes, and what they need on the ground; the template chooses none. |
| | | 000-470 | Environmental Objectives and Well to Wake | The objectives for climate, community noise, emissions in the landing and take-off cycle, local air quality, circularity and end of life, each with a metric, a threshold and a verification. |
| | | 000-480 | Certification Basis and Special Conditions | The specification against which the aircraft is certified, and what that specification does not yet cover. |
| | | 000-490 | Economics Operations and Maintenance | What the aircraft costs to operate and to maintain and how it is operated: reliability and dispatch, growth and family potential. |
| | 000-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 000-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: the framing of sustainability and of the life cycle, and the digital product passport. |

#### 3.1.2 Chapter [`001`](000-009_General-Information-and-Service/001_Maintenance-Policy/README.md) — Maintenance Policy

Table 3. Chapter 001 — Maintenance Policy

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 001 | | | Maintenance Policy | The policy that governs the maintenance of the product: its concept and philosophy, the structure of the maintenance programme and the monitoring of reliability and condition. |
| | 001-000 | | Maintenance Policy General | What applies to the chapter as a whole. |
| | 001-100 | | Maintenance Concept and Philosophy | The concept and philosophy of maintenance on which a programme builds its maintenance. |
| | 001-200 | | Maintenance Programme Structure MSG 3 | The structure of the scheduled maintenance programme, developed with the MSG-3 analysis. |
| | 001-300 | | Reliability and Condition Monitoring Policy | The policy for monitoring reliability and condition in service, and for acting on what the monitoring shows. |
| | 001-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 001-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: green maintenance and circularity of energy-storage and energy-conversion components, by technology. |

#### 3.1.3 Chapter [`002`](000-009_General-Information-and-Service/002_Operations/README.md) — Operations

Table 4. Chapter 002 — Operations

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 002 | | | Operations | Information for operating the aircraft: operating limitations, the roles of the crew, and the operational envelope and mission profiles. |
| | 002-000 | | Operations Information General | What applies to the chapter as a whole. |
| | 002-100 | | Operating Limitations General | The classes of operating limitation that every programme instantiates, as neutral slots whose values are bound downstream. |
| | | 002-110 | Scope and Definitions | The boundary of the operating limitations: which classes of limit are standardised here and which are left to the binding of a programme. |
| | | 002-120 | General Operating Limitations | The architecture-neutral categories of operating limitation, such as speed and load-factor limits; values are those of the programme. |
| | | 002-130 | Environmental and Weather Limitations | The neutral categories of environmental and weather constraint on operation, which a programme may tighten or extend for its energy carrier. |
| | | 002-140 | Traceability and Evidence Links | The mapping of the operating limitations from this schema to the publications of a programme, and the links to impact studies. |
| | 002-200 | | Crew Roles and Responsibilities | The roles and responsibilities of the crew in operation. |
| | 002-300 | | Operational Envelope and Mission Profiles | The operational envelope of the aircraft and its reference mission profiles. |
| | 002-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 002-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: energy and emissions in operation, such as the scheduling of charging and the well-to-wake pathway of the energy carrier. |

#### 3.1.4 Chapter [`003`](000-009_General-Information-and-Service/003_Support/README.md) — Support

Table 5. Chapter 003 — Support

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 003 | | | Support | Support of the aircraft on the ground: interfaces with ground support equipment, maintenance and support facilities, and safety zones and hazards. |
| | 003-000 | | Support General | What applies to the chapter as a whole. |
| | 003-100 | | Ground Support Equipment Interfaces General | The interfaces between the aircraft and ground support equipment. |
| | 003-200 | | Maintenance and Support Facilities | The facilities in which the aircraft is maintained and supported. |
| | 003-300 | | Safety Zones and Hazard Management General | The safety zones around the aircraft on the ground and the management of the hazards within them. |
| | 003-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 003-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: ground infrastructure for replenishing the energy carrier, such as a high-power charging or a cryogenic refuelling interface. |

#### 3.1.5 Chapter [`004`](000-009_General-Information-and-Service/004_Airworthiness-Limitations/README.md) — Airworthiness Limitations

Table 6. Chapter 004 — Airworthiness Limitations

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 004 | | | Airworthiness Limitations | The airworthiness limitations of the product: limitations of the structure and of systems, and certification maintenance requirements. |
| | 004-000 | | Airworthiness Limitations General ALS | What applies to the airworthiness limitations section as a whole. |
| | 004-100 | | Structural Airworthiness Limitations | The airworthiness limitations that apply to the structure. |
| | 004-200 | | Systems Airworthiness Limitations | The airworthiness limitations that apply to systems. |
| | 004-300 | | Certification Maintenance Requirements CMR | Certification maintenance requirements: the scheduled tasks that the certification of systems requires. |
| | 004-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 004-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: airworthiness limitations of the energy carrier and of its storage, by carrier. |

#### 3.1.6 Chapter [`005`](000-009_General-Information-and-Service/005_Time-Limits-and-Maintenance-Checks/README.md) — Time Limits and Maintenance Checks

Table 7. Chapter 005 — Time Limits and Maintenance Checks

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 005 | | | Time Limits and Maintenance Checks | The time limits of parts and the scheduled and unscheduled maintenance checks of the aircraft. |
| | 005-000 | | Time Limits General | What applies to the chapter as a whole. |
| | 005-100 | | Time Limits and Life Limited Parts | Time limits, and the parts whose life is limited. |
| | 005-200 | | Scheduled Maintenance Checks | The scheduled maintenance checks and their intervals. |
| | 005-500 | | Unscheduled and Conditional Inspections | The inspections that an event or a condition calls for, outside the schedule. |
| | 005-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 005-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: inspection and health intervals of energy-storage components, by carrier. |

#### 3.1.7 Chapter [`006`](000-009_General-Information-and-Service/006_Dimensions-and-Areas/README.md) — Dimensions and Areas

Table 8. Chapter 006 — Dimensions and Areas

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 006 | | | Dimensions and Areas | The principal dimensions of the aircraft, its stations, zones and major areas, and its access doors and panels. |
| | 006-000 | | Dimensions and Areas General | What applies to the chapter as a whole. |
| | 006-100 | | Principal Dimensions | The principal dimensions of the aircraft. |
| | 006-200 | | Stations Zones and Major Areas | The reference stations, zones and major areas of the aircraft; a zone states effectivity, not the home of a topic. |
| | 006-300 | | Access Doors and Panels | The doors and panels that give access for maintenance and inspection, and their identification. |
| | 006-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 006-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: the geometry of each configuration and the zoning of the energy carrier, keep-out areas included. |

#### 3.1.8 Chapter [`007`](000-009_General-Information-and-Service/007_Lifting-and-Shoring/README.md) — Lifting and Shoring

Table 9. Chapter 007 — Lifting and Shoring

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 007 | | | Lifting and Shoring | Lifting, jacking and shoring of the aircraft, and its stability on the ground. |
| | 007-000 | | Lifting and Shoring General | What applies to the chapter as a whole. |
| | 007-100 | | Jacking Points and Procedures | The jacking points and the procedures for jacking the aircraft. |
| | 007-200 | | Shoring Points and Procedures | The shoring points and the procedures for shoring the aircraft. |
| | 007-500 | | Ground Stability and Wind Limits | The stability of the aircraft on the ground while it is lifted or shored, and the wind limits that apply. |
| | 007-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 007-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: lifting load paths that depend on the configuration, by geometry. |

#### 3.1.9 Chapter [`008`](000-009_General-Information-and-Service/008_Levelling-and-Weighing/README.md) — Levelling and Weighing

Table 10. Chapter 008 — Levelling and Weighing

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 008 | | | Levelling and Weighing | Levelling and weighing of the aircraft, and its weight and balance reference data. |
| | 008-000 | | Levelling and Weighing General | What applies to the chapter as a whole. |
| | 008-100 | | Weighing and Balancing | Weighing of the aircraft and determination of its centre of gravity. |
| | 008-200 | | Levelling | Bringing the aircraft to its reference attitude for weighing, rigging and checks. |
| | 008-300 | | Weight and Balance Reference Data | The reference data of weight and balance that other nodes and the programme use. |
| | 008-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 008-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: the effects of the energy carrier on mass and centre of gravity, such as mass distribution and boil-off, by carrier. |

#### 3.1.10 Chapter [`009`](000-009_General-Information-and-Service/009_Towing-and-Taxiing/README.md) — Towing and Taxiing

Table 11. Chapter 009 — Towing and Taxiing

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 009 | | | Towing and Taxiing | Towing and taxiing of the aircraft on the ground. |
| | 009-000 | | Towing and Taxiing General | What applies to the chapter as a whole. |
| | 009-100 | | Towing Procedures and Limits | Towing of the aircraft and its limits. |
| | 009-200 | | Taxiing Procedures and Limits | Taxiing of the aircraft and its limits. |
| | 009-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 009-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: ground movement with an electric drive or with a hazardous energy carrier on board, and its safety, by carrier. |

### 3.2 Master range [`010–019`](010-019_Ground-Handling-and-Servicing/README.md) — Ground Handling and Servicing

#### 3.2.1 Chapter [`010`](010-019_Ground-Handling-and-Servicing/010_Parking-Mooring-Storage-and-Return-to-Service/README.md) — Parking Mooring Storage and Return to Service

Table 12. Chapter 010 — Parking Mooring Storage and Return to Service

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 010 | | | Parking Mooring Storage and Return to Service | Parking, mooring and storage of the aircraft and its return to service, with the state of the energy carrier during storage. |
| | 010-000 | | General | What applies to the chapter as a whole. |
| | 010-100 | | Parking and Storage | Parking and storage of the aircraft: normal and prolonged parking, and parking in adverse weather. |
| | 010-200 | | Mooring | Mooring of the aircraft on the ground. |
| | 010-300 | | Return to Service | Return of the aircraft to service after parking or storage. |
| | 010-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 010-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: preservation of the state of the energy carrier during storage, control of its losses and boil-off, and re-activation of the energy system for return to service. |

#### 3.2.2 Chapter [`011`](010-019_Ground-Handling-and-Servicing/011_Placards-and-Markings/README.md) — Placards and Markings

Table 13. Chapter 011 — Placards and Markings

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 011 | | | Placards and Markings | Placards and markings of the aircraft, exterior and interior, with the hazard placards of the energy carrier. |
| | 011-000 | | General | What applies to the chapter as a whole. |
| | 011-100 | | Exterior Colour Schemes and Markings | The exterior colour schemes and markings of the aircraft. |
| | 011-200 | | Exterior Placards and Markings | The placards and markings on the exterior of the aircraft. |
| | | 011-210 | Fuselage Placards | The placards and markings on the fuselage. |
| | | 011-230 | Landing Gear Placards | The placards and markings on the landing gear. |
| | | 011-250 | Wing Placards | The placards and markings on the wing: energy-system placards, the wing-to-fuselage fairing, jack points and safety points. |
| | | 011-260 | Propulsion Module and Pylon Placards | The placards and markings on the propulsion modules and pylons: servicing of energy and lubricant, hoisting points, cowls and housings, thrust and reverse devices, inlets and pylons. |
| | 011-300 | | Interior Placards | The placards and markings inside the aircraft. |
| | | 011-310 | Cockpit Placards and Markings | The placards and markings of the flight deck. |
| | | 011-320 | Passenger Cabin Placards and Markings | The placards and markings of the passenger cabin. |
| | | 011-330 | Cargo Compartment Placards and Markings | The placards and markings of the cargo compartments. |
| | 011-600 | | Emergency and Rescue Markings | The markings that guide emergency services and rescue to and into the aircraft. |
| | 011-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 011-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: hazard placards for high voltage, cryogenic and low-temperature hazards and flammable or asphyxiant gases, and the markings of emergency energy isolation. |

#### 3.2.3 Chapter [`012`](010-019_Ground-Handling-and-Servicing/012_Servicing/README.md) — Servicing

Table 14. Chapter 012 — Servicing

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 012 | | | Servicing | Servicing of the aircraft: replenishing its energy carrier, fluids and gases, scheduled and unscheduled servicing, and the conditioning of the energy carrier on the ground. |
| | 012-000 | | General | What applies to the chapter as a whole. |
| | 012-100 | | Replenishing | Replenishing the consumable fluids, gases and energy carrier of the aircraft. |
| | | 012-110 | Energy Carrier Servicing | Servicing of the energy carrier: transfer in and out, draining and venting, and indication of its quantity and state. |
| | | 012-120 | Hydraulic Servicing | Servicing of the hydraulic fluid. |
| | | 012-130 | Lubricant and Thermal Fluid Servicing | Servicing of lubricants and thermal fluids: those of the propulsion and auxiliary power modules, the coolant of power electronics and generators, and the fluids of thermal management. |
| | | 012-140 | Water Waste Servicing | Servicing of potable water and waste. |
| | | 012-150 | Gaseous Servicing | Servicing of the gases carried on board. |
| | 012-200 | | Scheduled Servicing | Servicing at scheduled intervals. |
| | | 012-210 | Lubricating Servicing | Scheduled lubrication. |
| | | 012-220 | Cleaning Servicing | Scheduled cleaning. |
| | | 012-240 | Disinfect Servicing | Scheduled disinfection. |
| | | 012-250 | Airframe Servicing | Scheduled servicing of the airframe. |
| | 012-300 | | Unscheduled Servicing | Servicing that an event or a condition calls for, outside the schedule. |
| | | 012-310 | Cold Weather Servicing | Servicing in cold weather. |
| | 012-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 012-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: thermal pre-conditioning of the energy carrier, scheduled replenishment management, energy import and export with the ground grid, and a check of the health of the energy system on the ground. |

#### 3.2.4 Chapter [`017`](010-019_Ground-Handling-and-Servicing/017_End-of-Life-Disassembly-and-Recycling/README.md) — End of Life Disassembly and Recycling

Table 15. Chapter 017 — End of Life Disassembly and Recycling

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 017 | | | End of Life Disassembly and Recycling | The end of life of the aircraft: disassembly to a safe state, removal of energy storage, recovery of materials, handling of hazardous substances, reuse and recycling. |
| | 017-000 | | General | What applies to the chapter as a whole. |
| | 017-100 | | Disassembly Sequence and Safe State | The sequence of disassembly and the safe state of the aircraft before and during it. |
| | 017-200 | | Energy Storage Removal and Disposition | Removal of the energy storage from a retired aircraft, and what becomes of it. |
| | 017-300 | | Material Separation and Recovery | Separation of the materials of a retired aircraft and their recovery. |
| | 017-400 | | Hazardous Substance Handling | Handling of the hazardous substances of a retired aircraft. |
| | 017-500 | | Reuse and Second Life Pathways | The pathways for reusing parts and giving components a second life. |
| | 017-600 | | Recycling and Waste Routes | The routes for recycling the materials and disposing of the waste. |
| | 017-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 017-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.2.5 Chapter [`018`](010-019_Ground-Handling-and-Servicing/018_Vibration-Noise-and-Community-Noise/README.md) — Vibration Noise and Community Noise

Table 16. Chapter 018 — Vibration Noise and Community Noise

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 018 | | | Vibration Noise and Community Noise | Vibration of the airframe, the propulsors and the drivetrains, interior noise and exterior and community noise, with the provisions for noise abatement and for measurement and monitoring. |
| | 018-000 | | General | What applies to the chapter as a whole. |
| | 018-100 | | Airframe Vibration | Vibration of the airframe. |
| | 018-200 | | Propulsor and Drivetrain Vibration | Vibration of the propulsors and the drivetrains. |
| | 018-300 | | Interior Noise | Noise inside the aircraft. |
| | 018-400 | | Exterior and Community Noise | Noise outside the aircraft and the noise heard by the community. |
| | 018-500 | | Noise Abatement Operating Provisions | The provisions of the aircraft for operating with reduced noise. |
| | 018-600 | | Measurement and Monitoring | Measurement and monitoring of vibration and noise. |
| | 018-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 018-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

### 3.3 Master range [`020–029`](020-029_Core-Aircraft-Systems/README.md) — Core Aircraft Systems

#### 3.3.1 Chapter [`020`](020-029_Core-Aircraft-Systems/020_Standard-Maintenance-Practices/README.md) — Standard Maintenance Practices

Table 17. Chapter 020 — Standard Maintenance Practices

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 020 | | | Standard Maintenance Practices | Maintenance practices that apply to more than one system of the airframe: general, flight-control, installation and wiring practices, consumables, electrostatic protection and tooling, with the practices for high-energy systems. |
| | 020-000 | | General | What applies to the chapter as a whole. |
| | 020-100 | | General Maintenance Practices | General maintenance practices: torque, safetying, tubing, screws, bearings, clamps and grease. |
| | | 020-110 | Component Data | Component data of coaxial, triaxial and quadrax connectors. |
| | 020-200 | | Flight Controls Maintenance Practices | Maintenance practices for flight controls. |
| | 020-300 | | Consumables | The consumable materials used in maintenance. |
| | 020-400 | | Electrostatic Discharge and Static Grounding | Protection against electrostatic discharge, and static grounding. |
| | 020-500 | | Installation Practices | Installation practices for parts and wiring. |
| | | 020-510 | Clamping | Clamping practices. |
| | | 020-520 | Electrical Connector Mating | Mating of electrical connectors. |
| | | 020-530 | Assembly Practices | Assembly practices of wiring: wire termination, splices, stripping and spare wire. |
| | 020-600 | | Maintenance Practices | Practices for maintaining parts and wiring in service. |
| | | 020-670 | Preventive Maintenance | Preventive maintenance practices. |
| | 020-700 | | Tooling and Special Tools | The tools and special tools that maintenance practices need. |
| | | 020-710 | Tooling | Tooling of wiring: crimpers and tools for inserting and removing contacts. |
| | 020-800 | | Electrical Wiring and Connector Practices | Practices for electrical wiring and connectors. |
| | | 020-810 | Wire and Cable Identification | Identification of wires and cables. |
| | | 020-820 | Electrical Components Maintenance Practices | Maintenance practices for electrical components: degaussing, mounting trays, antenna covers and bonding. |
| | | 020-830 | Electrical Components Maintenance Practices Junction Modules | Maintenance practices for junction modules. |
| | | 020-840 | Modular Plug Connector | Maintenance practices for modular plug connectors. |
| | | 020-850 | Soldering Procedures | Soldering procedures. |
| | | 020-860 | Harness Ties | Harness ties. |
| | | 020-870 | Harness and Electrical Connector Cleaning | Cleaning of harnesses and electrical connectors. |
| | | 020-880 | EWIS Components Inspections | Inspections and checks of the components of the electrical wiring interconnection system. |
| | 020-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 020-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: standard practices for high-voltage wiring, safe handling of energy-storage components, cryogenic lines and composite tanks, and high-current bonding and grounding. |

#### 3.3.2 Chapter [`021`](020-029_Core-Aircraft-Systems/021_Air-Conditioning-Environmental-Control/README.md) — Air Conditioning Environmental Control

Table 18. Chapter 021 — Air Conditioning Environmental Control

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 021 | | | Air Conditioning Environmental Control | Air supply, conditioning, distribution, pressurization and temperature control for the flight deck, the cabin and the equipment and cargo compartments, with the thermal integration of environmental control with the energy system. |
| | 021-000 | | General | What applies to the chapter as a whole, and the controllers shared by more than one of its groups. |
| | 021-100 | | Air Compression Electric | Supply of compressed outside air where no bleed air is taken: the electrically driven compressors, their drive, inlet and ducting, flow and surge control, and sensors and protection. |
| | 021-200 | | Distribution | Carriage of the conditioned air from the supply to the compartments: main ducts, check valves and air mixing, with the distribution, ventilation and ground supply of `021-210` to `021-290`. |
| | | 021-210 | Cockpit Distribution | Distribution of conditioned air within the flight deck: ducts, outlets and their shutoff valves. |
| | | 021-220 | Passenger Cabin Distribution | Distribution of conditioned air within the passenger cabin: ducts, plenums and outlets. |
| | | 021-230 | Gasper | Individual air outlets at occupant positions, with their ducts and their shutoff and check valves. |
| | | 021-240 | Recirculation | Return of cabin air into distribution: recirculation fans, filters and ducts, and their control. |
| | | 021-250 | Ram Air Ventilation | Ventilation with outside ram air when the normal air supply is lost: the emergency ram-air valve, the inlets and the ducts. |
| | | 021-260 | Avionics Compartment Ventilation | Ventilation of the avionics and electronic equipment compartments: fans, ducts and sensors. |
| | | 021-270 | Cargo Compartment Ventilation | Ventilation of the cargo compartments: fans, valves and ducts. |
| | | 021-280 | Miscellaneous Equipment and Chiller Ventilation | Ventilation of equipment outside `021-260` and `021-270`, chillers included. |
| | | 021-290 | Low Pressure Ground Supply | Intake of conditioned air from a ground source into distribution: the ground connection, its check valve and its duct. |
| | 021-300 | | Pressurization Control | Control of the pressure of the pressurized compartments, from the crew control panel to control and indication, pressure relief and the equalization of the cargo compartments. |
| | | 021-310 | Pressurization Control and Indication | Control of cabin pressure and its indication to the crew: the pressure controller, the outflow valve and the indications. |
| | | 021-320 | Cabin Pressure Relief | Protection of the pressurized compartments against an excessive positive or negative pressure difference: the relief valves and their static ports. |
| | | 021-330 | Cargo Compartment Pressure Equalization | Equalization of pressure across the boundaries of the cargo compartments: the equalization valves. |
| | 021-400 | | Heating | Electric heating in the compartments, apart from the control of air temperature in `021-600`: floor panel heating in `021-410`. |
| | | 021-410 | Floor Panel Heating | Heated floor panels and their control module. |
| | 021-500 | | Environmental Cooling Electric Integrated | Cooling and dehumidification of the supplied air by electrically driven equipment, integrated with the thermal management of the energy system. |
| | | 021-510 | Environmental Cooling Unit Electric | The cooling unit: its electrically driven compressor or unit, heat-exchanger network, working-fluid loop or interface with a cryogenic cold sink, water extraction and humidity control, and sensors and protection. |
| | 021-600 | | Temperature Control | Control of air temperature zone by zone, for the flight deck in `021-610` and for the passenger cabin in `021-620`. |
| | | 021-610 | Cockpit Zone Temperature Control | Temperature control of the flight deck zone: zone and duct temperature sensors and their control. |
| | | 021-620 | Passenger Cabin Zone Temperature Control | Temperature control of each passenger cabin zone, with electric trim heating for each zone. |
| | 021-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 021-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: the thermal integration of the energy system with environmental control, namely waste-heat recovery for heating, use of a cryogenic cold sink for cooling where the Energy-Carrier offers one, coupling with the thermal management system, and the interface of the air-supply compressors with the energy system, process air included. |

#### 3.3.3 Chapter [`022`](020-029_Core-Aircraft-Systems/022_Auto-Flight/README.md) — Auto Flight

Table 19. Chapter 022 — Auto Flight

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 022 | | | Auto Flight | Automatic guidance and control of flight: autopilot, speed and attitude correction, autothrust, monitoring and the alleviation of aerodynamic loads. |
| | 022-000 | | General | What applies to the chapter as a whole. |
| | 022-100 | | Autopilot | Automatic control of the flight path and the attitude of the aircraft. |
| | | 022-110 | Flight Guidance and Control System | The flight guidance and control system: the guidance panel, the autopilot and trim controls, and the servos and cables of the control surfaces. |
| | 022-200 | | Speed Attitude Correction | Automatic correction of the speed and the attitude of the aircraft. |
| | 022-300 | | Autothrust Power Management | Automatic command of power or thrust, independent of the energy source. |
| | | 022-310 | Autothrust Function | The autothrust function: a command of power or thrust that does not depend on the energy source. |
| | 022-400 | | System Monitor | Monitoring of the auto flight system. |
| | 022-500 | | Aerodynamic Load Alleviating | Automatic alleviation of the aerodynamic loads on the airframe. |
| | 022-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 022-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.3.4 Chapter [`023`](020-029_Core-Aircraft-Systems/023_Communications/README.md) — Communications

Table 20. Chapter 023 — Communications

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 023 | | | Communications | Communication of the aircraft by speech and data, audio integration, static discharging, antennas and the tuning of radios. |
| | 023-000 | | General | What applies to the chapter as a whole. |
| | 023-100 | | Speech Communications | Voice communication with stations outside the aircraft. |
| | | 023-110 | HF Communication System | Communication by high-frequency radio. |
| | | 023-120 | VHF Communication System | Communication by very-high-frequency radio. |
| | | 023-140 | V UHF Communication System | Communication by very- and ultra-high-frequency radio. |
| | | 023-150 | SATCOM System | Communication by satellite, telephony included. |
| | 023-200 | | Data Transmission and Automatic Calling | Transmission of data and automatic calling between the aircraft and the ground. |
| | | 023-210 | SELCAL | Selective calling of the aircraft from the ground. |
| | | 023-220 | Wireless Aircraft Data Link | The wireless data link of the aircraft. |
| | | 023-230 | Wireless Gatelink System | Wireless exchange of data with the ground at the gate. |
| | | 023-240 | Communication Management Function | Management of the communication radios and data links. |
| | | 023-250 | CPDLC | Communication between controller and pilot by data link. |
| | 023-300 | | Passenger Address and Entertainment | Announcements to the passengers and their entertainment. |
| | 023-400 | | Interphone | Voice communication between stations on board. |
| | 023-500 | | Audio Integrating | Integration of the audio of the communication and navigation systems for the crew. |
| | | 023-510 | Airborne Audio System | The audio system that gives the crew the audio of communication and navigation. |
| | | 023-520 | Ramp Interphone | Voice communication between the flight deck and the ground crew at stations around the aircraft. |
| | | 023-530 | Audio and Video Monitoring | Monitoring of audio and video on board. |
| | 023-600 | | Static Discharging | Discharge of static electricity from the airframe to the atmosphere. |
| | | 023-610 | Static Dischargers | The static dischargers of the airframe. |
| | 023-700 | | Communication Antennas | The antennas that serve the communication systems. |
| | | 023-710 | Communication Antennas | The communication antennas and their installation. |
| | 023-800 | | Integrated Automatic Tuning | Automatic, integrated tuning of the radios. |
| | 023-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 023-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.3.5 Chapter [`024`](020-029_Core-Aircraft-Systems/024_Electrical-Power/README.md) — Electrical Power

Table 21. Chapter 024 — Electrical Power

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 024 | | | Electrical Power | Generation, storage, conversion and distribution of electrical power for the systems of the aircraft, from any energy source; the power of propulsion belongs to `070–079`. |
| | 024-000 | | General | What applies to the chapter as a whole: the control panel, circuit breakers, relay supports and multi-system harnesses. |
| | 024-100 | | Generator Drive | The drives that turn generators, where the architecture has them. |
| | 024-200 | | Primary Power Generation | Generation of primary electrical power, whatever the technology of its source: output and control of the source, the generation control unit and the line contactor. |
| | | 024-210 | Generation Source Drive and Conditioning | Conditioning of the power of the generation source, by rectifying or inverting it, and its interface with thermal management. |
| | | 024-220 | Auxiliary Power Generation | Auxiliary electrical power from a source other than the primary one, with its control and contactors. |
| | | 024-230 | Emergency Backup Power | Emergency and backup electrical power, from a battery or a ram-air turbine. |
| | | 024-240 | Power Electronics Inversion | Inversion of DC into AC power by static inverters. |
| | | 024-250 | AC Conversion | Conversion of AC power by converters. |
| | 024-300 | | DC Power Sourcing | The sources of DC power for the systems. |
| | | 024-310 | DC Rectification | Rectification of AC into DC power by transformer rectifier units. |
| | | 024-330 | DC DC Conversion | Conversion between DC voltages. |
| | | 024-360 | Aircraft Energy Storage | The batteries that store energy for the systems of the aircraft, apart from the storage of propulsion. |
| | 024-400 | | External Ground Power | Supply of electrical power to the aircraft from a ground source. |
| | | 024-410 | External DC Power | Supply of DC power from a ground source. |
| | | 024-420 | External AC Power | Supply of AC power from a ground source. |
| | 024-500 | | AC Electrical Load Distribution | Distribution of AC power to the loads. |
| | | 024-510 | AC Power Distribution | Distribution of AC power through power distribution assemblies. |
| | | 024-520 | AC Circuit Breakers | The circuit breakers of AC circuits. |
| | | 024-540 | AC Electrical Outlets | The AC electrical outlets. |
| | 024-600 | | DC Electrical Load Distribution | Distribution of DC power to the loads. |
| | | 024-610 | DC Power Distribution | Distribution of DC power through power distribution assemblies. |
| | | 024-640 | DC Circuit Breakers | The circuit breakers of DC circuits. |
| | | 024-660 | DC Electrical Outlets | The DC electrical outlets. |
| | 024-700 | | Electrical Wiring Harnesses | The wiring harnesses of electrical power. |
| | | 024-710 | Multi System Harness 01 | A wiring harness that serves several systems; the first of two such nodes. |
| | | 024-720 | Multi System Harness 02 | A wiring harness that serves several systems; the second of two such nodes. |
| | | 024-730 | Wing Harness | The wiring harness of the wing. |
| | 024-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 024-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: the high-voltage DC architecture of systems power and its power electronics, conversion from the bus of propulsion, recovery of regenerated power, management of the energy storage of systems and high-power ground charging; the bus and storage of propulsion belong to `070–079`. |

#### 3.3.6 Chapter [`025`](020-029_Core-Aircraft-Systems/025_Equipment-Furnishings/README.md) — Equipment Furnishings

Table 22. Chapter 025 — Equipment Furnishings

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 025 | | | Equipment Furnishings | Equipment and furnishings of the flight deck and the cabin, galleys, lavatories and compartments, emergency equipment and insulation. |
| | 025-000 | | General and Composite Material Practices | What applies to the chapter as a whole, with the practices for repairing the composite and decorative materials of furnishings: damage assessment, core and ply repair, laminates, inserts, sealing and finishing. |
| | 025-100 | | Cockpit | The furnishings of the flight deck and their laminate, honeycomb and polycarbonate parts. |
| | | 025-110 | Cockpit Seats | The seats of the pilots and observers, with their actuators, headrests and controls. |
| | | 025-120 | Cockpit Linings | The linings of the flight deck: ceiling, sidewalls, windshield surround, glareshield and bulkhead. |
| | | 025-130 | Cockpit Consoles | The consoles of the flight deck, on each side and aft. |
| | | 025-140 | Cockpit Floor Finishing | The floor finish of the flight deck. |
| | 025-200 | | Passenger Cabin | The furnishings of the passenger cabin: overhead bins, stowage and closets, and monuments. |
| | | 025-210 | Passenger Cabin Seats | The passenger seats and their parts: tables, headrests, armrests and legrests. |
| | | 025-220 | Passenger Cabin Ceiling | The ceiling of the passenger cabin: passenger service units and their structure, ceiling panels and bins. |
| | | 025-230 | Passenger Cabin Sidewall Panels | The sidewall panels of the passenger cabin. |
| | | 025-240 | Passenger Cabin Floor Finish | The floor finish of the passenger cabin. |
| | | 025-250 | Flight Attendant Panels | The control panels of the cabin crew, forward and aft, and their relays. |
| | | 025-260 | Closets Wardrobes | Closets and wardrobes, where a programme fits them. |
| | | 025-270 | Partitions | The partitions of the cabin: the flight deck bulkhead, its windscreens and the class dividers. |
| | | 025-280 | Racks and Consoles | Racks and consoles of the cabin, such as equipment racks and workstations. |
| | | 025-290 | Cabin Tables | Cabin, conference and executive tables, where a programme fits them. |
| | 025-300 | | Galleys | The galleys, their equipment and their waste receptacles. |
| | | 025-310 | Forward Galleys | The galleys in the forward part of the cabin. |
| | | 025-340 | Aft Galleys | The galleys in the aft part of the cabin. |
| | | 025-360 | Galley Electrical System | The electrical system of the galleys: control module and relays. |
| | | 025-370 | Galley Inserts | The equipment inserted in the galleys, such as ovens, beverage makers, chillers, refrigerators and microwave ovens. |
| | | 025-380 | Bar | A bar unit, where a programme fits one. |
| | 025-400 | | Lavatories | The lavatories and their equipment. |
| | | 025-410 | Forward Lavatories | The lavatories in the forward part of the cabin, crew lavatories included. |
| | | 025-420 | Aft Lavatories | The lavatories in the aft part of the cabin. |
| | | 025-430 | Toilet Unit | The toilet units and their shrouds, accessible versions included. |
| | | 025-440 | Lavatory Door Assembly | The doors of the lavatories and their latches. |
| | | 025-450 | Lavatory Waste Disposal Door | The doors of the waste disposal of the lavatories. |
| | | 025-460 | Lavatory Items | The fittings of the lavatories, such as soap dispensers and mirrors. |
| | | 025-470 | Mid Lavatories | The lavatories in the middle part of the cabin. |
| | | 025-480 | VIP Lavatories | The lavatories of a VIP cabin, showers included, where a programme fits them. |
| | 025-500 | | Additional Compartments | Compartments of the cabin other than galleys and lavatories. |
| | | 025-510 | Doors Compartments | The doors of the compartments. |
| | | 025-520 | Miscellaneous Compartment | Compartments with no other home in the chapter. |
| | | 025-530 | Aft Baggage Compartment | The furnishings of the aft baggage compartment: bulkheads, linings, carpet, nets and shelves. |
| | 025-600 | | Emergency | The emergency equipment of the aircraft. |
| | | 025-610 | ELT System | The emergency locator transmitter system: the transmitter, its remote switch, antenna and battery, and its interface with navigation. |
| | | 025-620 | Emergency Miscellaneous Equipment | Emergency equipment with no other home in the chapter, such as first-aid kits, flotation devices and defibrillators. |
| | | 025-630 | Portable ELT System | The portable emergency locator transmitter. |
| | | 025-650 | Emergency Evacuation Slide System | The evacuation slides and their systems. |
| | | 025-660 | Life Rafts System | The life rafts and their systems. |
| | | 025-670 | Flight Attendant Demonstration Kit | The kit with which the cabin crew demonstrates the safety equipment. |
| | 025-700 | | Accessory Compartments | The furnishings of the accessory compartments. |
| | 025-800 | | Insulation | Thermal and acoustic insulation of the flight deck and the cabin. |
| | | 025-810 | Cockpit and Passenger Cabin Insulation | The insulation of the flight deck and the passenger cabin. |
| | | 025-820 | Sound Dampener System | Sound dampening of the cabin. |
| | | 025-830 | Noise Treatment Felt System | The felt that treats noise in the cabin. |
| | | 025-840 | Smoke Seal System | The seals that stop smoke between compartments. |
| | | 025-850 | Soft Blue Sound Dampener System | Sound dampening with a soft dampening material. |
| | | 025-860 | Vibration Damper System | The dampers that reduce the vibration transmitted to the cabin. |
| | 025-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 025-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: sustainable, recyclable and bio-based cabin materials, lightweight furnishings, the circularity and digital product passport of cabin materials, and the energy efficiency of galleys and inserts. |

#### 3.3.7 Chapter [`026`](020-029_Core-Aircraft-Systems/026_Fire-Protection/README.md) — Fire Protection

Table 23. Chapter 026 — Fire Protection

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 026 | | | Fire Protection | Detection of fire, smoke and overheat, fire extinguishing and explosion suppression, with the fire protection of the energy system. |
| | 026-000 | | General | What applies to the chapter as a whole, the test of the system included. |
| | 026-100 | | Fire Smoke Detection | Detection of fire and smoke, with the detector panel and the audible alert. |
| | | 026-110 | Propulsion Module Fire Overheat Detection | Detection of fire and overheat in the propulsion modules. |
| | | 026-120 | Auxiliary Power Module Fire Overheat Detection | Detection of fire and overheat in the auxiliary power module. |
| | | 026-130 | Passenger Cabin Smoke Detection | Detection of smoke in the passenger cabin. |
| | | 026-140 | Lavatory Smoke Detection | Detection of smoke in the lavatories. |
| | | 026-150 | Cargo Compartment Smoke Detection | Detection of smoke in the cargo compartments. |
| | | 026-160 | Recirculation Bay Smoke Detection | Detection of smoke in the bay of the recirculation equipment. |
| | | 026-170 | Landing Gear Bay Fire Detection | Detection of fire in the landing gear bays. |
| | | 026-180 | Electronic Equipment Rack Smoke Detection | Detection of smoke in the electronic equipment racks, with its test panel and cooling indication. |
| | 026-200 | | Fire Extinguishing | Extinguishing of fire, with the extinguisher control panel. |
| | | 026-210 | Propulsion Module Fire Extinguishing | Extinguishing of fire in the propulsion modules, with an agent and a method suited to the energy carrier. |
| | | 026-220 | Auxiliary Power Module Fire Extinguishing | Extinguishing of fire in the auxiliary power module. |
| | | 026-230 | Cargo Compartment Fire Extinguishing | Extinguishing of fire in the cargo compartments: bottles, discharge lines and nozzles, and controls. |
| | | 026-240 | Portable Fire Extinguishing | The portable fire extinguishers. |
| | | 026-250 | Lavatory Auto Discharge Fire Extinguishing | Automatic discharge of an extinguisher in the lavatories. |
| | | 026-260 | Monument Auto Discharge Fire Extinguishing | Automatic discharge of an extinguisher in cabin monuments. |
| | 026-300 | | Explosion Suppression | Prevention and suppression of explosions. |
| | 026-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 026-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: fire protection of the energy system, safety-critical, namely detection of thermal runaway in energy storage, suppression and containment of its propagation, detection of leaks and fires of a flammable gaseous carrier, and protection against high-voltage arc faults. |

#### 3.3.8 Chapter [`027`](020-029_Core-Aircraft-Systems/027_Flight-Control/README.md) — Flight Control

Table 24. Chapter 027 — Flight Control

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 027 | | | Flight Control | Control of the aircraft about its axes and of its lift and drag: the surfaces with their mechanical, powered and electrical parts, trim, flaps and slats, spoilers and air brakes, and the functions and protections of flight control. |
| | 027-000 | | General | What applies to the chapter as a whole, with the wiring harness and the fault indication of flight controls. |
| | 027-100 | | Aileron | Roll control by the ailerons. |
| | | 027-110 | Aileron Mechanical Components | The mechanical components of aileron control: yoke, cables, feel unit, torque tube, sectors, pulleys, override and disconnect, and the surface. |
| | | 027-120 | Aileron Powered Actuation | Powered actuation of the ailerons, hydraulic or electric as the programme binds it. |
| | | 027-130 | Aileron Electrical System | The electrical system of the ailerons: the surface position sensors. |
| | | 027-140 | Aileron Trim | Trim of the ailerons and its actuator. |
| | 027-200 | | Rudder | Yaw control by the rudder. |
| | | 027-210 | Rudder Mechanical Components | The mechanical components of rudder control: pedals, damper, feel unit and the surface. |
| | | 027-220 | Rudder Powered Actuation | Powered actuation of the rudder, hydraulic or electric as the programme binds it. |
| | | 027-230 | Rudder Electrical System | The electrical system of the rudder: position sensors, pedal adjustment and hinge-moment limiting. |
| | | 027-240 | Rudder Trim | Trim of the rudder and its actuator. |
| | 027-300 | | Elevator | Pitch control by the elevators. |
| | | 027-310 | Elevator Mechanical Components | The mechanical components of elevator control: control column, damper, feel unit, torque tube, disconnect, rods and the surface. |
| | | 027-320 | Elevator Powered Actuation | Powered actuation of the elevators, hydraulic or electric as the programme binds it. |
| | | 027-330 | Elevator Electrical System | The electrical system of the elevators: position sensors, thrust compensation and tail-strike avoidance. |
| | 027-400 | | Horizontal Stabilizer | Pitch trim by the horizontal stabilizer. |
| | | 027-410 | Horizontal Stabilizer Mechanical Components | The mechanical components of the horizontal stabilizer: trim actuator, surface and automatic configuration trim. |
| | | 027-430 | Horizontal Stabilizer Electrical System | The electrical system of the horizontal stabilizer: actuator control electronics, the pitch-trim switch and the actuator motor. |
| | 027-500 | | Flap | Lift augmentation by the flaps. |
| | | 027-510 | Flap Mechanical Drive Line | The mechanical drive line of the flaps: power-drive unit, actuators, gearboxes, torque tubes, supports, panels, rollers and skew detection. |
| | | 027-530 | Flap Electrical System | The electrical system of the flaps: control lever, actuator control electronics, motor, and position and skew sensors. |
| | 027-600 | | Spoilers and Air Brakes | Lift dumping and drag by spoilers and air brakes. |
| | | 027-610 | Ground Spoiler Mechanical Components | The mechanical components of the ground spoilers: panels and sensor targets. |
| | | 027-620 | Ground Spoiler Powered Actuation | Powered actuation of the ground spoilers, hydraulic or electric as the programme binds it. |
| | | 027-630 | Ground Spoiler Electrical System | The electrical system of the ground spoilers: the proximity sensors. |
| | | 027-640 | Multifunction Spoiler Mechanical Components | The mechanical components of the multifunction spoilers: the panels. |
| | | 027-650 | Multifunction Spoiler Powered Actuation | Powered actuation of the multifunction spoilers, hydraulic or electric as the programme binds it. |
| | | 027-660 | Multifunction Spoiler Electrical System | The electrical system of the multifunction spoilers: position sensors and the speed-brake handle. |
| | | 027-670 | Ventral Air Brake Mechanical Components | The mechanical components of the ventral air brake: the panel. |
| | | 027-680 | Ventral Air Brake Powered Actuation | Powered actuation of the ventral air brake, hydraulic or electric as the programme binds it. |
| | | 027-690 | Ventral Air Brake Electrical System | The electrical system of the ventral air brake: position sensor and command relay. |
| | 027-700 | | Flight Control System Functions and Protection | The functions of the flight control system and its protections of the flight envelope. |
| | | 027-710 | Flight Controls Electrical System | The electrical system of flight controls: flight control modules, actuator control electronics, the trim panel and the backup power of fly-by-wire. |
| | | 027-720 | Stall Warning and Protection | Warning of and protection against stall, by stick shaker and stick pusher. |
| | 027-800 | | Slat | Lift augmentation by the slats. |
| | | 027-810 | Slat Mechanical Components | The mechanical components of the slats: power-drive unit, actuators, gearboxes, torque tubes, supports, panels and skew detection. |
| | | 027-830 | Slat Electrical System | The electrical system of the slats: skew and position sensors, motor and harness. |
| | 027-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 027-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: the more-electric architecture of flight-control actuation, electro-hydrostatic and electro-mechanical, and the supply of actuator power from the high-voltage DC bus of `024-980`. |

#### 3.3.9 Chapter [`028`](020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/README.md) — Energy Carrier Storage and Distribution

Table 25. Chapter 028 — Energy Carrier Storage and Distribution

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 028 | | | Energy Carrier Storage and Distribution | Storage of the energy carrier, its delivery to propulsion and auxiliary power, its replenishment, transfer and balancing, the indication of its quantity and state, and the detection of its leaks, whatever the carrier. |
| | 028-000 | | General | What applies to the chapter as a whole. |
| | 028-100 | | Energy Carrier Storage | Storage of the energy carrier on board: the primary and auxiliary storage units, their venting and conditioning, and the terminal vent path. |
| | | 028-110 | Primary Storage Unit | The primary unit that stores the energy carrier on board. |
| | | 028-120 | Storage Venting Conditioning | Venting and conditioning of the primary storage. |
| | | 028-130 | Auxiliary Storage Unit | An auxiliary unit that stores the energy carrier in addition to the primary storage. |
| | | 028-140 | Auxiliary Storage Venting Conditioning | Venting and conditioning of the auxiliary storage. |
| | | 028-150 | Energy Carrier Terminal Vent Path | The terminal segment of the venting route, from the aircraft-side interface of the storage venting to the discharge outside. |
| | 028-200 | | Energy Carrier Distribution | Distribution of the energy carrier from storage to its users, with its replenishment, transfer and balancing. |
| | | 028-210 | Propulsion Feed Delivery | Delivery of the energy carrier from storage to propulsion. |
| | | 028-220 | Auxiliary Power Feed Delivery | Delivery of the energy carrier to the auxiliary power source. |
| | | 028-230 | Pressure Replenishment | Replenishment of the energy carrier under pressure from a ground source, or its equivalent for the carrier. |
| | | 028-240 | Gravity Manual Replenishment | Replenishment of the energy carrier by gravity or by hand, where the carrier allows it. |
| | | 028-250 | Energy Pump Converter Wiring Connectors | The wiring and connectors of the pumps and converters that move the energy carrier. |
| | | 028-260 | Energy Transfer and Balancing | Transfer of the energy carrier between storage units, and the balancing of their contents. |
| | 028-400 | | Energy Carrier Quantity and State Indication | Indication of the quantity and state of the energy carrier: electrical state of charge, direct level, temperature and low-level warning. |
| | | 028-410 | Electrical Quantity State Indication SoC | Indication of the electrical quantity and state of the energy carrier, the state of charge included. |
| | | 028-420 | Direct Level Indication | Direct indication of the level of the energy carrier, read on the storage. |
| | | 028-430 | Energy Carrier Temperature Indication | Indication of the temperature of the energy carrier. |
| | | 028-440 | Low Energy Level Warning | Warning of a low level of the energy carrier. |
| | 028-600 | | Leak and Permeation Detection | Detection of leaks of the energy carrier and of its permeation through the walls of storage and lines. |
| | 028-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 028-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: management of the energy carrier with no fuel analogue, safety-critical, namely cell and module management, monitoring of state of health, control of cryogenic boil-off, protection in charge and discharge, and the interface with thermal management. |

#### 3.3.10 Chapter [`029`](020-029_Core-Aircraft-Systems/029_Actuation-and-Utility-Power/README.md) — Actuation and Utility Power

Table 26. Chapter 029 — Actuation and Utility Power

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 029 | | | Actuation and Utility Power | Power for actuation and utilities: its generation, from a central hydraulic system or from distributed electric power, its ground connections and its indication. |
| | 029-000 | | General | What applies to the chapter as a whole. |
| | 029-100 | | Main Power Generation | Generation of the main power for actuation, whatever its medium. |
| | | 029-110 | Primary Power Systems | The primary systems that supply actuation power, a retained hydraulic circuit included. |
| | | 029-120 | Tertiary Power System | The tertiary system that supplies actuation power, a retained backup circuit included. |
| | | 029-130 | Ground Service Connections | The ground connections for servicing and testing the actuation power systems. |
| | 029-300 | | Indicating | Indication of the state of the actuation power systems: pressure, quantity and temperature. |
| | | 029-310 | Pressure State Indicating | Indication of the pressure or state of the actuation power systems. |
| | | 029-320 | Quantity Indicating | Indication of the quantity held in the actuation power systems, where they hold a fluid. |
| | | 029-330 | Temperature Indicating | Indication of the temperature of the actuation power systems. |
| | 029-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 029-910 | Distributed Electric Actuation Power | Electric power distributed to the flight-control actuators, electro-hydrostatic and electro-mechanical, from the high-voltage DC bus. |
| | | 029-920 | Distributed Electric Actuation and Utility Power | Distributed electric power for actuation and utilities as a whole: power drawn from the high-voltage DC bus of `024-980` and conditioned for flight-control actuation (`027-980`) and for utility actuation such as landing gear, brakes and doors. |
| | | 029-930 | Local EHA Hydraulic Loop | A local hydraulic loop of an electro-hydrostatic actuator, or a single backup circuit, where a programme retains one; empty in a fully more-electric configuration. |
| | | 029-950 | Utility Actuation Electric Power | Electric power for utility actuation, drawn from the high-voltage DC bus. |
| | | 029-970 | Actuation Power Conditioning from HVDC | Conditioning of actuation power from the high-voltage DC bus of systems power. |
| | | 029-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

### 3.4 Master range [`030–039`](030-039_Protection-and-Mechanical-Systems/README.md) — Protection and Mechanical Systems

#### 3.4.1 Chapter [`030`](030-039_Protection-and-Mechanical-Systems/030_Ice-and-Rain-Protection/README.md) — Ice and Rain Protection

Table 27. Chapter 030 — Ice and Rain Protection

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 030 | | | Ice and Rain Protection | Protection of surfaces, probes, windows, lines, antennas and rotors against ice and rain, and the detection of ice, with power and heat drawn from the energy system rather than from engine bleed. |
| | 030-000 | | General | What applies to the chapter as a whole. |
| | 030-100 | | Airfoil Anti Ice | Prevention of ice on the airfoils by heating. |
| | | 030-110 | Wing Anti Ice Electrothermal | Electrothermal anti-icing of the wing. |
| | 030-200 | | Propulsion Module Inlet Anti Ice | Prevention of ice at the inlets of the propulsion modules. |
| | | 030-210 | Propulsion Module Anti Ice Electric | Electric anti-icing of the propulsion modules. |
| | 030-300 | | Pitot and Static | Heating of the air data probes and ports. |
| | | 030-310 | Integrated Pitot Static AOA Sensor Heating | Heating of the integrated pitot, static and angle-of-attack sensors. |
| | | 030-320 | Static Port Heating | Heating of the static ports. |
| | | 030-330 | TAT Sensor Heating | Heating of the total air temperature sensors. |
| | 030-400 | | Windows Windshields and Doors | Protection of windows, windshields and doors against ice and rain. |
| | | 030-410 | Windshield Wiper | The windshield wipers. |
| | | 030-420 | Windshield Heating | Heating of the windshields. |
| | | 030-430 | Passenger Door Heating | Heating of the passenger doors. |
| | | 030-440 | EFVS Window Heating | Heating of the window of the enhanced flight vision system. |
| | 030-500 | | Antennas and Radomes | Protection of antennas and radomes against ice. |
| | 030-600 | | Propellers and Rotors | Protection of propellers and rotors against ice. |
| | 030-700 | | Water Waste Line Freeze Protection | Protection of water and waste lines against freezing. |
| | | 030-710 | Potable Water Heating | Heating of the potable water lines. |
| | | 030-720 | Grey Water Heating | Heating of the grey water lines. |
| | | 030-730 | Recirculating WSP Valve Heating | Heating of the recirculating service-panel valve. |
| | | 030-740 | Vacuum Waste Heating | Heating of the vacuum waste lines. |
| | 030-800 | | Ice Detection | Detection of ice. |
| | | 030-810 | Ice Detector | The ice detectors. |
| | | 030-820 | Super Large Droplet Ice Detector | Detection of icing by supercooled large droplets. |
| | 030-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 030-910 | Electrothermal Anti Ice Power Architecture | The power architecture of electrothermal anti-icing, which replaces engine bleed, supplied from the high-voltage DC bus of `024-980`. |
| | | 030-920 | Bleedless Energy Integrated Ice Protection | The bleedless, energy-integrated content of ice protection: electrothermal power, anti-icing with waste heat of the energy system, the bleedless air interface, and integrated detection and protection control. |
| | | 030-930 | Waste Heat Anti Icing | Anti-icing with waste heat recovered from the energy system, coupled with `021-980` and `028-980`. |
| | | 030-950 | Bleedless Anti Ice Air Interface | The interface of anti-icing with a bleedless air supply, coupled with `021-980`. |
| | | 030-970 | Integrated Ice Detection and Protection Control | Integrated control of ice detection and protection in the bleedless, energy-integrated architecture. |
| | | 030-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.4.2 Chapter [`031`](030-039_Protection-and-Mechanical-Systems/031_Indicating-and-Recording-Systems/README.md) — Indicating and Recording Systems

Table 28. Chapter 031 — Indicating and Recording Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 031 | | | Indicating and Recording Systems | Panels and instruments, recorders, central computers, warning and displays, and automatic data reporting, with the indication and recording of the energy system. |
| | 031-000 | | General | What applies to the chapter as a whole. |
| | 031-100 | | Instrument and Control Panels | The instrument and control panels of the flight deck. |
| | | 031-110 | Main Panel | The main instrument panel of the flight deck. |
| | | 031-120 | Glareshield Panel | The glareshield panel. |
| | | 031-130 | Lighting Panel | The panel of the lighting controls. |
| | | 031-140 | Pedestal Panel | The pedestal panel. |
| | | 031-150 | Overhead Panel | The overhead panel. |
| | | 031-160 | Circuit Breaker Panel | The circuit breaker panel. |
| | | 031-170 | Multifunction Panel | The multifunction panel. |
| | 031-200 | | Independent Instruments | Instruments that work independently of the central systems. |
| | | 031-210 | Clock | The clock. |
| | | 031-220 | Chronometer | The chronometer. |
| | 031-300 | | Recorders | The flight recorders: recorders of voice and flight data, and quick-access recorders. |
| | | 031-310 | Digital Voice Data Recorder | The digital recorder of voice and flight data, with its underwater locator beacon and its sensors. |
| | | 031-320 | Quick Access Recorder | The quick-access recorder of flight data. |
| | 031-400 | | Central Computers | The central computers and the data buses that join them. |
| | | 031-410 | Modular Avionics Unit | The modular avionics units. |
| | | 031-420 | ASCB Bus | The avionics standard communication bus that joins the central computers. |
| | | 031-430 | General Purpose A429 Bus | The general-purpose data buses to ARINC 429. |
| | 031-500 | | Central Warning | Central warning of the crew: aural warning, master warning and caution, and crew alerting. |
| | | 031-510 | Aural Warning | Aural warnings to the crew. |
| | | 031-520 | Master Warning Caution | Master warning and caution. |
| | | 031-530 | Visual Warning Function CAS | The visual warning function of the crew alerting system. |
| | 031-600 | | Central Display | The central display system. |
| | | 031-610 | Displays | The displays. |
| | | 031-620 | Cursor Control | Cursor control of the displays. |
| | 031-700 | | Automatic Data Reporting Systems | Automatic reporting of aircraft data to the ground. |
| | 031-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 031-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: indication and recording of the energy system, namely energy state and health, high-voltage status, crew alerting for the energy system, and recording of its parameters for condition monitoring and the digital product passport. |

#### 3.4.3 Chapter [`032`](030-039_Protection-and-Mechanical-Systems/032_Landing-Gear/README.md) — Landing Gear

Table 29. Chapter 032 — Landing Gear

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 032 | | | Landing Gear | The landing gear: main and nose gear and their doors, extension and retraction, wheels and brakes, steering, position and warning, supplementary gear, and electric actuation, braking and taxi drive. |
| | 032-000 | | General Landing Gear | What applies to the chapter as a whole. |
| | 032-100 | | Main Landing Gear and Doors | The main landing gear and its doors. |
| | | 032-110 | Main Landing Gear Structure | The structure of the main landing gear. |
| | | 032-120 | Main Landing Gear Doors | The doors of the main landing gear. |
| | 032-200 | | Nose Landing Gear and Doors | The nose landing gear and its doors. |
| | | 032-210 | Nose Landing Gear Structure | The structure of the nose landing gear. |
| | | 032-220 | Nose Landing Gear Doors | The doors of the nose landing gear. |
| | 032-300 | | Extension and Retraction | Extension and retraction of the landing gear. |
| | | 032-310 | Main Gear Extension Retraction Electric EMA | Extension and retraction of the main gear by electro-mechanical actuators. |
| | | 032-320 | Nose Gear Extension Retraction Electric EMA | Extension and retraction of the nose gear by electro-mechanical actuators. |
| | | 032-330 | Gear Extension Retraction Control | Control of the extension and retraction of the gear. |
| | | 032-340 | Emergency Free Fall Extension | Extension of the gear by free fall in an emergency. |
| | | 032-350 | Emergency Electrical Release | Electrical release of the gear in an emergency. |
| | 032-400 | | Wheels and Brakes | The wheels and brakes. |
| | | 032-410 | Main Brake Electric Brake by Wire | The main brakes, electrically actuated and commanded by wire. |
| | | 032-440 | Emergency Parking Brake Electric | The emergency and parking brake, electrically actuated. |
| | | 032-470 | Brake Temperature Monitoring | Monitoring of the temperature of the brakes. |
| | | 032-490 | Wheels Brakes and Tyres | The wheels, brakes and tyres as parts. |
| | 032-500 | | Steering | Steering on the ground. |
| | | 032-520 | Steering Hydraulic System Electric | The power system of steering, hydraulic where it is retained or electric. |
| | | 032-530 | Steering Electric Electronic Green Native Primary | Electric and electronic steering, the primary green-native solution. |
| | 032-600 | | Position and Warning | Indication of the position of the gear, and its warnings. |
| | | 032-610 | Landing Gear Indicating | Indication of the landing gear. |
| | | 032-620 | Air Ground Weight on Wheels | Sensing of the air and ground state from the weight on the wheels. |
| | | 032-630 | Warning | The warnings of the landing gear. |
| | 032-700 | | Supplementary Gear | Landing gear in addition to the main and nose gear. |
| | 032-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 032-910 | Electric Gear Actuation Architecture | The architecture of electric actuation of the landing gear. |
| | | 032-920 | Electric Landing Gear Actuation Braking and Taxi | Electric actuation, braking and taxiing of the landing gear as a whole. |
| | | 032-930 | Electric Braking | Electric braking. |
| | | 032-950 | Electric Nose Wheel Steering Integration | Integration of electric nose wheel steering. |
| | | 032-970 | Gear and Brake Health Monitoring | Monitoring of the health of the gear and the brakes. |
| | | 032-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |
| | | 032-990 | Electric Taxi Drive | Electric drive of the wheels for taxiing. |

#### 3.4.4 Chapter [`033`](030-039_Protection-and-Mechanical-Systems/033_Lights/README.md) — Lights

Table 30. Chapter 033 — Lights

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 033 | | | Lights | The lights of the aircraft, inside and outside, and emergency lighting, with lighting that is LED-native and managed for energy. |
| | 033-000 | | General Lights | What applies to the chapter as a whole. |
| | 033-100 | | Flight Deck Lights | The lights of the flight deck. |
| | | 033-110 | Flight Deck Lights | The general lights of the flight deck. |
| | | 033-120 | Instrument and Panel Lights | The lighting of instruments and panels. |
| | | 033-150 | Flood Storm Lights | The flood and storm lights of the flight deck. |
| | 033-200 | | Passenger Cabin Lights | The lights of the passenger cabin. |
| | | 033-210 | Cabin Lights | The general lighting of the cabin. |
| | | 033-220 | Airstair Lights | The lights of the airstair. |
| | | 033-230 | Warning Signs | The warning signs of the cabin. |
| | | 033-240 | Attendant Call Indicators | The indicators of calls to the cabin attendants. |
| | | 033-250 | Reading Lights | The reading lights. |
| | | 033-260 | Courtesy Lights | The courtesy lights. |
| | | 033-270 | Wardrobe Stowage Lights | The lights of wardrobes and stowage. |
| | | 033-280 | Lavatory Lights | The lights of the lavatories. |
| | | 033-290 | Galley Lights | The lights of the galleys. |
| | 033-300 | | Cargo and Service Compartment Lights | The lights of the cargo and service compartments. |
| | | 033-310 | Cargo Compartment Lights | The lights of the cargo compartments. |
| | | 033-320 | Service Compartment Lights | The lights of the service compartments. |
| | | 033-330 | Baggage Compartment Lights | The lights of the baggage compartments. |
| | 033-400 | | External Lights | The external lights. |
| | | 033-410 | Landing Lights | The landing lights. |
| | | 033-420 | Taxi Lights | The taxi lights. |
| | | 033-430 | Navigation Lights | The navigation lights. |
| | | 033-440 | Inspection Lights | The lights for inspecting the exterior of the aircraft. |
| | | 033-450 | Red Beacon | The red anti-collision beacon. |
| | | 033-460 | Logotype Lights | The lights that illuminate the logotype. |
| | | 033-470 | Strobe Lights | The strobe lights. |
| | 033-500 | | Emergency Lighting | Emergency lighting. |
| | | 033-510 | Flashlight | The flashlights carried for emergencies. |
| | 033-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 033-910 | LED Native Lighting and Efficiency | LED-native lighting and its efficiency. |
| | | 033-920 | LED Native Lighting and Energy Management | LED-native lighting and the management of its energy, as a whole. |
| | | 033-930 | Lighting Electrical Load Management | Management of the electrical load of lighting. |
| | | 033-950 | Energy Independent Emergency Egress Marking Photoluminescent | Photoluminescent marking of the emergency escape path, which needs no energy. |
| | | 033-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.4.5 Chapter [`034`](030-039_Protection-and-Mechanical-Systems/034_Navigation/README.md) — Navigation

Table 31. Chapter 034 — Navigation

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 034 | | | Navigation | Navigation of the aircraft: flight environment data, attitude and direction, landing and taxiing aids, position determination, flight management and navigation equipment, with navigation and flight management aware of the energy state. |
| | 034-000 | | General Navigation | What applies to the chapter as a whole. |
| | 034-100 | | Flight Environment Data | Data on the flight environment: air data and their standby. |
| | | 034-110 | Integrated Electronic Standby System | The integrated electronic standby instrument system. |
| | | 034-130 | Integrated Pitot Static AOA System | The integrated pitot, static and angle-of-attack system. |
| | | 034-150 | Air Data Computing ADC TAT | Air data computing, total air temperature included. |
| | 034-200 | | Attitude and Direction | Attitude and direction of the aircraft. |
| | | 034-230 | Standby Compass | The standby compass. |
| | | 034-250 | Head Up Guidance System | The head-up guidance system. |
| | | 034-260 | Inertial Reference System Micro IRU | The inertial reference system. |
| | | 034-270 | Enhanced Flight Vision System | The enhanced flight vision system. |
| | 034-300 | | Landing and Taxiing Aids | Aids for landing and taxiing. |
| | | 034-310 | Radar Altimeter | The radar altimeter. |
| | | 034-320 | VHF Nav VOR LOC Marker Glide Slope | VHF navigation: VOR, localizer, marker beacon and glide slope. |
| | 034-400 | | Independent Position Determining | Determination of position independently of ground stations, and the detection of terrain, weather, traffic and lightning. |
| | | 034-410 | EGPWS Windshear | Warning of proximity to terrain, and of windshear. |
| | | 034-420 | Weather Radar | The weather radar. |
| | | 034-430 | TCAS | Traffic alert and collision avoidance. |
| | | 034-440 | Lightning Sensor | The lightning sensor. |
| | 034-500 | | Dependent Position Determining | Determination of position that depends on ground or satellite stations. |
| | | 034-510 | DME | Distance measuring equipment. |
| | | 034-520 | Transponder | The transponder. |
| | | 034-530 | ADF | The automatic direction finder. |
| | | 034-560 | GPS | Satellite positioning. |
| | 034-600 | | Flight Management Computing | Flight management computing. |
| | | 034-610 | Flight Management System | The flight management system. |
| | 034-700 | | Navigation Antennas and Radio Equipment Installation | The navigation antennas and the installation of radio equipment. |
| | | 034-710 | Navigation Antennas | The navigation antennas. |
| | | 034-720 | Modular Radio Cabinet MRC MMRC NIM | The modular radio cabinets and their modules. |
| | 034-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 034-910 | Energy Aware FMS Range Reserve from Energy State | Flight management that computes range and reserves from the energy state. |
| | | 034-920 | Energy Aware Navigation and Flight Management | Navigation and flight management aware of the energy state, as a whole. |
| | | 034-930 | Energy Optimal Trajectory Optimization Green Routing | Optimization of the trajectory for energy, and routing for lower environmental impact. |
| | | 034-950 | Electric Taxi Navigation Guidance | Guidance for taxiing with an electric drive. |
| | | 034-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.4.6 Chapter [`035`](030-039_Protection-and-Mechanical-Systems/035_Oxygen/README.md) — Oxygen

Table 32. Chapter 035 — Oxygen

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 035 | | | Oxygen | Oxygen for the crew and the passengers, portable oxygen and protective breathing equipment, and the segregation of oxygen from the zones of the energy carrier and of high voltage. |
| | 035-000 | | General Oxygen | What applies to the chapter as a whole. |
| | 035-100 | | Crew Oxygen Cylinder Charging Valve Mask | Oxygen for the crew: cylinders, charging, valves and masks. |
| | | 035-110 | Crew Control Indicating | Control and indication of the crew oxygen. |
| | | 035-120 | Oxygen Cylinder Bay Ventilation | Ventilation of the bay of the oxygen cylinders. |
| | 035-200 | | Passenger Cabin Oxygen Chemical Generator Gaseous | Oxygen for the passenger cabin, from chemical generators or gaseous storage. |
| | | 035-210 | Passenger Control Indicating | Control and indication of the passenger oxygen. |
| | | 035-220 | Passenger Gaseous Oxygen System | The gaseous oxygen system of the passengers. |
| | 035-300 | | Portable Oxygen Cylinder Mask PBE | Portable oxygen: cylinders, masks and protective breathing equipment. |
| | 035-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 035-910 | Zonal Segregation from Cryogenic Carrier and High Voltage Zones | Segregation of oxygen from the zones of a cryogenic carrier and of high voltage. |
| | | 035-920 | Oxygen System Integration Safety | The safety of the oxygen system in its integration with the aircraft. |
| | | 035-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.4.7 Chapter [`036`](030-039_Protection-and-Mechanical-Systems/036_Pneumatic/README.md) — Pneumatic

Table 33. Chapter 036 — Pneumatic

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 036 | | | Pneumatic | Pneumatic air: bleed distribution, where an architecture keeps it, its indication and leak detection, ozone conversion, and the bleedless architecture and the migration of pneumatic functions. |
| | 036-000 | | General Pneumatic | What applies to the chapter as a whole. |
| | 036-100 | | Air Bleed Distribution | Distribution of bleed air, where an architecture takes it. |
| | | 036-110 | Engine Pneumatic Bleed System | The bleed system of the propulsion engines, where they supply bleed. |
| | | 036-120 | APU Pneumatic Bleed System | The bleed system of the auxiliary power unit, where it supplies bleed. |
| | | 036-130 | Ground Air Supply HP | Supply of high-pressure air from the ground. |
| | | 036-140 | Bleed Control Overpressure HPSOV | Control of bleed, and protection against overpressure by the high-pressure shutoff valve. |
| | | 036-150 | Water Tank Pressurization | Pressurization of the water tank. |
| | 036-200 | | Pneumatic Indicating Bleed Leak Detection | Indication of the pneumatic system, and detection of bleed leaks. |
| | 036-300 | | Ozone Conversion | Conversion of ozone in the supplied air. |
| | 036-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 036-910 | Bleedless Doctrine No Engine APU Bleed Offtake | The bleedless doctrine: no bleed is taken from the propulsion or the auxiliary power unit. |
| | | 036-920 | Bleedless Architecture and Function Migration | The bleedless architecture and the migration of pneumatic functions to other chapters, as a whole. |
| | | 036-930 | Function Migration Map | The map of where each pneumatic function migrates. |
| | | 036-950 | Residual Dedicated Pneumatic Provision | A dedicated pneumatic provision that remains where a function still needs one. |
| | | 036-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.4.8 Chapter [`037`](030-039_Protection-and-Mechanical-Systems/037_Vacuum/README.md) — Vacuum

Table 34. Chapter 037 — Vacuum

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 037 | | | Vacuum | Vacuum: its source, distribution and indication, and electric vacuum where a residual need remains. |
| | 037-000 | | General Vacuum | What applies to the chapter as a whole. |
| | 037-100 | | Vacuum Source Engine Driven Pump | The source of vacuum, an engine-driven pump where an architecture has one. |
| | 037-200 | | Vacuum Distribution | Distribution of vacuum. |
| | 037-300 | | Vacuum Indicating | Indication of vacuum. |
| | 037-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 037-910 | Electric Vacuum Source for Any Residual Need | An electric source of vacuum for any residual need. |
| | | 037-920 | Electric Vacuum Provision | Electric provision of vacuum, as a whole. |
| | | 037-930 | Vacuum Waste Motive | Vacuum as the motive force of waste transport. |
| | | 037-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.4.9 Chapter [`038`](030-039_Protection-and-Mechanical-Systems/038_Water-and-Waste/README.md) — Water and Waste

Table 35. Chapter 038 — Water and Waste

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 038 | | | Water and Waste | Potable and wash water, waste disposal, the air supply of the water system, recovery of product water from fuel cells, and quantity indication and control. |
| | 038-000 | | General | What applies to the chapter as a whole. |
| | 038-100 | | Potable | Potable water. |
| | 038-200 | | Wash | Water for washing. |
| | 038-300 | | Waste Disposal | Disposal of waste. |
| | 038-400 | | Air Supply | The air supply of the water and waste systems. |
| | 038-500 | | Fuel Cell Product Water Recovery | Recovery of the water that fuel cells produce, where the energy system has fuel cells. |
| | 038-600 | | Quantity Indicating and Control | Indication and control of the quantities of water and waste. |
| | 038-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 038-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.4.10 Chapter [`039`](030-039_Protection-and-Mechanical-Systems/039_Electrical-and-Electronic-Panels-and-Multipurpose-Components/README.md) — Electrical and Electronic Panels and Multipurpose Components

Table 36. Chapter 039 — Electrical and Electronic Panels and Multipurpose Components

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 039 | | | Electrical and Electronic Panels and Multipurpose Components | Electrical and electronic panels, racks, multipurpose components and circuit cards and modules, with their installation, cooling, identification and configuration. |
| | 039-000 | | General | What applies to the chapter as a whole. |
| | 039-200 | | Electrical and Electronic Equipment Racks | The racks of electrical and electronic equipment. |
| | 039-300 | | Multipurpose Components | Components that serve more than one system. |
| | 039-400 | | Circuit Cards and Modules | Circuit cards and modules. |
| | 039-500 | | Installation and Cooling | Installation and cooling of electrical and electronic equipment. |
| | 039-600 | | Identification and Configuration | Identification and configuration of electrical and electronic equipment. |
| | 039-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 039-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

### 3.5 Master range [`040–049`](040-049_Avionics-Information-Systems-and-APU/README.md) — Avionics Information Systems and APU

#### 3.5.1 Chapter [`040`](040-049_Avionics-Information-Systems-and-APU/040_Multisystem/README.md) — Multisystem

Table 37. Chapter 040 — Multisystem

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 040 | | | Multisystem | Functions and interfaces that span more than one system: shared resources and computing, integration and coordination, and the propagation and isolation of failures. |
| | 040-000 | | General | What applies to the chapter as a whole. |
| | 040-100 | | Multisystem Functions | Functions that more than one system performs together. |
| | 040-200 | | Cross System Interfaces | The interfaces between systems. |
| | 040-300 | | Shared Resources and Computing | Resources and computing that systems share. |
| | 040-400 | | System Integration and Coordination | Integration and coordination of systems. |
| | 040-500 | | Failure Propagation and Isolation | Propagation of failures between systems, and their isolation. |
| | 040-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 040-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.5.2 Chapter [`041`](040-049_Avionics-Information-Systems-and-APU/041_Mass-Balance-and-CG-Management/README.md) — Mass Balance and CG Management

Table 38. Chapter 041 — Mass Balance and CG Management

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 041 | | | Mass Balance and CG Management | Management of mass properties and centre of gravity: control of the centre of gravity, ballast and trim mass, the effect of the quantity of energy carrier, transfer and balance in flight, and indication to the crew. |
| | 041-000 | | General | What applies to the chapter as a whole. |
| | 041-100 | | Mass Properties Management | Management of the mass properties of the aircraft. |
| | 041-200 | | Centre of Gravity Control | Control of the position of the centre of gravity. |
| | 041-300 | | Ballast and Trim Mass | Ballast and trim mass. |
| | 041-400 | | Energy Carrier Quantity and CG | The quantity of energy carrier on board and its effect on the centre of gravity. |
| | 041-500 | | In Flight Transfer and Balance | Transfer of mass in flight to keep the aircraft in balance. |
| | 041-600 | | Indicating and Crew Interface | Indication of mass and balance, and its interface with the crew. |
| | 041-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 041-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.5.3 Chapter [`042`](040-049_Avionics-Information-Systems-and-APU/042_Integrated-Modular-Avionics/README.md) — Integrated Modular Avionics

Table 39. Chapter 042 — Integrated Modular Avionics

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 042 | | | Integrated Modular Avionics | The integrated modular avionics: a shared computing platform that hosts avionics functions under guarantees of partitioning, with its data network, remote input and output, the governance of hosting, and the management of health and resources. |
| | 042-000 | | General | What applies to the chapter as a whole: the architecture of the platform, the doctrine of partitioning and the standards of the platform. |
| | 042-100 | | Core Processing Platform | The processing platform: cabinets and modules, the core software and partitioning kernel, power and cooling interfaces, and the provisioning of modules. |
| | | 042-110 | Scope and Definitions | The scope and terms of the processing platform, such as cabinet and module. |
| | | 042-120 | Processing Cabinets and Module Architecture | The set of processing cabinets and the architecture of their modules, with growth and spare provisions declared by configuration. |
| | | 042-130 | Platform Core Software and Partitioning Kernel | The core software of the platform and its partitioning kernel, with time and space partitioning to the ARINC 653 service model. |
| | | 042-140 | Platform Power Interfaces and Quality | The power interfaces of the platform and the power quality they declare to the electrical system. |
| | | 042-150 | Thermal Dissipation and Equipment Cooling Interfaces | The heat dissipated by modules and cabinets, and their interfaces with equipment cooling. |
| | | 042-160 | Module Level Provisioning Installation and Growth | Provisioning of modules: slot assignment, keying against wrong insertion, configuration, installation and growth. |
| | | 042-170 | Interfaces and Boundaries | The interfaces and boundaries of the processing platform with the network and the other nodes. |
| | | 042-180 | Evidence and Certification Data | The evidence and certification data of the processing platform: life-cycle data, hardware qualification data and the configuration index. |
| | 042-200 | | Avionics Data Network | The deterministic avionics data network: architecture and topology, transport and traffic contracts, switches and end systems, configuration and data loading, and time distribution. |
| | | 042-210 | Scope and Definitions | The scope and terms of the network, such as a deterministic network, one whose worst-case delivery properties are bounded. |
| | | 042-220 | Network Architecture and Topology | The architecture and topology of the network, with its doctrine of redundant, independent planes. |
| | | 042-230 | Deterministic Transport and Traffic Contracts | Deterministic transport and the traffic contracts it guarantees, on switched full-duplex deterministic Ethernet as the reference class. |
| | | 042-240 | Switches and Network Devices | The switches and network devices: forwarding by loaded tables, policing of traffic contracts and filtering of domains. |
| | | 042-250 | End Systems and Interface Points | The end systems and interface points of the network, hosted on the processing modules. |
| | | 042-260 | Network Configuration and Data Loading | The configuration of the network and its loading as data: contract and forwarding tables, policing parameters and domain filters. |
| | | 042-270 | Time Distribution and Synchronization | Distribution and synchronization of the platform time over the network. |
| | | 042-280 | Interfaces and Boundaries | The interfaces and boundaries of the network with the platform and the other nodes. |
| | | 042-290 | Evidence and Certification Data | The evidence and certification data of the network: analyses of determinism, checks of configuration consistency, and qualification. |
| | 042-300 | | Remote Interface and IO Concentration | Remote interface units and the concentration of input and output: acquisition, conditioning and digitization of signals near their sources, publication to the network, and command outputs. |
| | | 042-310 | Scope and Definitions | The scope and terms of remote input and output, such as the remote interface unit. |
| | | 042-320 | Remote Unit Architecture and Installation Zones | The architecture of the remote units and their installation. |
| | | 042-330 | Signal Acquisition Conditioning and Digitization | Acquisition, conditioning and digitization of signals. |
| | | 042-340 | IO Concentration and Publication | Concentration of channels into network publications, grouped by the needs of consumers and by refresh class. |
| | | 042-350 | Command Output and Effector Interfaces | Command outputs and the interfaces with effectors, with the safe state taken on the loss of a valid command. |
| | | 042-360 | Configuration and Data Loading | The configuration of each remote unit and its loading as data: channel mapping, conditioning parameters, grouping of publications and safe states. |
| | | 042-370 | Built In Test and Health Reporting | Built-in test of channels and units, and the reporting of their health. |
| | | 042-380 | Interfaces and Boundaries | The interfaces and boundaries of remote input and output with the platform and the other nodes. |
| | | 042-390 | Evidence and Certification Data | The evidence and certification data of remote input and output: accuracy and latency of channels, environmental qualification and test coverage. |
| | 042-400 | | Hosted Function Partitioning and Configuration | The governance of hosting: allocation of partitions, resource budgets, protection against interference, the configuration data set and incremental acceptance. |
| | | 042-410 | Scope and Definitions | The scope and terms of hosting, such as a hosted function: an application owned by its functional chapter and accepted for hosting here. |
| | | 042-420 | Partition Allocation and Hosting Plan | Allocation of hosted functions to partitions and modules: the hosting plan. |
| | | 042-430 | Resource Budgets and Guarantees | The resource budgets and guarantees under which every hosted function operates: time, memory, network contracts, and input and output. |
| | | 042-440 | Interference Protection and Multicore Usage Domain | Protection against interference between hosted functions, and the usage domain of multicore processors. |
| | | 042-450 | Configuration Data Set and Change Control | The configuration data set of hosting, generated from the plan and the budgets, and its change control. |
| | | 042-460 | Incremental Acceptance and Roles | Incremental acceptance of the platform and of the hosted functions, and the roles in it. |
| | | 042-470 | Machine Learning and Adaptive Hosted Functions | Hosting of machine-learning and adaptive functions, under governance aware of certification. |
| | | 042-480 | Interfaces and Boundaries | The interfaces and boundaries of hosting with the platform and the other nodes. |
| | | 042-490 | Evidence and Certification Data | The evidence and certification data of hosting: the hosting plan and its rationale, budget verification and interference analyses. |
| | 042-500 | | Interfaces and Boundaries | The interfaces and boundaries of the integrated modular avionics as a whole. |
| | 042-600 | | Platform Health and Resource Management | Guardianship of the integrated modular avionics in operation: health monitoring of platform, network and remote units, containment of faults, surveillance of resource margins, degraded modes and reconfiguration, and reporting. |
| | | 042-610 | Scope and Definitions | The scope and terms of health management, such as health event and fault containment region. |
| | | 042-620 | Health Monitoring Architecture | The architecture of health monitoring: the collection of built-in test results from modules, network and remote units. |
| | | 042-630 | Fault Detection Isolation and Containment | Detection, isolation and containment of faults, with the coverage declared for each class of failure. |
| | | 042-640 | Resource Monitoring and Margin Surveillance | Monitoring of resource use against its budgets, and surveillance of the margins. |
| | | 042-650 | Degraded Modes and Reconfiguration | Degraded modes of the platform and its reconfiguration on qualified triggers. |
| | | 042-660 | Annunciation and Crew Interface Boundary | The boundary with annunciation to the crew: what matters to operation now, against what matters to maintenance later. |
| | | 042-670 | Maintenance Reporting and Prognostics Boundary | The boundary with maintenance reporting and prognostics: fault records, margin trends and reconfiguration history sent to the onboard maintenance system. |
| | | 042-690 | Evidence and Certification Data | The evidence and certification data of health management: substantiation of detection coverage, and analyses of false and missed detection. |
| | 042-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 042-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.5.4 Chapter [`043`](040-049_Avionics-Information-Systems-and-APU/043_Aircraft-Energy-Management-System/README.md) — Aircraft Energy Management System

Table 40. Chapter 043 — Aircraft Energy Management System

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 043 | | | Aircraft Energy Management System | Management of the energy of the aircraft as a whole: arbitration between sources and loads, planning of mission energy, power quality and modes, interfaces with the crew and auto flight, and indication and recording. |
| | 043-000 | | General | What applies to the chapter as a whole. |
| | 043-100 | | Energy Management Functions | The functions of energy management. |
| | 043-200 | | Source and Load Arbitration | Arbitration between the energy sources and the loads. |
| | 043-300 | | Mission Energy Planning | Planning of the energy of a mission. |
| | 043-400 | | Power Quality and Mode Management | Management of power quality and of the operating modes of the energy system. |
| | 043-500 | | Crew and Auto Flight Interfaces | The interfaces of energy management with the crew and with auto flight. |
| | 043-600 | | Indicating and Recording | Indication and recording of energy management. |
| | 043-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 043-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.5.5 Chapter [`044`](040-049_Avionics-Information-Systems-and-APU/044_Cabin-Systems/README.md) — Cabin Systems

Table 41. Chapter 044 — Cabin Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 044 | | | Cabin Systems | The cabin systems: the cabin core, passenger experience and connectivity, external communication and broadband, and cabin monitoring. |
| | 044-000 | | General | What applies to the chapter as a whole: the architecture of cabin systems and their standards. |
| | 044-100 | | Cabin Core System | The cabin core system: passenger address, cabin interphone, cabin management and attendant panels, and the core of the cabin network. |
| | 044-200 | | Passenger Experience and Connectivity | Passenger experience and connectivity: in-flight entertainment, wireless streaming, integration of personal devices and power at the seats. |
| | 044-300 | | External Communication and Broadband | The service equipment of cabin broadband and external communication; radios and antennas belong to `023`. |
| | 044-400 | | Cabin Monitoring and Surveillance | Monitoring and surveillance of the cabin: video, surveillance of door areas and cabin sensors for the awareness of the crew. |
| | 044-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 044-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: management of the electrical loads of the cabin and coordination of their shedding, and monitoring of the health of cabin systems. |

#### 3.5.6 Chapter [`045`](040-049_Avionics-Information-Systems-and-APU/045_Onboard-Maintenance-Systems/README.md) — Onboard Maintenance Systems

Table 42. Chapter 045 — Onboard Maintenance Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 045 | | | Onboard Maintenance Systems | Onboard maintenance: the central maintenance function, data loading and configuration control, condition monitoring and prognostics, maintenance data interfaces and reporting, and the governance of maintenance data. |
| | 045-000 | | General | What applies to the chapter as a whole: the architecture of onboard maintenance and its standards. |
| | 045-100 | | Central Maintenance Function | The central maintenance function: correlation of faults, maintenance messages and the interfaces with member systems. |
| | 045-200 | | Data Loading and Configuration Control | Loading of software and data, reporting of configuration, and control of loadable items. |
| | 045-300 | | Condition Monitoring and Prognostics | Acquisition of parameters for health management, monitoring of usage, and prognostics of the energy carrier, actuation power and other systems. |
| | 045-400 | | Maintenance Data Interfaces and Reporting | The interfaces for reporting to the ground and exchanging maintenance data; the air-ground bearers belong to `023` and `046`. |
| | 045-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 045-910 | Maintenance Data Governance | Governance of maintenance data: records fit to serve as evidence, traceability over the life cycle, and the hooks of the digital product passport. |
| | | 045-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.5.7 Chapter [`046`](040-049_Avionics-Information-Systems-and-APU/046_Information-Systems/README.md) — Information Systems

Table 43. Chapter 046 — Information Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 046 | | | Information Systems | Information systems outside the avionics domain: flight deck information, air-ground information exchange, onboard servers and networks, passenger information, and the security domains and gateways between them. |
| | 046-000 | | General | What applies to the chapter as a whole: the architecture of information systems and the doctrine of their domains. |
| | 046-100 | | Flight Deck Information Systems | The information systems of the flight deck: the electronic flight bag and information services. |
| | 046-200 | | Air Ground Information Exchange | The service layer and gateways of data link for exchanging operational and maintenance information; the radio bearers belong to `023`. |
| | 046-300 | | Onboard Servers and Networks | Servers, storage and networks of the open-world domain, outside the avionics domain. |
| | 046-400 | | Passenger Cabin Information | Information services and content delivery to the passengers. |
| | 046-500 | | Security Domains and Gateways | Separation of the domains of aircraft control, airline information and passengers: gateways, data diodes and filtering. |
| | 046-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 046-910 | Information Governance and Evidence | Governance of information and its evidence: logging, integrity, records and the evidence provisions of information systems. |
| | | 046-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.5.8 Chapter [`047`](040-049_Avionics-Information-Systems-and-APU/047_Inerting-and-Protective-Atmospheres/README.md) — Inerting and Protective Atmospheres

Table 44. Chapter 047 — Inerting and Protective Atmospheres

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 047 | | | Inerting and Protective Atmospheres | Generation, distribution and monitoring of inert or protective atmospheres in protected volumes, and their management. |
| | 047-000 | | General | What applies to the chapter as a whole: the doctrine of protective atmospheres, the register of protected volumes and the safety standards. |
| | 047-100 | | Inert Gas Generation | Onboard generation of inert gas, and its service provisions. |
| | 047-200 | | Inert Gas Distribution | Distribution of inert gas to the protected volumes: lines, valves and flow control. |
| | 047-300 | | Protected Volume Interfaces | The interfaces with the protected volumes, such as the bays of the energy carrier: injection and purge provisions, and coordination of sealing. |
| | 047-400 | | Atmosphere Monitoring and Indication | Sensing of the concentrations of oxygen and of flammable gas in the protected volumes, and indication and warning of the inerting state. |
| | 047-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 047-910 | Inerting Management | Management of inerting: scheduling, mode logic and dispatch. |
| | | 047-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.5.9 Chapter [`048`](040-049_Avionics-Information-Systems-and-APU/048_In-flight-Environmental-Monitoring-and-Contrail-Mitigation/README.md) — In flight Environmental Monitoring and Contrail Mitigation

Table 45. Chapter 048 — In flight Environmental Monitoring and Contrail Mitigation

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 048 | | | In flight Environmental Monitoring and Contrail Mitigation | Monitoring of the atmosphere in flight and mitigation of contrails: atmospheric sensing, prediction and detection of contrails, recording and downlink of data, and the interfaces with the crew and auto flight. |
| | 048-000 | | General | What applies to the chapter as a whole. |
| | 048-100 | | Atmospheric Sensing | Sensing of the atmosphere in flight. |
| | 048-200 | | Contrail Prediction and Detection | Prediction and detection of contrails. |
| | 048-500 | | Data Recording and Downlink | Recording and downlink of environmental data. |
| | 048-600 | | Crew and Auto Flight Interfaces | The interfaces of environmental monitoring with the crew and auto flight. |
| | 048-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 048-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.5.10 Chapter [`049`](040-049_Avionics-Information-Systems-and-APU/049_Auxiliary-Power-Module/README.md) — Auxiliary Power Module

Table 46. Chapter 049 — Auxiliary Power Module

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 049 | | | Auxiliary Power Module | Airborne auxiliary power as a module, whatever its technology: power unit, energy feed, air and exhaust, thermal management, power output and conversion, controls and indication. |
| | 049-000 | | General | What applies to the chapter as a whole: the architecture of the auxiliary power module, its variants by technology and its operating envelope. |
| | 049-100 | | APM Power Unit | The core of the module that generates power, such as a fuel-cell stack or a battery and converter. |
| | 049-200 | | APM Energy Feed | Supply of energy to the module: feed, regulation, isolation and shutoff; the storage and distribution of the carrier belong to `028`. |
| | 049-300 | | APM Air and Exhaust | Air supply and exhaust of the module, and management of the water it produces, where it produces water. |
| | 049-400 | | APM Thermal Management | Thermal management of the module: cooling loops, heat rejection and provisions for recovering waste heat. |
| | 049-500 | | APM Power Output and Conversion | Conversion, protection and connection of the output of the module to the electrical network; distribution on the network belongs to `024`. |
| | 049-600 | | APM Controls | Control of the module: control units, start and stop sequencing, and protective shutdown. |
| | 049-700 | | APM Indicating | Indication of the parameters of the module, and its interface with crew alerting. |
| | 049-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 049-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: management of the module, namely dispatch logic, state of health, and scheduling of its use for least energy. |

### 3.6 Master range [`050–059`](050-059_Primary-Structures-and-Programme-Interfaces/README.md) — Primary Structures and Programme Interfaces

#### 3.6.1 Chapter [`050`](050-059_Primary-Structures-and-Programme-Interfaces/050_Cargo-and-Accessory-Compartments/README.md) — Cargo and Accessory Compartments

Table 47. Chapter 050 — Cargo and Accessory Compartments

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 050 | | | Cargo and Accessory Compartments | Cargo and accessory compartments as fitted volumes: their linings, barriers, partitions, nets, loading provisions and insulation; their structure, fire protection and ventilation belong to other chapters. |
| | 050-000 | | General | What applies to the chapter as a whole: the register of compartments, the doctrine of fitted volumes, placarding and the classification of compartments. |
| | 050-100 | | Cargo Compartments | The cargo compartments as fitted volumes: their classes and the provisions of each volume. |
| | | 050-110 | Forward Cargo Compartment | The forward cargo compartment: its volume, class provisions and fittings. |
| | | 050-120 | Aft Cargo Compartment | The aft cargo compartment: its volume, class provisions and fittings. |
| | | 050-130 | Bulk and Special Compartments | The bulk compartment and the volumes for special stowage. |
| | 050-200 | | Cargo Loading and Restraint | Loading of cargo and its restraint within the compartments. |
| | | 050-210 | Loading and Retrieval Provisions | Provisions for loading and retrieving cargo, and the conveyance of unit loads where fitted. |
| | | 050-220 | Restraint Nets and Tie Downs | Cargo nets, door nets, crew-luggage nets and tie-down fittings, with their attachment provisions. |
| | 050-300 | | Cargo Compartment Fittings | The linings, barriers and partitions fitted to the cargo volumes. |
| | | 050-310 | Linings Ceilings and Floor Finishing | Sidewall and door linings, ceilings, protective covers and floor finishing of the cargo compartments, the fire-barrier linings included. |
| | | 050-320 | Partitions and Spill Barriers | Partitions, bulkhead closures and water-spill barriers of the compartments. |
| | 050-500 | | Accessory Compartments | Fitted volumes other than cargo: equipment, module and secure stowage compartments. |
| | | 050-510 | Equipment Compartment Provisions | The fitted provisions of the avionics and equipment compartments: linings, drip shields, access fittings and placards. |
| | | 050-520 | APM Compartment Provisions | The fitted provisions of the compartment of the auxiliary power module. |
| | | 050-530 | Energy Carrier Bay Provisions | The non-structural fitted provisions of the bay of the energy carrier: linings, drip and leak shields, and placarding. |
| | | 050-540 | Secure Stowage Provisions | Secure stowage: safes and stowage volumes with controlled access. |
| | 050-600 | | Compartment Insulation | Thermal and acoustic insulation of the compartments and of the areas next to them. |
| | | 050-610 | Thermal Acoustic Blankets | Sets of thermal-acoustic insulation blankets, their retainers and the management of moisture. |
| | | 050-620 | Cryogenic Zone Insulation Interfaces | The compartment-side insulation interfaces of cryogenic areas next to the storage of a cryogenic carrier. |
| | 050-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 050-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: management of the compartments, namely provisions for monitoring their condition, sensing of load and occupancy, and records of their configuration that feed the digital product passport. |

#### 3.6.2 Chapter [`051`](050-059_Primary-Structures-and-Programme-Interfaces/051_Standard-Practices-Structures/README.md) — Standard Practices Structures

Table 48. Chapter 051 — Standard Practices Structures

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 051 | | | Standard Practices Structures | Standard practices of structures: damage and smoothness, processes and treatments, materials, fastening and joining, standard design elements, balancing of control surfaces, standard repairs, and electrical bonding and protection. |
| | 051-000 | | General | What applies to the chapter as a whole: classification of structure, categories of repair, inspection requirements of repairs, and the doctrine of environmental effects. |
| | 051-100 | | Damage and Smoothness | Assessment of damage and degradation, and the requirements of aerodynamic smoothness. |
| | | 051-110 | Damage Assessment and Classification | Investigation and classification of damage, allowable damage, blend-out and crack arrest. |
| | | 051-120 | Aerodynamic Smoothness | Requirements of aerodynamic smoothness: limits of waviness and mismatch, and the doctrine of areas critical to laminar flow. |
| | | 051-130 | Corrosion and Environmental Degradation | Corrosion and environmental degradation: identification, removal, inspection and protection. |
| | | 051-140 | Nondestructive Inspection Standards | Standards of nondestructive inspection for metallic and composite structure. |
| | 051-200 | | Processes and Treatments | Process standards: protection, sealing, bonding and advanced manufacturing. |
| | | 051-210 | Surface Protection and Coatings | Standards of protective treatments and coating processes. |
| | | 051-220 | Sealing and Adhesive Bonding Processes | Standards of sealing processes, and the control of structural adhesive bonding. |
| | | 051-230 | Additive and Advanced Manufacturing Processes | Qualification of the processes of additive manufacturing and of advanced forming and joining. |
| | 051-300 | | Materials Standards | Standards of materials and the governance of their allowables. |
| | | 051-310 | Metallic Materials | Standards and allowables of metallic materials. |
| | | 051-320 | Composite and Thermoplastic Materials | Standards of composite and thermoplastic materials, weldable and recyclable thermoplastics included. |
| | | 051-330 | Cryogenic Compatible Materials and Sealants | Standards of materials and sealants for cryogenic and flammable-gas environments, resistance to embrittlement included. |
| | | 051-340 | Material Circularity and Traceability | The doctrine of materials at end of life, standards of recycled content, and the traceability of materials. |
| | 051-400 | | Fastening and Joining Standards | Standards of joining technology. |
| | | 051-410 | Fastener Standards | Standards of structural fasteners, their installation and torque, and the preparation of holes. |
| | | 051-420 | Bonded Joint Standards | Standards of design and acceptance of structural bonded joints. |
| | | 051-430 | Welded Joint Standards | Standards of welded and friction-stir joints in metallic and thermoplastic structure. |
| | 051-500 | | Standard Structural Design Elements | Families of standard design elements that the product chapters use; their instances live in the product structure of `053`. |
| | | 051-510 | Splice and Butt Joint Standards | Standard families of longitudinal splice straps, circumferential butt plates, shims and fillers. |
| | | 051-520 | Cutout Reinforcement Standards | Standard families of doublers for door, window and systems cutouts. |
| | | 051-530 | Shear Tie and Clip Standards | Standard families of shear ties, stringer clips and brackets for systems. |
| | | 051-540 | Lug and Fitting Standards | Standard families of machined lugs and tension-bolted fittings. |
| | 051-600 | | Control Surface Balancing | Standards of static and dynamic balancing of control surfaces, and their rebalancing after repair. |
| | 051-700 | | Standard Repairs | Families of standard repairs. |
| | | 051-710 | Metallic Repair Standards | Standard schemes of metallic repair and their acceptance criteria. |
| | | 051-720 | Composite Repair Standards | Standards of bonded and bolted composite repair: scarf and patch families, cure and verification. |
| | 051-800 | | Electrical Bonding and Protection | Standards of electrical bonding, grounding and protection against atmospheric electricity on composite primary structure. |
| | | 051-810 | Bonding and Grounding Standards | Standards of bonding and grounding on composite structure, high-voltage return and fault paths included. |
| | | 051-820 | Lightning and EMI Protection Standards | Standards of lightning strike protection and of shielding against electromagnetic interference for composite structure. |
| | 051-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 051-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]: governance of structural standards, namely their life-cycle control, governance of the allowables database, and evidence and traceability of their application. |

#### 3.6.3 Chapter [`052`](050-059_Primary-Structures-and-Programme-Interfaces/052_Doors/README.md) — Doors

Table 49. Chapter 052 — Doors

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 052 | | | Doors | Doors and their mechanisms as classes: passenger and crew doors, emergency exits and hatches, cargo, service and access doors, integral stairs, latching and locking, sensing and alerting interfaces, and seals. |
| | 052-000 | | General | What applies to the chapter as a whole: door classes, plug and non-plug principles, common hardware, and the doctrine of opening and rescue. |
| | | 052-010 | Door Classes Zoning and Doctrine | The doctrine of doors: plug and non-plug principles, the taxonomy of classes and its conventions. |
| | | 052-020 | Common Seals and Retainers | Classes of seal and retainer hardware shared across door types. |
| | | 052-030 | Common Locking Pins and Ground Security | Key locks, strap locks, pins and other hardware that secures doors on the ground. |
| | | 052-040 | Openability and Rescue Doctrine | The doctrine of opening from outside, access for rescue, and marking. |
| | 052-100 | | Passenger and Crew Doors | The class of passenger and crew doors: structure, guidance, mechanisms, residual-pressure provisions, assist and emergency opening. |
| | | 052-110 | Door Skin and Structure | The skins, internal structure and fittings of doors, as a class. |
| | | 052-120 | Hinge Support Arm and Guidance | Support arms, hinges and the structure of guidance kinematics. |
| | | 052-130 | Latching Box Mechanisms and Fittings | Latch box mechanisms, shafts and their fittings. |
| | | 052-140 | Vent Flaps and Residual Pressure Provisions | The structure of vent flaps and the protection against residual pressure. |
| | | 052-150 | Dampers Deflectors and Assist | Dampers, airstream deflectors and elements that assist opening. |
| | | 052-160 | Emergency Opening and Power Assist | Emergency opening systems as a class, with stored-energy and powered assist. |
| | | 052-170 | Slide Interface Girt Bar and Evacuation Provisions | The girt bar, the attachment of the slide and the evacuation provisions of doors. |
| | | 052-180 | Flight Deck Security Door | The class of reinforced flight deck doors: structure, locking and access control. |
| | 052-200 | | Emergency Exits and Escape Hatches | Classes of escape hatches and emergency exits: structure, latching, seals and environmental provisions. |
| | | 052-210 | Hatch Skin and Structure | The structural class of hatches, overwing types included. |
| | | 052-220 | Hatch Latching and Locks | Latch and lock mechanisms of hatches. |
| | | 052-230 | Hatch Seals | Sealing systems of hatches. |
| | | 052-240 | Ice Breakers and Environmental Provisions | Ice breakers and environmental hardware of exits and hatches. |
| | | 052-250 | Egress Path Structural Provisions | The structural provisions of egress paths on the side of doors and hatches. |
| | 052-300 | | Cargo Doors | The class of cargo doors: structure, support, latching with indication, actuation provisions and sealing. |
| | | 052-310 | Cargo Door Structure | The structural class of cargo doors. |
| | | 052-320 | Cargo Door Hinge and Support | Hinges, supports and hold-open provisions of cargo doors. |
| | | 052-330 | Cargo Latching Locking and Indication Provisions | Latch and lock trains of cargo doors, and the provisions for lock indication. |
| | | 052-340 | Cargo Door Actuation Provisions | Provisions for powered actuation of cargo doors, of the more-electric class of `052-910`. |
| | | 052-350 | Cargo Door Seals and Environmental | Sealing and drainage of cargo doors. |
| | 052-400 | | Service and Access Doors | Service, access and equipment-bay doors as classes, access for servicing the energy carrier included. |
| | | 052-410 | Service Door Classes | General classes of service doors and their hardware. |
| | | 052-420 | Access Panel Doors and Quick Release | Classes of access doors with quick-release fasteners. |
| | | 052-430 | Energy Service Access Doors | Access doors of the points where the energy carrier is received. |
| | | 052-440 | Avionics and Equipment Bay Doors | Classes of doors of avionics and equipment bays. |
| | 052-500 | | Integral Stairs and Boarding Provisions | Integral boarding stairs and the provisions for boarding without ground equipment. |
| | | 052-510 | Airstair Structure | The structural class of integral stairs. |
| | | 052-520 | Airstair Mechanism and Actuation | The mechanisms that deploy the stairs, and the provisions for their powered actuation. |
| | | 052-530 | Boarding Interface and Ground Autonomy Provisions | Boarding interfaces that support an autonomous turnaround. |
| | 052-600 | | Door Mechanisms Latching and Locking | Mechanism technology common to door classes: architectures of latches and locks, interlocks, actuation and rigging. |
| | | 052-610 | Latch and Lock Architectures | Classes of latching and locking architecture, and the order in which they fail. |
| | | 052-620 | Interlock and Safety Logic Provisions | Provisions of interlocks against residual pressure and against opening in flight. |
| | | 052-630 | Manual and Powered Actuation Classes | Classes of manual, assisted and powered actuation. |
| | | 052-640 | Mechanism Health and Rigging Provisions | Provisions for the rigging, wear and health of door mechanisms. |
| | 052-700 | | Door State Sensing Monitoring and Alerting Interfaces | Sensing of the state of doors, and the interfaces for monitoring and alerting. |
| | | 052-710 | Position and Lock Sensing Provisions | Provisions for sensing the position and lock state of doors, as classes. |
| | | 052-720 | Warning Interface Provisions | The door-side interfaces to central warning; the function belongs to `031-500`. |
| | | 052-730 | Cabin Pressure Interlock Interfaces | The interfaces to the pressurization interlocks of `021-320`. |
| | | 052-740 | Data and Maintenance Interfaces | Door data sent to onboard maintenance in `045`. |
| | 052-800 | | Door Seals Pressure Boundary and Environmental Interfaces | Sealing systems and environmental interfaces of doors: pressure seals, drainage, acoustic and thermal sealing, and heating interfaces. |
| | | 052-810 | Primary Pressure Seals | Pressure seal systems of doors and their landings. |
| | | 052-820 | Environmental Seals and Drainage | Weather sealing and drainage of doors. |
| | | 052-830 | Acoustic and Thermal Sealing | Acoustic and thermal sealing of doors, interfacing the insulation of `025-800`. |
| | | 052-840 | Door Heating Interfaces | The structural provisions of door heating; the function belongs to `030`. |
| | 052-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 052-910 | More Electric Door Actuation | Electric actuation of doors, replacing stored-gas and pneumatic assist. |
| | | 052-920 | Lightweight and Thermoplastic Door Structures | Door structures in thermoplastics and advanced composites. |
| | | 052-930 | Energy Carrier Bay Door Systems | The doors of the bays of the energy carrier: sealing compatible with venting, and their safety provisions. |
| | | 052-940 | Novel Egress Architectures for New Types | Door technology for the egress of unconventional configurations. |
| | | 052-950 | Smart Door Sensing and Health | Embedded sensing and health monitoring of doors. |
| | | 052-960 | Door Circularity and Disassembly | Design of doors for disassembly, and the identification of their materials. |
| | | 052-970 | Advanced and Sustainable Door Architectures | Advanced and sustainable door architectures as a whole: more-electric actuation, lightweight structures, doors of energy-carrier bays, novel egress, smart sensing and circularity. |
| | | 052-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.6.4 Chapter [`053`](050-059_Primary-Structures-and-Programme-Interfaces/053_Fuselage/README.md) — Fuselage

Table 50. Chapter 053 — Fuselage

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 053 | | | Fuselage | The structure of the fuselage: nose, centre, aft and tailcone sections, skins and doublers, frames, stringers and longerons, floors, pressure bulkheads and major fittings, and the structural integration of the energy carrier. |
| | 053-000 | | General | What applies to the fuselage as a whole: general information, protective films and tapes, access doors and panels, and drains. |
| | | 053-010 | Fuselage General | General information on the fuselage. |
| | | 053-020 | Fuselage Protective Films and Tapes | The protective films and tapes of the fuselage. |
| | | 053-030 | Fuselage External Access Doors and Panels General | What applies to the external access doors and panels of the fuselage as a whole. |
| | | 053-040 | Fuselage Drains | The drains of the fuselage. |
| | 053-100 | | Nose and Forward Fuselage Structure | The structure of the nose and the forward fuselage. |
| | | 053-110 | Forward Fuselage Zone General | What applies to the forward fuselage as a whole. |
| | | 053-120 | Nose Landing Gear Bay and Door Supports | The bay of the nose landing gear and the supports of its doors. |
| | | 053-130 | Forward Avionics Compartment Structure | The structure of the forward avionics compartment. |
| | | 053-140 | Radome and Diverters Attach Structure | The structure that attaches the radome and its lightning diverters. |
| | | 053-150 | Forward Fuselage Direct Vision Window | The direct vision window of the forward fuselage. |
| | | 053-160 | Forward Fuselage External Access Panels | The external access panels of the forward fuselage. |
| | 053-200 | | Center Fuselage Structure | The structure of the centre fuselage. |
| | | 053-210 | Center Fuselage Zone General | What applies to the centre fuselage as a whole. |
| | | 053-220 | Wing to Fuselage Fairing | The fairing between wing and fuselage. |
| | | 053-230 | Main Landing Gear Wheelwell and Sealing | The wheel well of the main landing gear and its sealing. |
| | | 053-240 | Antenna Provisions and Reinforcements | The structural provisions and reinforcements for antennas. |
| | | 053-250 | Middle Avionics Compartment Structure | The structure of the middle avionics compartment. |
| | | 053-260 | Center Fuselage External Access and Service Doors | The external access and service doors of the centre fuselage. |
| | 053-300 | | Aft Fuselage Structure | The structure of the aft fuselage. |
| | | 053-310 | Rear Fuselage Zone General | What applies to the rear fuselage as a whole. |
| | | 053-320 | Rear Fuselage Adjustable Rods | The adjustable rods of the rear fuselage. |
| | | 053-330 | Tail Bumper | The tail bumper. |
| | | 053-340 | Rear Fuselage External Access Panels | The external access panels of the rear fuselage. |
| | 053-400 | | Tailcone and Auxiliary Power Module Structure | The structure of the tailcone and of the installation of the auxiliary power module. |
| | | 053-410 | Tailcone Zone General | What applies to the tailcone as a whole. |
| | | 053-420 | Auxiliary Power Module Mounts and Support Struts | The mounts and support struts of the auxiliary power module. |
| | | 053-430 | Auxiliary Power Module Firewall and Thermal Provisions | The firewall and thermal provisions of the auxiliary power module. |
| | | 053-440 | Rudder Root Aft Fairing | The aft fairing at the root of the rudder. |
| | | 053-450 | Tailcone External Access Panels | The external access panels of the tailcone. |
| | 053-500 | | Fuselage Skin Panels and Doublers | The skin panels of the fuselage and their doublers. |
| | | 053-510 | Forward Fuselage Skin | The skin of the forward fuselage. |
| | | 053-520 | Center Fuselage I Skin | The skin of the first centre fuselage section. |
| | | 053-530 | Center Fuselage II Skin | The skin of the second centre fuselage section. |
| | | 053-540 | Center Fuselage III Skin | The skin of the third centre fuselage section. |
| | | 053-550 | Rear Fuselage Skin | The skin of the rear fuselage. |
| | | 053-560 | Tailcone Skin | The skin of the tailcone. |
| | 053-600 | | Frames Stringers and Longerons | The frames, stringers and longerons of the fuselage. |
| | | 053-610 | Forward Fuselage Frames Stringers and Structures | The frames, stringers and structures of the forward fuselage. |
| | | 053-620 | Center Fuselage I Frames Stringers and Structures | The frames, stringers and structures of the first centre fuselage section. |
| | | 053-630 | Center Fuselage II Frames Stringers and Structures | The frames, stringers and structures of the second centre fuselage section. |
| | | 053-640 | Center Fuselage III Frames Stringers and Structures | The frames, stringers and structures of the third centre fuselage section. |
| | | 053-650 | Rear Fuselage Frames Stringers and Structures | The frames, stringers and structures of the rear fuselage. |
| | | 053-660 | Tailcone Frames Stringers and Structures | The frames, stringers and structures of the tailcone. |
| | | 053-670 | Window Formers and Surrounding Structure | The window formers and the structure around windows. |
| | | 053-680 | Door Surrounding Structure | The structure around doors. |
| | 053-700 | | Floor and Pressure Deck Structure | The structure of floors and pressure decks. |
| | | 053-710 | Fuselage Floor Structure General | What applies to the floor structure of the fuselage as a whole. |
| | | 053-720 | Forward Fuselage Floor Structure | The floor structure of the forward fuselage. |
| | | 053-730 | Center Fuselage Floor Structure | The floor structure of the centre fuselage. |
| | | 053-740 | Rear Fuselage Floor Structure | The floor structure of the rear fuselage. |
| | | 053-750 | Floor Panels | The floor panels. |
| | | 053-760 | Seat Tracks | The seat tracks. |
| | 053-800 | | Pressure Bulkheads and Major Attach Fittings | The pressure bulkheads and the major attach fittings of the fuselage. |
| | | 053-810 | Forward Pressure Bulkhead | The forward pressure bulkhead. |
| | | 053-820 | Rear Pressure Bulkhead | The rear pressure bulkhead. |
| | | 053-830 | Forward Fuselage Landing Gear Fittings | The fittings of the landing gear in the forward fuselage. |
| | | 053-840 | Passenger and Service Door Frame Fittings and Plates | The frame fittings and plates of passenger and service doors. |
| | | 053-850 | Cargo and Baggage Door Frame Fittings and Plates | The frame fittings and plates of cargo and baggage doors. |
| | | 053-860 | Fuselage Plug Frame Fittings | The fittings of the plug frames of the fuselage. |
| | | 053-870 | Rear Fuselage to Stabilizer Attach Fittings | The fittings that attach the stabilizers to the rear fuselage. |
| | | 053-880 | Door Sills | The sills of the doors. |
| | 053-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 053-910 | Energy Carrier Bay Structure | The structure of the bay of the energy carrier. |
| | | 053-920 | Energy Carrier Crash Protection and Containment Interface | The structural interface for crash protection and containment of the energy carrier. |
| | | 053-930 | Energy Carrier Mount and Attach Fittings | The mounts and attach fittings of the storage of the energy carrier. |
| | | 053-940 | Electric Energy Maintenance Compartment Structure | The structure of the compartment for maintaining electric energy storage. |
| | | 053-950 | Vacated Auxiliary Energy Carrier Tank Compartment Footprint | The structural footprint of an auxiliary tank compartment that an energy carrier no longer uses. |
| | | 053-960 | Energy Carrier Structural Integration | Structural integration of the energy carrier as a whole: its bay, crash protection and containment, mounts and fittings, and the compartments for its maintenance. |
| | | 053-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.6.5 Chapter [`054`](050-059_Primary-Structures-and-Programme-Interfaces/054_Nacelles-Pylons-and-Propulsion-Integration-Structures/README.md) — Nacelles Pylons and Propulsion Integration Structures

Table 51. Chapter 054 — Nacelles Pylons and Propulsion Integration Structures

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 054 | | | Nacelles Pylons and Propulsion Integration Structures | The airframe-side structures that integrate propulsion: nacelles, pylons, mounts and supports, dorsal and embedded installations, inlet and exhaust interfaces, attachments and load transfer, protection structures, cowlings and fairings, and aero-structural integration. |
| | 054-000 | | General | What applies to the chapter as a whole: what integration structure is, the rule of ownership between `054`, `061` and `077`, the classes of installation, and the doctrine of access. |
| | | 054-010 | Installation Zoning and Configuration Classes | The classes of installation and configuration: underwing, aft-fuselage, dorsal and embedded. |
| | | 054-020 | Ownership and Interface Doctrine | The rule of ownership between `054`, `061` and `077`, and the doctrine of mounts, firewalls and other interfaces. |
| | | 054-030 | Access and Openability Doctrine | The structural doctrine of opening systems: doors, cowls and their access. |
| | 054-100 | | Nacelle Structures | Nacelle structure as airframe structure: barrels, frames, skins, acoustic structure, fittings and drain paths. |
| | | 054-110 | Nacelle Barrel and Frame Structure | The primary barrels, frames and longitudinal members of the nacelle. |
| | | 054-120 | Nacelle Skins and Acoustic Structure | The skin panels of the nacelle, acoustic-lining structure included. |
| | | 054-130 | Nacelle Fitting and Equipment Provisions | The structural provisions for equipment mounted on the nacelle. |
| | | 054-140 | Nacelle Drain and Vent Structural Paths | The structural paths of the drains and vents of the nacelle. |
| | 054-200 | | Pylons Mounts and Support Structures | Pylon boxes, mount structures and support members that transfer the loads of propulsion. |
| | | 054-210 | Pylon Primary Box Structure | The primary box of the pylon: spars, ribs, skins and closures. |
| | | 054-220 | Mount Structures and Fittings | The forward and aft mount structures, their links and fittings. |
| | | 054-230 | Support Struts and Auxiliary Members | Secondary support members and reaction struts. |
| | | 054-240 | Pylon to Airframe Interface Structure | The interface structure between pylon and airframe. |
| | | 054-250 | Pylon Systems Corridor Provisions | The structural corridors of the pylon for lines of the energy carrier, harnesses and other systems. |
| | 054-300 | | Dorsal and Embedded Propulsion Integration | Installations without a conventional discrete pylon: dorsal, embedded and multi-unit integration of propulsion. |
| | | 054-310 | Dorsal Support and Load Transfer Structure | The frames and members that support a dorsal installation and transfer its loads. |
| | | 054-320 | Dorsal Fairings and Blending Structure | The external fairing and blending structure of a dorsal installation. |
| | | 054-330 | Embedded Inlet Structural Surrounds | The structural surrounds of embedded and boundary-layer inlets. |
| | | 054-340 | Embedded Exhaust Structural Surrounds | The structural surrounds and shielding of embedded exhausts. |
| | | 054-350 | Inter Propulsor and Multi Unit Integration Structure | The structure shared between propulsors in a multi-unit installation. |
| | 054-400 | | Inlet and Exhaust Structural Interfaces | The structural interfaces of the inlets and exhausts of conventional installations. |
| | | 054-410 | Inlet Lip and Duct Structure | The structure of the inlet lip and duct. |
| | | 054-420 | Exhaust Surround and Shield Structure | The structure, shields and surrounds next to the exhaust. |
| | | 054-430 | Thrust Reverser Structural Interfaces | The structural interfaces with thrust reverser provisions. |
| | | 054-440 | Auxiliary Intake and Vent Structural Openings | The structural openings of secondary intakes and vents. |
| | 054-500 | | Attachments and Load Transfer Interfaces | The attachment architecture of the chapter: fuse and shear concepts, load limiting, and the load paths into the receiving structure. |
| | | 054-510 | Primary Load Path Architecture | The declared load paths from the propulsor to the receiving structure. |
| | | 054-520 | Fuse Shear and Load Limiting Structure | The structural elements that order failure and limit loads: fuses and shear elements. |
| | | 054-530 | Interface Control to Receiving Structure | The definition of the interfaces with the receiving structure of `053` and `057`. |
| | | 054-540 | Separation and Departure Considerations | Structural considerations for a controlled separation or departure of the propulsor. |
| | 054-600 | | Fire Thermal and Acoustic Protection Structures | The protection structures of the installation: firewalls and seals, thermal barriers, acoustic treatment, and drainage and leak management. |
| | | 054-610 | Firewall Panels and Seals Structure | Firewall panels, their penetrations and seals. |
| | | 054-620 | Thermal Barrier and Insulation Structure | Thermal barrier structures and their insulation. |
| | | 054-630 | Acoustic Treatment Structural Integration | The structural integration of acoustic treatment beyond the nacelle skins. |
| | | 054-640 | Drainage and Leak Management Structural Provisions | Structural provisions for drainage and the management of leaks. |
| | 054-700 | | Cowlings Fairings and Access Provisions | The external openable and fixed surfaces of the installation: cowl doors, latching structure, fixed fairings and access. |
| | | 054-710 | Cowl Doors and Latching Structure | Openable cowl structures, their hinges and latch lines. |
| | | 054-720 | Fixed Fairings and Panels | Fixed aerodynamic fairings and panels of the installation. |
| | | 054-730 | Access Doors and Quick Access Provisions | Access openings and their reinforcements. |
| | | 054-740 | Surface Protection and Erosion Films | Protection films against erosion on the surfaces of the installation. |
| | 054-800 | | Aerodynamic and Aeroelastic Integration | The aero-structural integration of the installation: interference shaping, aeroelastic characteristics and the dynamic environment. |
| | | 054-810 | Interference and Junction Shaping Structure | Junction fairing structure that controls aerodynamic interference. |
| | | 054-820 | Pylon Nacelle Aeroelastic Characteristics | The aeroelastic and whirl-mode characteristics of pylon and nacelle. |
| | | 054-830 | Vibration and Dynamic Environment Structure | The doctrine of structural response to vibration and the dynamic environment. |
| | 054-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 054-910 | Cryogenic and Gaseous Carrier Installation Structural Provisions | Structural provisions for installing propulsion that uses a cryogenic or gaseous carrier. |
| | | 054-920 | Electric and Hybrid Installation Structural Provisions | Structures for electric and hybrid installations, such as heavy electric machines. |
| | | 054-930 | Distributed and Multi Propulsor Installation Structures | Repeating installation structures for distributed and multi-propulsor configurations. |
| | | 054-940 | Cryogenic and Superconducting Line Corridors | Structural corridors and supports for cryogenic and superconducting lines. |
| | | 054-950 | Installation Circularity and Disassembly Provisions | Design of installations for disassembly, and the identification of their materials. |
| | | 054-960 | Sustainable Propulsion Installation Provisions | Sustainable propulsion installation provisions as a whole: the green-native installation structures of each carrier and architecture. |
| | | 054-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.6.6 Chapter [`055`](050-059_Primary-Structures-and-Programme-Interfaces/055_Stabilizers/README.md) — Stabilizers

Table 52. Chapter 055 — Stabilizers

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 055 | | | Stabilizers | The structures of the empennage as classes: horizontal stabilizer and elevators, vertical stabilizer and rudder, leading edges, tips and fairings, hinges and attachments, systems provisions, and aeroelastic characteristics. |
| | 055-000 | | General | What applies to the empennage as a whole: surface protection, access, mass balance and reference geometry. |
| | | 055-010 | Surface Protection and Films | Protection films against erosion on the surfaces of the empennage. |
| | | 055-020 | Access Provisions | The doctrine of access panels for each class of surface. |
| | | 055-030 | Mass Balance and Trim Provisions | The provisions of balance weights on control surfaces. |
| | | 055-040 | Empennage Zoning and Reference Geometry | The stations and reference geometry of the empennage; a zone states effectivity, not the home of a topic. |
| | 055-100 | | Horizontal Stabilizer Structure | The box structure of the horizontal stabilizer, the structural class of the trimmable stabilizer included. |
| | | 055-110 | Stabilizer Skins and Stiffened Panels | The upper and lower stiffened panels of the horizontal stabilizer. |
| | | 055-120 | Stabilizer Spars | The front and rear spars of the horizontal stabilizer and their terminations. |
| | | 055-130 | Stabilizer Ribs and Stringers | The ribs and stringers of the horizontal stabilizer. |
| | | 055-140 | Center Section Pivot and Screwjack Attach Structure | The pivot of a trimmable stabilizer and the structure that attaches its screwjack. |
| | | 055-150 | Sliding Fairings and Trim Kinematic Interfaces | Sliding fairings and the structural interfaces of the trim kinematics. |
| | | 055-160 | Integral Volume Provisions | Structural provisions for internal volumes of the stabilizer, where a configuration uses them. |
| | 055-200 | | Elevator Structures | The structural class of the elevator: structure, fittings, interfaces with the stabilizer and fairings. |
| | | 055-210 | Elevator Skin and Structure | The skins, spars and ribs of the elevator, as a class. |
| | | 055-220 | Elevator Hinge and Actuator Fittings | The fittings of the elevator hinge line and of its actuators. |
| | | 055-230 | Stabilizer to Elevator Interfaces and Seals | The gaps, seals and interfaces between stabilizer and elevator. |
| | | 055-240 | Elevator Fairings and Tips | The root and tip fairings of the elevator. |
| | | 055-250 | Elevator Balance Provisions | The balance provisions of the elevator, after the doctrine of `055-030`. |
| | 055-300 | | Vertical Stabilizer Structure | The box of the vertical stabilizer, its root attachment, dorsal fin and seals. |
| | | 055-310 | Fin Skins and Panels | The skin panels of the fin and their stiffening. |
| | | 055-320 | Fin Spars Ribs and Stringers | The spars, ribs and stringers of the fin. |
| | | 055-330 | Fin Root Attachment and Fittings | The root attach fittings of the fin and their backup structure. |
| | | 055-340 | Dorsal Fin and Fillet Structures | The structural classes of the dorsal fin and fillets. |
| | | 055-350 | Root and Aerodynamic Seals | The root seals and the aerodynamic sealing of the fin junction. |
| | 055-400 | | Rudder Structures | The structural class of the rudder, multi-panel arrangements included; its actuation and control belong to `027`. |
| | | 055-410 | Rudder Skin and Structure | The skins, spars and ribs of the rudder, as a class. |
| | | 055-420 | Rudder Hinge and Actuator Fittings | The fittings of the rudder hinge line and of its actuators. |
| | | 055-430 | Multi Panel Rudder Provisions | The structural provisions of segmented and multi-panel rudders. |
| | | 055-440 | Rudder Fairings and Tips | The fairings and tips of the rudder. |
| | | 055-450 | Rudder Balance Provisions | The balance provisions of the rudder, after the doctrine of `055-030`. |
| | 055-500 | | Leading Edges Tips and Fairings | The fixed leading edges of the empennage, intake provisions in the fin leading edge, tips and fairings, and the integration of ice protection. |
| | | 055-510 | Fixed Leading Edge Structures | The structural classes of the fixed leading edges of stabilizer and fin. |
| | | 055-520 | LE Intake and Scoop Structural Surrounds | The structural surrounds of intakes and scoops in leading edges. |
| | | 055-530 | Tip Structures and Fairings | The tip structures and fairings of the empennage surfaces. |
| | | 055-540 | Ice Protection Integration Provisions | The structural integration of the ice protection of the empennage. |
| | 055-600 | | Hinges Fittings and Attachments | The attachment architecture of the empennage: hinge lines, actuator and reaction fittings, the trim pivot, attachment to the receiving structure, and joints. |
| | | 055-610 | Hinge Line Architectures | The classes of hinge line and the order in which the surface supports fail. |
| | | 055-620 | Actuator and Reaction Fittings | The fittings that introduce actuator loads and react them. |
| | | 055-630 | Trim Pivot and Attach Structure | The pivot and screwjack attach structure of trimmable surfaces. |
| | | 055-640 | Attachment to Receiving Structure | The interface of the empennage with the fittings of `053-800`. |
| | | 055-650 | Joints Splices and Fastening | The joints, splices and fastening of the empennage, after the practices of `051-510`. |
| | 055-700 | | Empennage Systems Installation Provisions | The structure-side provisions for systems installed on the empennage. |
| | | 055-710 | Harness Routing and Bonding Provisions | Provisions for routing and bonding harnesses on the empennage. |
| | | 055-720 | Static Discharger Provisions | Provisions for mounting static dischargers; the function belongs to `023-600`. |
| | | 055-730 | Lights and Antenna Provisions | Provisions for the lights and antennas of the empennage. |
| | | 055-740 | Sensor Installation Provisions | Provisions for sensors installed on the empennage. |
| | 055-800 | | Aeroelastic Balance and Dynamic Characteristics | The aeroelastic, balance and dynamic characteristics of the empennage structure. |
| | | 055-810 | Flutter and Aeroelastic Doctrine | The declared aeroelastic and flutter characteristics of the empennage. |
| | | 055-820 | Surface Balance Doctrine | The philosophy of balance for each class of surface; its execution belongs to `051-600`. |
| | | 055-830 | Dynamic Environment and Buffet | The doctrine of structural response to buffet and dynamic loads. |
| | 055-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 055-910 | All Movable and Reduced Tail Structures | Structural classes of all-movable surfaces and reduced tails. |
| | | 055-920 | Morphing and Adaptive Empennage Structures | Empennage structures that adapt their shape. |
| | | 055-930 | Thermoplastic and Welded Empennage Structures | Torsion boxes of welded thermoplastic and other thermoplastic empennage structures. |
| | | 055-940 | Aft Propulsion Interaction Provisions | Empennage-side provisions where aft or distributed propulsion interacts with the tail. |
| | | 055-950 | Load Alleviation Structural Provisions | Structural provisions for active load alleviation. |
| | | 055-960 | Empennage Circularity and Disassembly | Design of the empennage for disassembly, and the identification of its materials. |
| | | 055-970 | Advanced and Sustainable Empennage Architectures | Advanced and sustainable empennage architectures as a whole: all-movable and reduced tails, morphing, thermoplastics, interaction with propulsion, load alleviation and circularity. |
| | | 055-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.6.7 Chapter [`056`](050-059_Primary-Structures-and-Programme-Interfaces/056_Windows/README.md) — Windows

Table 53. Chapter 056 — Windows

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 056 | | | Windows | Transparencies as classes: flight compartment windows, cabin windows, door and hatch windows, sensor apertures, retention and sealing, materials and optics, environmental protection, and inspection and health. |
| | 056-000 | | General | What applies to the chapter as a whole: classes of transparency, their optical and structural roles, and the boundary between assembly and the function it serves. |
| | | 056-010 | Transparency Classes and Doctrine | The taxonomy of transparency classes and their pressure-bearing roles. |
| | | 056-020 | Optical Requirements Doctrine | Classes of optical quality, distortion and visibility. |
| | | 056-030 | Bird Strike and Impact Doctrine | The doctrine of resistance to bird strike and impact, as a class property. |
| | | 056-040 | Window Zoning and Reference Conventions | The conventions by which transparencies are referenced; a zone states effectivity, not the home of a topic. |
| | 056-100 | | Flight Compartment Windows | Windshields and cockpit windows as classes: fixed panels, openable direct-vision windows, retention and heating provisions. |
| | | 056-110 | Windshield Panel Assemblies | Windshield panes: their build-ups, interlayers and assemblies. |
| | | 056-120 | Direct Vision and Openable Window Assemblies | The classes of openable cockpit window, direct vision included. |
| | | 056-130 | Cockpit Side and Fixed Window Assemblies | The fixed side-window assemblies of the flight compartment. |
| | | 056-140 | Flight Compartment Retention and Fail Safe Provisions | The retention systems of flight compartment windows and their fail-safe provisions. |
| | | 056-150 | Heated Element and Sensor Integration Provisions | The assembly-side provisions for heating elements and sensors. |
| | 056-200 | | Passenger Cabin Windows | The class of cabin window assembly: outer and inner panes, seals, retainers and interfaces with the reveal. |
| | | 056-210 | Cabin Window Pane Assemblies | The outer structural pane, the inner pane and the vented assembly of cabin windows. |
| | | 056-220 | Cabin Window Retainers and Clips | The classes of retention hardware of cabin windows. |
| | | 056-230 | Cabin Window Seals | The sealing systems of cabin windows. |
| | | 056-240 | Reveal and Furnishing Interface Provisions | The assembly-side interfaces with the reveal and the furnishings of the cabin. |
| | | 056-250 | Enlarged and Special Format Cabin Windows | Cabin transparencies of large or special format. |
| | 056-300 | | Door and Hatch Windows | The classes of window carried by door and hatch leaves: viewing ports, door windows and escape-hatch windows. |
| | | 056-310 | Passenger Door Window Assemblies | The class of passenger door window: panes, integral frame and retention. |
| | | 056-320 | Escape Hatch Window Assemblies | The class of window carried by escape hatches of `052-200`. |
| | | 056-330 | Service and Cargo Door Viewing Ports | The classes of viewing port of service and cargo doors. |
| | | 056-340 | Door Window Retention and Sealing | Retention and sealing of door windows toward the carrying leaf. |
| | 056-400 | | Sensor and Special Apertures | Transparent apertures that serve sensors and special functions. |
| | | 056-410 | Vision System Window Assemblies | The aperture windows of enhanced-vision sensors. |
| | | 056-420 | Camera and Monitoring Apertures | The classes of camera aperture, external cameras included. |
| | | 056-430 | Instrument and Special Ports | The classes of special transparent port. |
| | | 056-440 | Aperture Environmental Protection | Protection of apertures against contamination, with their heating. |
| | 056-500 | | Retention Seals and Pressure Boundary | Retention and sealing technology across classes: the transparency as part of the pressure boundary. |
| | | 056-510 | Retention System Architectures | Bolted, clamped and bonded classes of retention. |
| | | 056-520 | Pressure Boundary Sealing | The primary sealing of transparencies as part of the pressure boundary. |
| | | 056-530 | Interspace Venting and Misting Management | Vented interspaces, desiccation and the management of misting. |
| | | 056-540 | Drainage and Environmental Sealing | Drainage paths and environmental sealing of transparencies. |
| | 056-600 | | Transparency Materials and Optical Properties | The classes of transparency material and their optical and structural properties. |
| | | 056-610 | Glass and Glass Laminate Classes | Glass and laminated glass. |
| | | 056-620 | Acrylic and Polycarbonate Classes | Stretched acrylic and polycarbonate. |
| | | 056-630 | Interlayers and Bonding Systems | Interlayers and bonding systems of transparencies. |
| | | 056-640 | Coatings Conductive and Hydrophobic | Coatings of transparencies: conductive heating films and hydrophobic coatings. |
| | | 056-650 | Optical Quality and Aging Characteristics | Optical classes, crazing and the ageing of transparencies. |
| | 056-700 | | Environmental Protection and Heating Interfaces | The assembly-side interfaces of environmental functions: anti-icing and demisting, rain removal, solar and UV management, and protection against erosion. |
| | | 056-710 | Heating and Demist Interface Provisions | The assembly interfaces of windshield heating and demisting. |
| | | 056-720 | Rain Removal Interface Provisions | The interfaces of wipers and other rain-removal systems. |
| | | 056-730 | Solar and UV Management | Management of the solar load and of ultraviolet light through transparencies. |
| | | 056-740 | Erosion and External Protection | External protection of transparencies against erosion. |
| | 056-800 | | Monitoring Inspection and Health | Inspection and health of transparencies: damage classes, heater monitoring and health records. |
| | | 056-810 | Transparency Damage Classes and Inspection | Classes of damage to transparencies, such as crazing, delamination and arcing, and their inspection. |
| | | 056-820 | Heater Element Monitoring Interfaces | The monitoring interfaces of heating films and elements. |
| | | 056-830 | Health Data and Records | Health records of transparencies sent to onboard maintenance. |
| | 056-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 056-910 | Electrochromic and Dimmable Window Systems | Classes of dimmable transparency, electrochromic included. |
| | | 056-920 | Windowless and Virtual Window Provisions | Structural blanking, camera apertures and displays for windowless cabins and virtual windows. |
| | | 056-930 | Advanced Lightweight Transparencies | Lightweight and hybrid classes of transparency. |
| | | 056-940 | Thermal Performance Glazing | Classes of glazing that reduce the thermal load of the cabin. |
| | | 056-950 | Smart Sensing Transparencies | Transparencies with embedded sensing. |
| | | 056-960 | Transparency Circularity and Disassembly | Identification of the materials of transparencies and their end of life. |
| | | 056-970 | Advanced and Sustainable Window Architectures | Advanced and sustainable window architectures as a whole: electrochromic dimming, windowless provisions, lightweight and thermal glazing, smart sensing and circularity. |
| | | 056-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.6.8 Chapter [`057`](050-059_Primary-Structures-and-Programme-Interfaces/057_Wings/README.md) — Wings

Table 54. Chapter 057 — Wings

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 057 | | | Wings | The primary and secondary structure of the wing: root and centre integration, main box, outer wing and transitions, tips and tip devices, leading and trailing edges and their devices, attachments, and the provisions for systems. |
| | 057-000 | | General | What applies to the wing as a whole: surface protection, access, mass balance and reference geometry. |
| | | 057-010 | Wing Surface Protection and Films | Protection films against erosion on the surfaces of the wing. |
| | | 057-020 | Wing Access Provisions | The doctrine of access panels and openings across the wing. |
| | | 057-030 | Mass Balance and Trim Provisions | The provisions of balance weights for the surfaces that need them. |
| | | 057-040 | Wing Zoning Stations and Reference Geometry | The stations and reference geometry of the wing; a zone states effectivity, not the home of a topic. |
| | 057-100 | | Wing Root and Center Integration | The structure of the wing root and its integration with the centre body: skins, internal structure, spar terminations, ribs and attachment. |
| | | 057-110 | Root Skins and Panels | The skin panels of the root and their reinforcement. |
| | | 057-120 | Root Internal Structure | The internal structure of the root that carries the span loads to the centre body. |
| | | 057-130 | Root Spar Terminations | The run-outs and termination fittings of the spars at the root. |
| | | 057-140 | Root Ribs and Sealing Dams | The ribs of the root, sealing dams included. |
| | | 057-150 | Wing to Body Attachment and Fairing Interfaces | The wing-side attach fittings to the body and the interfaces with the fairing. |
| | 057-200 | | Wing Main Box | The primary torsion and bending box: stiffened skins, spars, ribs and stringers, with access and the provisions of internal volumes. |
| | | 057-210 | Main Box Skins and Stiffened Panels | The upper and lower stiffened skin panels of the main box. |
| | | 057-220 | Main Box Spars | The front and rear spars: shear webs, caps and local reinforcements. |
| | | 057-230 | Main Box Ribs | The classes of rib, for load, sealing and systems support, and the doctrine of their pitch. |
| | | 057-240 | Stringers and Stiffeners | The stringer systems and the joining of skin and stringers. |
| | | 057-250 | Integral Volume Provisions | The structural provisions of internal volumes, dry or used by the energy carrier. |
| | | 057-260 | Main Box Access Panels | The access openings of the main box, their reinforcement and sealing. |
| | 057-300 | | Outer Wing and Transitions | The outboard wing and its transitions, the support fittings of the landing gear included. |
| | | 057-310 | Outer Wing Skins | The outboard skin panels and their taper transitions. |
| | | 057-320 | Outer Wing Spars and Ribs | The outboard continuation of spars and ribs, through kinks and transitions. |
| | | 057-330 | Landing Gear Support Fittings | The attachment fittings of wing-mounted landing gear and their structure. |
| | | 057-340 | Span Transition and Kink Structure | The structure of transitions in geometry along the span, kinks included. |
| | 057-400 | | Wing Tips and Tip Devices | The tip structure and tip devices, winglets included, and their integration. |
| | | 057-410 | Wing Tip Structure | The closure structure, skins and internal members of the tip. |
| | | 057-420 | Winglet and Tip Device Structure | The skins, spars and ribs of winglets and other tip devices, as a class. |
| | | 057-430 | Tip Device Leading Edges and Protection | The leading edges of tip devices and their protection. |
| | | 057-440 | Tip Lighting and Antenna Fairings | The structural fairings for lights and antennas at the tip. |
| | | 057-450 | Folding and Adaptive Tip Provisions | The structural provisions of folding and adaptive tips. |
| | 057-500 | | Leading Edge and LE Device Structures | The fixed leading edge and the structures of leading-edge devices, slats included. |
| | | 057-510 | Fixed Leading Edge Structure | The skins, stringers, ribs and access of the fixed leading edge. |
| | | 057-520 | Slat Structures | The surface structure of slats: skins, girders, spars and ribs. |
| | | 057-530 | LE Device Tracks Racks and Bearings | The tracks, racks, rollers and bearings of leading-edge devices. |
| | | 057-540 | LE Seals and Interfaces | The seals and interfaces of the leading edge. |
| | | 057-550 | LE Systems Integration Provisions | The structural provisions of the leading edge for systems, such as ice protection. |
| | 057-600 | | Trailing Edge and TE Device Structures | The fixed trailing edge and the structures of trailing-edge devices: flaps, ailerons, spoilers and fairings. |
| | | 057-610 | Fixed Trailing Edge Structure and Seals | The fixed trailing-edge structure and its seals. |
| | | 057-620 | Flap Structures | The surfaces of flaps, aft elements of multi-element flaps included. |
| | | 057-630 | Flap Tracks Carriages and Mechanism Structure | The track supports, carriages and mechanism structure of flaps. |
| | | 057-640 | Aileron and Spoiler Surface Structures | The surface structures of ailerons and spoilers. |
| | | 057-650 | TE Fairings and Track Fairings | The fairings of tracks and mechanisms on the trailing edge. |
| | 057-700 | | Attachments Joints and Fittings | The attachment structure across the wing: major fittings, pylon and propulsor attachment, control-surface fittings, struts and braces, and joints. |
| | | 057-710 | Major Attach Fittings | The primary attach fittings and their backup structure. |
| | | 057-720 | Pylon and Propulsor Attach Provisions | The wing-side attach provisions of pylons and propulsors. |
| | | 057-730 | Control Surface Hinge and Actuator Fittings | The hinge lines and actuator fittings of control surfaces. |
| | | 057-740 | Strut and Brace Attachment Provisions | The attachment provisions of struts and braces. |
| | | 057-750 | Joints Splices and Fastening Architecture | The architecture of spanwise and chordwise joints, splices and fastening. |
| | 057-800 | | Wing Systems Installation Provisions | The structure side of systems installation: routing and bonding, the boundary of carrier volumes, ice protection, sensors and lights, and ground points. |
| | | 057-810 | Harness Routing and Bonding Provisions | The structural paths for routing harnesses and the provisions for bonding. |
| | | 057-820 | Energy Carrier Volume Boundary Provisions | The structural boundary of the volumes that hold the energy carrier. |
| | | 057-830 | Ice Protection Integration Provisions | The structural integration of ice protection in the wing. |
| | | 057-840 | Sensor and Light Installation Provisions | The structural provisions for sensors and lights. |
| | | 057-850 | Ground Point Jacking and Safety Provisions | The jack points, safety points and ground provisions of the wing. |
| | 057-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 057-910 | High Aspect Ratio and Braced Wing Structures | The structural technology of high-aspect-ratio and braced wings. |
| | | 057-920 | Laminar Flow Surface Structures | Structures driven by the surface quality that laminar flow needs, such as joints and fasteners. |
| | | 057-930 | Morphing and Adaptive Structures | Structural concepts of wings that adapt their shape. |
| | | 057-940 | Thermoplastic and Welded Wing Structures | Welded thermoplastic primary structure and other thermoplastic wing structures. |
| | | 057-950 | Distributed Propulsion Structural Integration | Structural integration of distributed propulsion along the span. |
| | | 057-960 | Structural Health Monitoring Integration | Integration of embedded and applied structural health monitoring. |
| | | 057-970 | Circularity Disassembly and Recycling Provisions | Design of the wing for disassembly and recycling. |
| | | 057-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |
| | | 057-990 | Novel Wing Architectures and Sustainable Technologies | Novel wing architectures and sustainable technologies as a whole. |

#### 3.6.9 Chapter [`058`](050-059_Primary-Structures-and-Programme-Interfaces/058_Advanced-and-Green-Structural-Systems/README.md) — Advanced and Green Structural Systems

Table 55. Chapter 058 — Advanced and Green Structural Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 058 | | | Advanced and Green Structural Systems | Structural technologies and doctrines that span components of the airframe: multifunctional structures, structural energy storage, integrated apertures, structural health, thermal and environmental structures, bio-based and recycled materials, circular airframe architecture, and pathfinding for certification. |
| | 058-000 | | General and Chapter Doctrine | What applies to the chapter as a whole: the rule that justifies the chapter, and the router to the advanced blocks of each component chapter. |
| | | 058-010 | Reason to Exist and Ownership Rule | The rule that a technology lives here only when it spans components, and who owns what. |
| | | 058-020 | Router to Component Advanced Blocks | The index that maps advanced technologies on the component side to the blocks of their chapters. |
| | | 058-030 | Evidence Status and Graduation Discipline | The declared evidence status of each concept, and the discipline of its graduation. |
| | | 058-040 | Terminology of Multifunctional Structures | The controlled vocabulary of structures that also perform a function. |
| | 058-100 | | Multifunctional Structures Discipline | The discipline of structures that carry load and perform a second function: classification, interaction principles, accounting and verification. |
| | | 058-110 | Multifunction Classification and Doctrine | The classes of integration of structure and function, and their doctrine. |
| | | 058-120 | Load and Function Interaction Principles | How the structural and functional failure modes of one article interact. |
| | | 058-130 | Mass and Energy Accounting of Multifunction | The airframe-level doctrine of accounting for the mass and energy of multifunctional structures. |
| | | 058-140 | Verification Doctrine for Dual Role Structures | The principles of verification where one article holds two roles. |
| | 058-200 | | Structural Energy Storage | Load-bearing energy storage as an architecture of the airframe: structural batteries and supercapacitors. |
| | | 058-210 | Structural Battery Application Architecture | Where and how load-bearing storage applies on the airframe. |
| | | 058-220 | Load and Electrical Function Interaction | The doctrine of interaction between structural damage and electrical function. |
| | | 058-230 | Structural Storage Interfaces | The interfaces of structural storage with propulsion in `074` and with aircraft electrical power in `024`. |
| | | 058-240 | Structural Storage Evidence Doctrine | The classes of evidence of storage structures with two roles. |
| | 058-300 | | Integrated Antenna and Sensor Structures | Conformal and load-bearing antenna and sensor structures across the airframe. |
| | | 058-310 | Conformal Load Bearing Antenna Structures | Classes of structurally integrated antenna. |
| | | 058-320 | Embedded Sensor Network Structures | Structures that embed distributed sensing. |
| | | 058-330 | Electromagnetic and Structural Co Design | The doctrine of designing electromagnetic and structural function together. |
| | | 058-340 | Integrated Aperture Evidence Doctrine | The doctrine of evidence for load-bearing radiating structures. |
| | 058-400 | | Airframe Structural Health Architecture | Structural health monitoring as an architecture of the airframe: network topology, data and decision, credit in certification, and qualification. |
| | | 058-410 | SHM Network Architecture | The topology and coverage of the sensing network of the airframe. |
| | | 058-420 | SHM Data and Decision Doctrine | The path from sensing to a maintenance decision: classes of data and of decision. |
| | | 058-430 | SHM Certification Credit Doctrine | When and how monitoring earns credit against inspection intervals. |
| | | 058-440 | SHM Evidence and Qualification | The doctrine of qualifying structural health monitoring as a system. |
| | 058-500 | | Thermal and Environmental Multifunction Structures | Structures that carry thermal or environmental functions across components. |
| | | 058-510 | Heat Path Bearing Structures | Structural classes that deliberately carry heat. |
| | | 058-520 | Integrated Insulation Structures | Insulation integrated into structure, beyond the compartments. |
| | | 058-530 | Environmental Barrier Structures | Structural classes of environmental barrier across components. |
| | | 058-540 | Thermal Structural Interaction Doctrine | The doctrine of interaction between thermal duty and structural duty. |
| | 058-600 | | Bio Based and Recycled Structural Applications | The airframe-level application of bio-based and recycled structural materials. |
| | | 058-610 | Bio Based Material Application Classes | The structural roles admissible for bio-based materials. |
| | | 058-620 | Recycled Fiber and Reclaimed Material Applications | Classes of application of recycled fibre and reclaimed materials. |
| | | 058-630 | Qualification Doctrine for Variable Feedstock | The doctrine of evidence where the feedstock varies. |
| | | 058-640 | Application Traceability and Passport Content | The structural content of material passports, and the traceability of applications. |
| | 058-700 | | Circular Airframe Architecture | Circularity at the level of the airframe: architecture for disassembly, flows of materials at end of life, and their evidence. |
| | | 058-710 | Airframe Disassembly Architecture | The joint and module architecture of the aircraft for disassembly. |
| | | 058-720 | Material Identification and Flow Architecture | Identification of materials and the architecture of their recovery flows across the airframe. |
| | | 058-730 | Reuse Remanufacture and Recycle Doctrine | The hierarchy of reuse, remanufacture and recycling of structure at end of life. |
| | | 058-740 | Circularity Evidence and Passport Integration | The evidence of circularity and its integration into the product passport. |
| | 058-800 | | Certification Pathfinding for Novel Structural Technologies | Doctrine for finding a path to certification for novel structural technologies; it is not a certification basis. |
| | | 058-810 | Pathfinding Doctrine and Scope | What pathfinding is and is not, and its relationship with the authorities. |
| | | 058-820 | Bonded and Jointless Primary Structure Paths | Compliance paths for bonded and jointless primary structure. |
| | | 058-830 | Dual Role Structure Compliance Paths | Compliance paths for an article certified under two functions. |
| | | 058-840 | Monitored Structure Credit Paths | Compliance paths for structures that take credit from monitoring. |
| | | 058-850 | Novel Process Structure Paths | Compliance paths for structures made by novel processes. |
| | 058-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 058-910 | Intake and Screening of Structural Concepts | How structural concepts enter the watch, and their screening. |
| | | 058-920 | Registered Structural Concepts | The living register of watched structural concepts, with their declared status. |
| | | 058-930 | Graduation to Component Blocks | The criteria and process that move an established concept to its component block. |
| | | 058-940 | Cross Band Structural Watch | The watch on the materials band and on external structural research. |
| | | 058-950 | Structural Technology Watch and Graduation | The watch of structural technology and its graduation as a whole: intake, tracking of evidence status and graduation. |
| | | 058-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

#### 3.6.10 Chapter [`059`](050-059_Primary-Structures-and-Programme-Interfaces/059_Programme-Structural-Interfaces/README.md) — Programme Structural Interfaces

Table 56. Chapter 059 — Programme Structural Interfaces

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 059 | | | Programme Structural Interfaces | The doctrine of the interface between the structures range and the downstream layers of a programme: the layer model, the mapping model, the grammar of declarations, interface schemas, conventions, crosswalks, evidence, change propagation, governance and automation. |
| | 059-000 | | General and Layer Doctrine | What applies to the chapter as a whole: the layer model, in which the taxonomy documents technology and the downstream layers declare their instances. |
| | | 059-010 | Layer Model and Ownership | The three layers, their owners and their artefacts. |
| | | 059-020 | What May and May Not Live in the Taxonomy | The rule of agnosticism made operational: what may and may not live in the taxonomy. |
| | | 059-030 | Terminology of Interfaces and Mapping | The controlled vocabulary of interfaces and mapping, applicability and effectivity included. |
| | 059-100 | | Downstream Mapping Model | The chain from the taxonomy to delivered documentation: impact study, product breakdown, data module mapping and thread indexes. |
| | | 059-110 | Impact Study Interface | What an impact study takes from the taxonomy, and what it returns. |
| | | 059-120 | Product Breakdown Interface | How product breakdown structures reference the addresses of the taxonomy. |
| | | 059-130 | Data Module Mapping Interface | How the subjects of the taxonomy map to requirements of data modules. |
| | | 059-140 | Thread Index Consumption | How cross-cutting thread indexes serve as starting points downstream. |
| | 059-200 | | Effectivity and Declaration Grammar | The grammar by which downstream layers declare applicability and effectivity on structure. |
| | | 059-210 | Declaration Points and Granularity | The levels of the taxonomy at which downstream declarations attach, and their granularity. |
| | | 059-220 | Effectivity Model References | References to the applicability model of the publication standard. |
| | | 059-230 | Instance Sizing and Delta Declarations | How counts of instances and deltas are declared downstream. |
| | | 059-240 | Validation Rules for Declarations | The consistency rules that a downstream declaration must satisfy. |
| | 059-300 | | Downstream Interface Definition Schemas | The classes of schema by which downstream layers define structural interface items. |
| | | 059-310 | Interface Record Schema Class | The controlled record structure of a downstream structural interface item. |
| | | 059-320 | Address Reference Rules | How records reference the addresses of the taxonomy: exact codes only. |
| | | 059-330 | Evidence and Traceability Fields | The fields of traceability and evidence that a record must carry. |
| | | 059-340 | Schema Versioning and Compatibility | The doctrine of versioning and compatibility of schema classes. |
| | 059-400 | | Assembly and Station Convention Classes | The classes of convention for assembly stations, identification of positions, and the mapping of part numbers. |
| | | 059-410 | Station and Position Convention Classes | Controlled classes of station and position convention. |
| | | 059-420 | Part Number Mapping Structure Classes | Classes of structure for mapping breakdown items to part numbers. |
| | | 059-430 | Assembly Interface Declaration Classes | Classes for declaring structural interfaces at assembly level. |
| | 059-500 | | Crosswalks and Legacy Mapping Doctrine | The doctrine of crosswalks between the chapters of the taxonomy, external standards and legacy systems. |
| | | 059-510 | Crosswalk Artifact Classes | Controlled classes of crosswalk artefact and their requirements. |
| | | 059-520 | Legacy Chapter Mapping Rules | Rules for mapping to legacy chapter systems while keeping the taxonomy agnostic. |
| | | 059-530 | Crosswalk Maintenance and Supersession | How crosswalks follow changes of the taxonomy and of external editions, and their supersession. |
| | 059-600 | | Structural Evidence Interface | How the evidence subjects of the taxonomy connect to downstream certification data and to the product passport. |
| | | 059-610 | Evidence Subject Interface Doctrine | How downstream layers take in the evidence subjects of chapters. |
| | | 059-620 | Passport Channel Interface | The path of structural content to the digital product passport. |
| | | 059-630 | Evidence Traceability Rules | The rules that link downstream evidence items to the taxonomy. |
| | 059-700 | | Change Propagation and Impact Doctrine | How changes of the taxonomy propagate downstream: notification, impact assessment and new declarations. |
| | | 059-710 | Change Classes and Notification | The classes of change of the taxonomy, and their downstream notification. |
| | | 059-720 | Downstream Impact Assessment Doctrine | How downstream layers assess and record the impact of a change. |
| | | 059-730 | Supersession and Re Declaration Rules | The rules for superseding mappings and declaring them again. |
| | 059-800 | | Interface Governance and Ratification | The governance of the interface: who ratifies schemas, crosswalks and mapping rules, and how disputes are settled. |
| | | 059-810 | Authority Layers and Roles | Which authority ratifies which class of interface artefact. |
| | | 059-820 | Ratification Recording | How ratifications of the interface are recorded and referenced. |
| | | 059-830 | Dispute and Boundary Resolution Process | How disputes over mapping between layers are settled. |
| | 059-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 059-910 | Machine Readable Artifact Classes | Classes of interface artefact that conform to a schema and can be parsed by machine. |
| | | 059-920 | Draft Requirements Generation | Generation of draft documentation requirements from the taxonomy. |
| | | 059-930 | Validation Tooling Classes | Classes of tool that validate downstream declarations against the taxonomy. |
| | | 059-940 | Automation Evidence and Determinism | The doctrine of determinism and evidence of interface automation. |
| | | 059-950 | Machine Readable Interfaces and Automation | Machine-readable interfaces and automation as a whole: artefacts, generated drafts, validation tools and their evidence. |
| | | 059-980 | Delta | Topics of the chapter that ATA does not cover, tagged [G]. |

### 3.7 Master range [`060–069`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/README.md) — Sustainable Energy Carrier Combustion Propulsion

#### 3.7.1 Chapter [`060`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/060_General-and-Range-Doctrine/README.md) — General and Range Doctrine

Table 57. Chapter 060 — General and Range Doctrine

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 060 | | | General and Range Doctrine | What applies to master range 060–069 as a whole: its scope and doctrine, the sustainable energy carriers, commonality, the framework of safety and certification, environmental performance, interfaces with aircraft systems, standard practices, testing and evidence, and the glossary. |
| | 060-000 | | General Information | What applies to the chapter as a whole. |
| | 060-100 | | Range Scope and Doctrine | The scope and doctrine of the master range of combustion propulsion with sustainable carriers. |
| | 060-200 | | Sustainable Energy Carriers Overview | An overview of the sustainable energy carriers that the range admits for combustion. |
| | 060-300 | | Commonality and Product Line Principles | The principles of commonality across a product line of combustion propulsion. |
| | 060-400 | | Safety and Certification Framework | The framework of safety and certification of combustion propulsion with sustainable carriers. |
| | 060-500 | | Environmental Performance and Non CO2 Doctrine | The environmental performance of combustion propulsion, and the doctrine of its non-CO2 effects. |
| | 060-600 | | Interfaces to Aircraft Systems | The interfaces of combustion propulsion with the systems of the aircraft. |
| | 060-700 | | Standard Practices Powerplant | Standard practices of the powerplant. |
| | 060-800 | | Testing and Evidence Framework | The framework of testing and evidence of combustion propulsion. |
| | 060-900 | | Glossary and Controlled Vocabulary | The closure group of the chapter: the glossary and controlled vocabulary of the range, with its glossary and register, as `000-050` defines the closure group. |
| | | 060-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.7.2 Chapter [`061`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/061_Powerplant-Installation-and-Nacelle-Integration/README.md) — Powerplant Installation and Nacelle Integration

Table 58. Chapter 061 — Powerplant Installation and Nacelle Integration

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 061 | | | Powerplant Installation and Nacelle Integration | Installation of the powerplant and its integration with the nacelle: mounting and structural interfaces, cowling, firewalls and segregation, drains and vents, build-up and interchangeability, vibration isolation, access, installation aerodynamics, and ground handling and transport. |
| | 061-000 | | General Information | What applies to the chapter as a whole. |
| | 061-100 | | Engine Mounting and Structural Interfaces | Mounting of the engine and its structural interfaces with the airframe. |
| | 061-200 | | Nacelle and Cowling Integration | Integration of the nacelle and the cowling with the engine. |
| | 061-300 | | Firewalls and Zone Segregation | Firewalls and the segregation of the fire zones of the powerplant. |
| | 061-400 | | Drains Vents and Leak Management | Drains, vents and the management of leaks of the powerplant. |
| | 061-500 | | Powerplant Build Up and Interchangeability | Build-up of the powerplant and the interchangeability of its units. |
| | 061-600 | | Vibration Isolation and Dynamic Interfaces | Isolation of vibration and the dynamic interfaces of the powerplant. |
| | 061-700 | | Access and Maintainability Provisions | Provisions for access to the powerplant and for its maintainability. |
| | 061-800 | | Installation Aerodynamics and Integration Effects | The aerodynamics of the installation and the effects of integration. |
| | 061-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 061-910 | Ground Handling and Transport Interfaces | The interfaces of the powerplant for ground handling and transport. |
| | | 061-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.7.3 Chapter [`062`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/062_Combustion-Machinery/README.md) — Combustion Machinery

Table 59. Chapter 062 — Combustion Machinery

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 062 | | | Combustion Machinery | The machinery of combustion engines: compression, turbines, shafts and bearings, sealing, rotor integrity and containment, materials and coatings compatible with the carrier, clearance control, and reciprocating and rotary machines. |
| | 062-000 | | General Information | What applies to the chapter as a whole. |
| | 062-100 | | Compression Systems | Compression systems. |
| | 062-200 | | Turbine Systems | Turbine systems. |
| | 062-300 | | Shafts Bearings and Rotordynamics | Shafts, bearings and rotordynamics. |
| | 062-400 | | Sealing Systems | Sealing systems of the machinery. |
| | 062-500 | | Rotor Integrity and Containment | Integrity of the rotors and containment of their failure. |
| | 062-600 | | Materials and Coatings for Carrier Compatibility | Materials and coatings compatible with the energy carrier. |
| | 062-700 | | Clearance Control and Tip Management | Control of clearances and management of blade tips. |
| | 062-800 | | Reciprocating and Rotary Combustion Machines | Reciprocating and rotary combustion machines. |
| | 062-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 062-910 | Turbomachinery Health Characteristics | The health characteristics of turbomachinery. |
| | | 062-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.7.4 Chapter [`063`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/063_Combustion-Systems-for-Sustainable-Carriers/README.md) — Combustion Systems for Sustainable Carriers

Table 60. Chapter 063 — Combustion Systems for Sustainable Carriers

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 063 | | | Combustion Systems for Sustainable Carriers | Combustion systems for sustainable carriers: combustors that accept more than one carrier, carbon-free and drop-in carriers, injection and flame stabilization, emissions, dynamics, ignition and relight, liner cooling, and diagnostics and evidence. |
| | 063-000 | | General Information | What applies to the chapter as a whole. |
| | 063-100 | | Carrier Flexible Combustor Architectures | Combustor architectures that accept more than one carrier. |
| | 063-200 | | Carbon Free Carrier Combustion Systems | Combustion systems for carriers free of carbon. |
| | 063-300 | | Drop in Liquid Carrier Combustion and Compatibility | Combustion of drop-in liquid carriers, and their compatibility. |
| | 063-400 | | Injection Mixing and Flame Stabilization | Injection, mixing and stabilization of the flame. |
| | 063-500 | | Emissions Formation and Control | Formation and control of emissions in combustion. |
| | 063-600 | | Combustion Dynamics and Instability Management | Combustion dynamics and the management of instabilities. |
| | 063-700 | | Ignition and Relight Envelope | The envelope of ignition and relight. |
| | 063-800 | | Liner Cooling and Thermal Management | Cooling and thermal management of the combustor liner. |
| | 063-900 | | Combustion Diagnostics and Evidence | The closure group of the chapter: diagnostics and evidence of combustion, with its glossary and register, as `000-050` defines the closure group. |
| | | 063-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.7.5 Chapter [`064`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/064_Carrier-Delivery-Metering-and-Conditioning/README.md) — Carrier Delivery Metering and Conditioning

Table 61. Chapter 064 — Carrier Delivery Metering and Conditioning

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 064 | | | Carrier Delivery Metering and Conditioning | Delivery of the energy carrier to the engine: reception from the aircraft, engine-side distribution, metering, thermal conditioning, pumping, purge and inerting, quality and contamination, operation with two carriers, and protection and relief. |
| | 064-000 | | General Information | What applies to the chapter as a whole. |
| | 064-100 | | Aircraft Interface and Reception | The interface with the aircraft, and the reception of the carrier at the engine. |
| | 064-200 | | Engine Side Distribution and Manifolds | Distribution of the carrier on the engine side, and its manifolds. |
| | 064-300 | | Metering and Flow Control | Metering of the carrier and control of its flow. |
| | 064-400 | | Thermal Conditioning and Heat Exchange | Thermal conditioning of the carrier and its heat exchange. |
| | 064-500 | | Pumping and Pressurization | Pumping and pressurization of the carrier. |
| | 064-600 | | Purge Inerting and Safe States | Purge, inerting and the safe states of the delivery system. |
| | 064-700 | | Carrier Quality and Contamination Management | Management of the quality of the carrier and of its contamination. |
| | 064-800 | | Dual Carrier and Transition Operation | Operation with two carriers and the transition between them. |
| | 064-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 064-910 | Delivery System Protection and Relief | Protection and pressure relief of the delivery system. |
| | | 064-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.7.6 Chapter [`065`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/065_Engine-Air-and-Thermal-Management/README.md) — Engine Air and Thermal Management

Table 62. Chapter 065 — Engine Air and Thermal Management

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 065 | | | Engine Air and Thermal Management | Air and thermal management of the engine: secondary air, turbine cooling, thermal architecture, offtake provisions, anti-ice air, ventilation, heat exchange and recuperation, active thermal control, and thermal evidence. |
| | 065-000 | | General Information | What applies to the chapter as a whole. |
| | 065-100 | | Secondary Air Systems | The secondary air systems of the engine. |
| | 065-200 | | Turbine Cooling Air | Cooling air of the turbine. |
| | 065-300 | | Thermal Management Architecture | The architecture of thermal management of the engine. |
| | 065-400 | | Bleed and Bleedless Offtake Provisions | Provisions for bleed offtake, and for bleedless operation. |
| | 065-500 | | Anti Ice Air Provisions | Provisions of air for anti-icing. |
| | 065-600 | | Ventilation and Nacelle Cooling | Ventilation and cooling of the nacelle. |
| | 065-700 | | Heat Exchangers and Recuperation | Heat exchangers and recuperation. |
| | 065-800 | | Active Thermal Control | Active thermal control of the engine. |
| | 065-900 | | Thermal Evidence and Characterization | The closure group of the chapter: thermal evidence and characterization, with its glossary and register, as `000-050` defines the closure group. |
| | | 065-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.7.7 Chapter [`066`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/066_Control-Monitoring-and-Indicating/README.md) — Control Monitoring and Indicating

Table 63. Chapter 066 — Control Monitoring and Indicating

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 066 | | | Control Monitoring and Indicating | Control, monitoring and indication of the engine: control architecture, control laws aware of the carrier, sensors, actuation, protection, indication, health monitoring, software and certification, and evidence. |
| | 066-000 | | General Information | What applies to the chapter as a whole. |
| | 066-100 | | Control System Architecture | The architecture of the engine control system. |
| | 066-200 | | Carrier Aware Control Laws | Control laws that take account of the energy carrier. |
| | 066-300 | | Sensors and Instrumentation | Sensors and instrumentation of the engine. |
| | 066-400 | | Actuation and Effectors | Actuators and effectors of engine control. |
| | 066-500 | | Protection Functions and Limits | Protection functions and limits of the engine. |
| | 066-600 | | Indicating and Crew Interface Data | Indication, and data for the interface with the crew. |
| | 066-700 | | Health Monitoring and Diagnostics | Monitoring of engine health, and diagnostics. |
| | 066-800 | | Software and Certification Aspects | Software of the control system and its aspects of certification. |
| | 066-900 | | Control System Evidence | The closure group of the chapter: the evidence of the control system, with its glossary and register, as `000-050` defines the closure group. |
| | | 066-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.7.8 Chapter [`067`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/067_Exhaust-Emissions-and-Contrail-Management/README.md) — Exhaust Emissions and Contrail Management

Table 64. Chapter 067 — Exhaust Emissions and Contrail Management

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 067 | | | Exhaust Emissions and Contrail Management | Exhaust and emissions of the engine: exhaust and nozzles, gaseous emissions, particulates, contrails, water vapour and plume, noise at source, measurement, thrust reverser provisions, and environmental evidence and reporting. |
| | 067-000 | | General Information | What applies to the chapter as a whole. |
| | 067-100 | | Exhaust System and Nozzles | The exhaust system and nozzles. |
| | 067-200 | | Gaseous Emissions Characterization | Characterization of gaseous emissions. |
| | 067-300 | | Particulate and nvPM | Particulate emissions, non-volatile particulate matter included. |
| | 067-400 | | Contrail Formation and Mitigation | Formation and mitigation of contrails. |
| | 067-500 | | Water Vapour and Plume Behavior | Water vapour and the behaviour of the plume. |
| | 067-600 | | Propulsion Noise at Source | Noise of propulsion at its source. |
| | 067-700 | | Emissions Measurement and Instrumentation | Measurement of emissions, and its instrumentation. |
| | 067-800 | | Thrust Reverser Provisions | Provisions for the thrust reverser. |
| | 067-900 | | Environmental Evidence and Reporting | The closure group of the chapter: environmental evidence and reporting, with its glossary and register, as `000-050` defines the closure group. |
| | | 067-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.7.9 Chapter [`068`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/068_Turbogenerators-and-Power-Offtakes/README.md) — Turbogenerators and Power Offtakes

Table 65. Chapter 068 — Turbogenerators and Power Offtakes

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 068 | | | Turbogenerators and Power Offtakes | Turbogenerators and power offtakes: architectures, generator integration and cooling, mechanical offtakes and gearboxes, accessory drives, power quality, transient response, control interface, hybrid duty cycles, and evidence. |
| | 068-000 | | General Information | What applies to the chapter as a whole. |
| | 068-100 | | Turbogenerator Architectures | Architectures of turbogenerators. |
| | 068-200 | | Generator Integration and Cooling | Integration and cooling of the generator. |
| | 068-300 | | Mechanical Offtakes and Gearboxes | Mechanical offtakes and gearboxes. |
| | 068-400 | | Accessory Drives | Accessory drives. |
| | 068-500 | | Power Quality at Machine Interface | Power quality at the interface of the machine. |
| | 068-600 | | Transient Behavior and Load Response | Transient behaviour and response to load. |
| | 068-700 | | Turbogenerator Control Interface | The control interface of the turbogenerator. |
| | 068-800 | | Hybrid Duty Cycles and Endurance | Hybrid duty cycles and endurance. |
| | 068-900 | | Offtake Evidence and Characterization | The closure group of the chapter: the evidence and characterization of offtakes, with its glossary and register, as `000-050` defines the closure group. |
| | | 068-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.7.10 Chapter [`069`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/069_Lubrication-Ignition-Starting-and-Accessories/README.md) — Lubrication Ignition Starting and Accessories

Table 66. Chapter 069 — Lubrication Ignition Starting and Accessories

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 069 | | | Lubrication Ignition Starting and Accessories | Lubrication, ignition, starting and accessories of combustion engines: oil thermal management, accessory mounting, seals and vents, chip detection, servicing points, and evidence. |
| | 069-000 | | General Information | What applies to the chapter as a whole. |
| | 069-100 | | Lubrication Systems | Lubrication systems. |
| | 069-200 | | Oil Thermal Management | Thermal management of the oil. |
| | 069-300 | | Ignition Systems | Ignition systems. |
| | 069-400 | | Starting Systems | Starting systems. |
| | 069-500 | | Accessory Systems and Mounting | Accessory systems and their mounting. |
| | 069-600 | | Seals Buffering and Vent Systems | Seals, buffering and vent systems. |
| | 069-700 | | Chip Detection and Debris Monitoring | Detection of chips and monitoring of debris. |
| | 069-800 | | Servicing Points and Ground Interfaces | Servicing points and ground interfaces. |
| | 069-900 | | Auxiliary Systems Evidence | The closure group of the chapter: the evidence of auxiliary systems, with its glossary and register, as `000-050` defines the closure group. |
| | | 069-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

### 3.8 Master range [`070–079`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/README.md) — Electric Hybrid Electric Propulsion and Propulsors

#### 3.8.1 Chapter [`070`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/070_General-and-Range-Doctrine/README.md) — General and Range Doctrine

Table 67. Chapter 070 — General and Range Doctrine

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 070 | | | General and Range Doctrine | What applies to master range 070–079 as a whole: its scope and doctrine, the classes of electric propulsion, commonality and modularity, the framework of safety and certification, environmental performance, interfaces with aircraft systems, standard practices, testing and evidence, and the glossary. |
| | 070-000 | | General Information | What applies to the chapter as a whole. |
| | 070-100 | | Range Scope and Doctrine | The scope and doctrine of the master range of electric and hybrid-electric propulsion and propulsors. |
| | 070-200 | | Electric Propulsion Classes Overview | An overview of the classes of electric propulsion. |
| | 070-300 | | Commonality and Modularity Principles | The principles of commonality and modularity of electric propulsion. |
| | 070-400 | | Safety and Certification Framework | The framework of safety and certification of electric propulsion. |
| | 070-500 | | Environmental Performance Doctrine | The doctrine of the environmental performance of electric propulsion. |
| | 070-600 | | Interfaces to Aircraft Systems | The interfaces of electric propulsion with the systems of the aircraft. |
| | 070-700 | | Standard Practices Electric Propulsion | Standard practices of electric propulsion. |
| | 070-800 | | Testing and Evidence Framework | The framework of testing and evidence of electric propulsion. |
| | 070-900 | | Glossary and Controlled Vocabulary | The closure group of the chapter: the glossary and controlled vocabulary of the range, with its glossary and register, as `000-050` defines the closure group. |
| | | 070-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.8.2 Chapter [`071`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/071_Propulsion-Architectures-and-Energy-Management/README.md) — Propulsion Architectures and Energy Management

Table 68. Chapter 071 — Propulsion Architectures and Energy Management

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 071 | | | Propulsion Architectures and Energy Management | The architectures of electric and hybrid propulsion and the management of their energy: battery-electric, series hybrid and turboelectric, parallel and mixed hybrid, and fuel-cell hybrid architectures, energy management, power allocation and sizing, degraded modes, supervisory control, and evidence. |
| | 071-000 | | General Information | What applies to the chapter as a whole. |
| | 071-100 | | Battery Electric Architectures | Battery-electric propulsion architectures. |
| | 071-200 | | Series Hybrid and Turboelectric Architectures | Series hybrid and turboelectric propulsion architectures. |
| | 071-300 | | Parallel and Mixed Hybrid Architectures | Parallel and mixed hybrid propulsion architectures. |
| | 071-400 | | Fuel Cell Hybrid Architectures | Fuel-cell hybrid propulsion architectures. |
| | 071-500 | | Energy Management Strategies | Strategies for managing the energy of propulsion. |
| | 071-600 | | Power Allocation and Sizing | Allocation of power between sources and propulsors, and the sizing of the architecture. |
| | 071-700 | | Degraded Modes and Reversion | Degraded modes of the propulsion architecture and reversion. |
| | 071-800 | | Supervisory Control and Monitoring | Supervisory control of the propulsion architecture, and its monitoring. |
| | 071-900 | | Architecture Evidence | The closure group of the chapter: the evidence of the architecture, with its glossary and register, as `000-050` defines the closure group. |
| | | 071-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.8.3 Chapter [`072`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/072_Electric-Machines-for-Propulsion/README.md) — Electric Machines for Propulsion

Table 69. Chapter 072 — Electric Machines for Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 072 | | | Electric Machines for Propulsion | Electric machines for propulsion: topologies, windings and insulation, magnetics and materials, bearings and mechanical integration, cooling and control interfaces, generators of hybrid sets, advanced concepts, and evidence. |
| | 072-000 | | General Information | What applies to the chapter as a whole. |
| | 072-100 | | Machine Topologies | The topologies of electric machines. |
| | 072-200 | | Windings and Insulation Systems | Windings and insulation systems of the machines. |
| | 072-300 | | Magnetics and Materials | Magnetics and materials of the machines. |
| | 072-400 | | Bearings and Mechanical Integration | Bearings and the mechanical integration of the machines. |
| | 072-500 | | Machine Cooling Interfaces | The interfaces of the machines with cooling. |
| | 072-600 | | Machine Control Interfaces | The interfaces of the machines with their control. |
| | 072-700 | | Generators for Hybrid Sets | Generators of hybrid sets. |
| | 072-800 | | Advanced Machine Concepts | Advanced concepts of electric machines. |
| | 072-900 | | Machine Evidence | The closure group of the chapter: the evidence of the machines, with its glossary and register, as `000-050` defines the closure group. |
| | | 072-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.8.4 Chapter [`073`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/073_Power-Electronics-and-Conversion/README.md) — Power Electronics and Conversion

Table 70. Chapter 073 — Power Electronics and Conversion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 073 | | | Power Electronics and Conversion | Power electronics and conversion of propulsion: inverters, converters and rectifiers, switching devices, gate drive and control, electromagnetic compatibility and filtering, cooling interfaces, fault behaviour and protection, environmental effects, and evidence. |
| | 073-000 | | General Information | What applies to the chapter as a whole. |
| | 073-100 | | Inverter Architectures | The architectures of inverters. |
| | 073-200 | | Converter and Rectifier Systems | Converter and rectifier systems. |
| | 073-300 | | Switching Devices and Modules | Switching devices and power modules. |
| | 073-400 | | Gate Drive and Control | Gate drive and the control of power electronics. |
| | 073-500 | | EMI EMC and Filtering | Electromagnetic interference and compatibility, and filtering. |
| | 073-600 | | Power Electronics Cooling Interfaces | The interfaces of power electronics with cooling. |
| | 073-700 | | Fault Behavior and Protection Coordination | Behaviour of power electronics in fault, and the coordination of protection. |
| | 073-800 | | Altitude and Environmental Effects | The effects of altitude and environment on power electronics. |
| | 073-900 | | Power Electronics Evidence | The closure group of the chapter: the evidence of power electronics, with its glossary and register, as `000-050` defines the closure group. |
| | | 073-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.8.5 Chapter [`074`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/074_Propulsion-Energy-Storage-Systems/README.md) — Propulsion Energy Storage Systems

Table 71. Chapter 074 — Propulsion Energy Storage Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 074 | | | Propulsion Energy Storage Systems | Energy storage for propulsion: pack architectures, battery management, containment of thermal runaway, crashworthiness and structural integration, charging and ground interfaces, state estimation and health, thermal conditioning, alternative storage, and evidence. |
| | 074-000 | | General Information | What applies to the chapter as a whole. |
| | 074-100 | | Pack Architectures | The architectures of storage packs. |
| | 074-200 | | Battery Management Systems | Battery management systems. |
| | 074-300 | | Thermal Runaway Containment | Containment of thermal runaway. |
| | 074-400 | | Crashworthiness and Structural Integration | Crashworthiness of storage and its structural integration. |
| | 074-500 | | Charging and Ground Energy Interfaces | Charging and the interfaces of storage with ground energy. |
| | 074-600 | | State Estimation and Health | Estimation of the state and health of storage. |
| | 074-700 | | Storage Thermal Conditioning | Thermal conditioning of storage. |
| | 074-800 | | Alternative Storage Integration | Integration of storage other than batteries. |
| | 074-900 | | Storage Evidence | The closure group of the chapter: the evidence of storage, with its glossary and register, as `000-050` defines the closure group. |
| | | 074-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.8.6 Chapter [`075`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/075_Fuel-Cell-Electric-Powertrains/README.md) — Fuel Cell Electric Powertrains

Table 72. Chapter 075 — Fuel Cell Electric Powertrains

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 075 | | | Fuel Cell Electric Powertrains | Fuel-cell electric powertrains: stack integration, the balance of plant for air and for reactants, water and humidity, thermal integration, power conditioning, start, stop and freeze management, stack health, and evidence. |
| | 075-000 | | General Information | What applies to the chapter as a whole. |
| | 075-100 | | Stack Integration Architectures | The architectures that integrate fuel-cell stacks. |
| | 075-200 | | Balance of Plant Air Systems | The balance of plant that supplies air to the stacks. |
| | 075-300 | | Balance of Plant Reactant Handling | The balance of plant that handles the reactants. |
| | 075-400 | | Water and Humidity Management | Management of water and humidity in the fuel cells. |
| | 075-500 | | Fuel Cell Thermal Integration | Thermal integration of the fuel cells. |
| | 075-600 | | Power Conditioning Interface | The interface of the fuel cells with power conditioning. |
| | 075-700 | | Start Stop and Freeze Management | Start, stop and freeze management of the fuel cells. |
| | 075-800 | | Stack Health and Degradation | Health and degradation of the stacks. |
| | 075-900 | | Fuel Cell Powertrain Evidence | The closure group of the chapter: the evidence of the fuel-cell powertrain, with its glossary and register, as `000-050` defines the closure group. |
| | | 075-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.8.7 Chapter [`076`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/076_Propulsion-Power-Distribution-and-Protection/README.md) — Propulsion Power Distribution and Protection

Table 73. Chapter 076 — Propulsion Power Distribution and Protection

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 076 | | | Propulsion Power Distribution and Protection | Distribution and protection of propulsion power: high-voltage networks, cables, connectors and busbars, contactors, protection and fault isolation, insulation coordination, grounding and returns, the interface with the aircraft network, arc faults, and evidence. |
| | 076-000 | | General Information | What applies to the chapter as a whole. |
| | 076-100 | | HV Network Architectures | The architectures of the high-voltage networks of propulsion. |
| | 076-200 | | Cables Connectors and Busbars | Cables, connectors and busbars. |
| | 076-300 | | Contactors and Switching | Contactors and switching. |
| | 076-400 | | Protection and Fault Isolation | Protection and the isolation of faults. |
| | 076-500 | | Insulation Coordination and Monitoring | Coordination and monitoring of insulation. |
| | 076-600 | | Grounding Bonding and Returns | Grounding, bonding and current returns. |
| | 076-700 | | Interface to Aircraft Electrical Network | The interface of propulsion power with the electrical network of the aircraft. |
| | 076-800 | | Arc Fault Management | Management of arc faults. |
| | 076-900 | | Distribution Evidence | The closure group of the chapter: the evidence of distribution, with its glossary and register, as `000-050` defines the closure group. |
| | | 076-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.8.8 Chapter [`077`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/077_Propulsors-Installation-and-Distributed-Integration/README.md) — Propulsors Installation and Distributed Integration

Table 74. Chapter 077 — Propulsors Installation and Distributed Integration

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 077 | | | Propulsors Installation and Distributed Integration | Installation of propulsors and their distributed integration: ducted fans, open propellers and rotors, distributed arrays, boundary-layer ingestion, structural installation, drives, control and pitch, ice protection interfaces, and evidence. |
| | 077-000 | | General Information | What applies to the chapter as a whole. |
| | 077-100 | | Ducted Fan Propulsor Units | Propulsor units with ducted fans. |
| | | 077-110 | Ducted Fans | Ducted fans. |
| | 077-200 | | Open Propeller Units | Propulsor units with open propellers. |
| | | 077-210 | Propellers Pitch Change and Controlling | Propellers, their pitch change and its control. |
| | | 077-220 | Lift Rotors and Antitorque Rotors | Lift rotors and anti-torque rotors. |
| | | 077-230 | Open Rotors | Open rotors. |
| | 077-300 | | Distributed Propulsion Arrays | Arrays of distributed propulsors. |
| | 077-400 | | Boundary Layer Ingestion Integration | Integration of propulsors that ingest the boundary layer. |
| | 077-500 | | Propulsor Structural Installation | The structural installation of propulsors. |
| | | 077-520 | Blade and Pylon Folding | Folding of blades and pylons. |
| | | 077-530 | Propulsor Acoustic Characteristics | The acoustic characteristics of propulsors. |
| | 077-600 | | Rotor and Propulsor Drives | The drives of rotors and propulsors. |
| | | 077-610 | Rotor Drives Gearboxes and Rotor Brakes | Rotor drives, gearboxes and rotor brakes. |
| | 077-700 | | Propulsor Control and Pitch Systems | Control of propulsors and their pitch systems. |
| | | 077-710 | Propulsor Indicating and Health | Indication and health of propulsors. |
| | | 077-720 | Rotor Flight Control Cyclic and Collective Pitch | Cyclic and collective pitch control of rotors. |
| | 077-800 | | Ice Protection Interfaces | The interfaces of propulsors with ice protection. |
| | 077-900 | | Propulsor Evidence | The closure group of the chapter: the evidence of propulsors, with its glossary and register, as `000-050` defines the closure group. |
| | | 077-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.8.9 Chapter [`078`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/078_Thermal-Management-of-Electric-Propulsion/README.md) — Thermal Management of Electric Propulsion

Table 75. Chapter 078 — Thermal Management of Electric Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 078 | | | Thermal Management of Electric Propulsion | Thermal management of electric propulsion: architecture and budgets, liquid, air and two-phase cooling, cold plates and heat exchangers, recovery of waste heat, cryogenic synergies, control and monitoring, extreme ambients, and evidence. |
| | 078-000 | | General Information | What applies to the chapter as a whole. |
| | 078-100 | | Thermal Architecture and Budgets | The thermal architecture of electric propulsion and its budgets. |
| | 078-200 | | Liquid Cooling Systems | Liquid cooling systems. |
| | 078-300 | | Air and Two Phase Cooling | Air and two-phase cooling. |
| | 078-400 | | Cold Plates and Heat Exchangers | Cold plates and heat exchangers. |
| | 078-500 | | Waste Heat Recovery and Reuse | Recovery and reuse of waste heat. |
| | 078-600 | | Cryogenic Thermal Synergies | Thermal synergies with a cryogenic carrier. |
| | 078-700 | | Thermal Control and Monitoring | Thermal control and monitoring. |
| | 078-800 | | Extreme Ambient Operation | Operation in extreme ambient conditions. |
| | 078-900 | | Thermal Evidence | The closure group of the chapter: the thermal evidence, with its glossary and register, as `000-050` defines the closure group. |
| | | 078-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.8.10 Chapter [`079`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/079_High-Voltage-Safety-and-System-Evidence/README.md) — High Voltage Safety and System Evidence

Table 76. Chapter 079 — High Voltage Safety and System Evidence

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 079 | | | High Voltage Safety and System Evidence | High-voltage safety and the evidence of the propulsion system: safety doctrine, interlocks and isolation, maintenance safety, lightning and high-intensity radiated fields, failure containment and segregation, emergency provisions, system verification, integrated testing, and the evidence index of the range. |
| | 079-000 | | General Information | What applies to the chapter as a whole. |
| | 079-100 | | HV Safety Doctrine and Zones | The doctrine of high-voltage safety and of its areas; a zone states effectivity, not the home of a topic. |
| | 079-200 | | Interlocks and Safe Isolation | Interlocks and safe isolation of high voltage. |
| | 079-300 | | Maintenance Safety Provisions | Provisions for safety in maintenance of high-voltage systems. |
| | 079-400 | | Lightning and HIRF Aspects of HV Systems | The aspects of lightning and of high-intensity radiated fields in high-voltage systems. |
| | 079-500 | | Failure Containment and Segregation | Containment and segregation of failures. |
| | 079-600 | | Emergency Provisions and First Response | Emergency provisions and first response to high-voltage hazards. |
| | 079-700 | | System Level Verification Approach | The approach to verification at system level. |
| | 079-800 | | Integrated Test and Iron Bird Evidence | Evidence from integrated tests and the iron bird. |
| | 079-900 | | Range Evidence Index | The closure group of the chapter: the evidence index of the range, with its glossary and register, as `000-050` defines the closure group. |
| | | 079-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

### 3.9 Master range [`080–089`](080-089_Alternative-and-Quantum-Propulsion/README.md) — Alternative and Quantum Propulsion

#### 3.9.1 Chapter [`080`](080-089_Alternative-and-Quantum-Propulsion/080_General-Doctrine-Maturity-and-Graduation/README.md) — General Doctrine Maturity and Graduation

Table 77. Chapter 080 — General Doctrine Maturity and Graduation

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 080 | | | General Doctrine Maturity and Graduation | The general doctrine of master range 080–089: the framework of maturity classes M1 to M4, the evidence each class requires, graduation to the established ranges, the discipline of claims, pathfinding for certification, interfaces with the established ranges, and periodic reclassification. |
| | 080-000 | | General Information | What applies to the chapter as a whole. |
| | 080-100 | | Range Scope and Doctrine | The scope and doctrine of the master range of alternative and quantum propulsion. |
| | 080-200 | | Maturity Class Framework | The framework of maturity classes into which every concept of the range falls. |
| | 080-300 | | Evidence Requirements per Class | The evidence that each maturity class requires. |
| | 080-400 | | Graduation Criteria and Process | The criteria and process by which a concept graduates to an established range. |
| | 080-500 | | Claims Discipline and Epistemic Guardrails | The discipline of claims, and the guardrails that keep each statement on its plane. |
| | 080-600 | | Safety and Certification Pathfinding | Pathfinding toward safety and certification for concepts of the range; it is not a certification basis. |
| | 080-700 | | Interfaces to Established Ranges | The interfaces of the range with the established ranges of propulsion. |
| | 080-800 | | Review and Reclassification Cycle | The cycle of review and reclassification of concepts. |
| | 080-900 | | Glossary and Controlled Vocabulary | The closure group of the chapter: the glossary and controlled vocabulary of the range, with its glossary and register, as `000-050` defines the closure group. |
| | | 080-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.9.2 Chapter [`081`](080-089_Alternative-and-Quantum-Propulsion/081_Pressure-Gain-and-Detonation-Combustion/README.md) — Pressure Gain and Detonation Combustion

Table 78. Chapter 081 — Pressure Gain and Detonation Combustion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 081 | | | Pressure Gain and Detonation Combustion | Pressure-gain and detonation combustion, of maturity class M2, which graduates to `060`: rotating and pulse detonation, cycle analysis, behaviour of sustainable carriers, injection and mixing, thermal and structural challenges, diagnostics, integration with turbomachinery, and evidence status. |
| | 081-000 | | General Information | What applies to the chapter as a whole. |
| | 081-100 | | Rotating Detonation Concepts | Concepts of rotating detonation. |
| | 081-200 | | Pulse Detonation Concepts | Concepts of pulse detonation. |
| | 081-300 | | Pressure Gain Cycle Analysis | Analysis of pressure-gain cycles. |
| | 081-400 | | Sustainable Carrier Detonation Behavior | The behaviour of sustainable carriers in detonation. |
| | 081-500 | | Injection and Mixing at Detonation Timescales | Injection and mixing at the timescales of detonation. |
| | 081-600 | | Thermal and Structural Challenges | The thermal and structural challenges of detonation. |
| | 081-700 | | Instrumentation and Diagnostics | Instrumentation and diagnostics of detonation. |
| | 081-800 | | Integration Pathways to Turbomachinery | The pathways that integrate pressure gain into turbomachinery. |
| | 081-900 | | Evidence Status and Graduation Tracking | The closure group of the chapter: the evidence status of the concepts and the tracking of their graduation, with its glossary and register, as `000-050` defines the closure group. |
| | | 081-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.9.3 Chapter [`082`](080-089_Alternative-and-Quantum-Propulsion/082_High-Speed-Airbreathing-Propulsion/README.md) — High Speed Airbreathing Propulsion

Table 79. Chapter 082 — High Speed Airbreathing Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 082 | | | High Speed Airbreathing Propulsion | High-speed airbreathing propulsion, of maturity class M2, which graduates to `060`: ramjets and scramjets, combined cycles, carbon-free carriers at high speed, thermal management, materials and structures, vehicle integration, test infrastructure, and evidence status. |
| | 082-000 | | General Information | What applies to the chapter as a whole. |
| | 082-100 | | Ramjet Concepts for Sustainable Carriers | Concepts of ramjets for sustainable carriers. |
| | 082-200 | | Scramjet Concepts | Concepts of scramjets. |
| | 082-300 | | Combined Cycle Architectures | Architectures of combined cycles. |
| | 082-400 | | Carbon Free Carrier High Speed Combustion | Combustion of carbon-free carriers at high speed. |
| | 082-500 | | Thermal Management at High Speed | Thermal management at high speed. |
| | 082-600 | | Materials and Structures Interfaces | The interfaces of high-speed propulsion with materials and structures. |
| | 082-700 | | Vehicle Integration Considerations | Considerations of integration with the vehicle. |
| | 082-800 | | Test Infrastructure and Evidence | Test infrastructure and evidence of high-speed propulsion. |
| | 082-900 | | Evidence Status and Graduation Tracking | The closure group of the chapter: the evidence status of the concepts and the tracking of their graduation, with its glossary and register, as `000-050` defines the closure group. |
| | | 082-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.9.4 Chapter [`083`](080-089_Alternative-and-Quantum-Propulsion/083_Electroaerodynamic-and-Ionic-Propulsion/README.md) — Electroaerodynamic and Ionic Propulsion

Table 80. Chapter 083 — Electroaerodynamic and Ionic Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 083 | | | Electroaerodynamic and Ionic Propulsion | Electroaerodynamic and ionic propulsion, of maturity class M2: the physics of thrust, electrodes and emitters, high-voltage generation, atmospheric effects, scaling, ozone and emissions, control, demonstrations, and evidence status. |
| | 083-000 | | General Information | What applies to the chapter as a whole. |
| | 083-100 | | EAD Physics and Thrust Generation | The physics of electroaerodynamic thrust and its generation. |
| | 083-200 | | Electrode and Emitter Architectures | Architectures of electrodes and emitters. |
| | 083-300 | | High Voltage Generation Interfaces | The interfaces with the generation of high voltage. |
| | 083-400 | | Atmospheric and Environmental Effects | Atmospheric and environmental effects on ionic thrust. |
| | 083-500 | | Scaling Laws and Limits | Laws of scaling and their limits. |
| | 083-600 | | Ozone and Emissions Considerations | Considerations of ozone and other emissions. |
| | 083-700 | | Control and Modulation | Control and modulation of ionic thrust. |
| | 083-800 | | Demonstrations and Flight Evidence | Demonstrations and flight evidence. |
| | 083-900 | | Evidence Status and Graduation Tracking | The closure group of the chapter: the evidence status of the concepts and the tracking of their graduation, with its glossary and register, as `000-050` defines the closure group. |
| | | 083-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.9.5 Chapter [`084`](080-089_Alternative-and-Quantum-Propulsion/084_Beamed-and-Remote-Energy-Propulsion/README.md) — Beamed and Remote Energy Propulsion

Table 81. Chapter 084 — Beamed and Remote Energy Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 084 | | | Beamed and Remote Energy Propulsion | Propulsion by beamed and remote energy, of maturity class M2: laser and microwave beaming, onboard reception and conversion, ambient harvesting, beam safety and airspace, ground infrastructure, pointing and tracking, propagation, demonstrations, and evidence status. |
| | 084-000 | | General Information | What applies to the chapter as a whole. |
| | 084-100 | | Laser Power Beaming Concepts | Concepts of power beaming by laser. |
| | 084-200 | | Microwave Power Beaming Concepts | Concepts of power beaming by microwave. |
| | 084-300 | | Onboard Reception and Conversion | Reception of beamed power on board, and its conversion. |
| | | 084-310 | Photovoltaic and Ambient Energy Harvesting | Photovoltaic harvesting and the harvesting of ambient energy. |
| | 084-400 | | Beam Safety and Airspace Considerations | The safety of beams, and considerations of airspace. |
| | 084-500 | | Ground Infrastructure Interfaces | The interfaces with ground infrastructure. |
| | 084-600 | | Pointing Tracking and Link Management | Pointing, tracking and management of the link. |
| | 084-700 | | Atmospheric Propagation Effects | Effects of atmospheric propagation on the beam. |
| | 084-800 | | Demonstrations and Evidence | Demonstrations and evidence. |
| | 084-900 | | Evidence Status and Graduation Tracking | The closure group of the chapter: the evidence status of the concepts and the tracking of their graduation, with its glossary and register, as `000-050` defines the closure group. |
| | | 084-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.9.6 Chapter [`085`](080-089_Alternative-and-Quantum-Propulsion/085_Superconducting-and-Cryo-Electric-Propulsion/README.md) — Superconducting and Cryo Electric Propulsion

Table 82. Chapter 085 — Superconducting and Cryo Electric Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 085 | | | Superconducting and Cryo Electric Propulsion | Superconducting and cryo-electric propulsion, of maturity class M2, which graduates to `072` and `078`: superconducting machines, cryogenic transmission, cryocoolers, quench protection, superconducting materials, scaling, integration with cryogenic carriers, demonstrators, and evidence status. |
| | 085-000 | | General Information | What applies to the chapter as a whole. |
| | 085-100 | | Superconducting Machine Concepts | Concepts of superconducting machines. |
| | 085-200 | | Cryogenic Power Transmission | Cryogenic transmission of power. |
| | 085-300 | | Cryocooler and Thermal Architecture | Cryocoolers and the thermal architecture of cryogenic propulsion. |
| | 085-400 | | Quench Detection and Protection | Detection of quench and protection against it. |
| | 085-500 | | HTS Materials and Conductors | High-temperature superconducting materials and conductors. |
| | 085-600 | | Weight and Efficiency Scaling | Scaling of weight and efficiency. |
| | 085-700 | | Integration with Cryogenic Carrier Systems | Integration with the systems of a cryogenic carrier. |
| | 085-800 | | Demonstrators and Evidence | Demonstrators and evidence. |
| | 085-900 | | Evidence Status and Graduation Tracking | The closure group of the chapter: the evidence status of the concepts and the tracking of their graduation, with its glossary and register, as `000-050` defines the closure group. |
| | | 085-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.9.7 Chapter [`086`](080-089_Alternative-and-Quantum-Propulsion/086_Quantum-Enabled-Propulsion-Analysis-and-Design/README.md) — Quantum Enabled Propulsion Analysis and Design

Table 83. Chapter 086 — Quantum Enabled Propulsion Analysis and Design

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 086 | | | Quantum Enabled Propulsion Analysis and Design | Analysis and design of propulsion with quantum computing, of maturity class M3: quantum chemistry, flow simulation, materials discovery, optimization of architectures, hybrid workflows, verification and trust of results, toolchains, case studies, and the assessment of utility. |
| | 086-000 | | General Information | What applies to the chapter as a whole. |
| | 086-100 | | Quantum Chemistry for Combustion and Carriers | Quantum chemistry for combustion and energy carriers. |
| | 086-200 | | Quantum Approaches to Flow Simulation | Quantum approaches to the simulation of flow. |
| | 086-300 | | Materials Discovery Support | Support to the discovery of materials. |
| | 086-400 | | Optimization of Propulsion Architectures | Optimization of propulsion architectures. |
| | 086-500 | | Hybrid Classical Quantum Workflows | Workflows that combine classical and quantum computing. |
| | 086-600 | | Verification and Trust of Quantum Results | Verification of quantum results, and the trust they deserve. |
| | 086-700 | | Toolchain and Access Models | Toolchains and models of access to quantum computing. |
| | 086-800 | | Case Studies and Benchmarks | Case studies and benchmarks. |
| | 086-900 | | Evidence Status and Utility Assessment | The closure group of the chapter: the evidence status and the assessment of utility, with its glossary and register, as `000-050` defines the closure group. |
| | | 086-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.9.8 Chapter [`087`](080-089_Alternative-and-Quantum-Propulsion/087_Quantum-Sensing-and-Control-for-Propulsion/README.md) — Quantum Sensing and Control for Propulsion

Table 84. Chapter 087 — Quantum Sensing and Control for Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 087 | | | Quantum Sensing and Control for Propulsion | Quantum sensing and control for propulsion, of maturity class M3: inertial and timing sensing, magnetometry, combustion diagnostics, synergies with cryogenics, integration with control, environmental robustness, certification, demonstrations, and the assessment of utility. |
| | 087-000 | | General Information | What applies to the chapter as a whole. |
| | 087-100 | | Quantum Inertial and Timing for Propulsion Control | Quantum inertial and timing sensing for the control of propulsion. |
| | 087-200 | | Quantum Magnetometry Applications | Applications of quantum magnetometry. |
| | 087-300 | | Quantum Enhanced Combustion Diagnostics | Combustion diagnostics enhanced by quantum sensing. |
| | 087-400 | | Cryogenic Co Location Synergies | Synergies of quantum sensors placed with cryogenic systems. |
| | 087-500 | | Integration with Control Systems | Integration of quantum sensors with control systems. |
| | 087-600 | | Environmental Robustness | Robustness of quantum sensors to the environment. |
| | 087-700 | | Certification Considerations for Quantum Sensors | Considerations of certification for quantum sensors. |
| | 087-800 | | Demonstrations and Evidence | Demonstrations and evidence. |
| | 087-900 | | Evidence Status and Utility Assessment | The closure group of the chapter: the evidence status and the assessment of utility, with its glossary and register, as `000-050` defines the closure group. |
| | | 087-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.9.9 Chapter [`088`](080-089_Alternative-and-Quantum-Propulsion/088_Quantum-Propulsion-Hypotheses/README.md) — Quantum Propulsion Hypotheses

Table 85. Chapter 088 — Quantum Propulsion Hypotheses

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 088 | | | Quantum Propulsion Hypotheses | An epistemic register of hypotheses of quantum propulsion, of maturity class M4, and nothing else: classes of hypothesis, requirements of physical consistency, falsifiability, review of known claims, accounting of energy and momentum, prohibited claims, a watch register, an evaluation protocol and status; no entry here is a technology. |
| | 088-000 | | General Information | What applies to the chapter as a whole. |
| | 088-100 | | Hypothesis Classes and Taxonomy | The classes and taxonomy of hypotheses. |
| | 088-200 | | Physical Consistency Requirements | The requirements of physical consistency that a hypothesis must meet. |
| | 088-300 | | Falsifiability and Test Criteria | The criteria of falsifiability and test of a hypothesis. |
| | 088-400 | | Known Claims Review Discipline | The discipline of reviewing known claims. |
| | 088-500 | | Energy and Momentum Accounting Requirements | The requirement that a hypothesis account for energy and momentum. |
| | 088-600 | | Prohibited Claims and Guardrails | The claims that are prohibited, and the guardrails against them. |
| | 088-700 | | Literature and Watch Register | The register of literature and watch. |
| | 088-800 | | Evaluation Protocol | The protocol by which a hypothesis is evaluated. |
| | 088-900 | | Status Register | The closure group of the chapter: the status register of the hypotheses, with its glossary and register, as `000-050` defines the closure group. |
| | | 088-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.9.10 Chapter [`089`](080-089_Alternative-and-Quantum-Propulsion/089_Horizon-Scanning-and-Hypothesis-Register/README.md) — Horizon Scanning and Hypothesis Register

Table 86. Chapter 089 — Horizon Scanning and Hypothesis Register

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 089 | | | Horizon Scanning and Hypothesis Register | Horizon scanning and the register of hypotheses at intake: screening, classification into maturity classes M1 to M4, the catalogue of registered concepts, nuclear, magnetohydrodynamic, plasma, bio-inspired and other unconventional concepts, cross-band watch, and periodic review. |
| | 089-000 | | General Information | What applies to the chapter as a whole. |
| | 089-100 | | Intake and Screening Process | The process of intake and screening of concepts. |
| | 089-200 | | Classification into Maturity Classes | Classification of concepts into maturity classes. |
| | 089-300 | | Registered Concepts Catalog | The catalogue of registered concepts. |
| | 089-400 | | Nuclear Propulsion Considerations | Considerations of nuclear propulsion. |
| | 089-500 | | Magnetohydrodynamic and Plasma Concepts | Magnetohydrodynamic and plasma concepts. |
| | 089-600 | | Bio Inspired and Unconventional Concepts | Bio-inspired and other unconventional concepts. |
| | 089-700 | | Cross Band Technology Watch | Watch of technology across the bands. |
| | 089-800 | | Periodic Review and Reporting | Periodic review and reporting. |
| | 089-900 | | Register Evidence and Index | The closure group of the chapter: the evidence and index of the register, with its glossary and register, as `000-050` defines the closure group. |
| | | 089-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

### 3.10 Master range [`090–099`](090-099_Type-Specific-Architectures-and-Expansion/README.md) — Type Specific Architectures and Expansion

#### 3.10.1 Chapter [`090`](090-099_Type-Specific-Architectures-and-Expansion/090_General-and-Type-Architecture-Doctrine/README.md) — General and Type Architecture Doctrine

Table 87. Chapter 090 — General and Type Architecture Doctrine

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 090 | | | General and Type Architecture Doctrine | The doctrine of master range 090–099 and of its type classes: scope and non-duplication, the uniform template of a type chapter, the grammar of provisions and constraints, the relationship with functional ranges and downstream layers, cross-class comparison, safety and certification of novel types, evidence, and the glossary. |
| | 090-000 | | General Information | What applies to the chapter as a whole. |
| | 090-100 | | Range Scope and Non Duplication Doctrine | The scope of the range, and the doctrine that a type chapter never duplicates a functional chapter. |
| | 090-200 | | Type Chapter Structure and Uniform Template | The uniform template of a type chapter and its structure. |
| | | 090-210 | Single Class Axis Rule | The rule that the type classes divide along a single axis. |
| | | 090-220 | Energy Architecture Subdivision Grammar | The grammar of the subdivisions by energy architecture under the propulsion constraints of each class. |
| | | 090-230 | Declared Attributes Crew and Autonomy | The attributes that a class declares, crew and autonomy included. |
| | | 090-240 | Plausibility Evidence Rule | The rule for the plausibility evidence of a class. |
| | 090-300 | | Provisions and Constraints Grammar | The grammar of the provisions and constraints that a class states. |
| | 090-400 | | Relationship to Functional Ranges | The relationship of the type classes with the functional ranges. |
| | 090-500 | | Relationship to Downstream Mapping Layers | The relationship of the type classes with the downstream mapping layers. |
| | 090-600 | | Cross Class Comparison Framework | The framework of comparison across classes: criteria defined once for every class. |
| | 090-700 | | Safety and Certification Doctrine for Novel Types | The doctrine of safety and certification for novel types. |
| | 090-800 | | Evidence Framework | The framework of evidence of the type classes. |
| | 090-900 | | Glossary and Controlled Vocabulary | The closure group of the chapter: the glossary and controlled vocabulary of the range, with its glossary and register, as `000-050` defines the closure group. |
| | | 090-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.10.2 Chapter [`091`](090-099_Type-Specific-Architectures-and-Expansion/091_Blended-and-Hybrid-Wing-Body-Class/README.md) — Blended and Hybrid Wing Body Class

Table 88. Chapter 091 — Blended and Hybrid Wing Body Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 091 | | | Blended and Hybrid Wing Body Class | The type class of blended and hybrid wing bodies: its definition and variants, configuration provisions, constraints on structural, propulsion and systems integration, cabin and evacuation, ground operations, certification basis considerations and evidence; it references the functional chapters and never duplicates them. |
| | 091-000 | | General Information | What applies to the chapter as a whole. |
| | 091-100 | | Class Definition and Variants | The definition of the class and its variants. |
| | 091-200 | | Configuration Geometry and Layout Provisions | The provisions of configuration geometry and layout of the class. |
| | 091-300 | | Structural Integration Constraints | The constraints that the class places on structural integration, each pointing at the node it affects. |
| | 091-400 | | Propulsion Integration Constraints | The constraints that the class places on propulsion integration, by energy architecture. |
| | | 091-410 | Electrochemical Storage Electric | Propulsion integration of the class with electrochemical storage and electric drive. |
| | | 091-420 | Electrochemical Conversion Electric | Propulsion integration of the class with electrochemical conversion and electric drive. |
| | | 091-430 | Hybrid Electric | Propulsion integration of the class with hybrid-electric architectures. |
| | | 091-440 | Thermal Liquid Energy Carrier | Propulsion integration of the class with a liquid energy carrier in thermal engines. |
| | | 091-450 | Thermal Cryogenic Energy Carrier | Propulsion integration of the class with a cryogenic energy carrier in thermal engines. |
| | | 091-460 | Alternative and Emerging Propulsion | Propulsion integration of the class with alternative and emerging propulsion. |
| | 091-500 | | Systems Integration Constraints | The constraints that the class places on systems integration. |
| | 091-600 | | Cabin Payload and Evacuation Provisions | The provisions of the class for cabin, payload and evacuation. |
| | 091-700 | | Ground Operations and Airport Compatibility | Ground operations of the class and its compatibility with airports. |
| | 091-800 | | Certification Basis Considerations | Considerations for the certification basis of the class. |
| | 091-900 | | Class Evidence and Reference Configurations | The closure group of the chapter: the evidence of the class and its reference configurations, with its glossary and register, as `000-050` defines the closure group. |
| | | 091-960 | Class Plausibility Evidence | The plausibility evidence of the class. |
| | | 091-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.10.3 Chapter [`092`](090-099_Type-Specific-Architectures-and-Expansion/092_Advanced-Tube-and-Wing-Class/README.md) — Advanced Tube and Wing Class

Table 89. Chapter 092 — Advanced Tube and Wing Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 092 | | | Advanced Tube and Wing Class | The type class of advanced tubes and wings: its definition and variants, configuration provisions, constraints on structural, propulsion and systems integration, cabin and evacuation, ground operations, certification basis considerations and evidence; it references the functional chapters and never duplicates them. |
| | 092-000 | | General Information | What applies to the chapter as a whole. |
| | 092-100 | | Class Definition and Variants | The definition of the class and its variants. |
| | | 092-110 | Truss and Strut Braced Wing Variants | Variants of the class with truss-braced or strut-braced wings. |
| | 092-200 | | Configuration Geometry and Layout Provisions | The provisions of configuration geometry and layout of the class. |
| | 092-300 | | Structural Integration Constraints | The constraints that the class places on structural integration, each pointing at the node it affects. |
| | 092-400 | | Propulsion Integration Constraints | The constraints that the class places on propulsion integration, by energy architecture. |
| | | 092-410 | Electrochemical Storage Electric | Propulsion integration of the class with electrochemical storage and electric drive. |
| | | 092-420 | Electrochemical Conversion Electric | Propulsion integration of the class with electrochemical conversion and electric drive. |
| | | 092-430 | Hybrid Electric | Propulsion integration of the class with hybrid-electric architectures. |
| | | 092-440 | Thermal Liquid Energy Carrier | Propulsion integration of the class with a liquid energy carrier in thermal engines. |
| | | 092-450 | Thermal Cryogenic Energy Carrier | Propulsion integration of the class with a cryogenic energy carrier in thermal engines. |
| | | 092-460 | Alternative and Emerging Propulsion | Propulsion integration of the class with alternative and emerging propulsion. |
| | 092-500 | | Systems Integration Constraints | The constraints that the class places on systems integration. |
| | 092-600 | | Cabin Payload and Evacuation Provisions | The provisions of the class for cabin, payload and evacuation. |
| | 092-700 | | Ground Operations and Airport Compatibility | Ground operations of the class and its compatibility with airports. |
| | 092-800 | | Certification Basis Considerations | Considerations for the certification basis of the class. |
| | 092-900 | | Class Evidence and Reference Configurations | The closure group of the chapter: the evidence of the class and its reference configurations, with its glossary and register, as `000-050` defines the closure group. |
| | | 092-960 | Class Plausibility Evidence | The plausibility evidence of the class. |
| | | 092-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.10.4 Chapter [`093`](090-099_Type-Specific-Architectures-and-Expansion/093_Regional-and-Commuter-Class/README.md) — Regional and Commuter Class

Table 90. Chapter 093 — Regional and Commuter Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 093 | | | Regional and Commuter Class | The type class of regional and commuter aircraft: its definition and variants, configuration provisions, constraints on structural, propulsion and systems integration, cabin and evacuation, ground operations, certification basis considerations and evidence; it references the functional chapters and never duplicates them. |
| | 093-000 | | General Information | What applies to the chapter as a whole. |
| | 093-100 | | Class Definition and Variants | The definition of the class and its variants. |
| | 093-200 | | Configuration Geometry and Layout Provisions | The provisions of configuration geometry and layout of the class. |
| | 093-300 | | Structural Integration Constraints | The constraints that the class places on structural integration, each pointing at the node it affects. |
| | 093-400 | | Propulsion Integration Constraints | The constraints that the class places on propulsion integration, by energy architecture. |
| | | 093-410 | Electrochemical Storage Electric | Propulsion integration of the class with electrochemical storage and electric drive. |
| | | 093-420 | Electrochemical Conversion Electric | Propulsion integration of the class with electrochemical conversion and electric drive. |
| | | 093-430 | Hybrid Electric | Propulsion integration of the class with hybrid-electric architectures. |
| | | 093-440 | Thermal Liquid Energy Carrier | Propulsion integration of the class with a liquid energy carrier in thermal engines. |
| | | 093-450 | Thermal Cryogenic Energy Carrier | Propulsion integration of the class with a cryogenic energy carrier in thermal engines. |
| | | 093-460 | Alternative and Emerging Propulsion | Propulsion integration of the class with alternative and emerging propulsion. |
| | 093-500 | | Systems Integration Constraints | The constraints that the class places on systems integration. |
| | 093-600 | | Cabin Payload and Evacuation Provisions | The provisions of the class for cabin, payload and evacuation. |
| | 093-700 | | Ground Operations and Airport Compatibility | Ground operations of the class and its compatibility with airports. |
| | 093-800 | | Certification Basis Considerations | Considerations for the certification basis of the class. |
| | 093-900 | | Class Evidence and Reference Configurations | The closure group of the chapter: the evidence of the class and its reference configurations, with its glossary and register, as `000-050` defines the closure group. |
| | | 093-960 | Class Plausibility Evidence | The plausibility evidence of the class. |
| | | 093-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.10.5 Chapter [`094`](090-099_Type-Specific-Architectures-and-Expansion/094_Rotorcraft-and-Powered-Lift-Class/README.md) — Rotorcraft and Powered Lift Class

Table 91. Chapter 094 — Rotorcraft and Powered Lift Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 094 | | | Rotorcraft and Powered Lift Class | The type class of rotorcraft and powered lift: its definition and variants, configuration provisions, constraints on structural, propulsion and systems integration, cabin and evacuation, ground operations, certification basis considerations and evidence; it references the functional chapters and never duplicates them. |
| | 094-000 | | General Information | What applies to the chapter as a whole. |
| | 094-100 | | Class Definition and Variants | The definition of the class and its variants. |
| | 094-200 | | Configuration Geometry and Layout Provisions | The provisions of configuration geometry and layout of the class. |
| | 094-300 | | Structural Integration Constraints | The constraints that the class places on structural integration, each pointing at the node it affects. |
| | 094-400 | | Propulsion Integration Constraints | The constraints that the class places on propulsion integration, by energy architecture. |
| | | 094-410 | Electrochemical Storage Electric | Propulsion integration of the class with electrochemical storage and electric drive. |
| | | 094-420 | Electrochemical Conversion Electric | Propulsion integration of the class with electrochemical conversion and electric drive. |
| | | 094-430 | Hybrid Electric | Propulsion integration of the class with hybrid-electric architectures. |
| | | 094-440 | Thermal Liquid Energy Carrier | Propulsion integration of the class with a liquid energy carrier in thermal engines. |
| | | 094-450 | Thermal Cryogenic Energy Carrier | Propulsion integration of the class with a cryogenic energy carrier in thermal engines. |
| | | 094-460 | Alternative and Emerging Propulsion | Propulsion integration of the class with alternative and emerging propulsion. |
| | 094-500 | | Systems Integration Constraints | The constraints that the class places on systems integration. |
| | 094-600 | | Cabin Payload and Evacuation Provisions | The provisions of the class for cabin, payload and evacuation. |
| | 094-700 | | Ground Operations and Airport Compatibility | Ground operations of the class and its compatibility with airports. |
| | | 094-710 | Vertiport and UAM Infrastructure Reference | The reference for the infrastructure of vertiports and urban air mobility. |
| | 094-800 | | Certification Basis Considerations | Considerations for the certification basis of the class. |
| | 094-900 | | Class Evidence and Reference Configurations | The closure group of the chapter: the evidence of the class and its reference configurations, with its glossary and register, as `000-050` defines the closure group. |
| | | 094-960 | Class Plausibility Evidence | The plausibility evidence of the class. |
| | | 094-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.10.6 Chapter [`095`](090-099_Type-Specific-Architectures-and-Expansion/095_Dedicated-Cargo-and-Logistics-Class/README.md) — Dedicated Cargo and Logistics Class

Table 92. Chapter 095 — Dedicated Cargo and Logistics Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 095 | | | Dedicated Cargo and Logistics Class | The type class of dedicated cargo and logistics aircraft: its definition and variants, configuration provisions, constraints on structural, propulsion and systems integration, cabin and evacuation, ground operations, certification basis considerations and evidence; it references the functional chapters and never duplicates them. |
| | 095-000 | | General Information | What applies to the chapter as a whole. |
| | 095-100 | | Class Definition and Variants | The definition of the class and its variants. |
| | 095-200 | | Configuration Geometry and Layout Provisions | The provisions of configuration geometry and layout of the class. |
| | 095-300 | | Structural Integration Constraints | The constraints that the class places on structural integration, each pointing at the node it affects. |
| | 095-400 | | Propulsion Integration Constraints | The constraints that the class places on propulsion integration, by energy architecture. |
| | | 095-410 | Electrochemical Storage Electric | Propulsion integration of the class with electrochemical storage and electric drive. |
| | | 095-420 | Electrochemical Conversion Electric | Propulsion integration of the class with electrochemical conversion and electric drive. |
| | | 095-430 | Hybrid Electric | Propulsion integration of the class with hybrid-electric architectures. |
| | | 095-440 | Thermal Liquid Energy Carrier | Propulsion integration of the class with a liquid energy carrier in thermal engines. |
| | | 095-450 | Thermal Cryogenic Energy Carrier | Propulsion integration of the class with a cryogenic energy carrier in thermal engines. |
| | | 095-460 | Alternative and Emerging Propulsion | Propulsion integration of the class with alternative and emerging propulsion. |
| | 095-500 | | Systems Integration Constraints | The constraints that the class places on systems integration. |
| | 095-600 | | Cabin Payload and Evacuation Provisions | The provisions of the class for cabin, payload and evacuation. |
| | 095-700 | | Ground Operations and Airport Compatibility | Ground operations of the class and its compatibility with airports. |
| | 095-800 | | Certification Basis Considerations | Considerations for the certification basis of the class. |
| | 095-900 | | Class Evidence and Reference Configurations | The closure group of the chapter: the evidence of the class and its reference configurations, with its glossary and register, as `000-050` defines the closure group. |
| | | 095-960 | Class Plausibility Evidence | The plausibility evidence of the class. |
| | | 095-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.10.7 Chapter [`096`](090-099_Type-Specific-Architectures-and-Expansion/096_High-Speed-and-Supersonic-Transport-Class/README.md) — High Speed and Supersonic Transport Class

Table 93. Chapter 096 — High Speed and Supersonic Transport Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 096 | | | High Speed and Supersonic Transport Class | The type class of high-speed and supersonic transports: its definition and variants, configuration provisions, constraints on structural, propulsion and systems integration, cabin and evacuation, ground operations, certification basis considerations and evidence; it references the functional chapters and never duplicates them. |
| | 096-000 | | General Information | What applies to the chapter as a whole. |
| | 096-100 | | Class Definition and Variants | The definition of the class and its variants. |
| | 096-200 | | Configuration Geometry and Layout Provisions | The provisions of configuration geometry and layout of the class. |
| | 096-300 | | Structural Integration Constraints | The constraints that the class places on structural integration, each pointing at the node it affects. |
| | 096-400 | | Propulsion Integration Constraints | The constraints that the class places on propulsion integration, by energy architecture. |
| | | 096-410 | Electrochemical Storage Electric | Propulsion integration of the class with electrochemical storage and electric drive. |
| | | 096-420 | Electrochemical Conversion Electric | Propulsion integration of the class with electrochemical conversion and electric drive. |
| | | 096-430 | Hybrid Electric | Propulsion integration of the class with hybrid-electric architectures. |
| | | 096-440 | Thermal Liquid Energy Carrier | Propulsion integration of the class with a liquid energy carrier in thermal engines. |
| | | 096-450 | Thermal Cryogenic Energy Carrier | Propulsion integration of the class with a cryogenic energy carrier in thermal engines. |
| | | 096-460 | Alternative and Emerging Propulsion | Propulsion integration of the class with alternative and emerging propulsion. |
| | 096-500 | | Systems Integration Constraints | The constraints that the class places on systems integration. |
| | 096-600 | | Cabin Payload and Evacuation Provisions | The provisions of the class for cabin, payload and evacuation. |
| | 096-700 | | Ground Operations and Airport Compatibility | Ground operations of the class and its compatibility with airports. |
| | 096-800 | | Certification Basis Considerations | Considerations for the certification basis of the class. |
| | 096-900 | | Class Evidence and Reference Configurations | The closure group of the chapter: the evidence of the class and its reference configurations, with its glossary and register, as `000-050` defines the closure group. |
| | | 096-960 | Class Plausibility Evidence | The plausibility evidence of the class. |
| | | 096-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.10.8 Chapter [`097`](090-099_Type-Specific-Architectures-and-Expansion/097_Stratospheric-Platform-and-HAPS-Class/README.md) — Stratospheric Platform and HAPS Class

Table 94. Chapter 097 — Stratospheric Platform and HAPS Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 097 | | | Stratospheric Platform and HAPS Class | The type class of stratospheric platforms: its definition and variants, configuration provisions, constraints on structural, propulsion and systems integration, cabin and evacuation, ground operations, certification basis considerations and evidence; it references the functional chapters and never duplicates them. |
| | 097-000 | | General Information | What applies to the chapter as a whole. |
| | 097-100 | | Class Definition and Variants | The definition of the class and its variants. |
| | 097-200 | | Configuration Geometry and Layout Provisions | The provisions of configuration geometry and layout of the class. |
| | 097-300 | | Structural Integration Constraints | The constraints that the class places on structural integration, each pointing at the node it affects. |
| | 097-400 | | Propulsion Integration Constraints | The constraints that the class places on propulsion integration, by energy architecture. |
| | | 097-410 | Electrochemical Storage Electric | Propulsion integration of the class with electrochemical storage and electric drive. |
| | | 097-420 | Electrochemical Conversion Electric | Propulsion integration of the class with electrochemical conversion and electric drive. |
| | | 097-430 | Hybrid Electric | Propulsion integration of the class with hybrid-electric architectures. |
| | | 097-440 | Thermal Liquid Energy Carrier | Propulsion integration of the class with a liquid energy carrier in thermal engines. |
| | | 097-450 | Thermal Cryogenic Energy Carrier | Propulsion integration of the class with a cryogenic energy carrier in thermal engines. |
| | | 097-460 | Alternative and Emerging Propulsion | Propulsion integration of the class with alternative and emerging propulsion. |
| | 097-500 | | Systems Integration Constraints | The constraints that the class places on systems integration. |
| | 097-600 | | Cabin Payload and Evacuation Provisions | The provisions of the class for cabin, payload and evacuation. |
| | 097-700 | | Ground Operations and Airport Compatibility | Ground operations of the class and its compatibility with airports. |
| | 097-800 | | Certification Basis Considerations | Considerations for the certification basis of the class. |
| | 097-900 | | Class Evidence and Reference Configurations | The closure group of the chapter: the evidence of the class and its reference configurations, with its glossary and register, as `000-050` defines the closure group. |
| | | 097-960 | Class Plausibility Evidence | The plausibility evidence of the class. |
| | | 097-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.10.9 Chapter [`098`](090-099_Type-Specific-Architectures-and-Expansion/098_Family-Commonality-and-Derivative-Provisions/README.md) — Family Commonality and Derivative Provisions

Table 95. Chapter 098 — Family Commonality and Derivative Provisions

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 098 | | | Family Commonality and Derivative Provisions | Commonality across a family and the provisions for derivatives: doctrine, derivative design, shared systems, stretch and shrink, families across classes, modular cabins and role change, certification of derivatives, and evidence. |
| | 098-000 | | General Information | What applies to the chapter as a whole. |
| | 098-100 | | Commonality Doctrine | The doctrine of commonality within a family. |
| | 098-200 | | Derivative Design Provisions | Provisions in the design for derivatives. |
| | 098-300 | | Shared Systems Strategies | Strategies for sharing systems within a family. |
| | 098-400 | | Stretch and Shrink Provisions | Provisions for stretching and shrinking. |
| | 098-500 | | Cross Class Family Considerations | Considerations of families across classes. |
| | 098-600 | | Modular Cabin and Role Change Provisions | Provisions for a modular cabin and for changes of role. |
| | 098-700 | | Certification of Derivatives | Certification of derivatives. |
| | 098-800 | | Family Evidence | The evidence of families. |
| | 098-900 | | Chapter Closure Evidence Glossary and Register | The closure group of the chapter: its classes of evidence, its glossary and its register, as `000-050` defines it. |
| | | 098-910 | Family Reference Patterns | Reference patterns of families. |
| | | 098-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

#### 3.10.10 Chapter [`099`](090-099_Type-Specific-Architectures-and-Expansion/099_Expansion-Register-and-Class-Intake/README.md) — Expansion Register and Class Intake

Table 96. Chapter 099 — Expansion Register and Class Intake

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 099 | | | Expansion Register and Class Intake | The register of expansion and the intake of new type classes: screening, eligibility, registered candidates, reserved slots, cross-band watch, naming and numbering, ratification and periodic review. |
| | 099-000 | | General Information | What applies to the chapter as a whole. |
| | 099-100 | | Intake and Screening Process | The process of intake and screening of candidate classes. |
| | 099-200 | | Class Eligibility Criteria | The criteria that make a class eligible. |
| | 099-300 | | Registered Candidate Classes | The register of candidate classes. |
| | 099-400 | | Reserved Class Slots | The slots reserved for future classes. |
| | 099-500 | | Cross Band Watch | Watch across the bands. |
| | 099-600 | | Naming and Numbering Rules | The rules for naming and numbering new classes. |
| | 099-700 | | Ratification Process | The process by which a new class is ratified. |
| | 099-800 | | Periodic Review | Periodic review of the register. |
| | 099-900 | | Register Index | The closure group of the chapter: the index of the register, with its glossary and register, as `000-050` defines the closure group. |
| | | 099-980 | Delta | Topics of the chapter that find no place in its groups, tagged [G]. |

## 4. Sources of the definitions

One row for each chapter that holds a definition: its state, the date of drafting and the sources, each with its plane.

| Chapter | State | Drafted | Sources |
|---|---|---|---|
| 000 | proposed | 2026-12-09 | Plane 2. The READMEs of `000`, `000-000`, `000-010`, `000-020`, `000-030`, `000-040`, `000-050`, `000-060`, `000-070`, `000-080`, `000-090`, `000-400`, `000-410`, `000-420`, `000-430`, `000-440`, `000-450`, `000-460`, `000-470`, `000-480` and `000-490` in this repository, which the definitions follow. Q-plus-A at `4da4efd`: the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `000-100`, `000-200` and `000-300`. |
| 001 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 001](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/001_Maintenance-Policy) and the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `001-100`, `001-200` and `001-300`. |
| 002 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 002](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/002_Operations) and the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `002-200` and `002-300`. |
| 003 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 003](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/003_Support) and the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `003-100`, `003-200` and `003-300`. |
| 004 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 004](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/004_Airworthiness-Limitations) and the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `004-100`, `004-200` and `004-300`. |
| 005 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 005](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/005_Time-Limits-and-Maintenance-Checks) and the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `005-100`, `005-200` and `005-500`. |
| 006 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 006](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/006_Dimensions-and-Areas) and the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `006-100`, `006-200` and `006-300`. |
| 007 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 007](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/007_Lifting-and-Shoring) and the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `007-100`, `007-200` and `007-500`. |
| 008 | proposed | 2026-12-09 | Plane 2. The worked example of `008-200` in `studies/stost/templates/examples`. Q-plus-A at `4da4efd`: the [doctrine of chapter 008](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/008_Levelling-and-Weighing) and the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `008-100` and `008-300`. |
| 009 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 009](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/009_Towing-and-Taxiing) and the [register of master range 000–009](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `009-100` and `009-200`. |
| 010 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 010](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/010-019_Ground-Handling-and-Servicing/010_Parking-Mooring-Storage-and-Return-to-Service) and the [register of master range 010–019](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/010-019_Ground-Handling-and-Servicing/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `010-200` and `010-300`. |
| 011 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 011](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/010-019_Ground-Handling-and-Servicing/011_Placards-and-Markings) and the [register of master range 010–019](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/010-019_Ground-Handling-and-Servicing/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `011-100`, `011-200`, `011-210`, `011-230`, `011-300`, `011-310`, `011-320`, `011-330` and `011-600`. |
| 012 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 012](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/010-019_Ground-Handling-and-Servicing/012_Servicing) and the [register of master range 010–019](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/010-019_Ground-Handling-and-Servicing/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `012-100`, `012-120`, `012-140`, `012-150`, `012-200`, `012-210`, `012-220`, `012-240`, `012-250`, `012-300` and `012-310`. |
| 017 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `017`, `017-100`, `017-200`, `017-300`, `017-400`, `017-500` and `017-600`. |
| 018 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `018`, `018-100`, `018-200`, `018-300`, `018-400`, `018-500` and `018-600`. |
| 020 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 020](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/020_Standard-Maintenance-Practices) and the [register of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `020-200`, `020-300`, `020-400`, `020-500`, `020-510`, `020-520`, `020-600`, `020-670`, `020-700`, `020-800`, `020-810`, `020-850`, `020-860` and `020-870`. |
| 021 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [README of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md) §1, §4 and notes c-2110, c-2150, c-2151 and c-2162; the [README of chapter 021](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/021_Air-Conditioning-Environmental-Control/README.md) and those of its nodes `021-100`, `021-510` and `021-900`, whose content the Delta `021-980` holds. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for `021-000`, `021-900` and `021-980`. Heritage names and configuration details of the source left out. |
| 022 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 022](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/022_Auto-Flight) and the [register of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `022-100`, `022-200`, `022-400` and `022-500`. |
| 023 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 023](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/023_Communications) and the [register of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `023-100`, `023-110`, `023-120`, `023-140`, `023-200`, `023-210`, `023-220`, `023-230`, `023-240`, `023-250`, `023-300`, `023-400`, `023-500`, `023-510`, `023-520`, `023-530`, `023-600`, `023-610`, `023-700`, `023-710` and `023-800`. |
| 024 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 024](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/024_Electrical-Power) and the [register of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `024-100`, `024-300`, `024-330`, `024-400`, `024-410`, `024-420`, `024-500`, `024-520`, `024-540`, `024-600`, `024-640`, `024-660` and `024-700`. |
| 025 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 025](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/025_Equipment-Furnishings) and the [register of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `025-140`, `025-230`, `025-240`, `025-310`, `025-340`, `025-400`, `025-450`, `025-470`, `025-500`, `025-510`, `025-520`, `025-600`, `025-630`, `025-650`, `025-660`, `025-670`, `025-700`, `025-800`, `025-810`, `025-820`, `025-830`, `025-840`, `025-850` and `025-860`. |
| 026 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 026](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/026_Fire-Protection) and the [register of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `026-130`, `026-150`, `026-160`, `026-170`, `026-240`, `026-260` and `026-300`. |
| 027 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 027](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/027_Flight-Control) and the [register of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `027-100`, `027-200`, `027-300`, `027-400`, `027-500`, `027-600`, `027-700` and `027-800`. |
| 028 | proposed | 2026-12-09 | Plane 2. The worked example of `028-150` in `studies/stost/templates/examples`. Q-plus-A at `4da4efd`: the [doctrine of chapter 028](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution) and the [register of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `028-600`. |
| 029 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 029](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/029_Actuation-and-Utility-Power) and the [register of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 030 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 030](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/030_Ice-and-Rain-Protection) and the [register of master range 030–039](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `030-500` and `030-600`. |
| 031 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 031](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/031_Indicating-and-Recording-Systems) and the [register of master range 030–039](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `031-120`, `031-130`, `031-140`, `031-150`, `031-160`, `031-170` and `031-700`. |
| 032 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 032](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/032_Landing-Gear). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `032`, `032-100`, `032-110`, `032-120`, `032-200`, `032-210`, `032-220`, `032-300`, `032-310`, `032-320`, `032-330`, `032-340`, `032-350`, `032-400`, `032-410`, `032-440`, `032-470`, `032-490`, `032-500`, `032-520`, `032-530`, `032-600`, `032-610`, `032-620`, `032-630`, `032-700`, `032-910`, `032-920`, `032-930`, `032-950`, `032-970` and `032-990`. |
| 033 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 033](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/033_Lights). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `033`, `033-100`, `033-110`, `033-120`, `033-150`, `033-200`, `033-210`, `033-220`, `033-230`, `033-240`, `033-250`, `033-260`, `033-270`, `033-280`, `033-290`, `033-300`, `033-310`, `033-320`, `033-330`, `033-400`, `033-410`, `033-420`, `033-430`, `033-440`, `033-450`, `033-460`, `033-470`, `033-500`, `033-510`, `033-910`, `033-920`, `033-930` and `033-950`. |
| 034 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 034](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/034_Navigation). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `034`, `034-100`, `034-110`, `034-130`, `034-150`, `034-200`, `034-230`, `034-250`, `034-260`, `034-270`, `034-300`, `034-310`, `034-320`, `034-400`, `034-410`, `034-420`, `034-430`, `034-440`, `034-500`, `034-510`, `034-520`, `034-530`, `034-560`, `034-600`, `034-610`, `034-700`, `034-710`, `034-720`, `034-910`, `034-920`, `034-930` and `034-950`. |
| 035 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 035](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/035_Oxygen). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `035`, `035-100`, `035-110`, `035-120`, `035-200`, `035-210`, `035-220`, `035-300`, `035-910` and `035-920`. |
| 036 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 036](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/036_Pneumatic). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `036`, `036-100`, `036-110`, `036-120`, `036-130`, `036-140`, `036-150`, `036-200`, `036-300`, `036-910`, `036-920`, `036-930` and `036-950`. |
| 037 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 037](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/037_Vacuum). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `037`, `037-100`, `037-200`, `037-300`, `037-910`, `037-920` and `037-930`. |
| 038 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `038`, `038-100`, `038-200`, `038-300`, `038-400`, `038-500` and `038-600`. |
| 039 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `039`, `039-200`, `039-300`, `039-400`, `039-500` and `039-600`. |
| 040 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `040`, `040-100`, `040-200`, `040-300`, `040-400` and `040-500`. |
| 041 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `041`, `041-100`, `041-200`, `041-300`, `041-400`, `041-500` and `041-600`. |
| 042 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 042](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/042_Integrated-Modular-Avionics) and the [register of master range 040–049](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `042-500`. |
| 043 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `043`, `043-100`, `043-200`, `043-300`, `043-400`, `043-500` and `043-600`. |
| 044 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 044](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/044_Cabin-Systems) and the [register of master range 040–049](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 045 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 045](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/045_Onboard-Maintenance-Systems) and the [register of master range 040–049](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 046 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 046](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/046_Information-Systems) and the [register of master range 040–049](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 047 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 047](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/047_Inerting-and-Protective-Atmospheres) and the [register of master range 040–049](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 048 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `048`, `048-100`, `048-200`, `048-500` and `048-600`. |
| 049 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 049](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/049_Auxiliary-Power-Module) and the [register of master range 040–049](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/040-049_Avionics-Information-Systems-and-APU/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 050 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 050](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/050_Cargo-and-Accessory-Compartments) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 051 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 051](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/051_Standard-Practices-Structures) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 052 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 052](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/052_Doors) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 053 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 053](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/053_Fuselage) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `053-000`, `053-010`, `053-020`, `053-030`, `053-040`, `053-100`, `053-110`, `053-120`, `053-130`, `053-140`, `053-150`, `053-160`, `053-200`, `053-210`, `053-220`, `053-230`, `053-240`, `053-250`, `053-260`, `053-300`, `053-310`, `053-320`, `053-330`, `053-340`, `053-400`, `053-410`, `053-420`, `053-430`, `053-440`, `053-450`, `053-500`, `053-510`, `053-520`, `053-530`, `053-540`, `053-550`, `053-560`, `053-600`, `053-610`, `053-620`, `053-630`, `053-640`, `053-650`, `053-660`, `053-670`, `053-680`, `053-700`, `053-710`, `053-720`, `053-730`, `053-740`, `053-750`, `053-760`, `053-800`, `053-810`, `053-820`, `053-830`, `053-840`, `053-850`, `053-860`, `053-870`, `053-880`, `053-910`, `053-920`, `053-930`, `053-940` and `053-950`. |
| 054 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 054](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/054_Nacelles-Pylons-and-Propulsion-Integration-Structures) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 055 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 055](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/055_Stabilizers) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 056 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 056](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/056_Windows) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 057 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 057](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/057_Wings) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 058 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 058](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/058_Advanced-and-Green-Structural-Systems) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 059 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 059](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/059_Programme-Structural-Interfaces) and the [register of master range 050–059](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. |
| 060 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 060](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/060_General-and-Range-Doctrine). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `060`, `060-100`, `060-200`, `060-300`, `060-400`, `060-500`, `060-600`, `060-700`, `060-800` and `060-900`. |
| 061 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 061](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/061_Powerplant-Installation-and-Nacelle-Integration). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `061`, `061-100`, `061-200`, `061-300`, `061-400`, `061-500`, `061-600`, `061-700`, `061-800` and `061-910`. |
| 062 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 062](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/062_Combustion-Machinery). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `062`, `062-100`, `062-200`, `062-300`, `062-400`, `062-500`, `062-600`, `062-700`, `062-800` and `062-910`. |
| 063 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 063](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/063_Combustion-Systems-for-Sustainable-Carriers). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `063`, `063-100`, `063-200`, `063-300`, `063-400`, `063-500`, `063-600`, `063-700`, `063-800` and `063-900`. |
| 064 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 064](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/064_Carrier-Delivery-Metering-and-Conditioning). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `064`, `064-100`, `064-200`, `064-300`, `064-400`, `064-500`, `064-600`, `064-700`, `064-800` and `064-910`. |
| 065 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 065](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/065_Engine-Air-and-Thermal-Management). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `065`, `065-100`, `065-200`, `065-300`, `065-400`, `065-500`, `065-600`, `065-700`, `065-800` and `065-900`. |
| 066 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 066](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/066_Control-Monitoring-and-Indicating). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `066`, `066-100`, `066-200`, `066-300`, `066-400`, `066-500`, `066-600`, `066-700`, `066-800` and `066-900`. |
| 067 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 067](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/067_Exhaust-Emissions-and-Contrail-Management). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `067`, `067-100`, `067-200`, `067-300`, `067-400`, `067-500`, `067-600`, `067-700`, `067-800` and `067-900`. |
| 068 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 068](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/068_Turbogenerators-and-Power-Offtakes). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `068`, `068-100`, `068-200`, `068-300`, `068-400`, `068-500`, `068-600`, `068-700`, `068-800` and `068-900`. |
| 069 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 069](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/069_Lubrication-Ignition-Starting-and-Accessories). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `069`, `069-100`, `069-200`, `069-300`, `069-400`, `069-500`, `069-600`, `069-700`, `069-800` and `069-900`. |
| 070 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 070](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/070_General-and-Range-Doctrine). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `070`, `070-100`, `070-200`, `070-300`, `070-400`, `070-500`, `070-600`, `070-700`, `070-800` and `070-900`. |
| 071 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 071](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/071_Propulsion-Architectures-and-Energy-Management). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `071`, `071-100`, `071-200`, `071-300`, `071-400`, `071-500`, `071-600`, `071-700`, `071-800` and `071-900`. |
| 072 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 072](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/072_Electric-Machines-for-Propulsion). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `072`, `072-100`, `072-200`, `072-300`, `072-400`, `072-500`, `072-600`, `072-700`, `072-800` and `072-900`. |
| 073 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 073](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/073_Power-Electronics-and-Conversion). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `073`, `073-100`, `073-200`, `073-300`, `073-400`, `073-500`, `073-600`, `073-700`, `073-800` and `073-900`. |
| 074 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 074](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/074_Propulsion-Energy-Storage-Systems). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `074`, `074-100`, `074-200`, `074-300`, `074-400`, `074-500`, `074-600`, `074-700`, `074-800` and `074-900`. |
| 075 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 075](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/075_Fuel-Cell-Electric-Powertrains). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `075`, `075-100`, `075-200`, `075-300`, `075-400`, `075-500`, `075-600`, `075-700`, `075-800` and `075-900`. |
| 076 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 076](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/076_Propulsion-Power-Distribution-and-Protection). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `076`, `076-100`, `076-200`, `076-300`, `076-400`, `076-500`, `076-600`, `076-700`, `076-800` and `076-900`. |
| 077 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 077](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/077_Electric-Propulsors-Installation-and-Distributed-Integration). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `077`, `077-100`, `077-110`, `077-200`, `077-210`, `077-220`, `077-230`, `077-300`, `077-400`, `077-500`, `077-520`, `077-530`, `077-600`, `077-610`, `077-700`, `077-710`, `077-720`, `077-800` and `077-900`. |
| 078 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 078](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/078_Thermal-Management-of-Electric-Propulsion). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `078`, `078-100`, `078-200`, `078-300`, `078-400`, `078-500`, `078-600`, `078-700`, `078-800` and `078-900`. |
| 079 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd` holds no more than the titles of this chapter: the [doctrine of chapter 079](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/070-079_Electric-and-Hybrid-Electric-Propulsion/079_High-Voltage-Safety-and-System-Evidence). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `079`, `079-100`, `079-200`, `079-300`, `079-400`, `079-500`, `079-600`, `079-700`, `079-800` and `079-900`. |
| 080 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 080](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/080_General-Doctrine-Maturity-and-Graduation) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `080-100`, `080-200`, `080-300`, `080-400`, `080-500`, `080-600`, `080-700`, `080-800` and `080-900`. |
| 081 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 081](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/081_Pressure-Gain-and-Detonation-Combustion) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `081-100`, `081-200`, `081-300`, `081-400`, `081-500`, `081-600`, `081-700`, `081-800` and `081-900`. |
| 082 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 082](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/082_High-Speed-Airbreathing-Propulsion) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `082-100`, `082-200`, `082-300`, `082-400`, `082-500`, `082-600`, `082-700`, `082-800` and `082-900`. |
| 083 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 083](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/083_Electroaerodynamic-and-Ionic-Propulsion) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `083-100`, `083-200`, `083-300`, `083-400`, `083-500`, `083-600`, `083-700`, `083-800` and `083-900`. |
| 084 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 084](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/084_Beamed-and-Remote-Energy-Propulsion) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `084-100`, `084-200`, `084-300`, `084-310`, `084-400`, `084-500`, `084-600`, `084-700`, `084-800` and `084-900`. |
| 085 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 085](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/085_Superconducting-and-Cryo-Electric-Propulsion) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `085-100`, `085-200`, `085-300`, `085-400`, `085-500`, `085-600`, `085-700`, `085-800` and `085-900`. |
| 086 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 086](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/086_Quantum-Enabled-Propulsion-Analysis-and-Design) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `086-100`, `086-200`, `086-300`, `086-400`, `086-500`, `086-600`, `086-700`, `086-800` and `086-900`. |
| 087 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 087](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/087_Quantum-Sensing-and-Control-for-Propulsion) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `087-100`, `087-200`, `087-300`, `087-400`, `087-500`, `087-600`, `087-700`, `087-800` and `087-900`. |
| 088 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 088](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/088_Quantum-Propulsion-Hypotheses) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `088-100`, `088-200`, `088-300`, `088-400`, `088-500`, `088-600`, `088-700`, `088-800` and `088-900`. |
| 089 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 089](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/089_Horizon-Scanning-and-Hypothesis-Register) and the [register of master range 080–089](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/080-089_Alternative-and-Quantum-Propulsion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `089-100`, `089-200`, `089-300`, `089-400`, `089-500`, `089-600`, `089-700`, `089-800` and `089-900`. |
| 090 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 090](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/090_General-and-Type-Architecture-Doctrine) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `090-100`, `090-200`, `090-210`, `090-220`, `090-230`, `090-240`, `090-300`, `090-400`, `090-500`, `090-600`, `090-700`, `090-800` and `090-900`. |
| 091 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 091](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/091_Blended-and-Hybrid-Wing-Body-Class) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `091-100`, `091-200`, `091-300`, `091-400`, `091-410`, `091-420`, `091-430`, `091-440`, `091-450`, `091-460`, `091-500`, `091-600`, `091-700`, `091-800`, `091-900` and `091-960`. |
| 092 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 092](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/092_Advanced-Tube-and-Wing-Class) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `092-100`, `092-110`, `092-200`, `092-300`, `092-400`, `092-410`, `092-420`, `092-430`, `092-440`, `092-450`, `092-460`, `092-500`, `092-600`, `092-700`, `092-800`, `092-900` and `092-960`. |
| 093 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 093](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/093_Regional-and-Commuter-Class) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `093-100`, `093-200`, `093-300`, `093-400`, `093-410`, `093-420`, `093-430`, `093-440`, `093-450`, `093-460`, `093-500`, `093-600`, `093-700`, `093-800`, `093-900` and `093-960`. |
| 094 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 094](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/094_Rotorcraft-and-Powered-Lift-Class) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `094-100`, `094-200`, `094-300`, `094-400`, `094-410`, `094-420`, `094-430`, `094-440`, `094-450`, `094-460`, `094-500`, `094-600`, `094-700`, `094-710`, `094-800`, `094-900` and `094-960`. |
| 095 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 095](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/095_Unmanned-and-Optionally-Piloted-Cargo-Class) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `095-100`, `095-200`, `095-300`, `095-400`, `095-410`, `095-420`, `095-430`, `095-440`, `095-450`, `095-460`, `095-500`, `095-600`, `095-700`, `095-800`, `095-900` and `095-960`. |
| 096 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 096](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/096_High-Speed-and-Supersonic-Transport-Class) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `096-100`, `096-200`, `096-300`, `096-400`, `096-410`, `096-420`, `096-430`, `096-440`, `096-450`, `096-460`, `096-500`, `096-600`, `096-700`, `096-800`, `096-900` and `096-960`. |
| 097 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 097](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/097_Stratospheric-Platform-and-HAPS-Class) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `097-100`, `097-200`, `097-300`, `097-400`, `097-410`, `097-420`, `097-430`, `097-440`, `097-450`, `097-460`, `097-500`, `097-600`, `097-700`, `097-800`, `097-900` and `097-960`. |
| 098 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 098](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/098_Family-Commonality-and-Derivative-Provisions) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `098-100`, `098-200`, `098-300`, `098-400`, `098-500`, `098-600`, `098-700`, `098-800` and `098-910`. |
| 099 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [doctrine of chapter 099](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/099_Expansion-Register-and-Class-Intake) and the [register of master range 090–099](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/README.md). [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for the general group, the closure group and the Delta. From the title and the place in the tree only: `099-100`, `099-200`, `099-300`, `099-400`, `099-500`, `099-600`, `099-700`, `099-800` and `099-900`. |

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-09 | First issue: the breakdown of the tree, and the definitions of chapter 021 as a pilot |
| 0.2.0 | 2026-12-09 | Definitions drafted for 95 of 95 chapters from the doctrine; section 4 gives the basis of each chapter and the definitions drawn from the title alone |
