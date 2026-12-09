---
document_id: S-ATLAS-000-090
title: "000-090 — SToST and Node README Templates"
code: "000-090"
level: subdivision
group: "000-000"
role: home
profile: [governance]
agnostic: true
status: draft
version: "0.1.0"
date: "2026-12-09"
---

# 000-090 — SToST and Node README Templates

**Subdivision** of group [`000-000`](../README.md) · **Role:** home · **Profile:** governance · **Status:** draft

This node explains SToST and gives one README template per profile.

## What SToST is

SToST, *Standard of Standard*, records which external source supports a decision, and where that support stops. Each record, a **reference**, answers five questions:

| Question | Recorded as |
|---|---|
| Where and when does the decision arise? | The node and its lifecycle stage, `LC-A` to `LC-N` |
| Who decides, and what? | The reader's role and the decision |
| Which source applies? | A standard, regulation or guide, with its edition |
| How far does it go? | What the source covers, and where it stops |
| What remains to show? | The evidence needed, and the home that keeps it |

- **Event.** A new edition, an amendment or a ruling opens a review on every reference to that source.
- **Finding.** Where no source answers a decision, a finding records the gap.
- **Register.** References live in a register. The views and the block in each README are generated from it, never edited by hand.

Example: the root README lists the [references common to the whole band](../../../../README.md#common-sources-by-stage).

## Profiles and templates

A home README answers the question of its profile. Take the template of the node's primary profile; for a mixed node, add section 4 of the secondary profile's template.

| Profile | Question the README answers | Example node | Template |
|---|---|---|---|
| System | What does it do, within which boundary, and what does it exchange? | [`028-110`](../../../../020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/028-100_Energy-Carrier-Storage/028-110_Primary-Storage-Unit/README.md) Primary Storage Unit | [system.md](../../../../studies/stost/templates/system.md) |
| Structure | Which load path, which boundary with systems, and which inspection logic? | [`053-420`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/053_Fuselage/053-400_Tailcone-and-Auxiliary-Power-Module-Structure/053-420_Auxiliary-Power-Module-Mounts-and-Support-Struts/README.md) Auxiliary Power Module Mounts and Support Struts | [structure.md](../../../../studies/stost/templates/structure.md) |
| Function | What must be achieved, independently of the means? | [`077-720`](../../../../070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/077_Propulsors-Installation-and-Distributed-Integration/077-700_Propulsor-Control-and-Pitch-Systems/077-720_Rotor-Flight-Control-Cyclic-and-Collective-Pitch/README.md) Rotor Flight Control Cyclic and Collective Pitch | [function.md](../../../../studies/stost/templates/function.md) |
| Interface | What crosses between two homes, and who governs each side? | [`042-660`](../../../../040-049_Avionics-Information-Systems-and-APU/042_Integrated-Modular-Avionics/042-600_Platform-Health-and-Resource-Management/042-660_Annunciation-and-Crew-Interface-Boundary/README.md) Annunciation and Crew Interface Boundary | [interface.md](../../../../studies/stost/templates/interface.md) |
| Activity | Which tasks are performed on the product, and which instructions will they need? | [`012-110`](../../../../010-019_Ground-Handling-and-Servicing/012_Servicing/012-100_Replenishing/012-110_Energy-Carrier-Servicing/README.md) Energy Carrier Servicing | [activity.md](../../../../studies/stost/templates/activity.md) |
| Information | Which data set must exist, who produces it and who uses it? | [`008-300`](../../../../000-009_General-Information-and-Service/008_Levelling-and-Weighing/008-300_Weight-and-Balance-Reference-Data/README.md) Weight and Balance Reference Data | [information.md](../../../../studies/stost/templates/information.md) |
| Governance | Which rule holds for the schema, and how is it checked? | [`000-050`](../../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) Numbering and Structure Orientation | [governance.md](../../../../studies/stost/templates/governance.md) |
| Architecture class | What defines the class, what does it change elsewhere, and how does it compare? | [`091`](../../../../090-099_Type-Specific-Architectures-and-Expansion/091_Blended-and-Hybrid-Wing-Body-Class/README.md) Blended and Hybrid Wing Body Class | [architecture-class.md](../../../../studies/stost/templates/architecture-class.md) |

Index and pointer READMEs need no template: an index lists its children, a pointer names the home of its topic.

## Using a template

1. Start from the stub: keep its front matter, title, parent link and children table.
2. Replace each line in italics with the answer. State the need; values belong to the programme.
3. Record each external source in the SToST register; `stost_check.py <register> --project-apply .` writes the block between the markers.

Sources of this page, all plane 2 and not ratified: [method](../../../../studies/stost/STOST-SPEC-001.md) · [S-ATLAS binding](../../../../studies/stost/SATLAS-STOST-BND-001.md) · [README model](../../../../studies/SATLAS-RVW-PRP-002_readme-editorial-model_v0.2.0_2026-12-08.md) · [research brief](../../../../studies/research/SATLAS-RES-BRF-001_chapter-research-brief_v0.3.0_2026-12-09.md)
