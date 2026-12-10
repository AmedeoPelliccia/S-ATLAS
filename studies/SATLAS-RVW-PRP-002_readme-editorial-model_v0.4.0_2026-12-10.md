# SATLAS-RVW-PRP-002 — S-ATLAS: an editorial model for node READMEs

| Field | Value |
|---|---|
| Document ID | `SATLAS-RVW-PRP-002` |
| Version | 0.4.0 |
| Date | 2026-12-10 |
| Author | Claude, at the request of the architecture authority, on the audit brief "Modello editoriale dei README" and its lifecycle addendum |
| Base | **Pilot**: S-ATLAS, branch of PR #2 at `bbbcbb7` (range `000–009`, 101 coded folders: 71 stubs, 20 READMEs written by hand, 10 range READMEs). **Full tree**: the tree prepared with N3, sha256 `6e8ad4ed…2ab3`, derived from the v2.3 tree (sha256 `c495cc89…a5e5`) and published as stubs in PR #3 at `5246b89`: 1,868 coded folders, lint T1–T8 passing. **Source text**: Q-plus-A at `4da4efd`. **Lifecycle**: Q-plus-A `02_LIFECYCLE_MODEL/README.md`, version 0.7.1, revision I, at `4da4efd` |
| Figures | From read-only scripts run on those revisions, kept outside this repository |
| Status | Decisions D1–D7 ratified by the architecture authority on 2026-12-09, and D8 decided on 2026-12-10, with the positions recorded in §12; the rules they settle are in force. The trial of §13 stays open, and the editorial checks A5 and A7–A9 of §11.1 become binding only after it |

> **Planes.** Plane 1, named only as concepts and never by clause: the data module, information set, DMRL and BREX of S1000D; the safety-assessment process of ARP4754B and ARP4761A; the numbering form of ATA iSpec 2200. The LC-letter stages, the C-GROWTH loops and the publication classes P0–P2 are the doctrine of the authority (plane 2), quoted from the lifecycle README. Everything else is a plane-2 proposal. There is no plane 3.

**Source in each example.** `P` marks a node of the pilot, read in the repository. `T` marks a node of the full tree, read in the prepared tree and, where one exists, in its source text.

---

## 1. Summary

A README of S-ATLAS serves three readers: the one who looks for the **home of a topic**, the one who **compares architectures**, and the one who **instantiates the schema** in a programme. This proposal describes a node along four axes:

- **level**, fixed by the grammar;
- **role** of its README: index, home, template, pointer or closure;
- **profile** of its subject: system, structure, function, interface, activity, information, governance, or architecture class;
- **lifecycle use**: the LC-letter stages in which someone uses the node, for which decision, with which evidence, and where they find it.

Most nodes start as an index. The profile says what a node must gain when it goes to technical review. The lifecycle view says which rows reach the README: two stages share a row only when the reader seeks the same answer and can use the same pointer.

## 2. Starting facts

- **Shape of the tree.** Of 1,858 nodes, 381 have children (95 chapters, 286 groups) and 1,477 are leaves (517 groups without subdivisions, 960 subdivisions). The grammar has no third level, so a leaf cannot push content down.
- **Thin source.** The 1,978 source folders that feed the tree hold little text: 501 have no README, 1,289 have 1–10 non-empty lines, 176 have 11–40 and 12 have more than 40; the median is 3 lines. The technical text is written at review, not ported.
- **Repeated definitions.** In the pilot, 10 READMEs carry a glossary: 55 terms, 30 of them defined in more than one README. `SSOT`, `CSDB` and `DMC` appear in 8 glossaries, `Delta` and `Closure group` in 7. Rule N5 had to be patched in each place.
- **Lifecycle axis.** The canonical model has a single LC-letter axis, `LC-A` to `LC-N`, and states that there is no LC01–LC14 axis (lifecycle README §1). TRL is an orthogonal overlay (§13). The source README of range `000–009` in Q-plus-A still cites LC01–LC14 twice. That is debt in the source and is not carried into S-ATLAS.

## 3. Four axes

| Axis | What it fixes | Values | Who decides |
|---|---|---|---|
| Level | What a README can delegate to its children | band, master range, chapter, group, subdivision (`000-050`) | The grammar |
| Role | What the README does for the reader | index, home, template, pointer, closure (§3.1) | The position and the subject |
| Profile | What the author documents and the reviewer checks | eight profiles (§5) | The subject |
| Lifecycle use | Which stages reach the README | LC-letter stages, grouped in moments (§8) | The reader's question per stage |

### 3.1 Roles

| Role | What the README does | Example | What the reviewer checks |
|---|---|---|---|
| Index | Lists the children and says which one answers which question, and does nothing else | `008` (P) | The children table equals the folders, with the right links (T6, T8) |
| Home | Holds the authoritative description of its subject | `008-200` (P) | The criteria of its profile (§7) |
| Template | Defines a record that a programme fills | `000-400` (P) | Every field has a purpose, a basis and a verification; no field holds a value |
| Pointer | States that the subject lives elsewhere, and under which condition | `000-100` → `059-200` (P, decision C10) | The target exists and the condition is stated |
| Closure | Evidence, glossary and register of the chapter (rule N5) | `021-900` (T) | Each chapter term is defined once; the register matches the folders |

Every README with children also navigates, through its generated children table. The field `role` names the one role that decides how the README is accepted (§6.2).

## 4. Sample

### 4.1 Nodes, roles and questions

| Code | Src | Level | State | Role | Reader's concrete question | Profile |
|---|---|---|---|---|---|---|
| `000-050` | P | subdivision | draft | home | Which code does a new topic get, and is this code valid? | governance |
| `000-400` | P | group | draft | template | Which top-level requirements must my programme state, and on which basis? | information (template role) |
| `000-100` | P | group, leaf | stub | pointer | Where do I declare that a node applies to one variant only? | — (pointer to `059-200`) |
| `008` | P | chapter | stub | index | Weighing, levelling or mass data: where is my task? | — (index) |
| `008-200` | P | group, leaf | stub | home | Which levelling tasks will need instructions, and from which data? | activity |
| `008-300` | P | group, leaf | stub | home | Which mass data set must exist, who produces it and who uses it? | information |
| `021-500` | T | group | stub | home | What does electric integrated cooling do, within which boundary, and what does it exchange? | system |
| `053-420` | T | subdivision | stub | home | Which load path carries the module, and where does the system side begin? | structure |
| `077-720` | T | subdivision | stub (proposal) | home | Where is the command of rotor pitch homed, whatever the drive? | function |
| `042-660` | T | subdivision | stub | home | What crosses from platform health to the crew, and who governs each side? | interface |
| `012-110` | T | subdivision | stub | home | Which servicing of the energy carrier will need instructions, and what must the aircraft provide for it? | activity |
| `028-110` | T | subdivision | stub | home | What must be known about the primary storage unit, from concept to retirement? | system |
| `042-600` | T | group | stub (proposal) | home | What does platform health cover, and where is each aspect documented? | mixed: function, system, interface, information |
| `028-150` | T | subdivision | stub (proposal) | home | Where does vented carrier leave the aircraft, and who owns each segment of the path? | mixed: system, interface |
| `091` | T | chapter | stub | home | What defines the class, what does it change elsewhere, and how does it compare? | architecture class |
| `059-200` | T | group | stub | home | With which grammar does a programme declare effectivity? | governance |

