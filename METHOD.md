# Method

[Home](README.md) · [All systems](nodes/README.md) · [Catalogue](nodes/catalogue.md)

How a page of the atlas is read, what it rests on and how it is built. Everything here is a proposal. Section 8 says what has not been checked.

## 1. Seven terms

| Term | Meaning |
| --- | --- |
| System | A system of the S1000D Standard Numbering System, as the standard lists it: 55, for example. The atlas lists every system of the generic SNS and of the SNS of air vehicles, engines and equipment. |
| Node | A section of a system, as the standard lists it: 55-20, for example. A node has a page once the atlas has studied it. The atlas adds no node of its own. |
| Family | A group of information codes that need the same things upstream: the description codes 040 and 041, for example. What a family needs is written once, for all nodes. |
| Artifact type | A kind of engineering artifact: a requirement, a definition, an analysis, a test, a production record, a support record or an approval. The atlas holds types. The artifacts of one aircraft belong to its programme. |
| Need and gate | A need is an artifact that the content of a publication requires. A gate is a state that an artifact must have reached before the publication is released. |
| Plate | The page of one node: the families that apply to it, what they need, what the node adds, and what is still open. |
| Archetype | A pattern written once for a kind of section that recurs: which families such a section publishes and with which information codes, which it does not publish and why, and what is still to be decided. A plate that follows an archetype states only where it differs. A family can also say once what holds for every node that states nothing else. |

## 2. How to read a page

A page opens with **In short**: what the node publishes, what that takes, which gates it waits for, which archetype it follows and what is still open. The numbered sections give the detail.

| Section | It answers |
| --- | --- |
| 1. The node | What is this node, and which questions about it are open? |
| 2. Publications of the node | Which families apply, with which information codes, and who says so: the plate, its archetype or the family? Which do not apply, and which are undecided? A reason or a question of the plate itself stands in full. One that is written once is named there and stands in the catalogue. |
| 3. What each publication needs | Which artifact does each family need (N), and which must have reached a state first (G)? |
| 4. Specific to this node | What does this page add to the common rules, and why? |
| 5. The artifacts, in order of creation | In which order can the artifacts be created, and by which action? |
| 6. Shared with other nodes | Which artifacts serve other nodes too? |
| 7. Certification profiles | Which paragraphs of an example certification basis ask for these artifacts? |
| 8. Measure | How much of the page comes from the common rules? |
| 9. How the node's own artifacts connect | A diagram of what the page adds. |

| Mark | Meaning |
| --- | --- |
| ▲ | The artifact type is safety-relevant. |
| N, G | Need and gate that come from the common rules of a family. |
| n, g | Need and gate that this page adds. |
| † | An information code that the chapter of its information set does not name. The code itself is in the standard's list. |
| * | In the diagram, an artifact that this page adds. |

The common rules of every family, and every artifact type with its action, are in the [catalogue](nodes/catalogue.md). Every link of every page is one row of [links.csv](nodes/links.csv).

The page of a system lists the sections that the standard gives to that system. A studied section links to its page. A section that was read and has no page says why. Every other section stands there by its code alone, because its name is in the table of the standard. The page also says which codes the standard leaves to projects.

A page closes with its document control. The page of a node or of a system names its content by a digest of the text above that table, and names neither the issue of the atlas nor the version of the tool. Such a page changes only when its content does. The list of systems and the catalogue name the issue.

## 3. What a link rests on

Each need and each gate names its basis.

| Basis | Meaning |
| --- | --- |
| S1000D | The text or the schema of the standard asks for this input. The reference gives the chapter or the element. |
| PROFILE | The certification basis of a programme asks for it. The paragraph is kept in a profile, outside the rules, so that the atlas stays programme-agnostic. CS-25 is the example profile. |
| PRACTICE | Engineering practice as the author of the issue states it. No source has confirmed it yet. |

