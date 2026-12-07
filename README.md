# S-ATLAS — Sustainable Aviation Top-Level Architecture Schema

*A programme-agnostic guide and template for the architecture of sustainable aircraft: their functions, structures, systems and lifecycle interfaces.*

| | |
|---|---|
| Band | `000–099` of Q+ATLANTIDE |
| Status | Under reconstruction, node by node (see [Status](#status)) |
| Grammar | L2×10, **proposed and not ratified** (see [The study](#the-study)) |
| Source | The S-ATLAS tree of [Q-plus-A](https://github.com/AmedeoPelliccia/Q-plus-A) at commit `4da4efdd` |

---

## What S-ATLAS is

S-ATLAS stands for Sustainable Aviation Top-Level Architecture Schema. It is the aircraft-focused band of Q+ATLANTIDE: a taxonomy of the functions, information domains and lifecycle interfaces that sustainable aviation needs, numbered in the form of the ATA chapters so that a reader who knows ATA finds the way.

**It is a guide and a template, not a programme.** It says where a function lives and what must be documented about it. It never says which technology a programme chose, which value a programme fixed, or which aircraft a node applies to:

- **No programme.** No programme identifier appears in this repository.
- **No value.** Parameters are named; values belong to the programmes that instantiate S-ATLAS.
- **No applicability.** Applicability and effectivity live downstream, in each programme's impact studies, breakdown structures and publications.

The taxonomy gives a home to functions, never to molecules: it is energy-carrier-neutral and geometry-neutral.

## How the repository is organised

```mermaid
graph TD
    B["S-ATLAS (this repository)<br/>band 000–099"] --> R["Master range<br/>NNN-NN9_Title"]
    R --> C["Chapter<br/>NNN_Title"]
    C --> G["Group<br/>NNN-S00_Title"]
    G --> S["Subdivision<br/>NNN-SD0_Title"]
    B -.-> T["studies/ · audits/ · tools/<br/>(support, not taxonomy)"]
```

- Every coded folder holds **one file, its `README.md`**. There are no flat item files, registers or metadata files inside the tree.
- Groups `NNN-S00` follow the first digit of the ATA section, the depth that ATA standardises. Subdivisions `NNN-SD0` are nested in their group; S-ATLAS assigns their digit D. The units digit stays `0`.
- The numbers take the **form** of ATA numbers (×10), not their meaning: an equivalence with an ATA entry is declared entry by entry ([`000-060`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-060_Standards-Alignment-ATA-iSpec-2200/README.md)).
- The full rules are in [`000-050` — Numbering and Structure Orientation](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md).

## The study

This repository starts from a study: [**SATLAS-RVW-PRP-001 — Normative depth and a clean tree**](studies/SATLAS-RVW-PRP-001_normative-depth-and-clean-tree_v0.4.0_2026-12-07.md).

The study found that the source tree had been built before the design it was meant to guide: 11,533 nodes, of which 3,600 reserved placeholders, a third kind of node no rule foresaw, registers and metadata mixed with the taxonomy, and a numbering that claimed a correspondence with ATA it does not have. It compares three depths, chooses none, and records the choice proposed on 2026-12-07: **L2×10**, six-digit codes with subdivisions nested in their group.

The study is why this repository exists: S-ATLAS is rebuilt here **node by node**, each node audited before it enters, instead of migrated in one pass.

## Status

| Node | State | Audit |
|---|---|---|
| [`000-000` General Introduction](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/README.md) | Rebuilt from the source, corrected, `draft` | [SATLAS-AUD-000-000](audits/SATLAS-AUD-000-000_node-000-000_v0.1.0_2026-12-07.md) |
| [`000-400` Top-Level Aircraft Requirements — Template](000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/README.md) | New, `draft` | Proposed with this node; not yet audited by a second reader |
| Every other node | In the source tree only | Not yet audited |

## How a change enters

1. A node is rebuilt or written on a branch, with its audit record.
2. A second reader audits the pull request.
3. The architecture authority ratifies it by merging. Until the merge, every text is a proposal.

The checks of [`tools/satlas_lint.py`](tools/satlas_lint.py) must pass: grammar, one README per coded folder, identity in the front matter, links, and no retired or denied word.

## Range register

| Range | Name | In this repository |
|---|---|---|
| `000–009` | [General Information and Service](000-009_General-Information-and-Service/README.md) | Chapter `000`, in part |
| `010–019` | Ground Handling and Servicing | — |
| `020–029` | Core Aircraft Systems | — |
| `030–039` | Protection and Mechanical Systems | — |
| `040–049` | Avionics, Information Systems and APU | — |
| `050–059` | Primary Structures and Programme Interfaces | — |
| `060–069` | Sustainable Energy Carrier Combustion Propulsion | — |
| `070–079` | Electric and Hybrid-Electric Propulsion | — |
| `080–089` | Alternative and Quantum Propulsion | — |
| `090–099` | Type-Specific Architectures and Expansion | — |

S-ATLAS is not an ASD S-Series specification; the name denotes Sustainable Aviation.