### 4.2 Lifecycle uses of the sample

Each stage is listed only where the content of the node serves a decision, a result or an activity.

| Code | Stages and concrete use |
|---|---|
| `000-050` | Every stage that assigns or reads an address, from the P0 publication architecture of `LC-A` to the data module codes of `LC-L`–`LC-M`. The rule does not change with the stage, so **no stage row** |
| `000-400` | `LC-A` the programme states its requirements · `LC-B`–`LC-C` they drive sizing and allocation · `LC-D` the verification method of each record is planned · `LC-J` the items tied to `000-480` are shown compliant |
| `000-100` | None: a pointer has no stage rows |
| `008` | Which child to consult: `LC-C` provisions (`008-100`, `008-200`) · `LC-J`–`LC-K` weighing of the type and of production aircraft (`008-100`) · `LC-L` mass data (`008-300`) · `LC-M` re-weighing and re-levelling after modification (`008-100`, `008-200`) |
| `008-200` | `LC-C` the reference points are provided (pointer to `006-200`) · `LC-K`, `LC-M` the task is executed and needs an instruction |
| `008-300` | `LC-B`–`LC-C` design mass data is produced · `LC-J` certified limits and the weighing report · `LC-L` operators load against the data · `LC-M` the data set is updated after modification |
| `021-500` | `LC-A` the cooling function and its energy source · `LC-B`–`LC-C` electrical, thermal and structural interfaces · `LC-D`, `LC-G` thermal performance is demonstrated · `LC-M` fault isolation and replacement · `LC-N` recovery of working fluids |
| `053-420` | `LC-B`–`LC-C` load path and attachment interface · `LC-D`, `LC-G` static and fatigue evidence · `LC-I` closure of the installation interface · `LC-M` inspection and repair information |
| `077-720` | `LC-A`–`LC-B` the function is stated and allocated · `LC-D` failure conditions are planned for the downstream assessment · `LC-J` compliance of the function · `LC-L`–`LC-M` none: the realizers carry them |
| `042-660` | `LC-B`–`LC-C` both sides of the interface are defined · `LC-I` interface maturity, the very content of that stage · `LC-L` crew alerting, governed on the `031` side |
| `012-110` | `LC-B`–`LC-C` access, receptacle and ground connection are required of other nodes · `LC-D`, `LC-G` the servicing is shown to be feasible in the expected conditions · `LC-J`–`LC-K` the instruction is validated before entry into service · `LC-L`–`LC-M` the task is executed · `LC-N` draining before retirement (pointer to `017`) |
| `028-110` | Every moment, see §8.5 |
| `042-600` | Which child to consult: design (`042-620`, `042-630`) · verification (`042-690`) · operations (`042-660`) · maintenance (`042-670`) |
| `028-150` | `LC-B`–`LC-C` outlet location and penetration of structure · `LC-D`, `LC-G`, `LC-J` venting behaviour and hazard evidence · `LC-M` inspection of outlets and isolation of a blocked path |
| `091` | `LC-A` selection among classes, the main use · `LC-B` constraints of the class on other ranges · `LC-J` certification considerations for a novel type |
| `059-200` | Every declaration of effectivity, from `LC-A` onward. The grammar does not change with the stage, so **no stage row** |

## 5. The seven hypotheses tested

| Hypothesis | Verdict | Deciding case | What changes for the author or the reviewer |
|---|---|---|---|
| System | keep | `021-500` against `053-420` | The author states the boundary of the flows, the functions realized and the modes. The reviewer checks that every flow ends in an interface or a boundary row |
| Structure | keep, apart from system | `053-420` | The author states the load path, the structural class and the damage-tolerance approach. The reviewer checks that the path ends at named nodes and that no station or allowable value appears. No modes are asked for |
| Function | keep | `077-720` against `077-700` | The statement names no means: neither hardware nor carrier. Realizers are listed by code, and failure conditions are left to the downstream assessment. The reviewer checks that the statement stays neutral to the means |
| Interface | keep | `042-660` | The author states the two sides, the items exchanged and the governing home of each item. The reviewer checks that both sides exist and point back, and that neither side is described here |
| Activity | keep | `008-200`, `012-110` | The author states the tasks, their conditions and the information needs, with sources and recipient. The reviewer checks that no procedure step appears and that every need can be traced |
| Information | keep, apart from governance | `008-300` against `000-050` | The author states the data set, its producer, consumers, authority and update trigger. The reviewer checks that producer and authority are named and that values stay downstream |
| Governance | keep | `000-050`, `059-200` | The author states rules and how each is checked. The reviewer checks that every rule is testable and has one home |
| **Architecture class** | **add** | `091` with `090-600` | The author states the definition of the class, its constraints on the nodes it affects, and comparison criteria shared with the other classes, `092`–`097`. The reviewer checks that the criteria are the same for every class and that no programme value appears |
| Index | a role, not a profile | `008` | — |
| Template | a role, not a profile | `000-400` (information) and `059-300` (governance): the same role on two profiles | — |
| Mixed | a composition, not a profile (§9.1) | `042-600`, `028-150` | — |

Three merges were considered and refused:
- **Function into system.** `077-720` must stay neutral to the drive, while `077-700` names hardware.
- **Information into governance.** `000-050` constrains the schema; `008-300` describes data about the aircraft.
- **Activity into information.** An activity node lists tasks and derives information needs from them; an information node defines a data set.

## 6. The common core (deliverable 1)

