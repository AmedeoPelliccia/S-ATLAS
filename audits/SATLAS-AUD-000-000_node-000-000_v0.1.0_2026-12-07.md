# SATLAS-AUD-000-000 — Audit of node 000-000 (General Introduction)

| Field | Value |
|---|---|
| Document ID | `SATLAS-AUD-000-000` |
| Version | 0.1.0 |
| Date | 2026-12-07 |
| Object | Group `000-000_General-Introduction` of the S-ATLAS source tree: its README and nine items, 1,763 lines |
| Source | Q-plus-A at commit `4da4efdd`; the source is unchanged since |
| Result | Group `000-000` and subdivisions `000-010` to `000-080` in this repository, version 0.2.0, status `draft` |
| Method | Every file read in full. Every link resolved. Every statement about a standard or a document checked at the source, or declared not verified |
| Auditor | Claude. **The same hand audited and rebuilt the node; a second reader is expected before the merge** |

> **Planes.** Each finding says whether it concerns (1) standards and established engineering, (2) the doctrine of the authority, or (3) a theoretical hypothesis. No finding here is of plane 3.

---

## 1. Result in brief

The node is sound in intent and well organised: it tells a reader what S-ATLAS is, why it exists, how it is numbered and controlled. Its defects fall into four kinds:

1. **Every link out of S-ATLAS was broken.** All nine targets exist, but each link climbed too few or too many folders.
2. **Its grammar was the retired one.** The node described "nodes" and "items" as flat Markdown files, which contradicts both the rule of one README per node and the grammar proposed for this repository.
3. **Four statements on standards were wrong or unverified.** They concerned the correspondence with ATA, the description of iSpec 2200, the chapters reserved by ATA and the S1000D issue.
4. **The agnosticism subdivision named programmes in its normative body**, contradicting its own §3. It also gave one of them an energy carrier that the programme's own record contradicts.

Every correction below was made by a deterministic script. Its old texts name programmes, so it stays outside this repository; the authority holds a copy. Every correction is listed here. **What a correction did not settle is listed as open (§4); no wording was changed for style alone.**

## 2. Corrections applied to every file (C)

| ID | Correction | Plane |
|---|---|---|
| C-01 | Front matter: new code and document id (`S-ATLAS-000-0N0`), `level`, `group`; the former identifiers are recorded in §2.1 of this audit | 2 |
| C-02 | The `ata_ref` field removed: its values were assigned inside S-ATLAS and never read in an ATA source; they are recorded in §2.1 | 1 |
| C-03 | The codes of the retired items become those of the subdivisions in titles, tables, reading orders, diagrams and DMC short forms (`000-000-00N` and `000-000-N00` → `000-0N0`) | 2 |
| C-04 | Links inside the node follow it. The band, range and chapter READMEs are those of this repository. Documents of Q+ATLANTIDE outside S-ATLAS are linked where they live, in Q-plus-A | — |
| C-05 | Terms: *node* → *group*, *item* → *subdivision*, in text, headings, anchors and diagrams | 2 |
| C-06 | Glossary rows corrected wherever they appear: Chapter, Group, Subdivision, Delta group, ATA, ATA 100, iSpec 2200 | 1, 2 |
| C-07 | The retired name G-ATLAS, in anchors and diagram identifiers, becomes S-ATLAS | 2 |
| C-08 | The placeholder `00X-900` becomes `NNN-900` | 2 |
| C-09 | Editorial: "an S-ATLAS", "a subdivision" | — |
| C-10 | `status: draft`; the former `baseline` is recorded in §2.1, with the note that no integrity anchor was ever stamped (see O-05). Version 0.2.0 | 2 |
| C-11 | At the authority's review of 2026-12-07, a template keeps only the fields it needs: `document_id`, `title`, `code`, `level`, `group`, `agnostic`, `status`, `version`, `date` (and the `ief_anchor` that `000-070` prescribes). `owner`, the former identifiers, the ATA reference and the source leave the front matter, the owner and the ATA reference also leave the header lines and footprints, and the tags table of `000-040` follows | 2 |

