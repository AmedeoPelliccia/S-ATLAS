# Catalogue: rules, families and artifact types

[All systems](README.md) · [Method](../METHOD.md)

## 1. Purpose

Starting from the SNS nodes that S1000D defines, trace every engineering artifact that concerns a node over its whole life cycle, describe how each artifact evolves, and name the actions needed to create it.

## 2. Rules of the method (proposal)

| Rule | Name | Text |
| --- | --- | --- |
| R0 | Safety First | Safety First stands above every other aim. Every family names a safety-relevant need or gate, or says why none applies. A plate can add to the common rules and cannot take anything away from them. A family is not publishable for a node while one of its safety-relevant needs or gates is missing. |
| R1 | Entry by node | A plate is entered by one SNS node as the standard lists it. The atlas adds no node of its own. |
| R2 | Families before nodes | What a family of information codes needs is written once, for all nodes. A plate adds only what is specific to its node, and says why. |
| R3 | Every link has a basis | Each need and each gate names its basis: S1000D, PROFILE or PRACTICE. |
| R4 | Complete against a declared list | On each plate every family of this issue is applied, not applicable with a reason, or undecided with the question. 'All' means: all families of this issue. The statement can be the plate's own, that of its archetype or that of the family (rule R9). |
| R5 | Types, not instances | The atlas holds types of artifacts. The artifacts of one aircraft or serial belong to a programme. |
| R6 | One artifact, written once | An artifact that serves several nodes is one type. Each plate says with which nodes it is shared, and the other plate says the same. |
| R7 | Programme-agnostic | Paragraphs of a certification basis are kept in a profile, outside the rules and the plates' needs. |
| R8 | No text of the standard | Of S1000D the atlas carries codes, chapter references, element names, the short names of the systems and the short names of the nodes that it has studied. A section that is not studied yet is carried by its code and by the table that lists it. Definitions and descriptions are in the atlas's own words. |
| R9 | Written once | A kind of section that recurs has an archetype: which families such a section publishes and with which information codes, which it does not publish and why, and what is still to be decided. A plate that follows an archetype states only where it differs. A family can say once what holds for every node that states nothing else. A plate's own statement counts before that of its archetype, and the archetype's before that of the family. |

Bases of a link:

- **S1000D**: The standard's text or schema asks for this input. The reference gives the chapter or the element, as read in the owner's copy of Issue 6.
- **PROFILE**: The certification basis of a programme asks for it. The paragraph is in a profile.
- **PRACTICE**: Engineering practice as stated by the author of this issue. No source has confirmed it yet. To be audited.

## 3. Families of information codes

| Family | What it publishes | Information codes | Published under | S1000D information set | Codes that chapter names | Not named there | Schema |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-DESC | Description: what the node is, how it is made, how it works | 040, 041, 042, 043, 044 | the node | Chap 5.2.1.2 | 5 of 5 | — | descript |
| F-DATA | Technical data: limits, settings and values | 030, 033, 034 | the node | Chap 5.2.1.2 | 3 of 3 | — | descript |
| F-PARTS | Parts data: illustrated parts lists and their indexes | 941, 942 | the node | Chap 5.2.1.5; Chap 5.3.1.3 | 2 of 2 | — | ipd |
| F-REMINST | Removal, installation and assembly | 510, 520, 530, 540, 710, 711, 712, 720, 730, 740, 920, 921, 922, 923 | the node | Chap 5.2.1.3.1 | 4 of 14 | 710, 711, 712, 720, 730, 740, 920, 921, 922, 923 | proced |
| F-SERV | Servicing: replenishment, lubrication, cleaning, surface protection | 210, 212, 214, 215, 240, 241, 242, 243, 250, 251, 257, 258, 259 | the node | Chap 5.2.1.3.1; Chap 5.2.1.3.4 | 13 of 13 | — | proced |
| F-ADJTEST | Adjustment, rigging, tests and checks | 270, 271, 272, 273, 276, 320, 340, 341, 342, 343, 345, 360, 361, 362, 364, 365 | the node | Chap 5.2.1.3.1 | 16 of 16 | — | proced |
| F-INSP | Inspection: scheduled and special inspections, visual and non-destructive examination | 280, 281, 282, 283, 284, 310, 311, 312, 350, 351, 352, 353, 354, 355, 357, 358, 359 | the node | Chap 5.2.1.3.1; Chap 5.2.1.3.3 | 17 of 17 | — | proced |
| F-PLAN | Maintenance planning: time limits, scheduled tasks, mandatory limitations | 000 | generic system 05 | Chap 5.2.1.6 | 1 of 1 | — | schedul |
| F-FAULT | Fault reporting and isolation | 410, 411, 412, 413, 414, 420, 429, 430, 440 | the node | Chap 5.2.1.3.2 | 6 of 9 | 410, 429, 440 | fault |
| F-REPAIR | Structure repair: damage limits and repairs | 285, 286, 661, 662, 663, 664, 665, 667 | the node | Chap 5.2.2.2 | 6 of 8 | 285, 286 | proced |
| F-STORE | Storage: preservation, packing, handling and transport | 170, 810, 811, 812, 820, 830, 840, 850, 860, 870, 890 | the node | Chap 5.2.1.3.5 | 9 of 11 | 170, 812 | proced |
| F-WIRING | Wiring data and diagrams | 051, 052, 054, 056, 057, 058 | the node | Chap 5.2.1.4 | 5 of 6 | 054 | wrngdata, wrngflds |
| F-SW | Software documentation and loading | 090, 550, 750, 752 | the node | Chap 5.2.1.9 | 1 of 4 | 090, 750, 752 | proced |
| F-COMP | Maintenance of the equipment off the product | 320, 341, 342, 351, 352, 353, 361, 530, 710, 712, 915 | the node | Chap 5.2.1.9; Chap 5.3.1.4 | 9 of 11 | 710, 712 | proced |
| F-DISP | Disposal: making safe, and disposing of the product and its substances | 990, 992, 997, 998 | the node | none found | 0 of 4 | 990, 992, 997, 998 | proced |
| F-SB | Service bulletins: changes after entry into service | 930, 933, 934 | the node | Chap 5.2.1.16 | 3 of 3 | — | sb |
| F-INTRO | Introduction of an information set or of a publication | 018 | the node | Chap 5.3.1.2 | 1 of 1 | — | descript |
| F-CID | Common lists: abbreviations, terms, symbols, and the specifications and documents that apply | 005, 006, 007, 00V | the node | Chap 5.2.1.18 | 4 of 4 | — | descript |
| F-BR | Business rules of the project | 022, 024 | the node | Chap 4.10.1; Chap 4.10.2.4 | 2 of 2 | — | brdoc; brex |
| F-FRONT | Front matter of a publication | 001, 004, 008, 009, 00A, 00B, 00C, 00D, 00R, 00S, 00T, 00U | the node | Chap 5.3.1.1; Chap 3.9.4 | 12 of 12 | — | frontmatter; descript |
| F-GENSAFE | General warnings, cautions and safety data | 012 | the node | Chap 5.2.2.3 | 1 of 1 | — | descript |
| F-GEN | General data of a node | 010 | the node | Chap 5.2.2.3 | 1 of 1 | — | descript |
| F-LIST | Lists of support equipment and of consumables for the whole product | 060, 070 | the node | Chap 5.2.2.3 | 2 of 2 | — | descript |
| F-STD | General maintenance procedures and standard practices | 913 | the node | Chap 5.2.1.3.1 | 0 of 1 | 913 | proced |
| F-SAFE | Making safe for maintenance and return to service | 560, 561, 563, 760, 761 | the node | Chap 5.2.1.3.1 | 3 of 5 | 760, 761 | proced |
| F-LOAP | List of applicable publications | 014 | the node | Chap 5.2.1.20 | 1 of 1 | — | frontmatter; descript |
| F-MATSHEET | Material data sheets | 074, 077 | the node | Chap 5.2.1.17 | 2 of 2 | — | descript |
| F-MATLIST | Lists and indexes of materials: suppliers, hazardous materials | 013, 014, 016, 019 | the node | Chap 5.2.1.17 | 4 of 4 | — | descript |
| F-LIFE | Limitations of worthiness: lives, the usage they assume, the maintenance that safety relies on | 000 | the node | Chap 3.9.5.1; Chap 8.2.1, Table 4 | 1 of 1 | — | not given in the chapters read |
| F-CHECK | Maintenance checklists and inspections | 200, 310, 320, 870 | generic system 05 | Chap 5.2.1.21; Chap 3.9.5.2.14 | 4 of 4 | — | checklist |
| F-MALLOC | Maintenance allocation | 916 | the node | Chap 5.2.1.6; Chap 3.9.5.2.5 | 1 of 1 | — | schedul |

A code counts as named when the chapter writes it, alone or as a pattern such as 2YY, in its text or inside a data module code. Named: 139 of 169 codes. The grouping into families is the atlas's own.

