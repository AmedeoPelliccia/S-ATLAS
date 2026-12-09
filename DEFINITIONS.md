---
document_id: SATLAS-DEF-001
title: "S-ATLAS — Breakdown and Definitions"
version: "0.1.0"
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
| 000 | | | General | |
| | 000-000 | | General Introduction | |
| | | 000-010 | Scope and Definitions | |
| | | 000-020 | Purpose and Mission | |
| | | 000-030 | Programme and Product Agnosticism | |
| | | 000-040 | How to Use This Architecture and Data Set | |
| | | 000-050 | Numbering and Structure Orientation | |
| | | 000-060 | Standards Alignment ATA iSpec 2200 | |
| | | 000-070 | Document Control and Configuration | |
| | | 000-080 | Traceability and Evidence Index | |
| | | 000-090 | SToST and Node README Templates | |
| | 000-100 | | Applicability and Effectivity Boundary | |
| | 000-200 | | Identification and Designation | |
| | 000-300 | | Vocabulary Units and Reference Frames | |
| | 000-400 | | Top Level Aircraft Requirements Template | |
| | | 000-410 | Safety Objectives | |
| | | 000-420 | Mission Payload and Cabin | |
| | | 000-430 | Range Reserves and Alternate | |
| | | 000-440 | Cruise Point and Block Time | |
| | | 000-450 | Field Performance and Airport Compatibility | |
| | | 000-460 | Energy Carrier and Ground Infrastructure | |
| | | 000-470 | Environmental Objectives and Well to Wake | |
| | | 000-480 | Certification Basis and Special Conditions | |
| | | 000-490 | Economics Operations and Maintenance | |
| | 000-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 000-980 | Delta | |

#### 3.1.2 Chapter [`001`](000-009_General-Information-and-Service/001_Maintenance-Policy/README.md) — Maintenance Policy

Table 3. Chapter 001 — Maintenance Policy

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 001 | | | Maintenance Policy | |
| | 001-000 | | Maintenance Policy General | |
| | 001-100 | | Maintenance Concept and Philosophy | |
| | 001-200 | | Maintenance Programme Structure MSG 3 | |
| | 001-300 | | Reliability and Condition Monitoring Policy | |
| | 001-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 001-980 | Delta | |

#### 3.1.3 Chapter [`002`](000-009_General-Information-and-Service/002_Operations/README.md) — Operations

Table 4. Chapter 002 — Operations

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 002 | | | Operations | |
| | 002-000 | | Operations Information General | |
| | 002-100 | | Operating Limitations General | |
| | | 002-110 | Scope and Definitions | |
| | | 002-120 | General Operating Limitations | |
| | | 002-130 | Environmental and Weather Limitations | |
| | | 002-140 | Traceability and Evidence Links | |
| | 002-200 | | Crew Roles and Responsibilities | |
| | 002-300 | | Operational Envelope and Mission Profiles | |
| | 002-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 002-980 | Delta | |

#### 3.1.4 Chapter [`003`](000-009_General-Information-and-Service/003_Support/README.md) — Support

Table 5. Chapter 003 — Support

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 003 | | | Support | |
| | 003-000 | | Support General | |
| | 003-100 | | Ground Support Equipment Interfaces General | |
| | 003-200 | | Maintenance and Support Facilities | |
| | 003-300 | | Safety Zones and Hazard Management General | |
| | 003-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 003-980 | Delta | |

#### 3.1.5 Chapter [`004`](000-009_General-Information-and-Service/004_Airworthiness-Limitations/README.md) — Airworthiness Limitations

Table 6. Chapter 004 — Airworthiness Limitations

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 004 | | | Airworthiness Limitations | |
| | 004-000 | | Airworthiness Limitations General ALS | |
| | 004-100 | | Structural Airworthiness Limitations | |
| | 004-200 | | Systems Airworthiness Limitations | |
| | 004-300 | | Certification Maintenance Requirements CMR | |
| | 004-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 004-980 | Delta | |

#### 3.1.6 Chapter [`005`](000-009_General-Information-and-Service/005_Time-Limits-and-Maintenance-Checks/README.md) — Time Limits and Maintenance Checks

Table 7. Chapter 005 — Time Limits and Maintenance Checks

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 005 | | | Time Limits and Maintenance Checks | |
| | 005-000 | | Time Limits General | |
| | 005-100 | | Time Limits and Life Limited Parts | |
| | 005-200 | | Scheduled Maintenance Checks | |
| | 005-500 | | Unscheduled and Conditional Inspections | |
| | 005-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 005-980 | Delta | |

#### 3.1.7 Chapter [`006`](000-009_General-Information-and-Service/006_Dimensions-and-Areas/README.md) — Dimensions and Areas

Table 8. Chapter 006 — Dimensions and Areas

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 006 | | | Dimensions and Areas | |
| | 006-000 | | Dimensions and Areas General | |
| | 006-100 | | Principal Dimensions | |
| | 006-200 | | Stations Zones and Major Areas | |
| | 006-300 | | Access Doors and Panels | |
| | 006-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 006-980 | Delta | |

#### 3.1.8 Chapter [`007`](000-009_General-Information-and-Service/007_Lifting-and-Shoring/README.md) — Lifting and Shoring

Table 9. Chapter 007 — Lifting and Shoring

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 007 | | | Lifting and Shoring | |
| | 007-000 | | Lifting and Shoring General | |
| | 007-100 | | Jacking Points and Procedures | |
| | 007-200 | | Shoring Points and Procedures | |
| | 007-500 | | Ground Stability and Wind Limits | |
| | 007-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 007-980 | Delta | |

#### 3.1.9 Chapter [`008`](000-009_General-Information-and-Service/008_Levelling-and-Weighing/README.md) — Levelling and Weighing

Table 10. Chapter 008 — Levelling and Weighing

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 008 | | | Levelling and Weighing | |
| | 008-000 | | Levelling and Weighing General | |
| | 008-100 | | Weighing and Balancing | |
| | 008-200 | | Levelling | |
| | 008-300 | | Weight and Balance Reference Data | |
| | 008-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 008-980 | Delta | |

#### 3.1.10 Chapter [`009`](000-009_General-Information-and-Service/009_Towing-and-Taxiing/README.md) — Towing and Taxiing

Table 11. Chapter 009 — Towing and Taxiing

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 009 | | | Towing and Taxiing | |
| | 009-000 | | Towing and Taxiing General | |
| | 009-100 | | Towing Procedures and Limits | |
| | 009-200 | | Taxiing Procedures and Limits | |
| | 009-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 009-980 | Delta | |

### 3.2 Master range [`010–019`](010-019_Ground-Handling-and-Servicing/README.md) — Ground Handling and Servicing

#### 3.2.1 Chapter [`010`](010-019_Ground-Handling-and-Servicing/010_Parking-Mooring-Storage-and-Return-to-Service/README.md) — Parking Mooring Storage and Return to Service

Table 12. Chapter 010 — Parking Mooring Storage and Return to Service

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 010 | | | Parking Mooring Storage and Return to Service | |
| | 010-000 | | General | |
| | 010-100 | | Parking and Storage | |
| | 010-200 | | Mooring | |
| | 010-300 | | Return to Service | |
| | 010-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 010-980 | Delta | |

#### 3.2.2 Chapter [`011`](010-019_Ground-Handling-and-Servicing/011_Placards-and-Markings/README.md) — Placards and Markings

Table 13. Chapter 011 — Placards and Markings

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 011 | | | Placards and Markings | |
| | 011-000 | | General | |
| | 011-100 | | Exterior Colour Schemes and Markings | |
| | 011-200 | | Exterior Placards and Markings | |
| | | 011-210 | Fuselage Placards | |
| | | 011-230 | Landing Gear Placards | |
| | | 011-250 | Wing Placards | |
| | | 011-260 | Propulsion Module and Pylon Placards | |
| | 011-300 | | Interior Placards | |
| | | 011-310 | Cockpit Placards and Markings | |
| | | 011-320 | Passenger Cabin Placards and Markings | |
| | | 011-330 | Cargo Compartment Placards and Markings | |
| | 011-600 | | Emergency and Rescue Markings | |
| | 011-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 011-980 | Delta | |

#### 3.2.3 Chapter [`012`](010-019_Ground-Handling-and-Servicing/012_Servicing/README.md) — Servicing

Table 14. Chapter 012 — Servicing

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 012 | | | Servicing | |
| | 012-000 | | General | |
| | 012-100 | | Replenishing | |
| | | 012-110 | Energy Carrier Servicing | |
| | | 012-120 | Hydraulic Servicing | |
| | | 012-130 | Lubricant and Thermal Fluid Servicing | |
| | | 012-140 | Water Waste Servicing | |
| | | 012-150 | Gaseous Servicing | |
| | 012-200 | | Scheduled Servicing | |
| | | 012-210 | Lubricating Servicing | |
| | | 012-220 | Cleaning Servicing | |
| | | 012-240 | Disinfect Servicing | |
| | | 012-250 | Airframe Servicing | |
| | 012-300 | | Unscheduled Servicing | |
| | | 012-310 | Cold Weather Servicing | |
| | 012-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 012-980 | Delta | |

#### 3.2.4 Chapter [`017`](010-019_Ground-Handling-and-Servicing/017_End-of-Life-Disassembly-and-Recycling/README.md) — End of Life Disassembly and Recycling

Table 15. Chapter 017 — End of Life Disassembly and Recycling

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 017 | | | End of Life Disassembly and Recycling | |
| | 017-000 | | General | |
| | 017-100 | | Disassembly Sequence and Safe State | |
| | 017-200 | | Energy Storage Removal and Disposition | |
| | 017-300 | | Material Separation and Recovery | |
| | 017-400 | | Hazardous Substance Handling | |
| | 017-500 | | Reuse and Second Life Pathways | |
| | 017-600 | | Recycling and Waste Routes | |
| | 017-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 017-980 | Delta | |

#### 3.2.5 Chapter [`018`](010-019_Ground-Handling-and-Servicing/018_Vibration-Noise-and-Community-Noise/README.md) — Vibration Noise and Community Noise

Table 16. Chapter 018 — Vibration Noise and Community Noise

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 018 | | | Vibration Noise and Community Noise | |
| | 018-000 | | General | |
| | 018-100 | | Airframe Vibration | |
| | 018-200 | | Propulsor and Drivetrain Vibration | |
| | 018-300 | | Interior Noise | |
| | 018-400 | | Exterior and Community Noise | |
| | 018-500 | | Noise Abatement Operating Provisions | |
| | 018-600 | | Measurement and Monitoring | |
| | 018-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 018-980 | Delta | |

### 3.3 Master range [`020–029`](020-029_Core-Aircraft-Systems/README.md) — Core Aircraft Systems

#### 3.3.1 Chapter [`020`](020-029_Core-Aircraft-Systems/020_Standard-Maintenance-Practices/README.md) — Standard Maintenance Practices

Table 17. Chapter 020 — Standard Maintenance Practices

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 020 | | | Standard Maintenance Practices | |
| | 020-000 | | General | |
| | 020-100 | | General Maintenance Practices | |
| | | 020-110 | Component Data | |
| | 020-200 | | Flight Controls Maintenance Practices | |
| | 020-300 | | Consumables | |
| | 020-400 | | Electrostatic Discharge and Static Grounding | |
| | 020-500 | | Installation Practices | |
| | | 020-510 | Clamping | |
| | | 020-520 | Electrical Connector Mating | |
| | | 020-530 | Assembly Practices | |
| | 020-600 | | Maintenance Practices | |
| | | 020-670 | Preventive Maintenance | |
| | 020-700 | | Tooling and Special Tools | |
| | | 020-710 | Tooling | |
| | 020-800 | | Electrical Wiring and Connector Practices | |
| | | 020-810 | Wire and Cable Identification | |
| | | 020-820 | Electrical Components Maintenance Practices | |
| | | 020-830 | Electrical Components Maintenance Practices Junction Modules | |
| | | 020-840 | Modular Plug Connector | |
| | | 020-850 | Soldering Procedures | |
| | | 020-860 | Harness Ties | |
| | | 020-870 | Harness and Electrical Connector Cleaning | |
| | | 020-880 | EWIS Components Inspections | |
| | 020-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 020-980 | Delta | |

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
| 022 | | | Auto Flight | |
| | 022-000 | | General | |
| | 022-100 | | Autopilot | |
| | | 022-110 | Flight Guidance and Control System | |
| | 022-200 | | Speed Attitude Correction | |
| | 022-300 | | Autothrust Power Management | |
| | | 022-310 | Autothrust Function | |
| | 022-400 | | System Monitor | |
| | 022-500 | | Aerodynamic Load Alleviating | |
| | 022-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 022-980 | Delta | |

#### 3.3.4 Chapter [`023`](020-029_Core-Aircraft-Systems/023_Communications/README.md) — Communications

Table 20. Chapter 023 — Communications

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 023 | | | Communications | |
| | 023-000 | | General | |
| | 023-100 | | Speech Communications | |
| | | 023-110 | HF Communication System | |
| | | 023-120 | VHF Communication System | |
| | | 023-140 | V UHF Communication System | |
| | | 023-150 | SATCOM System | |
| | 023-200 | | Data Transmission and Automatic Calling | |
| | | 023-210 | SELCAL | |
| | | 023-220 | Wireless Aircraft Data Link | |
| | | 023-230 | Wireless Gatelink System | |
| | | 023-240 | Communication Management Function | |
| | | 023-250 | CPDLC | |
| | 023-300 | | Passenger Address and Entertainment | |
| | 023-400 | | Interphone | |
| | 023-500 | | Audio Integrating | |
| | | 023-510 | Airborne Audio System | |
| | | 023-520 | Ramp Interphone | |
| | | 023-530 | Audio and Video Monitoring | |
| | 023-600 | | Static Discharging | |
| | | 023-610 | Static Dischargers | |
| | 023-700 | | Communication Antennas | |
| | | 023-710 | Communication Antennas | |
| | 023-800 | | Integrated Automatic Tuning | |
| | 023-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 023-980 | Delta | |

#### 3.3.5 Chapter [`024`](020-029_Core-Aircraft-Systems/024_Electrical-Power/README.md) — Electrical Power

Table 21. Chapter 024 — Electrical Power

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 024 | | | Electrical Power | |
| | 024-000 | | General | |
| | 024-100 | | Generator Drive | |
| | 024-200 | | Primary Power Generation | |
| | | 024-210 | Generation Source Drive and Conditioning | |
| | | 024-220 | Auxiliary Power Generation | |
| | | 024-230 | Emergency Backup Power | |
| | | 024-240 | Power Electronics Inversion | |
| | | 024-250 | AC Conversion | |
| | 024-300 | | DC Power Sourcing | |
| | | 024-310 | DC Rectification | |
| | | 024-330 | DC DC Conversion | |
| | | 024-360 | Aircraft Energy Storage | |
| | 024-400 | | External Ground Power | |
| | | 024-410 | External DC Power | |
| | | 024-420 | External AC Power | |
| | 024-500 | | AC Electrical Load Distribution | |
| | | 024-510 | AC Power Distribution | |
| | | 024-520 | AC Circuit Breakers | |
| | | 024-540 | AC Electrical Outlets | |
| | 024-600 | | DC Electrical Load Distribution | |
| | | 024-610 | DC Power Distribution | |
| | | 024-640 | DC Circuit Breakers | |
| | | 024-660 | DC Electrical Outlets | |
| | 024-700 | | Electrical Wiring Harnesses | |
| | | 024-710 | Multi System Harness 01 | |
| | | 024-720 | Multi System Harness 02 | |
| | | 024-730 | Wing Harness | |
| | 024-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 024-980 | Delta | |

