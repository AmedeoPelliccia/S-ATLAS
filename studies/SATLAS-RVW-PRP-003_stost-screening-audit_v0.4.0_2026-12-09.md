# SATLAS-RVW-PRP-003 — SToST: audit of the standards screening v0.1 and a node × stage link model

| Field | Value |
|---|---|
| Document ID | `SATLAS-RVW-PRP-003` |
| Version | 0.4.0 |
| Date | 2026-12-09 |
| Author | Claude, at the request of the architecture authority. The inputs are the screening "S-ATLAS — Standard, guide e lacune lungo il ciclo di vita" v0.1 and the SToST (Standard of Standard) proposal that came with it. Both were written by another model |
| Base | **Screening**: v0.1, sha256 `3deb27a4…5bea`. **Tree**: S-ATLAS PR #3 at `5246b89`, with 1,868 coded folders and lint T1–T8 passing. **Lifecycle**: Q-plus-A `02_LIFECYCLE_MODEL/README.md`, version 0.7.1, revision I, at `4da4efd`. **Editorial model**: `SATLAS-RVW-PRP-002` v0.2.0 |
| Web checks | 2026-12-08, on public pages only. For standards behind a paywall only the catalogue page was read, never a clause. Some pages came back as stored copies; the copy date is given where the tool reported one. Version 0.2.0 adds the re-checks of `SATLAS-AUD-ARB-003`, made the same day. Version 0.3.0 adds ETSO-C179b and the public trail of DO-160H |
| Status | Decisions D-S1–D-S8 ratified by the architecture authority on 2026-12-09, with the positions recorded in §10. The link model of §6, as SToST v0.2 implements it, is in force for the first release. Sections 6–8 are implemented, with accepted deviations, by SToST v0.1; see `SATLAS-AUD-ARB-003` |

> **Planes.** Plane 1 covers the external sources of §§4–5: their scope as their publishers declare it, and the facts checked about them. Plane 2 covers S-ATLAS, the LC-letter stages, the editorial model, and every rule in §§6–9, all of which are proposals of this document. The gap candidates in §5 are plane-1 observations that are not yet verified; they are not plane-3 hypotheses. This document has no plane 3.

> **Status codes.**
> - **V**: verified in this session on the publisher's or authority's page, or on the official text.
> - **V(c)**: verified on a stored copy.
> - **P**: partly verified; the note says which part.
> - **C**: consolidated, meaning an established source and edition that was not re-checked in this session.
> - **N**: not verified.
> - **R**: corrected; the check found something different from what the screening says.

---

## 1. Summary

The screening v0.1 is a sound start. Its fourteen stage names match the lifecycle README letter for letter. It names no programme and leaves the certification basis to the programme. Its gap typology and its habit of writing «non verificato» are what SToST needs.

Its matrix has one structural limit: it is keyed by stage alone. So it holds the sources that are the same for every node at a given stage, namely process sources and frame sources. Product-class sources depend on what the node is. They appear only inside the gaps, or are missing altogether.

One check shows why the node must be part of the key. TSO-C179b is built on RTCA DO-311A, and it is the qualification route for installed rechargeable lithium batteries (`024-360`). The ANAC-EASA-FAA-TCCA Certification Management Team states that the same TSO is not sufficient for propulsion batteries (`074`). So one source at one stage (LC-G) gets two verdicts at two nodes.

This document does four things:

- It audits the 25 references of the screening (§4). Results:
  - 7 verified, one of them on a stored copy;
  - 3 partly verified;
  - 14 consolidated and not re-checked;
  - 1 not verified.

  Corrections sit in four rows: G4 (title), G2 (two), F09 and F04 (§3.3).
- It adds 13 missing items and four new gap candidates, and proposes two new gap types (§5). One candidate, G9, was later refuted and stays recorded as such.
- It proposes the SToST link model (§6):
  - the key is node × stage × decision;
  - sources come in three kinds;
  - the register records pertinence, not applicability;
  - links are inherited down the tree where their origin enables it;
  - changes in a source's status are recorded as dated events.
- It designs the trial on `012-110`, `000-470` and `028-110` (§7), with a register schema (§8).

## 2. Method

1. Every reference of the screening was compared with the publisher's or authority's page. For laws and judgments, the official text was used where it was reachable.
2. A vendor or law-firm page counts only as a secondary source. Where it is the only source, the note says so.
3. The node codes were read in the S-ATLAS tree at `5246b89`. A code given here as a "candidate home" is a home for a function class, not an applicability statement.
4. The screening's own rule from §3.1 applies to these checks too: each check names the page and the date.

## 3. Verdict on the screening

### 3.1 What holds

- **Stage names.** All fourteen match §3 of the lifecycle README at `4da4efd`, from `LC-A` Conceptual Design to `LC-N` Nature Sustainment. There is no numeric stage axis.
- **Programme-agnostic.** No programme is named. The certification basis is left to downstream work.
- **Method.** The screening's §3 sets five rules, and all five carry into §6:
  - catalogue a source once;
  - give the reason for each link;
  - classify a finding before calling it a gap;
  - follow up only the findings that block a decision;
  - keep the two closures apart.
- **Sources.** Every gap row cites the authority or the project; only G4 names a section title that does not exist.

### 3.2 The structural limit: a key by stage alone

Of the eighteen matrix sources, sixteen are process or frame sources: at a given stage they give the same answer for every node. The other two already depend on what the node contains:
- F05 covers airborne software and electronic hardware;
- F08 covers environmental qualification of installed equipment.

The sources that depend on the node appear only in the gaps (AIR8466 in G2, SC E-19 in G3, the battery regulation in G7) or not at all (§5).

The stage alone cannot be the key, for three reasons:

1. **One source, different nodes, different verdicts.** TSO-C179b with DO-311A is pertinent at `024-360` Aircraft-Energy-Storage. The authorities declare it not sufficient at `074` Propulsion-Energy-Storage-Systems (M2, M3).
2. **One node, different stages, different sources.** `012-110` Energy-Carrier-Servicing draws on different sources at three stages: design provisions at LC-B, interface verification at LC-I, and ramp execution at LC-L (PRP-002 §8.4).
3. **One node and stage, different decisions.** At `012-110` in LC-I, verifying the coupling interface and fixing the ramp safety zone are separate questions, answered by different sources.

The key is therefore node × stage × decision (§6.3). Making the key node-aware also completes the screening's own gap rows: it gives candidate nodes only for G2 and G5, but the tree has homes for all seven (§4).

### 3.3 Corrections