- F-REMINST: The chapter names the removal side (5YY). The installation codes are named in other chapters of the standard, not in this one.
- F-FAULT: The chapter gives the fault isolation procedures the range 420 to 428, written here code by code.
- F-STORE: The codes are those inside the data module codes that the chapter gives.
- F-SW: The chapter has a paragraph on software data; of the family's codes it names only the unloading one, through the pattern 5YY. The others are in Chap 8.4.1.
- F-DISP: Chap 5.2 and 5.3 were searched for the family's codes and name none of them; the codes are in Chap 8.4.1.
- F-BR: The standard codes both at 00-00 when they hold for the whole product: the business rules document under 024 (Chap 4.10.1) and the data module that exchanges the rules under 022 (Chap 4.10.2.4). Both can also be written for one system, at the node that heads it.
- F-FRONT: The chapter gives these codes for the front matter of any publication; the node is the one that heads the publication.
- F-GENSAFE: Named there for the list of warnings, the safety charts and the danger areas of a cross-servicing guide.
- F-GEN: Named there for the methods of grounding and for the data that helps to fight a fire.
- F-STD: The chapter leaves the information codes of general maintenance procedures to the definitions of the nodes. Code 913 stands in the standard's list of information codes; the chapter does not name it.
- F-SAFE: The chapter names the 5YY side. The codes that bring a system back into use stand in the standard's list of information codes; the chapter does not name them.
- F-LIFE: The chapter on the data module code sets the information code to 000 when the node gives the function, and has the title of 04-10 among its examples (Chap 3.9.5.1). No coding rule of the standard names system 04.
- F-CHECK: The chapter codes an introduction and five kinds of data module under system 05: checks and services at 05-10, the check of unpacked equipment at 05-20, preventive maintenance inspections and special inspections at 05-40, 05-50 and 05-60, and the operational checkout at 05-00.
- F-MALLOC: The standard says that all that is needed to build the allocation is held in the record of the logistics support analysis (Chap 5.2.1.6).

What a family says for every node that states nothing else (rule R9):

| Family | Says | Reason or question |
| --- | --- | --- |
| F-INTRO | not applicable | An introduction is written for a set of information or for a publication. The coding rules of the standard place it at the node that heads the set, not here. |
| F-CID | not applicable | The common lists are kept once for the product, at 00-00 (Chap 5.2.1.18). |
| F-BR | not applicable | Business rules are coded for the whole product at 00-00, or for a system at its node SS-00 (Chap 4.10.1, Chap 4.10.2.4), not at this node. |
| F-FRONT | not applicable | Front matter belongs to a publication, at the node that heads it. |
| F-GENSAFE | undecided | Does the node need general warnings and cautions of its own (information code 012), besides those inside its procedures? |
| F-GEN | undecided | Does the node need general data of its own (information code 010)? |
| F-LIST | not applicable | The chapter that names these lists writes them for the whole product (Chap 5.2.2.3). At a node the required items stand in each procedure. |
| F-STD | undecided | Are there general maintenance practices that belong to this node alone (information code 913)? |
| F-SAFE | undecided | Does maintenance of this node need a deactivation and a reactivation procedure of its own (560, 760), or do the procedures of the product at 00-20 cover it? |
| F-LOAP | not applicable | The list of applicable publications is kept at 00-40 (Chap 5.2.1.20). |
| F-MATSHEET | not applicable | Material data is kept once for the product, at 00-50 (Chap 5.2.1.17). |
| F-MATLIST | not applicable | Material data is kept once for the product, at 00-50 (Chap 5.2.1.17). |
| F-LIFE | not applicable | Lives, the usage they assume and the maintenance that safety relies on are published at the nodes of system 04 (Chap 8.2.1, Table 4). |
| F-CHECK | undecided | Does the programme use the information set of maintenance checklists and inspections (Chap 5.2.1.21)? If it does, the checks of this system are published under system 05. |
| F-MALLOC | not applicable | The maintenance allocation is kept once, at 05-80 (Chap 5.2.1.6). |

## 4. Common rules: what each family needs

▲ marks a safety-relevant artifact (rule R0).

### F-DESC · Description: what the node is, how it is made, how it works

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| DF001 DEF-ARCH | Functional description and architecture | need | PRACTICE |  |
| DF004 DEF-GEOM | 3D definition and drawings | need | PRACTICE |  |
| DF002 DEF-ICD | Interface definition with neighbouring nodes | need | PRACTICE |  |
| DF003 DEF-MATPROC | Material and process specifications | need | PRACTICE | to describe how the node is made |
| SP005 SUP-ILLUS | Illustrations derived from the definition | need | PRACTICE |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| DF004 DEF-GEOM | 3D definition and drawings | gate: released | PRACTICE |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: description |  |

### F-DATA · Technical data: limits, settings and values

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| ▲ DF010 DEF-LIMITS | Limits and settings record | need | PRACTICE |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ DF010 DEF-LIMITS | Limits and settings record | gate: released | PRACTICE | after the tests that confirm the values |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: data relevant to maintenance |  |

### F-PARTS · Parts data: illustrated parts lists and their indexes

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| SP004 SUP-PROV | Provisioning data | need | S1000D: Chap 3.9.5.2.7 | parts information drawn from a provisioning database |
| DF005 DEF-EBOM | Engineering parts list | need | S1000D: Chap 3.9.5.2.7 | or from engineering data |
| SP005 SUP-ILLUS | Illustrations derived from the definition | need | PRACTICE |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | gate: released | PRACTICE |  |

### F-REMINST · Removal, installation and assembly

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| DF008 DEF-INST | Installation and rigging definition | need | PRACTICE |  |
| AN009 ANA-MAINT | Maintainability and accessibility analysis | need | PRACTICE |  |
| ▲ DF010 DEF-LIMITS | Limits and settings record | need | PRACTICE | torques and clearances |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqPersons, productionMaintData |  |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| SP002 SUP-CONS | Consumables and materials list | need | S1000D: proced.xsd, preliminaryRqmts/reqSupplies |  |
| SP004 SUP-PROV | Provisioning data | need | S1000D: proced.xsd, preliminaryRqmts/reqSpares |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: removal and replacement |  |

### F-SERV · Servicing: replenishment, lubrication, cleaning, surface protection

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| AN010 ANA-PM | Preventive maintenance analysis | need | PRACTICE | which servicing and how often |
| DF003 DEF-MATPROC | Material and process specifications | need | PRACTICE |  |
| ▲ DF010 DEF-LIMITS | Limits and settings record | need | PRACTICE | quantities and pressures |
| SP002 SUP-CONS | Consumables and materials list | need | S1000D: proced.xsd, preliminaryRqmts/reqSupplies |  |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqPersons, productionMaintData |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: servicing |  |

### F-ADJTEST · Adjustment, rigging, tests and checks

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| DF008 DEF-INST | Installation and rigging definition | need | PRACTICE | rigging data |
| ▲ DF010 DEF-LIMITS | Limits and settings record | need | PRACTICE | acceptance values |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqPersons, productionMaintData |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: testing and adjustment |  |

### F-INSP · Inspection: scheduled and special inspections, visual and non-destructive examination

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| AN010 ANA-PM | Preventive maintenance analysis | need | PRACTICE | which inspections and how often |
| DF004 DEF-GEOM | 3D definition and drawings | need | PRACTICE | areas and access |
| ▲ DF010 DEF-LIMITS | Limits and settings record | need | PRACTICE | acceptance limits |
| AN009 ANA-MAINT | Maintainability and accessibility analysis | need | PRACTICE |  |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqPersons, productionMaintData |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| TS009 TST-NDT | Inspection method qualification | gate: report accepted | PRACTICE | for the non-destructive examination codes |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP004 APP-AWL | Approved airworthiness limitations | gate: approved or accepted | PROFILE: airworthiness limitations | for the inspections that are airworthiness limitations |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: inspection |  |

### F-PLAN · Maintenance planning: time limits, scheduled tasks, mandatory limitations

Published under generic system 05 of the standard (Chap 8.2.1). The data module code carries the system of the node, and its subsystem where the split is needed (Chap 5.2.1.6). On the plates of system 05 itself the data stands at the node.

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| AN010 ANA-PM | Preventive maintenance analysis | need | S1000D: Chap 3.9.5.2.5 | preventive maintenance analysis behind the task data |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: Chap 3.9.5.2.5 | task analysis results |
| ▲ AP008 APP-SMR | Approved scheduled maintenance requirements | need | S1000D: Chap 3.9.5.2.5, rqmtSource/@sourceOfRqmt | the standard's examples of where a requirement comes from name the review board |
| ▲ AP004 APP-AWL | Approved airworthiness limitations | need | PROFILE: airworthiness limitations |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ AP004 APP-AWL | Approved airworthiness limitations | gate: approved or accepted | PROFILE: airworthiness limitations |  |
| ▲ AP008 APP-SMR | Approved scheduled maintenance requirements | gate: approved or accepted | PROFILE: scheduled maintenance requirements: approval by the authority |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: scheduling information |  |