#### 3.3.6 Chapter [`025`](020-029_Core-Aircraft-Systems/025_Equipment-Furnishings/README.md) — Equipment Furnishings

Table 22. Chapter 025 — Equipment Furnishings

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 025 | | | Equipment Furnishings | |
| | 025-000 | | General and Composite Material Practices | |
| | 025-100 | | Cockpit | |
| | | 025-110 | Cockpit Seats | |
| | | 025-120 | Cockpit Linings | |
| | | 025-130 | Cockpit Consoles | |
| | | 025-140 | Cockpit Floor Finishing | |
| | 025-200 | | Passenger Cabin | |
| | | 025-210 | Passenger Cabin Seats | |
| | | 025-220 | Passenger Cabin Ceiling | |
| | | 025-230 | Passenger Cabin Sidewall Panels | |
| | | 025-240 | Passenger Cabin Floor Finish | |
| | | 025-250 | Flight Attendant Panels | |
| | | 025-260 | Closets Wardrobes | |
| | | 025-270 | Partitions | |
| | | 025-280 | Racks and Consoles | |
| | | 025-290 | Cabin Tables | |
| | 025-300 | | Galleys | |
| | | 025-310 | Forward Galleys | |
| | | 025-340 | Aft Galleys | |
| | | 025-360 | Galley Electrical System | |
| | | 025-370 | Galley Inserts | |
| | | 025-380 | Bar | |
| | 025-400 | | Lavatories | |
| | | 025-410 | Forward Lavatories | |
| | | 025-420 | Aft Lavatories | |
| | | 025-430 | Toilet Unit | |
| | | 025-440 | Lavatory Door Assembly | |
| | | 025-450 | Lavatory Waste Disposal Door | |
| | | 025-460 | Lavatory Items | |
| | | 025-470 | Mid Lavatories | |
| | | 025-480 | VIP Lavatories | |
| | 025-500 | | Additional Compartments | |
| | | 025-510 | Doors Compartments | |
| | | 025-520 | Miscellaneous Compartment | |
| | | 025-530 | Aft Baggage Compartment | |
| | 025-600 | | Emergency | |
| | | 025-610 | ELT System | |
| | | 025-620 | Emergency Miscellaneous Equipment | |
| | | 025-630 | Portable ELT System | |
| | | 025-650 | Emergency Evacuation Slide System | |
| | | 025-660 | Life Rafts System | |
| | | 025-670 | Flight Attendant Demonstration Kit | |
| | 025-700 | | Accessory Compartments | |
| | 025-800 | | Insulation | |
| | | 025-810 | Cockpit and Passenger Cabin Insulation | |
| | | 025-820 | Sound Dampener System | |
| | | 025-830 | Noise Treatment Felt System | |
| | | 025-840 | Smoke Seal System | |
| | | 025-850 | Soft Blue Sound Dampener System | |
| | | 025-860 | Vibration Damper System | |
| | 025-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 025-980 | Delta | |

#### 3.3.7 Chapter [`026`](020-029_Core-Aircraft-Systems/026_Fire-Protection/README.md) — Fire Protection

Table 23. Chapter 026 — Fire Protection

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 026 | | | Fire Protection | |
| | 026-000 | | General | |
| | 026-100 | | Fire Smoke Detection | |
| | | 026-110 | Propulsion Module Fire Overheat Detection | |
| | | 026-120 | Auxiliary Power Module Fire Overheat Detection | |
| | | 026-130 | Passenger Cabin Smoke Detection | |
| | | 026-140 | Lavatory Smoke Detection | |
| | | 026-150 | Cargo Compartment Smoke Detection | |
| | | 026-160 | Recirculation Bay Smoke Detection | |
| | | 026-170 | Landing Gear Bay Fire Detection | |
| | | 026-180 | Electronic Equipment Rack Smoke Detection | |
| | 026-200 | | Fire Extinguishing | |
| | | 026-210 | Propulsion Module Fire Extinguishing | |
| | | 026-220 | Auxiliary Power Module Fire Extinguishing | |
| | | 026-230 | Cargo Compartment Fire Extinguishing | |
| | | 026-240 | Portable Fire Extinguishing | |
| | | 026-250 | Lavatory Auto Discharge Fire Extinguishing | |
| | | 026-260 | Monument Auto Discharge Fire Extinguishing | |
| | 026-300 | | Explosion Suppression | |
| | 026-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 026-980 | Delta | |

#### 3.3.8 Chapter [`027`](020-029_Core-Aircraft-Systems/027_Flight-Control/README.md) — Flight Control

Table 24. Chapter 027 — Flight Control

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 027 | | | Flight Control | |
| | 027-000 | | General | |
| | 027-100 | | Aileron | |
| | | 027-110 | Aileron Mechanical Components | |
| | | 027-120 | Aileron Powered Actuation | |
| | | 027-130 | Aileron Electrical System | |
| | | 027-140 | Aileron Trim | |
| | 027-200 | | Rudder | |
| | | 027-210 | Rudder Mechanical Components | |
| | | 027-220 | Rudder Powered Actuation | |
| | | 027-230 | Rudder Electrical System | |
| | | 027-240 | Rudder Trim | |
| | 027-300 | | Elevator | |
| | | 027-310 | Elevator Mechanical Components | |
| | | 027-320 | Elevator Powered Actuation | |
| | | 027-330 | Elevator Electrical System | |
| | 027-400 | | Horizontal Stabilizer | |
| | | 027-410 | Horizontal Stabilizer Mechanical Components | |
| | | 027-430 | Horizontal Stabilizer Electrical System | |
| | 027-500 | | Flap | |
| | | 027-510 | Flap Mechanical Drive Line | |
| | | 027-530 | Flap Electrical System | |
| | 027-600 | | Spoilers and Air Brakes | |
| | | 027-610 | Ground Spoiler Mechanical Components | |
| | | 027-620 | Ground Spoiler Powered Actuation | |
| | | 027-630 | Ground Spoiler Electrical System | |
| | | 027-640 | Multifunction Spoiler Mechanical Components | |
| | | 027-650 | Multifunction Spoiler Powered Actuation | |
| | | 027-660 | Multifunction Spoiler Electrical System | |
| | | 027-670 | Ventral Air Brake Mechanical Components | |
| | | 027-680 | Ventral Air Brake Powered Actuation | |
| | | 027-690 | Ventral Air Brake Electrical System | |
| | 027-700 | | Flight Control System Functions and Protection | |
| | | 027-710 | Flight Controls Electrical System | |
| | | 027-720 | Stall Warning and Protection | |
| | 027-800 | | Slat | |
| | | 027-810 | Slat Mechanical Components | |
| | | 027-830 | Slat Electrical System | |
| | 027-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 027-980 | Delta | |

#### 3.3.9 Chapter [`028`](020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/README.md) — Energy Carrier Storage and Distribution

Table 25. Chapter 028 — Energy Carrier Storage and Distribution

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 028 | | | Energy Carrier Storage and Distribution | |
| | 028-000 | | General | |
| | 028-100 | | Energy Carrier Storage | |
| | | 028-110 | Primary Storage Unit | |
| | | 028-120 | Storage Venting Conditioning | |
| | | 028-130 | Auxiliary Storage Unit | |
| | | 028-140 | Auxiliary Storage Venting Conditioning | |
| | | 028-150 | Energy Carrier Terminal Vent Path | |
| | 028-200 | | Energy Carrier Distribution | |
| | | 028-210 | Propulsion Feed Delivery | |
| | | 028-220 | Auxiliary Power Feed Delivery | |
| | | 028-230 | Pressure Replenishment | |
| | | 028-240 | Gravity Manual Replenishment | |
| | | 028-250 | Energy Pump Converter Wiring Connectors | |
| | | 028-260 | Energy Transfer and Balancing | |
| | 028-400 | | Energy Carrier Quantity and State Indication | |
| | | 028-410 | Electrical Quantity State Indication SoC | |
| | | 028-420 | Direct Level Indication | |
| | | 028-430 | Energy Carrier Temperature Indication | |
| | | 028-440 | Low Energy Level Warning | |
| | 028-600 | | Leak and Permeation Detection | |
| | 028-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 028-980 | Delta | |

#### 3.3.10 Chapter [`029`](020-029_Core-Aircraft-Systems/029_Actuation-and-Utility-Power/README.md) — Actuation and Utility Power

Table 26. Chapter 029 — Actuation and Utility Power

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 029 | | | Actuation and Utility Power | |
| | 029-000 | | General | |
| | 029-100 | | Main Power Generation | |
| | | 029-110 | Primary Power Systems | |
| | | 029-120 | Tertiary Power System | |
| | | 029-130 | Ground Service Connections | |
| | 029-300 | | Indicating | |
| | | 029-310 | Pressure State Indicating | |
| | | 029-320 | Quantity Indicating | |
| | | 029-330 | Temperature Indicating | |
| | 029-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 029-910 | Distributed Electric Actuation Power | |
| | | 029-920 | Distributed Electric Actuation and Utility Power | |
| | | 029-930 | Local EHA Hydraulic Loop | |
| | | 029-950 | Utility Actuation Electric Power | |
| | | 029-970 | Actuation Power Conditioning from HVDC | |
| | | 029-980 | Delta | |

### 3.4 Master range [`030–039`](030-039_Protection-and-Mechanical-Systems/README.md) — Protection and Mechanical Systems

#### 3.4.1 Chapter [`030`](030-039_Protection-and-Mechanical-Systems/030_Ice-and-Rain-Protection/README.md) — Ice and Rain Protection

Table 27. Chapter 030 — Ice and Rain Protection

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 030 | | | Ice and Rain Protection | |
| | 030-000 | | General | |
| | 030-100 | | Airfoil Anti Ice | |
| | | 030-110 | Wing Anti Ice Electrothermal | |
| | 030-200 | | Propulsion Module Inlet Anti Ice | |
| | | 030-210 | Propulsion Module Anti Ice Electric | |
| | 030-300 | | Pitot and Static | |
| | | 030-310 | Integrated Pitot Static AOA Sensor Heating | |
| | | 030-320 | Static Port Heating | |
| | | 030-330 | TAT Sensor Heating | |
| | 030-400 | | Windows Windshields and Doors | |
| | | 030-410 | Windshield Wiper | |
| | | 030-420 | Windshield Heating | |
| | | 030-430 | Passenger Door Heating | |
| | | 030-440 | EFVS Window Heating | |
| | 030-500 | | Antennas and Radomes | |
| | 030-600 | | Propellers and Rotors | |
| | 030-700 | | Water Waste Line Freeze Protection | |
| | | 030-710 | Potable Water Heating | |
| | | 030-720 | Grey Water Heating | |
| | | 030-730 | Recirculating WSP Valve Heating | |
| | | 030-740 | Vacuum Waste Heating | |
| | 030-800 | | Ice Detection | |
| | | 030-810 | Ice Detector | |
| | | 030-820 | Super Large Droplet Ice Detector | |
| | 030-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 030-910 | Electrothermal Anti Ice Power Architecture | |
| | | 030-920 | Bleedless Energy Integrated Ice Protection | |
| | | 030-930 | Waste Heat Anti Icing | |
| | | 030-950 | Bleedless Anti Ice Air Interface | |
| | | 030-970 | Integrated Ice Detection and Protection Control | |
| | | 030-980 | Delta | |

#### 3.4.2 Chapter [`031`](030-039_Protection-and-Mechanical-Systems/031_Indicating-and-Recording-Systems/README.md) — Indicating and Recording Systems

Table 28. Chapter 031 — Indicating and Recording Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 031 | | | Indicating and Recording Systems | |
| | 031-000 | | General | |
| | 031-100 | | Instrument and Control Panels | |
| | | 031-110 | Main Panel | |
| | | 031-120 | Glareshield Panel | |
| | | 031-130 | Lighting Panel | |
| | | 031-140 | Pedestal Panel | |
| | | 031-150 | Overhead Panel | |
| | | 031-160 | Circuit Breaker Panel | |
| | | 031-170 | Multifunction Panel | |
| | 031-200 | | Independent Instruments | |
| | | 031-210 | Clock | |
| | | 031-220 | Chronometer | |
| | 031-300 | | Recorders | |
| | | 031-310 | Digital Voice Data Recorder | |
| | | 031-320 | Quick Access Recorder | |
| | 031-400 | | Central Computers | |
| | | 031-410 | Modular Avionics Unit | |
| | | 031-420 | ASCB Bus | |
| | | 031-430 | General Purpose A429 Bus | |
| | 031-500 | | Central Warning | |
| | | 031-510 | Aural Warning | |
| | | 031-520 | Master Warning Caution | |
| | | 031-530 | Visual Warning Function CAS | |
| | 031-600 | | Central Display | |
| | | 031-610 | Displays | |
| | | 031-620 | Cursor Control | |
| | 031-700 | | Automatic Data Reporting Systems | |
| | 031-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 031-980 | Delta | |

#### 3.4.3 Chapter [`032`](030-039_Protection-and-Mechanical-Systems/032_Landing-Gear/README.md) — Landing Gear

Table 29. Chapter 032 — Landing Gear

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 032 | | | Landing Gear | |
| | 032-000 | | General Landing Gear | |
| | 032-100 | | Main Landing Gear and Doors | |
| | | 032-110 | Main Landing Gear Structure | |
| | | 032-120 | Main Landing Gear Doors | |
| | 032-200 | | Nose Landing Gear and Doors | |
| | | 032-210 | Nose Landing Gear Structure | |
| | | 032-220 | Nose Landing Gear Doors | |
| | 032-300 | | Extension and Retraction | |
| | | 032-310 | Main Gear Extension Retraction Electric EMA | |
| | | 032-320 | Nose Gear Extension Retraction Electric EMA | |
| | | 032-330 | Gear Extension Retraction Control | |
| | | 032-340 | Emergency Free Fall Extension | |
| | | 032-350 | Emergency Electrical Release | |
| | 032-400 | | Wheels and Brakes | |
| | | 032-410 | Main Brake Electric Brake by Wire | |
| | | 032-440 | Emergency Parking Brake Electric | |
| | | 032-470 | Brake Temperature Monitoring | |
| | | 032-490 | Wheels Brakes and Tyres | |
| | 032-500 | | Steering | |
| | | 032-520 | Steering Hydraulic System Electric | |
| | | 032-530 | Steering Electric Electronic Green Native Primary | |
| | 032-600 | | Position and Warning | |
| | | 032-610 | Landing Gear Indicating | |
| | | 032-620 | Air Ground Weight on Wheels | |
| | | 032-630 | Warning | |
| | 032-700 | | Supplementary Gear | |
| | 032-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 032-910 | Electric Gear Actuation Architecture | |
| | | 032-920 | Electric Landing Gear Actuation Braking and Taxi | |
| | | 032-930 | Electric Braking | |
| | | 032-950 | Electric Nose Wheel Steering Integration | |
| | | 032-970 | Gear and Brake Health Monitoring | |
| | | 032-980 | Delta | |
| | | 032-990 | Electric Taxi Drive | |

#### 3.4.4 Chapter [`033`](030-039_Protection-and-Mechanical-Systems/033_Lights/README.md) — Lights

