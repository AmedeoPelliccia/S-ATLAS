# SATLAS-RES-BAND-001 — Wave W1: sources common to the whole band

| Field | Value |
|---|---|
| Document ID | `SATLAS-RES-BAND-001` |
| Version | 0.2.0 |
| Date | 2026-12-09 |
| Author | Claude, for wave W1 of the README plan approved by the architecture authority on 2026-12-08 |
| Base | S-ATLAS at `5246b89`, the binding pin, and `main` at `234445e`. SToST method `STOST-SPEC-001` 0.2.1. Binding `SATLAS-STOST-BND-001` 0.4.0. Lifecycle: Q-plus-A `02_LIFECYCLE_MODEL/README.md` at `4da4efd` |
| Register | [`stost_band.yaml`](stost_band.yaml), with generated views in [`stost_band_views.md`](stost_band_views.md) |
| Status | Research record for audit. Nothing here is ratified |

> **Planes.** Plane 1: each source, its edition and status as read on 2026-12-08, and what its publisher or authority states. Plane 2: the selection rule, the twenty questions, the roles, the profile filters and the wording of the findings; these are proposals. Plane 3: none.

---

## 1. Summary

The band register holds the sources that give the same answer, at a given stage, for every node of a profile. A chapter research reuses them and looks only for the sources specific to its own functions.

- **Register:** 27 sources, 20 questions, 27 references at the root `S-ATLAS`, 3 findings and 2 events. The validator accepts it, and the views are identical under four hash seeds. The root README shows the 27 references in its section "Common sources by stage", a block generated from the register (binding §6).
- **Status of the sources:** 19 verified on the publisher's or authority's page, 3 on a stored copy, 4 partly verified, 1 carried from the pilot register (§3).
- **Inheritance:** every reference is opt-in and filtered by profile, so index and governance nodes below the root receive none. The trial nodes receive 25 candidates at `028-110` and `032-310` (system) and 19 at `032-110` (structure).
- **Findings:**
  - G11: industry revision B of the development-assurance guidelines is ahead of the FAA's recognition.
  - G12: no product-specific ecodesign requirement for aircraft was found; whether one reaches aircraft parts is open.
  - G13: EASA states that the EU has no regulation specific to aircraft at end of life.
- **Open reviews:** two events are not yet reviewed:
  - SAE's clarification notice to ARP4754B;
  - the applicability of Amendment 2 to ICAO Annex 19.
- **Binding:** the register needs `SATLAS-STOST-BND-001` 0.4.0, which adds thirteen class-level roles, the profiles of PRP-002 and the README projection (§7).

## 2. Method

### 2.1 What counts as common

A source is common when, at a given stage, it gives the same answer for every node of a profile. That covers two kinds:
- **process sources**, which say how to perform an activity;
- **frame sources**, which set the legal or authority frame of a decision.

Product-class sources depend on what the node is, so they stay in chapter research.

Certification specifications by category are not common: CS-23, CS-25, CS-27, CS-29, SC-VTOL and 14 CFR Parts 23, 25, 27 and 29. The category of aircraft is a programme choice, and range `090–099` holds the architecture classes. These sources enter through `091`–`097` and the chapter researches (§4).

### 2.2 Questions and stages

Twenty decisions, each with one reader role, cover nine of the fourteen stages:

| Stage | Decisions |
|---|---|
| `LC-A` | life-cycle processes, requirements engineering, information architecture, LCA boundary |
| `LC-B` | development assurance, safety assessment plan |
| `LC-C` | configuration control, product data exchange, circular design |
| `LC-D` | model credibility |
| `LC-J` | certification frame, safety assessment evidence, scheduled maintenance, environmental certification |
| `LC-K` | production approval, first article |
| `LC-L` | operations frame, safety management |
| `LC-M` | continuing airworthiness |
| `LC-N` | end of life |

No common source was retained for five stages:
- `LC-E`, `LC-F`, `LC-H` and `LC-I` depend on the product;
- `LC-G` has a candidate, ISO/IEC 17025, whose revision status was not determined (§4).

### 2.3 Inheritance

Every reference sits at the root, sets `descendants: true` and carries a profile filter.

