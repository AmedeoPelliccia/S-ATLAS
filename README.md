# S-ATLAS — Sustainable Aviation Top-Level Architecture Schema

*A programme-agnostic architecture schema for sustainable aircraft.*

---

## What is S-ATLAS?

S-ATLAS is the aircraft-focused band `000–099` of Q+ATLANTIDE. It classifies the aircraft-side functions, structures, systems, information domains and lifecycle interfaces that sustainable aviation needs.

It is a **guide and a template**. For each function it says where the function lives and what must be documented about it. It never says which technology a programme chose, which value a programme fixed, or which aircraft a node applies to:

- **No programme.** No programme is named in S-ATLAS.
- **No value.** Parameters are named here; their values belong to the programmes that instantiate S-ATLAS.
- **No applicability.** Applicability and effectivity live downstream, in each programme's own records.

S-ATLAS is neutral to the energy carrier and to the airframe geometry: it gives a home to functions, never to molecules.

## Why is it needed?

The chapter numbering of ATA grew around conventional aircraft and their engines. Batteries, hydrogen, fuel cells, high-voltage electric propulsion, digital product passports and lifecycle sustainability fit it only in part, or not at all. Added piece by piece into legacy chapters, they mix the new with the old and leave no common place to compare one architecture with another.

S-ATLAS keeps the **form** of the ATA numbering, so that a reader who knows ATA finds the way. It gives the new functions homes of their own:

- three propulsion ranges by class of propulsion (`060–089`);
- type-specific architectures that reference the functional chapters without duplicating them (`090–099`);
- in every chapter, a delta group `-900` for what ATA does not cover.

Because every programme instantiates the same schema, certifiers learn one structure, programmes can be compared, and evidence and tooling are built once.

## The schema

```mermaid
graph TD
    B["<b>S-ATLAS</b><br/>band 000–099"] --> R["Master range<br/>NNN-NN9<br/>ten chapters"]
    R --> C["Chapter<br/>NNN"]
    C --> G["Group<br/>NNN-S00<br/>the depth ATA standardises"]
    G --> S["Subdivision<br/>NNN-SD0<br/>nested in its group"]
```

| Level | Code | Example |
|---|---|---|
| Master range | `NNN-NN9` | `000-009_General-Information-and-Service` |
| Chapter | `NNN` | `000_General` |
| Group | `NNN-S00` | `000-000_General-Introduction` |
| Subdivision | `NNN-SD0` | `000-050_Numbering-and-Structure-Orientation` |

- Every coded folder holds one file, its `README.md`.
- A number takes the form of an ATA number written ×10 (ATA `CC-SD` → `0CC-SD0`). It carries the **form, not the meaning**: an equivalence with an ATA entry is declared entry by entry.
- The units digit is always `0`. The group `NNN-000` is the general group of a chapter; the group `NNN-900` is its delta group.

The full rules are in [`000-050` — Numbering and Structure Orientation](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md).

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
| [`070–079`](070-079_Electric-and-Hybrid-Electric-Propulsion/README.md) | Electric and Hybrid-Electric Propulsion |
| [`080–089`](080-089_Alternative-and-Quantum-Propulsion/README.md) | Alternative and Quantum Propulsion |
| [`090–099`](090-099_Type-Specific-Architectures-and-Expansion/README.md) | Type-Specific Architectures and Expansion |

---

S-ATLAS is the band `000–099` of Q+ATLANTIDE. It is not an ASD S-Series specification; the name denotes Sustainable Aviation.