| # | Where | Finding | Correction |
|---|---|---|---|
| E1 | §1, matrix | The matrix is keyed by stage alone | Add the node and the decision to the key. Keep the stage matrix as a view generated from the register for process sources (§6.6) |
| E2 | G4 | The section "Safe Propulsion Systems" does not exist in the document. The anchor `#page=32` is right: fifteen pages precede printed p. 1, so it lands on printed p. 17, inside the passage. Version 0.1.0 wrongly said the anchor did not exist | Cite "Propulsion and Fuel Systems", FY 2026 part, printed pp. 16–17, and keep the anchor (§4) |
| E3 | G2 | ER-034 and AIR8466 are counted as two sources | EUROCAE announced them on 2024-11-13 as a joint guideline developed with SAE. Count one line of evidence with two identifiers; the literal identity of the two texts is not verified |
| E4 | G2 | The target date of the high-flow LH₂ couplings deliverable, 2026-09-30, has passed | Re-check the status and record it as a status event (§6.8) |
| E5 | G1 | The Clean Aviation PDF could not be fetched here. The second model read it, and it names the four areas of the screening | Add CORDIS 101101999 and the Zenodo records as sources that can be reproduced. The Zenodo abstracts name further areas: fire and explosion, crashworthiness, occupant survivability |
| E6 | F09 | The screening says "including the B–C transition" | Revision C is verified, but the terms of the transition are not. Say so |
| E7 | F04 | The link to the ISO catalogue fails | ISO catalogue pages use a catalogue number, not the standard number. Replace the link |
| E8 | F08, F10–F13, F16–F18 | No edition is given | Give the edition, or write "edition not determined, checked on <date>" |
| E9 | G1–G7, "Fasi e nodi candidati" | Nodes are given only for G2 and G5 | Add the candidate homes listed in §4, at class level |
| E10 | §3.5, trial | The two proposed nodes test neither carrier neutrality nor inheritance | Add `028-110` (§7.1) |
| E11 | §1 note, §3.5 | "combustibile" is used for the carrier of a node that is neutral to the energy carrier (`000-470`) | Write "vettore energetico" there. Keep "fuel" for a source's own scope (CORSIA eligible fuels, ASTM D7566) and for device names (fuel cell) |

## 4. Verification register of the screening (F01–F18, G1–G7)

| ID | The screening says | St. | Check and note |
|---|---|---|---|
| F01 | ISO/IEC/IEEE 15288:2023; ISO/IEC/IEEE 29148:2018 | C | Editions as stated. Process source |
| F02 | ARP4754B; ARP4761A; FAA AC 20-174 cites revision A of ARP4754 | C | Not re-checked. The industry revision is B while authority guidance cites A: a case of edition recognition (§5.2, G11) |
| F03 | ISO 10303-242:2025 | V | Edition 4, August 2025 [S03] |
| F04 | ISO 10007:2017 | C, link R | The link fails; see E7 |
| F05 | AC 20-115D (software); AC 20-152A (electronic hardware) | C | Not re-checked. Pertinent only where the node contains airborne software or electronic hardware, so it depends on the node |
| F06 | NASA-STD-7009B; ISO/IEC 30173:2023 | V | NASA-STD-7009B, Change 1, dated 03/05/2024 on the NASA page; ISO/IEC 30173:2023 is published [S04, S05] |
| F07 | ISO/IEC 17025:2017 | C | — |
| F08 | The DO-160 "family" | C | No edition is given. Pertinent to installed equipment only, so it depends on the node |
| F09 | IAQG 9102, "including the B–C transition" | P | Revision C exists: SAE AS9102C-2023 and EN 9102:2024 are in the catalogues, and IAQG published a summary of changes from B to C on 2023-07-11 [S06–S08]. The terms of the transition were not checked |
| F10 | Reg. (EU) 748/2012 and Part 21; CS-25; the procedure for flight conditions | C | Not re-checked. No CS-25 amendment is given. Frame source: the product category is the programme's choice |
| F11 | The S-Series IPS specifications | C | No issue is given; record one per specification |
| F12 | ICAO Annex 6, Part I; Reg. (EU) 965/2012 | C | The edition and amendment of the Annex are not given |
| F13 | IATA IGOM and AHM; EU ground-handling rules | N | The screening itself defers dates and scope. No editions are given |
| F14 | Reg. (EU) 1321/2014 | C | — |
| F15 | ISO 14040:2006 and 14044:2006, "base editions" | C | Record the amendments with the base editions: 14040:2006/Amd 1:2020, 14044:2006/Amd 1:2017 and Amd 2:2020. These are known but were not re-checked |
| F16 | ICAO Annex 16 volumes; CORSIA life-cycle assessment of fuels | C | No volume editions are given. CORSIA's assessment covers eligible fuels. Whether it covers other energy carriers is open, and that matters at `000-470` (§7) |
| F17 | ATA iSpec 2200 | C | No revision is given |
| F18 | AFRA Best Management Practices | C | No version is given |
| G1 | The FAA roadmap of 2024 lists open questions. CONCERTO found gaps in cryogenic storage, leak detection, ventilation and operations | P | FAA Hydrogen-Fueled Aircraft Safety and Certification Roadmap, December 2024: verified; airport infrastructure is outside its scope [S09]. CONCERTO is verified on CORDIS (project 101101999). Its gap analysis on Zenodo (2025-03-14) names fire and explosion, storage and fuel systems, crashworthiness, and occupant survivability [S10–S12]. Leak detection, ventilation and operations are not in the Zenodo abstracts; the second model read them on the Clean Aviation sheet, which could not be fetched here. Candidate homes: `028-100`, `028-110`, `035-910`, `053-920` |
| G2 | ER-034 and AIR8466 exist; the WG-80 SG-1 LH₂ refuelling guidance is a draft; the FAA roadmap excludes airport distribution | V, R | See E3 and E4. The LH₂ refuelling performance and safety guideline is a draft with a target of 2027-12-31 [S13, S14]. Candidate homes: `012-110`, `000-460` |
| G3 | SC E-19 Issue 01 is final; the MoC index separates published from pending; MOC-EHPS.80 is at closed consultation | V(c) | Stored copy of the index dated 2026-10-21. The published MoC include Endurance (A) and Calibration. The pending ones include Safety Assessment (MOC-EHPS.80, consultation closed 2025-04-30) and Overspeed [S15, S16]. Candidate homes: `071`–`079`. Related to G8 |
| G4 | FAA AMRP FY2026–27, section "Safe Propulsion Systems", p. 32: battery-ageing data and HV cable maintenance intervals among the expected outputs | V, R | The whole file was read in four parts (about 440,000 characters), and no section with that title exists. The content is in the FY 2026 part, under "Propulsion and Fuel Systems", printed pp. 16–17. Fifteen pages precede printed p. 1, so the anchor `#page=32` lands on the passage. The FY 2027 part repeats the heading (about pp. 108–110). Its anticipated activities are "Safe Electrified Propulsion" and "Safe Hydrogen Propulsion", and it covers durability and reliability of batteries and HV interconnects, with no ageing data or intervals [S02]. Candidate homes: `020-800`, `024-700`, `024-360`, `074`, `079` |
| G5 | Reg. (EU) 2024/2493 governs operators' monitoring and reporting of non-CO₂ effects; ANCEN documents the uncertainties | V | The regulation of 2024-09-23 introduces the monitoring from 2025, and the ANCEN report maps knowledge gaps [S17, S18]. Candidate homes: `000-470`, and also `048`, which the screening does not name: `048-200` Contrail-Prediction-and-Detection and `048-500` Data-Recording-and-Downlink |
| G6 | MODEL-SI D-3.1 §3 compares a learned eVTOL flight model with the SC-VTOL MoC | V | The deliverable is dated 06/11/2024 [S19]. Related guidance is in §5 (M7) |
| G7 | Art. 77 of the battery regulation sets a battery passport; an EASA FAQ covers a removed component | P | Art. 77 requires a passport from 2027-02-18 for LMT batteries, EV batteries, and industrial batteries above 2 kWh [S20]. For the FAQ, only the topic was verified (a removed serviceable component and its Form 1); the answer was not visible [S21]. Whether an aircraft battery falls in a passport category is open, and the screening itself makes that the first step. Candidate homes: `017-200`, `024-360`, `074` |