| Filter | References |
|---|---|
| Every product profile (all but governance and navigation) | B01, B12–B14 |
| System, structure, function, interface, architecture class | B02 |
| System, structure, function, interface, activity, information | B22, B23 |
| System, function, interface | B03–B07 |
| System, structure, interface, information | B08, B09 |
| System, structure, interface | B15, B16 |
| System, structure, interface, activity | B20 |
| System, function, interface, activity, information | B18 |
| System, structure, function, interface, activity | B19 |
| System, structure, function | B11 |
| System, structure | B10, B17, B21, B26, B27 |
| Architecture class | B24 |
| Information | B25 |

A structure node receives no development-assurance or safety-assessment reference. ARP4761A addresses aircraft, systems and equipment. Structural failure is governed by the structural requirements of the certification basis. This is a plane-2 choice, listed for the authority (§8). Structure nodes do receive B19, because their in-service occurrences also flow into a safety management system (review of pull request 5).

### 2.4 Verification

Each source was checked on 2026-12-08 on the publisher's or authority's page, usually through the excerpt returned by the search tool or a direct fetch.

| Code | Meaning |
|---|---|
| V | verified here, on the page named |
| V(c) | verified on a stored copy, whose date is given where known |
| P | partly verified |
| C | carried from an earlier check and not repeated |
| N | not verified |

The register's `access` field records what was actually read: catalogue scope, excerpt or official text. No clause of any source was read. Secondary sources are cited only as leads, and they never stand alone as evidence of an edition or a status.

### 2.5 Refutation

Each finding records the searches that could have disproved it (§5).

## 3. The sources

| Key | Source and edition | St. | Kind | Stage · decision | Note |
|---|---|---|---|---|---|
| `iso15288` | ISO/IEC/IEEE 15288:2023, edition 2 | V | process | `LC-A` life-cycle processes | — |
| `iso29148` | ISO/IEC/IEEE 29148:2018, edition 2, confirmed in 2024 | V | process | `LC-A` requirements | Edition 3 is at DIS stage |
| `s1000d` | S1000D, Issue 6 | V | process | `LC-A` information architecture | No later issue found (§8) |
| `ispec2200` | ATA iSpec 2200, Revision 2025.1 | V | process | `LC-A` information architecture | S-ATLAS codes are not ATA chapters |
| `lca` | ISO 14040:2006, base edition | C | process | `LC-A` LCA boundary | Carried from the pilot register |
| `arp4754b` | SAE ARP4754B / EUROCAE ED-79B, 2023-12-20 | V | process | `LC-B` development assurance | Event `air4757` |
| `ac20-174` | FAA AC 20-174, 2011-09-30 | V | frame | `LC-B` development assurance | Recognises revision A (G11) |
| `cm-dasa-002` | EASA CM-DASA-002 Issue 01, 2024-12-17 | V | frame | `LC-B` development assurance | Guidance on ED-79B (G11) |
| `arp4761a` | SAE ARP4761A / EUROCAE ED-135, 2023-12-20 | V | process | `LC-B` safety assessment plan; `LC-J` safety assessment evidence | Not in-service, not security |
| `iso10007` | ISO 10007:2017, edition 3, corrected 2019-07 | V | process | `LC-C` configuration control | Edition 4 at WD stage |
| `eia649c` | SAE EIA-649C, 2019-02-07 | V | process | `LC-C` configuration control | — |
| `step242` | ISO 10303-242:2025, edition 4 | V(c) | process | `LC-C` product data exchange | — |
| `espr` | Regulation (EU) 2024/1781 | V | frame | `LC-C` circular design | G12 |
| `nasa7009` | NASA-STD-7009B with Change 1 | V(c) | process | `LC-D` model credibility | The NASA page shows conflicting dates; stored copy of 2026-11-28 |
| `eu-basic` | Regulation (EU) 2018/1139, consolidated 2026-08-02 | V | frame | `LC-J` certification frame | — |
| `part21-eu` | Regulation (EU) No 748/2012, EASA Easy Access Rules of November 2025 | V | frame | `LC-J` certification frame; `LC-K` production approval | Delegated Regulation (EU) 2026/56 came later |
| `part21-us` | 14 CFR Part 21, eCFR | P | frame | `LC-J` certification frame | The page read was up to date as of 6/16/2026 |
| `msg3` | A4A MSG-3, Revision 2022.1 | P | process | `LC-J` scheduled maintenance | Read from an EASA IMRBPB paper; Revision 2025 announced |
| `annex16-3` | ICAO Annex 16, Volume III, Second Edition, August 2026 | P | frame | `LC-J` environmental certification | Two ICAO store listings disagree; the newer shows this edition |
| `as9100` | SAE AS9100D / EN 9100:2018 / JIS Q 9100:2016 | V | process | `LC-K` production approval | IA9100 announced, not verified |
| `as9102` | SAE AS9102C / EN 9102:2024 | P | process | `LC-K` first article | Transition terms not checked |
| `airops` | Regulation (EU) No 965/2012, consolidated 2026-02-22 | V | frame | `LC-L` operations frame | — |
| `annex19` | ICAO Annex 19, second edition, with Amendment 2 | V | frame | `LC-L` safety management | Event `annex19-amdt2` |
| `caw` | Regulation (EU) No 1321/2014, EASA Easy Access Rules of 2025-09-10 | V | frame | `LC-M` continuing airworthiness | Regulation (EU) 2025/111 not yet incorporated |
| `afra` | AFRA Best Management Practice, Revision 5.2, effective 2026-01-01 | V | process | `LC-N` end of life | G13 |
| `espr-plan` | COM(2025) 187 final, 2025-04-16 | V(c) | frame | Finding G12 only | Stored copy of 2026-10-29 |
| `easa-eol` | EASA, *Sustainability in the end-of-life phase of aircraft* | V | frame | Finding G13 only | — |