```markdown
---
document_id: S-ATLAS-<code>
title: "<code> — <Title>"
code: "<code>"
level: band | master range | chapter | group | subdivision
role: home | template | index | pointer | closure
profile: [<primary>, <secondary>]      # only where the role is home or template
agnostic: true
status: stub | draft | reviewed
version: "<x.y.z>"
date: "<YYYY-MM-DD>"
---

# <code> — <Title>

**<Level>** of <parent level> [`<parent>`](../README.md) · **Role:** <role> · **Profile:** <profile> · **Status:** <status>

## 1. Scope
## 2. Boundaries
| Neighbour | What it holds | Condition that decides |
## 3. Relations
| Relation | Node | Note |
## 4. <Sections of the profile>
## 5. Programme data
| Data | The programme supplies it in | Needed for |
## 6. Sustainability
| Mechanism | Metric | Boundary of analysis | Comparison base | Declared in |
## 7. Lifecycle and information needs
| Stage | Reader or owner | Decision or activity | Information or evidence | Home |
## 8. <Children>
## Evidence and references
## Change log
```

The fields `role` and `profile` are new (§12, decision D2), and each serves a check:
- `role` decides how a node is accepted (§6.2); every README has exactly one;
- `profile` decides which sections are required. It is required only where the node holds content of its own, meaning where the role is home or template. It is a list whose first item is the primary profile, so a mixed leaf shows its secondary contribution: `profile: [system, interface]` for `028-150`. A second profile is added only when it brings a question that the first does not answer.

An index (`008`), a pointer (`000-100`) or a closure has no profile, and its README may stay short. The template covers every level: the band README is the home of the band rules (role home, profile governance) and also an index; a master range README is an index. Node READMEs carry no glossary; they link to the home of each term (§9.3).

| § | Section | Reader's question | Minimum content | A pointer is enough when |
|---|---|---|---|---|
| 1 | Scope | Is this the home of my topic? | What the node covers, its primary profile, and the level of product or process | Never: every node states its scope in at least one sentence |
| 2 | Boundaries | If not here, where? | Neighbours, each with the condition that decides; exclusions and implications, each with the condition that makes it true | The boundary table of the parent already decides for every child |
| 3 | Relations | What is it part of, what does it realize, and what does it touch? | The relations of §9.3, each declared once in its home | The profile has no product relation (governance, information) |
| 4 | Profile | The distinctive question of the profile | §7 | — |
| 5 | Programme data | What must my programme supply, and where? | Each data item, and where the programme supplies it | Governance nodes, which have none |
| 6 | Sustainability | Through which mechanism can this node move consumption, emissions, maintenance, life or end of life? | Mechanism, metric, boundary of analysis and comparison base, all declared downstream | Editorial and governance nodes: a pointer to `000-470` |
| 7 | Lifecycle and information needs | In which stage is the node used, for which decision, with which evidence, and where? | Only the rows that pass the criterion of §8.1. A procedural need names the activity, its sources and its recipient | Navigation: the children to consult per moment |
| 8 | Children | Where next? | Generated table | — |
| — | Evidence and references | What supports this text? | References tagged with their plane; external equivalences only where documented | — |
| — | Change log | What changed? | Version, date, change | — |

### 6.1 When an index is enough

An index is enough when four conditions hold:
1. the node has children;
2. each child is the home of one profile, or an index itself;
3. the title and the boundary table of the parent decide what belongs here;
4. no programme data, sustainability mechanism, information need or lifecycle row attaches to the node as a whole.

A leaf never qualifies, so the 1,477 leaves of the tree all go to review, as homes or as pointers. Among the 381 nodes with children:
- `008` qualifies;
- `042-600` does not, because its umbrella function and its shared boundaries are its own;
- `091` does not: the definition of the class has its own group, `091-100`, but whoever compares architectures needs a synthesis at chapter level, against the same criteria of `090-600` for every class.

```mermaid
flowchart TD
    S["Stub"] --> E{"Does its subject live in another node?"}
    E -- yes --> PT["Pointer: target and condition"]
    E -- no --> C{"Has children?"}
    C -- no --> R["Technical review"]
    C -- yes --> K{"Is every child the home of one profile, or an index?"}
    K -- no --> R
    K -- yes --> B{"Do the title and the parent's boundaries decide what belongs here?"}
    B -- no --> R
    B -- yes --> D{"Does programme data, a sustainability mechanism, an information need or a lifecycle row attach to the node as a whole?"}
    D -- yes --> R
    D -- no --> I["Index: scope sentence, children, and the children to consult per moment"]
    R --> M{"Does more than one profile answer the reader here?"}
    M -- no --> H["Home: common core and the sections of its profile"]
    M -- "yes, with children" --> X["Decompose: each profile to the child that is its home; the parent keeps scope, boundaries and the shared core"]
    M -- "yes, leaf" --> Y["Primary profile by acceptance; minimal sections of the secondary profile, or a pointer to its home"]
```

### 6.2 Acceptance per role

The statuses (decision D6): `stub` is a placeholder, `draft` is written content, and `reviewed` is a review documented as the role requires. A green lint alone never assigns `reviewed`. The review passes in a different way for each role:

| Role | The README passes when |
|---|---|
| Home | It answers the distinctive question of its profile (§7), and the navigation test of §11.3 passes on it |
| Template | Every field has a purpose, a basis and a verification, and no field holds a value |
| Index | The reader picks the right child for the question and the moment |
| Pointer | The reader reaches the right home and can state the condition that led there |
| Closure | Every chapter term is defined there once, and the register matches the folders |

## 7. Profile matrix (deliverable 2)