## 5. Missing coverage and new gap candidates

### 5.1 Missing sources

| ID | Source and edition, as checked | St. | Kind | Stages | Candidate homes | Note |
|---|---|---|---|---|---|---|
| M1 | EASA AMC 20-42 (ED Decision 2020/006/R), which recognises ED-202A/DO-326A (2014), ED-203A with its RTCA counterpart (2018), and ED-204 with DO-355 (2014) [S22] | V | Frame and product class | B, D, J, L, M | `046-500`; band CYB `800–899`, outside this repository | Two EASA pages give different letters for the RTCA counterparts: DO-356 against DO-356A, and ED-204/DO-355 against ED-204A/DO-355A [S22, S23]. Secondary pages cite a DO-326B, which was not checked on RTCA. This shows the identifier discipline of §6.3 and is a case of edition recognition (G11) |
| M2 | FAA TSO-C179b, approved 2018-03-23, with RTCA DO-311A as its minimum performance standard; FAA AC 20-184A [S24, S25] | V | Product class | G, I, J | `024-360` | DO-311A applies to rechargeable lithium batteries permanently installed on aircraft [S26]. EASA ETSO-C179a (CS-ETSO amendment 7) calls DO-311 of 2008 [S50]; ETSO-C179b (CS-ETSO Amendment 16, page 235 of 365) calls DO-311A of 2017-12-19 for batteries that power aircraft equipment, including emergency systems, and excludes reliance on Appendix C to DO-311A [S53] |
| M3 | Certification Management Team Decision Document "Thermal runaway for propulsion battery", Issue 1, 2024-05-30, by ANAC, EASA, FAA and TCCA [S27] | V(c) | Frame (an authority position) | B, D, G, J | `074`, `079` | The document says TSO-C179b is not sufficient for propulsion batteries, which it separates from starter and system batteries, and that no TSO or ETSO covered them on its date. It calls for an industry standard with EUROCAE, SAE, ASTM and RTCA, and it sets a layered approach to thermal runaway. Leads to G8 |
| M4 | A4A MSG-3 (Volume 1 for fixed-wing aircraft, Volume 2 for rotorcraft); IMRBPB policy, issue papers and process standard [S28, S29] | P | Process | J, K, M | `001-200`, `004-300`, `005` | Roles verified on EASA pages; the current MSG-3 revision was not verified. `001-200` already has MSG-3 in its title, but the register still needs the edition (§6.3) |
| M5 | ASTM D7566-26a (active, updated 2026-07-30), with D1655 and D4054 [S30, S31] | V | Product class, within the carrier the source covers | J, L | `028`, `012-110` | Fuel released to Table 1 of D7566 counts as D1655 fuel. Quality procedures for distribution are in other documents, which the D7566-24a page names: ICAO 9977, EI/JIG 1530, JIG 1, JIG 2, API 1543, API 1595 and ATA-103 |
| M6 | ISO 14687:2025, Edition 2 (2025-02), hydrogen fuel quality [S32] | V | Product class, within the carrier the source covers | B, J, L | `028`, `012-110`, `075` | The public summary names residential, commercial, industrial, vehicular and stationary uses. It also names new grades F-1 and F-2 for hydrogen combustion engines in vehicles and in stationary use. It names no aviation use, but Table 2 (printed p. 4) assigns Type II grade C to aircraft and space-vehicle on-board propulsion and electrical energy [S48]. G9 is refuted |
| M7 | EASA AI Concept Paper Issue 2 (March 2024), which feeds RMT.0742; EUROCAE ED-324 / SAE ARP6983 [S33–S35] | P | Frame (guidance) and product class | D, G, J | Nodes that claim credit from learned models (G6) | The concept paper is verified. The publication status of ED-324 / ARP6983 was not confirmed on the slides read |
| M8 | Reg. (EU) 2024/1781 on ecodesign for sustainable products, in force since 2024-07-18, with the digital product passport [S36, S37] | P | Frame | C, N | `017`, `057-970`, `058-730` | The exclusions read cover vehicles under Regs 167/2013, 168/2013 and 2018/858; aircraft are not named in the part read. Obligations arise only from product-specific delegated acts, and none was found for aircraft. Applicability is open |
| M9 | Delegated Reg. (EU) 2023/2485, section 3.21 "Manufacture of aircraft", with sections 6.18 and 6.19 [S38, S39] | V | Frame (financial disclosure, not certification) | A, J, N | `000-470` | The General Court ruled in T-77/24 on 2026-06-24, published in OJ C/2026/4179 on 2026-08-10. Point 1 of the operative part annuls section 3.21 [S40–S42]. No appeal was found on 2026-12-08. Art. 60 of the Statute of the Court, cited by the second model and not re-read here, makes an annulment of a regulation take effect only when the appeal period ends or an appeal is dismissed. On 2026-11-26 the Commission adopted C(2026) 8398 final, which reintroduces section 3.21 without the business-aviation exclusion. Under its art. 2 it applies from 2028-01-01, while recital 51, as read, gives 2027-01-01 [S46, S47]. T-449/24, judged on 2026-09-30, partly annuls the Commission's review decision, but only on methane-slip thresholds in the maritime sections [S43]. Leads to G10 |
| M10 | Directive (EU) 2024/825 on empowering consumers for the green transition [S44, S45] | V | Frame (consumer claims) | L, N | `000-470` | Applies from 2026-09-27. Generic environmental claims need recognised excellent environmental performance that can be demonstrated. This bears on the rule that "100 % sustainable" is a commitment to be proven. The status of the Green Claims Directive: N |
| M11 | ISO 14067:2018, carbon footprint of products | C | Process | A, N | `000-470` | — |
| M12 | Safety management: ICAO Annex 19; the management-system requirements added to Part 21 by Delegated Reg. (EU) 2022/201 | C | Frame | J, K, L, M | To identify | Not re-checked |
| M13 | Perimeter: unmanned aircraft (Regs (EU) 2019/945 and 2019/947) and space vehicles (ECSS, 14 CFR Part 450) | N | — | — | — | Named from knowledge, not checked. The screening covers civil aviation only. Whether SToST covers unmanned and space nodes is a decision about scope, not a gap |

