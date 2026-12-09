# SATLAS-RES-000-001 — Chapter 000: lifecycle decisions and reference sources, counter-proposal

| Field | Value |
|---|---|
| Document ID | `SATLAS-RES-000-001` |
| Version | 0.1.0 |
| Date | 2026-12-09 |
| Author | Claude, at the request of the architecture authority |
| Base | The editorial proposal *Chapter 000 · Proposed lifecycle decisions and reference sources* of 2026-12-09, written on S-ATLAS `5d8a818`. S-ATLAS `main` at `ed436a3`, after pull request 9. Brief [SATLAS-RES-BRF-001](../../../studies/research/SATLAS-RES-BRF-001_chapter-research-brief_v0.4.0_2026-12-09.md) 0.4.0 and README model PRP-002 0.3.0 |
| Status | Counter-proposal for review. Nothing is registered and no README changes: the READMEs of the chapter are built from this text once it is approved |

> **Planes.** The sources named here are plane 1, each with its verification status (§5). The decisions, stages, routes, roles and profiles are plane 2, proposals of this document. Nothing is plane 3.

## 1. What changes from the proposal

- **Routes.** A node without an external source gets a route: its decision, and the page that answers it. The kind of route uses the roles that D1 ratified: index, pointer, closure, and rule for a node that holds an S-ATLAS rule itself. Section 6 says how DEFINITIONS.md shows them. "To be examined" then marks only a node not yet examined.
- **000-060** follows pull request 9: B22 names Issue 7, and B28 records at LC-A the SNS of Chap 8.2.5. The comparison of a pair of codes becomes a second decision, at LC-C.
- **000-100** names the S1000D Issue 7 chapters on applicability, read in the copy supplied by the authority: Chap 4.14 and Chap 3.9.5.3.
- **Every new source is verified at source** where this session can read it (§5). Two corrections: the SI Brochure carries no version 4.01, and the Air OPS points are 180 to 182.
- **Fewer rows.** A row stays where the question, the evidence or the pointer changes (D5). Fourteen rows of the proposal are merged, moved to the node that owns them or left to programme evidence (§4).
- **Roles, profiles and readers.** Each node gets a role and a profile (§2) and each decision a reader (§7), so that the READMEs and the register can be built from this text.

## 2. Roles and profiles of the nodes

The profile decides which band references a node receives as candidates (D-S4): a governance node receives none, an information node receives ten. Profiles are working assumptions, as for the other trial nodes.

| Node | Role | Profile | Basis |
|---|---|---|---|
| [`000`](../../../000-009_General-Information-and-Service/000_General/README.md) | index | — | Children only, each the home of its own subject |
| [`000-000`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/README.md) | index | — | Children only |
| [`000-010`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-010_Scope-and-Definitions/README.md) | home | governance | Home of the band terms (D3) |
| [`000-020`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-020_Purpose-and-Mission/README.md) | home | governance | Doctrine of the schema |
| [`000-030`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-030_Programme-and-Product-Agnosticism/README.md) | home | governance | Neutrality rule |
| [`000-040`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-040_How-to-Use-This-Architecture-and-Data-Set/README.md) | home | governance | Rule of use |
| [`000-050`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) | home | governance | Numbering rule |
| [`000-060`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-060_Standards-Alignment-ATA-iSpec-2200/README.md) | home | governance | Alignment rule; B28 already recorded |
| [`000-070`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-070_Document-Control-and-Configuration/README.md) | home | governance | Document control of the schema |
| [`000-080`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-080_Traceability-and-Evidence-Index/README.md) | home | governance | Rule of the evidence index |
| [`000-090`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-090_SToST-and-Node-README-Templates/README.md) | pointer | — | D1 and D-S7 |
| [`000-100`](../../../000-009_General-Information-and-Service/000_General/000-100_Applicability-and-Effectivity-Boundary/README.md) | home | governance | Boundary rule; stub today |
| [`000-200`](../../../000-009_General-Information-and-Service/000_General/000-200_Identification-and-Designation/README.md) | home | governance | Identification conventions; stub today |
| [`000-300`](../../../000-009_General-Information-and-Service/000_General/000-300_Vocabulary-Units-and-Reference-Frames/README.md) | home | governance | Units and frames conventions; stub today |
| [`000-400`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/README.md) | template | information | A record that the programme fills |
| 000-410 to 000-490 | template | information | Sections of that record |
| [`000-900`](../../../000-009_General-Information-and-Service/000_General/000-900_Chapter-Closure-Evidence-Glossary-and-Register/README.md) | closure | — | Closure group of the chapter |
| [`000-980`](../../../000-009_General-Information-and-Service/000_General/000-900_Chapter-Closure-Evidence-Glossary-and-Register/000-980_Delta/README.md) | home | governance | Delta of the chapter; stub today |