### F-FAULT · Fault reporting and isolation

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| AN013 ANA-FAULT | Fault isolation analysis | need | PRACTICE |  |
| ▲ AN007 ANA-SAFETY | Safety assessment | need | PRACTICE | failure modes to be isolated |
| DF001 DEF-ARCH | Functional description and architecture | need | PRACTICE |  |
| DF006 DEF-SCHEM | Schematics and wiring definition | need | PRACTICE |  |
| SP001 SUP-GSE | Support equipment and tools definition | need | PRACTICE |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | PRACTICE |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: troubleshooting |  |

### F-REPAIR · Structure repair: damage limits and repairs

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| ▲ AN014 ANA-REPAIR | Damage and repair substantiation | need | PRACTICE |  |
| DF003 DEF-MATPROC | Material and process specifications | need | PRACTICE |  |
| TS001 TST-MAT | Material and process tests | need | PRACTICE | substantiation of repairs |
| SP002 SUP-CONS | Consumables and materials list | need | S1000D: proced.xsd, preliminaryRqmts/reqSupplies |  |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqPersons, productionMaintData |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| ▲ AP006 APP-REPAIR | Repair design approval | gate: approved or accepted | PROFILE: repair design |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PRACTICE | Stated by the author. No paragraph of the example profile was read for this family. |

### F-STORE · Storage: preservation, packing, handling and transport

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| DF003 DEF-MATPROC | Material and process specifications | need | PRACTICE | preservation |
| ▲ DF010 DEF-LIMITS | Limits and settings record | need | PRACTICE | storage limits and life |
| DF004 DEF-GEOM | 3D definition and drawings | need | PRACTICE | handling and lifting points |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: storage limits and handling |  |

### F-WIRING · Wiring data and diagrams

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| DF006 DEF-SCHEM | Schematics and wiring definition | need | PRACTICE |  |
| DF005 DEF-EBOM | Engineering parts list | need | PRACTICE |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| DF006 DEF-SCHEM | Schematics and wiring definition | gate: released | PRACTICE |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: wiring |  |

### F-SW · Software documentation and loading

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| DF007 DEF-SW | Software and data configuration definition | need | PRACTICE |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| ▲ AP003 APP-COMPL | Compliance record | gate: approved or accepted | PROFILE: compliance of software |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PRACTICE | Stated by the author. No paragraph of the example profile was read for this family. |

### F-COMP · Maintenance of the equipment off the product

The same information codes as on the product, at item location C (Chap 4.3.8).

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| SP003 SUP-CMP | Supplier component data | need | PRACTICE |  |
| DF004 DEF-GEOM | 3D definition and drawings | need | PRACTICE |  |
| DF005 DEF-EBOM | Engineering parts list | need | PRACTICE |  |
| ▲ DF010 DEF-LIMITS | Limits and settings record | need | PRACTICE |  |
| TS005 TST-QUAL | Equipment qualification tests | need | PRACTICE | test values come from qualification |
| TS006 TST-ACCEPT | Unit acceptance test | need | PRACTICE | test before return to service |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqPersons, productionMaintData |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance | verification on the bench |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: instructions of required appliances | Only where the aircraft instructions point to the component data as the place of the instruction. |

### F-DISP · Disposal: making safe, and disposing of the product and its substances

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| SP006 SUP-EOL | End-of-life treatment definition | need | PRACTICE |  |
| DF003 DEF-MATPROC | Material and process specifications | need | PRACTICE |  |
| SP002 SUP-CONS | Consumables and materials list | need | PRACTICE |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | PRACTICE |  |
| SP006 SUP-EOL | End-of-life treatment definition | gate: validated on the product | PRACTICE |  |

### F-SB · Service bulletins: changes after entry into service

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| DF004 DEF-GEOM | 3D definition and drawings | need | PRACTICE | the changed definition |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| SP004 SUP-PROV | Provisioning data | need | PRACTICE | kits and parts |
| AN011 ANA-MTA | Maintenance task analysis | need | PRACTICE |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | PRACTICE |  |
| ▲ AP003 APP-COMPL | Compliance record | gate: approved or accepted | PROFILE: approval of the change |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |

### F-INTRO · Introduction of an information set or of a publication

The coding rules of the standard place an introduction at the node that heads its information set: 00-00 for the sets of the whole product.

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| RQ003 REQ-PUB | Publication requirements and list of required data modules | need | S1000D: Chap 5.3.1.2: purpose, scope and structure of the publication |  |
| RQ004 REQ-BR | Business rule decisions of the project | need | S1000D: Chap 5.3.1.2: how warnings, cautions, notes and change marks are used; updating and comments |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: introduction |  |

### F-CID · Common lists: abbreviations, terms, symbols, and the specifications and documents that apply

The standard compiles these lists from the introductions written for each set of information; see Chap 5.2.1.18. The links below name what stands behind both.

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| RQ005 REQ-TERM | Approved names, terms, abbreviations and symbols | need | PRACTICE |  |
| DF004 DEF-GEOM | 3D definition and drawings | need | S1000D: Chap 3.9.1: engineering drawings as the source of names |  |
| DF003 DEF-MATPROC | Material and process specifications | need | PRACTICE | for the specifications and documents that the reader must follow |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| RQ005 REQ-TERM | Approved names, terms, abbreviations and symbols | gate: agreed | PRACTICE |  |

### F-BR · Business rules of the project

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| RQ004 REQ-BR | Business rule decisions of the project | need | S1000D: Chap 4.10.1: the document that records the business rules; Chap 4.10.2.4: the same rules in the form that is exchanged |  |
| RQ003 REQ-PUB | Publication requirements and list of required data modules | need | PRACTICE | the rules follow from what has to be published |
| RQ004 REQ-BR | Business rule decisions of the project | gate: agreed | PRACTICE |  |

### F-FRONT · Front matter of a publication

The standard says that five kinds of front matter can be created automatically with its front matter schema (Chap 3.9.4) and that some front matter has to be authored (Chap 5.3.1.1). The lists of abbreviations, terms and symbols are in family F-CID. The applicability tables of the same table of the standard are not treated in this issue. Codes 00Y and 00Z, two further lists of the standard's list of codes, are named by neither chapter and stand in no family.

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| RQ003 REQ-PUB | Publication requirements and list of required data modules | need | S1000D: Chap 3.9.4: the lists of data modules, of contents and of illustrations repeat what the publication holds |  |
| RQ004 REQ-BR | Business rule decisions of the project | need | S1000D: BRDP-S1-00460, BRDP-S1-00461: which front matter, and under which codes |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: Chap 3.9.4: technical standard record of the technical changes built in |  |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: Chap 3.9.4: list of the support equipment that the tasks of the publication require |  |
| SP002 SUP-CONS | Consumables and materials list | need | S1000D: Chap 3.9.4: list of the supplies that the tasks of the publication require |  |
| SP004 SUP-PROV | Provisioning data | need | S1000D: Chap 3.9.4: list of the spares that the tasks of the publication require |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | gate: released | PRACTICE |  |

### F-GENSAFE · General warnings, cautions and safety data

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| ▲ AN015 ANA-GHAZ | Hazard areas and general precautions of the product | need | PRACTICE |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | PRACTICE | for the warnings that apply to many tasks |
| SP005 SUP-ILLUS | Illustrations derived from the definition | need | PRACTICE | charts and drawings of the danger areas |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ AN015 ANA-GHAZ | Hazard areas and general precautions of the product | gate: issue for approval | PRACTICE |  |

### F-GEN · General data of a node

Code 010 is a general code. What it needs depends on the node, so the common rule holds one need and each plate adds its own.

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | gate: released | PRACTICE |  |

### F-LIST · Lists of support equipment and of consumables for the whole product

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: Chap 5.2.2.3: list of the handling equipment |  |
| SP002 SUP-CONS | Consumables and materials list | need | S1000D: Chap 5.2.2.3: list of the consumables |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: list of special tools |  |

### F-STD · General maintenance procedures and standard practices

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| DF003 DEF-MATPROC | Material and process specifications | need | PRACTICE |  |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqPersons, productionMaintData |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| SP002 SUP-CONS | Consumables and materials list | need | S1000D: proced.xsd, preliminaryRqmts/reqSupplies |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: other general procedures |  |

### F-SAFE · Making safe for maintenance and return to service

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| DF001 DEF-ARCH | Functional description and architecture | need | PRACTICE |  |
| DF006 DEF-SCHEM | Schematics and wiring definition | need | PRACTICE |  |
| ▲ AN007 ANA-SAFETY | Safety assessment | need | PRACTICE |  |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqPersons, productionMaintData |  |
| ▲ AN012 ANA-HAZ | Task hazard analysis | need | S1000D: proced.xsd, preliminaryRqmts/reqSafety |  |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: proced.xsd, preliminaryRqmts/reqSupportEquips |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |
| ▲ AP007 APP-ICA | Release of the maintenance instructions as instructions for continued airworthiness | gate: approved or accepted | PROFILE: instructions for continued airworthiness: other general procedures |  |