### 5.2 New gap candidates and two new types

Following the screening's own rule, each finding is classified before it is called a gap.

| ID | Type | Finding | Evidence | Candidate homes | Closure to look for |
|---|---|---|---|---|---|
| G8 | Standard missing, documented by the authorities | On 2024-05-30 propulsion battery systems had no TSO, no ETSO and no industry standard, and TSO-C179b was declared not sufficient for them. The current status is open: ASTM F3239/F3239M-26a covers electric propulsion systems for aeroplanes, but its catalogue page does not name batteries [S51] | M3 | `074`, `079` | The industry standard is published and an authority recognises it |
| G9 | Refuted, kept on record | The public summary of ISO 14687:2025 shows no aviation grade, but its Table 2 assigns Type II grade C to aircraft on-board propulsion and electrical energy | M6 | `028`, `012-110`, `075` | Closed at the source. Suitability for a specific consumer and installation stays a decision of its own |
| G10 | Change of legal status (new type) | The taxonomy criteria for manufacturing aircraft were annulled | M9 | `000-470` | A replacement act was adopted on 2026-11-26 and is not yet in force; no appeal found on 2026-12-08 |
| G11 | Edition recognition (new type) | Industry editions run ahead of the editions that authority guidance cites: ARP4754B against AC 20-174 (revision A), as the screening states in F02; and the letters of the RTCA counterparts in M1 | F02, M1 | Band level (process) | Guidance that cites the newer edition |

The screening defines five types of finding. This document adds two:
- **edition recognition**: industry has published an edition that the authority's guidance does not yet cite;
- **change of legal status**: a court, a repeal or an amendment changes what a source means.

Both types are dated events (§6.8).

## 6. The SToST link model (plane 2, proposal)

### 6.1 Object

SToST records how an external source supports an engineering decision, by answering four questions:
1. Which source?
2. Which part of the decision does it cover?
3. With what authority?
4. What remains to prove?

S-ATLAS is its first binding. The four questions and the object are those of the relayed proposal.

### 6.2 Three kinds of source

| Kind | Varies with | Declared at | Examples from §§4–5 |
|---|---|---|---|
| Process | Stage and profile | The appropriate common level, once per stage and target profiles (§6.5) | 15288, 29148, ARP4754B and ARP4761A, 10007, NASA-STD-7009B, 17025, 9102, 14040 and 14044, 14067, MSG-3 |
| Product class | The function class of the node | The node that is home to the function; descendants inherit only where the link is enabled for them (§6.5) | DO-311A with TSO-C179b, DO-160, ER-034/AIR8466, ISO 14687, ASTM D7566, SC E-19 and its MoC, the family recognised by AMC 20-42 |
| Frame | Jurisdiction, product category, legal status | The register, with jurisdiction and status events. Choosing among them is the programme's job | Part 21, CS-25, Air OPS, 1321/2014, Annexes 6 and 16, 2024/2493, 2023/1542, 2024/1781, 2023/2485, 2024/825, the CMT decision |

The kind is recorded on the link, not on the source, because a large source can serve different decisions in different ways. CS-25 as a whole is a frame, while one of its requirements on tanks serves a product-class decision.

### 6.3 Key and record

The key is `(node, stage, question)`: a decision is the node, the stage and the stable ID of the question, and a reference is a decision with the ID of one source and of its edition (D-S1). Two standards can then answer the same question, and each keeps its own scope. The record merges the "first rule" of the relayed proposal with the catalogue fields of the screening's §3.1. Its fields are:

- `node`: an S-ATLAS code at any level (range, chapter, group, subdivision, subject).
- `stages`: LC letters.
- `reader`: the reader or owner, as in the README grid.
- `decision`: the question the source helps to answer.
- `source`: a reference to a source record, which holds:
  - identifiers and title;
  - the publisher or authority, and the jurisdiction;
  - the document type;
  - the edition and its date, or "edition not determined, checked on <date>";
  - the access level (text read, or catalogue page only);
  - the declared scope;
  - the status events.
- `kind`: process, product class or frame (§6.2).
- `covers` and `stops_at`: which part of the decision the source covers, and where it stops.
- `evidence`: the evidence expected, and its limit.
- `check`: who checked what, on which page or text, on which date, and how another reviewer can repeat the check.
- `gap`: empty, or a gap record with type, date and the closure sought.

There is no field for programme, applicability, effectivity or adopted edition (§6.4).

### 6.4 Pertinence, not applicability

The register states **pertinence**, at class level: "within its declared scope, source S serves decision D of node N at stage P".

**Applicability** is a programme determination: does the source apply to this product, at which edition, under which certification basis? It is made downstream, in the impact study, the PBS, the certification programme, or the S1000D/DMC mapping. So the register stays programme-agnostic.

A narrowing condition is written as the declared scope of the source, never as a condition on the node.

Example: `028-110` Primary-Storage-Unit, stage LC-J, decision "which quality specification must the stored carrier meet?"
- ISO 14687:2025 is pertinent within its scope, hydrogen fuel quality; its Table 2 names aircraft on-board use (Type II grade C). Its `stops_at` is suitability for the specific consumer and installation, and recognition.
- ASTM D7566 is pertinent within its own scope, turbine fuel that contains synthesized hydrocarbons.
- The node gets no hydrogen or kerosene child and stays neutral to the energy carrier.
- The programme decides downstream which source applies, and at which edition.

