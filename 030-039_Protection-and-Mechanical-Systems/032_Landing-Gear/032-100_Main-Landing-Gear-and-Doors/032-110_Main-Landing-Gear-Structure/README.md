---
document_id: S-ATLAS-032-110
title: "032-110 — Main Landing Gear Structure"
code: "032-110"
level: subdivision
role: home
profile: [structure]
agnostic: true
status: draft
version: "0.3.1"
date: "2026-12-10"
---

# 032-110 — Main Landing Gear Structure

**Subdivision** of group [`032-100`](../README.md) · **Role:** home · **Profile:** structure · **Status:** draft

## 1. Scope

The structure of the main landing gear: the main leg and its attachments, with the load paths that take the landing, braking and side loads from the wheels to the airframe. Use it to trace a load case from the wheels to the reactions at the airframe, and to find the evidence behind those reactions. The node also holds the validation of the landing-load model, by the reactions and the stroke measured while the leg absorbs the energy of landing. It describes a class of structure, at the level of a subdivision of [`032-100`](../README.md); how many legs a programme has, and where they stand, is programme data.

## 2. Boundaries

| Neighbour | What it holds | Condition that decides |
|---|---|---|
| [`032-120`](../032-120_Main-Landing-Gear-Doors/README.md) | The doors of the main gear: their hinges, latches and supporting structure, and their clearance | A part that closes the bay is there. A part that carries the loads of the leg is here. Where the leg carries a door, the loads that the door puts into the leg are accounted here |
| [`032-210`](../../032-200_Nose-Landing-Gear-and-Doors/032-210_Nose-Landing-Gear-Structure/README.md), [`032-700`](../../032-700_Supplementary-Gear/README.md) | The nose leg and its attachments; landing gear in addition to the main and nose gear | The leg decides: main here, nose at `032-210`, any other at `032-700` |
| [`032-000`](../../032-000_General-Landing-Gear/README.md) | What applies to the whole gear: the configurations, modes and failure assumptions that all the gear analyses share, the common installation envelope, the failure of the gear in overload and the interfaces with the aircraft | A question about every leg, or about what a failed leg does to adjacent structure and systems, is there. Its routes send the reader here for the load paths and attachments of the main leg |
| [`032-300`](../../032-300_Extension-and-Retraction/README.md), [`032-310`](../../032-300_Extension-and-Retraction/032-310_Main-Gear-Extension-Retraction-Electric-EMA/README.md) | Extension and retraction: the sequence, the interlocks and the actuators of the main gear | Producing or restraining the motion of the leg is there. The loads that the mechanism puts into the leg are accounted here. Not verified: the home of a member that carries the ground loads and also locks the leg |
| [`032-400`](../../032-400_Wheels-and-Brakes/README.md), [`032-490`](../../032-400_Wheels-and-Brakes/032-490_Wheels-Brakes-and-Tyres/README.md) | The allocation of stopping, holding, heat and wheel loads; the wheels, brakes and tyres as rated equipment | The equipment and its ratings are there. The loads that it delivers to the leg are an input here |
| [`057-330`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/057_Wings/057-300_Outer-Wing-and-Transitions/057-330_Landing-Gear-Support-Fittings/README.md) | The attachment fittings of a wing-mounted landing gear and their backup structure | `032` owns the system and `057-330` the fittings, as the doctrine of `057` says. The leg up to its attachment is here; the fitting and the structure behind it are there |
| [`053-230`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/053_Fuselage/053-200_Center-Fuselage-Structure/053-230_Main-Landing-Gear-Wheelwell-and-Sealing/README.md) | The wheel well of the main gear and its sealing | The bay, as fuselage structure, is there. The leg that it houses is here |
| [`004-100`](../../../../000-009_General-Information-and-Service/004_Airworthiness-Limitations/004-100_Structural-Airworthiness-Limitations/README.md), [`005-100`](../../../../000-009_General-Information-and-Service/005_Time-Limits-and-Maintenance-Checks/005-100_Time-Limits-and-Life-Limited-Parts/README.md), [`005-500`](../../../../000-009_General-Information-and-Service/005_Time-Limits-and-Maintenance-Checks/005-500_Unscheduled-and-Conditional-Inspections/README.md) | The structural airworthiness limitations, the life-limited parts and the inspections that an event calls for | A limit, a life or an inspection of the leg is recorded there. Not verified: which of them the leg needs; this node registers no decision for them |

