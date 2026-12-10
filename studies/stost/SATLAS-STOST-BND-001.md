# SToST application to S-ATLAS

| Document ID | Version | Date | Status | Language |
|---|---|---|---|---|
| `SATLAS-STOST-BND-001` | 0.9.1 | 2026-12-10 | D-S1–D-S8 ratified on 2026-12-09, with version 0.5.0 as working positions (R3). Versions 0.6.0 to 0.8.0, chapters 000, 001 and 032 in the band register; version 0.9.0, the names of the stages; version 0.9.1, the README block of `032-110`; for review | English |

The method is [STOST-SPEC-001](STOST-SPEC-001.md). Start with the [decision views](stost_views.md) to use the pilot or the [register](stost_pilot.yaml) to review its evidence. The views carry this binding's ID and a representation label.

## 1. Binding and scope

The civil aviation pilot covers three functional homes. It uses S-ATLAS revision `5246b891` and Q+ATLANTIDE lifecycle revision `4da4efdd`, LC-A through LC-N. The YAML embeds the subset of nodes needed to resolve references and research findings. Roles and editorial profiles in that subset support the pilot. They do not assign duties to any named programme. [S-ATLAS index](https://github.com/AmedeoPelliccia/S-ATLAS/blob/5246b891c6e7367fe83a1c7177d5f29faecd2edf/INDEX.md) · [Lifecycle model](https://github.com/AmedeoPelliccia/Q-plus-A/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/02_LIFECYCLE_MODEL/README.md)

| Home | Decision that exercises the binding | Reference |
|---|---|---|
| `012-110` Energy Carrier Servicing | Separate verification of the LH₂ coupling from the local ramp safety zone, even at the same stage. The programme-level dossier identifies both interface owners. | LC-I, S02 and S03 |
| `000-470` Environmental Objectives and Well to Wake | Separate the objective author's functional unit and comparison boundary from the analyst's assessment of a CORSIA method for eligible fuel pathways. Trace a non-CO₂ comparison to operating evidence. | LC-A, E01 and E07. LC-D, E05 → LC-L, E06 |
| `028-110` Primary Storage Unit | Two sources can concern one carrier-quality decision. Each covers only its declared substance and use. The installation integrator assesses the unit and consumer. | LC-J, P02 and P03 |

Coded S-ATLAS addresses at this revision end at subdivision. Nine-digit subjects belong to the programme layer. The neutral validator can accept another binding with deeper addresses. In this binding the starting authority for a node is the pinned index and numbering rule. [Numbering and Structure Orientation](https://github.com/AmedeoPelliccia/S-ATLAS/blob/5246b891c6e7367fe83a1c7177d5f29faecd2edf/000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md)

When a missing item blocks an actual programme decision, its KNOT and linked KNU belong downstream, grouped by **S-ATLAS chapter**. An ATA mapping is a cross-reference. The external source-level finding and its closure remain in SToST. A programme decision records its own evidence, credit and authority.

## 2. Disposition of the arbitration

These dispositions apply to this candidate. The historical proposal and arbitration remain individually identifiable. In particular PRP-003 v0.2.0 §6.5 still describes automatic inheritance. The rule implemented here is the explicit opt-in accepted in ARB-003 §5.

| Request | Implementation or disposition |
|---|---|
| C1 | Controlled IDs for method and binding. The views identify their document, representation, version and raw registry SHA-256. |
| C2 | E01 retains `lca-boundary` for the objective author. E07 uses `corsia-method-boundary` for the life-cycle analyst. The reader belongs to the question. E02/E03 and P02/P03 remain valid examples of several references for one decision. |
| C3 | Programme KNOT/KNU filing follows the S-ATLAS chapter, as specified above. |
| C4 | G4a retains battery ageing for `074` and `024-360`. G4b retains HV-cable maintenance intervals for `024-700`, `020-800`, and `079`. Both trace to FAA AMRP FY2026–2027, FY2026 portion, *Propulsion and Fuel Systems*, printed pp. 16–17 / PDF pp. 31–32. Both remain open research questions with separate closure tests. [FAA research plan](https://www.transportation.gov/sites/dot.gov/files/2026-09/AMRP%20FY2026-2027%20FAA.pdf#page=32) |
| C5 | P05 keeps the edition reviewed, DO-160G. SC-135's approved 24 September 2026 terms of reference give March 2027 for expected publication of DO-160H. The status event records a revised schedule. Final publication still requires evidence. [RTCA SC-135, p. 2](https://www.rtca.org/wp-content/uploads/2026/09/SC-135-TOR-Approved-2026-09-24.pdf#page=2) |
| C6 | S04 retains IGOM edition 14 for 2026. A dated IATA event points to a separate entry for edition 15 for 2027, prompting review of S04. The operator or handler identifies the controlled instruction for the period. [IATA publication](https://www.iata.org/en/publications/manuals/iata-ground-operations-manual/) · [Dated release](https://www.iata.org/en/pressroom/2026-releases/09-07-iata-releases-2027-cargo-ground-operations-manuals/) |
| C7 | Nine-digit subjects can be represented in a different binding. The pinned S-ATLAS grammar explicitly delegates them downstream. |
| C8 | E03 records a dated review since recital 51 gives 2027 and FY2026, while Article 2 gives 2028 and FY2027. Article 2 conditions entry into force on OJ publication. The formal legal status for a particular reporting period remains open in G10. [Adopted text, rec. 51 and art. 2](https://ec.europa.eu/finance/docs/level-2-measures/taxonomy-regulation-delegated-act-2026-8398_en.pdf#page=19) |
| C9 | Function is assigned to the authoritative home, chemistry to source scope, approval credit to the decision. Distinguish installed-equipment supply at `024-360` from propulsion at `074`. |
| C10 | English is the editorial choice for this candidate's method, binding, YAML and views. Language adoption and final placement remain with the authority. |
| C11 | Questions carry a reader-role ID. References carry one or more owner-role IDs. The validator checks membership. Editorial review of `binding.roles` distinguishes organisational roles from named organisations. |
| S02 | The EUROCAE work programme is a source for document status. S02 points to G2, type `standard-in-development`. The open requirement is an agreed test protocol and a traceable issued basis. A past target date does not establish publication. |

## 3. Additional source checks

| Item | Evidence and limit |
|---|---|
| G1 | The public Clean Aviation project sheet explicitly lists cryogenic storage, leak detection, ventilation and operations. It records the scope of the project's gap analysis. [Clean Aviation, CONCERTO, p. 42](https://www.clean-aviation.eu/sites/default/files/2026-06/FINAL-2026-Clean-Aviation_Highlights_25-26.pdf#page=42) |
| G2 | EUROCAE describes the industry guidance as a joint publication with SAE. S01 and S03 use one bibliographic item with both identifiers. S02 tracks separate work in development. [EUROCAE announcement](https://www.eurocae.net/eurocae-and-sae-international-publish-first-global-guidelines-for-airport-hydrogen-fueling-stations/) · [Work programme](https://www.eurocae.net/working-group/wg-80-sg-1/) |
| G8 | ETSO-C179b §3.1.1 points to DO-311A dated 19 December 2017 for rechargeable lithium batteries powering aircraft equipment, including emergency systems. It excludes reliance on Appendix C for this ETSO. The CMT position on propulsion batteries is dated 30 May 2024. The ASTM F3239/F3239M-26a public scope addresses electric propulsion systems. Clause-level battery coverage and authority recognition for specific propulsion credit remain open. [EASA, CS-ETSO Amendment 16, p. 235](https://www.easa.europa.eu/sites/default/files/dfu/CS-ETSO%20%20Amendment%2016.pdf#page=235) · [CMT decision](https://www.easa.europa.eu/en/downloads/140391/en) · [ASTM catalogue](https://store.astm.org/f3239_f3239m-26a.html) |
| G9 | ISO 14687:2025 Table 2 refutes the broad absence of aircraft uses. It identifies liquid Type II grade C for on-board propulsion/electric power and distinguishes gaseous Type I grade C for ground support, with the specified PEM exception. P02 retains the separate check on the specific consumer, installation and compliance credit. [ISO catalogue](https://www.iso.org/standard/82660.html) · [Table 2, printed p. 4](https://cdn.standards.iteh.ai/sist-preview/82660/00a0f57031654e3d81cb3cf22366ed44/ISO-14687-2025.pdf#page=10) |
| G10 | Paragraphs 185–186 of T-77/24 explain severability from §§6.18 and 6.19 and annulment of §3.21 as a whole. The 10 August OJ notice reports the judgment. The 26 November Commission text reintroduces §3.21 and addresses the business-aviation exclusion. Existence of an appeal, the replacement instrument's OJ publication and its operative dates require a separate check. [Court judgment](https://juris.curia.europa.eu/juris/document/document.jsf?docid=312830&doclang=EN) · [OJ notice of judgment](https://eur-lex.europa.eu/eli/C/2026/4179/oj/eng) · [Commission adoption](https://finance.ec.europa.eu/news/commission-adopts-amended-criteria-simplify-eu-taxonomy-2026-11-26_en) |

## 4. Replay

Use Python 3 and PyYAML 6. Run from an extracted copy of this archive. File names are relative to that directory.

```sh
python3 stost_check.py stost_pilot.yaml
python3 test_stost.py
python3 stost_check.py stost_pilot.yaml --check-view stost_views.md
python3 stost_check.py stost_pilot.yaml --impact do160h-schedule
python3 stost_check.py stost_pilot.yaml --impact igom15-release
python3 stost_check.py stost_pilot.yaml --impact tax-text-dates
python3 stost_check.py stost_pilot.yaml --plan stost_views.md
```

`--view` writes to standard output. `--plan` previews a change. `--apply PATH` creates a generated view or atomically replaces an existing view marked for this binding. Both views and registry may be read offline. Following publisher links requires network access. The [test and reading record](STOST-TEST-A6-001.md) identifies the inputs actually tested.

The architecture authority ratified D-S1–D-S8 on 2026-12-09 (SATLAS-RVW-PRP-003 v0.4.0 §10). They cover decision identity, kinds of reference, class-level relevance, explicit inheritance, finding types, the three trial nodes, home and format, and civil aviation scope. Under D-S7, SToST stays in this repository for the first release, and node `000-090` is the reader's entry; an independent home is considered when a second taxonomy adopts the method.

## 5. Band register

Version 0.3.0 extends the binding for the band research of wave W1, recorded in [SATLAS-RES-BAND-001](../research/band/SATLAS-RES-BAND-001_common-sources_v0.5.0_2026-12-09.md). The [band register](../research/band/stost_band.yaml) and its [views](../research/band/stost_band_views.md) embed version 0.9.1. Version 0.6.0 adds chapter 000, recorded in [SATLAS-RES-000-001](../research/000/SATLAS-RES-000-001_chapter-000-decisions-and-sources_v0.2.0_2026-12-09.md); version 0.7.0 adds chapter 001, recorded in [SATLAS-RES-001-001](../research/001/SATLAS-RES-001-001_chapter-001-decisions-and-sources_v0.3.0_2026-12-09.md); version 0.8.0 adds chapter 032, recorded in [SATLAS-RES-032-001](../research/032/SATLAS-RES-032-001_chapter-032-decisions-and-sources_v0.3.0_2026-12-09.md). The pilot register stays on 0.2.0, valid and unchanged, with the digests that STOST-TEST-A6-001 certifies.

| Change | Content |
|---|---|
| Profiles | The eight profiles of PRP-002 v0.3.0 (D1): system, structure, function, interface, activity, information, governance and architecture class. `navigation` stays as the profile of index nodes until C12 is decided, because the validator requires one profile per node. It is a value of the register, not a README field: index, pointer and closure READMEs carry no profile, as PRP-002 provides |
| Stage names | Version 0.9.0 names each LC-letter stage in the optional binding field `stage_names`, one name per stage and in the order of `stages`, as AGENTS.md section 3 names them from the lifecycle model at `4da4efd`. README blocks show the name in their second column, *Life Cycle Stage definition*; DEFINITIONS.md section 6 gives the moment and the deliverable scope of each stage |
| Roles | Thirteen class-level roles for process and frame decisions: systems engineering, requirements, development assurance, safety assessment, configuration, product data, modelling and simulation credibility, certification, production quality, safety management, continuing airworthiness, maintenance programme and technical publications. The thirty roles of 0.2.0 keep their IDs and labels. Version 0.6.0 adds four readers for chapter 000: terminology lead, aircraft performance lead, cabin design lead and economics analyst. Version 0.7.0 adds two for chapter 001: support engineering lead and reliability programme lead. Version 0.8.0 adds two for chapter 032: loads analyst and structural designer |
| Nodes | The band register embeds the root, ranges `000-009`, `020-029` and `030-039`, the 26 nodes of chapter `000`, the 7 nodes of chapter `001`, the 35 nodes of chapter `032`, and the lineage of `028-110`. Version 0.6.0 pins S-ATLAS at `ed436a3`, where they all resolve: `000-090` does not exist at `5246b89`, which the pilot register keeps. Version 0.8.0 pins it at `ec49915`, the move that gives `032-530` its title, where every node resolves |
| Trial nodes | The root `S-ATLAS`, whose README carries the common sources (§6); the 26 nodes of chapter `000`, `000-060` among them, with the roles and profiles of SATLAS-RES-000-001 §2, which the authority accepted for the trial; the 7 nodes of chapter `001`, with those of SATLAS-RES-001-001 §2; the 35 nodes of chapter `032`, `032-110` and `032-310` among them, with those of SATLAS-RES-032-001 §2, `032-300` changing from `navigation` to `system`; and `028-110`, where W2 starts. Below the root, profiles are working assumptions for the view |
| References | Band references sit at the root, inherit explicitly and carry a profile filter, so index and governance nodes below the root receive none. At the root they are direct whatever their filter, because the filter governs inheritance only; the root README shows them (§6). Chapter 000 adds references B29 to B71 at its own nodes, and the first overrides of the band register: the review of the ten candidates of the template branch at `000-400`, and their confirmation at `000-470` and `000-480`. Chapter 001 adds references B72 to B91, without overrides. Chapter 032 adds references B92 to B213 and three overrides, which confirm band references at its nodes: B11 at `032-110` and `032-210`, B27 at `032-490` |

```sh
python3 studies/stost/stost_check.py studies/research/band/stost_band.yaml
python3 studies/stost/stost_check.py studies/research/band/stost_band.yaml --check-view studies/research/band/stost_band_views.md
python3 studies/stost/stost_check.py studies/research/band/stost_band.yaml --impact air4757
python3 studies/stost/stost_check.py studies/research/band/stost_band.yaml --impact annex19-amdt2
```

## 6. README projection

A README carries the references of its node in a generated block between two markers. Both paths are written from the repository root, with `/` as separator and without `./` or `..` segments; the checker refuses any other spelling:

```text
<!-- SToST:begin node=<code> register=<register path> views=<views path> -->
<!-- SToST:end -->
```

`stost_check.py <register> --project-apply .` writes the lines between the markers, `--project-plan .` previews them and `--check-project .` compares them. Lint T9 refuses a block that differs from its generated form. Nobody edits a block by hand; the register is edited instead.

| Rule | Content |
|---|---|
| One block | A README holds at most one block, for its own node: the binding path of the node must be that README |
| Required | The binding field `readme_blocks` lists the nodes whose README must carry a block. A listed README without it fails `--check-project` and lint T9, which checks every register of the repository |
| Trial node | The node is a trial node of the register, so the generated views carry the card of every reference that the block links to. Every node of `readme_blocks` is a trial node; a trial node need not be listed while its README is a stub |
| Rows | The block lists the references anchored at the node, with stage, reader, decision, evidence and home; when the binding names the stages, the name follows the stage, in the column *Life Cycle Stage definition*. Each reference links to its card in the views, and the last line links to the node's section of the views |
| Inherited | Inherited references are summarised by the node that anchors them, with a link to that node's README. The node's overrides follow with their reason: kept, narrowed or suppressed, marked `review open` while an event on the reference is not acknowledged at the node |
| Open | The open event reviews of every row, direct or inherited, and the open findings of the node's own references are listed |
| Outside the block | The text around the markers is written by hand. The generator keeps its bytes, line endings included, and the permission bits of the file; the block takes the line ending of its begin marker |
| Views | `--apply` replaces an existing view only when its header names the same register file. Register file names are unique in the repository (lint T9) |

The root README carries the common sources of the band in its section "Common sources by stage". Chapter READMEs do not repeat them. The band register lists `S-ATLAS`, `000-060` and `032-110` in `readme_blocks`; W2 adds each trial node when it drafts that node's README, so `028-110` and `032-310` stay unlisted while their READMEs are stubs. The README of `000-060` is written by hand: its block was added on 2026-12-09 at the request of the authority, for B28. The README of `032-110` was drafted from its stub under the README model on 2026-12-10, and its block joined with it.

**Review order.** The checker applies step 4 of the chapter research brief, SATLAS-RES-BRF-001 §4. An override acknowledges only the events that the record above it on the branch has acknowledged: the reference, or a nearer override. Its acknowledgement counts only while its check date is not older than the check date of that record. The register keeps one check date per record, so a later check above reopens the review below until the node checks again. This applies the rule of STOST-SPEC-001 that an outstanding review at the origin or in a branch review stays visible (A7).

## Revision

| Version | Change |
|---|---|
| 0.9.1 | Section 6: `032-110` joins `readme_blocks`, as its README is drafted from the stub under PRP-002 (W2). No rule changes: a register built on 0.9.0 remains valid |
| 0.9.0 | Section 5: the binding names the stages (`stage_names`), and README blocks show the name in their second column, at the request of the authority. A register without the field keeps the five columns, so the pilot register is unchanged. No other rule changes |
| 0.8.0 | Section 5: chapter 032 joins the band register (SATLAS-RES-032-001 v0.3.0): its 35 nodes as trial nodes, `032-300` with the profile `system`, two reader roles, seven sources, three scopes each of 14 CFR Part 25 and CS-25, references B92 to B213 and three confirmations of band references. The pin moves to `ec49915`. No rule changes |
| 0.7.0 | Section 5: chapter 001 joins the band register (SATLAS-RES-001-001 v0.3.0): its 7 nodes as trial nodes, two reader roles, nine sources, two scopes of Regulation (EU) No 1321/2014 and the A4A catalogue as locator of MSG-3, references B72 to B91. The pin stays at `ed436a3`. No rule changes |
| 0.6.0 | Section 5: chapter 000 joins the band register (SATLAS-RES-000-001 v0.2.0): its 26 nodes as trial nodes, four reader roles, the pin of S-ATLAS at `ed436a3`, references B29 to B71 and the first overrides. No rule changes |
| 0.5.2 | Sections 5 and 6: `000-060` and its lineage join the band register; `000-060` is a trial node with a README block, for reference B28 to S1000D Issue 7. No rule changes |
| 0.5.1 | Status after ratification: D-S1–D-S8 on 2026-12-09 (§4) and version 0.5.0 as working positions through R3 of SATLAS-RES-BRF-001. Section 5 cites PRP-002 v0.3.0. No rule changes: registers built on 0.5.0 remain valid |
| 0.5.0 | Section 6 after the re-audit of PR 5: the binding field `readme_blocks` makes a block required; marker paths are written from the repository root; inherited rows show their open reviews; the review order of overrides; the generator keeps the bytes and the mode of the README; the Views link opens the node's section; a view is replaced only by its own register. No rule of 0.4.0 changes otherwise |
| 0.4.0 | Section 6: README projection by generated blocks, checked by lint T9. The root becomes a trial node of the band register. Section 5 states that `navigation` is not a README field and that root references are direct at the root. No rule of 0.3.0 changes otherwise |
| 0.3.0 | Section 5: profiles of PRP-002, thirteen class-level roles and the node subset of the W1 band register. No rule of 0.2.0 changes, and the pilot register remains valid on 0.2.0 |
| 0.2.0 | Binding of the SToST v0.2 pilot to S-ATLAS and the Q+ATLANTIDE lifecycle |