## 3. Decisions and sources, as DEFINITIONS.md would show them

The two columns of each table are those of DEFINITIONS.md. In the decisions, an ID names an existing reference, *new* a reference to register and *route* a route. In the sources, *new* is followed by the verification status of §5; *new reference to the source of* reuses a catalogued edition through a reference of this node.

### Orientation and governance

| Node | Key stages and decisions | Reference sources · SToST |
|---|---|---|
| [000 · General](../../../000-009_General-Information-and-Service/000_General/README.md) | **LC-A** — Which group answers the reader: the rules of the schema, the boundary with the programme, or the aircraft-level requirements? (route) | Route · index · opens [`000-000`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/README.md), [`000-100`](../../../000-009_General-Information-and-Service/000_General/000-100_Applicability-and-Effectivity-Boundary/README.md), [`000-200`](../../../000-009_General-Information-and-Service/000_General/000-200_Identification-and-Designation/README.md), [`000-300`](../../../000-009_General-Information-and-Service/000_General/000-300_Vocabulary-Units-and-Reference-Frames/README.md) and [`000-400`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/README.md) |
| [000-000 · General Introduction](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/README.md) | **LC-A** — Which subdivision holds the rule the reader needs: scope, purpose, neutrality, use, numbering, alignment, document control, evidence or templates? (route) | Route · index · opens its nine subdivisions, [`000-010`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-010_Scope-and-Definitions/README.md) to [`000-090`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-090_SToST-and-Node-README-Templates/README.md) |
| [000-010 · Scope and Definitions](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-010_Scope-and-Definitions/README.md) | **LC-A** — Which concept does a band term designate, and where is it defined once? (new) | **Method standard** · ISO · ISO 704:2022 · new · V(c)<br>Route · rule · band terms are defined here once (D3) |
| [000-020 · Purpose and Mission](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-020_Purpose-and-Mission/README.md) | **LC-A** — Which reader need does S-ATLAS serve, and what must the programme bring? (route) | Route · rule · S-ATLAS doctrine held at this node, plane 2; no external source |
| [000-030 · Programme and Product Agnosticism](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-030_Programme-and-Product-Agnosticism/README.md) | **LC-A** — Does a proposed class describe a need shared across programmes? (route)<br>**LC-B** — Which choices and values belong to the programme instance? (route) | Route · rule · the neutrality rule is held here; the downstream boundary is [`000-100`](../../../000-009_General-Information-and-Service/000_General/000-100_Applicability-and-Effectivity-Boundary/README.md) |
| [000-040 · How to Use This Architecture and Data Set](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-040_How-to-Use-This-Architecture-and-Data-Set/README.md) | **LC-A** — Where does a reader start a classification, and which page holds each rule? (route) | Route · rule · opens [INDEX.md](../../../INDEX.md) and [`000-090`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-090_SToST-and-Node-README-Templates/README.md); the programme's controlled information stays downstream |
| [000-050 · Numbering and Structure Orientation](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md) | **LC-A** — Which existing address owns the subject? (route)<br>**LC-C** — Does a proposed code fit the grammar and keep every reference valid? (route) | Route · rule · the numbering rule is held here and checked by lint T1; comparisons with external numbering are at [`000-060`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-060_Standards-Alignment-ATA-iSpec-2200/README.md) |
| [000-060 · Standards Alignment ATA iSpec 2200](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-060_Standards-Alignment-ATA-iSpec-2200/README.md) | **LC-A** — Which standard numbering system do the data modules of the programme use, and how are the S-ATLAS codes mapped to it? (B28)<br>**LC-C** — For a pair of codes, do the S-ATLAS meaning and the external meaning coincide, overlap or differ? (new) | **Information specification** · ASD, AIA and the ATA e-Business Program · S1000D · [B28](../band/stost_band_views.md#b28)<br>**Information specification** · ASD, AIA and the ATA e-Business Program · S1000D Issue 7, Chap 8.2.5 · new reference to the source of B28<br>**Information standard** · Airlines for America (A4A) · ATA iSpec 2200, Revision 2025.1 · new reference to the source of [B23](../band/stost_band_views.md#b23) |
| [000-070 · Document Control and Configuration](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-070_Document-Control-and-Configuration/README.md) | **LC-C** — Which item, revision and change request make up the controlled configuration? (new)<br>**LC-E** — Which baseline is authorised for release, and where is its approval recorded? (new) | **Process guideline** · ISO · ISO 10007:2017 · new references to the source of [B08](../band/stost_band_views.md#b08), one per decision |
| [000-080 · Traceability and Evidence Index](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-080_Traceability-and-Evidence-Index/README.md) | **LC-A** — Which requirement and owner does each evidence entry trace? (new)<br>**LC-E** — Can a reviewer retrieve the exact evidence revision used at release? (new) | **Process standard** · ISO, IEC and IEEE · ISO/IEC/IEEE 29148:2018 · new reference to the source of [B02](../band/stost_band_views.md#b02)<br>**Process guideline** · ISO · ISO 10007:2017 · new reference to the source of [B08](../band/stost_band_views.md#b08) |
| [000-090 · SToST and Node README Templates](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-090_SToST-and-Node-README-Templates/README.md) | **LC-A** — Which role and profile answer the node's question, and which template applies? (route) | Route · pointer · opens the [SToST method](../../../studies/stost/STOST-SPEC-001.md), the [S-ATLAS binding](../../../studies/stost/SATLAS-STOST-BND-001.md) and the [templates](../../../studies/stost/templates/) |

### Programme boundaries, identity and conventions

| Node | Key stages and decisions | Reference sources · SToST |
|---|---|---|
| [000-100 · Applicability and Effectivity Boundary](../../../000-009_General-Information-and-Service/000_General/000-100_Applicability-and-Effectivity-Boundary/README.md) | **LC-B** — Which applicability conditions must the programme declare for its variants? (new)<br>**LC-M** — Which record tells the maintainer that an instruction applies to the serviced item? (new) | **Information specification** · ASD, AIA and the ATA e-Business Program · S1000D Issue 7, Chap 4.14 and Chap 3.9.5.3, applicability and its cross-reference data modules · new references to the source of B28 · V(c)<br>Route · rule · the declaration grammar is at [`059-200`](../../../050-059_Primary-Structures-and-Programme-Interfaces/059_Programme-Structural-Interfaces/059-200_Effectivity-and-Declaration-Grammar/README.md); actual effectivity belongs to the programme |
| [000-200 · Identification and Designation](../../../000-009_General-Information-and-Service/000_General/000-200_Identification-and-Designation/README.md) | **LC-C** — How are a type, an item design and a serialised item told apart? (new)<br>**LC-K** — Which identification data must a product carry at release? (new)<br>**LC-L** — Which marks identify the registered aircraft in service? (new) | **Regulation** · Federal Aviation Administration · 14 CFR Part 45, Subpart B · new · V(c) · one jurisdiction; the EU rule is not yet screened<br>**Standards and Recommended Practices** · International Civil Aviation Organization · ICAO Annex 7, sixth edition, Amendment 7 · new · V |
| [000-300 · Vocabulary Units and Reference Frames](../../../000-009_General-Information-and-Service/000_General/000-300_Vocabulary-Units-and-Reference-Frames/README.md) | **LC-B** — Which quantity, unit and reference frame define a parameter? (new)<br>**LC-D** — Can a verifier reproduce a result from the declared axes, origin, signs and conversions? (new) | **Measurement reference** · BIPM · The International System of Units (SI Brochure), 9th edition, updated in 2026 · new · V<br>**Concepts and symbols standard** · ISO · ISO 1151-1:1988 · new · V(c) · axes relative to the air; the structural datum of the programme is recorded separately |

### Top-level aircraft requirements

| Node | Key stages and decisions | Reference sources · SToST |
|---|---|---|
| [000-400 · Top Level Aircraft Requirements Template](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/README.md) | **LC-A** — Does each aircraft-level requirement carry its rationale, source, measurable objective and verification method? (new)<br>**LC-E** — Which version of the requirement set is approved? (new) | **Process standard** · ISO, IEC and IEEE · ISO/IEC/IEEE 29148:2018 · new reference to the source of [B02](../band/stost_band_views.md#b02)<br>**Process guideline** · ISO · ISO 10007:2017 · new reference to the source of [B08](../band/stost_band_views.md#b08) |
| [000-410 · Safety Objectives](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-410_Safety-Objectives/README.md) | **LC-B** — Which hazards and failure conditions set the aircraft-level safety objectives and their derived requirements? (new)<br>**LC-J** — Which evidence closes each safety objective under the certification basis? (new) | **Process recommended practice** · SAE International and EUROCAE · SAE ARP4761A / EUROCAE ED-135 · new references to the source of [B06](../band/stost_band_views.md#b06) and [B07](../band/stost_band_views.md#b07)<br>**Regulation** · Federal Aviation Administration · 14 CFR §25.1309, edition of 2025-01-01 · new · V · one jurisdiction and category; the basis decided at [`000-480`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-480_Certification-Basis-and-Special-Conditions/README.md) governs |
| [000-420 · Mission Payload and Cabin](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-420_Mission-Payload-and-Cabin/README.md) | **LC-A** — Which mission, payload and occupancy must the cabin support? (new)<br>**LC-B** — Which assistance to passengers with reduced mobility must the cabin layout allow? (new) | **Process standard** · ISO, IEC and IEEE · ISO/IEC/IEEE 29148:2018 · new reference to the source of [B02](../band/stost_band_views.md#b02)<br>**Regulation** · European Parliament and Council · Regulation (EC) No 1107/2006, Article 10 and Annex II · new · P · obligations of air carriers within its scope, not a design rule |
| [000-430 · Range Reserves and Alternate](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-430_Range-Reserves-and-Alternate/README.md) | **LC-A** — For which payload, destination, alternate and reserve scenario is the range stated? (new)<br>**LC-L** — Which energy scheme of the operator checks the planning case? (new) | **Regulation** · European Commission · Regulation (EU) No 965/2012, CAT.OP.MPA.180 to 182, the fuel/energy scheme · new references to the source of [B18](../band/stost_band_views.md#b18) · P |
| [000-440 · Cruise Point and Block Time](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-440_Cruise-Point-and-Block-Time/README.md) | **LC-A** — Which cruise condition and which time end points define the reference sector? (new)<br>**LC-L** — Which observed times compare with the stated block time? (new) | **Data specification** · EUROCONTROL · EUROCONTROL-SPEC-175, Airport Operator Data Flow, Edition 1.0, data items AOBT and AIBT · new · V |
| [000-450 · Field Performance and Airport Compatibility](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-450_Field-Performance-and-Airport-Compatibility/README.md) | **LC-A** — Which aerodrome reference code and runway characteristics bound the aircraft? (new)<br>**LC-D** — Which take-off and landing distances result at the stated mass, temperature and altitude? (new) | **Certification specification** · European Union Aviation Safety Agency · CS-ADR-DSN Issue 7, CS ADR-DSN.A.005 and Table A-1 · new · P<br>**Regulation** · Federal Aviation Administration · 14 CFR Part 25, Subpart B, §§25.105, 25.113 and 25.125, edition of 2025-01-01 · new · V · one jurisdiction; CS-25 is not yet screened |
| [000-460 · Energy Carrier and Ground Infrastructure](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-460_Energy-Carrier-and-Ground-Infrastructure/README.md) | **LC-A** — Which energy carriers and airport services must the programme evaluate? (route) | Route · pointer · the interface decisions are at [`012-110`](../../../010-019_Ground-Handling-and-Servicing/012_Servicing/012-100_Replenishing/012-110_Energy-Carrier-Servicing/README.md): [S01](../../stost/stost_views.md#s01), [S02](../../stost/stost_views.md#s02), [S03](../../stost/stost_views.md#s03) and [S04](../../stost/stost_views.md#s04) |
| [000-470 · Environmental Objectives and Well to Wake](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-470_Environmental-Objectives-and-Well-to-Wake/README.md) | Unchanged: the six decisions generated today from the pilot register (E02 to E08) | Unchanged: the seven references generated today from the pilot register |
| [000-480 · Certification Basis and Special Conditions](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-480_Certification-Basis-and-Special-Conditions/README.md) | **LC-B** — Which novel features may need special conditions? (new)<br>**LC-J** — Which type-certification basis has the authority established? (new) | **Regulation** · European Commission · Regulation (EU) No 748/2012, Part 21, points 21.B.75 and 21.B.80 · new references to the source of [B13](../band/stost_band_views.md#b13) · P<br>**Regulation** · Federal Aviation Administration · 14 CFR Part 21, §§21.16 and 21.17 · new references to the source of [B14](../band/stost_band_views.md#b14) · P |
| [000-490 · Economics Operations and Maintenance](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-490_Economics-Operations-and-Maintenance/README.md) | **LC-A** — Which cost and dispatch indicators are compared, and per which denominator? (new)<br>**LC-M** — Which scheduled tasks and intervals explain maintenance cost and dispatch? (new) | **Economic reference data** · EUROCONTROL · Standard Inputs for Economic Analyses, Edition 10.0, section 12 · new · V<br>**Process document** · Airlines for America (A4A) · A4A MSG-3 · new reference to the source of [B21](../band/stost_band_views.md#b21) |

### Chapter closure and Delta

| Node | Key stages and decisions | Reference sources · SToST |
|---|---|---|
| [000-900 · Chapter Closure Evidence Glossary and Register](../../../000-009_General-Information-and-Service/000_General/000-900_Chapter-Closure-Evidence-Glossary-and-Register/README.md) | **LC-E** — Before the chapter is released, do its evidence index, glossary and register agree with the coded tree? (route) | Route · closure · the structure rule is at [`000-050`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md), the evidence links at [`000-080`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-080_Traceability-and-Evidence-Index/README.md) and the band terms at [`000-010`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-010_Scope-and-Definitions/README.md) |
| [000-980 · Delta](../../../000-009_General-Information-and-Service/000_General/000-900_Chapter-Closure-Evidence-Glossary-and-Register/000-980_Delta/README.md) | **LC-A** — Which topic needs a Delta entry, and which node owns its detailed treatment? (route)<br>**LC-C** — Which product information could a digital product passport require, and does an ecodesign act reach aircraft items? (new)<br>**LC-N** — Which end-of-life records must remain retrievable? (new) | Route · rule · the Delta is governed by [`000-050`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md)<br>**Regulation** · European Parliament and Council · Regulation (EU) 2024/1781 · new reference to the source of [B26](../band/stost_band_views.md#b26) · finding G12 open<br>**Industry best practice and accreditation basis** · AFRA · AFRA BMP, revision 5.2 · new reference to the source of [B27](../band/stost_band_views.md#b27) · finding G13 open |

## 4. Verdicts on the proposal

| Node | Proposal | Counter-proposal | Reason |
|---|---|---|---|
| 000, 000-000 | Navigation only | Route, kind index | Same content; the kind comes from the roles of D1 |
| 000-010 | New ISO 704:2022 | Kept, with a rule route | Edition verified; D3 makes 000-010 the home of the band terms |
| 000-020, 000-030, 000-050 | Internal | Route, kind rule | Same content |
| 000-040 | Navigation only; LC-A and LC-M | Route, kind rule; LC-A only | The maintainer's route to controlled information is downstream, in the programme |
| 000-060 | B23 and S1000D Issue 7 as candidates; B22 at Issue 6 | B28 at LC-A; new LC-C reference to B23 and to Chap 8.2.5 | Brought to main after pull request 9: B22 is on Issue 7 and B28 exists |
| 000-070 | B08 | Kept, one reference per decision | Profile governance receives no band candidate, so each use is a new local reference |
| 000-080 | B02 for LC-A, LC-D, LC-E | B02 for LC-A; B08 for LC-E; LC-D merged into LC-E | Retrieving the exact revision is configuration status accounting (ISO 10007), not requirements traceability |
| 000-090 | Navigation only; LC-A and LC-D | Route, kind pointer; LC-A only | D1: role pointer |
| 000-100 | S1000D Issue 7, module to check | S1000D Issue 7, Chap 4.14 and Chap 3.9.5.3 | Chapters read in the supplied copy |
| 000-200 | 14 CFR Part 45 B; Annex 7 | Kept | Editions verified; the EU rule is still to screen |
| 000-300 | SI Brochure 9th edition v4.01; ISO 1151-1:1988 | Kept, version corrected | See §5 |
| 000-400 | B02 for LC-A, LC-D, LC-E | B02 for LC-A; B08 for LC-E; LC-D merged into LC-A | The verification method is an attribute of the requirement; approval of a version is configuration |
| 000-410 | B06, B07; 14 CFR §25.1309; LC-A, LC-B, LC-J | Kept; LC-A merged into LC-B | One question per change of evidence (D5) |
| 000-420 | B02; Regulation (EC) 1107/2006; LC-A, LC-B, LC-D | Kept; LC-D left to programme evidence | No external source answers the loaded-layout check |
| 000-430 | B18, CAT.OP.MPA.181–182; LC-A, LC-D, LC-L | Kept, locator 180–182; LC-D left to programme analysis | The design range and the operator's check are the two readers |
| 000-440 | EUROCONTROL APDF; LC-A, LC-D, LC-L | Kept; LC-D left to programme analysis | Edition verified |
| 000-450 | CS ADR-DSN.A.005; 14 CFR Part 25 B; LC-A, LC-D, LC-J | Kept; LC-J routed to 000-480 | The demonstration follows the certification basis |
| 000-460 | Elsewhere: S01, S02, S04 | Route, kind pointer, to 012-110 with S01 to S04 | S03, the ramp safety zone, belongs to the same interface |
| 000-470 | Existing entries | Unchanged | Generated from the pilot register, which stays frozen |
| 000-480 | B13 with 21.B.75 and 21.B.80; B14 | Kept; LC-A merged into LC-B; locators added for B14 | Same authority question at two stages |
| 000-490 | EUROCONTROL Standard Inputs; B21; LC-A, LC-L, LC-M | Kept; LC-L left to operator data | Edition and section verified |
| 000-900 | Internal | Route, kind closure | D1: role closure |
| 000-980 | B26 with G12; B27 | Kept, with a rule route for the Delta itself | Same content |

## 5. Sources screened

Codes as in the band record: **V** verified here, on the page named; **V(c)** verified on a stored copy or on a copy supplied by the authority; **P** partly verified, through an excerpt. Read on 2026-12-09.

| Source | Edition and locator | Where read | Status | Note |
|---|---|---|---|---|
| ISO 704:2022, *Terminology work — Principles and methods* | Edition 4, 2022-07, published | ISO catalogue, stored copy of unknown date | V(c) | As proposed |
| 14 CFR Part 45, Subpart B, *Marking of products and articles* | §§45.10 to 45.16; eCFR current to 2026-10-01 | eCFR, stored copy of 2026-10-03 | V(c) | The subpart is titled marking, not identification; the identification data are in §45.13 |
| ICAO Annex 7, *Aircraft Nationality and Registration Marks* | Sixth edition, July 2012; Amendment 7 of 2022 | ICAO store; the ICAO page gives no edition | V | Edition confirmed, as the proposal asked |
| BIPM, *The International System of Units (SI Brochure)* | 9th edition (2019), updated in 2026 | BIPM page | V | Correction: no version 4.01 is shown. The download links carry 6.1 for the complete brochure and 7.0 for the English text |
| ISO 1151-1:1988, *Flight dynamics — Concepts, quantities and symbols — Part 1* | Edition 4, 1988-04, confirmed in 2024 | ISO catalogue, stored copy | V(c) | Axes relative to the air only |
| 14 CFR §25.1309, *Equipment, systems, and installations* | CFR edition of 2025-01-01 | govinfo | V | As proposed |
| Regulation (EC) No 1107/2006, rights of disabled persons and persons with reduced mobility when travelling by air | OJ L 204, 26.7.2006, corrigendum OJ L 26, 26.1.2013; Article 10 and Annex II, *Assistance by air carriers* | EUR-Lex and legislation.gov.uk excerpts; the EUR-Lex page did not load | P | As proposed |
| Regulation (EU) No 965/2012, CAT.OP.MPA.180 to 182 | Fuel/energy scheme; 181 planning and in-flight replanning policy; 182 aerodrome selection policy | EASA documents, through search excerpts | P | Widened from 181–182 to 180–182: point 180 defines the scheme |
| EUROCONTROL-SPEC-175, *Airport Operator Data Flow* | Edition 1.0, 2019-01-15; AOBT and AIBT | EUROCONTROL PDF | V | As proposed |
| CS-ADR-DSN, CS ADR-DSN.A.005 and Table A-1, aerodrome reference code | Issue 7, 16 May 2025 (ED Decision 2025/004/R) | EASA; the text of A.005 was read in the change information of Issue 4 only | P | Issue named; the text of Issue 7 still to read |
| 14 CFR Part 25, Subpart B, §§25.105, 25.113 and 25.125 | CFR edition of 2025-01-01 | govinfo | V | As proposed |
| Regulation (EU) No 748/2012, Part 21, points 21.B.75 and 21.B.80 | Special conditions; type-certification basis for a type-certificate or restricted type-certificate | EASA Easy Access Rules, through a search excerpt | P | As proposed |
| 14 CFR Part 21, §§21.16 and 21.17 | Special conditions; designation of applicable regulations | eCFR and govinfo, through search excerpts | P | Added: the proposal named B14 without a locator |
| EUROCONTROL, *Standard Inputs for Economic Analyses* | Edition 10.0, May 2024; section 12, aircraft operating costs | EUROCONTROL PDF, stored copy of 2026-12-09 | V | Its denominators are per flight hour, cycle, seat-km and tonne-km; none is per block hour |
| S1000D Issue 7, Chap 4.14, Chap 3.9.5.3 and Chap 8.2.5 | `S1000D-B6865-01000-00`, 2026-07-16 | Copy supplied by the authority, table of contents and Table 51 | V(c) | Applicability chapters named for 000-100 |
| S1000D Issue 7 in the S1000D user catalogue | — | Not read: the site refuses automated readers | Not read | The authority reported on 2026-12-09 that the catalogue gives Issue 7 as current |

## 6. Routes in DEFINITIONS.md

A route is editorial, not a SToST reference: it names no external source. Proposed home and checks:

1. A section of DEFINITIONS.md written by hand, *Routes*, with one row per decision: code, kind (index, pointer, rule, closure), stage, decision, and the pages that answer it.
2. `tools/build_definitions.py` reads the rows, as it reads the source rows of section 4, and writes them into the two columns: the decision with *(route)*, the pages after the kind. A node can show references and routes together, references first.
3. Lint T11 checks that each code exists, the kind and the stage belong to their lists, and the text holds no `|`; lint T4 checks the links.
4. "To be examined" stays for a node with neither a reference nor a route.

The SToST method does not change. A register entry for routes would be a request to STOST-SPEC-001, and is not proposed.

## 7. Registration after approval

In the band register, one run, as the brief requires (R4):

- **Nodes.** The coded lineage of every node with a reference joins the binding subset, with the roles and profiles of §2. The trial nodes carry their cards in the views. `readme_blocks` waits for the READMEs.
- **Candidates.** The template branch inherits ten band references as candidates: B01, B08, B09, B12, B13, B14, B18, B22, B23 and B25. Reviewing them once at `000-400` settles the nine sections below it, since a restriction follows the branch (D-S4).
- **Sources.** Eleven new sources (§5), and new scopes on two catalogued ones: S1000D Issue 7 (applicability) and Regulation (EU) No 965/2012 (fuel/energy scheme).
- **Readers.** Four roles join the binding: terminology lead (`000-010`), aircraft performance lead (`000-430` to `000-450`), cabin design lead (`000-420`) and economics analyst (`000-490`). The other readers exist: requirements, configuration, technical publications, production quality, safety assessment, certification, operating procedures, operator reporting, maintenance programme, systems engineering, simulation credibility, environmental analysis and end of life. The binding goes to 0.6.0, with no rule change.
- **Then** the views, DEFINITIONS.md with its routes, and this record at 0.2.0 with the log of the run. The READMEs follow, built from the approved text.

Readers of the decisions that carry references:

| Node | Stage and reader |
|---|---|
| [`000-010`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-010_Scope-and-Definitions/README.md) | LC-A terminology lead (new role) |
| [`000-060`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-060_Standards-Alignment-ATA-iSpec-2200/README.md) | LC-A and LC-C technical publications lead |
| [`000-070`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-070_Document-Control-and-Configuration/README.md) | LC-C and LC-E configuration manager |
| [`000-080`](../../../000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-080_Traceability-and-Evidence-Index/README.md) | LC-A requirements engineering lead · LC-E configuration manager |
| [`000-100`](../../../000-009_General-Information-and-Service/000_General/000-100_Applicability-and-Effectivity-Boundary/README.md) | LC-B configuration manager · LC-M technical publications lead |
| [`000-200`](../../../000-009_General-Information-and-Service/000_General/000-200_Identification-and-Designation/README.md) | LC-C configuration manager · LC-K production quality lead · LC-L operator or handler procedures lead |
| [`000-300`](../../../000-009_General-Information-and-Service/000_General/000-300_Vocabulary-Units-and-Reference-Frames/README.md) | LC-B systems engineering lead · LC-D modelling and simulation credibility lead |
| [`000-400`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/README.md) | LC-A requirements engineering lead · LC-E configuration manager |
| [`000-410`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-410_Safety-Objectives/README.md) | LC-B and LC-J safety assessment lead |
| [`000-420`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-420_Mission-Payload-and-Cabin/README.md) | LC-A requirements engineering lead · LC-B cabin design lead (new role) |
| [`000-430`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-430_Range-Reserves-and-Alternate/README.md) | LC-A aircraft performance lead (new role) · LC-L operator or handler procedures lead |
| [`000-440`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-440_Cruise-Point-and-Block-Time/README.md) | LC-A aircraft performance lead · LC-L operator reporting lead |
| [`000-450`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-450_Field-Performance-and-Airport-Compatibility/README.md) | LC-A and LC-D aircraft performance lead |
| [`000-480`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-480_Certification-Basis-and-Special-Conditions/README.md) | LC-B and LC-J certification lead |
| [`000-490`](../../../000-009_General-Information-and-Service/000_General/000-400_Top-Level-Aircraft-Requirements-Template/000-490_Economics-Operations-and-Maintenance/README.md) | LC-A economics analyst (new role) · LC-M maintenance programme lead |
| [`000-980`](../../../000-009_General-Information-and-Service/000_General/000-900_Chapter-Closure-Evidence-Glossary-and-Register/000-980_Delta/README.md) | LC-C environmental analysis lead · LC-N end-of-life practitioner |

## 8. Points for the authority

1. The routes of §6, and their home in DEFINITIONS.md.
2. The roles and profiles of §2. They decide the candidates and the front matter of the READMEs.
3. The four new reader roles, and binding 0.6.0.
4. Where the proposal gives one jurisdiction only: the EU identification rule for `000-200` and CS-25 for `000-450`. Screen them in the run, or keep the US example with its limit.
5. The baseline of `000-060` §4.2, Issue 4.2, stays a separate decision, as the authority said.

## 9. What changed and what stays open

**Changed in 0.1.0.** First issue: a counter-proposal to the editorial proposal of 2026-12-09.

**Open.**
- Approval of this text, by the authority or by a reviewing agent.
- The partly verified sources: Regulation (EC) No 1107/2006, CAT.OP.MPA.180 to 182, CS ADR-DSN.A.005 in Issue 7, Part 21 points 21.B.75 and 21.B.80, and 14 CFR §§21.16 and 21.17.
- The S1000D user catalogue, which this session cannot read.

## Revisions

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-09 | First issue, for review |