| Exclusion or implication | Condition that makes it true |
|---|---|
| No load, factor, stroke, mass or material value appears here | Always: they are programme data (section 5) |
| No requirement of an external source is restated here | Always: each reference points to its text, and its card says what it covers and where it stops |
| A reference to an airworthiness code, B98 to B101, applies to a programme | Only where the certification basis decided at [`000-480`](../../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-480_Certification-Basis-and-Special-Conditions/README.md) names that code |
| The failure of the leg in overload is assessed at `032-000`, not here | Always: `032-000` holds the decision, with [B96](../../../../studies/research/band/stost_band_views.md#b96) and [B97](../../../../studies/research/band/stost_band_views.md#b97), and points here for the load paths and attachments. Those references name one energy carrier; for another, the programme assesses the equivalent hazard |

## 3. Relations

| Relation | Node | Note |
|---|---|---|
| Part of | [`032-100`](../README.md) | Main Landing Gear and Doors, an index: it opens this node for load paths and attachments, and `032-120` for the doors |
| Interfaces with | [`057-330`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/057_Wings/057-300_Outer-Wing-and-Transitions/057-330_Landing-Gear-Support-Fittings/README.md) | Load, from the leg into the wing, where the gear is wing-mounted. Not verified: which side governs the interface |
| Interfaces with | [`032-490`](../../032-400_Wheels-and-Brakes/032-490_Wheels-Brakes-and-Tyres/README.md) | Load, from the wheels, brakes and tyres into the leg |
| Interfaces with | [`032-310`](../../032-300_Extension-and-Retraction/032-310_Main-Gear-Extension-Retraction-Electric-EMA/README.md) | Load, between the actuators of extension and retraction and the leg |
| Assessed in | [`032-000`](../../032-000_General-Landing-Gear/README.md) | The failure of the gear in overload, and the configurations that the loads analyses share |
| Evidence classes in | [`032-900`](../../032-900_Chapter-Closure-Evidence-Glossary-and-Register/README.md) | The closure of the chapter, a stub today, lists the classes of evidence and the node that states each need. This node states three: the loads analysis, the credibility assessment of the model, and the drop and shock-absorption test records |
| Realizes | Not verified | No node of [INDEX.md](../../../../INDEX.md) was found that states the absorption of landing energy as a function |

## 4. Structure

```mermaid
flowchart LR
    W["Wheels, brakes and tyres<br/>032-490"] -- "ground reactions" --> L["Main leg and its attachments<br/>032-110"]
    L -- "wing-mounted gear" --> F["Landing gear support fittings<br/>057-330"]
    L -. "any other mounting" .-> N["Not verified:<br/>the node that receives the loads"]
```

- **Load path:** The ground reactions enter at the wheels, which `032-490` holds, pass through the main leg and leave at its attachments. On a wing-mounted gear the path ends at the support fittings of `057-330`. Not verified: the node where it ends when another structure receives the leg. In the fuselage, [`053-230`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/053_Fuselage/053-200_Center-Fuselage-Structure/053-230_Main-Landing-Gear-Wheelwell-and-Sealing/README.md) holds the wheel well and its sealing, and [`053-800`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/053_Fuselage/053-800_Pressure-Bulkheads-and-Major-Attach-Fittings/README.md) the major attach fittings, where the only node for gear fittings, [`053-830`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/053_Fuselage/053-800_Pressure-Bulkheads-and-Major-Attach-Fittings/053-830_Forward-Fuselage-Landing-Gear-Fittings/README.md), names the forward fuselage. For each governing case, the analyst of the receiving structure needs the reaction at each attachment with its point of application, its axes and its signs, declared as [`000-300`](../../../../000-009_General-Information-and-Service/000_General/000-300_Vocabulary-Units-and-Reference-Frames/README.md) asks.
- **Structural class:** A leg that carries the ground loads and absorbs the energy of landing; both are decisions of this node (section 7). Proposed: the material family enters the class only where it changes the inspection or the damage-tolerance logic. Not verified: whether it does here; neither the doctrine nor the chapter record names a family.
- **Damage tolerance:** Not verified: the approach. No decision on fatigue or damage tolerance is registered at this node, and the register holds no reference for one. Whatever the approach, the programme records, for each critical member and joint, the basis of its inspection or of its replacement. The homes of the results exist: `004-100` for the structural airworthiness limitations and `005-100` for the life-limited parts.
- **Attachments:** each with the node that holds the other side:
  - the airframe: `057-330` for a wing-mounted gear, as the load path says;
  - the wheels, brakes and tyres: `032-490`;
  - the actuators of extension and retraction: `032-310`;
  - Not verified: the other systems that the leg carries. Candidates in the chapter are the doors of `032-120`, the sensing of [`032-610`](../../032-600_Position-and-Warning/032-610_Landing-Gear-Indicating/README.md) and [`032-620`](../../032-600_Position-and-Warning/032-620_Air-Ground-Weight-on-Wheels/README.md), the health monitoring of [`032-970`](../../032-900_Chapter-Closure-Evidence-Glossary-and-Register/032-970_Gear-and-Brake-Health-Monitoring/README.md) and the taxi drive of [`032-990`](../../032-900_Chapter-Closure-Evidence-Glossary-and-Register/032-990_Electric-Taxi-Drive/README.md); the installation decides, and it is programme data.
- **Inspection access:** Not verified: the inspection logic and the access that it needs; no decision on inspection is registered at this node (section 7, `LC-M`). Access is declared by zone, a zone being effectivity under the grammar of [`006-200`](../../../../000-009_General-Information-and-Service/006_Dimensions-and-Areas/006-200_Stations-Zones-and-Major-Areas/README.md); no station appears here.

## 5. Programme data

| Data | The programme supplies it in | Needed for | SBS view |
|---|---|---|---|
| The item of the product classified under this node, with the revision that each analysis and each test refers to | Its product definition, under revision control | Tying the evidence of section 7 to the configuration that it describes | Product (PBS) |
| The mounting of the main gear, with the structure that receives it, and the definition of its attachment interface, with the points at which the leg passes its reactions to that structure | Its interface definition, as the route of `032-000` says | The load path of section 4 | Interface and installation (IBS) |
| The axes, origin and signs in which the reactions at each attachment are declared | Its data dictionary, as `000-300` asks ([B44](../../../../studies/research/band/stost_band_views.md#b44) to [B47](../../../../studies/research/band/stost_band_views.md#b47)) | Passing the reactions from the analysis of the leg to that of the receiving structure | — |
| The landing, braking and side load cases, with the configurations and failure assumptions shared at `032-000` | Its loads analysis | The loads that govern the leg (section 7, `LC-D`) | Evidence (EBS) |
| The landing-load model that the analysis used: its identifier, its revision and the reference to the copy that the programme controls | Not verified: the record that identifies the model; no home is registered for it | Reproducing the loads of section 7 (`LC-D`) and the predictions that the tests are compared with (`LC-G`) | — |
| The credibility assessment of that model, with the revision that it assesses and its intended use | Its verification plan | The credibility of the model (section 7, `LC-D`) | Evidence (EBS) |
| The test configuration, the reactions and the stroke measured in the drop and shock-absorption tests, and the predictions of the model for the same configuration | Its qualification records, linked to the revision of the model | The validation of the model, and the range of landing conditions that the tests support (section 7, `LC-G`) | Evidence (EBS) |
| The certification basis | Its record of [`000-480`](../../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-480_Certification-Basis-and-Special-Conditions/README.md) | Knowing which references of this node apply | — |
| The zones of the leg and of its bay | Its definition of stations and zones (`006-200` grammar) | Inspection access (section 4) | Interface and installation (IBS) |
| The mass of the main gear structure against its target, where the programme controls that mass as a technical performance measure | Its record of the measure | The first mechanism of section 6 | Technical performance (TPMS) |

The fourth column is a trial of this draft: the README model has three columns, and this one is optional. For a programme that keeps a System Breakdown Structure (SBS), it names the view through which a reader finds the datum. The view is not the home: the record stays where the second column says, and the `Home` cells of section 7 keep naming it. The profile suggests the views to examine first, here the product, the interface and installation, and the evidence breakdowns. A view is published only where a datum of this table has one, and a dash means that this draft proposes none. The link from an item of the product to this node is declared downstream, in the PBS record of the programme ([PRP-002](../../../../studies/SATLAS-RVW-PRP-002_readme-editorial-model_v0.4.0_2026-12-10.md#93-saying-a-thing-once) §9.3). No view is proposed for the model: it belongs to the programme ([PRP-002](../../../../studies/SATLAS-RVW-PRP-002_readme-editorial-model_v0.4.0_2026-12-10.md#83-models-and-digital-twins) §8.3), and no source read says where its controlled copy is found. For the structures range, how a breakdown structure references an address of the taxonomy is the subject of [`059-120`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/059_Programme-Structural-Interfaces/059-100_Downstream-Mapping-Model/059-120_Product-Breakdown-Interface/README.md), under the mapping model of [`059-100`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/059_Programme-Structural-Interfaces/059-100_Downstream-Mapping-Model/README.md); both are stubs today. Not verified: the home of the mapping between profiles and views for a node outside that range, as this one is.

## 6. Sustainability

| Mechanism | Metric | Boundary of analysis | Comparison base | Declared in |
|---|---|---|---|---|
| The mass of the leg adds to the mass of the aircraft, and with it to the energy that each flight uses | Mass of the main gear structure, per aircraft | The structure of this node, from its attachments to the interface with `032-490`; the energy is assessed at aircraft level | Declared by the programme | [`000-470`](../../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-470_Environmental-Objectives-and-Well-to-Wake/README.md) |
| The life of the leg, and the choice between repairing and replacing a part, decide the material consumed over the life of the aircraft | Mass of the parts replaced over a declared operating life | The parts of the main leg, from entry into service to retirement | Declared by the programme | [`000-470`](../../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-470_Environmental-Objectives-and-Well-to-Wake/README.md) |

Both mechanisms are proposed in this draft: neither the doctrine nor the chapter record states one. The band reference on disassembly, reuse and recycling at retirement ([B27](../../../../studies/research/band/stost_band_views.md#b27)) reaches structure nodes as a candidate; [`032-490`](../../032-400_Wheels-and-Brakes/032-490_Wheels-Brakes-and-Tyres/README.md) confirms it for wheels, brakes and tyres, and this node does not.

## 7. Lifecycle and information needs

| Stage | Reader or owner | Decision or activity | Information or evidence | Home |
|---|---|---|---|---|
| `LC-A` | Systems engineering lead | While the mounting arrangement is open, which airframe structure receives the main-leg reactions, and through which attachments? | A comparison of the candidate load paths and of their interfaces | Programme design definition; [`057-330`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/057_Wings/057-300_Outer-Wing-and-Transitions/057-330_Landing-Gear-Support-Fittings/README.md) when the wing receives the leg |
| `LC-B` | Structural designer | Define where the main leg attaches and which path its loads take to the airframe. The routes of `032-100` and `032-000` send their readers here for it | The load path and the attachments of section 4; the interface definition of the programme | This node; [`057-330`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/057_Wings/057-300_Outer-Wing-and-Transitions/057-330_Landing-Gear-Support-Fittings/README.md) for a wing-mounted gear; [`032-000`](../../032-000_General-Landing-Gear/README.md) for the failure in overload ([B96](../../../../studies/research/band/stost_band_views.md#b96), [B97](../../../../studies/research/band/stost_band_views.md#b97)) |
| `LC-D` | Loads analyst | Which landing, braking and side loads govern the main leg and its attachments? | The loads analysis of the main leg, with the case that governs each attachment (B98, B99) | Programme loads analysis |
| `LC-D` | Modelling and simulation credibility lead | How is the credibility of the landing-load model established? | The credibility assessment of the model, with its revision and its intended use (B11, a band reference that this node confirms) | Programme verification plan |
| `LC-G` | Equipment qualification lead | Do the measured reactions and stroke validate the landing-load model? | The drop and shock-absorption test records, against the predictions of the model for the same configuration, with the range of landing conditions that the tests support (B100, B101, B102) | Programme qualification records |

The stages follow [PRP-002](../../../../studies/SATLAS-RVW-PRP-002_readme-editorial-model_v0.4.0_2026-12-10.md#71-stages-to-examine-first) §7.1, which asks the author of a load-bearing structure to examine `LC-D` and `LC-G` first, then `LC-C` and `LC-M`, and `LC-A` while the transfer of loads from the leg to the structure is still to be chosen. The `LC-D` and `LC-G` rows are registered. The `LC-A` and `LC-B` rows are proposed in this draft: `LC-A` as §7.1 asks, with the reader and the home that [`032-700`](../../032-700_Supplementary-Gear/README.md) has for its own `LC-A` decision; `LC-B` from the routes. Three stages were examined and have no row, because no decision, owner and evidence are registered or proposed for them at this node ([STOST-SPEC-001](../../../../studies/stost/STOST-SPEC-001.md) §2):

- `LC-C`: the detail design of the leg and of its attachments.
- `LC-I`: the closure of the installation interface with the airframe, which PRP-002 §4.2 names for a structure.
- `LC-M`: the limits, lives and inspections of the leg in service. Their homes are `004-100`, `005-100` and `005-500`; [`001-200`](../../../../000-009_General-Information-and-Service/001_Maintenance-Policy/001-200_Maintenance-Programme-Structure-MSG-3/README.md) structures the analysis that selects the scheduled tasks, and `032-970` holds the health monitoring of the gear. The band reference on continuing airworthiness ([B20](../../../../studies/research/band/stost_band_views.md#b20)) reaches this node as a candidate and is not confirmed here.

Not verified: the information needs of the node, such as the instructions that an inspection of the leg needs, with their sources and their recipient. They follow from the decisions that are missing at `LC-M`.

## 8. Children

None: this node is a leaf.

## Evidence and references

- Doctrine, plane 2: [`032-110-Main-landing-gear-structure`](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/030-039_Protection-and-Mechanical-Systems/032_Landing-Gear/032-110-Main-landing-gear-structure), Q-plus-A at commit `4da4efd`. The file holds the title, the layer `STD` and a stub note. It states nothing else, so no sentence of this README comes from it.
- Doctrine of the neighbours, plane 2: the boundary summary of [`057_Wings`](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/057_Wings), with [`057-300_Outer-Wing-and-Transitions`](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/057_Wings/057-300_Outer-Wing-and-Transitions) and [`057-330_Landing-Gear-Support-Fittings`](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/057_Wings/057-300_Outer-Wing-and-Transitions/057-330_Landing-Gear-Support-Fittings), Q-plus-A at commit `4da4efd`: `032` owns the system, `057-330` the fittings.
- Chapter record, plane 2, with its sources in plane 1: [SATLAS-RES-032-001 v0.3.0](../../../../studies/research/032/SATLAS-RES-032-001_chapter-032-decisions-and-sources_v0.3.0_2026-12-09.md), whose structure the authority adopted on 2026-12-09. It gives the role and the profile of this node (§2), its three decisions (§3), the limits of its references (§4), the confirmation of B11 (§5) and the routes that lead here (§8).
- README model, plane 2: [SATLAS-RVW-PRP-002 v0.4.0](../../../../studies/SATLAS-RVW-PRP-002_readme-editorial-model_v0.4.0_2026-12-10.md), ratified on 2026-12-09: the common core (§6) and the profile `structure` (§7); §7.1, decision D8 of 2026-12-10, for the stages examined first.
- Definition, plane 2, a proposal not ratified: the row of this node in [DEFINITIONS.md](../../../../DEFINITIONS.md), which section 1 expands.
- Breakdown views, plane 2: the rule `QATL-PROGRAMME-SEPARATION-001` of the [Q+ATLANTIDE README](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/README.md), Q-plus-A at commit `4da4efd`, by which a programme references the nodes of the taxonomy through its impact studies, its PBS, FBS, IBS and EBS records, its data-module mappings and its evidence. The [root README](https://github.com/AmedeoPelliccia/q-plus-a/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/README.md#programme-models-and-breakdown-structures) of Q-plus-A at the same commit lists eleven views of an SBS, with the requirements breakdown (ReqBS) and the technical performance measurement (TPMS) among them, in a section that speaks of a programme. The doctrine of [`059_Programme-Structural-Interfaces`](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/059_Programme-Structural-Interfaces), of [`059-100_Downstream-Mapping-Model`](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/059_Programme-Structural-Interfaces/059-100_Downstream-Mapping-Model) and of [`059-120_Product-Breakdown-Interface`](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/050-059_Primary-Structures-and-Programme-Interfaces/059_Programme-Structural-Interfaces/059-100_Downstream-Mapping-Model/059-120_Product-Breakdown-Interface), Q-plus-A at commit `4da4efd`, states for the structures range the mapping chain and how breakdown structures reference the addresses of the taxonomy. Not verified: an agnostic definition of each view; none was found at that commit.
- Proposed in this draft, plane 2, by the author and for the technical review: the conditions on doors and on motion in section 2, the criterion for the material family and the basis of inspection or replacement in section 4, the two mechanisms of section 6, the `LC-A` and `LC-B` rows of section 7, and the detail added to the evidence in sections 5 and 7: the revision of the model, the test configuration and the range that the tests support. Also proposed, after the audit of 2026-12-10: the column `SBS view` of section 5 with the view of each row, the two rows on the item of the product and on the mass under control, and the points of application in the interface definition. After the audit of version 0.3.0: the row of the model, with its identifier, its revision and its controlled copy, apart from the row of its credibility assessment; and the condition stated in the `LC-A` question. None is in the doctrine, and none is registered.
- External sources, plane 1: only through the SToST references of the block below, each with its edition, its coverage and its limit.

<!-- SToST:begin node=032-110 register=studies/research/band/stost_band.yaml views=studies/research/band/stost_band_views.md -->
<!-- Generated by stost_check.py --project-apply. Edit the register, not this block. -->

| Stage | Life Cycle Stage definition | Reader | Decision | Evidence needed | Home and reference |
|---|---|---|---|---|---|
| LC-D | Analysis / Verification Design | Loads analyst | Which landing, braking and side loads govern the main leg and its attachments? | Loads analysis of the main leg, with the cases that govern. | Programme loads analysis · [B99 · CS-25](../../../../studies/research/band/stost_band_views.md#b99) |
| LC-D | Analysis / Verification Design | Loads analyst | Which landing, braking and side loads govern the main leg and its attachments? | Loads analysis of the main leg, with the cases that govern. | Programme loads analysis · [B98 · 14 CFR Part 25](../../../../studies/research/band/stost_band_views.md#b98) |
| LC-G | Qualification | Equipment qualification lead | Do the measured reactions and stroke validate the landing-load model? | Drop and shock-absorption test records against the load model. | Programme qualification records · [B102 · FAA AC 25.723-1](../../../../studies/research/band/stost_band_views.md#b102) |
| LC-G | Qualification | Equipment qualification lead | Do the measured reactions and stroke validate the landing-load model? | Drop and shock-absorption test records against the load model. | Programme qualification records · [B101 · CS-25](../../../../studies/research/band/stost_band_views.md#b101) |
| LC-G | Qualification | Equipment qualification lead | Do the measured reactions and stroke validate the landing-load model? | Drop and shock-absorption test records against the load model. | Programme qualification records · [B100 · 14 CFR Part 25](../../../../studies/research/band/stost_band_views.md#b100) |

Inherited from [S-ATLAS](../../../../README.md): 19 references, 1 reviewed at this node.

- `B11` kept: The landing-load model is validated by measured reactions and stroke (LC-G); the credibility of that model is the question of B11, as the proposal says.

**Open**

- `B19` · review open: `annex19-amdt2`

Register [stost_band.yaml](../../../../studies/research/band/stost_band.yaml) · Views [stost_band_views.md](../../../../studies/research/band/stost_band_views.md#032-110--main-landing-gear-structure)
<!-- SToST:end -->

## Change log

| Version | Date | Change |
|---|---|---|
| 0.3.1 | 2026-12-10 | After the audit of version 0.3.0. Section 5 separates the landing-load model, with its identifier, its revision and the copy that the programme controls, from the assessment of its credibility, which alone has the evidence view. The `LC-A` row states its condition in the question. The home of the mapping between profiles and views is left open: `059-100` is no longer proposed, because the doctrine of chapter `059` speaks of the structures range |
| 0.3.0 | 2026-12-10 | Trial proposed by the audit of 2026-12-10: an optional fourth column in section 5, `SBS view`, names the view of a System Breakdown Structure through which a reader finds each datum. The record that holds the datum stays in the second column and in the `Home` cells of section 7, which do not change. Two rows added and tagged as proposed: the item of the product with its revision, and the mass under control. `059-100` proposed as the home of the mapping. The README model is not changed |
| 0.2.0 | 2026-12-10 | After the comparison with three alternative drafts of the node. Pointers that the repository supports: the closure `032-900` for the classes of evidence, `000-300` for the declared axes. Proposed and tagged as such: two boundary conditions, the criterion for the material family, two sustainability mechanisms, an `LC-A` row. Sharper evidence in sections 5 and 7; fewer repetitions |
| 0.1.0 | 2026-12-10 | First draft from the stub, built from SATLAS-RES-032-001 v0.3.0 under PRP-002 v0.4.0. The doctrine of the node is a stub; what the repository does not answer reads Not verified |

Up: [`032-100`](../README.md) · [S-ATLAS](../../../../README.md)