### F-LOAP · List of applicable publications

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| RQ003 REQ-PUB | Publication requirements and list of required data modules | need | S1000D: Chap 5.2.1.20: the publications and documents of the package |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| RQ003 REQ-PUB | Publication requirements and list of required data modules | gate: agreed | S1000D: Chap 5.2.1.20: the list is agreed with the customer |  |

### F-MATSHEET · Material data sheets

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| SP002 SUP-CONS | Consumables and materials list | need | S1000D: Chap 5.2.1.17: one data sheet for each material or product |  |
| ▲ SP007 SUP-SDS | Safety data of materials from their suppliers | need | PRACTICE |  |
| DF003 DEF-MATPROC | Material and process specifications | need | S1000D: Chap 5.2.1.17: specification references of a data sheet |  |
| ▲ SP007 SUP-SDS | Safety data of materials from their suppliers | gate: delivered | PRACTICE |  |

### F-MATLIST · Lists and indexes of materials: suppliers, hazardous materials

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| SP002 SUP-CONS | Consumables and materials list | need | S1000D: Chap 5.2.1.17: lists and indexes of the materials |  |
| ▲ SP007 SUP-SDS | Safety data of materials from their suppliers | need | PRACTICE | for the list of hazardous material |
| ▲ SP007 SUP-SDS | Safety data of materials from their suppliers | gate: delivered | PRACTICE |  |

### F-LIFE · Limitations of worthiness: lives, the usage they assume, the maintenance that safety relies on

Code 000 is also the code of maintenance planning (family F-PLAN), which is published under generic system 05. Here the data stands at its own node. What it draws on differs from node to node, so each plate adds its own sources.

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| ▲ AP004 APP-AWL | Approved airworthiness limitations | need | PROFILE: airworthiness limitations | the approved limitations that this data states or rests on |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ AP004 APP-AWL | Approved airworthiness limitations | gate: approved or accepted | PROFILE: airworthiness limitations |  |

### F-CHECK · Maintenance checklists and inspections

Published under generic system 05; for three of the five kinds the data module code carries the system that the data is for. The chapter speaks of checks before, during and after use and of equipment kept ready for its mission. Whether a programme uses this information set is its own decision.

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| AN010 ANA-PM | Preventive maintenance analysis | need | S1000D: Chap 5.2.1.21 | the checks rest on the analysis made for the scheduled maintenance programme |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| ▲ TS010 TST-PROC | First verification of the procedures | gate: report accepted | S1000D: Chap 3.7 (first verification); dmStatus/qualityAssurance |  |

### F-MALLOC · Maintenance allocation

One allocation for the product, at 05-80.

| Artifact | Name | Role | Basis | Note |
| --- | --- | --- | --- | --- |
| AN011 ANA-MTA | Maintenance task analysis | need | S1000D: Chap 5.2.1.6 | the record of the logistics support analysis is what the allocation is built from |
| SP001 SUP-GSE | Support equipment and tools definition | need | S1000D: Chap 3.9.5.2.5, maintAllocation: list of tools |  |
| ▲ DF009 DEF-CONFIG | Configuration and effectivity record | need | S1000D: identAndStatusSection/dmStatus/applic |  |
| AN011 ANA-MTA | Maintenance task analysis | gate: issue for approval | PRACTICE |  |

## 5. Archetypes

An archetype is a pattern written once: which families a kind of section publishes and with which information codes, which families it does not publish and why, and what is still to be decided. A plate that follows an archetype states only where it differs (rule R9).

### ARC-PRODUCT

**Node of the whole product.** A section of the generic systems 00 to 18. It holds information about the product as a whole and no hardware of its own. Each such plate applies the family that is at home there; the archetype says why the families of the hardware do not apply.

Followed by: [00-00](00/00-00.md), [00-10](00/00-10.md), [00-20](00/00-20.md), [00-30](00/00-30.md), [00-40](00/00-40.md), [00-50](00/00-50.md), [04-00](04/04-00.md), [04-10](04/04-10.md), [04-20](04/04-20.md), [04-30](04/04-30.md), [05-00](05/05-00.md), [05-10](05/05-10.md), [05-20](05/05-20.md), [05-40](05/05-40.md), [05-50](05/05-50.md), [05-60](05/05-60.md), [05-80](05/05-80.md).

| Family | Says | Information codes, reason or question |
| --- | --- | --- |
| F-DESC | not applicable | No description is asked of this node. The product is described at 00-00. |
| F-DATA | not applicable | The node holds no limits or settings of its own. |
| F-PARTS | not applicable | The node has no parts of its own. Parts are listed at the nodes of the hardware. |
| F-REMINST | not applicable | Nothing is removed or installed at this node. |
| F-SERV | not applicable | Servicing of the product is the subject of system 12. |
| F-ADJTEST | not applicable | No adjustment or test belongs to this node. |
| F-INSP | not applicable | Inspections are written at the nodes of the hardware and planned under system 05. |
| F-FAULT | not applicable | Faults are isolated at the nodes of the systems. |
| F-REPAIR | not applicable | Repairs are written at the nodes of the structure. |
| F-STORE | not applicable | Storage of the product is the subject of system 10. |
| F-WIRING | not applicable | Wiring data is kept under its own system. |
| F-SW | not applicable | The node holds no software. |
| F-COMP | not applicable | The node is no equipment. |
| F-DISP | not applicable | Disposal is no subject of this node. |
| F-SB | not applicable | A service bulletin is coded at the node that it changes. |
| F-CID | not applicable | The common lists are kept once, at 00-00 (Chap 5.2.1.18). |
| F-BR | not applicable | Coded once for the whole product, at 00-00 (Chap 4.10.1, Chap 4.10.2.4). |
| F-FRONT | not applicable | No publication is headed by this node in the chapters read. |
| F-GENSAFE | not applicable | The chapter that names the general safety data puts it at 00-00 (Chap 5.2.2.3). |
| F-GEN | not applicable | The chapters read name general data at 00-00 and at 00-10 only. |
| F-LIST | not applicable | The lists for the whole product are at 00-00 in the chapter that names them (Chap 5.2.2.3). |
| F-STD | not applicable | General maintenance procedures of the product belong to 00-10. |
| F-SAFE | not applicable | Making the product safe is the subject of 00-20. |
| F-MATSHEET | not applicable | Material data is kept once, at 00-50 (Chap 5.2.1.17). |
| F-MATLIST | not applicable | Material data is kept once, at 00-50 (Chap 5.2.1.17). |
| F-CHECK | not applicable | Checklists are written for the systems of the hardware and published under system 05 (Chap 5.2.1.21). |

Left to the plate or to the family's own rule: F-PLAN, F-INTRO, F-LOAP, F-LIFE, F-MALLOC.

### ARC-GENERAL

**General node of a system.** The node SS-00 of a system of the air vehicle. The standard gives it no definition. The atlas reads it as the place of what concerns the system as a whole and belongs to no single section. It publishes the description of the system. Whether it also holds a test of the whole system, the start of fault isolation and business rules of the system are three questions, asked here once for all systems. Drawn from the plate [27-00](27/27-00.md).

Followed by: [27-00](27/27-00.md), [32-00](32/32-00.md).

| Family | Says | Information codes, reason or question |
| --- | --- | --- |
| F-DESC | publishes | 040, 042 (on the product) |
| F-DATA | not applicable | Data is published at the section that holds the item. A plate that keeps data of the whole system at this node says so. |
| F-PARTS | not applicable | Published at the section that holds the item. |
| F-REMINST | not applicable | Published at the section that holds the item. |
| F-SERV | not applicable | Published at the section that holds the item. |
| F-INSP | not applicable | Published at the section that holds the item. |
| F-PLAN | not applicable | Scheduled tasks name the section that holds the item. |
| F-REPAIR | not applicable | The structure repair information set covers airframe structure; this node holds none. |
| F-STORE | not applicable | Published at the section that holds the item. |
| F-WIRING | not applicable | Schematics and wiring data are published at the section that holds the item. A plate that draws the whole system at this node says so. |
| F-SW | not applicable | Software belongs to the section that holds the computing means. |
| F-COMP | not applicable | Published at the section that holds the item. |
| F-DISP | not applicable | Published at the section that holds the item. |
| F-SB | not applicable | A service bulletin is coded at the section that the change concerns. |
| F-ADJTEST | undecided | Is there a test of the whole system (information code 345) that belongs to no single section? |
| F-FAULT | undecided | Does fault isolation start at this node, with a general description and an index (410, 420, 440), or inside each section? |
| F-BR | undecided | Does the project write business rules for this system alone? The standard allows it at the node SS-00 (Chap 4.10.2.4). |

