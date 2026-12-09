---
document_id: S-ATLAS-008-200
title: "008-200 — Levelling"
code: "008-200"
level: group
role: home
profile: [activity]
agnostic: true
status: draft
version: "0.1.0"
date: "2026-12-09"
---

# 008-200 — Levelling

**Group** of chapter [`008`](../../../../000-009_General-Information-and-Service/008_Levelling-and-Weighing/README.md) · **Role:** home · **Profile:** activity · **Status:** draft

> **Worked example**, not the README of the node, which is still a stub. The content is the proposal of SATLAS-RVW-PRP-002 v0.2.0 §10.1, plane 2, not ratified; what that proposal does not answer reads "Not verified". From this folder, links point into the tree; in the node's folder they are relative to it.

## 1. Scope

Bringing the aircraft to the reference attitude for weighing, rigging and checks.

## 2. Boundaries

| Neighbour | What it holds | Condition that decides |
|---|---|---|
| [`008-100`](../../../../000-009_General-Information-and-Service/008_Levelling-and-Weighing/008-100_Weighing-and-Balancing/README.md) | Weighing | A weighing that needs the reference attitude points here for it |
| [`006-200`](../../../../000-009_General-Information-and-Service/006_Dimensions-and-Areas/006-200_Stations-Zones-and-Major-Areas/README.md) | Grammar of stations and reference points | The points themselves are programme data |
| [`007-100`](../../../../000-009_General-Information-and-Service/007_Lifting-and-Shoring/007-100_Jacking-Points-and-Procedures/README.md) | Jacking points and procedures | When levelling uses jacks, the jacking task stays in `007-100` |

| Exclusion or implication | Condition that makes it true |
|---|---|
| No reference point and no tolerance appears here | Always: they are programme data, under the grammar of `006-200` |
| No procedure step appears here | Always: the instruction lives in the programme publication |

## 3. Relations

| Relation | Node | Note |
|---|---|---|
| Part of | [`008`](../../../../000-009_General-Information-and-Service/008_Levelling-and-Weighing/README.md) | Levelling and Weighing |
| Serves | [`008-100`](../../../../000-009_General-Information-and-Service/008_Levelling-and-Weighing/008-100_Weighing-and-Balancing/README.md) | A weighing needs the reference attitude |
| Uses | [`007-100`](../../../../000-009_General-Information-and-Service/007_Lifting-and-Shoring/007-100_Jacking-Points-and-Procedures/README.md) | When levelling uses jacks |

## 4. Activity

| Task | Trigger and conditions | Instruction, sources and recipient | Equipment and hazard classes | Nodes acted upon |
|---|---|---|---|---|
| Level the aircraft | Before a weighing, a rigging or a check that needs the reference attitude | One instruction; sources `006-200`, `007-100`; recipient: maintenance personnel | Not verified | The aircraft, at its levelling reference points |

- **Provisions required of other nodes:** the levelling reference points, defined under the grammar of `006-200`; the jacking task, when jacks are used (`007-100`).

## 5. Programme data

| Data | The programme supplies it in | Needed for |
|---|---|---|
| Levelling reference points and tolerances | Its definition of stations (`006-200` grammar) | The instruction |

## 6. Sustainability

None attaches to the task. Pointer: [`000-470`](../../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-470_Environmental-Objectives-and-Well-to-Wake/README.md).

## 7. Lifecycle and information needs

| Stage | Reader or owner | Decision or activity | Information or evidence | Home |
|---|---|---|---|---|
| `LC-C` | Designer | Provide the reference points | — | `006-200`, structure (pointer) |
| `LC-K`, `LC-M` | Technician | Level the aircraft | One instruction; sources `006-200`, `007-100`; recipient: maintenance personnel | Programme publication |

## 8. Children

None: this node is a leaf.

## Evidence and references

- Doctrine, plane 2: [`008-200_Levelling`](https://github.com/AmedeoPelliccia/q-plus-a/tree/4da4efdd4c93ce17c1077e63b512dda141aa0e87/01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q%2BATLANTIDE/000-099_S-ATLAS/000-009_General-Information-and-Service/008_Levelling-and-Weighing/008-200_Levelling), Q-plus-A at commit `4da4efd`. The folder holds no text, and the README of chapter `008` names the node only.
- Content, plane 2: SATLAS-RVW-PRP-002 v0.2.0 §10.1 and §8.6, a proposal not ratified.
- No SToST block: no external source supports a decision of this node yet.

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-09 | Worked example, from PRP-002 §10.1 |