| Profile | Distinctive question | Real node | Information required | Complete when | An index is enough when |
|---|---|---|---|---|---|
| System | What does it do, within which boundary, and what does it exchange? | `021-500` (T) | Boundary of the flows, functions realized, modes, interfaces, nodes that act on it in maintenance, sustainability mechanism, programme data | Every flow ends in an interface or boundary row; every realized function names its home; the programme data is listed | It groups subsystems that each have a home (chapter `021`) |
| Structure | Which load path, which boundary with systems, and which inspection logic? | `053-420` (T) | Load path (from where to where, as a class), structural class, damage-tolerance approach, material family where it defines the class, attachments to systems, inspection access (zones as effectivity, `006-200`) | The load path ends at named nodes; the system side is declared; no station or allowable value appears | It groups zones or parts that each have a home (`053-400`) |
| Function | What must be achieved, independently of the means? | `077-720` (T) | Function statement, functional inputs and outputs, modes, failure conditions to assess downstream, realizers by code, allocation rule | No hardware or carrier in the statement; at least one realizer or a declared gap; failure conditions pointed downstream | It groups functions (`043-100`) |
| Interface | What crosses between two homes, and who governs each side? | `042-660` (T) | Side A, side B, items exchanged (energy, fluid, data, load, signal), direction, governing home of each item, conditions | Both sides exist and point back; each item has one governing home; neither side is described here | It groups interface nodes (`042-500`, `040-200`) |
| Activity | Which tasks are performed on the product, and which instructions will they need? | `008-200` (P), `012-110` (T) | Tasks, triggers and conditions, information needs (instruction, sources, recipient), classes of equipment and hazard, nodes acted upon, the provisions required of other nodes | Every task names its sources and its recipient; no procedure step appears; limits are pointed (`007-500`) | It groups tasks that each have a home (`012-100`) |
| Information | Which data set must exist, who produces it and who uses it? | `008-300` (P) | Data set, producer, consumers, authority, update trigger, information-set class | Producer, consumers and authority are named; values stay downstream | — |
| Governance | Which rule holds for the schema, and how is it checked? | `000-050` (P), `059-200` (T) | Numbered rules, rationale, check (lint or manual), authority and change process | Every rule is testable and has one home, and none contradicts the README of the band | — |
| Architecture class | What defines the class, what does it change elsewhere, and how does it compare? | `091` (T) | Discriminating features against the criteria of `090-600` (geometry family; energy-carrier class where it defines the class); pointers to the definition (`091-100`), the constraints per range (`091-300`–`091-500`), the plausibility evidence (`091-960`) and the certification considerations (`091-800`) | The criteria are the same as those of the other classes, `092`–`097`; every constraint points at the node it affects; no programme value appears | — |
| *Template (role)* | What must my programme fill? | `000-400` (P) | Record structure, field rules, basis of a value, verification, location of the instance | Every field has a purpose, a basis and a verification; no value appears; the instance location is stated | — |

### 7.1 Stages to examine first

Decision D8. The profile orients the author of a README toward the stages to examine first. The type of object and the decisions that belong to it decide which stages the README publishes, by the criterion of §8.1. One node can have several key stages, each with its own decision, owner and expected evidence. This is consistent with [STOST-SPEC-001](stost/STOST-SPEC-001.md) §2: profiles suggest stages to examine, and a published row requires an actual decision, evidence and owner.

The basis is the count of the [band register](research/band/stost_band.yaml) at binding 0.8.0, on `main` at `f4ed5f0`: 105 decisions with sources linked directly to 50 nodes of chapters 000, 001 and 032, a pair of US and EU sources counting once. Where the register holds no decision of a profile, the row rests on the editorial examples of this document, and says so.

| Profile | Stages to examine first | Guidance for the author | Basis |
|---|---|---|---|
| `system` | `LC-B`, `LC-C`, `LC-D`, `LC-G`, `LC-I`, `LC-M` | Boundary, flows and interfaces at `LC-B`–`LC-C`; behaviour shown at `LC-D` and `LC-G`; installation and integration at `LC-I`, which weigh as much as design; fault isolation and replacement at `LC-M` | Register: 24 nodes, 50 decisions, chapter 032; `LC-I` 17, as many as `LC-B` and `LC-C` together |
| `structure` | Load-bearing parts: `LC-D`, `LC-G`, then `LC-C`, `LC-M` · doors and closures: `LC-C`, `LC-I` | For a leg such as `032-110`, start from the loads and the tests (`LC-D`, `LC-G`); open `LC-A` too while the transfer of loads from the leg to the structure is still to be chosen. For doors, start from the geometry and the installation clearances (`LC-C`, `LC-I`) | Register: 5 nodes, 10 decisions, chapter 032 |
| `function` | `LC-A`, `LC-B`, `LC-D`, `LC-J` | Statement and allocation at `LC-A`–`LC-B`; failure conditions planned at `LC-D` for the downstream assessment; compliance at `LC-J` | Editorial examples only: `077-720` (§4.2) |
| `interface` | `LC-B`, `LC-C`, `LC-I` | Both sides defined at `LC-B`–`LC-C`; interface maturity at `LC-I` | Register: one node, `032-950` (`LC-I`); editorial example `042-660` (§4.2) |
| `activity` | `LC-B`–`LC-C`; `LC-D`, `LC-G` where feasibility must be shown; `LC-J`–`LC-K`; `LC-L`–`LC-M` | For servicing, four decisions stand apart: prepare the interface, show the activity feasible, release the instruction and execute it | Editorial examples only: `012-110` (§8.4), `008-200` (§10.1) |
| `information` | The stage where the information originates or is approved, then the stages that use or update it | Ask in which stage the information originates or is approved, and in which stages it is used or updated. `LC-A` is frequent, not universal | Register: 12 nodes, 28 decisions, chapters 000 and 001; `LC-A` at 7 of the 12 nodes |
| `governance` | The stages in which the rule changes a decision or requires evidence | Ask in which stage the rule changes a decision or requires evidence. A rule valid for the whole life cycle, such as numbering, can have a complete README without LC rows | Register: 8 nodes, 16 decisions over nine stages, chapter 000; editorial examples `000-050` and `059-200`, without rows (§4.2) |
| `architecture class` | `LC-A`, `LC-B`, `LC-J` | Selection among classes at `LC-A`; constraints of the class on the ranges it affects at `LC-B`; certification considerations at `LC-J` | Editorial examples only: `091` (§4.2) |

## 8. Lifecycle view

### 8.1 The grid and the criterion for a row

The **audit grid** is complete: one row per LC-letter stage in which the node is used.

| Stage | Reader or owner | Decision or activity | Information or evidence | Home |
|---|---|---|---|---|

The **README** publishes only the rows that help the reader. A row is added when changing stage changes the question, the evidence required, or the home to turn to. **Two stages share a row only when the reader seeks the same answer and can use the same pointer. A common home alone is not enough.** The programme publication, for example, is the home both of the evidence that releases an instruction and of the instruction itself, yet the two readers ask different questions (§8.4). Rows that change nothing merge with their neighbour or stay in the grid. The README describes the **need**. The programme provides the configuration, the values, the revisions and the evidence actually reached: its LC-letter deliverables, with their pinned source sets (`QPLUS-LC-SSOT-PIN-001`). No S-ATLAS README writes TRL: the programme records it for the technology it chooses (decision D5). The stages to examine first of §7.1 tell the author where to start; this criterion decides what is published.

### 8.2 Moments and stages

