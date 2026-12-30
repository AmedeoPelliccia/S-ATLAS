# S-ATLAS · System 21 — Environmental control

**S-ATLAS-ECS-021 / v0.1.0 / 16 December 2026 / LC-A proposal**

[Report index](../../docs/REPORTS.md) · [PDF](S-ATLAS_21_ECS_v0.1.0.pdf)

## 21   Environmental control

**From requirements to technical publication planning**

Start with pack cooling. When the test point changes, the reviewer must be able to trace the declared cooling capacity to the model, the configuration tested and the publication entries that need review. A value in kW alone cannot establish that link.

**Proposed decision  /  start with 21-50**

Use the operating point as the shared identifier. Keep the cycle selection open and check how changes propagate to 21-90. Use 21-20 as an independent control only while flow and distribution interfaces remain unchanged.

### Index of the ten SNS data sheets

| SNS | Scope in Table 4 | Test focus | Page |
| --- | --- | --- | --- |
| [21-00](#21-00--general) | General | Configuration management | 05 |
| [21-10](#21-10--compression) | Compression | From compressor to test map | 06 |
| [21-20](#21-20--distribution) | Distribution | Branch and installation identity | 07 |
| [21-30](#21-30--pressurization-control) | Pressurization control | Cabin pressure and control system version | 08 |
| [21-40](#21-40--heating) | Heating | Useful heat and energy source | 09 |
| [21-50](#21-50--cooling) | Cooling | Pack performance at the design point | 10 |
| [21-60](#21-60--temperature-control) | Temperature control | From zone to measurement channel | 11 |
| [21-70](#21-70--moistureair-contaminant-control) | Moisture/air contaminant control | Air quality and maintenance | 12 |
| [21-80](#21-80--liquidgas-coolant) | Liquid/gas coolant | Equipment coolant circuit | 13 |
| [21-90](#21-90--integrated-environmental-control-system-ecs) | Integrated Environmental Control System (ECS) | Evidence for the integrated function | 14 |

Select a row in the PDF index to open a data sheet. See pages 2–4 for methods and boundaries, pages 15–17 for the integrated case, P0 index and results, and pages 18–19 for sources and limitations.

**Study status  /  70 handoffs to verify**

Each sheet identifies seven ways an exchange could lose meaning and one priority test. The checks run so far use synthetic data. Attributing a fault to a product, standard or supplier requires evidence from an actual exchange.

## One product tree, multiple views

**What to retain now and which links to prepare for later phases**

The SNS classifies a function. The PBS identifies a part and its position. A single unit can support several functions. Manage the links between SNS entries and programme objects as a many-to-many relationship, with an owner for each authoritative data item.

### Proposed work environments for the baseline configuration

| Domain | LC-A  /  controlled source | Future interface to test |
| --- | --- | --- |
| Requirements | Versioned records in Git. Stable IDs for requirements, functions and cases. A KNOT records the decision. KNUs hold studies and evidence. | RM and MBSE. Exchange ReqIF data and SysML v2 elements. Use API access where supported. |
| Product definition | Existing PBS and source CAD. Use FreeCAD or a parametric CadQuery generator and identify the editable source. | PDM/PLM. Export to STEP. Compare occurrences, attributes and views after reimport. |
| Analysis | Python or Modelica with a manifest of inputs and dependencies. Keep analysis scripts separate from airborne code. | CAE, simulation management and co-simulation. Qualify each interface for the tool versions in use. |
| Production | Synthetic examples of positions, operations, serial numbers, batches and deviations. No separate MBOM in LC-A. | Derived manufacturing bill of materials, MES and quality management. Link the as-built configuration to the design. |
| V&V and compliance | Register criteria, cases, runs and evidence. Keep the item open if any input or justification is missing. | Test bench or HIL, test management and compliance dossier. Identify the as-tested article. |
| Support | TPuBS view linked to the PBS, preliminary DMRL index and illustration plan. One entry may support several tasks. | LSA and CSDB. Applicability, XML data, XSD and BREX checks, technical validation and IETP. |

### eWTW scope

The study assumes the LC-A proposal of 14 December 2026. Each programme has one active configuration and one reference version. Git preserves the history. The synthetic IDs in this dossier create no additional parts, customer variants or baselines.

**Applicability criterion**

Record each function as proposed, allocated, shared, excluded with justification or pending decision. For an excluded function, retain the decision and the criterion for reopening it. The listed technologies and work environments are candidates.

## Seven handoffs to check

**How to read codes R, D, C, P, V, Q and L across the ten data sheets**

Each row is a checkpoint. Plan V&V and compliance when defining the requirement. Production and certification use distinct evidence and can proceed in parallel. Each sheet supplements the common references with those specific to its function.

| ID | Path | Minimum exchange contract | References |
| --- | --- | --- | --- |
| R | RM → MBSE | Requirement, function, scenario, unit, criterion and owner. Compare the attributes before and after import. | ReqIF • SysML v2 · B01 · B04 · B05 |
| D | MBSE → CAD / PDM | Link the function to the occurrence, ports and revision. Compare the structure, position and attributes in the derived model with the source. | AP242 • Local ICD · B05 · B06 |
| C | Model → results | Archive the inputs, solver, dependencies, code and conditions. Repeat the run and compare the results against a justified tolerance. | AP243 • FMI where useful · B07 · B08 · B14 |
| P | PDM → MES / quality | Derive the operation from the released design definition. Link the position, serial or batch number, outcome and any deviation. | AP242 • QIF • AP239 · A09 · B06 · B09 · B10 |
| V | Requirement → test | Validate the requirement with the user. For verification, link the test case, article, instruments, data and result to the criterion. | ARP217D • DO-160¹ · A11 · B01 · B02 |
| Q | Test → dossier | Record the applicable provision, method, evidence, configuration, deviations and status of the compliance review. | CS-25 • Part 21 · A01 · A05 · A07 · A08 |
| L | LSA → publications | Link the function, task, resources, applicability, DMRL entry and illustration. Make these links traceable in both directions. | S-Series • S1000D · A07 · A08 · B11 · B12 |

¹ DO-160 covers environmental testing of equipment. Tests of the installed ECS have their own objectives. Assess the relevance of DO-178C and DO-254 to airborne software and electronic hardware within the assurance scope. This study assigns no assurance levels.

### Information that must travel with the data

The exchange record includes the source ID and revision, relationship type, target ID, configuration, operating condition, physical meaning, unit, tolerance, source of the criterion, owner and status. For a result, also record the run and input hashes.

**Change rule**

Compare records before and after import. Suspend downstream use if an essential field is missing. When a source changes, review only the dependencies supported by evidence. The designated authority decides on release.

## Boundaries between shared functions

**An additional functional relationship need not create another part**

| Interface | Proposed allocation criterion | PBS check |
| --- | --- | --- |
| 21-00 / 90 | The general view owns the common index. Integration owns emergent requirements, modes and tests involving multiple subsystems. | Avoid duplicating parts or manuals solely because the views differ. |
| 21-10 / 30 | The source supplies air. Cabin pressure control governs pressure and its associated valves and indications. | Keep the compressor map and cabin profile separate. Link them by station and scenario. |
| 21-20 / 30 / 60 | Classify valves by the function they control. Where functions share an actuator, retain multiple links to the same occurrence. | Check the primary function, command authority and cross-references. |
| 21-20 / 80 / 90 | Air distribution to racks, coolant supply and integrated capacity can describe the same load from three perspectives. | Use one rack ID. Distinguish ports and services. Specify the interface with the equipment owner. |
| 21-40 / 50 / 60 | Heating and cooling include local controls. Zone temperature control coordinates the actuators. | A shared pack has one physical definition. Link functions even if they require no separate part. |
| 21-50 / 70 | Condensation may contribute to air treatment. Identify the moisture removal requirement separately. | Count the separator and drain once each. Reconcile energy and water balances. |
| 21-80 / other networks | Allocate the service by load and contractual boundary. Include exchanges with systems outside the ECS where applicable. | Extending the circuit to propulsion networks requires an approved interface. |

### Open decisions

The supplied extract of Table 4 defines the titles and scope. Seals, demisting, anti-g systems, waveguides and special treatments remain in the SNS catalogue. Justify their inclusion in the civil demonstrator individually. A system code alone cannot establish what is installed.

**Traceability rule**

Record the programme alias separately from the SNS code. Local reference 021-510 locates the e-pack. The project must decide separately which rules govern the DMC, InfoCode, ICC and illustration identifiers.

## 21-00 · General

**Configuration management**

Consolidates common requirements, architecture and ECS interfaces. The overview refers to parts in their respective subsystems without creating a second physical product tree.

**Specific references   /   A05  A07  A10  B01  B06  B07**

CS 25.1301, .1309, .1529 and App. H • ARP85G, ARP4754B, ARP4761A • AP242 for structure and revisions, AP243 for decisions.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G00-R · Requirements | RM / SysML · Operating profile, occupants and modes → requirements allocated to individual ECS services. | A profile change leaves constraints unassigned. Look for requirements with no associated function or owner. |
| G00-D · Design | PBS / CAD · Installation interfaces → occurrences, zones, ports and derived bill of materials. | One P/N appears in multiple positions. Compare occurrence IDs and paths as well as quantities. |
| G00-C · Analysis | Git / Python · Mass, energy and flow balances → results at the same mission point. | Adding peaks that occur at different times distorts the balance. Align mode, time and revision. |
| G00-P · Production | PDM / MES · Design revision → simulated work order, derived bill of materials and as-installed configuration. | The index omits a deviation. Require a link from the exception to the affected position. |
| G00-V · V&V | V&V / register · Requirements-to-test matrix → interface coverage and as-tested configuration. | The report covers an earlier revision. Reopen the verification activities that depend on it. |
| G00-Q · Compliance | CM / compliance · Evidence list → configuration dossier and preliminary ICA index. | Circular references give a false impression of coverage. Trace the evidence to the original data and signature. |
| G00-L · Support | LSA / DMRL · Architecture → ECS overview, index and functional diagram. | A local change invalidates the entire chapter. Identify dependencies and check an unrelated DM as a control. |

**T00   /   G00-P    •    Configuration manager**

Change the pack revision in a single installation record. Flag the discrepancy and retain the validity of unaffected links.  Expected evidence — List of occurrences and differences from the baseline.

Attributes to retain  /  function, PBS occurrence, revision, deviation, dependent content.

P0-00   /   ECS overview   •   Diagram of functions and boundaries. Architecture and interfaces reviewed.

## 21-10 · Compression

**From compressor to test map**

Covers the compressor, local controls, indications and associated wiring. Cabin pressure control falls under 21-30. The bleedless case assumes an electrically powered source of compressed air.

**Specific references   /   A02  A03  A06  A10  A11  B07**

CS 25.831(a), contribution to .841 and .843 • Assess .1436 and .1438 for the source and each section • ARP85G and ARP217D • AP243 for the map and analysis conditions.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G10-R · Requirements | RM / SysML · Outside air demand → flow rate and pressure at the specified station. | The flow rate assigned to the compressor equals cabin demand and ignores losses. Check the balance against 21-20. |
| G10-D · Design | CAD / ICD · Inlets, outlets, mountings, drive and sensors → numbered ports and measurement points. | A station moves in the CAD model. Check that the ports and sensors still match the schematic. |
| G10-C · Analysis | Python / maps · Map and reference total conditions → flow rate, pressure ratio and power. | Actual and corrected mass flow rates both use kg/s. Retain the definition, formula and reference conditions. |
| G10-P · Production | MES / test rig · Compressor P/N, serial number and electronics → installed configuration and acceptance record. | The curve applies to a different build standard. Check the map revision and motor pairing. |
| G10-V · V&V | V&V / test rig · Raw data, instruments and uncertainty → comparison with the map at the specified point. | Interpolation extends beyond the map domain. Flag points outside the domain and justify any extrapolation. |
| G10-Q · Compliance | CM / compliance · Air supply test report → contribution to installed ventilation and pressurisation performance. | Component acceptance results are applied to the entire cabin. Require a separate system-level demonstration. |
| G10-L · Support | LSA / DMRL · Assembly and anomalies → proposed description, troubleshooting and functional test. | A rig limit appears as an in-service limit. Require a maintenance source and the applicable station. |

**T10   /   G10-C    •    Compression lead**

Swap corrected and actual mass flow rates without changing the unit. Reject the comparison until a documented conversion is available.  Expected evidence — Identified map, flow rate definition and comparison report.

Attributes to retain  /  station, flow rate basis, unit, total conditions, map version, serial number.

P0-10   /   Compressor and local controls   •   Assembly stations and connections. Map identified and boundary with 21-30 defined.

## 21-20 · Distribution

**Branch and installation identity**

Covers air induction, ducts, intakes, blowers, distribution valves and local air cooling for equipment racks. Includes the ancillary functions in Table 4 where fitted. Pressure and temperature control valves fall under 21-30 and 21-60 respectively.

**Specific references   /   A02  A05  A10  A11  A13  B06  B09**

CS 25.831(a), .1301 and .1309 • ARP85G, ARP217D and ARP987B where applicable to racks • AP242 for occurrences, QIF for dimensional checks.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G20-R · Requirements | RM / network model · Zone occupancy → fresh air allocation per occupant and airflow to the racks. | Recirculated air is counted as fresh air. Retain the source and fraction of each flow. |
| G20-D · Design | FreeCAD / ICD · Branches, ports, joints and positions → bill of materials by occurrence and routing view. | Two branches with the same P/N are merged. Compare the ports and the side of the installation. |
| G20-C · Analysis | 1D network / CFD · Geometry, resistance and losses → flow rates at each outlet and conditions at the racks. | The mesh uses an obsolete duct. Record the geometry fingerprint and boundary IDs. |
| G20-P · Production | MES / metrology · Assembly by position → dimensional inspection, orientation and leak check for each branch. | The bill of materials is correct but the sides are reversed. Compare expected and observed ports. |
| G20-V · V&V | V&V / flow rates · Zone measurements → local and overall balances, including applicable degraded modes. | The total masks a shortfall in one zone. Check each zone against its assigned profile. |
| G20-Q · Compliance | CM / compliance · Ventilation report → evidence for the stated occupancy conditions. | The crew is omitted. Reconcile occupants, conditions and samples with the plan. |
| G20-L · Support | LSA / DMRL · Installed branch → access, removal and refitting, proposed spare parts illustration. | The illustration callout points to the matching part on the opposite side. Trace the illustration and position to the same port. |

**T20   /   G20-P    •    Air distribution lead**

Swap left and right for two occurrences of the same P/N. Detect the incorrect port even though the part count is unchanged.  Expected evidence — Comparison of the network, bill of materials by position and illustration callout index.

Attributes to retain  /  branch, side, port, position, P/N, illustration callout, zone served.

P0-20   /   Air distribution by zone   •   Ducts, ports and callouts by position. Distinct occurrences and unambiguous geometry.

## 21-30 · Pressurization control

**Cabin pressure and control system version**

Covers fuselage pressure regulation, control and relief valves, sensing, indication and wiring. Interfaces with the 21-10 air supply, the fuselage pressure shell and alerting functions.

**Specific references   /   A03  A05  A11  A12  B02  B03**

CS 25.841 and .843, structural interface .365, .1309 • ARP1270C and ARP217D • Assess DO-178C and DO-254 for the relevant airborne items.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G30-R · Requirements | RM / SysML · Flight profiles and failure conditions → requirements for pressure, differential pressure and transients. | The nominal profile is incorrectly applied to a failure case. Trace scenarios and criteria separately. |
| G30-D · Design | CAD / software · Reference ports, valves, sensors and control law → schematic and parameters. | The model uses a different pressure tapping. Link the logical address, physical port and reference. |
| G30-C · Analysis | Modelica / Git · Volume, leakage and control law → time histories of pressures and discrete states. | An absolute pressure is interpreted as a differential pressure. Specify the pressure type, sign convention and reference. |
| G30-P · Production | MES / software loading · Unit serial numbers → executable version, loaded parameters and calibrations. | The source code hash is used as proof of the loaded software. Compare the loaded image and configuration with the intended versions. |
| G30-V · V&V | HIL / V&V · Test configuration and transducers → results by scenario and comparison with the installed system. | The rig uses an outdated calibration. Check the instruments, calibration validity and synchronisation. |
| G30-Q · Compliance | CM / compliance · Cabin tests and supporting analyses → .841/.843 matrix with test articles and limitations. | A controller test replaces cabin testing. Identify the item under test and the verification level separately. |
| G30-L · Support | LSA / DMRL · Functions and alerts → proposed description, checks and fault isolation. | A message refers to another release. Link the fault table to the loaded version. |

**T30   /   G30-V    •    Pressurisation lead**

Label a differential measurement as absolute without changing the unit. Block correlation with the expected result.  Expected evidence — Channel trace, HW/SW configuration and transducer data sheet.

Attributes to retain  /  sensor, reference pressure, sign convention, calibration, software and parameters.

P0-30   /   Cabin pressure control   •   Pressure tappings and valve circuit. Pressure references and software configuration.

## 21-40 · Heating

**Useful heat and energy source**

Covers the generation and supply of heated air and the heater’s own controls and indications. The air temperature control loop falls under 21-60. The pack may share this function without a dedicated heater.

**Specific references   /   A02  A04  A05  A10  A11  B02**

CS 25.831 and .1309 • .833 and .859 only for the combustion option • ARP85G and ARP217D • AP243 for balances and assumptions, DO-160 for equipment where applicable.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G40-R · Requirements | RM / SysML · Cold conditions, heat losses and required response times → heating demand by mode. | The requirement prescribes the energy source. Record performance separately from the design solution. |
| G40-D · Design | CAD / ICD · Source, surfaces and connections → existing occurrence or dedicated assembly. | An integrated function generates a fictitious P/N. Check the physical allocation with 21-50. |
| G40-C · Analysis | Python / thermal analysis · Available power, efficiencies and losses → useful heat transferred to the air. | Electrical and thermal kW are confused. Check the type of power and the energy balance boundary. |
| G40-P · Production | MES / acceptance test · Selected configuration → installation, identification of protective devices and acceptance. | The inspection plan assumes a different source. Apply it only to the selected technology. |
| G40-V · V&V | V&V / test rig · Energy, flow rate and temperature measurements → heater performance and transient response. | The comparison uses a different flow rate. Align initial conditions, duration and measurement points. |
| G40-Q · Compliance | CM / compliance · Failure mode analysis → evidence on overheating and applicable conditions. | An exclusion lacks justification. Document the decision and review it if the source changes. |
| G40-L · Support | LSA / DMRL · Source and accessibility → proposed description and inspections for the actual assembly. | A combustion heater procedure appears in the electrical configuration. Filter content by technology. |

**T40   /   G40-C    •    Heating lead**

In an electrical case, substitute input power in kW for useful heat output. Detect the wrong quantity even when the value and unit are identical.  Expected evidence — Balance with stated boundaries and a record of the source selection.

Attributes to retain  /  source, energy input, useful heat, period, operating mode.

P0-40   /   Heat supply   •   Energy transfer to the air. Source allocated or integrated function justified.

## 21-50 · Cooling

**Pack performance at the design point**

Covers the air conditioning pack, cooling, local controls and equipment indications. Zone temperature control remains under 21-60. The working alias 021-510 identifies the pack within eWTW and leaves the SNS unchanged.

**Specific references   /   A02  A04  A05  A10  A11  B07  B08**

CS 25.831 and .1309, .863 only for flammable fluid hazards • ARP85G and ARP217D • AP243 for trade studies, FMI for model exchange.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G50-R · Requirements | RM / SysML · Sensible and latent loads, operating profile and outside air → required capacity at the specified condition point (CP). | Total capacity replaces sensible capacity. Specify the type, side of the balance and unit. |
| G50-D · Design | FreeCAD / ICD · Air, power and heat rejection interfaces → pack installation envelope, ports and stations. | A preliminary solution becomes a definitive part. Separate common interfaces from design options. |
| G50-C · Analysis | Python / Modelica · Air temperature and humidity, flow rate and model → capacity, energy use and heat to be rejected. | The condition point loses its humidity basis. Freeze the conditions, domain and version of the property data. |
| G50-P · Production | MES / test rig · Pack configuration → simulated serial number, build standard, deviations and acceptance test point. | The report covers a different build standard. Link the actual configuration to the test ID. |
| G50-V · V&V | V&V / test data · Station measurements and uncertainty → comparison with the prediction at the same point. | A plausible value closes the wrong case. Check the CP and conditions before assessing the margin. |
| G50-Q · Compliance | CM / compliance · Model-to-rig comparison and integrated test → evidence of the contribution to thermal control. | A local result closes verification of the entire ventilation system. Keep installation verification open. |
| G50-L · Support | LSA / DMRL · Pack boundary and access points → planned description, illustration and functional check. | A cycle-specific task is introduced prematurely. Link it to the engineering decision and maintenance source. |

**T50   /   G50-V    •    ECS pack lead**

Reassign the report from CP-A to CP-B without changing the capacity value. The requirement at point A must remain open.  Expected evidence — Condition point data sheet, repeatable run and P0 dependency matrix.

Attributes to retain  /  stations, condition point (CP), humidity, total or sensible capacity, build standard.

P0-50   /   Air conditioning pack   •   Pack stations and energy transfers. Common boundaries now, details after KNOT-EWTW-ECS-001.

## 21-60 · Temperature control

**From zone to measurement channel**

Covers the air temperature control loop with sensors, regulating valves, selectors, indications and wiring. Internal controls that ensure heater or cooler operation remain under 21-40 or 21-50 respectively.

**Specific references   /   A02  A05  A10  A11  B02  B03**

CS 25.831(e) and (f) according to compartments and exceptions, .1309 • ARP85G, ARP217D • DO-178C, DO-254 and DO-160 where applicable.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G60-R · Requirements | RM / MBSE · Occupied zones, modes and conditions → requirements for regulation and availability of controls. | An average masks differences between zones. Assign a criterion to each relevant compartment. |
| G60-D · Design | ECAD / ICD · Sensor and valve by zone → connector, pin, logical channel and actuator. | The signal name changes on export. Check the zone–pin–channel chain. |
| G60-C · Analysis | Git / simulator · Control law, delays and parameters → predicted response, error and stability under specified conditions. | A calibration table is left outside version control. Freeze the code, values and units for the run. |
| G60-P · Production | MES / wiring · Installed sensors and software load → serial numbers, calibrations, continuity test and configuration. | Two identical sensors are swapped. Reconcile each position with the recorded channel. |
| G60-V · V&V | HIL / V&V · Zone stimulus → time-correlated reading, command, response and indication. | The loop is stable in the wrong zone. Also check the channel that should remain inactive. |
| G60-Q · Compliance | CM / compliance · Evidence for regulation and failure cases → coverage of applicable zones and modes. | One case is applied to all zones. Justify equivalences and retain exceptions. |
| G60-L · Support | LSA / DMRL · Fault code and position → troubleshooting, identification and zone test. | The wiring references are obsolete. Trace the signal, diagram and position together. |

**T60   /   G60-D    •    Temperature control lead**

Swap the channels of two sensors with the same P/N. Detect the mismatch even when the temperatures are plausible.  Expected evidence — Connection map and stimulus trace by zone.

Attributes to retain  /  zone, channel, pin, position, serial number, calibration, control logic version.

P0-60   /   Zone temperature control   •   Map of sensors, signals and valves. Zone-to-channel table validated against the model.

## 21-70 · Moisture/air contaminant control

**Air quality and maintenance**

Covers the control of humidity, ozone and contaminants, and the treatment of air. The civil aviation pilot study maps the relevant functions. The inclusion of special filtration functions in Table 4 does not imply that they are fitted to the aircraft.

**Specific references   /   A02  A10  A11  A13  A14  B11**

CS 25.831(b,c) and .832 in relation to the operating profile • ARP85G, ARP217D, AIR4766 and ARP987B for condensation in avionics • S4000P for preventive maintenance.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G70-R · Requirements | RM / conditions · Species or property, zone, altitude and time → criterion with an explicit measurement basis. | An average is confused with an instantaneous value. Distinguish the time window, reference and method. |
| G70-D · Design | CAD / PDM · Filter or separator, flow direction and drainage → positions and accessibility. | A separator already in the pack is duplicated. Reuse its occurrence and link both functions. |
| G70-C · Analysis | Python / curves · Flow rate, humidity and filter condition → pressure drop and effect on the 21-20 branch. | The new filter curve is used for every condition. Retain the filter condition, test and validity domain. |
| G70-P · Production | MES / quality · P/N, batch, position and orientation → installation record. | A replacement part that fits physically is assumed to be equivalent. Check its specification and function. |
| G70-V · V&V | V&V / laboratory · Samples, calibrations and conditions → report by property and time window. | Dissimilar samples are aggregated. Block combinations with incompatible references or time periods. |
| G70-Q · Compliance | CM / compliance · Profile and results → substantiation of air quality and ozone levels with stated limitations. | An SNS entry is taken to mandate a device. Document the verification and the solution selected. |
| G70-L · Support | LSA / S4000P · Degradation data and preventive maintenance analyses → task, rationale, spares and interval if approved. | An initial acceptance test becomes the basis for a maintenance due date. Require an authorised maintenance source. |

**T70   /   G70-L    •    Air quality lead**

Replace the source for the interval with the production acceptance test alone. Put the proposed due date on hold and retain the description.  Expected evidence — Link to the maintenance decision and register of items on hold.

Attributes to retain  /  measured property, time window, filter condition, batch, source of the interval.

P0-70   /   Air treatment   •   Element position and orientation. Function selected and source of in-service criteria identified.

## 21-80 · Liquid/gas coolant

**Equipment coolant circuit**

Covers the supply of liquid or gaseous coolant to the equipment cooling system, where allocated. Distinguish the supply to the equipment from rack air distribution and the fluid inside the pack. Propulsion is outside the scope unless explicitly included.

**Specific references   /   A04  A05  A14  B06  B07**

CS 25.1301 and .1309, .863 where the hazard applies • AIR1811A for liquids only • AP242 for circuits and connections, AP243 for balances and conditions.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G80-R · Requirements | RM / ICD · Load and limits at the equipment interface → demand by circuit and mode. | All thermal networks are assigned to 21-80. Identify the equipment served and the service owner. |
| G80-D · Design | CAD / materials · Fluid specification, connections, compatibility and routing → circuit bill of materials. | A fluid with the same name is assumed to be equivalent. Require the specification, revision and range of application. |
| G80-C · Analysis | Network / Python · Fluid properties and loads → flow rate, heat transfer and pressure losses. | The model uses properties for a different mixture. Link the property library and physical state to the specification. |
| G80-P · Production | MES / traceability · Identified circuit → batch, fluid charge where applicable, configuration and leak test record. | A valid batch is assigned to the wrong line. Compare the circuit ID and servicing point. |
| G80-V · V&V | V&V / test rig · Leakage and performance measurements → results at the load interface. | A leak check alone closes performance verification. Keep the criteria and reports separate. |
| G80-Q · Compliance | CM / compliance · Leakage and shared dependencies → analysis of the effects on the equipment served. | A local analysis overlooks shared loads. Reconstruct the load dependency graph and identify exclusions. |
| G80-L · Support | LSA / DMRL · Applicable specification and accessible points → identification and proposed servicing task. | A fluid change propagates to other circuits. Limit the impact to explicit links. |

**T80   /   G80-P    •    Cooling network lead**

For liquid coolant, assign a valid batch to the wrong circuit. Reject the association and limit the review to the affected branch.  Expected evidence — Register linking circuits, equipment and batches, with a comparison of the as-designed and as-installed configurations.

Attributes to retain  /  circuit, equipment served, fluid, specification revision, batch and servicing port.

P0-80   /   Coolant supply to equipment   •   Network boundaries and equipment served. Include only if allocated. Otherwise justify the exclusion.

## 21-90 · Integrated Environmental Control System (ECS)

**Evidence for the integrated function**

Covers coordinated air conditioning, equipment cooling, heating, pressurisation and emergency ventilation functions where allocated. References existing occurrences. The general overview is in 21-00.

**Specific references   /   A02  A03  A05  A10  A11  B01  B08  B11**

CS 25.831, .841 and .843 for relevant functions, .1309 • ARP85G, ARP217D, ARP4754B and ARP4761A • FMI for co-simulation, S3000L for support scenarios.

| ID and stage | Work environment and data exchanged | Potential gap and proposed check |
| --- | --- | --- |
| G90-R · Requirements | RM / SysML · States and transitions → matrix of required services with the pack unavailable and a specified power supply. | Local requirements leave the combined outcome unallocated. Define a criterion for each scenario. |
| G90-D · Design | MBSE / ICD · Controllers, loads, electrical network and racks → dependencies and interface responsibilities. | One rack appears in three views. Check that each role refers to the same physical item. |
| G90-C · Analysis | FMI / simulator · Coupled models and initial conditions → trajectories and event sequence. | Model clocks drift out of step. Record the time step, events and synchronisation rules. |
| G90-P · Production | MES / integration · Unit configuration → compatibility index for hardware versions, software versions and parameters. | Individually accepted units are incompatible as a set. Compare the combination with the design definition. |
| G90-V · V&V | HIL / V&V · Degraded scenario → integrated test covering timing, remaining services, alerts and recovery. | The report covers a different software load. Reject any unsubstantiated claim of equivalence. |
| G90-Q · Compliance | CM / compliance · Safety analyses, tests and exceptions → demonstration by scenario and assessment of residual risk. | Separate tests replace the integrated test. Require traceability to the system-level case. |
| G90-L · Support | LSA / DMRL · Events and dependencies → integrated description and fault isolation across subsystems. | A single anomaly generates conflicting instructions. Designate one primary source of instructions and provide cross-references. |

**T90   /   G90-V    •    ECS integration lead**

Use an integrated test report for a different software image. Keep the scenario open even if the individual units passed their acceptance tests.  Expected evidence — Index of the as-tested configuration and integration report by mode.

Attributes to retain  /  scenario, mode, required services, clock, HW/SW configuration, outcome.

P0-90   /   Coordinated ECS operation   •   Modes, exchanges and shared dependencies. Integrated architecture allocated and scenarios identified.

## 21-50   From requirement to P0 entry

**Synthetic review triggered by a change in the test point**

Consider a demonstration of total cooling capacity at the specified pack stations. The requirement remains open until the value, conditions, tolerances and acceptance rule are defined. This example tests only the identity of the operating point.

### Minimum data for operating point CP-A

| Data group | Data to fix for a future physical test |
| --- | --- |
| Requirement and criterion | ID and revision, mode, operating regime, total or sensible cooling capacity, unit, tolerance, allowable uncertainty and source of the criterion. |
| Stations and air | Inlet and outlet IDs, pressure and temperature with their definitions, humidity and flow basis. Specify whether the flow refers to dry or moist air. |
| Energy transfer | Energy balance, treatment of condensate, heat sink conditions and power input. State the boundaries and assumptions before comparing results. |
| Configuration | Model, revision, solver, properties, inputs, test configuration, instruments and calibration. Identify the technology only after selection. |

### Which objects need review if CP-A changes?

| Node | Depends on | Action in the demonstration |
| --- | --- | --- |
| RUN-50 | CP-A | Repeat the calculation. Record the inputs, version and result. |
| EV-50 | RUN-50 | Check whether the report covers the new point and criterion. |
| INT-90 | EV-50 | Review the scenario that uses pack performance. |
| P0-50 / P0-90 | EV-50 / INT-90 | Review dependent descriptions and figures without releasing them. |
| P0-20 | Independent¹ | Keep the entry unchanged in this test graph only. |

In the sample, CP-A identifies the point only. Physical verification will also require comparison of the attributes and units above, even if the ID stays the same.

¹ If the flow, port conditions or network geometry also change, add the link to 21-20 and repeat the analysis. An incomplete graph can produce false negatives.

**Open decision   /   KNOT-EWTW-ECS-001**

Use the same external contract to compare air, vapour and combined cycles. Keep the studies as separate evidence. The dossier leaves the cycle open and creates no separate physical configuration for each alternative.

## Preliminary publication index P0

**Ten proposed DMRL entries with illustrations and prerequisites**

Each entry represents an information need. One entry may lead to several Data Modules or merge with another entry. P0 codes are local keys. The project business rules must still define DMC and ICN numbering.

| ID | Proposed content | Planned illustration | Prerequisite or constraint |
| --- | --- | --- | --- |
| P0-00 | ECS overview | Diagram of functions and boundaries | Architecture and interfaces reviewed |
| P0-10 | Compressor and local controls | Assembly stations and connections | Map identified and boundary with 21-30 defined |
| P0-20 | Air distribution by zone | Ducts, ports and callouts by position | Distinct occurrences and unambiguous geometry |
| P0-30 | Cabin pressure control | Pressure tappings and valve circuit | Pressure references and software configuration |
| P0-40 | Heat supply | Energy transfer to the air | Source allocated or integrated function justified |
| P0-50 | Air conditioning pack | Pack stations and energy transfers | Common boundaries now, details after KNOT-EWTW-ECS-001 |
| P0-60 | Zone temperature control | Map of sensors, signals and valves | Zone-to-channel table validated against the model |
| P0-70 | Air treatment | Element position and orientation | Function selected and source of in-service criteria identified |
| P0-80 | Coolant supply to equipment | Network boundaries and equipment served | Include only if allocated. Otherwise justify the exclusion |
| P0-90 | Coordinated ECS operation | Modes, exchanges and shared dependencies | Integrated architecture allocated and scenarios identified |

### From function to publishable content

For a description, link the function and interface to the design source. For a procedure, add the analysed task, resources and authorised criteria. For spares, link the position, P/N and any approved replacements. Each illustration must identify the correct occurrences.

**Check before authoring**

Check the origin and status of every value. Design limits, production acceptance limits and in-service thresholds serve different purposes. A change triggers review of the affected entries. Release requires the specified approvals.

## Synthetic check results

**Results from validate.py using the sample records in the package**

The validator compares the SNS code, baseline, subject and one distinguishing field per sheet. For each case it checks a valid record, one with the field changed and one with the field missing. The values are local test symbols unrelated to actual hardware or flight data.

| ID | Field compared | Expected value | Rejected value | Result¹ |
| --- | --- | --- | --- | --- |
| T00 | design_rev | R2 | R1 | 3 / 3 |
| T10 | flow_basis | corrected | actual | 3 / 3 |
| T20 | outlet_id | ZONE-L | ZONE-R | 3 / 3 |
| T30 | pressure_kind | differential | absolute | 3 / 3 |
| T40 | power_role | heat_to_air | electric_input | 3 / 3 |
| T50 | condition_id | CP-A | CP-B | 3 / 3 |
| T60 | channel_id | TEMP-Z1 | TEMP-Z2 | 3 / 3 |
| T70 | interval_basis | approved_maintenance | factory_test | 3 / 3 |
| T80 | circuit_id | EQ-A | EQ-B | 3 / 3 |
| T90 | software_image | BUILD-2 | BUILD-1 | 3 / 3 |

¹ All 30 comparisons produced the expected result. The additional propagation case reached five dependent nodes and left control P0-20 unchanged. These checks do not establish the completeness of the real graph, the physics of the ECS or the validity of the criteria.

### First experiment with actual tools

1. The pack lead identifies a KNU with the documented point and source requirement. The V&V lead records the criterion and prepares a simulated test report separate from the prediction.

2. Export from the model and reimport into the receiving environment. Change only the CP reference. Keep the original and final files, tool versions, logs and differences. Repeat the exchange with a different physical condition under the same ID.

3. The publications lead compares the expected P0 entries with those flagged. Close the gap only if the valid case passes, the changes are detected and each impact or exclusion can be explained. Record false positives and false negatives.

**Status of the 70 handoffs**

All require testing in an actual exchange. Classify each result as preserved, loss reproduced, inconclusive or not applicable with justification. Distinguish limitations of the standard, profile, tool, data and process.

## ECS requirements and references

**A  /  Airworthiness and technical criteria**

The selected EASA paragraphs support the civil CS-25 study. The Easy Access working texts and the Amendment 28 page do not establish an agreed certification basis. Verify editions, applicability and means of compliance before formal use.

**A01 · EASA • CS-25 Amendment 28** — Comparison baseline. Identify the applicable amendment, any special conditions and the means of compliance. [Source 1](https://www.easa.europa.eu/en/document-library/certification-specifications/cs-25-amendment-28)

**A02 · EASA • CS 25.831, .832, .833** — Easy Access working text, January 2023. Ventilation, air quality, ozone and combustion heaters. [Source 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=28)

**A03 · EASA • CS 25.841 and .843** — Pressurised cabin and testing. For loads on the pressure shell, see also 25.365, web page 16. [Source 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=29) · [Source 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=16)

**A04 · EASA • CS 25.859 and .863** — Combustion heater fire protection and flammable fluid hazards, as applicable to the installation. [Source 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=30)

**A05 · EASA • CS 25.1301 and .1309** — System function, installation and safety. Agree on the applicable revisions of acceptable means of compliance. [Source 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=41)

**A06 · EASA • CS 25.1436 and .1438** — Examine the source and pneumatic operating conditions for each section. Reassess the provisions against the selected certification basis. [Source 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=46)

**A07 · EASA • CS 25.1529 and Appendix H** — Instructions for Continued Airworthiness (ICA). Also check which wiring requirements apply. [Source 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=68)

**A08 · EASA • Part 21, 21.A.20, .31, .33** — Demonstration of compliance, type design and test article. Easy Access, July 2024. See also 21.A.7 for ICA. [Source 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=9) · [Source 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=8)

**A09 · EASA • Part 21, 21.A.165** — Obligations of the production organisation approval holder, where applicable. Distinguish production conformity from development testing. [Source 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=13)

**A10 · SAE ARP85G • ECS for subsonic aircraft** — Design criteria and environmental conditions. Covers several cooling cycles and air treatment. [Source 1](https://doi.org/10.4271/ARP85G)

**A11 · SAE ARP217D • Installed ECS tests** — Ground and flight test criteria. Use to plan system verification in addition to unit acceptance testing. [Source 1](https://doi.org/10.4271/ARP217D)

**A12 · SAE ARP1270C • Pressurisation** — Performance and verification of cabin pressure control. Specialist reference for 21-30. [Source 1](https://doi.org/10.4271/ARP1270C)

**A13 · SAE ARP987B • Humidity and avionics** — Condensation and humidity in avionics cooling. Cross-reference 21-20, 21-70 and the integrated function. [Source 1](https://doi.org/10.4271/ARP987B)

**A14 · SAE AIR1811A / AIR4766 • Information reports** — Liquid cooling and perceived air quality respectively. No acceptance criteria have been imported. [Source 1](https://doi.org/10.4271/AIR1811A) · [Source 2](https://doi.org/10.4271/AIR4766)

SAE ARPs provide recommended engineering practices. AIRs provide background information. The programme remains responsible for test selection and acceptance criteria.

## Standards and exchange data

**B  /  Development, models, production and support**

The public summaries confirm the scope of each reference. Field mappings, programme editions and exchange rules still require agreement. This register does not claim a full audit of standards available for purchase.

**B01 · SAE ARP4754B / ARP4761A** — Aircraft and system development, safety assessment. The editions proposed for this study remain subject to acceptance. [Source 1](https://doi.org/10.4271/ARP4754B) · [Source 2](https://doi.org/10.4271/ARP4761A)

**B02 · RTCA DO-160 / DO-178C** — Equipment environmental conditions and airborne software assurance. Define categories and scope for each installation. [Source 1](https://www.rtca.org/do-160/) · [Source 2](https://www.rtca.org/do-178/)

**B03 · RTCA SC-243 • DO-254 / ED-80** — Context for airborne electronic hardware. The committee document provides background only. Consult the standard for the applicable provisions. [Source 1](https://www.rtca.org/wp-content/uploads/2026/03/SC-243-TOR-Rev-3-Approved-2026-03-10.pdf)

**B04 · OMG ReqIF 1.2** — Structured exchange of requirements, relationships and attributes. Define the exchange profile for each project. [Source 1](https://www.omg.org/spec/ReqIF/1.2)

**B05 · OMG SysML 2.0 / Systems Modeling API 1.0** — Functions, interfaces and analysis cases. Model queries and exchange where the connectors support them. [Source 1](https://www.omg.org/spec/SysML/2.0) · [Source 2](https://www.omg.org/spec/SystemsModelingAPI/1.0)

**B06 · ISO 10303-242:2025 • STEP AP242** — Product structure, geometry and manufacturing information. Check which subset the converter preserves. [Source 1](https://www.iso.org/standard/84300.html)

**B07 · ISO 10303-243:2021 • MoSSEC** — Context for studies, decisions and simulations. Retain numerical data and executable formats separately. [Source 1](https://www.iso.org/standard/72491.html)

**B08 · Modelica Association • FMI 3.0.2** — Exchange and co-simulation of dynamic models. Test the proposed profile between the selected tools. [Source 1](https://fmi-standard.org/news/2024-11-27-fmi-2.0.5-and-3.0.2/)

**B09 · ISO 23952:2020 • QIF** — Manufacturing quality and dimensional metrology. Functional measurements require a dedicated contract. [Source 1](https://www.iso.org/standard/77461.html)

**B10 · ISO 10303-239:2024 • PLCS** — Lifecycle support, structure and configuration. Assess the profile for installed items. [Source 1](https://www.iso.org/standard/78832.html)

**B11 · AIA • S-Series and support for model-based engineering** — Overview of relationships between S3000L, S4000P, S2000M and S1000D. Use the adopted specifications for the exchange. [Source 1](https://www.aia-aerospace.org/wp-content/uploads/AIA-S-Series-Support-for-MBE-White-Paper-1.pdf)

**B12 · S1000D • Issue 6, official package** — Candidate reference for schemas, Default BREX and SNS examples. Set the applicable issue, patch and rules before creating DMs. [Source 1](https://users.s1000d.org/ProductDescription.aspx?ProductID=35)

**B13 · IEC 81355-1:2024 • ICC** — Classification of information containers by information kind. Review the tables before assigning an ICC. [Source 1](https://webstore.iec.ch/en/publication/68281)

**B14 · ISO/IEC 18670:2025 • SWHID** — Intrinsic identity of software artefacts. Supplement with build, loading and verification records. [Source 1](https://www.iso.org/standard/89985.html)

Scope sources • Table 4, System 21 — Environmental control, extract supplied for this dossier. LC-A_Configurazione-di-base_SSOT-PUB.md, Q+ATLANTIDE proposal of 14 December 2026. Compiled on 16 December 2026.