Left to the plate or to the family's own rule: F-INTRO, F-CID, F-FRONT, F-GENSAFE, F-GEN, F-LIST, F-STD, F-SAFE, F-LOAP, F-MATSHEET, F-MATLIST, F-LIFE, F-CHECK, F-MALLOC.

### ARC-FUNCTION

**Function of a system.** A section that performs one function of a system through mechanical, hydraulic or electrical means on the product: one axis of the flight controls, for example. The selection of information codes is that of pitch control. Drawn from the plate [27-30](27/27-30.md).

Followed by: [27-10](27/27-10.md), [27-20](27/27-20.md), [27-30](27/27-30.md), [27-40](27/27-40.md), [27-50](27/27-50.md), [27-60](27/27-60.md), [27-70](27/27-70.md), [27-80](27/27-80.md), [27-90](27/27-90.md), [32-30](32/32-30.md), [32-50](32/32-50.md), [32-60](32/32-60.md).

| Family | Says | Information codes, reason or question |
| --- | --- | --- |
| F-DESC | publishes | 040, 042, 043, 044 (on the product) |
| F-DATA | publishes | 030, 033 (on the product) |
| F-PARTS | publishes | 941 (on the product) |
| F-REMINST | publishes | 510, 520, 720, 730 (on the product) |
| F-SERV | publishes | 240, 242 (on the product) |
| F-ADJTEST | publishes | 271, 276, 320, 340, 343, 345 (on the product) |
| F-INSP | publishes | 281, 310, 311 (on the product) |
| F-PLAN | publishes | 000 (on the product) |
| F-FAULT | publishes | 410, 411, 412, 413, 420, 429, 430 (on the product) |
| F-STORE | publishes | 812, 850 (on the product) |
| F-WIRING | publishes | 051, 054, 056, 057 (on the product) |
| F-COMP | publishes | 341, 342, 530, 710 (on the bench) |
| F-DISP | publishes | 997 (on the product) |
| F-SB | publishes | 930, 933 (on the product) |
| F-REPAIR | not applicable | The structure repair information set covers airframe structure; a function of a system holds mechanisms and no structure of its own. |
| F-SW | undecided | Does the system hold loadable software or data? It does where control is computed; the standard's definition also covers mechanical controls. |

Left to the plate or to the family's own rule: F-INTRO, F-CID, F-BR, F-FRONT, F-GENSAFE, F-GEN, F-LIST, F-STD, F-SAFE, F-LOAP, F-MATSHEET, F-MATLIST, F-LIFE, F-CHECK, F-MALLOC.

### ARC-EQUIPMENT

**Equipment.** A section made of equipment: assemblies that are fitted to the product, serviced and inspected on it, and overhauled on the bench. The selection of information codes is that of wheels and brakes. Drawn from the plate [32-40](32/32-40.md).

Followed by: [32-10](32/32-10.md), [32-20](32/32-20.md), [32-40](32/32-40.md), [32-70](32/32-70.md), [32-80](32/32-80.md), [32-90](32/32-90.md).

| Family | Says | Information codes, reason or question |
| --- | --- | --- |
| F-DESC | publishes | 040, 041, 042 (on the product) |
| F-DATA | publishes | 030 (on the product) |
| F-PARTS | publishes | 941 (on the product) |
| F-REMINST | publishes | 520, 711, 720 (on the product) |
| F-SERV | publishes | 214, 242 (on the product) |
| F-ADJTEST | publishes | 340, 361, 362, 364 (on the product) |
| F-INSP | publishes | 281, 310, 311, 353 (on the product) |
| F-PLAN | publishes | 000 (on the product) |
| F-FAULT | publishes | 410, 420 (on the product) |
| F-STORE | publishes | 812, 850, 890 (on the product) |
| F-COMP | publishes | 341, 353, 361, 530, 710, 712 (on the bench) |
| F-DISP | publishes | 997 (on the product) |
| F-SB | publishes | 930, 933 (on the product) |
| F-REPAIR | not applicable | The structure repair information set covers airframe structure; equipment is repaired off the product, in the component family. |
| F-WIRING | undecided | Does the equipment carry sensors or other wiring of its own? If it does: is that wiring drawn under this node or under the system that uses the signal? |
| F-SW | undecided | Does the equipment hold loadable software or data? It depends on the architecture. |

Left to the plate or to the family's own rule: F-INTRO, F-CID, F-BR, F-FRONT, F-GENSAFE, F-GEN, F-LIST, F-STD, F-SAFE, F-LOAP, F-MATSHEET, F-MATLIST, F-LIFE, F-CHECK, F-MALLOC.

## 6. Artifact types