This is the rule "the taxonomy gives a home to functions, never to molecules", applied to sources.

### 6.5 Inheritance and profile defaults

Version 0.3.0 aligns this section with the rule accepted in `SATLAS-AUD-ARB-003` §5. The home of the rule is SToST v0.1 §1.3; this summary does not replace it.

- **Explicit inheritance.** A link reaches the descendants of its node only when the node of origin enables it. A profile filter may limit it to descendants with a matching profile. Views show where an inherited link comes from.
- **Review on the branch.** A reviewer may confirm, restrict or suppress an inherited link, with a reason and a date. A restriction binds every lower level of the branch. Suppression concerns editorial pertinence only; a binding obligation follows its own course. No descendant may widen the declared scope of a source.
- **Declare once.** A reusable process link is declared at the appropriate common level, with its stages and target profiles. A question specific to one activity may get a local link.
- **Profiles suggest; decisions make rows.** Profiles suggest where to look. A row exists only where there is a decision and evidence. An activity node may have rows at the design stages that provide for the activity (PRP-002 §8.4). Index and pointer nodes carry no links; they point.
- Scale: 1,868 coded folders × 14 stages = 26,152 cells. Explicit inheritance and the decision rule keep the register to the records that add information.

### 6.6 Projection into READMEs and generated views

- The README lifecycle grid of PRP-002 §8.1 already uses the same key: Stage · Reader or owner · Decision or activity · Information or evidence · Home.
- SToST adds no column to the README. The Home cell, or the "Evidence and references" section, points to the register record.
- The README shows only the rows that help its reader, following the shared-row rule of PRP-002 §8.1.
- The screening's stage matrix becomes a view generated from the register, filtered to kind = process. A deterministic script produces it in two steps, plan then apply; nobody maintains it by hand.

### 6.7 Gaps, KNOT/KNU and the two closures

- A gap is a link whose decision cannot be closed with the sources found. It carries:
  - one of the seven types (§5.2);
  - a date;
  - the closure sought.
- A KNOT (the problem) and a KNU (its resolution) are opened only for a gap that blocks a programme decision. They live downstream and are grouped by S-ATLAS chapter, not by ATA chapter.
- "Closed for a programme" lives with the programme and never in the S-ATLAS register.
- "Closed in the reference source" is recorded as a status event in the register: publication, recognition by an authority, or replacement.
- A cross-cutting gap with no programme decision stays in the register as a topic for a working group. The rules of §6 name no taxonomy, so the method could serve such a group without making S-ATLAS the target model. S-ATLAS is one binding.

### 6.8 Status events

Sources change status. Examples from this audit:

| Date | Event |
|---|---|
| 2024-05-30 | Authorities declared a TSO not sufficient for a class of battery (M3) |
| 2026-06-24 | A court annulled a section of a regulation (M9) |
| 2026-07-30 | A specification moved to a new edition (M5) |
| 2026-09-30 | The target date of a draft passed (G2) |

The register records each event with its date and its evidence. A link whose source changes status is flagged for review. It is never updated without a trace.

```mermaid
flowchart LR
    subgraph REG["SToST register (class level, programme-agnostic)"]
        EVT["Status event<br/>date · act · evidence"]
        SRC["Source<br/>identifiers · edition · declared scope"]
        LNK["Link<br/>node × stage × decision<br/>kind · covers · stops at · evidence · check"]
        GAP["Gap<br/>type · date · closure sought"]
    end
    subgraph TAX["S-ATLAS and lifecycle model"]
        NOD["Node<br/>function class · profile"]
        STG["LC stage<br/>A to N"]
        ROW["README row<br/>projection of the link"]
    end
    subgraph PRG["Programme (downstream)"]
        APP["Applicability<br/>edition adopted · certification basis"]
        KNO["KNOT and KNU"]
    end
    EVT --> SRC
    SRC --> LNK
    NOD --> LNK
    STG --> LNK
    LNK --> ROW
    LNK --> GAP
    LNK -.->|"decided downstream"| APP
    GAP -.->|"only when it blocks a decision"| KNO
```

## 7. Trial

### 7.1 Nodes

| Node | Role and profile | What it tests |
|---|---|---|
| `012-110` Energy-Carrier-Servicing | Home, activity | Product-class links at an interface; three stages with different sources |
| `000-470` Environmental-Objectives-and-Well-to-Wake | Template, information | Frame links; status events (G10); claims (M10) |
| `028-110` Primary-Storage-Unit, **added** | Home, system | Neutrality to the energy carrier (§6.4); inheritance from `028-100`; a link that belongs to a neighbouring node |

The node `028-110` is already in the trial of PRP-002, so its README and its links can be tested together. The HV-wiring case (G4) stays in the register only, as a gap with no README row. This tests that a gap can be recorded without blocking anything.

### 7.2 Candidate links

All rows are candidates for the trial; none is ratified.

**`012-110` Energy-Carrier-Servicing**

| Stage | Decision | Candidate sources | St. |
|---|---|---|---|
| B | Which provisions the design reserves for replenishment interfaces | ER-034/AIR8466; the WG-80 SG-1 guidance, which is a draft | V |
| I | How the interface between aircraft and ground is verified | The same sources; ISO 14687:2025 for the quality of delivered hydrogen; ASTM D7566 and D1655 for delivered turbine fuel | V |
| L | How replenishment is done on the ramp | IATA IGOM and AHM; EU ground-handling rules; EI/JIG 1530 and the JIG standards for handling fuel | N (editions) |

**`000-470` Environmental-Objectives-and-Well-to-Wake**

| Stage | Decision | Candidate sources | St. |
|---|---|---|---|
| A | Which indicators and boundaries an objective uses | ISO 14040 and 14044 with their amendments; ISO 14067; ICAO Annex 16 Volume III; the CORSIA life-cycle assessment, for eligible fuels only. Coverage of the other carriers is open | C |
| A | Which external criteria may back a claim of sustainability | 2023/2485 §3.21, annulled (G10); 2024/825 for claims | V |
| D | Whether the ranking of options survives the uncertainty on non-CO₂ effects | ANCEN | V |
| L | Which operational data feed the objective | Monitoring under 2024/2493 | V |

**`028-110` Primary-Storage-Unit**

| Stage | Decision | Candidate sources | St. |
|---|---|---|---|
| B | Which hazards shape the storage architecture | The FAA roadmap; the CONCERTO gap analysis (G1). Crashworthiness belongs to `053-920`: the README points there and does not repeat it | V/P |
| G | How the unit is qualified | DO-160 for any installed equipment; the SC and MoC of the product category (frame) | C |
| J | Which quality specification the stored carrier meets | ISO 14687:2025 and ASTM D7566, each within its scope (§6.4) | V |
| N | How the unit leaves service | 2024/1781 (open); AFRA Best Management Practices | P/C |