Table 30. Chapter 033 — Lights

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 033 | | | Lights | |
| | 033-000 | | General Lights | |
| | 033-100 | | Flight Deck Lights | |
| | | 033-110 | Flight Deck Lights | |
| | | 033-120 | Instrument and Panel Lights | |
| | | 033-150 | Flood Storm Lights | |
| | 033-200 | | Passenger Cabin Lights | |
| | | 033-210 | Cabin Lights | |
| | | 033-220 | Airstair Lights | |
| | | 033-230 | Warning Signs | |
| | | 033-240 | Attendant Call Indicators | |
| | | 033-250 | Reading Lights | |
| | | 033-260 | Courtesy Lights | |
| | | 033-270 | Wardrobe Stowage Lights | |
| | | 033-280 | Lavatory Lights | |
| | | 033-290 | Galley Lights | |
| | 033-300 | | Cargo and Service Compartment Lights | |
| | | 033-310 | Cargo Compartment Lights | |
| | | 033-320 | Service Compartment Lights | |
| | | 033-330 | Baggage Compartment Lights | |
| | 033-400 | | External Lights | |
| | | 033-410 | Landing Lights | |
| | | 033-420 | Taxi Lights | |
| | | 033-430 | Navigation Lights | |
| | | 033-440 | Inspection Lights | |
| | | 033-450 | Red Beacon | |
| | | 033-460 | Logotype Lights | |
| | | 033-470 | Strobe Lights | |
| | 033-500 | | Emergency Lighting | |
| | | 033-510 | Flashlight | |
| | 033-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 033-910 | LED Native Lighting and Efficiency | |
| | | 033-920 | LED Native Lighting and Energy Management | |
| | | 033-930 | Lighting Electrical Load Management | |
| | | 033-950 | Energy Independent Emergency Egress Marking Photoluminescent | |
| | | 033-980 | Delta | |

#### 3.4.5 Chapter [`034`](030-039_Protection-and-Mechanical-Systems/034_Navigation/README.md) — Navigation

Table 31. Chapter 034 — Navigation

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 034 | | | Navigation | |
| | 034-000 | | General Navigation | |
| | 034-100 | | Flight Environment Data | |
| | | 034-110 | Integrated Electronic Standby System | |
| | | 034-130 | Integrated Pitot Static AOA System | |
| | | 034-150 | Air Data Computing ADC TAT | |
| | 034-200 | | Attitude and Direction | |
| | | 034-230 | Standby Compass | |
| | | 034-250 | Head Up Guidance System | |
| | | 034-260 | Inertial Reference System Micro IRU | |
| | | 034-270 | Enhanced Flight Vision System | |
| | 034-300 | | Landing and Taxiing Aids | |
| | | 034-310 | Radar Altimeter | |
| | | 034-320 | VHF Nav VOR LOC Marker Glide Slope | |
| | 034-400 | | Independent Position Determining | |
| | | 034-410 | EGPWS Windshear | |
| | | 034-420 | Weather Radar | |
| | | 034-430 | TCAS | |
| | | 034-440 | Lightning Sensor | |
| | 034-500 | | Dependent Position Determining | |
| | | 034-510 | DME | |
| | | 034-520 | Transponder | |
| | | 034-530 | ADF | |
| | | 034-560 | GPS | |
| | 034-600 | | Flight Management Computing | |
| | | 034-610 | Flight Management System | |
| | 034-700 | | Navigation Antennas and Radio Equipment Installation | |
| | | 034-710 | Navigation Antennas | |
| | | 034-720 | Modular Radio Cabinet MRC MMRC NIM | |
| | 034-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 034-910 | Energy Aware FMS Range Reserve from Energy State | |
| | | 034-920 | Energy Aware Navigation and Flight Management | |
| | | 034-930 | Energy Optimal Trajectory Optimization Green Routing | |
| | | 034-950 | Electric Taxi Navigation Guidance | |
| | | 034-980 | Delta | |

#### 3.4.6 Chapter [`035`](030-039_Protection-and-Mechanical-Systems/035_Oxygen/README.md) — Oxygen

Table 32. Chapter 035 — Oxygen

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 035 | | | Oxygen | |
| | 035-000 | | General Oxygen | |
| | 035-100 | | Crew Oxygen Cylinder Charging Valve Mask | |
| | | 035-110 | Crew Control Indicating | |
| | | 035-120 | Oxygen Cylinder Bay Ventilation | |
| | 035-200 | | Passenger Cabin Oxygen Chemical Generator Gaseous | |
| | | 035-210 | Passenger Control Indicating | |
| | | 035-220 | Passenger Gaseous Oxygen System | |
| | 035-300 | | Portable Oxygen Cylinder Mask PBE | |
| | 035-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 035-910 | Zonal Segregation from Cryogenic Carrier and High Voltage Zones | |
| | | 035-920 | Oxygen System Integration Safety | |
| | | 035-980 | Delta | |

#### 3.4.7 Chapter [`036`](030-039_Protection-and-Mechanical-Systems/036_Pneumatic/README.md) — Pneumatic

Table 33. Chapter 036 — Pneumatic

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 036 | | | Pneumatic | |
| | 036-000 | | General Pneumatic | |
| | 036-100 | | Air Bleed Distribution | |
| | | 036-110 | Engine Pneumatic Bleed System | |
| | | 036-120 | APU Pneumatic Bleed System | |
| | | 036-130 | Ground Air Supply HP | |
| | | 036-140 | Bleed Control Overpressure HPSOV | |
| | | 036-150 | Water Tank Pressurization | |
| | 036-200 | | Pneumatic Indicating Bleed Leak Detection | |
| | 036-300 | | Ozone Conversion | |
| | 036-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 036-910 | Bleedless Doctrine No Engine APU Bleed Offtake | |
| | | 036-920 | Bleedless Architecture and Function Migration | |
| | | 036-930 | Function Migration Map | |
| | | 036-950 | Residual Dedicated Pneumatic Provision | |
| | | 036-980 | Delta | |

#### 3.4.8 Chapter [`037`](030-039_Protection-and-Mechanical-Systems/037_Vacuum/README.md) — Vacuum

Table 34. Chapter 037 — Vacuum

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 037 | | | Vacuum | |
| | 037-000 | | General Vacuum | |
| | 037-100 | | Vacuum Source Engine Driven Pump | |
| | 037-200 | | Vacuum Distribution | |
| | 037-300 | | Vacuum Indicating | |
| | 037-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 037-910 | Electric Vacuum Source for Any Residual Need | |
| | | 037-920 | Electric Vacuum Provision | |
| | | 037-930 | Vacuum Waste Motive | |
| | | 037-980 | Delta | |

#### 3.4.9 Chapter [`038`](030-039_Protection-and-Mechanical-Systems/038_Water-and-Waste/README.md) — Water and Waste

Table 35. Chapter 038 — Water and Waste

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 038 | | | Water and Waste | |
| | 038-000 | | General | |
| | 038-100 | | Potable | |
| | 038-200 | | Wash | |
| | 038-300 | | Waste Disposal | |
| | 038-400 | | Air Supply | |
| | 038-500 | | Fuel Cell Product Water Recovery | |
| | 038-600 | | Quantity Indicating and Control | |
| | 038-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 038-980 | Delta | |

#### 3.4.10 Chapter [`039`](030-039_Protection-and-Mechanical-Systems/039_Electrical-and-Electronic-Panels-and-Multipurpose-Components/README.md) — Electrical and Electronic Panels and Multipurpose Components

Table 36. Chapter 039 — Electrical and Electronic Panels and Multipurpose Components

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 039 | | | Electrical and Electronic Panels and Multipurpose Components | |
| | 039-000 | | General | |
| | 039-200 | | Electrical and Electronic Equipment Racks | |
| | 039-300 | | Multipurpose Components | |
| | 039-400 | | Circuit Cards and Modules | |
| | 039-500 | | Installation and Cooling | |
| | 039-600 | | Identification and Configuration | |
| | 039-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 039-980 | Delta | |

### 3.5 Master range [`040–049`](040-049_Avionics-Information-Systems-and-APU/README.md) — Avionics Information Systems and APU

#### 3.5.1 Chapter [`040`](040-049_Avionics-Information-Systems-and-APU/040_Multisystem/README.md) — Multisystem

Table 37. Chapter 040 — Multisystem

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 040 | | | Multisystem | |
| | 040-000 | | General | |
| | 040-100 | | Multisystem Functions | |
| | 040-200 | | Cross System Interfaces | |
| | 040-300 | | Shared Resources and Computing | |
| | 040-400 | | System Integration and Coordination | |
| | 040-500 | | Failure Propagation and Isolation | |
| | 040-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 040-980 | Delta | |

#### 3.5.2 Chapter [`041`](040-049_Avionics-Information-Systems-and-APU/041_Mass-Balance-and-CG-Management/README.md) — Mass Balance and CG Management

Table 38. Chapter 041 — Mass Balance and CG Management

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 041 | | | Mass Balance and CG Management | |
| | 041-000 | | General | |
| | 041-100 | | Mass Properties Management | |
| | 041-200 | | Centre of Gravity Control | |
| | 041-300 | | Ballast and Trim Mass | |
| | 041-400 | | Energy Carrier Quantity and CG | |
| | 041-500 | | In Flight Transfer and Balance | |
| | 041-600 | | Indicating and Crew Interface | |
| | 041-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 041-980 | Delta | |

#### 3.5.3 Chapter [`042`](040-049_Avionics-Information-Systems-and-APU/042_Integrated-Modular-Avionics/README.md) — Integrated Modular Avionics

Table 39. Chapter 042 — Integrated Modular Avionics

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 042 | | | Integrated Modular Avionics | |
| | 042-000 | | General | |
| | 042-100 | | Core Processing Platform | |
| | | 042-110 | Scope and Definitions | |
| | | 042-120 | Processing Cabinets and Module Architecture | |
| | | 042-130 | Platform Core Software and Partitioning Kernel | |
| | | 042-140 | Platform Power Interfaces and Quality | |
| | | 042-150 | Thermal Dissipation and Equipment Cooling Interfaces | |
| | | 042-160 | Module Level Provisioning Installation and Growth | |
| | | 042-170 | Interfaces and Boundaries | |
| | | 042-180 | Evidence and Certification Data | |
| | 042-200 | | Avionics Data Network | |
| | | 042-210 | Scope and Definitions | |
| | | 042-220 | Network Architecture and Topology | |
| | | 042-230 | Deterministic Transport and Traffic Contracts | |
| | | 042-240 | Switches and Network Devices | |
| | | 042-250 | End Systems and Interface Points | |
| | | 042-260 | Network Configuration and Data Loading | |
| | | 042-270 | Time Distribution and Synchronization | |
| | | 042-280 | Interfaces and Boundaries | |
| | | 042-290 | Evidence and Certification Data | |
| | 042-300 | | Remote Interface and IO Concentration | |
| | | 042-310 | Scope and Definitions | |
| | | 042-320 | Remote Unit Architecture and Installation Zones | |
| | | 042-330 | Signal Acquisition Conditioning and Digitization | |
| | | 042-340 | IO Concentration and Publication | |
| | | 042-350 | Command Output and Effector Interfaces | |
| | | 042-360 | Configuration and Data Loading | |
| | | 042-370 | Built In Test and Health Reporting | |
| | | 042-380 | Interfaces and Boundaries | |
| | | 042-390 | Evidence and Certification Data | |
| | 042-400 | | Hosted Function Partitioning and Configuration | |
| | | 042-410 | Scope and Definitions | |
| | | 042-420 | Partition Allocation and Hosting Plan | |
| | | 042-430 | Resource Budgets and Guarantees | |
| | | 042-440 | Interference Protection and Multicore Usage Domain | |
| | | 042-450 | Configuration Data Set and Change Control | |
| | | 042-460 | Incremental Acceptance and Roles | |
| | | 042-470 | Machine Learning and Adaptive Hosted Functions | |
| | | 042-480 | Interfaces and Boundaries | |
| | | 042-490 | Evidence and Certification Data | |
| | 042-500 | | Interfaces and Boundaries | |
| | 042-600 | | Platform Health and Resource Management | |
| | | 042-610 | Scope and Definitions | |
| | | 042-620 | Health Monitoring Architecture | |
| | | 042-630 | Fault Detection Isolation and Containment | |
| | | 042-640 | Resource Monitoring and Margin Surveillance | |
| | | 042-650 | Degraded Modes and Reconfiguration | |
| | | 042-660 | Annunciation and Crew Interface Boundary | |
| | | 042-670 | Maintenance Reporting and Prognostics Boundary | |
| | | 042-690 | Evidence and Certification Data | |
| | 042-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 042-980 | Delta | |

#### 3.5.4 Chapter [`043`](040-049_Avionics-Information-Systems-and-APU/043_Aircraft-Energy-Management-System/README.md) — Aircraft Energy Management System

Table 40. Chapter 043 — Aircraft Energy Management System

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 043 | | | Aircraft Energy Management System | |
| | 043-000 | | General | |
| | 043-100 | | Energy Management Functions | |
| | 043-200 | | Source and Load Arbitration | |
| | 043-300 | | Mission Energy Planning | |
| | 043-400 | | Power Quality and Mode Management | |
| | 043-500 | | Crew and Auto Flight Interfaces | |
| | 043-600 | | Indicating and Recording | |
| | 043-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 043-980 | Delta | |

#### 3.5.5 Chapter [`044`](040-049_Avionics-Information-Systems-and-APU/044_Cabin-Systems/README.md) — Cabin Systems

Table 41. Chapter 044 — Cabin Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 044 | | | Cabin Systems | |
| | 044-000 | | General | |
| | 044-100 | | Cabin Core System | |
| | 044-200 | | Passenger Experience and Connectivity | |
| | 044-300 | | External Communication and Broadband | |
| | 044-400 | | Cabin Monitoring and Surveillance | |
| | 044-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 044-980 | Delta | |

#### 3.5.6 Chapter [`045`](040-049_Avionics-Information-Systems-and-APU/045_Onboard-Maintenance-Systems/README.md) — Onboard Maintenance Systems

Table 42. Chapter 045 — Onboard Maintenance Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 045 | | | Onboard Maintenance Systems | |
| | 045-000 | | General | |
| | 045-100 | | Central Maintenance Function | |
| | 045-200 | | Data Loading and Configuration Control | |
| | 045-300 | | Condition Monitoring and Prognostics | |
| | 045-400 | | Maintenance Data Interfaces and Reporting | |
| | 045-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 045-910 | Maintenance Data Governance | |
| | | 045-980 | Delta | |

#### 3.5.7 Chapter [`046`](040-049_Avionics-Information-Systems-and-APU/046_Information-Systems/README.md) — Information Systems

Table 43. Chapter 046 — Information Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 046 | | | Information Systems | |
| | 046-000 | | General | |
| | 046-100 | | Flight Deck Information Systems | |
| | 046-200 | | Air Ground Information Exchange | |
| | 046-300 | | Onboard Servers and Networks | |
| | 046-400 | | Passenger Cabin Information | |
| | 046-500 | | Security Domains and Gateways | |
| | 046-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 046-910 | Information Governance and Evidence | |
| | | 046-980 | Delta | |

#### 3.5.8 Chapter [`047`](040-049_Avionics-Information-Systems-and-APU/047_Inerting-and-Protective-Atmospheres/README.md) — Inerting and Protective Atmospheres

Table 44. Chapter 047 — Inerting and Protective Atmospheres

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 047 | | | Inerting and Protective Atmospheres | |
| | 047-000 | | General | |
| | 047-100 | | Inert Gas Generation | |
| | 047-200 | | Inert Gas Distribution | |
| | 047-300 | | Protected Volume Interfaces | |
| | 047-400 | | Atmosphere Monitoring and Indication | |
| | 047-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 047-910 | Inerting Management | |
| | | 047-980 | Delta | |