The brief asks for four moments: definition, verification, use and retirement. A fifth, **realization**, is kept apart because its reader and its home change. At `LC-I` the installer of `053-420` needs the closure of the installation interface: a question neither the designer nor the operator asks, answered in programme records.

| Moment | LC-letter stages (lifecycle README §3) | Typical question |
|---|---|---|
| Definition | `LC-A` Conceptual Design, `LC-B` Preliminary Design, `LC-C` Detailed Design, `LC-E` Release Candidate | What must it do, with which interfaces, and with which provisions? |
| Verification | `LC-D` Analysis / Verification Design, `LC-F` PMA and Wind Tunnel, `LC-G` Qualification, `LC-J` Certification | Which behaviour is shown, under which conditions, and with which evidence? |
| Realization | `LC-H` Hardware and Software Embodiment, `LC-I` Installation and Interface, `LC-K` First Flight and Industrialization | How is it built, installed and produced? |
| Use | `LC-L` Operations, `LC-M` MRO and Continuous Airworthiness | What must the operator know, and what does the technician need? |
| Retirement | `LC-N` Nature Sustainment | What is needed to decide the destination of the item? |

TRL never appears in an S-ATLAS README. It measures technology maturity on an axis apart (§13) and belongs to the programme. ISO/IEC/IEEE 24748-1:2024 is a methodological reference for life-cycle stages and their adaptation (§14); S-ATLAS does not map `LC-A`–`LC-N` one to one onto its six stages.

**Publications.** The information needs that a README states feed the programme's publication architecture, class `P0` (DMRL, business rules, codes), which may exist from `LC-A`. Experimental instructions (`P1`, for `LC-F`–`LC-G` articles) and released content (`P2`, for `LC-L`–`LC-M`) never live in S-ATLAS. The `P2` gate of maintenance content falls within `LC-J`–`LC-K` (§2.4).

### 8.3 Models and digital twins

One model may serve several uses. The README names the uses, the inputs of each and the evidence that would make each use valid. The model itself belongs to the programme. None of these uses, alone, obliges the programme to build a digital twin.

| Use | Stages | C-GROWTH state (§2.3) | Evidence of validity for that use |
|---|---|---|---|
| Sizing | `LC-B`–`LC-C` | No physical article: loops end at CT (simulation) | Agreement with reference data or with an independent analysis |
| Prediction against measurement | `LC-F`–`LC-K` | Physical articles: the CH loop is active | Correlation report of the test articles |
| State of health and remaining life | `LC-L`–`LC-M` | In service: the vehicle is its own correlation instrument | In-service correlation; feedback packages routed to design and documentation |
| Residual state at retirement | `LC-N` | CH closes | Teardown evidence, carried into the circularity records |

### 8.4 Activity node: `012-110` Energy-Carrier-Servicing (T)

The task is executed only in `LC-L`–`LC-M`, but it is made possible earlier. The README governs the description of the activity and points to the nodes that own the provisions. Four uses give four rows: version 0.1.0 merged the release of the instruction with its use, although the two readers ask different questions (audit of 2026-12-08). The procedure and its applicability stay in the programme publication.

| Stage | Reader or owner | Question the README must direct | Information or evidence | Home | In the README |
|---|---|---|---|---|---|
| `LC-B`–`LC-C` | Designer | Which access and connection does the servicing require, and which node governs each provision? | The needs of the task: access, connection, safe zone, draining and venting route | `028-230`, `028-240` (replenishment), `003-100` (ground support equipment interfaces), `003-300` (safety zones) | **Content**: the needs belong to the activity. **Pointer**: the provisions |
| `LC-D`, `LC-G` | Verification lead | Which demonstration shows that the servicing can be performed in the expected conditions? | Demonstration criteria, as classes | Programme verification plan and reports | **Content**: the criteria classes. **Pointer**: the programme |
| `LC-J`–`LC-K` | Publication lead | Which validation evidence supports the release of the instruction? | Validation record on a pinned source set (`P2` gate) | Programme TPuBS | **Content**: one instruction per servicing mode, with its sources (`028-2xx`, `003-300`, `026`) and its recipient (ground servicing personnel). **Pointer**: the validation record |
| `LC-L`–`LC-M` | Ground crew, technician | Where is the released instruction for the operation I must perform? | The released instruction (`P2`) | Programme publication | **Pointer** |
| `LC-N` | Retirement | Drain before disassembly | — | `017-100` (safe state) | **Pointer** |

### 8.5 Physical system node: `028-110` Primary-Storage-Unit (T)

The node is carrier-neutral: `028` also holds electrical storage, as `028-410` shows. Here every moment changes the question.

| Stage | Reader or owner | Question | Information or evidence | Home | In the README |
|---|---|---|---|---|---|
| `LC-A` | Architect | Which function does the unit assure, and with which other sources does it share energy? | Function and interaction | `071` (architectures), `043-200` (source and load arbitration) | **Pointer**, plus one line: the unit stores and does not arbitrate |
| `LC-B`–`LC-C` | Integration engineer | Which venting, distribution, structural, sensing, heating and maintenance interfaces must be defined? | The interface set, as a class | `028-120`, `028-200`, `053-960`, `028-400` | **Content**: these are the unit's own interfaces |
| `LC-D`, `LC-F`, `LC-G` | Test engineer | Which behaviour is shown, under which conditions, and with which evidence? | Behaviours to demonstrate (containment, thermal behaviour, crash and fire scenarios, as classes); the model uses of §8.3 | Programme; hazard ownership in `026` | **Content**: the behaviours and the kinds of evidence; values downstream |
| `LC-I` | Installer | Which evidence shows that the installation meets the interfaces? | Installation records of `LC-I` | Programme records, under the interface record class `059-310` (to confirm at the audit of `059`) | **Pointer**: "which interfaces must I design?" and "which evidence shows that the installation meets them?" are different questions |
| `LC-J` | Certification | Which special conditions apply to a novel storage? | Compliance evidence | `000-480` | **Pointer** |
| `LC-L` | Operator | Which states must the operator know? | Indication needs: quantity, state, low level | `028-400`, `031-500`, `031-600` | **Pointer** |
| `LC-M` | Technician | Which data diagnose, replace and trace a unit? | Fault-isolation need; serial removed and serial installed, configuration before and after | `045-300`, `059-300` (maintenance information model) | **Content**: what the unit must expose for tracing |
| `LC-N` | End-of-life operator | Which information decides the destination of the unit? | Composition, history of use, residual state | `017-200`, `017-500`, `058-740`, `059-620` | **Content** for the need, **pointer** for the passport |