## 4. Left out, and where each goes

| Source or family | Why it is not in the band register | Where it goes |
|---|---|---|
| CS-23, CS-25, CS-27, CS-29, SC-VTOL; 14 CFR Parts 23, 25, 27, 29 | Category frames; the class is a programme choice | `091`–`097` and the chapter researches |
| DO-178C/ED-12C with AC 20-115D; DO-254/ED-80 with AC 20-152A; DO-160G | They depend on the node: airborne software, electronic hardware, installed equipment | Chapter researches. DO-160G is already in the pilot register |
| AMC 20-42 with DO-326A/ED-202A and companions | Pertinent only where the node has networked systems, and partly in band CYB `800–899` | Chapter researches |
| ISO/IEC 17025:2017 | `LC-G` candidate; its revision status was not determined | Re-check before adding |
| ICAO Annexes 6 and 8 | Implemented through the EU and US frames recorded | Add when a chapter needs the SARP itself |
| ICAO Annex 16, Volumes I and II; CS-36, CS-34, CS-CO2 | Not checked in W1 | Next band revision |
| ISO 14044:2006 and the amendments of ISO 14040 | Not re-checked (PRP-003, F15) | Next band revision |
| S-Series ILS specifications (SX000i, S3000L, S4000P, S5000F, S6000T) | Only the 2021 block release was seen, on s2000m.org | Chapters `001`–`005` |
| Waste Framework Directive 2008/98/EC | EASA names it; not catalogued | With G13 |

## 5. Findings

### G11 · Edition recognition · open

**Finding.**
- SAE and EUROCAE published revision B of the development guidelines on 2023-12-20.
- FAA AC 20-174, still active, recognises revision A of 2010.
- EASA CM-DASA-002, issued on 2024-12-17, gives guidance on a structured approach "as detailed in ED-79B/ARP 4754B". A certification memorandum is guidance, not an acceptable means of compliance.

**Searches that could have refuted it** (search log below).
- The FAA AC listing shows AC 20-174 with status active, issued 2011-09-30, and no later revision was found.
- EASA documents show a CS-25 Amendment 28 item titled "Amendment of AMC 25.1309 – Development assurance and AMC 20 references". Its content was not read, so whether that AMC cites ED-79B stays open.
- A vendor page states that the FAA's 2026 Transport Airplane Issues List says that AC 20-174 "addresses required aspects of ARP4754B". That was not verified on an FAA page.

**Closure.** An FAA or EASA acceptable means or advisory circular that cites revision B, or an authority statement that revision A remains the baseline.

### G12 · Regulatory question · open

**Finding.** The ecodesign framework, Regulation (EU) 2024/1781, creates obligations only through product-specific delegated acts. The working plan for 2025–2030 lists:
- final products: textiles, furniture, tyres and mattresses;
- intermediate products: iron, steel and aluminium;
- horizontal measures;
- sixteen energy-related products.