#### 3.5.9 Chapter [`048`](040-049_Avionics-Information-Systems-and-APU/048_In-flight-Environmental-Monitoring-and-Contrail-Mitigation/README.md) — In flight Environmental Monitoring and Contrail Mitigation

Table 45. Chapter 048 — In flight Environmental Monitoring and Contrail Mitigation

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 048 | | | In flight Environmental Monitoring and Contrail Mitigation | |
| | 048-000 | | General | |
| | 048-100 | | Atmospheric Sensing | |
| | 048-200 | | Contrail Prediction and Detection | |
| | 048-500 | | Data Recording and Downlink | |
| | 048-600 | | Crew and Auto Flight Interfaces | |
| | 048-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 048-980 | Delta | |

#### 3.5.10 Chapter [`049`](040-049_Avionics-Information-Systems-and-APU/049_Auxiliary-Power-Module/README.md) — Auxiliary Power Module

Table 46. Chapter 049 — Auxiliary Power Module

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 049 | | | Auxiliary Power Module | |
| | 049-000 | | General | |
| | 049-100 | | APM Power Unit | |
| | 049-200 | | APM Energy Feed | |
| | 049-300 | | APM Air and Exhaust | |
| | 049-400 | | APM Thermal Management | |
| | 049-500 | | APM Power Output and Conversion | |
| | 049-600 | | APM Controls | |
| | 049-700 | | APM Indicating | |
| | 049-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 049-980 | Delta | |

### 3.6 Master range [`050–059`](050-059_Primary-Structures-and-Programme-Interfaces/README.md) — Primary Structures and Programme Interfaces

#### 3.6.1 Chapter [`050`](050-059_Primary-Structures-and-Programme-Interfaces/050_Cargo-and-Accessory-Compartments/README.md) — Cargo and Accessory Compartments

Table 47. Chapter 050 — Cargo and Accessory Compartments

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 050 | | | Cargo and Accessory Compartments | |
| | 050-000 | | General | |
| | 050-100 | | Cargo Compartments | |
| | | 050-110 | Forward Cargo Compartment | |
| | | 050-120 | Aft Cargo Compartment | |
| | | 050-130 | Bulk and Special Compartments | |
| | 050-200 | | Cargo Loading and Restraint | |
| | | 050-210 | Loading and Retrieval Provisions | |
| | | 050-220 | Restraint Nets and Tie Downs | |
| | 050-300 | | Cargo Compartment Fittings | |
| | | 050-310 | Linings Ceilings and Floor Finishing | |
| | | 050-320 | Partitions and Spill Barriers | |
| | 050-500 | | Accessory Compartments | |
| | | 050-510 | Equipment Compartment Provisions | |
| | | 050-520 | APM Compartment Provisions | |
| | | 050-530 | Energy Carrier Bay Provisions | |
| | | 050-540 | Secure Stowage Provisions | |
| | 050-600 | | Compartment Insulation | |
| | | 050-610 | Thermal Acoustic Blankets | |
| | | 050-620 | Cryogenic Zone Insulation Interfaces | |
| | 050-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 050-980 | Delta | |

#### 3.6.2 Chapter [`051`](050-059_Primary-Structures-and-Programme-Interfaces/051_Standard-Practices-Structures/README.md) — Standard Practices Structures

Table 48. Chapter 051 — Standard Practices Structures

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 051 | | | Standard Practices Structures | |
| | 051-000 | | General | |
| | 051-100 | | Damage and Smoothness | |
| | | 051-110 | Damage Assessment and Classification | |
| | | 051-120 | Aerodynamic Smoothness | |
| | | 051-130 | Corrosion and Environmental Degradation | |
| | | 051-140 | Nondestructive Inspection Standards | |
| | 051-200 | | Processes and Treatments | |
| | | 051-210 | Surface Protection and Coatings | |
| | | 051-220 | Sealing and Adhesive Bonding Processes | |
| | | 051-230 | Additive and Advanced Manufacturing Processes | |
| | 051-300 | | Materials Standards | |
| | | 051-310 | Metallic Materials | |
| | | 051-320 | Composite and Thermoplastic Materials | |
| | | 051-330 | Cryogenic Compatible Materials and Sealants | |
| | | 051-340 | Material Circularity and Traceability | |
| | 051-400 | | Fastening and Joining Standards | |
| | | 051-410 | Fastener Standards | |
| | | 051-420 | Bonded Joint Standards | |
| | | 051-430 | Welded Joint Standards | |
| | 051-500 | | Standard Structural Design Elements | |
| | | 051-510 | Splice and Butt Joint Standards | |
| | | 051-520 | Cutout Reinforcement Standards | |
| | | 051-530 | Shear Tie and Clip Standards | |
| | | 051-540 | Lug and Fitting Standards | |
| | 051-600 | | Control Surface Balancing | |
| | 051-700 | | Standard Repairs | |
| | | 051-710 | Metallic Repair Standards | |
| | | 051-720 | Composite Repair Standards | |
| | 051-800 | | Electrical Bonding and Protection | |
| | | 051-810 | Bonding and Grounding Standards | |
| | | 051-820 | Lightning and EMI Protection Standards | |
| | 051-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 051-980 | Delta | |

#### 3.6.3 Chapter [`052`](050-059_Primary-Structures-and-Programme-Interfaces/052_Doors/README.md) — Doors

Table 49. Chapter 052 — Doors

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 052 | | | Doors | |
| | 052-000 | | General | |
| | | 052-010 | Door Classes Zoning and Doctrine | |
| | | 052-020 | Common Seals and Retainers | |
| | | 052-030 | Common Locking Pins and Ground Security | |
| | | 052-040 | Openability and Rescue Doctrine | |
| | 052-100 | | Passenger and Crew Doors | |
| | | 052-110 | Door Skin and Structure | |
| | | 052-120 | Hinge Support Arm and Guidance | |
| | | 052-130 | Latching Box Mechanisms and Fittings | |
| | | 052-140 | Vent Flaps and Residual Pressure Provisions | |
| | | 052-150 | Dampers Deflectors and Assist | |
| | | 052-160 | Emergency Opening and Power Assist | |
| | | 052-170 | Slide Interface Girt Bar and Evacuation Provisions | |
| | | 052-180 | Flight Deck Security Door | |
| | 052-200 | | Emergency Exits and Escape Hatches | |
| | | 052-210 | Hatch Skin and Structure | |
| | | 052-220 | Hatch Latching and Locks | |
| | | 052-230 | Hatch Seals | |
| | | 052-240 | Ice Breakers and Environmental Provisions | |
| | | 052-250 | Egress Path Structural Provisions | |
| | 052-300 | | Cargo Doors | |
| | | 052-310 | Cargo Door Structure | |
| | | 052-320 | Cargo Door Hinge and Support | |
| | | 052-330 | Cargo Latching Locking and Indication Provisions | |
| | | 052-340 | Cargo Door Actuation Provisions | |
| | | 052-350 | Cargo Door Seals and Environmental | |
| | 052-400 | | Service and Access Doors | |
| | | 052-410 | Service Door Classes | |
| | | 052-420 | Access Panel Doors and Quick Release | |
| | | 052-430 | Energy Service Access Doors | |
| | | 052-440 | Avionics and Equipment Bay Doors | |
| | 052-500 | | Integral Stairs and Boarding Provisions | |
| | | 052-510 | Airstair Structure | |
| | | 052-520 | Airstair Mechanism and Actuation | |
| | | 052-530 | Boarding Interface and Ground Autonomy Provisions | |
| | 052-600 | | Door Mechanisms Latching and Locking | |
| | | 052-610 | Latch and Lock Architectures | |
| | | 052-620 | Interlock and Safety Logic Provisions | |
| | | 052-630 | Manual and Powered Actuation Classes | |
| | | 052-640 | Mechanism Health and Rigging Provisions | |
| | 052-700 | | Door State Sensing Monitoring and Alerting Interfaces | |
| | | 052-710 | Position and Lock Sensing Provisions | |
| | | 052-720 | Warning Interface Provisions | |
| | | 052-730 | Cabin Pressure Interlock Interfaces | |
| | | 052-740 | Data and Maintenance Interfaces | |
| | 052-800 | | Door Seals Pressure Boundary and Environmental Interfaces | |
| | | 052-810 | Primary Pressure Seals | |
| | | 052-820 | Environmental Seals and Drainage | |
| | | 052-830 | Acoustic and Thermal Sealing | |
| | | 052-840 | Door Heating Interfaces | |
| | 052-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 052-910 | More Electric Door Actuation | |
| | | 052-920 | Lightweight and Thermoplastic Door Structures | |
| | | 052-930 | Energy Carrier Bay Door Systems | |
| | | 052-940 | Novel Egress Architectures for New Types | |
| | | 052-950 | Smart Door Sensing and Health | |
| | | 052-960 | Door Circularity and Disassembly | |
| | | 052-970 | Advanced and Sustainable Door Architectures | |
| | | 052-980 | Delta | |

#### 3.6.4 Chapter [`053`](050-059_Primary-Structures-and-Programme-Interfaces/053_Fuselage/README.md) — Fuselage

Table 50. Chapter 053 — Fuselage

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 053 | | | Fuselage | |
| | 053-000 | | General | |
| | | 053-010 | Fuselage General | |
| | | 053-020 | Fuselage Protective Films and Tapes | |
| | | 053-030 | Fuselage External Access Doors and Panels General | |
| | | 053-040 | Fuselage Drains | |
| | 053-100 | | Nose and Forward Fuselage Structure | |
| | | 053-110 | Forward Fuselage Zone General | |
| | | 053-120 | Nose Landing Gear Bay and Door Supports | |
| | | 053-130 | Forward Avionics Compartment Structure | |
| | | 053-140 | Radome and Diverters Attach Structure | |
| | | 053-150 | Forward Fuselage Direct Vision Window | |
| | | 053-160 | Forward Fuselage External Access Panels | |
| | 053-200 | | Center Fuselage Structure | |
| | | 053-210 | Center Fuselage Zone General | |
| | | 053-220 | Wing to Fuselage Fairing | |
| | | 053-230 | Main Landing Gear Wheelwell and Sealing | |
| | | 053-240 | Antenna Provisions and Reinforcements | |
| | | 053-250 | Middle Avionics Compartment Structure | |
| | | 053-260 | Center Fuselage External Access and Service Doors | |
| | 053-300 | | Aft Fuselage Structure | |
| | | 053-310 | Rear Fuselage Zone General | |
| | | 053-320 | Rear Fuselage Adjustable Rods | |
| | | 053-330 | Tail Bumper | |
| | | 053-340 | Rear Fuselage External Access Panels | |
| | 053-400 | | Tailcone and Auxiliary Power Module Structure | |
| | | 053-410 | Tailcone Zone General | |
| | | 053-420 | Auxiliary Power Module Mounts and Support Struts | |
| | | 053-430 | Auxiliary Power Module Firewall and Thermal Provisions | |
| | | 053-440 | Rudder Root Aft Fairing | |
| | | 053-450 | Tailcone External Access Panels | |
| | 053-500 | | Fuselage Skin Panels and Doublers | |
| | | 053-510 | Forward Fuselage Skin | |
| | | 053-520 | Center Fuselage I Skin | |
| | | 053-530 | Center Fuselage II Skin | |
| | | 053-540 | Center Fuselage III Skin | |
| | | 053-550 | Rear Fuselage Skin | |
| | | 053-560 | Tailcone Skin | |
| | 053-600 | | Frames Stringers and Longerons | |
| | | 053-610 | Forward Fuselage Frames Stringers and Structures | |
| | | 053-620 | Center Fuselage I Frames Stringers and Structures | |
| | | 053-630 | Center Fuselage II Frames Stringers and Structures | |
| | | 053-640 | Center Fuselage III Frames Stringers and Structures | |
| | | 053-650 | Rear Fuselage Frames Stringers and Structures | |
| | | 053-660 | Tailcone Frames Stringers and Structures | |
| | | 053-670 | Window Formers and Surrounding Structure | |
| | | 053-680 | Door Surrounding Structure | |
| | 053-700 | | Floor and Pressure Deck Structure | |
| | | 053-710 | Fuselage Floor Structure General | |
| | | 053-720 | Forward Fuselage Floor Structure | |
| | | 053-730 | Center Fuselage Floor Structure | |
| | | 053-740 | Rear Fuselage Floor Structure | |
| | | 053-750 | Floor Panels | |
| | | 053-760 | Seat Tracks | |
| | 053-800 | | Pressure Bulkheads and Major Attach Fittings | |
| | | 053-810 | Forward Pressure Bulkhead | |
| | | 053-820 | Rear Pressure Bulkhead | |
| | | 053-830 | Forward Fuselage Landing Gear Fittings | |
| | | 053-840 | Passenger and Service Door Frame Fittings and Plates | |
| | | 053-850 | Cargo and Baggage Door Frame Fittings and Plates | |
| | | 053-860 | Fuselage Plug Frame Fittings | |
| | | 053-870 | Rear Fuselage to Stabilizer Attach Fittings | |
| | | 053-880 | Door Sills | |
| | 053-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 053-910 | Energy Carrier Bay Structure | |
| | | 053-920 | Energy Carrier Crash Protection and Containment Interface | |
| | | 053-930 | Energy Carrier Mount and Attach Fittings | |
| | | 053-940 | Electric Energy Maintenance Compartment Structure | |
| | | 053-950 | Vacated Auxiliary Energy Carrier Tank Compartment Footprint | |
| | | 053-960 | Energy Carrier Structural Integration | |
| | | 053-980 | Delta | |

#### 3.6.5 Chapter [`054`](050-059_Primary-Structures-and-Programme-Interfaces/054_Nacelles-Pylons-and-Propulsion-Integration-Structures/README.md) — Nacelles Pylons and Propulsion Integration Structures