### 2.1 Identity history

All ten source files had `status: baseline` and owner `Q-DATAGOV`, and none had a stamped integrity anchor.

| Code here | Source folder | Source document id | Source ATA reference (assigned inside S-ATLAS) |
|---|---|---|---|
| `000-000` | `000-000_General-Introduction` and `000-000-000_General-Introduction-Overview` | `S-ATLAS-000-000-README` and `S-ATLAS-000-000-000` | `00-00` and `00-00-00` |
| `000-010` | `000-000-100_Scope-and-Definitions` | `S-ATLAS-000-000-001` | `00-00-01` |
| `000-020` | `000-000-200_Purpose-and-Mission` | `S-ATLAS-000-000-002` | `00-00-02` |
| `000-030` | `000-000-300_Programme-and-Product-Agnosticism` | `S-ATLAS-000-000-003` | `00-00-03` |
| `000-040` | `000-000-400_How-to-Use-This-Architecture-and-Data-Set` | `S-ATLAS-000-000-004` | `00-00-04` |
| `000-050` | `000-000-500_Numbering-and-Structure-Orientation` | `S-ATLAS-000-000-005` | `00-00-05` |
| `000-060` | `000-000-600_Standards-Alignment-ATA-iSpec-2200` | `S-ATLAS-000-000-006` | `00-00-06` |
| `000-070` | `000-000-700_Document-Control-and-Configuration` | `S-ATLAS-000-000-007` | `00-00-07` |
| `000-080` | `000-000-800_Traceability-and-Evidence-Index` | `S-ATLAS-000-000-008` | `00-00-08` |

## 3. Findings and their correction (F)

### Group README and overview — `000-000`

| ID | Finding | Correction | Plane |
|---|---|---|---|
| A-01 | All outward links were broken by a wrong depth: the Model Digital Constitution, the lifecycle model, the evidence framework (IEF), the ATA/iSpec 2200 and S1000D standards folders, and the band README | Linked where they live (C-04) | — |
| F-000-1 | The overview was a separate item `000-000-000`, the "General Introduction Overview", beside the README that introduced the same group | Joined to the group README as its *Overview* section, one heading level down. One glossary and one reference list; the overview's terms and its CS-25 reference added. Its former identity is in §2.1 | 2 |
| F-000-2 | The canonical path pointed into Q-plus-A | Path in this repository | — |
| F-000-3 | The item table gave each item an "ATA ref" (`00-00-01` …) that no ATA source supports | Column removed; the former values recorded in §2.1 (C-02) | 1 |
| F-000-4 | Navigation pointed to sibling groups not in this repository | Points to the chapter README and to `000-400` | — |
| F-000-5 | "S-ATLAS mirrors the structure of ATA 100 / iSpec 2200 so that every chapter, section, and subject has a direct analogue", and "Group `000-000` (ATA 00-00)" | Form, not meaning: the equivalence is declared entry by entry (`000-060`) | 1 |
| F-000-6 | The "Four-Tier Hierarchy" diagram showed five tiers, the last one "Individual Markdown Files" | Hierarchy of this repository | 2 |
| F-000-7 | The "Structure of This Node" tree listed flat files `000-000-001-….md` that no longer existed even in the source | Tree of the group as it is | — |
| F-000-8 | Two glossaries and two reference tables would have stood in one README | Merged; no definition was lost | — |

### `000-010` Scope and Definitions (from `000-000-100`)

| ID | Finding | Correction | Plane |
|---|---|---|---|
| F-010-1 | "System-level design details … reside in the relevant system bands, `010–099`": `010–099` are master ranges of this band, and design details belong to programmes | "reside in programme documentation; the master ranges `010–099` of this band hold the agnostic function slots of the systems" | 2 |
| F-010-2 | A programme folder path of another repository (`01-02-XX-02_CERTIFICATION/`) | "each programme's certification documentation" | 2 |
| F-010-3 | The structural terms defined *node* and *item*, with an item as "a single markdown file" | Group, subdivision and delta group defined (C-06) | 2 |