### 8.6 Index node: `008` Levelling-and-Weighing (P)

An index is enough. It says which child to consult in each moment:
- provisions: `008-100`, `008-200`;
- weighing of the type and of production aircraft: `008-100`;
- mass data in operation: `008-300`;
- re-weighing after a modification: `008-100` and `008-200`.

## 9. Composition rules (deliverable 3)

### 9.1 Recognising a mixed node

Ask the distinctive question of each profile (§7). A node is **mixed** when two or more of those questions get a non-trivial answer here that cannot be delegated to a child.

- **With children** (`042-600`): decompose. The system goes to `042-620`, the functions to `042-630`–`042-650`, the interfaces to `042-660`–`042-670` and the evidence to `042-690`. The parent keeps the scope, the boundaries, the umbrella function and the navigation.
- **A leaf** (`028-150`): choose the primary profile by acceptance, meaning the profile whose criterion decides whether the node is done. Here that is system, because the path is part of `028-100`. Add the minimal sections of the secondary profile: for an interface, the two sides, the item and its governing home.

### 9.2 Choosing the authoritative home

The rules apply in this order:
1. A subject lives at the lowest level where it is complete.
2. A function lives where it is stated free of its means (`077-720`), not in a system that realizes it.
3. A physical item lives in its system or structure node. Its integration in the structure is an interface (`053-960`).
4. An interface lives in a dedicated interface node where one exists (`042-660`). Otherwise it lives in the node of the side that governs the item exchanged.
5. Information lives with its producer (`008-300`); consumers point to it.
6. A leak of the energy carrier has three homes: the condition in the system (`028-600`), the hazard at aircraft level (`026`), and the response where it is executed (`047`).
7. Programme data never lives in S-ATLAS.

### 9.3 Saying a thing once

| Relation | Meaning | Declared in | Mirrored in |
|---|---|---|---|
| Child of | Place in the tree | The folder | `INDEX.md` and the children tables, both generated |
| Part of | Composition in the product | Downstream, in the PBS. S-ATLAS states composition only between classes | — |
| Realizes | A system realizes a function | The README of the system | The function lists its realizers by code (checkable) |
| Interfaces with | An exchange between two homes | The interface node, or the governing side | The other side points to it |
| Classified under | A PBS item is classified at an S-ATLAS address (`classified_under` in data) | Downstream, in the PBS record | — |

The same rule applies to the rest:
- **Terms:** band-wide terms in `000-010`, chapter terms in the closure group `NNN-900`; node READMEs link to them. A statement of what a code covers is not a term definition, and it does not replace the glossary entry of a reused term (decision D3).
- **Programme data:** each item is listed once, in the node that needs it.
- **Sustainability mechanism:** stated where it originates; the other nodes point to it.

In Q-plus-A, `realizes` names both the functional allocation and the link from a PBS station to an S-ATLAS address. Decision D4 separates them: `realizes` answers which function an item realizes, and `classified_under` answers where a PBS item is classified in S-ATLAS. One item can carry both. The name enters the vocabulary of Q+ATLANTIDE.

### 9.4 Schema and programme

| S-ATLAS may name | The programme owns |
|---|---|
| A technology family, an energy-carrier class or a geometry family, where it defines a class (`091`, `028` carrier-neutral) | Configuration choices, design values, applicability, effectivity, revisions, evidence actually reached |
| The grammar of stations and zones (`006-200`, `059-200`) | The stations and zones themselves: zones are effectivity, not addresses |
| The information a stage needs | The data modules, their codes and their applicability |

### 9.5 Sustainability

A node states a sustainability mechanism only where one exists. For example, the energy taken by `021-500`, the vented mass of `028-150`, the recoverable materials of `053-420`, or the residual state of `028-110`. With it the node names:
- the metric;
- the boundary of analysis (`000-470` names a well-to-wake one);
- the comparison base, which the programme declares downstream.

Editorial and governance nodes point to `000-470`. No README claims a result; claims are commitments that the programme must show.

## 10. Two examples (deliverable 4)

Only the sections that make the two READMEs differ are shown.

### 10.1 Simple: `008-200` Levelling (P, activity, leaf)

```markdown
## 1. Scope
Bringing the aircraft to the reference attitude for weighing, rigging and checks. Profile: activity.

## 2. Boundaries
| Neighbour | What it holds | Condition that decides |
|---|---|---|
| `008-100` | Weighing | A weighing that needs the reference attitude points here for it |
| `006-200` | Grammar of stations and reference points | The points themselves are programme data |
| `007-100` | Jacking | When levelling uses jacks, the jacking task stays in `007-100` |

## 5. Programme data
| Data | The programme supplies it in | Needed for |
|---|---|---|
| Levelling reference points and tolerances | Its definition of stations (`006-200` grammar) | The instruction |

## 7. Lifecycle and information needs
| Stage | Reader or owner | Decision or activity | Information or evidence | Home |
|---|---|---|---|---|
| `LC-C` | Designer | Provide the reference points | — | `006-200`, structure (pointer) |
| `LC-K`, `LC-M` | Technician | Level the aircraft | One instruction; sources `006-200`, `007-100`; recipient: maintenance personnel | Programme publication |
```

Sustainability: none attaches to the task, so the section is a one-line pointer to `000-470`.

### 10.2 Mixed: `028-150` Energy-Carrier-Terminal-Vent-Path (T, system and interface, leaf)

The boundaries follow the v2.3 package README of `028-150`, checked against the tree.