| Artifact | Kind | Name | Action that creates it | Needs | Needs, if present | Evolution | Note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RQ001 REQ-AC | requirement | Aircraft-level requirements allocated to the node | Allocate the aircraft-level requirements and architecture decisions to the node | — | — | EV-REQ |  |
| ▲ AP001 APP-BASIS | approval | Certification basis and compliance plan | Agree with the authority which requirements apply to the node and how compliance will be shown | RQ001 | — | EV-APP |  |
| RQ002 REQ-NODE | requirement | Node requirements specification | Derive the requirements of the node: function, performance, interfaces, maintainability, safety | RQ001, AP001 | — | EV-REQ |  |
| DF001 DEF-ARCH | definition | Functional description and architecture | Define what the node does and how it is arranged | RQ002 | — | EV-DEF |  |
| DF002 DEF-ICD | definition | Interface definition with neighbouring nodes | Agree the mechanical, electrical and functional interfaces with the neighbouring nodes | DF001 | — | EV-DEF |  |
| DF003 DEF-MATPROC | definition | Material and process specifications | Select and specify materials, protections and special processes | RQ002 | — | EV-DEF |  |
| DF004 DEF-GEOM | definition | 3D definition and drawings | Model and draw the parts and their assembly | DF001, DF002, DF003 | — | EV-DEF |  |
| DF005 DEF-EBOM | definition | Engineering parts list | List the parts with their numbers, quantities and structure | DF004 | — | EV-DEF |  |
| DF006 DEF-SCHEM | definition | Schematics and wiring definition | Define the electrical, fluid and signal connections | DF001, DF002 | — | EV-DEF |  |
| DF007 DEF-SW | definition | Software and data configuration definition | Define the software and loadable data, their versions and how they are loaded | DF001 | — | EV-DEF |  |
| DF008 DEF-INST | definition | Installation and rigging definition | Define how the node is installed, adjusted and rigged on the product | DF004, DF002 | — | EV-DEF |  |
| ▲ DF009 DEF-CONFIG | definition | Configuration and effectivity record | Record which definition applies to which product standard and serial, and what is interchangeable | DF005 | — | EV-DEF | Safety-relevant because a publication applied to the wrong standard misleads the reader. |
| AN001 ANA-LOADS | analysis | Loads analysis | Derive the design loads of the node | RQ002, DF001 | RQ006 | EV-ANA | The spectrum of loads for fatigue follows from the assumed usage; the limit loads do not. |
| AN002 ANA-PERF | analysis | Functional performance analysis | Show by analysis that the node performs its function: sizing, authority, capacity | RQ002, DF001 | — | EV-ANA |  |
| AN003 ANA-MASS | analysis | Mass properties | Establish mass, centre of gravity and moments of the node | DF004, DF003 | — | EV-ANA |  |
| AN004 ANA-STRESS | analysis | Strength analysis | Show static strength and stiffness under the design loads | AN001, DF004, DF003 | — | EV-ANA |  |
| ▲ AN005 ANA-FDT | analysis | Fatigue and damage tolerance evaluation | Evaluate fatigue and damage tolerance and derive inspections and life limits | AN001, AN004, RQ006 | — | EV-ANA |  |
| ▲ AN006 ANA-AEROEL | analysis | Aeroelastic stability analysis | Show freedom from flutter and related instabilities and derive stiffness, balance and free-play limits | AN003, AN004, DF004 | — | EV-ANA |  |
| ▲ AN007 ANA-SAFETY | analysis | Safety assessment | Assess the hazards and failures of the node's functions and derive design and maintenance requirements | RQ002, DF001 | — | EV-ANA |  |
| AN008 ANA-ENV | analysis | Environmental and electromagnetic protection analysis | Analyse lightning, static electricity, corrosion and other environmental effects and define the protections | DF004, DF003 | — | EV-ANA |  |
| ▲ DF010 DEF-LIMITS | definition | Limits and settings record | Record the values that maintenance must respect: travels, clearances, torques, pressures, wear and storage limits, masses | DF008 | AN004, AN003, AN002, AN006, AN005, TS005 | EV-DEF | Released only after the tests that confirm the values. |
| AN009 ANA-MAINT | analysis | Maintainability and accessibility analysis | Analyse access, handling, removal paths and human factors of maintenance | DF004, DF008 | — | EV-ANA |  |
| AN010 ANA-PM | analysis | Preventive maintenance analysis | Select the scheduled maintenance tasks and their intervals | DF001, AN009 | AN005, AN007, AN008 | EV-ANA | S1000D names MSG-3 and S4000P as examples of this analysis (Chap 3.9.5.2.5). |
| AN011 ANA-MTA | analysis | Maintenance task analysis | Analyse each maintenance task: steps, persons, duration, tools, spares, supplies | AN010, AN009, DF008 | — | EV-ANA | S1000D names S3000L as an example source of these results (Chap 3.9.5.2.5). |
| ▲ AN012 ANA-HAZ | analysis | Task hazard analysis | Identify the hazards of each maintenance task and write the warnings and cautions | AN009, DF003 | AN007 | EV-ANA |  |
| AN013 ANA-FAULT | analysis | Fault isolation analysis | Derive fault symptoms, messages and isolation logic | AN007, DF001, DF006 | DF007 | EV-ANA |  |
| ▲ AN014 ANA-REPAIR | analysis | Damage and repair substantiation | Define allowable damage and repair designs and substantiate them | AN004, DF003 | AN005, AN003, AN006 | EV-ANA |  |
| TS001 TST-MAT | test | Material and process tests | Test coupons and elements to establish allowables and to qualify processes | DF003 | — | EV-TST |  |
| PR001 PRD-MBOM | production | Manufacturing parts list and assembly sequence | Arrange the parts list for manufacture and fix the assembly sequence | DF005, DF004 | — | EV-PRD |  |
| PR002 PRD-TOOL | production | Production tooling definition | Define the jigs and tools of manufacture and assembly | DF004, PR001 | — | EV-PRD |  |
| PR003 PRD-WI | production | Process plans and work instructions | Write how each part is made and each assembly is built | PR001, PR002, DF003 | — | EV-PRD |  |
| PR004 PRD-INSP | production | Inspection plan and first article inspection | Plan the inspections and prove the process on the first article | PR003, DF004 | — | EV-PRD |  |
| TS002 TST-STRUCT | test | Structural tests | Load the structure of the node to limit and, where required, to ultimate and fatigue conditions | AN004, AN001, PR004 | — | EV-TST |  |
| TS003 TST-STIFF | test | Stiffness and ground vibration tests | Measure stiffness and vibration modes to correlate the dynamic model | AN006, PR004 | — | EV-TST |  |
| TS004 TST-RIG | test | System integration tests on a rig | Test the functions, the performance and the failure cases of the system on a rig | DF001, DF006, AN002 | AN007, DF007 | EV-TST |  |
| TS005 TST-QUAL | test | Equipment qualification tests | Qualify the equipment against its specification: performance, environment, endurance | RQ002, PR004 | — | EV-TST |  |
| TS006 TST-ACCEPT | test | Unit acceptance test | Test each produced or repaired unit against its acceptance procedure | DF010, PR003 | — | EV-TST |  |
| PR005 PRD-ASBUILT | production | As-built record of each unit | Record for each unit its parts, serials, deviations and measured values | PR004, TS006 | — | EV-PRD |  |
| AP002 APP-PROD | approval | Production conformity arrangement | Arrange the transfer of the approved design data to production and the conformity of each unit | DF004, PR004 | — | EV-APP |  |
| PR006 PRD-REL | production | Release certificate of each unit | Release each unit as conforming to the approved design data | PR005, AP002 | — | EV-PRD |  |
| TS007 TST-GROUND | test | On-product ground tests | Test function, rigging and absence of interference on the product | DF008, DF010, PR006 | — | EV-TST |  |
| TS008 TST-FLIGHT | test | Flight tests | Show in flight what cannot be shown on the ground | TS007, AP001 | — | EV-TST |  |
| TS009 TST-NDT | test | Inspection method qualification | Qualify each non-destructive inspection method on reference standards | DF004, DF003 | AN005 | EV-TST |  |
| SP001 SUP-GSE | support | Support equipment and tools definition | Define the tools, test sets and ground equipment of maintenance | AN009, DF008 | — | EV-SUP |  |
| SP002 SUP-CONS | support | Consumables and materials list | List the consumables, materials and expendables of maintenance, with their hazards | DF003 | — | EV-SUP |  |
| SP003 SUP-CMP | support | Supplier component data | Obtain from the equipment manufacturer its maintenance, test and parts data | RQ002 | AP005 | EV-SUP |  |
| SP004 SUP-PROV | support | Provisioning data | Select the spares and build the parts data for supply | DF005, DF009 | AN011, SP003 | EV-SUP |  |
| SP005 SUP-ILLUS | support | Illustrations derived from the definition | Derive the illustrations of the publications from the 3D definition | DF004 | — | EV-SUP |  |
| SP006 SUP-EOL | support | End-of-life treatment definition | Define how the node is dismantled and neutralised and how its materials are recovered or disposed of | DF003, DF004 | — | EV-SUP |  |
| ▲ TS010 TST-PROC | test | First verification of the procedures | Verify each drafted procedure, on the product, on the bench or by table-top review as the project's rules decide, and record the result | AN011, AN012, SP001, PR006 | — | EV-TST | S1000D calls it first verification (Chap 3.7). Which method applies to which data module is a decision of the project (BRDP-S1-00018); a conforming unit is needed where the verification is on the object. |
| ▲ AP003 APP-COMPL | approval | Compliance record | Show compliance with each applicable requirement through accepted analyses and test reports | AP001 | AN001, AN004, AN005, AN006, AN007, AN002, AN008, TS001, TS002, TS003, TS004, TS005, TS007, TS008, DF007 | EV-APP |  |
| ▲ AP004 APP-AWL | approval | Approved airworthiness limitations | Obtain approval of the mandatory inspections, life limits and maintenance requirements | AP003 | AN005, AN007 | EV-APP |  |
| ▲ AP005 APP-EQUIP | approval | Equipment authorisation | Obtain the authorisation of the equipment against its minimum performance standard | TS005, AP001 | — | EV-APP |  |
| ▲ AP006 APP-REPAIR | approval | Repair design approval | Obtain approval of each repair design | AN014 | TS001 | EV-APP |  |
| ▲ AP007 APP-ICA | approval | Release of the maintenance instructions as instructions for continued airworthiness | Show that the maintenance instructions of the node are complete under the applicable rule and make them available | AP003 | AP004, TS010 | EV-APP | Who approves or accepts which part depends on the certification basis. |
| RQ003 REQ-PUB | requirement | Publication requirements and list of required data modules | Agree which publications and information sets the product needs, and list the data modules to be written | RQ001, AP001 | — | EV-REQ | S1000D calls the list of required data modules the DMRL (Chap 4.5). |
| RQ004 REQ-BR | requirement | Business rule decisions of the project | Decide each business rule decision point of the standard that applies, and record the decision | RQ003 | — | EV-REQ | S1000D marks its decision points as BRDP. |
| RQ005 REQ-TERM | requirement | Approved names, terms, abbreviations and symbols | Fix the names, terms, abbreviations and symbols that the information of the product uses | RQ004 | DF004 | EV-REQ | S1000D takes engineering drawings as the normal source of names (Chap 3.9.1). |
| ▲ AN015 ANA-GHAZ | analysis | Hazard areas and general precautions of the product | Find the danger areas around the product and the hazards that are not apparent, and state the general precautions | DF001, DF004 | AN007, AN008, AN002 | EV-ANA |  |
| ▲ SP007 SUP-SDS | support | Safety data of materials from their suppliers | Obtain from each supplier the safety data of its material: hazards, precautions, storage and disposal | SP002 | — | EV-SUP |  |
| ▲ RQ006 REQ-USAGE | requirement | Assumed usage of the product: missions, utilisation and operating spectrum | State the missions, the utilisation and the spectrum of operation that the evaluations of life assume, and keep them under change control | RQ001 | — | EV-REQ | The lives hold only while the product is used as assumed. |
| ▲ AN016 ANA-LIFE | analysis | Method for following fatigue life in service | Derive from the fatigue evaluation the steps and formulae that turn recorded usage into fatigue life used | AN005, RQ006 | TS002 | EV-ANA |  |
| ▲ AP008 APP-SMR | approval | Approved scheduled maintenance requirements | Obtain the authority's approval of the minimum scheduled tasks and intervals that the preventive maintenance analysis proposes | AN010 | — | EV-APP | In civil certification this is the report of a maintenance review board or of a maintenance type board. |

The needs between artifact types carry no basis of their own in this issue: each one is a statement of the author, to be audited like a link marked PRACTICE.

Kinds:

- **requirement**: What the node must do and what applies to it
- **definition**: What the node is: its design definition
- **analysis**: Studies that show or derive something by calculation or reasoning
- **test**: Evidence obtained by testing
- **production**: What is needed to build each unit and to show that it conforms
- **support**: What maintenance and supply need besides the instructions
- **approval**: Agreements and approvals of an authority or of an approved organisation