### `000-020` Purpose and Mission (from `000-000-200`)

| ID | Finding | Correction | Plane |
|---|---|---|---|
| F-020-1 | "Mirroring ATA chapter–section–subject numbering so existing toolchains … remain valid" | Form of ATA numbering; equivalence entry by entry | 1 |
| — | The list of constitutional values matches the Preamble of the Model Digital Constitution | Verified; unchanged | 2 |

### `000-030` Programme and Product Agnosticism (from `000-000-300`)

| ID | Finding | Correction | Plane |
|---|---|---|---|
| F-030-1 | The normative body named two programmes of the Q+ATLANTIDE fleet: in the table of §2.1, in the list of §3, in the diagram and in the glossary. §3 of the same item defines this as a defect | Bindings named by technology ("battery-electric architecture", "liquid-hydrogen architecture"); programmes removed | 2 |
| F-030-2 | §4 "Reference Programme Instantiations" was illustrative, yet named the programmes and attributed to one of them an energy carrier that its own decision record contradicts | Replaced by the rule: programmes and their carriers are recorded in their own repositories, never here | 2 |
| F-030-3 | Impact studies were placed in a folder path of another repository, with a link to one programme's folder | "the programme's own documentation, outside S-ATLAS"; the link removed | 2 |

### `000-040` How to Use (from `000-000-400`)

| ID | Finding | Correction | Plane |
|---|---|---|---|
| F-040-1 | The navigation tree and conventions described the source repository and the flat item files | Tree and conventions of this repository, L2×10 | 2 |
| F-040-2 | A step pointed to "§4" of the master-range README, which has no §4 | "the register of the master range (its README)" | — |

### `000-050` Numbering and Structure Orientation (from `000-000-500`)

| ID | Finding | Correction | Plane |
|---|---|---|---|
| F-050-1 | Titled "Four-Tier Hierarchy" and listed five tiers | Five levels, named once | — |
| F-050-2 | Items were flat files `<node>-<item>-<Title>.md`, against the rule of one README per node | Each coded folder holds one `README.md` | 2 |
| F-050-3 | The three-digit section was justified "to allow future expansion of item codes beyond 99" | The ×10 rule stated as the form of ATA `CC-SD`; group and subdivision defined; units digit 0 | 2 |
| F-050-4 | The node was said to mirror the ATA chapter-section and the item the ATA subject | Form, not meaning; the FAA JASC table cited for the fourth digit | 1 |

§1 to §5 were rewritten; this is the one subdivision whose body changed in substance, because it *is* the grammar. The glossary and references were kept, with the corrected rows.

### `000-060` Standards Alignment (from `000-000-600`)

| ID | Finding | Correction | Plane |
|---|---|---|---|
| F-060-1 | "S-ATLAS mirrors ATA 100 chapter numbering across its first nine bands (`000–099` through `800–899`)". The other bands of Q+ATLANTIDE are not ATA chapters | Only the band `000–099` takes the form of ATA chapter numbers | 2 |
| F-060-2 | "This preserves full bijective mapping"; glossary "Bijective mapping" | Form, not meaning; JASC `3241` against source `032-410` as the example; glossary "Numbering form" | 1 |
| F-060-3 | "ATA chapters 00–03 are reserved by ATA 100 for operator use": secondary lists disagree and give 01–04 either as reserved or as Maintenance Policy, Operations, Support and Airworthiness Limitations | Declared **not verified**; the groups of chapters `000`–`004` stay S-ATLAS-defined; table header "ATA chapter number (form)" | 1 |
| F-060-4 | "iSpec 2200 (ATA) extends ATA 100 with … publication specifications for S1000D-compatible content" | iSpec 2200: Airlines for America information standards for aviation maintenance, incorporating Spec 100 and Spec 2100; its relation to S1000D not stated without a source | 1 |
| F-060-5 | DMC examples carried two programme codes | `DMC-<PROG>-<code>` | 2 |
| F-060-6 | "S-ATLAS is aligned to S1000D Issue 4.2 as the baseline" while Issue 6 is released | Text kept; a dated note says Issue 6 is the latest and the choice is open | 1 |