### 7.3 Acceptance

| # | Criterion |
|---|---|
| A1 | Every record names its source and edition, or says "edition not determined, checked on <date>" |
| A2 | Every record has a declared scope, a decision, `covers` and `stops_at`, the evidence, and a check another reviewer can repeat |
| A3 | No record names a programme, states applicability or carries effectivity. A lint can check this with a deny-list and forbidden fields |
| A4 | Inheritance resolves: a link reaches a descendant only where its origin enables it, and each record on a descendant either adds a link or narrows one with a reason. None widens a scope |
| A5 | The stage view regenerates from the register (a deterministic script, plan then apply) and matches the README rows of the three nodes |
| A6 | A blind navigation test, run by a separate agent and only with the architecture authority's consent. From each README, the reader finds the useful document, the owner, and the evidence still needed. The three cases are LH₂ replenishment (`012-110`), quality of the carrier (`028-110`) and non-CO₂ objectives (`000-470`) |
| A7 | A change of status on one source, for example T-77/24, flags every link that depends on it |

## 8. Register schema (illustrative)

This is a plane-2 proposal and not a file of the repository. The YAML parses.

```yaml
sources:
  - id: EUROCAE-ER-034
    also: [SAE-AIR8466]                 # joint guideline announced 2024-11-13; literal identity not verified
    title: "<as published; identical on both catalogue pages>"
    publishers: [EUROCAE, SAE International]
    type: industry report
    issued: {EUROCAE: "2024-10-17", SAE: "2024-11-11"}
    declared_scope: "hydrogen fuelling stations at airports, gaseous and liquid"
    access: "catalogue pages only; text not read"
    status_events:
      - {date: "2024-10-17", event: "published by EUROCAE"}
      - {date: "2024-11-11", event: "issued by SAE"}
      - {date: "2024-11-13", event: "joint publication announced by EUROCAE and SAE"}
  - id: EU-2023-2485-S3.21
    title: "Delegated Regulation (EU) 2023/2485, Annex I point 2, section 3.21 'Manufacture of aircraft'"
    publishers: [European Commission]
    jurisdiction: EU
    type: delegated regulation (sustainable-finance taxonomy)
    declared_scope: "technical screening criteria for the manufacture of aircraft"
    access: "official text; operative part of the judgment"
    status_events:
      - {date: "2023-11-21", event: "published, OJ L 2023/2485"}
      - {date: "2026-06-24", event: "section 3.21 annulled, General Court T-77/24, operative part point 1"}
      - {date: "2026-08-10", event: "judgment published, OJ C/2026/4179"}
      - {date: "2026-11-26", event: "replacement adopted, C(2026) 8398 final, reintroducing section 3.21; scrutiny by Parliament and Council"}
    open: ["appeal (none found on 2026-12-08)", "entry into force and application of the replacement", "recital 51 against art. 2 of the replacement"]

links:
  - node: "012-110"
    stages: [B]
    reader: "design organisation: replenishment interfaces"
    decision: "which provisions the design reserves for replenishment interfaces"
    sources: [EUROCAE-ER-034]
    kind: product-class
    covers: "the station side, within the declared scope of the source"
    stops_at: "acceptance on the aircraft side: no recognition by an authority found"
    evidence: "an interface record naming the owner of each side and the accepted demonstration"
    check: {by: Claude, date: "2026-12-08", how: "both catalogue pages; repeatable"}
    gap: null
  - node: "000-470"
    stages: [A]
    reader: "architecture authority: sustainability objectives"
    decision: "which external criteria may back a sustainability objective"
    sources: [EU-2023-2485-S3.21]
    kind: frame
    covers: "nothing while the status is open"
    stops_at: "annulled section; effects and appeal unknown"
    evidence: "none until the status is resolved"
    check: {by: Claude, date: "2026-12-08", how: "operative part in OJ C/2026/4179"}
    gap: {id: G10, type: "change of legal status", since: "2026-06-24"}
```

## 9. Arbitration of the relayed proposal

| Relayed proposal | Position | Change |
|---|---|---|
| Object: how a source supports a decision, the evidence, the gap record | Agree | — |
| S-ATLAS as the first field | Agree | Write the method without rules tied to one taxonomy; S-ATLAS is one binding |
| Four questions | Agree | — |
| First rule: source and edition, decision, perimeter, evidence and its limit, check by another reviewer | Agree | Add the declared scope, the kind and status events. Forbid fields for applicability |
| Three cases: LH₂ refuelling, intervals for HV wiring, non-CO₂ effects | Agree | HV wiring stays a gap kept only in the register, with G4 corrected |
| Short spec tested on `012-110` and `000-470` | Agree, with a change | Add `028-110` |
| Central register, with pointers only in the READMEs | Agree | Key node × stage × decision; explicit inheritance; generated views |
| KNOT/KNU when a gap blocks a decision | Agree | Downstream, grouped by S-ATLAS chapter |
| Two outcomes of closure | Agree | "Closed for a programme" lives downstream, never in the S-ATLAS register |

## 10. Decisions

| # | Decision | Position of this audit | Ratified by the authority, 2026-12-09 |
|---|---|---|---|
| D-S1 | Link key | node × stage × decision | A decision is node × stage × stable question ID. A reference is a decision with the ID of a source and of its edition. Two standards can then answer the same question, and each keeps its own scope |
| D-S2 | Kinds of source | Process, product class and frame; the kind is recorded on the link | `process`, `product-class` and `frame`. The kind is assigned on the reference: the same document can frame one decision and give a precise technical criterion to another |
| D-S3 | Pertinence and applicability | The register states pertinence. Applicability is decided downstream. A condition narrows a link only through the source's declared scope | SToST states which part of the question a source covers and where it stops. The programme documents the applicability to the product, the edition adopted and the evidence needed, within the field of the mandatory rules |
| D-S4 | Inheritance and defaults | Explicit inheritance, enabled at the node of origin, with a profile filter and restrictions carried down the branch. Profiles suggest where to look; a row needs a decision and evidence (§6.5, aligned in 0.3.0) | Explicit only, enabled at the origin. The child receives a candidate reference and may keep, narrow or exclude it, with a reason. Restrictions follow the branch |
| D-S5 | Types of gap | Add "edition recognition" and "change of legal status" | The seven types of the pilot: regulatory question, standard in development, technical evidence, search limit, interoperability, edition recognition and legal status change. Type and outcome are distinct: a refuted hypothesis stays traceable and leaves the count of open gaps |
| D-S6 | Trial nodes | `012-110`, `000-470`, `028-110` | `012-110` for servicing and the ground interface, `000-470` for the environmental objectives and `028-110` for the quality of the stored carrier. The A6 record documents that the final reader found source, owner, evidence and limit in all three scenarios |
| D-S7 | Home and format | The method is written neutral. The trial goes in S-ATLAS `studies/`, with a YAML register and a deterministic validator. The final home is decided after the trial | SToST stays in the S-ATLAS repository for the first release: method and validator in `studies/stost/`, the neutral method `STOST-SPEC-001`, and the S-ATLAS application identified by `SATLAS-STOST-BND-001`. Node `000-090` is the reader's entry: it explains the method and opens the eight templates. The YAML registers feed the views. An independent home is considered when a second taxonomy actually adopts the method |
| D-S8 | Perimeter | Civil aviation first. Unmanned and space nodes are an explicit later decision | First application: crewed civil aviation. The extensions to uncrewed civil aircraft and to space each need an explicit decision |