Table 51. Chapter 054 — Nacelles Pylons and Propulsion Integration Structures

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 054 | | | Nacelles Pylons and Propulsion Integration Structures | |
| | 054-000 | | General | |
| | | 054-010 | Installation Zoning and Configuration Classes | |
| | | 054-020 | Ownership and Interface Doctrine | |
| | | 054-030 | Access and Openability Doctrine | |
| | 054-100 | | Nacelle Structures | |
| | | 054-110 | Nacelle Barrel and Frame Structure | |
| | | 054-120 | Nacelle Skins and Acoustic Structure | |
| | | 054-130 | Nacelle Fitting and Equipment Provisions | |
| | | 054-140 | Nacelle Drain and Vent Structural Paths | |
| | 054-200 | | Pylons Mounts and Support Structures | |
| | | 054-210 | Pylon Primary Box Structure | |
| | | 054-220 | Mount Structures and Fittings | |
| | | 054-230 | Support Struts and Auxiliary Members | |
| | | 054-240 | Pylon to Airframe Interface Structure | |
| | | 054-250 | Pylon Systems Corridor Provisions | |
| | 054-300 | | Dorsal and Embedded Propulsion Integration | |
| | | 054-310 | Dorsal Support and Load Transfer Structure | |
| | | 054-320 | Dorsal Fairings and Blending Structure | |
| | | 054-330 | Embedded Inlet Structural Surrounds | |
| | | 054-340 | Embedded Exhaust Structural Surrounds | |
| | | 054-350 | Inter Propulsor and Multi Unit Integration Structure | |
| | 054-400 | | Inlet and Exhaust Structural Interfaces | |
| | | 054-410 | Inlet Lip and Duct Structure | |
| | | 054-420 | Exhaust Surround and Shield Structure | |
| | | 054-430 | Thrust Reverser Structural Interfaces | |
| | | 054-440 | Auxiliary Intake and Vent Structural Openings | |
| | 054-500 | | Attachments and Load Transfer Interfaces | |
| | | 054-510 | Primary Load Path Architecture | |
| | | 054-520 | Fuse Shear and Load Limiting Structure | |
| | | 054-530 | Interface Control to Receiving Structure | |
| | | 054-540 | Separation and Departure Considerations | |
| | 054-600 | | Fire Thermal and Acoustic Protection Structures | |
| | | 054-610 | Firewall Panels and Seals Structure | |
| | | 054-620 | Thermal Barrier and Insulation Structure | |
| | | 054-630 | Acoustic Treatment Structural Integration | |
| | | 054-640 | Drainage and Leak Management Structural Provisions | |
| | 054-700 | | Cowlings Fairings and Access Provisions | |
| | | 054-710 | Cowl Doors and Latching Structure | |
| | | 054-720 | Fixed Fairings and Panels | |
| | | 054-730 | Access Doors and Quick Access Provisions | |
| | | 054-740 | Surface Protection and Erosion Films | |
| | 054-800 | | Aerodynamic and Aeroelastic Integration | |
| | | 054-810 | Interference and Junction Shaping Structure | |
| | | 054-820 | Pylon Nacelle Aeroelastic Characteristics | |
| | | 054-830 | Vibration and Dynamic Environment Structure | |
| | 054-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 054-910 | Cryogenic and Gaseous Carrier Installation Structural Provisions | |
| | | 054-920 | Electric and Hybrid Installation Structural Provisions | |
| | | 054-930 | Distributed and Multi Propulsor Installation Structures | |
| | | 054-940 | Cryogenic and Superconducting Line Corridors | |
| | | 054-950 | Installation Circularity and Disassembly Provisions | |
| | | 054-960 | Sustainable Propulsion Installation Provisions | |
| | | 054-980 | Delta | |

#### 3.6.6 Chapter [`055`](050-059_Primary-Structures-and-Programme-Interfaces/055_Stabilizers/README.md) — Stabilizers

Table 52. Chapter 055 — Stabilizers

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 055 | | | Stabilizers | |
| | 055-000 | | General | |
| | | 055-010 | Surface Protection and Films | |
| | | 055-020 | Access Provisions | |
| | | 055-030 | Mass Balance and Trim Provisions | |
| | | 055-040 | Empennage Zoning and Reference Geometry | |
| | 055-100 | | Horizontal Stabilizer Structure | |
| | | 055-110 | Stabilizer Skins and Stiffened Panels | |
| | | 055-120 | Stabilizer Spars | |
| | | 055-130 | Stabilizer Ribs and Stringers | |
| | | 055-140 | Center Section Pivot and Screwjack Attach Structure | |
| | | 055-150 | Sliding Fairings and Trim Kinematic Interfaces | |
| | | 055-160 | Integral Volume Provisions | |
| | 055-200 | | Elevator Structures | |
| | | 055-210 | Elevator Skin and Structure | |
| | | 055-220 | Elevator Hinge and Actuator Fittings | |
| | | 055-230 | Stabilizer to Elevator Interfaces and Seals | |
| | | 055-240 | Elevator Fairings and Tips | |
| | | 055-250 | Elevator Balance Provisions | |
| | 055-300 | | Vertical Stabilizer Structure | |
| | | 055-310 | Fin Skins and Panels | |
| | | 055-320 | Fin Spars Ribs and Stringers | |
| | | 055-330 | Fin Root Attachment and Fittings | |
| | | 055-340 | Dorsal Fin and Fillet Structures | |
| | | 055-350 | Root and Aerodynamic Seals | |
| | 055-400 | | Rudder Structures | |
| | | 055-410 | Rudder Skin and Structure | |
| | | 055-420 | Rudder Hinge and Actuator Fittings | |
| | | 055-430 | Multi Panel Rudder Provisions | |
| | | 055-440 | Rudder Fairings and Tips | |
| | | 055-450 | Rudder Balance Provisions | |
| | 055-500 | | Leading Edges Tips and Fairings | |
| | | 055-510 | Fixed Leading Edge Structures | |
| | | 055-520 | LE Intake and Scoop Structural Surrounds | |
| | | 055-530 | Tip Structures and Fairings | |
| | | 055-540 | Ice Protection Integration Provisions | |
| | 055-600 | | Hinges Fittings and Attachments | |
| | | 055-610 | Hinge Line Architectures | |
| | | 055-620 | Actuator and Reaction Fittings | |
| | | 055-630 | Trim Pivot and Attach Structure | |
| | | 055-640 | Attachment to Receiving Structure | |
| | | 055-650 | Joints Splices and Fastening | |
| | 055-700 | | Empennage Systems Installation Provisions | |
| | | 055-710 | Harness Routing and Bonding Provisions | |
| | | 055-720 | Static Discharger Provisions | |
| | | 055-730 | Lights and Antenna Provisions | |
| | | 055-740 | Sensor Installation Provisions | |
| | 055-800 | | Aeroelastic Balance and Dynamic Characteristics | |
| | | 055-810 | Flutter and Aeroelastic Doctrine | |
| | | 055-820 | Surface Balance Doctrine | |
| | | 055-830 | Dynamic Environment and Buffet | |
| | 055-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 055-910 | All Movable and Reduced Tail Structures | |
| | | 055-920 | Morphing and Adaptive Empennage Structures | |
| | | 055-930 | Thermoplastic and Welded Empennage Structures | |
| | | 055-940 | Aft Propulsion Interaction Provisions | |
| | | 055-950 | Load Alleviation Structural Provisions | |
| | | 055-960 | Empennage Circularity and Disassembly | |
| | | 055-970 | Advanced and Sustainable Empennage Architectures | |
| | | 055-980 | Delta | |

#### 3.6.7 Chapter [`056`](050-059_Primary-Structures-and-Programme-Interfaces/056_Windows/README.md) — Windows

Table 53. Chapter 056 — Windows

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 056 | | | Windows | |
| | 056-000 | | General | |
| | | 056-010 | Transparency Classes and Doctrine | |
| | | 056-020 | Optical Requirements Doctrine | |
| | | 056-030 | Bird Strike and Impact Doctrine | |
| | | 056-040 | Window Zoning and Reference Conventions | |
| | 056-100 | | Flight Compartment Windows | |
| | | 056-110 | Windshield Panel Assemblies | |
| | | 056-120 | Direct Vision and Openable Window Assemblies | |
| | | 056-130 | Cockpit Side and Fixed Window Assemblies | |
| | | 056-140 | Flight Compartment Retention and Fail Safe Provisions | |
| | | 056-150 | Heated Element and Sensor Integration Provisions | |
| | 056-200 | | Passenger Cabin Windows | |
| | | 056-210 | Cabin Window Pane Assemblies | |
| | | 056-220 | Cabin Window Retainers and Clips | |
| | | 056-230 | Cabin Window Seals | |
| | | 056-240 | Reveal and Furnishing Interface Provisions | |
| | | 056-250 | Enlarged and Special Format Cabin Windows | |
| | 056-300 | | Door and Hatch Windows | |
| | | 056-310 | Passenger Door Window Assemblies | |
| | | 056-320 | Escape Hatch Window Assemblies | |
| | | 056-330 | Service and Cargo Door Viewing Ports | |
| | | 056-340 | Door Window Retention and Sealing | |
| | 056-400 | | Sensor and Special Apertures | |
| | | 056-410 | Vision System Window Assemblies | |
| | | 056-420 | Camera and Monitoring Apertures | |
| | | 056-430 | Instrument and Special Ports | |
| | | 056-440 | Aperture Environmental Protection | |
| | 056-500 | | Retention Seals and Pressure Boundary | |
| | | 056-510 | Retention System Architectures | |
| | | 056-520 | Pressure Boundary Sealing | |
| | | 056-530 | Interspace Venting and Misting Management | |
| | | 056-540 | Drainage and Environmental Sealing | |
| | 056-600 | | Transparency Materials and Optical Properties | |
| | | 056-610 | Glass and Glass Laminate Classes | |
| | | 056-620 | Acrylic and Polycarbonate Classes | |
| | | 056-630 | Interlayers and Bonding Systems | |
| | | 056-640 | Coatings Conductive and Hydrophobic | |
| | | 056-650 | Optical Quality and Aging Characteristics | |
| | 056-700 | | Environmental Protection and Heating Interfaces | |
| | | 056-710 | Heating and Demist Interface Provisions | |
| | | 056-720 | Rain Removal Interface Provisions | |
| | | 056-730 | Solar and UV Management | |
| | | 056-740 | Erosion and External Protection | |
| | 056-800 | | Monitoring Inspection and Health | |
| | | 056-810 | Transparency Damage Classes and Inspection | |
| | | 056-820 | Heater Element Monitoring Interfaces | |
| | | 056-830 | Health Data and Records | |
| | 056-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 056-910 | Electrochromic and Dimmable Window Systems | |
| | | 056-920 | Windowless and Virtual Window Provisions | |
| | | 056-930 | Advanced Lightweight Transparencies | |
| | | 056-940 | Thermal Performance Glazing | |
| | | 056-950 | Smart Sensing Transparencies | |
| | | 056-960 | Transparency Circularity and Disassembly | |
| | | 056-970 | Advanced and Sustainable Window Architectures | |
| | | 056-980 | Delta | |

#### 3.6.8 Chapter [`057`](050-059_Primary-Structures-and-Programme-Interfaces/057_Wings/README.md) — Wings

Table 54. Chapter 057 — Wings

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 057 | | | Wings | |
| | 057-000 | | General | |
| | | 057-010 | Wing Surface Protection and Films | |
| | | 057-020 | Wing Access Provisions | |
| | | 057-030 | Mass Balance and Trim Provisions | |
| | | 057-040 | Wing Zoning Stations and Reference Geometry | |
| | 057-100 | | Wing Root and Center Integration | |
| | | 057-110 | Root Skins and Panels | |
| | | 057-120 | Root Internal Structure | |
| | | 057-130 | Root Spar Terminations | |
| | | 057-140 | Root Ribs and Sealing Dams | |
| | | 057-150 | Wing to Body Attachment and Fairing Interfaces | |
| | 057-200 | | Wing Main Box | |
| | | 057-210 | Main Box Skins and Stiffened Panels | |
| | | 057-220 | Main Box Spars | |
| | | 057-230 | Main Box Ribs | |
| | | 057-240 | Stringers and Stiffeners | |
| | | 057-250 | Integral Volume Provisions | |
| | | 057-260 | Main Box Access Panels | |
| | 057-300 | | Outer Wing and Transitions | |
| | | 057-310 | Outer Wing Skins | |
| | | 057-320 | Outer Wing Spars and Ribs | |
| | | 057-330 | Landing Gear Support Fittings | |
| | | 057-340 | Span Transition and Kink Structure | |
| | 057-400 | | Wing Tips and Tip Devices | |
| | | 057-410 | Wing Tip Structure | |
| | | 057-420 | Winglet and Tip Device Structure | |
| | | 057-430 | Tip Device Leading Edges and Protection | |
| | | 057-440 | Tip Lighting and Antenna Fairings | |
| | | 057-450 | Folding and Adaptive Tip Provisions | |
| | 057-500 | | Leading Edge and LE Device Structures | |
| | | 057-510 | Fixed Leading Edge Structure | |
| | | 057-520 | Slat Structures | |
| | | 057-530 | LE Device Tracks Racks and Bearings | |
| | | 057-540 | LE Seals and Interfaces | |
| | | 057-550 | LE Systems Integration Provisions | |
| | 057-600 | | Trailing Edge and TE Device Structures | |
| | | 057-610 | Fixed Trailing Edge Structure and Seals | |
| | | 057-620 | Flap Structures | |
| | | 057-630 | Flap Tracks Carriages and Mechanism Structure | |
| | | 057-640 | Aileron and Spoiler Surface Structures | |
| | | 057-650 | TE Fairings and Track Fairings | |
| | 057-700 | | Attachments Joints and Fittings | |
| | | 057-710 | Major Attach Fittings | |
| | | 057-720 | Pylon and Propulsor Attach Provisions | |
| | | 057-730 | Control Surface Hinge and Actuator Fittings | |
| | | 057-740 | Strut and Brace Attachment Provisions | |
| | | 057-750 | Joints Splices and Fastening Architecture | |
| | 057-800 | | Wing Systems Installation Provisions | |
| | | 057-810 | Harness Routing and Bonding Provisions | |
| | | 057-820 | Energy Carrier Volume Boundary Provisions | |
| | | 057-830 | Ice Protection Integration Provisions | |
| | | 057-840 | Sensor and Light Installation Provisions | |
| | | 057-850 | Ground Point Jacking and Safety Provisions | |
| | 057-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 057-910 | High Aspect Ratio and Braced Wing Structures | |
| | | 057-920 | Laminar Flow Surface Structures | |
| | | 057-930 | Morphing and Adaptive Structures | |
| | | 057-940 | Thermoplastic and Welded Wing Structures | |
| | | 057-950 | Distributed Propulsion Structural Integration | |
| | | 057-960 | Structural Health Monitoring Integration | |
| | | 057-970 | Circularity Disassembly and Recycling Provisions | |
| | | 057-980 | Delta | |
| | | 057-990 | Novel Wing Architectures and Sustainable Technologies | |

#### 3.6.9 Chapter [`058`](050-059_Primary-Structures-and-Programme-Interfaces/058_Advanced-and-Green-Structural-Systems/README.md) — Advanced and Green Structural Systems

Table 55. Chapter 058 — Advanced and Green Structural Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 058 | | | Advanced and Green Structural Systems | |
| | 058-000 | | General and Chapter Doctrine | |
| | | 058-010 | Reason to Exist and Ownership Rule | |
| | | 058-020 | Router to Component Advanced Blocks | |
| | | 058-030 | Evidence Status and Graduation Discipline | |
| | | 058-040 | Terminology of Multifunctional Structures | |
| | 058-100 | | Multifunctional Structures Discipline | |
| | | 058-110 | Multifunction Classification and Doctrine | |
| | | 058-120 | Load and Function Interaction Principles | |
| | | 058-130 | Mass and Energy Accounting of Multifunction | |
| | | 058-140 | Verification Doctrine for Dual Role Structures | |
| | 058-200 | | Structural Energy Storage | |
| | | 058-210 | Structural Battery Application Architecture | |
| | | 058-220 | Load and Electrical Function Interaction | |
| | | 058-230 | Structural Storage Interfaces | |
| | | 058-240 | Structural Storage Evidence Doctrine | |
| | 058-300 | | Integrated Antenna and Sensor Structures | |
| | | 058-310 | Conformal Load Bearing Antenna Structures | |
| | | 058-320 | Embedded Sensor Network Structures | |
| | | 058-330 | Electromagnetic and Structural Co Design | |
| | | 058-340 | Integrated Aperture Evidence Doctrine | |
| | 058-400 | | Airframe Structural Health Architecture | |
| | | 058-410 | SHM Network Architecture | |
| | | 058-420 | SHM Data and Decision Doctrine | |
| | | 058-430 | SHM Certification Credit Doctrine | |
| | | 058-440 | SHM Evidence and Qualification | |
| | 058-500 | | Thermal and Environmental Multifunction Structures | |
| | | 058-510 | Heat Path Bearing Structures | |
| | | 058-520 | Integrated Insulation Structures | |
| | | 058-530 | Environmental Barrier Structures | |
| | | 058-540 | Thermal Structural Interaction Doctrine | |
| | 058-600 | | Bio Based and Recycled Structural Applications | |
| | | 058-610 | Bio Based Material Application Classes | |
| | | 058-620 | Recycled Fiber and Reclaimed Material Applications | |
| | | 058-630 | Qualification Doctrine for Variable Feedstock | |
| | | 058-640 | Application Traceability and Passport Content | |
| | 058-700 | | Circular Airframe Architecture | |
| | | 058-710 | Airframe Disassembly Architecture | |
| | | 058-720 | Material Identification and Flow Architecture | |
| | | 058-730 | Reuse Remanufacture and Recycle Doctrine | |
| | | 058-740 | Circularity Evidence and Passport Integration | |
| | 058-800 | | Certification Pathfinding for Novel Structural Technologies | |
| | | 058-810 | Pathfinding Doctrine and Scope | |
| | | 058-820 | Bonded and Jointless Primary Structure Paths | |
| | | 058-830 | Dual Role Structure Compliance Paths | |
| | | 058-840 | Monitored Structure Credit Paths | |
| | | 058-850 | Novel Process Structure Paths | |
| | 058-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 058-910 | Intake and Screening of Structural Concepts | |
| | | 058-920 | Registered Structural Concepts | |
| | | 058-930 | Graduation to Component Blocks | |
| | | 058-940 | Cross Band Structural Watch | |
| | | 058-950 | Structural Technology Watch and Graduation | |
| | | 058-980 | Delta | |