### `000-070` Document Control (from `000-000-700`)

| ID | Finding | Correction | Plane |
|---|---|---|---|
| F-070-1 | The PUB layer named two programmes as examples | "Each programme" | 2 |
| — | The lifecycle gates cited (LC-D, LC-G, LC-J, LC-M) match the lifecycle model of Q+ATLANTIDE | Verified; unchanged | 2 |

### `000-080` Traceability and Evidence Index (from `000-000-800`)

| ID | Finding | Correction | Plane |
|---|---|---|---|
| F-080-1 | Parent requirements cited "MDC Art. 2 — Mission and foundational values" and "MDC Art. 4 — Document control". Article II of the Constitution is Mandatory Inheritance and Article IV is Crossing Powers; the values are in Preamble §2 | "MDC Preamble §2"; document control marked as having no article assigned | 2 |
| F-080-2 | Applicable standards cited "ATA 00-00-0N" and "iSpec 2200 §0", unsupported | Removed; numbering form of ATA for `000-050` | 1 |
| F-080-3 | The `<PROG>` note gave two programme codes as examples | Generic | 2 |
| F-080-4 | "Node prefix `00X` aligns to S1000D SNS system `0X`" | Notation corrected; marked **not verified against the S1000D text** | 1 |

## 4. Open (O): not settled by a correction

| ID | Subject | Why it stays open |
|---|---|---|
| O-01 | "Certification-ready" (overview §3, `000-020`) | A property claimed, not shown. The Constitution states *Certification Readiness* as a value; whether S-ATLAS calls itself certification-ready is the authority's wording |
| O-02 | The `[G]` tag of delta groups | Its letter may come from the retired name; kept until the authority decides |
| O-03 | The list of DMC components in `000-060` §4.1, which includes an "Applicability code" | Not verified against the S1000D text. To my knowledge applicability is data-module metadata, not a DMC component |
| O-04 | The S1000D issue S-ATLAS aligns to | 4.2 in the source; Issue 6 released (F-060-6) |
| O-05 | Every file of the source was `baseline`, yet no integrity anchor was ever stamped (`SHA-256: TBS`). By its own §5 (`000-070`), a baseline file is stamped | Set to `draft` here (C-10). Whether the merge of a pull request, with its commit hash, serves as the anchor is the authority's decision |
| O-06 | `000-070` gives Q-DATAGOV sole power to modify the SSOT. In practice a change enters by a pull request ratified at merge by the authority | The two can coexist; the text does not say so |
| O-07 | The same glossary terms are defined in every subdivision, with small differences | A single glossary (for example in `000-010`) with links is possible; not done, so as to change no definition silently |
| O-08 | The ATA-chapter column in `000-060` §2.1 lists S-ATLAS titles beside ATA chapter numbers | The titles of ATA chapters 01–04 are the open question of F-060-3 |
| O-09 | The description of this repository on GitHub reads "Sustainable *Aircraft* Top-Level Architecture Schema" | The canonical name is "Sustainable *Aviation*"; changing it is a setting of the repository, left to the authority |

## 5. Verification

- `tools/satlas_lint.py` passes on the repository: grammar, one README per coded folder, identity, links, no retired word.
- The rebuild script refuses to write if the source changed after `4da4efdd`. It also refuses if a programme identifier, a retired code or a retired term is left in a body.
- The facts of plane 1 were read on 2026-12-07:
  - the FAA JASC code table;
  - S-Series for the S1000D issue;
  - Wikipedia for iSpec 2200 and for the ATA chapter lists.
- The facts of plane 2 were checked in Q-plus-A: the Preamble and Articles of the Model Digital Constitution, and the lifecycle model.

## 6. Revisions

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-07 | First issue. Amended in review on 2026-12-07: front matter reduced to the fields of a template (C-11); identity history moved here (§2.1). A second reading of the band README, `000-050` and `000-060` is arbitrated in `SATLAS-AUD-ARB-002`, which closes O-03 and opens O-10 to O-16 |