**Searches that could have refuted it** (search log below). The working-plan text read on a stored copy mentions neither aircraft nor aviation nor aircraft parts. The exclusions read for PRP-003 (M8) concern vehicles under Regulations 167/2013, 168/2013 and 2018/858, and aircraft are not named there. The delegated acts themselves were not searched; that legal review is what G12 asks for.

**Closure.** A delegated act or working-plan entry that covers aircraft or their parts, or an authoritative statement that excludes them.

### G13 · Regulatory question · open

**Finding.**
- EASA states that road vehicles have specific EU end-of-life directives while aircraft have no specific regulation.
- An aircraft at end of life falls under the general waste legislation for its materials, including the Waste Framework Directive.
- Industry practice is the AFRA guidance, Revision 5.2, effective 2026-01-01.

**Searches that could have refuted it** (search log below).
- The Commission's page on the new end-of-life vehicles regulation shows it in force from 2026-08-13 and applicable from 2028-09-01, for vehicles.
- A LIFE project of 2005 on aircraft end of life states that the vehicle rules are not aircraft specific.
- These searches found no aircraft-specific instrument. EUR-Lex and ICAO were not searched directly, so the finding rests on the EASA statement and the searches of the log.

**Closure.** An aircraft-specific end-of-life instrument, or an authority position that general waste law and industry practice suffice.

### Search log

All searches ran on 2026-12-08 with the search and fetch tools of the session. A result is what the tool returned, not a full reading of the page.

| # | Finding | Query or page | Result |
|---|---|---|---|
| 1 | G11 | Search: `FAA advisory circular recognizes ARP4754B development assurance AC 20-174` | FAA page: AC 20-174 active, issued 2011-09-30, recognises ARP4754A. A vendor page cites the FAA's 2026 issues list; not verified |
| 2 | G11 | Search: `EASA AMC 25.1309 ED-79B ARP4754B CS-25 amendment` | EASA document of CS-25 Amendment 28 with an item amending AMC 25.1309 on development assurance; its content was not read |
| 3 | G11 | Search: `EASA CS-25 Amendment 29 large aeroplanes ED Decision` | CS-25 Amendment 28 is ED Decision 2023/021/R; a later amendment was not confirmed |
| 4 | G11 | Search: `EASA CM-DASA-002 certification memorandum development assurance ED-79B` | CM-DASA-002 Issue 01 of 2024-12-17 and its consultation page |
| 5 | G11 | Search: `SAE ARP4754B EUROCAE ED-79B published` | Joint publication on 2023-12-20; AIR4757 listed on SAE MOBILUS |
| 6 | G11 | Fetch: SAE MOBILUS page of AIR4757 | Information report, issue date shown as 6/11/2026 |
| 7 | G12 | Search: `Ecodesign for Sustainable Products Regulation working plan 2025-2030 priority products list` | Priorities of COM(2025) 187 |
| 8 | G12 | Fetch: Council document ST 8225/25, stored copy of 2026-10-29 | No mention of aircraft, aviation or aircraft parts |
| 9 | G13 | Search: `aircraft end-of-life regulation EU no specific legislation end-of-life vehicles directive does not cover aircraft` | EASA page: no specific regulation for aircraft. Commission page on the end-of-life vehicles regulation. LIFE project PAMELA |
| 10 | G13 | Search: `AFRA Best Management Practice aircraft disassembly recycling version` | AFRA guidance, revision 5.2, effective 2026-01-01 |
| 11 | S1000D | Search: `S1000D Issue 7.0 release date` | s-series.org gives Issue 6 as the latest released issue; no page announces a later issue |
| 12 | S1000D | Fetch: users.s1000d.org, stored copy of unknown date | Issue 6 listed as the latest |

Not searched: EUR-Lex and ICAO directly, for G12 and G13; the catalogues of standards bodies, because G12 and G13 are regulatory questions.

## 6. Events

| Event | Source | Date | Type | Effect |
|---|---|---|---|---|
| `air4757` | ARP4754B | 2026-06-11 | related_act | SAE issued AIR4757, *ARP4754B Clarification Notice*, to be used with ARP4754B/ED-79B. It opens a review on B03 at the root and at the two system trial nodes |
| `annex19-amdt2` | Annex 19 | 2026-11-26 | application | Amendment 2 became applicable. It opens a review on B19 at the root and at the two system trial nodes |