## 7. Evolution patterns (proposal, not tied to a life cycle scale)

| Pattern | States, in order |
| --- | --- |
| EV-REQ | drafted → agreed → allocated → shown as met → amended by change |
| EV-DEF | concept → preliminary → released → reconciled with the as-built product → changed in service |
| EV-ANA | first estimate → issue for approval → confirmed by test → kept current for changes and repairs |
| EV-TST | planned → article and set-up conformed → performed → report accepted |
| EV-PRD | defined → proven on the first article → applied to each unit → archived with the unit |
| EV-SUP | drafted from the design → validated on the product → delivered → revised from service experience |
| EV-APP | proposed → basis agreed → approved or accepted → kept valid through changes |

## 8. On what the links rest

| Links of the plates | S1000D | PROFILE | PRACTICE | Total |
| --- | --- | --- | --- | --- |
| rule | 822 | 327 | 937 | 2086 |
| plate | 5 | 58 | 121 | 184 |
| all | 827 | 385 | 1058 | 2270 |

## 9. Certification profiles

### CS-25 · Large aeroplanes, EASA

An example profile. The certification basis is a parameter of the programme.

Editions read:

- CS-25: Easy Access Rules for Large Aeroplanes (CS-25), online publication of EASA, revision of January 2023, read 2026-12-27. Each paragraph there carries its own ED Decision (Appendix H: H25.1 2017/015/R, H25.3 2003/2/RM, H25.4 2020/024/R, H25.5 2009/017/R). EASA lists CS-25 Amendment 28 (19 December 2023) as the latest; whether the paragraphs below changed with it was not checked.
- Part 21: Annex I to Regulation (EU) No 748/2012, read 2026-12-27 through EASA's AMC and GM (ED Decision 2021/007/R), EUR-Lex (Delegated Regulations (EU) 2021/699 and 2022/201), EASA's Easy Access Rules online and an EASA page of questions and answers.
- CS-ETSO: ETSO-C135a as published by EASA (ED Decision 2010/010/R).
- CS-25 Amendment 20: EASA's change information for that amendment, read 2026-12-28 for CS 25.1309(e), Appendix H H25.4(a)(5) and AMC 25-19. The document shows the amended text with its deletions struck through, and the page-reading tool does not show the strike-through. The consolidated text of AMC 25-19 was not read.
- EASA Certification Memorandum CM-MRB-001, Issue 01 of 8 February 2019, read 2026-12-29 through the page-reading tool, which gives an account of a document and not its text, here from a copy stored on 2026-10-19. It is guidance that does not bind. Whether a later issue exists was not checked. Its table of references gives the process standard of the international policy board at issue 00 of 2016; EASA's site lists Issue 02 of 1 October 2022, which was not read.
- CS-25, titles of paragraphs: the contents list of the same online publication (revision of January 2023), read 2026-12-31 through the page-reading tool and in search extracts of its pages, for the paragraphs on loads, control surfaces, control systems, landing gear and flight crew alerting. Only numbers and titles were taken from it.

Pages read:

- <https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25>
- <https://www.easa.europa.eu/certification-specifications/cs-25-large-aeroplanes>
- <https://www.easa.europa.eu/system/files/dfu/certification-memoranda-import-'final'%20EASA%20CM-S-001%20Issue%2001_Compliance%20with%20CS-25%20bird%20strike%20requirements_PUBL.pdf>
- <https://www.easa.europa.eu/en/downloads/32286/en>
- <https://www.easa.europa.eu/en/downloads/128185/en>
- <https://eur-lex.europa.eu/eli/reg_del/2021/699/oj/eng>
- <https://eur-lex.europa.eu/eli/reg_del/2022/201/oj/eng>
- <https://easa.europa.eu/da/downloads/128342/en>
- <https://www.easa.europa.eu/download/etso/ETSO-C135a_CS-ETSO_6.pdf>
- <https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=68>
- <https://easa.europa.eu/en/the-agency/faqs/initial-airworthiness>
- <https://easa.europa.eu/cs/downloads/32285/en>
- <https://www.easa.europa.eu/en/downloads/44531/en>
- <https://www.easa.europa.eu/fr/downloads/20998/en>
- <https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=65>
- <https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=66>

Read: content = the paragraph was read on the publisher's page through the page-reading tool, which returns an automatic account of the page and not a verbatim copy; title = only number and title were confirmed; indirect = known only through another document, named in the note.

