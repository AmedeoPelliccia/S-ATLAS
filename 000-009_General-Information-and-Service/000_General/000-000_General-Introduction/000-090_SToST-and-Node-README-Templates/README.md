---
document_id: S-ATLAS-000-090
title: "000-090 — SToST and Node README Templates"
code: "000-090"
level: subdivision
group: "000-000"
role: pointer
agnostic: true
status: draft
version: "0.2.2"
date: "2026-12-09"
---

# 000-090 — SToST and Node README Templates

**Subdivision** of group [`000-000`](../README.md) · **Role:** pointer · **Status:** draft

The SToST method and the README model, ratified by the authority on 2026-12-09, live in `studies/`, with the README templates. This page says what SToST is and which template to take. Agents and scripts follow [AGENTS.md](../../../../AGENTS.md).

## What SToST is

SToST, *Standard of Standard*, records which external source supports a decision, and where that support stops. Each record, a **reference**, answers five questions:

| Question | Recorded as |
|---|---|
| Where and when does the decision arise? | The node and its lifecycle stage, `LC-A` to `LC-N` |
| Who decides, and what? | The reader's role and the decision |
| Which source supports it? | A standard, regulation or guide, with its edition |
| How far does it go? | What the source covers, and where it stops |
| What remains to show? | The evidence needed, and the home that keeps it |

- **Event.** A new edition, an amendment or a ruling opens a review on every reference to that source.
- **Finding.** Where no source answers a decision, a finding records the gap.
- **Register.** References live in a register. The views and the block in each README are generated from it, never edited by hand.

SToST states pertinence at class level. The programme decides applicability, the edition it adopts and the credit it seeks, with the competent authority.

Example: the root README lists the [references common to the whole band](../../../../README.md#common-sources-by-stage).

## Profiles and templates

A home README answers the question of its profile. Take the template of the node's primary profile. A mixed node with children gives each profile to the child that is its home and keeps scope, boundaries and the shared core; a mixed leaf takes a secondary profile only when it brings a question that the primary does not answer, and then adds its minimal sections or a pointer to their home.

| Profile | Question the README answers | Node of this profile | Template |
|---|---|---|---|
| System | What does it do, within which boundary, and what does it exchange? | [`028-110`](../../../../020-029_Core-Aircraft-Systems/028_Energy-Carrier-Storage-and-Distribution/028-100_Energy-Carrier-Storage/028-110_Primary-Storage-Unit/README.md) Primary Storage Unit | [system.md](../../../../studies/stost/templates/system.md) |
| Structure | Which load path, which boundary with systems, and which inspection logic? | [`053-420`](../../../../050-059_Primary-Structures-and-Programme-Interfaces/053_Fuselage/053-400_Tailcone-and-Auxiliary-Power-Module-Structure/053-420_Auxiliary-Power-Module-Mounts-and-Support-Struts/README.md) Auxiliary Power Module Mounts and Support Struts | [structure.md](../../../../studies/stost/templates/structure.md) |
| Function | What must be achieved, independently of the means? | [`077-720`](../../../../070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/077_Propulsors-Installation-and-Distributed-Integration/077-700_Propulsor-Control-and-Pitch-Systems/077-720_Rotor-Flight-Control-Cyclic-and-Collective-Pitch/README.md) Rotor Flight Control Cyclic and Collective Pitch | [function.md](../../../../studies/stost/templates/function.md) |
| Interface | What crosses between two homes, and who governs each side? | [`042-660`](../../../../040-049_Avionics-Information-Systems-and-APU/042_Integrated-Modular-Avionics/042-600_Platform-Health-and-Resource-Management/042-660_Annunciation-and-Crew-Interface-Boundary/README.md) Annunciation and Crew Interface Boundary | [interface.md](../../../../studies/stost/templates/interface.md) |
| Activity | Which tasks are performed on the product, and which instructions will they need? | [`012-110`](../../../../010-019_Ground-Handling-and-Servicing/012_Servicing/012-100_Replenishing/012-110_Energy-Carrier-Servicing/README.md) Energy Carrier Servicing | [activity.md](../../../../studies/stost/templates/activity.md) |
| Information | Which data set must exist, who produces it and who uses it? | [`008-300`](../../../../000-009_General-Information-and-Service/008_Levelling-and-Weighing/008-300_Weight-and-Balance-Reference-Data/README.md) Weight and Balance Reference Data | [information.md](../../../../studies/stost/templates/information.md) |
| Governance | Which rule holds for the schema, and how is it checked? | [`000-050`](../../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) Numbering and Structure Orientation | [governance.md](../../../../studies/stost/templates/governance.md) |
| Architecture class | What defines the class, what does it change elsewhere, and how does it compare? | [`091`](../../../../090-099_Type-Specific-Architectures-and-Expansion/091_Blended-and-Hybrid-Wing-Body-Class/README.md) Blended and Hybrid Wing Body Class | [architecture-class.md](../../../../studies/stost/templates/architecture-class.md) |

The nodes of the table are still stubs. Two worked examples show finished READMEs: [`008-200`, activity](../../../../studies/stost/templates/examples/008-200_Levelling.md) and [`028-150`, system and interface](../../../../studies/stost/templates/examples/028-150_Energy-Carrier-Terminal-Vent-Path.md).

The other roles have a template of their own; an index, a pointer or a closure may stay short:

| Role | When | Template |
|---|---|---|
| Closure | The group `NNN-900` of a chapter: evidence classes, glossary, register | [closure.md](../../../../studies/stost/templates/closure.md) |
| Template | A record that a programme fills, such as `000-400` | [record-template.md](../../../../studies/stost/templates/record-template.md) |
| Index | Children only, each the home of one profile or an index | [index.md](../../../../studies/stost/templates/index.md) |
| Pointer | The topic lives elsewhere, under a stated condition | [pointer.md](../../../../studies/stost/templates/pointer.md) |

## Using a template

1. Generate the skeleton from the stub: `python3 -B tools/draft_readme.py skeleton CODE --role ROLE`; a home or a template adds `--profile PRIMARY`, then any secondary profile. It keeps the stub's code, title, parent link, source and children. Without a shell, copy the template, keep those from the stub and replace `CODE` with the code of the folder.
2. Replace each line in italics with the answer, from the doctrine in Q-plus-A; where it is silent, write `Not verified`. State the need: values and applicability belong to the programme.
3. Record each external source in a SToST register. The skeleton's `--register` and `--views` set the begin marker; `python3 -B studies/stost/stost_check.py <register> --project-apply .` writes the block.
4. Check with `python3 -B tools/check_readme.py <README>`; rebuild the index with `python3 -B tools/build_stubs.py . --index --apply`, because the node leaves the stub status; then run `python3 -B tools/satlas_lint.py .`.

Sources of this page, all plane 2, ratified by the authority on 2026-12-09: [method](../../../../studies/stost/STOST-SPEC-001.md) · [S-ATLAS binding](../../../../studies/stost/SATLAS-STOST-BND-001.md) · [README model](../../../../studies/SATLAS-RVW-PRP-002_readme-editorial-model_v0.4.0_2026-12-10.md) · [research brief](../../../../studies/research/SATLAS-RES-BRF-001_chapter-research-brief_v0.4.0_2026-12-09.md) · [agent rules](../../../../AGENTS.md)