Both reviews stay open, because the texts were not read. `--impact` lists them.

## 7. Binding extension

The register embeds `SATLAS-STOST-BND-001` at 0.4.0. The pilot register stays at 0.2.0, valid and unchanged.

| Change | Content |
|---|---|
| Profiles | The eight profiles of PRP-002 v0.2.0. `navigation` stays as the profile of index nodes until C12 is decided, because the validator requires one profile per node. It is a register value, not a README field |
| Roles | Thirteen class-level roles for process and frame decisions. All thirty roles of 0.2.0 are kept with the same IDs and labels |
| Nodes | Eleven nodes: the root, ranges `020-029` and `030-039`, the lineage of `028-110`, and the lineages of `032-110` and `032-310`. They resolve identically at `5246b89` and at `main` (`234445e`) |
| Trial nodes | The root `S-ATLAS`, whose README carries the common sources, and `028-110` (system), `032-110` (structure) and `032-310` (system). The profiles of the last three are working assumptions for the view; W2 assigns profiles under PRP-002 |

## 8. Points for the authority

- **S1000D.** s-series.org gives Issue 6 as the latest released issue. The S1000D user site lists no later issue, and a search found none. If a later issue has been released, its source and date are needed. It would get a key of its own and a publication event.
- **Profile filters.** Under the filters of §2.3, structure nodes inherit neither ARP4754B nor ARP4761A references; since 0.2.0 they inherit B19 on safety management. Confirm, or name the structural nodes that need them.
- **READMEs.** A system leaf receives 25 candidates. Repeating them in every lifecycle table would drown the node's own rows. They appear once, in the root README, section "Common sources by stage". A node README summarises them in one line of its generated block (binding §6).
- **Binding 0.4.0.** The new roles, the profiles and the README projection are working positions for ratification.

## 9. What W2 receives

| Trial node | Profile | Candidates | Not inherited |
|---|---|---|---|
| `028-110` | system | 25 | B24 (architecture class), B25 (information) |
| `032-310` | system | 25 | B24, B25 |
| `032-110` | structure | 19 | B03–B07, B18, B24, B25 |

For each candidate, W2 records an override: keep, narrow or suppress. Then it adds the chapter's own references.

## 10. What changed and what stays open

**Changed in 0.2.0.** The review of pull request 5 is arbitrated in SATLAS-AUD-ARB-004: B19 reaches structure nodes, B26 and G12 no longer read as settled, a search log backs G11–G13, and C18 records the missing verification status. The root joins the trial nodes, and its README carries the common sources (binding 0.4.0).

**Open.**
- The three findings and the two event reviews.
- The out-of-scope list of §4.
- Partial checks:
  - MSG-3 revision;
  - IA9100;
  - the date of the eCFR page;
  - the two store listings of Annex 16, Volume III;
  - the AS9102C transition.
- SToST requests C12, `navigation` as a profile, and C18, a verification status in the source records.
- Ratification of everything here.

## Sources

The register gives the URL of each source. Pages read only for the refutation searches of §5:

| Page | URL |
|---|---|
| European Commission, end-of-life vehicles | https://environment.ec.europa.eu/waste/elv/ |
| LIFE project PAMELA (2005) | https://webgate.ec.europa.eu/life/publicWebsite/project/LIFE05-ENV-F-000059/process-for-advanced-management-of-end-of-life-of-aircraft |
| EASA, CS-25 Amendment 28 | https://www.easa.europa.eu/document-library/agency-decisions/ed-decision-2023021r |
| Jama Software on ARP4754B (secondary) | https://www.jamasoftware.com/requirements-management-guide/aerospace-and-defense/arp4754b/ |
| EUROCAE, publication of ED-79B and ED-135 | https://www.eurocae.net/?p=19866 |
| S1000D user site | https://users.s1000d.org/ |

## Revisions

| Version | Date | Change |
|---|---|---|
| 0.2.0 | 2026-12-09 | Review of pull request 5 arbitrated (SATLAS-AUD-ARB-004); search log; README projection of the root |
| 0.1.0 | 2026-12-08 | First issue, for audit |
