# S-ATLAS

**Sustainable Aviation Top-Level Architecture Schema**

S-ATLAS is a programme-agnostic atlas of aircraft engineering. It starts from the nodes of the S1000D Standard Numbering System (SNS) and says, node by node, which engineering artifacts have to exist before each publication of that node can be written, how each artifact evolves, and what has to be done to create it.

> **Proposed. Not ratified, not audited.** S-ATLAS is a proposal by Amedeo Pelliccia. Nothing here authorises maintenance, the release of a publication or an airworthiness decision. Safety First stands above every other aim of the atlas.

## One example

Open **[55-20 · Elevator](nodes/55/55-20.md)**. Its first lines answer three questions:

1. What does this node publish? Descriptions, inspections, repairs and the other families of information codes that apply to it.
2. What does that take? The requirements, definitions, analyses, tests, production records and approvals behind those publications.
3. What must have happened first? The states to reach before publication, such as the approval of the airworthiness limitations.

The rest of the page shows every link and what it rests on.

## Start here

| You want to | Open |
| --- | --- |
| see what one node needs | [nodes/55/55-20.md](nodes/55/55-20.md) |
| see the sections of one system | [nodes/05/README.md](nodes/05/README.md) |
| see every system, and how much of it is studied | [nodes/README.md](nodes/README.md) |
| look up a family of information codes or a type of artifact | [nodes/catalogue.md](nodes/catalogue.md) |
| learn how a page is read, what it rests on and how it is built | [METHOD.md](METHOD.md) |

## What is in the repository

| Folder | Holds |
| --- | --- |
| `nodes/` | The pages: the list of all systems, one folder for each system with its page, and one page for each studied node. They are generated, so they are not edited by hand. |
| `data/` | The source of the pages: `atlas.json` and the register of artifact codes. |
| `tools/` | The two scripts that check the source and write the pages, with their tests. |

## What it is not

- It is not S1000D and does not replace it. Of the standard it carries codes, chapter references, element names, the short names of the systems and the short names of the studied nodes. It carries no definition and no other text. Read it beside your own copy of Issue 6.
- It is not the data of a programme. It holds types of artifacts. The artifacts of one aircraft belong to its programme.
- It is not complete. Every system of the list has its page, and most sections are not studied yet. The list of systems counts them.

## Earlier work

Until 2026-12-30 this branch held the lifecycle model, the exchange contract and the 21-50 experiment (working draft 05). All of it is kept, unchanged, on the branch [`wd05-experiment`](https://github.com/AmedeoPelliccia/S-ATLAS/tree/wd05-experiment).

Licence: [CC0-1.0](LICENSE). Document ID `ATLAS-RDM`, version 0.2.0, 2026-12-31.