#### 3.6.10 Chapter [`059`](050-059_Primary-Structures-and-Programme-Interfaces/059_Programme-Structural-Interfaces/README.md) — Programme Structural Interfaces

Table 56. Chapter 059 — Programme Structural Interfaces

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 059 | | | Programme Structural Interfaces | |
| | 059-000 | | General and Layer Doctrine | |
| | | 059-010 | Layer Model and Ownership | |
| | | 059-020 | What May and May Not Live in the Taxonomy | |
| | | 059-030 | Terminology of Interfaces and Mapping | |
| | 059-100 | | Downstream Mapping Model | |
| | | 059-110 | Impact Study Interface | |
| | | 059-120 | Product Breakdown Interface | |
| | | 059-130 | Data Module Mapping Interface | |
| | | 059-140 | Thread Index Consumption | |
| | 059-200 | | Effectivity and Declaration Grammar | |
| | | 059-210 | Declaration Points and Granularity | |
| | | 059-220 | Effectivity Model References | |
| | | 059-230 | Instance Sizing and Delta Declarations | |
| | | 059-240 | Validation Rules for Declarations | |
| | 059-300 | | Downstream Interface Definition Schemas | |
| | | 059-310 | Interface Record Schema Class | |
| | | 059-320 | Address Reference Rules | |
| | | 059-330 | Evidence and Traceability Fields | |
| | | 059-340 | Schema Versioning and Compatibility | |
| | 059-400 | | Assembly and Station Convention Classes | |
| | | 059-410 | Station and Position Convention Classes | |
| | | 059-420 | Part Number Mapping Structure Classes | |
| | | 059-430 | Assembly Interface Declaration Classes | |
| | 059-500 | | Crosswalks and Legacy Mapping Doctrine | |
| | | 059-510 | Crosswalk Artifact Classes | |
| | | 059-520 | Legacy Chapter Mapping Rules | |
| | | 059-530 | Crosswalk Maintenance and Supersession | |
| | 059-600 | | Structural Evidence Interface | |
| | | 059-610 | Evidence Subject Interface Doctrine | |
| | | 059-620 | Passport Channel Interface | |
| | | 059-630 | Evidence Traceability Rules | |
| | 059-700 | | Change Propagation and Impact Doctrine | |
| | | 059-710 | Change Classes and Notification | |
| | | 059-720 | Downstream Impact Assessment Doctrine | |
| | | 059-730 | Supersession and Re Declaration Rules | |
| | 059-800 | | Interface Governance and Ratification | |
| | | 059-810 | Authority Layers and Roles | |
| | | 059-820 | Ratification Recording | |
| | | 059-830 | Dispute and Boundary Resolution Process | |
| | 059-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 059-910 | Machine Readable Artifact Classes | |
| | | 059-920 | Draft Requirements Generation | |
| | | 059-930 | Validation Tooling Classes | |
| | | 059-940 | Automation Evidence and Determinism | |
| | | 059-950 | Machine Readable Interfaces and Automation | |
| | | 059-980 | Delta | |

### 3.7 Master range [`060–069`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/README.md) — Sustainable Energy Carrier Combustion Propulsion

#### 3.7.1 Chapter [`060`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/060_General-and-Range-Doctrine/README.md) — General and Range Doctrine

Table 57. Chapter 060 — General and Range Doctrine

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 060 | | | General and Range Doctrine | |
| | 060-000 | | General Information | |
| | 060-100 | | Range Scope and Doctrine | |
| | 060-200 | | Sustainable Energy Carriers Overview | |
| | 060-300 | | Commonality and Product Line Principles | |
| | 060-400 | | Safety and Certification Framework | |
| | 060-500 | | Environmental Performance and Non CO2 Doctrine | |
| | 060-600 | | Interfaces to Aircraft Systems | |
| | 060-700 | | Standard Practices Powerplant | |
| | 060-800 | | Testing and Evidence Framework | |
| | 060-900 | | Glossary and Controlled Vocabulary | |
| | | 060-980 | Delta | |

#### 3.7.2 Chapter [`061`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/061_Powerplant-Installation-and-Nacelle-Integration/README.md) — Powerplant Installation and Nacelle Integration

Table 58. Chapter 061 — Powerplant Installation and Nacelle Integration

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 061 | | | Powerplant Installation and Nacelle Integration | |
| | 061-000 | | General Information | |
| | 061-100 | | Engine Mounting and Structural Interfaces | |
| | 061-200 | | Nacelle and Cowling Integration | |
| | 061-300 | | Firewalls and Zone Segregation | |
| | 061-400 | | Drains Vents and Leak Management | |
| | 061-500 | | Powerplant Build Up and Interchangeability | |
| | 061-600 | | Vibration Isolation and Dynamic Interfaces | |
| | 061-700 | | Access and Maintainability Provisions | |
| | 061-800 | | Installation Aerodynamics and Integration Effects | |
| | 061-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 061-910 | Ground Handling and Transport Interfaces | |
| | | 061-980 | Delta | |

#### 3.7.3 Chapter [`062`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/062_Combustion-Machinery/README.md) — Combustion Machinery

Table 59. Chapter 062 — Combustion Machinery

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 062 | | | Combustion Machinery | |
| | 062-000 | | General Information | |
| | 062-100 | | Compression Systems | |
| | 062-200 | | Turbine Systems | |
| | 062-300 | | Shafts Bearings and Rotordynamics | |
| | 062-400 | | Sealing Systems | |
| | 062-500 | | Rotor Integrity and Containment | |
| | 062-600 | | Materials and Coatings for Carrier Compatibility | |
| | 062-700 | | Clearance Control and Tip Management | |
| | 062-800 | | Reciprocating and Rotary Combustion Machines | |
| | 062-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 062-910 | Turbomachinery Health Characteristics | |
| | | 062-980 | Delta | |

#### 3.7.4 Chapter [`063`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/063_Combustion-Systems-for-Sustainable-Carriers/README.md) — Combustion Systems for Sustainable Carriers

Table 60. Chapter 063 — Combustion Systems for Sustainable Carriers

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 063 | | | Combustion Systems for Sustainable Carriers | |
| | 063-000 | | General Information | |
| | 063-100 | | Carrier Flexible Combustor Architectures | |
| | 063-200 | | Carbon Free Carrier Combustion Systems | |
| | 063-300 | | Drop in Liquid Carrier Combustion and Compatibility | |
| | 063-400 | | Injection Mixing and Flame Stabilization | |
| | 063-500 | | Emissions Formation and Control | |
| | 063-600 | | Combustion Dynamics and Instability Management | |
| | 063-700 | | Ignition and Relight Envelope | |
| | 063-800 | | Liner Cooling and Thermal Management | |
| | 063-900 | | Combustion Diagnostics and Evidence | |
| | | 063-980 | Delta | |

#### 3.7.5 Chapter [`064`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/064_Carrier-Delivery-Metering-and-Conditioning/README.md) — Carrier Delivery Metering and Conditioning

Table 61. Chapter 064 — Carrier Delivery Metering and Conditioning

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 064 | | | Carrier Delivery Metering and Conditioning | |
| | 064-000 | | General Information | |
| | 064-100 | | Aircraft Interface and Reception | |
| | 064-200 | | Engine Side Distribution and Manifolds | |
| | 064-300 | | Metering and Flow Control | |
| | 064-400 | | Thermal Conditioning and Heat Exchange | |
| | 064-500 | | Pumping and Pressurization | |
| | 064-600 | | Purge Inerting and Safe States | |
| | 064-700 | | Carrier Quality and Contamination Management | |
| | 064-800 | | Dual Carrier and Transition Operation | |
| | 064-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 064-910 | Delivery System Protection and Relief | |
| | | 064-980 | Delta | |

#### 3.7.6 Chapter [`065`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/065_Engine-Air-and-Thermal-Management/README.md) — Engine Air and Thermal Management

Table 62. Chapter 065 — Engine Air and Thermal Management

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 065 | | | Engine Air and Thermal Management | |
| | 065-000 | | General Information | |
| | 065-100 | | Secondary Air Systems | |
| | 065-200 | | Turbine Cooling Air | |
| | 065-300 | | Thermal Management Architecture | |
| | 065-400 | | Bleed and Bleedless Offtake Provisions | |
| | 065-500 | | Anti Ice Air Provisions | |
| | 065-600 | | Ventilation and Nacelle Cooling | |
| | 065-700 | | Heat Exchangers and Recuperation | |
| | 065-800 | | Active Thermal Control | |
| | 065-900 | | Thermal Evidence and Characterization | |
| | | 065-980 | Delta | |

#### 3.7.7 Chapter [`066`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/066_Control-Monitoring-and-Indicating/README.md) — Control Monitoring and Indicating

Table 63. Chapter 066 — Control Monitoring and Indicating

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 066 | | | Control Monitoring and Indicating | |
| | 066-000 | | General Information | |
| | 066-100 | | Control System Architecture | |
| | 066-200 | | Carrier Aware Control Laws | |
| | 066-300 | | Sensors and Instrumentation | |
| | 066-400 | | Actuation and Effectors | |
| | 066-500 | | Protection Functions and Limits | |
| | 066-600 | | Indicating and Crew Interface Data | |
| | 066-700 | | Health Monitoring and Diagnostics | |
| | 066-800 | | Software and Certification Aspects | |
| | 066-900 | | Control System Evidence | |
| | | 066-980 | Delta | |

#### 3.7.8 Chapter [`067`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/067_Exhaust-Emissions-and-Contrail-Management/README.md) — Exhaust Emissions and Contrail Management

Table 64. Chapter 067 — Exhaust Emissions and Contrail Management

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 067 | | | Exhaust Emissions and Contrail Management | |
| | 067-000 | | General Information | |
| | 067-100 | | Exhaust System and Nozzles | |
| | 067-200 | | Gaseous Emissions Characterization | |
| | 067-300 | | Particulate and nvPM | |
| | 067-400 | | Contrail Formation and Mitigation | |
| | 067-500 | | Water Vapour and Plume Behavior | |
| | 067-600 | | Propulsion Noise at Source | |
| | 067-700 | | Emissions Measurement and Instrumentation | |
| | 067-800 | | Thrust Reverser Provisions | |
| | 067-900 | | Environmental Evidence and Reporting | |
| | | 067-980 | Delta | |

#### 3.7.9 Chapter [`068`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/068_Turbogenerators-and-Power-Offtakes/README.md) — Turbogenerators and Power Offtakes

Table 65. Chapter 068 — Turbogenerators and Power Offtakes

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 068 | | | Turbogenerators and Power Offtakes | |
| | 068-000 | | General Information | |
| | 068-100 | | Turbogenerator Architectures | |
| | 068-200 | | Generator Integration and Cooling | |
| | 068-300 | | Mechanical Offtakes and Gearboxes | |
| | 068-400 | | Accessory Drives | |
| | 068-500 | | Power Quality at Machine Interface | |
| | 068-600 | | Transient Behavior and Load Response | |
| | 068-700 | | Turbogenerator Control Interface | |
| | 068-800 | | Hybrid Duty Cycles and Endurance | |
| | 068-900 | | Offtake Evidence and Characterization | |
| | | 068-980 | Delta | |

#### 3.7.10 Chapter [`069`](060-069_Sustainable-Energy-Carrier-Combustion-Propulsion/069_Lubrication-Ignition-Starting-and-Accessories/README.md) — Lubrication Ignition Starting and Accessories

Table 66. Chapter 069 — Lubrication Ignition Starting and Accessories

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 069 | | | Lubrication Ignition Starting and Accessories | |
| | 069-000 | | General Information | |
| | 069-100 | | Lubrication Systems | |
| | 069-200 | | Oil Thermal Management | |
| | 069-300 | | Ignition Systems | |
| | 069-400 | | Starting Systems | |
| | 069-500 | | Accessory Systems and Mounting | |
| | 069-600 | | Seals Buffering and Vent Systems | |
| | 069-700 | | Chip Detection and Debris Monitoring | |
| | 069-800 | | Servicing Points and Ground Interfaces | |
| | 069-900 | | Auxiliary Systems Evidence | |
| | | 069-980 | Delta | |

### 3.8 Master range [`070–079`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/README.md) — Electric Hybrid Electric Propulsion and Propulsors

#### 3.8.1 Chapter [`070`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/070_General-and-Range-Doctrine/README.md) — General and Range Doctrine

Table 67. Chapter 070 — General and Range Doctrine

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 070 | | | General and Range Doctrine | |
| | 070-000 | | General Information | |
| | 070-100 | | Range Scope and Doctrine | |
| | 070-200 | | Electric Propulsion Classes Overview | |
| | 070-300 | | Commonality and Modularity Principles | |
| | 070-400 | | Safety and Certification Framework | |
| | 070-500 | | Environmental Performance Doctrine | |
| | 070-600 | | Interfaces to Aircraft Systems | |
| | 070-700 | | Standard Practices Electric Propulsion | |
| | 070-800 | | Testing and Evidence Framework | |
| | 070-900 | | Glossary and Controlled Vocabulary | |
| | | 070-980 | Delta | |

#### 3.8.2 Chapter [`071`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/071_Propulsion-Architectures-and-Energy-Management/README.md) — Propulsion Architectures and Energy Management

Table 68. Chapter 071 — Propulsion Architectures and Energy Management

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 071 | | | Propulsion Architectures and Energy Management | |
| | 071-000 | | General Information | |
| | 071-100 | | Battery Electric Architectures | |
| | 071-200 | | Series Hybrid and Turboelectric Architectures | |
| | 071-300 | | Parallel and Mixed Hybrid Architectures | |
| | 071-400 | | Fuel Cell Hybrid Architectures | |
| | 071-500 | | Energy Management Strategies | |
| | 071-600 | | Power Allocation and Sizing | |
| | 071-700 | | Degraded Modes and Reversion | |
| | 071-800 | | Supervisory Control and Monitoring | |
| | 071-900 | | Architecture Evidence | |
| | | 071-980 | Delta | |

#### 3.8.3 Chapter [`072`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/072_Electric-Machines-for-Propulsion/README.md) — Electric Machines for Propulsion

