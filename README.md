# S-ATLAS — Sustainable Aviation Top-Level Architecture Schema

*A programme-agnostic architecture schema for sustainable aircraft.*

## What is S-ATLAS?

S-ATLAS is the aircraft-focused band `000–099` of Q+ATLANTIDE. It classifies aircraft functions, structures, systems and information domains, together with the interfaces through which the aircraft is serviced, operated and supported throughout its life.

It is a **guide and a template**. Each entry describes its scope and the information a programme records when using it. S-ATLAS gives a home to functions, never to molecules. It may name an architecture family, an energy carrier or an interface as an example, never as an assumption. It names no programme. Each programme owns its technology choices, parameter values, applicability and effectivity.

Chapter `000` shows how this works. Proposed group **[`000-400` — Top-Level Aircraft Requirements](000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/README.md)** defines the common TLAR template. Its nine subdivisions cover:

- safety;
- mission and payload;
- range and reserves;
- cruise and block time;
- field performance and airports;
- energy and ground infrastructure;
- environmental objectives;
- certification;
- economics, operations and maintenance.

Each programme keeps its own TLAR in its requirements breakdown structure (ReqBS), where the TLAR conditions the programme's derived requirements. A reader uses the template to find where a range requirement belongs, then the programme TLAR to find the required range, payload, reserves and means of verification.

## Why is it needed?

Comparing aircraft architectures requires a common place to describe what each must do and how its systems interact. For example, ground energy supply involves both an aircraft interface and an airport service. The same template can capture that interface across aircraft using different energy carriers.

S-ATLAS draws on ATA numbering conventions and assigns its own scope to each entry:

- the ranges `060–089` distinguish three propulsion classes;
- the range `090–099` describes type-specific architectures by referencing the functional chapters.

Programmes can share documentation templates and tools. Each programme records the configuration and conditions for which its evidence is valid.

## The schema

The proposed numbering and folder conventions are set out below.

```mermaid
graph TD
    B["S-ATLAS<br/>band 000–099"] --> R["Master range<br/>0T0–0T9"]
    R --> C["Chapter<br/>NNN"]
    C --> G["Group<br/>NNN-S00"]
    G --> S["Subdivision<br/>NNN-SD0"]
```

| Level | Code | Example |
|---|---|---|
| Master range | `0T0–0T9` | `000-009_General-Information-and-Service` |
| Chapter | `NNN` | `000_General` |
| Group | `NNN-S00` | `000-000_General-Introduction` |
| Subdivision | `NNN-SD0` | `000-050_Numbering-and-Structure-Orientation` |

- **Codes.** A master range `0T0–0T9` runs from the first to the last of ten consecutive chapters; `T` is the tens digit. Within a chapter, `S` identifies the group. Within a group, `D` runs from 1 to 9, and each subdivision sits inside its group. The final digit of a group or subdivision code is zero.
- **Folders.** Each coded folder contains one file, its `README.md`, alongside any child folders.
- **Relation to ATA.** The form `CC-SD` maps to the S-ATLAS notation `0CC-SD0`; the meaning does not follow. In `060–089` the numbers coincide with ATA propeller, rotor and engine chapters of another meaning. A correspondence in meaning is documented entry by entry, with the ATA reference and revision, in [`000-060`](000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-060_Standards-Alignment-ATA-iSpec-2200/README.md). Any claim about ATA coverage requires an explicit mapping. S-ATLAS stops at the subdivision: the level below, the ATA subject (as in `32-41-00`), belongs to each programme.
- **Opening, closure and Delta.** In every chapter that has a folder, group `NNN-000` opens the chapter and group `NNN-900` closes it with evidence, glossary and register. The Delta is the subdivision `NNN-980` of the closure group, tagged `[G]`. In a chapter numbered after ATA it holds the topics ATA does not cover; in `060–099`, where no number carries an ATA meaning, it holds the topics that find no place in the chapter's groups. A Delta topic that needs its own address takes another subdivision of the closure group, also tagged `[G]`, and `NNN-980` lists it. Group `NNN-900` is unrelated to ATA section `-90`, which some ATA lists reserve for airline use.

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
| [`070–079`](070-079_Electric-Hybrid-Electric-Propulsion-and-Propulsors/README.md) | Electric, Hybrid-Electric Propulsion and Propulsors |
| [`080–089`](080-089_Alternative-and-Quantum-Propulsion/README.md) | Alternative and Quantum Propulsion |
| [`090–099`](090-099_Type-Specific-Architectures-and-Expansion/README.md) | Type-Specific Architectures and Expansion |

[INDEX.md](INDEX.md) lists every folder of the tree, with a link to its README.

S-ATLAS is a Q+ATLANTIDE schema. ASD S-Series specifications are separate publications.