The catalogue counts the links by basis in its section [On what the links rest](nodes/catalogue.md#8-on-what-the-links-rest). Treat a PRACTICE link as a claim to be audited.

## 4. Safety First

Safety First stands above every other aim. Every family names a safety-relevant need or gate, or says why none applies. A page can add to the common rules and cannot take anything away from them. The full rules of the method are in the [catalogue](nodes/catalogue.md#2-rules-of-the-method-proposal).

## 5. What comes from S1000D and what does not

| From the standard, Issue 6 | The atlas's own proposal |
| --- | --- |
| The codes of all systems and sections | The families and what each of them needs |
| The short names of the systems, and of the nodes that are studied | The artifact types, their actions and their codes |
| The information codes | The links with the basis PRACTICE |
| References to chapters, tables, elements and attributes | The evolution patterns |

The atlas carries none of the standard's text. Definitions and descriptions are in the atlas's own words, and a reader needs a copy of the standard to follow the references.

## 6. Artifact codes

Each artifact type has an identifier (`ANA-LOADS`) and a code (`AN001`): two letters for the class, then three digits. The classes are RQ requirement, DF definition, AN analysis, TS test, PR production, SP support and AP approval. A code is never changed, used again or deleted. The register is [data/artifact-codes.csv](data/artifact-codes.csv), document ATLAS-ART-001. Every code in it has the status proposed.

## 7. Building and checking

The tools need Python 3.11 or later and nothing else. Run them from the root of the repository. On some systems the command is `python3`.

```sh
python -I -B tools/atlas_build.py check data/atlas.json
python -I -B tools/atlas_build.py verify data/atlas.json --codes data/artifact-codes.csv --out nodes
python -I -B tools/atlas_codes.py check data/artifact-codes.csv
python -I -B tools/test_atlas_build.py
python -I -B tools/test_atlas_codes.py
```

`check` validates the source. `verify` compares the pages byte for byte with what the source generates. To change the atlas, edit `data/atlas.json` and build the pages again. Do not edit a page.

```sh
python -I -B tools/atlas_build.py check data/atlas.json
python -I -B tools/atlas_codes.py plan --atlas data/atlas.json --register data/artifact-codes.csv
python -I -B tools/atlas_build.py plan data/atlas.json --codes data/artifact-codes.csv
python -I -B tools/atlas_build.py apply data/atlas.json --codes data/artifact-codes.csv --out nodes --replace
```

`plan` writes nothing and lists what `apply` would write. `apply --replace` writes over the pages that it generated before and deletes nothing. When a new artifact type needs a code, `atlas_codes.py apply` writes a new register beside the old one. `atlas_build.py query` answers single questions from the source, such as `query data/atlas.json node 55-20` or `query data/atlas.json system 55`.

A node is studied by adding its plate to `nodes` in the source. `check` then compares it with the standard's list: the code has to be a section of that list, and the plate has to name the table that lists it. A plate that follows an archetype names it and holds only the statements that differ. `check` reports a statement that repeats what the plate gets anyway. `query data/atlas.json archetype ARC-FUNCTION` lists an archetype and what each of its plates states itself.

## 8. Status and limits

- **Nothing is ratified.** The owner has not yet ratified any page, family, artifact type or code.
- **No audit yet.** The content was drafted by an AI model (Claude) under the owner's direction. A second, independent reading has not been made, and no specialist has reviewed it.
- **The archetypes rest on few plates.** Each one was drawn from a single studied plate. The plates that follow it take its selection of information codes unless they say otherwise. No archetype has been compared with a real manual.
- **Coverage is partial.** The [list of systems](nodes/README.md) counts the sections that are studied. Most are not.
- **A code has one page.** The standard gives some systems more than one table, and a code can stand in several of them with different meanings. Today the atlas can study such a code for one table only.
- **The standard was read in one copy of Issue 6.** The list of systems and sections comes from a register of the standard's tables, and the information codes were checked against a register of the standard's list. Both registers and the working tables of each study hold text of the standard, so they stay outside this repository.
- **Paragraphs of CS-25 were read through an automatic account of the publisher's pages**, not through a verbatim copy. Each profile entry says how it was read.
- **The evolution patterns are not tied to a life cycle scale.**
- **Nothing generates a data module.** The atlas says what a publication needs. It does not write one.
- **The diagrams are Mermaid text.** They were not rendered while the pages were built.
- **The tools were run on Linux** with Python 3.11, 3.12 and 3.13, and not on Windows or macOS.

## Document control

| Field | Value |
| --- | --- |
| Document ID | ATLAS-MTH |
| Version | 0.3.0 |
| Date | 2026-12-31 |
| Status | Proposed. Not ratified, not audited. |
| Applies to | ATLAS from 0.7.0, built by `atlas_build.py` 0.6.0 |