```markdown
## 1. Scope
The terminal segment of the venting route: from the aircraft-side interface of the storage venting to the discharge to the outside. Primary profile: system, as part of `028-100`. Secondary profile: interface.

## 2. Boundaries
| Neighbour | What it holds | Condition that decides |
|---|---|---|
| `028-120`, `028-140` | Venting function and conditioning at storage | Upstream of the conditioning outlet: there. Downstream: here |
| `026` | The hazard and its protection | A discharge location chosen here is assessed there |
| `030` | Ice protection of the outlet | Protection stays in `030`; the path stays here |
| `012-110` | Ground draining and venting | The ground task stays there; the path it uses is here |

## 3. Relations: interfaces
| Side A | Side B | Item | Governing home |
|---|---|---|---|
| `028-150` | Structure, by installation (programme) | Penetration and attachment | Structure governs the penetration; `028-150` governs the path |
| `028-150` | `030` | Heat to the outlet | `030` |

## 5. Programme data
Carrier class; discharge flows in normal and failure cases; outlet location (stations); materials.

## 6. Sustainability
| Mechanism | Metric | Boundary of analysis | Comparison base | Declared in |
|---|---|---|---|---|
| Vented carrier is energy lost and, depending on the carrier, an emission | Vented mass per flight and per day on ground | Aircraft, from storage to outlet | Declared by the programme | `000-470` |

## 7. Lifecycle and information needs
| Stage | Reader or owner | Decision or activity | Information or evidence | Home |
|---|---|---|---|---|
| `LC-B`–`LC-C` | Integration engineer | Place the outlet and the penetration | Interface rows above | This node, structure |
| `LC-D`, `LC-G`, `LC-J` | Safety and test | Show venting behaviour and the hazard case | Evidence classes; hazard assessment | Programme; `026` |
| `LC-M` | Technician | Inspect outlets; isolate a blocked path | Fault-isolation need; recipient: maintenance personnel | Programme publication |
```

**Why the two differ.**
- `008-200` answers one profile. Its programme data is a short list and its lifecycle rows are a pointer and a need.
- `028-150` must also carry the two-sided interface rows, a sustainability mechanism with its metric and boundary, and verification rows tied to a hazard owned elsewhere. None of these can be delegated, because the node is a leaf.

## 11. Audit checklist (deliverable 5)

### 11.1 Automatable checks

Decision D7: the rules are in force, and the new editorial checks become binding after the trial of §13 on the four READMEs. A lint number is given when a check enters the lint. In the series of pull requests that follows this document, T9 checks the projection of SToST registers into READMEs, and T10 checks the structure of a README with a role, which covers A4 and A6. This table is updated before any further check is introduced. Codes, links and admitted stages can be checked by a machine; telling the validation of an instruction from its execution needs technical judgment.


| Id | Check | Lint today | Assigned (D7) |
|---|---|---|---|
| A1 | Front matter: identity, level, code equal to the folder, digit-only codes in double quotes | T3 | — |
| A2 | Children tables equal the folders, with links to the right folder; stubs and index regenerate | T6, T7, T8 | — |
| A3 | Relative links resolve; no retired or denied word | T4, T5 | T5 also refusing LC01–LC14: after the trial |
| A4 | `role` declared; `profile` declared where the role is home or template; the sections of the role and of the primary profile present, sustainability included where §7 asks for it | — | T10 |
| A5 | Every code cited in boundaries, relations and lifecycle rows exists in the tree | — | After the trial |
| A6 | Lifecycle rows name valid LC-letter stages, `LC-A`–`LC-N` | — | T10 |
| A7 | An interface row naming side B is answered by side B | — | After the trial |
| A8 | A term is defined in one home | — | After the trial |
| A9 | Numbers with units in a schema README are flagged for review (a warning, not a failure) | — | After the trial |

### 11.2 Technical judgment

| Id | The reviewer judges |
|---|---|
| J1 | The scope is right, and the node is the authoritative home (§9.2) |
| J2 | The conditions of the boundaries are true and complete |
| J3 | The profile is right; a mixed node is decomposed, or has a primary profile chosen by acceptance |
| J4 | The interface items and their governing homes are correct |
| J5 | The wording stays at class level, with no configuration choice slipped in |
| J6 | The sustainability mechanism is physically meaningful; metric, boundary and base fit it |
| J7 | Each published lifecycle row passes the criterion of §8.1, and no needed row is missing from the grid |
| J8 | Information needs have the right granularity, sources and recipient |
| J9 | External equivalences (ATA, S1000D) are documented, or declared not verified |

### 11.3 Navigation test on two neighbouring nodes

1. Take two neighbours: siblings, or nodes named in each other's boundaries.
2. Give the reader a topic in a practitioner's words, not in the words of the titles.
3. The reader uses only the two READMEs and the links they give.
4. The test passes when the reader:
   - chooses the home;
   - cites the boundary condition that decides;
   - names the data that the programme must supply, and where.

**Instance 1 (T)**, `028-120` and `028-150`. The topic is "a relief line from the primary storage unit to an outlet on the upper fuselage".
- Expected home: `028-150` for the run downstream of the conditioning outlet; `028-120` for the relief function at storage.
- The penetration through structure is an interface row, and the ice protection of the outlet points to `030`.
- Programme data: outlet location (stations), discharge flows, materials.

**Instance 2 (P)**, `008-100` and `008-200`. The topic is "bring the aircraft level before weighing it after a modification".
- Expected home: `008-200` for the attitude, with `008-100` pointing to it for the weighing.
- Programme data: the reference points and tolerances, under the grammar of `006-200`.

Today's stubs fail both instances, because they carry no boundary table. Passing the test is the acceptance criterion of the technical review.

## 12. Decisions for the authority