## 11. What changed and what remains open

**Changed with respect to the screening v0.1.**
- The key of the matrix (E1).
- Five corrections: G4 (title), G2 (two), F09 and F04.
- Editions to complete (E8).
- Candidate homes for every gap (E9), a third trial node (E10) and one term (E11).
- Thirteen missing items, four gap candidates (G9 since refuted) and two new types.
- The link model and the trial design.

**Changed in version 0.2.0.** The anchor of G4 is right (E2); G1 and G2 are restated (E3, E5); G8 is dated; G9 is refuted; G10 gains its replacement act; M2 names the ETSO editions. Details in `SATLAS-AUD-ARB-003` §8.

**Changed in version 0.4.0.** The authority ratified D-S1 to D-S8 on 2026-12-09 (§10); §6.3 states the key with the stable question ID, and a reference with a source and its edition.

**Changed in version 0.3.0.** §6.2, §6.5, §7.3 (A4), §9 and D-S4 follow the explicit inheritance accepted in `SATLAS-AUD-ARB-003` §5 and implemented in SToST v0.1 §1.3. M2 records ETSO-C179b. §11 records the public trail of DO-160H.

**Open.**
- T-77/24: any appeal (none found on 2026-12-08), and the entry into force of the replacement act, whose recital 51 and art. 2 disagree as read.
- ED-324 / ARP6983: publication status.
- The current revision of MSG-3.
- The edition of DO-326, and the letters of the RTCA counterparts.
- The status of the WG-80 SG-1 deliverable on couplings.
- The category of an aircraft battery under 2023/1542.
- Whether 2024/1781 applies to aircraft.
- Whether the CORSIA life-cycle assessment covers hydrogen and electricity.
- The terms of the 9102 transition.
- Whether ASTM F3239/F3239M-26a covers propulsion batteries.
- DO-160H: not published in the public trail read. RTCA expected publication in autumn 2026, and the motion to close its final review was on the agenda of the SC-135 meeting of 2026-08-31 to 2026-09-03. The second model cites an RTCA plan of 24 September giving March 2027; that plan was not seen here [S54, S55].
- The ISO 10007 link.
- The perimeter beyond crewed civil aviation (M13, D-S8).

## Sources