Table 69. Chapter 072 — Electric Machines for Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 072 | | | Electric Machines for Propulsion | |
| | 072-000 | | General Information | |
| | 072-100 | | Machine Topologies | |
| | 072-200 | | Windings and Insulation Systems | |
| | 072-300 | | Magnetics and Materials | |
| | 072-400 | | Bearings and Mechanical Integration | |
| | 072-500 | | Machine Cooling Interfaces | |
| | 072-600 | | Machine Control Interfaces | |
| | 072-700 | | Generators for Hybrid Sets | |
| | 072-800 | | Advanced Machine Concepts | |
| | 072-900 | | Machine Evidence | |
| | | 072-980 | Delta | |

#### 3.8.4 Chapter [`073`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/073_Power-Electronics-and-Conversion/README.md) — Power Electronics and Conversion

Table 70. Chapter 073 — Power Electronics and Conversion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 073 | | | Power Electronics and Conversion | |
| | 073-000 | | General Information | |
| | 073-100 | | Inverter Architectures | |
| | 073-200 | | Converter and Rectifier Systems | |
| | 073-300 | | Switching Devices and Modules | |
| | 073-400 | | Gate Drive and Control | |
| | 073-500 | | EMI EMC and Filtering | |
| | 073-600 | | Power Electronics Cooling Interfaces | |
| | 073-700 | | Fault Behavior and Protection Coordination | |
| | 073-800 | | Altitude and Environmental Effects | |
| | 073-900 | | Power Electronics Evidence | |
| | | 073-980 | Delta | |

#### 3.8.5 Chapter [`074`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/074_Propulsion-Energy-Storage-Systems/README.md) — Propulsion Energy Storage Systems

Table 71. Chapter 074 — Propulsion Energy Storage Systems

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 074 | | | Propulsion Energy Storage Systems | |
| | 074-000 | | General Information | |
| | 074-100 | | Pack Architectures | |
| | 074-200 | | Battery Management Systems | |
| | 074-300 | | Thermal Runaway Containment | |
| | 074-400 | | Crashworthiness and Structural Integration | |
| | 074-500 | | Charging and Ground Energy Interfaces | |
| | 074-600 | | State Estimation and Health | |
| | 074-700 | | Storage Thermal Conditioning | |
| | 074-800 | | Alternative Storage Integration | |
| | 074-900 | | Storage Evidence | |
| | | 074-980 | Delta | |

#### 3.8.6 Chapter [`075`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/075_Fuel-Cell-Electric-Powertrains/README.md) — Fuel Cell Electric Powertrains

Table 72. Chapter 075 — Fuel Cell Electric Powertrains

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 075 | | | Fuel Cell Electric Powertrains | |
| | 075-000 | | General Information | |
| | 075-100 | | Stack Integration Architectures | |
| | 075-200 | | Balance of Plant Air Systems | |
| | 075-300 | | Balance of Plant Reactant Handling | |
| | 075-400 | | Water and Humidity Management | |
| | 075-500 | | Fuel Cell Thermal Integration | |
| | 075-600 | | Power Conditioning Interface | |
| | 075-700 | | Start Stop and Freeze Management | |
| | 075-800 | | Stack Health and Degradation | |
| | 075-900 | | Fuel Cell Powertrain Evidence | |
| | | 075-980 | Delta | |

#### 3.8.7 Chapter [`076`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/076_Propulsion-Power-Distribution-and-Protection/README.md) — Propulsion Power Distribution and Protection

Table 73. Chapter 076 — Propulsion Power Distribution and Protection

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 076 | | | Propulsion Power Distribution and Protection | |
| | 076-000 | | General Information | |
| | 076-100 | | HV Network Architectures | |
| | 076-200 | | Cables Connectors and Busbars | |
| | 076-300 | | Contactors and Switching | |
| | 076-400 | | Protection and Fault Isolation | |
| | 076-500 | | Insulation Coordination and Monitoring | |
| | 076-600 | | Grounding Bonding and Returns | |
| | 076-700 | | Interface to Aircraft Electrical Network | |
| | 076-800 | | Arc Fault Management | |
| | 076-900 | | Distribution Evidence | |
| | | 076-980 | Delta | |

#### 3.8.8 Chapter [`077`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/077_Propulsors-Installation-and-Distributed-Integration/README.md) — Propulsors Installation and Distributed Integration

Table 74. Chapter 077 — Propulsors Installation and Distributed Integration

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 077 | | | Propulsors Installation and Distributed Integration | |
| | 077-000 | | General Information | |
| | 077-100 | | Ducted Fan Propulsor Units | |
| | | 077-110 | Ducted Fans | |
| | 077-200 | | Open Propeller Units | |
| | | 077-210 | Propellers Pitch Change and Controlling | |
| | | 077-220 | Lift Rotors and Antitorque Rotors | |
| | | 077-230 | Open Rotors | |
| | 077-300 | | Distributed Propulsion Arrays | |
| | 077-400 | | Boundary Layer Ingestion Integration | |
| | 077-500 | | Propulsor Structural Installation | |
| | | 077-520 | Blade and Pylon Folding | |
| | | 077-530 | Propulsor Acoustic Characteristics | |
| | 077-600 | | Rotor and Propulsor Drives | |
| | | 077-610 | Rotor Drives Gearboxes and Rotor Brakes | |
| | 077-700 | | Propulsor Control and Pitch Systems | |
| | | 077-710 | Propulsor Indicating and Health | |
| | | 077-720 | Rotor Flight Control Cyclic and Collective Pitch | |
| | 077-800 | | Ice Protection Interfaces | |
| | 077-900 | | Propulsor Evidence | |
| | | 077-980 | Delta | |

#### 3.8.9 Chapter [`078`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/078_Thermal-Management-of-Electric-Propulsion/README.md) — Thermal Management of Electric Propulsion

Table 75. Chapter 078 — Thermal Management of Electric Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 078 | | | Thermal Management of Electric Propulsion | |
| | 078-000 | | General Information | |
| | 078-100 | | Thermal Architecture and Budgets | |
| | 078-200 | | Liquid Cooling Systems | |
| | 078-300 | | Air and Two Phase Cooling | |
| | 078-400 | | Cold Plates and Heat Exchangers | |
| | 078-500 | | Waste Heat Recovery and Reuse | |
| | 078-600 | | Cryogenic Thermal Synergies | |
| | 078-700 | | Thermal Control and Monitoring | |
| | 078-800 | | Extreme Ambient Operation | |
| | 078-900 | | Thermal Evidence | |
| | | 078-980 | Delta | |

#### 3.8.10 Chapter [`079`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/079_High-Voltage-Safety-and-System-Evidence/README.md) — High Voltage Safety and System Evidence

Table 76. Chapter 079 — High Voltage Safety and System Evidence

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 079 | | | High Voltage Safety and System Evidence | |
| | 079-000 | | General Information | |
| | 079-100 | | HV Safety Doctrine and Zones | |
| | 079-200 | | Interlocks and Safe Isolation | |
| | 079-300 | | Maintenance Safety Provisions | |
| | 079-400 | | Lightning and HIRF Aspects of HV Systems | |
| | 079-500 | | Failure Containment and Segregation | |
| | 079-600 | | Emergency Provisions and First Response | |
| | 079-700 | | System Level Verification Approach | |
| | 079-800 | | Integrated Test and Iron Bird Evidence | |
| | 079-900 | | Range Evidence Index | |
| | | 079-980 | Delta | |

### 3.9 Master range [`080–089`](080-089_Alternative-and-Quantum-Propulsion/README.md) — Alternative and Quantum Propulsion

#### 3.9.1 Chapter [`080`](080-089_Alternative-and-Quantum-Propulsion/080_General-Doctrine-Maturity-and-Graduation/README.md) — General Doctrine Maturity and Graduation

Table 77. Chapter 080 — General Doctrine Maturity and Graduation

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 080 | | | General Doctrine Maturity and Graduation | |
| | 080-000 | | General Information | |
| | 080-100 | | Range Scope and Doctrine | |
| | 080-200 | | Maturity Class Framework | |
| | 080-300 | | Evidence Requirements per Class | |
| | 080-400 | | Graduation Criteria and Process | |
| | 080-500 | | Claims Discipline and Epistemic Guardrails | |
| | 080-600 | | Safety and Certification Pathfinding | |
| | 080-700 | | Interfaces to Established Ranges | |
| | 080-800 | | Review and Reclassification Cycle | |
| | 080-900 | | Glossary and Controlled Vocabulary | |
| | | 080-980 | Delta | |

#### 3.9.2 Chapter [`081`](080-089_Alternative-and-Quantum-Propulsion/081_Pressure-Gain-and-Detonation-Combustion/README.md) — Pressure Gain and Detonation Combustion

Table 78. Chapter 081 — Pressure Gain and Detonation Combustion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 081 | | | Pressure Gain and Detonation Combustion | |
| | 081-000 | | General Information | |
| | 081-100 | | Rotating Detonation Concepts | |
| | 081-200 | | Pulse Detonation Concepts | |
| | 081-300 | | Pressure Gain Cycle Analysis | |
| | 081-400 | | Sustainable Carrier Detonation Behavior | |
| | 081-500 | | Injection and Mixing at Detonation Timescales | |
| | 081-600 | | Thermal and Structural Challenges | |
| | 081-700 | | Instrumentation and Diagnostics | |
| | 081-800 | | Integration Pathways to Turbomachinery | |
| | 081-900 | | Evidence Status and Graduation Tracking | |
| | | 081-980 | Delta | |

#### 3.9.3 Chapter [`082`](080-089_Alternative-and-Quantum-Propulsion/082_High-Speed-Airbreathing-Propulsion/README.md) — High Speed Airbreathing Propulsion

Table 79. Chapter 082 — High Speed Airbreathing Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 082 | | | High Speed Airbreathing Propulsion | |
| | 082-000 | | General Information | |
| | 082-100 | | Ramjet Concepts for Sustainable Carriers | |
| | 082-200 | | Scramjet Concepts | |
| | 082-300 | | Combined Cycle Architectures | |
| | 082-400 | | Carbon Free Carrier High Speed Combustion | |
| | 082-500 | | Thermal Management at High Speed | |
| | 082-600 | | Materials and Structures Interfaces | |
| | 082-700 | | Vehicle Integration Considerations | |
| | 082-800 | | Test Infrastructure and Evidence | |
| | 082-900 | | Evidence Status and Graduation Tracking | |
| | | 082-980 | Delta | |

#### 3.9.4 Chapter [`083`](080-089_Alternative-and-Quantum-Propulsion/083_Electroaerodynamic-and-Ionic-Propulsion/README.md) — Electroaerodynamic and Ionic Propulsion

Table 80. Chapter 083 — Electroaerodynamic and Ionic Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 083 | | | Electroaerodynamic and Ionic Propulsion | |
| | 083-000 | | General Information | |
| | 083-100 | | EAD Physics and Thrust Generation | |
| | 083-200 | | Electrode and Emitter Architectures | |
| | 083-300 | | High Voltage Generation Interfaces | |
| | 083-400 | | Atmospheric and Environmental Effects | |
| | 083-500 | | Scaling Laws and Limits | |
| | 083-600 | | Ozone and Emissions Considerations | |
| | 083-700 | | Control and Modulation | |
| | 083-800 | | Demonstrations and Flight Evidence | |
| | 083-900 | | Evidence Status and Graduation Tracking | |
| | | 083-980 | Delta | |

#### 3.9.5 Chapter [`084`](080-089_Alternative-and-Quantum-Propulsion/084_Beamed-and-Remote-Energy-Propulsion/README.md) — Beamed and Remote Energy Propulsion

Table 81. Chapter 084 — Beamed and Remote Energy Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 084 | | | Beamed and Remote Energy Propulsion | |
| | 084-000 | | General Information | |
| | 084-100 | | Laser Power Beaming Concepts | |
| | 084-200 | | Microwave Power Beaming Concepts | |
| | 084-300 | | Onboard Reception and Conversion | |
| | | 084-310 | Photovoltaic and Ambient Energy Harvesting | |
| | 084-400 | | Beam Safety and Airspace Considerations | |
| | 084-500 | | Ground Infrastructure Interfaces | |
| | 084-600 | | Pointing Tracking and Link Management | |
| | 084-700 | | Atmospheric Propagation Effects | |
| | 084-800 | | Demonstrations and Evidence | |
| | 084-900 | | Evidence Status and Graduation Tracking | |
| | | 084-980 | Delta | |

#### 3.9.6 Chapter [`085`](080-089_Alternative-and-Quantum-Propulsion/085_Superconducting-and-Cryo-Electric-Propulsion/README.md) — Superconducting and Cryo Electric Propulsion

Table 82. Chapter 085 — Superconducting and Cryo Electric Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 085 | | | Superconducting and Cryo Electric Propulsion | |
| | 085-000 | | General Information | |
| | 085-100 | | Superconducting Machine Concepts | |
| | 085-200 | | Cryogenic Power Transmission | |
| | 085-300 | | Cryocooler and Thermal Architecture | |
| | 085-400 | | Quench Detection and Protection | |
| | 085-500 | | HTS Materials and Conductors | |
| | 085-600 | | Weight and Efficiency Scaling | |
| | 085-700 | | Integration with Cryogenic Carrier Systems | |
| | 085-800 | | Demonstrators and Evidence | |
| | 085-900 | | Evidence Status and Graduation Tracking | |
| | | 085-980 | Delta | |

#### 3.9.7 Chapter [`086`](080-089_Alternative-and-Quantum-Propulsion/086_Quantum-Enabled-Propulsion-Analysis-and-Design/README.md) — Quantum Enabled Propulsion Analysis and Design

Table 83. Chapter 086 — Quantum Enabled Propulsion Analysis and Design

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 086 | | | Quantum Enabled Propulsion Analysis and Design | |
| | 086-000 | | General Information | |
| | 086-100 | | Quantum Chemistry for Combustion and Carriers | |
| | 086-200 | | Quantum Approaches to Flow Simulation | |
| | 086-300 | | Materials Discovery Support | |
| | 086-400 | | Optimization of Propulsion Architectures | |
| | 086-500 | | Hybrid Classical Quantum Workflows | |
| | 086-600 | | Verification and Trust of Quantum Results | |
| | 086-700 | | Toolchain and Access Models | |
| | 086-800 | | Case Studies and Benchmarks | |
| | 086-900 | | Evidence Status and Utility Assessment | |
| | | 086-980 | Delta | |

#### 3.9.8 Chapter [`087`](080-089_Alternative-and-Quantum-Propulsion/087_Quantum-Sensing-and-Control-for-Propulsion/README.md) — Quantum Sensing and Control for Propulsion

Table 84. Chapter 087 — Quantum Sensing and Control for Propulsion

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 087 | | | Quantum Sensing and Control for Propulsion | |
| | 087-000 | | General Information | |
| | 087-100 | | Quantum Inertial and Timing for Propulsion Control | |
| | 087-200 | | Quantum Magnetometry Applications | |
| | 087-300 | | Quantum Enhanced Combustion Diagnostics | |
| | 087-400 | | Cryogenic Co Location Synergies | |
| | 087-500 | | Integration with Control Systems | |
| | 087-600 | | Environmental Robustness | |
| | 087-700 | | Certification Considerations for Quantum Sensors | |
| | 087-800 | | Demonstrations and Evidence | |
| | 087-900 | | Evidence Status and Utility Assessment | |
| | | 087-980 | Delta | |

#### 3.9.9 Chapter [`088`](080-089_Alternative-and-Quantum-Propulsion/088_Quantum-Propulsion-Hypotheses/README.md) — Quantum Propulsion Hypotheses