| Id | Decision | Position of the audit, 2026-12-08 | Position of the authority: D1–D7 ratified on 2026-12-09 |
|---|---|---|---|
| D1 | Adopt the eight profiles and the five roles; a mixed node is a composition (§9.1) | Adopt them in the pilot | Eight profiles for content: system, structure, function, interface, activity, information, governance, architecture class. Five roles for what the README offers the reader: index, home, template, pointer, closure. For example, `000-090` has the role pointer: it helps the reader choose the right template |
| D2 | Add to the front matter `role` (always) and `profile` (only where the role is home or template: a list, the primary first). `level` covers band and master range too. Both fields are new, and the authority asked for essentials only: each serves a check (§6, §6.2) | Correct before adopting; done in 0.2.0 | One role per README. For a home or a template, `profile` is a list with the primary profile first; a second profile is added only when it brings a question that the first does not answer. The other three roles may stay short |
| D3 | Give each term one home: band terms in `000-010`, chapter terms in `NNN-900`. This removes the repeated rows from the audited READMEs of `000-000`: 30 terms are defined more than once today | Adopt | One authoritative home per term: band terms in `000-010`, chapter terms in the chapter's `NNN-900`. The definitions of the breakdown can then state what each code covers, and leave to the glossary the definition of reused terms |
| D4 | Keep `realizes` for functional allocation, and give its own name to the link from a PBS item to an S-ATLAS address. Candidates: "instance of", which follows the doctrine "classes scale with the grid, instances with the programme"; "classified under", the wording of the audit. The name and the migration belong to the vocabulary of Q+ATLANTIDE, later | Accept the distinction; decide the name in the Q+ATLANTIDE vocabulary | `classified under` (`classified_under` in data) answers where a PBS item is classified. `realizes` keeps the answer to which function it realizes. One item can carry both relations. The name enters the vocabulary of Q+ATLANTIDE |
| D5 | Use the LC-letter stages of the lifecycle README v0.7.1 §3, the complete grid in the audit, and in the README only the rows that pass §8.1. No TRL in S-ATLAS READMEs | Adopt, with the rule on shared rows (§8.1) | Only `LC-A` to `LC-N`. A README carries a row when the question, the evidence or the useful pointer changes, so a servicing node can serve both the designer who prepares the interface and the operator who uses it. TRL is recorded in the programme, for the technology it chooses |
| D6 | Status values: `stub`, `draft`, `reviewed`; acceptance per role (§6.2) | Adopt `reviewed` with acceptance per role | `stub` is a placeholder, `draft` is written content, `reviewed` is a review documented as the role requires: for an index the reader finds the right child; for a home, the technical answer. A green lint alone does not assign `reviewed` |
| D8 | Add the stages to examine first to the profile matrix (§7.1) | Not in the audit: proposed on 2026-12-10 on the count of the band register, which a second model reproduced on `main` at `f4ed5f0` | Decided on 2026-12-10: the name *stages to examine first*. The profile orients the author; the type of object and its decisions decide which stages are published; one node can have several key stages, each with a decision, an owner and an expected evidence, as STOST-SPEC-001 §2 provides. `function`, `activity` and `architecture class` rest for now on the editorial examples, `interface` on one registered node. ISO/IEC/IEEE 24748-1 stays a methodological reference, with no column that would suggest a one-to-one correspondence with `LC-A`–`LC-N` |
| D7 | Add lint checks T9–T13 after the trial of §13 | After the trial on a small sample | The rules are approved now; the new editorial checks become binding after the trial on the four READMEs. In the series of pull requests, T9 already checks the SToST projection and T10 the structure of READMEs. PRP-002 records these assignments before further checks are introduced |

## 13. What changed and what stays open

**Changed in 0.4.0.** D8 (§12): the stages to examine first of each profile, with their basis (§7.1); the criterion of §8.1 beside them; ISO/IEC/IEEE 24748-1 as a methodological reference (§8.2, §14). DEFINITIONS.md section 6 shows the matrix as a generated view.

**Changed in 0.3.0.** The authority ratified D1–D7 on 2026-12-09 (§12), and the text applies them: one role per README and the rule for a second profile (§6); the meaning of the statuses, and no `reviewed` from a green lint alone (§6.2); TRL left to the programme (§8.1); `classified_under` and the homes of terms (§9.3); the lint assignments (§11.1).

**Changed in 0.2.0**, on the audit of 2026-12-08:
- the rule on shared rows (§8.1);
- four rows for `012-110` (§8.4) and a row for the installer of `028-110` (§8.5);
- no digital twin is implied by the uses of a model (§8.3);
- the summary of `012-110` in §4.2 now includes `LC-D` and `LC-G`;
- the fields `role` and `profile`, and the levels band and master range (§6);
- acceptance per role (§6.2);
- the position of the audit on each decision (§12).

**Next step: a trial**, before the model meets the 1,477 leaves.

| Tree | Nodes | What the reader is asked |
|---|---|---|
| Pilot, PR #2 | `008-100`, `008-200` | Where do I go to level the aircraft before weighing it, and which data must the programme provide? |
| Band, PR #3 | `012-110`, `028-110` | The passage between designer, verifier and user, stage by stage |

The result to report is the choice the reader actually made, the sentence that guided it, and any question left without an answer. Two conditions hold before the trial:
- the four READMEs must first be written to the model, because today's stubs fail by construction;
- the reader must not have seen this model.

**Open.**
- The trial of the four READMEs, after which the checks A5 and A7–A9 become binding (D7).
- Two placements are still undecided:
  - the home of the maintenance information model (`059-300` or a subdivision of it);
  - the home of the propulsive storage module.
- The class of installation records pointed to by `028-110` (`059-310`, to confirm).
- The source README of range `000–009` in Q-plus-A cites LC01–LC14. Debt in the source; not carried here.
- The basis of §7.1 grows with each registered chapter: `function`, `activity` and `architecture class` have no registered decision yet, and `interface` has one node.

## 14. Sources

| Source | Plane | Use here |
|---|---|---|
| Q-plus-A `02_LIFECYCLE_MODEL/README.md`, v0.7.1, revision I, commit `4da4efd`: §1, §2.3, §2.4, §3, §13 | 2 | LC-letter stages, C-GROWTH states, publication classes P0–P2, TRL as an overlay |
| README of the S-ATLAS band and node `000-000` (branch of PR #2, `bbbcbb7`) | 2 | Grammar, rule N5, decisions C7, C10 and C3 |
| v2.3 package README of `028-150` | 2 | Boundaries of the mixed example |
| Audit of this proposal, 2026-12-08 (text 0.1.0) | 2 | Rule on shared rows, the corrections of §8.4 and §8.5, positions on D1–D7, the trial |
| S1000D: data module, information set, DMRL, BREX, applicability | 1, concepts only | Granularity and information needs; the issue is declared by the programme |
| ARP4754B, ARP4761A (both December 2023) | 1, concepts only | Failure conditions of a function are assessed downstream |
| ATA iSpec 2200 | 1, form only | The numbering form of the grammar |
| ISO/IEC/IEEE 24748-1:2024 | 1, concepts only; table of contents read | Methodological reference for life-cycle stages and their adaptation (§8.2); `LC-A`–`LC-N` are not mapped one to one onto its six stages |
| STOST-SPEC-001 §2; the band register at binding 0.8.0 | 2 | Profiles suggest stages to examine; the count behind §7.1 |

## 15. Revisions

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-08 | First issue, on the audit brief and its lifecycle addendum |
| 0.2.0 | 2026-12-08 | Audit of 0.1.0 applied: shared rows, `012-110` and `028-110`, digital twin, front matter and levels, acceptance per role, positions on D1–D7, the trial |
| 0.3.0 | 2026-12-09 | D1–D7 ratified by the authority, with its positions (§12), and applied in §6, §6.2, §8.1, §9.3, §11.1 and §13 |
| 0.4.0 | 2026-12-10 | D8 decided by the authority: the stages to examine first of each profile (§7.1), the criterion of §8.1 beside them, ISO/IEC/IEEE 24748-1 as a methodological reference (§8.2, §14) |