| ID | Source | URL | Note |
|---|---|---|---|
| S01 | Q-plus-A lifecycle README, revision I | https://github.com/AmedeoPelliccia/Q-plus-A/blob/4da4efdd4c93ce17c1077e63b512dda141aa0e87/02_LIFECYCLE_MODEL/README.md | Read in the local clone |
| S02 | FAA Annual Modal Research Plan FY2026–2027 | https://www.transportation.gov/sites/dot.gov/files/2026-09/AMRP%20FY2026-2027%20FAA.pdf | Read in full |
| S03 | ISO 10303-242:2025 | https://www.iso.org/standard/84300.html | — |
| S04 | NASA-STD-7009 | https://standards.nasa.gov/standard/nasa/nasa-std-7009 | — |
| S05 | ISO/IEC 30173:2023 | https://www.iso.org/standard/81442.html | — |
| S06 | SAE AS9102C-2023 (ANSI catalogue) | https://webstore.ansi.org/standards/sae/sae9102c2023 | — |
| S07 | BS EN 9102:2024 (ANSI catalogue) | https://webstore.ansi.org/standards/bsi/bsen91022024 | — |
| S08 | IAQG, 9102 summary of changes B to C | https://ma.iaqg.org/wp-content/uploads/2019/10/9102_Changes_07112023.pdf | — |
| S09 | FAA Hydrogen-Fueled Aircraft Safety and Certification Roadmap | https://www.faa.gov/aircraft/air_cert/step/disciplines/propulsion_systems/hydrogen-fueled_aircraft_roadmap | — |
| S10 | CORDIS, CONCERTO (101101999) | https://cordis.europa.eu/project/id/101101999 | — |
| S11 | Zenodo, certification gap analysis for hydrogen airplanes | https://zenodo.org/records/15055428 | — |
| S12 | Zenodo, regulatory gaps for hydrogen aircraft (MEA 2024) | https://zenodo.org/records/13880012 | — |
| S13 | EUROCAE WG-80 SG-1 | https://www.eurocae.net/working-group/wg-80-sg-1/ | — |
| S14 | SAE AIR8466 | https://saemobilus.sae.org/standards/air8466-hydrogen-fueling-stations-airports-gaseous-liquid-form | — |
| S15 | EASA SC E-19 and the MoC index | https://www.easa.europa.eu/en/document-library/product-certification-consultations/electrichybrid-propulsion-system | Stored copy 2026-10-21 |
| S16 | EASA MOC-EHPS.80 | https://www.easa.europa.eu/en/document-library/product-certification-consultations/safety-assessment | — |
| S17 | Implementing Reg. (EU) 2024/2493 | https://eur-lex.europa.eu/eli/reg_impl/2024/2493/oj/eng | — |
| S18 | EASA, ANCEN report | https://www.easa.europa.eu/en/newsroom-and-events/news/new-ancen-report-maps-key-knowledge-gaps-aviations-non-co2-climate-effects | — |
| S19 | MODEL-SI D-3.1 | https://www.easa.europa.eu/sites/default/files/dfu/model-si_-_d-3.1_-_report_on_the_main_changes_required_to_regulatory_materials_and_standards.pdf | — |
| S20 | Reg. (EU) 2023/1542, consolidated | https://eur-lex.europa.eu/eli/reg/2023/1542/2025-07-31/eng | — |
| S21 | EASA FAQ 140533 | https://www.easa.europa.eu/en/faq/140533 | Topic only |
| S22 | EASA AMC 20-42 (Easy Access Rules) | https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-acceptable-means?page=21 | — |
| S23 | EASA, ER-042 | https://www.easa.europa.eu/community/topics/er-042-discussions-related-aeronautical-information-system-security-aiss-standards-published | — |
| S24 | FAA, lithium batteries | https://www.faa.gov/aircraft/air_cert/design_approvals/dah/lithium_batteries | — |
| S25 | FAA AC 20-184A | https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC-20-184A.pdf | — |
| S26 | RTCA DO-311 (GlobalSpec catalogue) | https://standards.globalspec.com/std/10270501/RTCA%20DO-311 | Secondary |
| S27 | CMT Decision Document, thermal runaway for propulsion battery | https://www.easa.europa.eu/en/downloads/140391/en | Stored copy 2026-10-20 |
| S28 | EASA, IMRBPB | https://www.easa.europa.eu/en/node/15750 | — |
| S29 | SKYbrary, MSG-3 | https://skybrary.aero/articles/maintenance-steering-group-3-msg-3 | Secondary |
| S30 | ASTM D7566 | https://store.astm.org/standards/d7566 | — |
| S31 | ASTM D7566-24a | https://store.astm.org/d7566-24a.html | — |
| S32 | ISO 14687:2025 | https://www.iso.org/standard/82660.html | — |
| S33 | EASA AI Concept Paper Issue 2 | https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-concept-paper-issue-2 | — |
| S34 | EASA news on Issue 2 and RMT.0742 | https://www.easa.europa.eu/en/newsroom-and-events/news/easa-publishes-artificial-intelligence-concept-paper-issue-02-guidance | — |
| S35 | EASA slides on ED-324 / ARP6983 | https://www.easa.europa.eu/en/downloads/144162/en | — |
| S36 | Reg. (EU) 2024/1781, consolidated | https://eur-lex.europa.eu/eli/reg/2024/1781/2024-06-28/eng | — |
| S37 | European Parliament OEIL, final act summary | https://oeil.europarl.europa.eu/oeil/en/procedure-document-summary/pdf?id=1785880 | — |
| S38 | Delegated Reg. (EU) 2023/2485 | https://eur-lex.europa.eu/eli/reg_del/2023/2485/oj | — |
| S39 | EASA, EU taxonomy | https://easa.europa.eu/en/domains/environment/policy-support-and-research/eu-taxonomy-sustainable-activities | — |
| S40 | CURIA press release on T-77/24 | https://curia.europa.eu/site/jcms/p1_1000084694 | Stored copy 2026-10-29 |
| S41 | OJ C/2026/4179, notice of T-77/24 (copy on boe.es) | https://www.boe.es/doue/2026/4179/Z00001-00002.pdf | Stored copy |
| S42 | Jones Day on T-77/24 | https://www.jonesday.com/en/insights/2026/09/european-court-of-justice-rules-on-taxonomy-criteria | Secondary |
| S43 | General Court, T-449/24 | https://courthousenews.com/wp-content/uploads/2026/09/dryade-vzw-v-european-commission-gc-judgment.pdf | Copy of the judgment |
| S44 | EU, updated Q&A on Directive 2024/825 | https://transition-pathways.europa.eu/retail/news/updated-qa-directive-empowering-consumers-green-transition | — |
| S45 | Mayer Brown on Directive 2024/825 | https://www.mayerbrown.com/en/insights/publications/2026/10/the-eu-directive-on-empowering-consumers-for-the-green-transition-two-years-on-what-it-requires-and-where-the-member-states-stand | Secondary |
| S46 | C(2026) 8398 final, delegated regulation amending 2021/2139 | https://ec.europa.eu/finance/docs/level-2-measures/taxonomy-regulation-delegated-act-2026-8398_en.pdf | Stored copy 2026-12-04; added in 0.2.0 |
| S47 | European Commission, adoption of amended taxonomy criteria | https://finance.ec.europa.eu/news/commission-adopts-amended-criteria-simplify-eu-taxonomy-2026-11-26_en | Stored copy 2026-12-03; added in 0.2.0 |
| S48 | ISO 14687:2025, preview with Table 2 | https://cdn.standards.iteh.ai/sist-preview/82660/00a0f57031654e3d81cb3cf22366ed44/ISO-14687-2025.pdf | Stored copy 2026-12-08; added in 0.2.0 |
| S49 | EUROCAE, joint publication with SAE | https://www.eurocae.net/eurocae-and-sae-international-publish-first-global-guidelines-for-airport-hydrogen-fueling-stations/ | Added in 0.2.0 |
| S50 | EASA ETSO-C179a (CS-ETSO amendment 7) | https://www.easa.europa.eu/download/etso/ETSO-C179a_CS-ETSO_7.pdf | Added in 0.2.0 |
| S51 | ASTM F3239/F3239M-26a | https://store.astm.org/f3239_f3239m-26a.html | Catalogue page; added in 0.2.0 |
| S52 | RTCA, DO-160 | https://www.rtca.org/do-160/ | Added in 0.2.0 |
| S53 | EASA CS-ETSO Amendment 16, ETSO-C179b | https://www.easa.europa.eu/sites/default/files/dfu/CS-ETSO%20%20Amendment%2016.pdf | Page 235 of 365; added in 0.3.0 |
| S54 | RTCA, 2025 Year-in-Review | https://www.rtca.org/news/rtca-2025-year-in-review/ | Added in 0.3.0 |
| S55 | RTCA SC-135, agenda of the 98th meeting | https://www.rtca.org/wp-content/uploads/2026/07/135agn98_wg14_109.pdf | Added in 0.3.0 |

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-08 | First issue: audit of the screening v0.1 and the SToST link model, proposed for a trial |
| 0.2.0 | 2026-12-08 | Corrections from the arbitration of SToST v0.1 (`SATLAS-AUD-ARB-003` §8): the anchor of G4, G1, G2, G8, G9 refuted, the replacement act for G10, M2, §6.4 and §8 |
| 0.3.0 | 2026-12-08 | Explicit inheritance aligned (§6.2, §6.5, §7.3, §9, D-S4) as accepted in `SATLAS-AUD-ARB-003` §5; ETSO-C179b verified (M2); public trail of DO-160H (§11) |
| 0.4.0 | 2026-12-09 | D-S1–D-S8 ratified by the authority, with its positions (§10); §6.3 states the key as node, stage and stable question ID, and a reference as a decision with a source and its edition |