Table 85. Chapter 088 — Quantum Propulsion Hypotheses

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 088 | | | Quantum Propulsion Hypotheses | |
| | 088-000 | | General Information | |
| | 088-100 | | Hypothesis Classes and Taxonomy | |
| | 088-200 | | Physical Consistency Requirements | |
| | 088-300 | | Falsifiability and Test Criteria | |
| | 088-400 | | Known Claims Review Discipline | |
| | 088-500 | | Energy and Momentum Accounting Requirements | |
| | 088-600 | | Prohibited Claims and Guardrails | |
| | 088-700 | | Literature and Watch Register | |
| | 088-800 | | Evaluation Protocol | |
| | 088-900 | | Status Register | |
| | | 088-980 | Delta | |

#### 3.9.10 Chapter [`089`](080-089_Alternative-and-Quantum-Propulsion/089_Horizon-Scanning-and-Hypothesis-Register/README.md) — Horizon Scanning and Hypothesis Register

Table 86. Chapter 089 — Horizon Scanning and Hypothesis Register

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 089 | | | Horizon Scanning and Hypothesis Register | |
| | 089-000 | | General Information | |
| | 089-100 | | Intake and Screening Process | |
| | 089-200 | | Classification into Maturity Classes | |
| | 089-300 | | Registered Concepts Catalog | |
| | 089-400 | | Nuclear Propulsion Considerations | |
| | 089-500 | | Magnetohydrodynamic and Plasma Concepts | |
| | 089-600 | | Bio Inspired and Unconventional Concepts | |
| | 089-700 | | Cross Band Technology Watch | |
| | 089-800 | | Periodic Review and Reporting | |
| | 089-900 | | Register Evidence and Index | |
| | | 089-980 | Delta | |

### 3.10 Master range [`090–099`](090-099_Type-Specific-Architectures-and-Expansion/README.md) — Type Specific Architectures and Expansion

#### 3.10.1 Chapter [`090`](090-099_Type-Specific-Architectures-and-Expansion/090_General-and-Type-Architecture-Doctrine/README.md) — General and Type Architecture Doctrine

Table 87. Chapter 090 — General and Type Architecture Doctrine

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 090 | | | General and Type Architecture Doctrine | |
| | 090-000 | | General Information | |
| | 090-100 | | Range Scope and Non Duplication Doctrine | |
| | 090-200 | | Type Chapter Structure and Uniform Template | |
| | | 090-210 | Single Class Axis Rule | |
| | | 090-220 | Energy Architecture Subdivision Grammar | |
| | | 090-230 | Declared Attributes Crew and Autonomy | |
| | | 090-240 | Plausibility Evidence Rule | |
| | 090-300 | | Provisions and Constraints Grammar | |
| | 090-400 | | Relationship to Functional Ranges | |
| | 090-500 | | Relationship to Downstream Mapping Layers | |
| | 090-600 | | Cross Class Comparison Framework | |
| | 090-700 | | Safety and Certification Doctrine for Novel Types | |
| | 090-800 | | Evidence Framework | |
| | 090-900 | | Glossary and Controlled Vocabulary | |
| | | 090-980 | Delta | |

#### 3.10.2 Chapter [`091`](090-099_Type-Specific-Architectures-and-Expansion/091_Blended-and-Hybrid-Wing-Body-Class/README.md) — Blended and Hybrid Wing Body Class

Table 88. Chapter 091 — Blended and Hybrid Wing Body Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 091 | | | Blended and Hybrid Wing Body Class | |
| | 091-000 | | General Information | |
| | 091-100 | | Class Definition and Variants | |
| | 091-200 | | Configuration Geometry and Layout Provisions | |
| | 091-300 | | Structural Integration Constraints | |
| | 091-400 | | Propulsion Integration Constraints | |
| | | 091-410 | Electrochemical Storage Electric | |
| | | 091-420 | Electrochemical Conversion Electric | |
| | | 091-430 | Hybrid Electric | |
| | | 091-440 | Thermal Liquid Energy Carrier | |
| | | 091-450 | Thermal Cryogenic Energy Carrier | |
| | | 091-460 | Alternative and Emerging Propulsion | |
| | 091-500 | | Systems Integration Constraints | |
| | 091-600 | | Cabin Payload and Evacuation Provisions | |
| | 091-700 | | Ground Operations and Airport Compatibility | |
| | 091-800 | | Certification Basis Considerations | |
| | 091-900 | | Class Evidence and Reference Configurations | |
| | | 091-960 | Class Plausibility Evidence | |
| | | 091-980 | Delta | |

#### 3.10.3 Chapter [`092`](090-099_Type-Specific-Architectures-and-Expansion/092_Advanced-Tube-and-Wing-Class/README.md) — Advanced Tube and Wing Class

Table 89. Chapter 092 — Advanced Tube and Wing Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 092 | | | Advanced Tube and Wing Class | |
| | 092-000 | | General Information | |
| | 092-100 | | Class Definition and Variants | |
| | | 092-110 | Truss and Strut Braced Wing Variants | |
| | 092-200 | | Configuration Geometry and Layout Provisions | |
| | 092-300 | | Structural Integration Constraints | |
| | 092-400 | | Propulsion Integration Constraints | |
| | | 092-410 | Electrochemical Storage Electric | |
| | | 092-420 | Electrochemical Conversion Electric | |
| | | 092-430 | Hybrid Electric | |
| | | 092-440 | Thermal Liquid Energy Carrier | |
| | | 092-450 | Thermal Cryogenic Energy Carrier | |
| | | 092-460 | Alternative and Emerging Propulsion | |
| | 092-500 | | Systems Integration Constraints | |
| | 092-600 | | Cabin Payload and Evacuation Provisions | |
| | 092-700 | | Ground Operations and Airport Compatibility | |
| | 092-800 | | Certification Basis Considerations | |
| | 092-900 | | Class Evidence and Reference Configurations | |
| | | 092-960 | Class Plausibility Evidence | |
| | | 092-980 | Delta | |

#### 3.10.4 Chapter [`093`](090-099_Type-Specific-Architectures-and-Expansion/093_Regional-and-Commuter-Class/README.md) — Regional and Commuter Class

Table 90. Chapter 093 — Regional and Commuter Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 093 | | | Regional and Commuter Class | |
| | 093-000 | | General Information | |
| | 093-100 | | Class Definition and Variants | |
| | 093-200 | | Configuration Geometry and Layout Provisions | |
| | 093-300 | | Structural Integration Constraints | |
| | 093-400 | | Propulsion Integration Constraints | |
| | | 093-410 | Electrochemical Storage Electric | |
| | | 093-420 | Electrochemical Conversion Electric | |
| | | 093-430 | Hybrid Electric | |
| | | 093-440 | Thermal Liquid Energy Carrier | |
| | | 093-450 | Thermal Cryogenic Energy Carrier | |
| | | 093-460 | Alternative and Emerging Propulsion | |
| | 093-500 | | Systems Integration Constraints | |
| | 093-600 | | Cabin Payload and Evacuation Provisions | |
| | 093-700 | | Ground Operations and Airport Compatibility | |
| | 093-800 | | Certification Basis Considerations | |
| | 093-900 | | Class Evidence and Reference Configurations | |
| | | 093-960 | Class Plausibility Evidence | |
| | | 093-980 | Delta | |

#### 3.10.5 Chapter [`094`](090-099_Type-Specific-Architectures-and-Expansion/094_Rotorcraft-and-Powered-Lift-Class/README.md) — Rotorcraft and Powered Lift Class

Table 91. Chapter 094 — Rotorcraft and Powered Lift Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 094 | | | Rotorcraft and Powered Lift Class | |
| | 094-000 | | General Information | |
| | 094-100 | | Class Definition and Variants | |
| | 094-200 | | Configuration Geometry and Layout Provisions | |
| | 094-300 | | Structural Integration Constraints | |
| | 094-400 | | Propulsion Integration Constraints | |
| | | 094-410 | Electrochemical Storage Electric | |
| | | 094-420 | Electrochemical Conversion Electric | |
| | | 094-430 | Hybrid Electric | |
| | | 094-440 | Thermal Liquid Energy Carrier | |
| | | 094-450 | Thermal Cryogenic Energy Carrier | |
| | | 094-460 | Alternative and Emerging Propulsion | |
| | 094-500 | | Systems Integration Constraints | |
| | 094-600 | | Cabin Payload and Evacuation Provisions | |
| | 094-700 | | Ground Operations and Airport Compatibility | |
| | | 094-710 | Vertiport and UAM Infrastructure Reference | |
| | 094-800 | | Certification Basis Considerations | |
| | 094-900 | | Class Evidence and Reference Configurations | |
| | | 094-960 | Class Plausibility Evidence | |
| | | 094-980 | Delta | |

#### 3.10.6 Chapter [`095`](090-099_Type-Specific-Architectures-and-Expansion/095_Dedicated-Cargo-and-Logistics-Class/README.md) — Dedicated Cargo and Logistics Class

Table 92. Chapter 095 — Dedicated Cargo and Logistics Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 095 | | | Dedicated Cargo and Logistics Class | |
| | 095-000 | | General Information | |
| | 095-100 | | Class Definition and Variants | |
| | 095-200 | | Configuration Geometry and Layout Provisions | |
| | 095-300 | | Structural Integration Constraints | |
| | 095-400 | | Propulsion Integration Constraints | |
| | | 095-410 | Electrochemical Storage Electric | |
| | | 095-420 | Electrochemical Conversion Electric | |
| | | 095-430 | Hybrid Electric | |
| | | 095-440 | Thermal Liquid Energy Carrier | |
| | | 095-450 | Thermal Cryogenic Energy Carrier | |
| | | 095-460 | Alternative and Emerging Propulsion | |
| | 095-500 | | Systems Integration Constraints | |
| | 095-600 | | Cabin Payload and Evacuation Provisions | |
| | 095-700 | | Ground Operations and Airport Compatibility | |
| | 095-800 | | Certification Basis Considerations | |
| | 095-900 | | Class Evidence and Reference Configurations | |
| | | 095-960 | Class Plausibility Evidence | |
| | | 095-980 | Delta | |

#### 3.10.7 Chapter [`096`](090-099_Type-Specific-Architectures-and-Expansion/096_High-Speed-and-Supersonic-Transport-Class/README.md) — High Speed and Supersonic Transport Class

Table 93. Chapter 096 — High Speed and Supersonic Transport Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 096 | | | High Speed and Supersonic Transport Class | |
| | 096-000 | | General Information | |
| | 096-100 | | Class Definition and Variants | |
| | 096-200 | | Configuration Geometry and Layout Provisions | |
| | 096-300 | | Structural Integration Constraints | |
| | 096-400 | | Propulsion Integration Constraints | |
| | | 096-410 | Electrochemical Storage Electric | |
| | | 096-420 | Electrochemical Conversion Electric | |
| | | 096-430 | Hybrid Electric | |
| | | 096-440 | Thermal Liquid Energy Carrier | |
| | | 096-450 | Thermal Cryogenic Energy Carrier | |
| | | 096-460 | Alternative and Emerging Propulsion | |
| | 096-500 | | Systems Integration Constraints | |
| | 096-600 | | Cabin Payload and Evacuation Provisions | |
| | 096-700 | | Ground Operations and Airport Compatibility | |
| | 096-800 | | Certification Basis Considerations | |
| | 096-900 | | Class Evidence and Reference Configurations | |
| | | 096-960 | Class Plausibility Evidence | |
| | | 096-980 | Delta | |

#### 3.10.8 Chapter [`097`](090-099_Type-Specific-Architectures-and-Expansion/097_Stratospheric-Platform-and-HAPS-Class/README.md) — Stratospheric Platform and HAPS Class

Table 94. Chapter 097 — Stratospheric Platform and HAPS Class

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 097 | | | Stratospheric Platform and HAPS Class | |
| | 097-000 | | General Information | |
| | 097-100 | | Class Definition and Variants | |
| | 097-200 | | Configuration Geometry and Layout Provisions | |
| | 097-300 | | Structural Integration Constraints | |
| | 097-400 | | Propulsion Integration Constraints | |
| | | 097-410 | Electrochemical Storage Electric | |
| | | 097-420 | Electrochemical Conversion Electric | |
| | | 097-430 | Hybrid Electric | |
| | | 097-440 | Thermal Liquid Energy Carrier | |
| | | 097-450 | Thermal Cryogenic Energy Carrier | |
| | | 097-460 | Alternative and Emerging Propulsion | |
| | 097-500 | | Systems Integration Constraints | |
| | 097-600 | | Cabin Payload and Evacuation Provisions | |
| | 097-700 | | Ground Operations and Airport Compatibility | |
| | 097-800 | | Certification Basis Considerations | |
| | 097-900 | | Class Evidence and Reference Configurations | |
| | | 097-960 | Class Plausibility Evidence | |
| | | 097-980 | Delta | |

#### 3.10.9 Chapter [`098`](090-099_Type-Specific-Architectures-and-Expansion/098_Family-Commonality-and-Derivative-Provisions/README.md) — Family Commonality and Derivative Provisions

Table 95. Chapter 098 — Family Commonality and Derivative Provisions

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 098 | | | Family Commonality and Derivative Provisions | |
| | 098-000 | | General Information | |
| | 098-100 | | Commonality Doctrine | |
| | 098-200 | | Derivative Design Provisions | |
| | 098-300 | | Shared Systems Strategies | |
| | 098-400 | | Stretch and Shrink Provisions | |
| | 098-500 | | Cross Class Family Considerations | |
| | 098-600 | | Modular Cabin and Role Change Provisions | |
| | 098-700 | | Certification of Derivatives | |
| | 098-800 | | Family Evidence | |
| | 098-900 | | Chapter Closure Evidence Glossary and Register | |
| | | 098-910 | Family Reference Patterns | |
| | | 098-980 | Delta | |

#### 3.10.10 Chapter [`099`](090-099_Type-Specific-Architectures-and-Expansion/099_Expansion-Register-and-Class-Intake/README.md) — Expansion Register and Class Intake

Table 96. Chapter 099 — Expansion Register and Class Intake

| Chapter | Group | Subdivision | Title | Definition |
|---|---|---|---|---|
| 099 | | | Expansion Register and Class Intake | |
| | 099-000 | | General Information | |
| | 099-100 | | Intake and Screening Process | |
| | 099-200 | | Class Eligibility Criteria | |
| | 099-300 | | Registered Candidate Classes | |
| | 099-400 | | Reserved Class Slots | |
| | 099-500 | | Cross Band Watch | |
| | 099-600 | | Naming and Numbering Rules | |
| | 099-700 | | Ratification Process | |
| | 099-800 | | Periodic Review | |
| | 099-900 | | Register Index | |
| | | 099-980 | Delta | |

## 4. Sources of the definitions

One row for each chapter that holds a definition: its state, the date of drafting and the sources, each with its plane.

| Chapter | State | Drafted | Sources |
|---|---|---|---|
| 021 | proposed | 2026-12-09 | Plane 2. Q-plus-A at `4da4efd`: the [README of master range 020–029](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/README.md) §1, §4 and notes c-2110, c-2150, c-2151 and c-2162; the [README of chapter 021](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/021_Air-Conditioning-Environmental-Control/README.md) and those of its nodes `021-100`, `021-510` and `021-900`, whose content the Delta `021-980` holds. [`000-050`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) for `021-000`, `021-900` and `021-980`. Heritage names and configuration details of the source left out. |

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-09 | First issue: the breakdown of the tree, and the definitions of chapter 021 as a pilot |