| Artifact | Node | Family | Reference | Title | Read | Note |
| --- | --- | --- | --- | --- | --- | --- |
| AP001 APP-BASIS | any | any | Part 21, point 21.A.15 | Application | content | The application carries a certification programme for the demonstration of compliance. |
| AP003 APP-COMPL | any | any | Part 21, point 21.A.20 | Demonstration of compliance with the type-certification basis | content | Compliance is recorded in compliance documents and declared at the end. |
| AP007 APP-ICA | any | any | Part 21, point 21.A.7 | Instructions for continued airworthiness | indirect | Known through the recitals of Delegated Regulation (EU) 2021/699, which made the instructions part of the type certificate, and through extracts of the AMC and GM (ED Decision 2021/007/R). The European text of the point itself was not read. |
| AP007 APP-ICA | any | any | CS 25.1529 | Instructions for Continued Airworthiness | title | The paragraph points to Appendix H; its items are the entries below. |
| AP007 APP-ICA | any | F-DESC | CS-25 Appendix H, H25.3(a)(2), (a)(3) | Description of the aeroplane and its systems; basic control and operation | content |  |
| AP007 APP-ICA | any | F-DATA | CS-25 Appendix H, H25.3(a)(1), (b)(1), (f) | Data relevant to maintenance; wear limits; fastener data | content |  |
| AP007 APP-ICA | any | F-SERV | CS-25 Appendix H, H25.3(a)(4), (e) | Servicing; protective treatments after inspection | content |  |
| AP007 APP-ICA | any | F-PLAN | CS-25 Appendix H, H25.3(b)(1) | Scheduling information | content |  |
| AP007 APP-ICA | any | F-ADJTEST | CS-25 Appendix H, H25.3(b)(1), (b)(4) | Testing and adjustment; system tests and checks | content |  |
| AP007 APP-ICA | any | F-INSP | CS-25 Appendix H, H25.3(b)(1), (c), (d) | Inspection; access; special inspection techniques | content |  |
| AP007 APP-ICA | any | F-FAULT | CS-25 Appendix H, H25.3(b)(2) | Troubleshooting | content |  |
| AP007 APP-ICA | any | F-REMINST | CS-25 Appendix H, H25.3(b)(3) | Removal and replacement | content |  |
| AP007 APP-ICA | any | F-STORE | CS-25 Appendix H, H25.3(b)(4) | Other procedures, storage limits among them | content |  |
| AP007 APP-ICA | any | F-WIRING | CS-25 Appendix H, H25.5 | Instructions for the electrical wiring interconnection system | content |  |
| AP007 APP-ICA | any | F-COMP | CS-25 Appendix H, H25.1 | Instructions of engines, propellers and required appliances | content | The aeroplane's instructions include those of each required appliance, or the essential information where its maker supplies none. |
| AP007 APP-ICA | any | F-COMP | AMC and GM to Part 21, 21.A.7(a) | Supplier data and the instructions | indirect | Seen in extracts and in an EASA page of questions and answers: supplier data count as instructions where the aircraft instructions point to them; supplier data not related to limitations or scheduled maintenance may stay outside. |
| SP001 SUP-GSE | any | any | CS-25 Appendix H, H25.3(g) | List of special tools | content |  |
| AP004 APP-AWL | any | any | CS-25 Appendix H, H25.4 | Airworthiness Limitations Section | content | The section is approved, and so are its variations. It holds the structural limitations, the limit of validity, each certification maintenance requirement, and the limitations of the fuel tank system, of wiring and of lightning protection. |
| PR006 PRD-REL | any | any | Part 21, point 21.A.307 | Eligibility of parts for installation | content | Eligibility normally rests on an EASA Form 1; the point also lists the exceptions. Title in own words. |
| AP006 APP-REPAIR | any | any | Part 21, point 21.A.433 | Repair design | title |  |
| AN001 ANA-LOADS | 55-20 | any | CS 25.391 | Control surface loads: general | content |  |
| AN001 ANA-LOADS | 55-20 | any | CS 25.393 | Loads parallel to hinge line | title |  |
| AN005 ANA-FDT | 55-20 | any | CS 25.571 | Damage tolerance and fatigue evaluation of structure | content | Inspections derived from the evaluation go into the Airworthiness Limitations Section. |
| AN008 ANA-ENV | 55-20 | any | CS 25.581 | Lightning protection | title |  |
| AN008 ANA-ENV | 55-20 | any | CS 25.899 | Electrical bonding and protection against static electricity | title |  |
| AN006 ANA-AEROEL | 55-20 | any | CS 25.629 | Aeroelastic stability requirements | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. The paragraph itself was not read. |
| TS002 TST-STRUCT | 55-20 | any | CS 25.651 | Proof of strength | content | Limit load tests of control surfaces, including the fitting to which the control is attached. |
| TS007 TST-GROUND | 55-20 | any | CS 25.655 | Installation | content | No interference between movable tail surfaces over their full travel. |
| AN004 ANA-STRESS | 55-20 | any | CS 25.657 | Hinges | content | Bearing ratings, and strength and rigidity for loads along the hinge line. |
| AN007 ANA-SAFETY | system 27 | any | CS 25.671 | General (control systems) | title | A search extract of AMC 25.671 on EASA's page says that the paragraph covers every flight control system installation: primary, secondary, trim, lift, drag, feel and stability augmentation. |
| AN007 ANA-SAFETY | system 27 | any | CS 25.1309 | Equipment, systems and installations | content | Read in part: certification maintenance requirements are established under its point (e). |
| AP004 APP-AWL | system 27 | any | AMC 25-19 | Certification Maintenance Requirements | indirect | Known through EASA's change information for CS-25 Amendment 20, which shows the amended text with its deletions; the reading tool does not tell deleted text from new text. As read there: such a requirement is a scheduled task set at certification as a limitation; as a rule it comes from the safety analysis; a coordination committee sets the candidates beside the tasks of the maintenance review board; a change after certification needs approval. Whether the star categories remain in the current text was not settled. |
| AN001 ANA-LOADS | system 27 | any | CS 25.395; CS 25.397 | Control system; Control system loads | title |  |
| TS002 TST-STRUCT | system 27 | any | CS 25.681 | Limit load static tests | title |  |
| TS007 TST-GROUND | system 27 | any | CS 25.683 | Operation tests | title |  |
| AP005 APP-EQUIP | 32-40 | any | ETSO-C135a | Large aeroplane wheels and wheel and brake assemblies | content | A minimum performance standard. Meeting it is not an approval to install on a large aeroplane. |
| AN002 ANA-PERF | 32-40 | any | CS 25.731; CS 25.733 | Wheels; Tyres | title |  |
| AN007 ANA-SAFETY | 32-40 | any | CS 25.735 | Brakes and braking systems | title |  |
| AP007 APP-ICA | any | F-INTRO | CS-25 Appendix H, H25.3(a)(1) | Introduction: features and data of the aeroplane, as far as maintenance needs them | content |  |
| AP007 APP-ICA | any | F-LIST | CS-25 Appendix H, H25.3(g) | List of special tools | content |  |
| AP007 APP-ICA | any | F-STD | CS-25 Appendix H, H25.3(b)(4) | Other general procedures | content |  |
| AP007 APP-ICA | any | F-SAFE | CS-25 Appendix H, H25.3(b)(4) | Other general procedures | content | The paragraph speaks of general procedures. Making safe is not named in it. |
| AP004 APP-AWL | 04-30 | any | CS 25.1309(e); CS-25 Appendix H, H25.4(a)(5) | Certification maintenance requirements: set against the failure conditions of CS 25.1309(b), listed in the airworthiness limitations section | content | Read 2026-12-28 in EASA's change information for CS-25 Amendment 20. Both paragraphs read the same in a search extract and in the account of the page. |
| AN010 ANA-PM | 04-30 | any | AMC 25-19 | Certification Maintenance Requirements | indirect | Known through EASA's change information for CS-25 Amendment 20, which shows the amended text with its deletions; the reading tool does not tell deleted text from new text. As read there: such a requirement is a scheduled task set at certification as a limitation; as a rule it comes from the safety analysis; a coordination committee sets the candidates beside the tasks of the maintenance review board; a change after certification needs approval. Whether the star categories remain in the current text was not settled. |
| AP008 APP-SMR | any | any | EASA CM-MRB-001 Issue 01 | Maintenance Review Board Report / Maintenance Type Board Report development process | content | A certification memorandum: guidance that does not bind. As read there: to meet the scheduling information of Appendix H, H25.3(b)(1), the maker may use the process of a maintenance review board or of a maintenance type board; the memorandum recommends the first for large aeroplanes above 15 000 kg of maximum take-off mass (6.1.1); the report holds the initial minimum scheduled requirements and EASA approves it (1.1, 7.1); parts with a life limit follow the data sheet of the type certificate or the airworthiness limitations section (7.4.8). |
| AN008 ANA-ENV | 05-20 | any | EASA CM-MRB-001 Issue 01, 7.4.8 | Sections of the report: systems and powerplant, structure, zonal inspections | content | As read there, the analyses for wiring and for lightning and radiated fields feed these sections; they are not sections of their own. |
| AN007 ANA-SAFETY | 27-90 | any | CS 25.672 | Stability augmentation and automatic and power-operated systems | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| DF010 DEF-LIMITS | system 27 | any | CS 25.675 | Stops | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 27-40 | any | CS 25.677 | Trim systems | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 27-70 | any | CS 25.679 | Control system gust locks | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| DF004 DEF-GEOM | system 27 | any | CS 25.685; CS 25.689; CS 25.693 | Control system details; Cable systems; Joints | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| DF001 DEF-ARCH | 27-50 | any | CS 25.697; CS 25.699 | Lift and drag devices, controls; Lift and drag device indicator | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| DF001 DEF-ARCH | 27-60 | any | CS 25.697; CS 25.699 | Lift and drag devices, controls; Lift and drag device indicator | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| DF001 DEF-ARCH | 27-80 | any | CS 25.697; CS 25.699 | Lift and drag devices, controls; Lift and drag device indicator | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 27-50 | any | CS 25.701 | Flap and slat interconnection | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 27-80 | any | CS 25.701 | Flap and slat interconnection | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 27-40 | any | CS 25.703 | Take-off warning system | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 27-50 | any | CS 25.703 | Take-off warning system | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 27-60 | any | CS 25.703 | Take-off warning system | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 27-80 | any | CS 25.703 | Take-off warning system | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN001 ANA-LOADS | 27-20 | any | CS 25.351; CS 25.353 | Yaw manoeuvre conditions; Rudder control reversal conditions | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN001 ANA-LOADS | 27-50 | any | CS 25.345; CS 25.457 | High lift devices; Wing-flaps | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN001 ANA-LOADS | 27-60 | any | CS 25.373 | Speed control devices | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN001 ANA-LOADS | 27-70 | any | CS 25.415 | Ground gust conditions | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN001 ANA-LOADS | 27-80 | any | CS 25.345 | High lift devices | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | system 32 | any | CS 25.1309 | Equipment, systems and installations | content | Read in part: certification maintenance requirements are established under its point (e). |
| AN007 ANA-SAFETY | 32-30 | any | CS 25.729 | Extending and retracting mechanisms | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 32-50 | any | CS 25.745 | Nose-wheel steering | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN007 ANA-SAFETY | 32-60 | any | CS 25.729; CS 25.1322 | Extending and retracting mechanisms; Flight Crew Alerting | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN001 ANA-LOADS | 32-10 | any | CS 25.473; CS 25.479; CS 25.481; CS 25.483; CS 25.485; CS 25.489 | Landing load conditions and assumptions; Level landing conditions; Tail-down landing conditions; One-gear landing conditions; Side load conditions; Ground handling conditions | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN001 ANA-LOADS | 32-20 | any | CS 25.473; CS 25.479; CS 25.489; CS 25.499; CS 25.509 | Landing load conditions and assumptions; Level landing conditions; Ground handling conditions; Nose-wheel yaw and steering; Towing Loads | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| AN001 ANA-LOADS | 32-50 | any | CS 25.495; CS 25.499 | Turning; Nose-wheel yaw and steering | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| TS005 TST-QUAL | 32-10 | any | CS 25.723 | Shock absorption tests | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |
| TS005 TST-QUAL | 32-20 | any | CS 25.723 | Shock absorption tests | title | Number and title as in the contents list of EASA's online publication, read 2026-12-31. |

Note: artifact types on no plate of this issue: none.

## Document control

| Field | Value |
| --- | --- |
| Document ID | ATLAS-CAT |
| Version | 0.8.1 |
| Date | 2026-12-31 |
| Status | Proposed. Not ratified, not audited. |
| Generated | by atlas_build.py 0.6.0 from atlas.json (SHA-256 d6a72b87359f2027…). Artifact codes from the register of ATLAS-ART-001 (SHA-256 0dac8a215751141f…). Do not edit by hand: change the source and build again. |
| Standard read | S1000D Issue 6, owner's copy. Cited by chapter, table, code, element and attribute name. Of its names the atlas carries the short names of the systems and of the studied nodes. Every information code of the families was checked against the owner's register of information codes, statuses included (check of 2026-12-28). The list of systems and sections was taken from the owner's register of the SNS, Chap 8.2.1 and Chap 8.2.5 (2026-12-31). |
