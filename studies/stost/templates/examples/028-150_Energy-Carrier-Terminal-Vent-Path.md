---
document_id: S-ATLAS-028-150
title: "028-150 — Energy Carrier Terminal Vent Path"
code: "028-150"
level: subdivision
role: home
profile: [system, interface]
agnostic: true
status: draft
version: "0.1.0"
date: "2026-12-09"
---

# 028-150 — Energy Carrier Terminal Vent Path

**Subdivision** of group [`028-100`](../../../../020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/028-100_Energy-Carrier-Storage/README.md) · **Role:** home · **Profile:** system, interface · **Status:** draft

> **Worked example**, not the README of the node, which is still a stub. The content is the proposal of SATLAS-RVW-PRP-002 v0.2.0 §10.2, plane 2, not ratified; what that proposal does not answer reads "Not verified". From this folder, links point into the tree; in the node's folder they are relative to it.

## 1. Scope

The terminal segment of the venting route: from the aircraft-side interface of the storage venting to the discharge to the outside, as part of [`028-100`](../../../../020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/028-100_Energy-Carrier-Storage/README.md).

## 2. Boundaries

| Neighbour | What it holds | Condition that decides |
|---|---|---|
| [`028-120`](../../../../020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/028-100_Energy-Carrier-Storage/028-120_Storage-Venting-Conditioning/README.md), [`028-140`](../../../../020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/028-100_Energy-Carrier-Storage/028-140_Auxiliary-Storage-Venting-Conditioning/README.md) | Venting function and conditioning at storage | Upstream of the conditioning outlet: there. Downstream: here |
| [`026`](../../../../020-029_Core-Aircraft-Systems/026_Fire-Protection/README.md) | The hazard and its protection | A discharge location chosen here is assessed there |
| [`030`](../../../../030-039_Protection-and-Mechanical-Systems/030_Ice-and-Rain-Protection/README.md) | Ice protection of the outlet | Protection stays in `030`; the path stays here |
| [`012-110`](../../../../010-019_Ground-Handling-and-Servicing/012_Servicing/012-100_Replenishing/012-110_Energy-Carrier-Servicing/README.md) | Ground draining and venting | The ground task stays there; the path it uses is here |

| Exclusion or implication | Condition that makes it true |
|---|---|
| No discharge location is assessed here | Always: the hazard assessment belongs to `026` |
| No value appears: flows, locations, materials | Always: they are programme data (section 5) |

## 3. Relations

| Relation | Node | Note |
|---|---|---|
| Part of | [`028-100`](../../../../020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/028-100_Energy-Carrier-Storage/README.md) | Energy Carrier Storage |
| Downstream of | [`028-120`](../../../../020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/028-100_Energy-Carrier-Storage/028-120_Storage-Venting-Conditioning/README.md), [`028-140`](../../../../020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/028-100_Energy-Carrier-Storage/028-140_Auxiliary-Storage-Venting-Conditioning/README.md) | From their conditioning outlet |
| Assessed in | [`026`](../../../../020-029_Core-Aircraft-Systems/026_Fire-Protection/README.md) | The hazard of the discharge |
| Used by | [`012-110`](../../../../010-019_Ground-Handling-and-Servicing/012_Servicing/012-100_Replenishing/012-110_Energy-Carrier-Servicing/README.md) | Ground draining and venting |

## 4. System

- **Flows:** the vented carrier, from the conditioning outlet of `028-120` or `028-140` to the discharge outside; the flow ends at the outlet, which is a boundary.
- **Functions realized:** the discharge of the vented carrier to the outside. Not verified: the home of this function.
- **Modes:** normal and failure discharge; on ground, draining and venting through `012-110`.
- **Interfaces:** the penetration of the structure and the heating of the outlet, below.
- **Maintenance:** inspection of the outlets and isolation of a blocked path (section 7).

### Interface, secondary profile

- **Side A:** this node, `028-150`.
- **Side B:** the structure, by installation (programme data), and [`030`](../../../../030-039_Protection-and-Mechanical-Systems/030_Ice-and-Rain-Protection/README.md).

| Item | Kind | Direction | Governing home | Condition |
|---|---|---|---|---|
| Penetration and attachment | load | From the path into the structure | The structure governs the penetration; `028-150` governs the path | Set by the installation, programme data |
| Heat to the outlet | energy | From `030` to the outlet | `030` | Where the outlet is protected against ice |

## 5. Programme data

| Data | The programme supplies it in | Needed for |
|---|---|---|
| Carrier class | Its energy-carrier record, [`000-460`](../../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-460_Energy-Carrier-and-Ground-Infrastructure/README.md) | The hazard case, assessed in `026` |
| Discharge flows, in normal and failure cases | Not verified | Showing the venting behaviour (section 7) |
| Outlet location | Its definition of stations (`006-200` grammar) | Placing the outlet and the penetration (section 7) |
| Materials | Not verified | Not verified |

## 6. Sustainability

| Mechanism | Metric | Boundary of analysis | Comparison base | Declared in |
|---|---|---|---|---|
| Vented carrier is energy lost and, depending on the carrier, an emission | Vented mass per flight and per day on ground | Aircraft, from storage to outlet | Declared by the programme | [`000-470`](../../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-470_Environmental-Objectives-and-Well-to-Wake/README.md) |

## 7. Lifecycle and information needs

| Stage | Reader or owner | Decision or activity | Information or evidence | Home |
|---|---|---|---|---|
| `LC-B`–`LC-C` | Integration engineer | Place the outlet and the penetration | Interface rows above | This node, structure |
| `LC-D`, `LC-G`, `LC-J` | Safety and test | Show venting behaviour and the hazard case | Evidence classes; hazard assessment | Programme; `026` |
| `LC-M` | Technician | Inspect outlets; isolate a blocked path | Fault-isolation need; recipient: maintenance personnel | Programme publication |

## 8. Children

None: this node is a leaf.

## Evidence and references

- Doctrine, plane 2: none; the node is new in this tree. Q-plus-A at commit `4da4efd` has no folder for it.
- Content, plane 2: SATLAS-RVW-PRP-002 v0.2.0 §10.2, whose boundaries follow the v2.3 package README of `028-150`; a proposal not ratified.
- When the node joins the band register, `stost_check.py --project-apply` writes its block between the markers below.

<!-- SToST:begin node=028-150 register=studies/research/band/stost_band.yaml views=studies/research/band/stost_band_views.md -->
<!-- SToST:end -->

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-09 | Worked example, from PRP-002 §10.2 |
