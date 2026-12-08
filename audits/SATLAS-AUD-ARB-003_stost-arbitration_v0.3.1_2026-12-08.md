# SATLAS-AUD-ARB-003 — Arbitration of SToST v0.1 and v0.2

| Field | Value |
|---|---|
| Document ID | `SATLAS-AUD-ARB-003` |
| Version | 0.3.1 |
| Date | 2026-12-08 |
| Object | SToST, written by a second model at the request of the authority. **v0.1**: `SToST_v0.1.zip`, 30,126 bytes, sha256 `ad6096a6…02f0`. **v0.2**: `SToST_v0.2.zip`, 40,704 bytes, sha256 `b3cdab70…734a`. The v0.2 package holds the method `STOST-SPEC-001`, the binding `SATLAS-STOST-BND-001`, the test record `STOST-TEST-A6-001`, the registry, the views, the validator and the tests. It is filed byte for byte in [`studies/stost/`](../studies/stost/SATLAS-STOST-BND-001.md), except `STOST-SPEC-001`: at the authority's request, its version 0.2.1 adds a section 0 on what SToST is, with no rule changes |
| Base | `SATLAS-RVW-PRP-003` v0.3.0. S-ATLAS at `5246b89`, the revision the binding pins, and `main` at `234445e`. Q-plus-A lifecycle at `4da4efd` |
| Arbiter | Claude, author of PRP-003. **The arbiter is not neutral**: several of the checks arbitrated here correct its own text. The authority ratifies |
| Result | Both packages replicate. v0.2 implements C1–C11. C12–C14 stay open and two minor points are added (C15, C16). This is not a ratification |

> **Planes.** The sources re-checked in §2 are plane 1. SToST, its S-ATLAS binding and every request in §§5–7 are plane 2 and not ratified. No point is of plane 3.

> **Status codes**: **V** verified here; **V(c)** verified on a stored copy; **N** not verified here.

---

## 1. Verdict

**v0.2 replicates** in a clean folder:
- 24 of 24 tests pass;
- the views come out identical under four hash seeds and equal to the delivered file;
- the registry digest printed in the views matches the file;
- `--check-view` passes, `--plan` gives an empty diff, and `--apply` is idempotent and refuses a hand-written file;
- `--impact` covers its seven events, on four sources: four are still to review, on E02, E03, P05 and S04, and three are acknowledged.

**The binding stays pinned at `5246b89`.** Its 27 nodes match the tree there and also at `main` (`234445e`). The record STOST-TEST-A6-001 certifies the registry and the views by their digests, so re-pinning would change the bytes it certifies.

**Requests.** v0.2 implements C1–C11 (§5). C12–C14 stay open: they were raised after the candidate was written. Two minor points are added, C15 and C16.

**A6.** The record reports 3 of 3 scenarios for both versions, each read by a fresh reader. The digests of the two files given to the v0.2 reader match the filed files. The readings themselves were not repeated here.

**Lint.** The views write some link targets between angle brackets, a form CommonMark allows and T4 misread. The same PR fixes T4, and a broken link in that form is still caught.

## 2. Re-check of the findings

| Finding | Re-check here | Outcome |
|---|---|---|
| G9 | **V(c)**. In ISO 14687:2025, Table 2 (printed p. 4), Type II grade C covers aircraft and space-vehicle on-board propulsion and electrical energy. Type I grade C covers gaseous hydrogen for ground support, except PEM fuel cells [A01] | Refuted, and kept on record |
| G10 | **V**. Paragraph 185 of T-77/24 finds section 3.21 severable from sections 6.18 and 6.19, which cross-refer to its points (b) and (c). Paragraph 186 annuls 3.21 as a whole. The operative part contains no maintenance of effects [A15]. **V(c)**: C(2026) 8398 final amends Delegated Reg. (EU) 2021/2139 only and reintroduces 3.21 without the business-aviation exclusion. Its art. 2 gives application from 2028-01-01, while recital 51, as read, gives 2027-01-01 [A02]. No appeal was found on 2026-12-08 [A04] | Accepted. The mismatch is recorded as event `tax-text-dates` (C8) |
| G8 | **V**. ETSO-C179b (CS-ETSO Amendment 16, page 235 of 365) calls DO-311A of 2017-12-19 for batteries that power aircraft equipment, including emergency systems, and excludes reliance on Appendix C [A11]. **V(c)**: the CMT separates propulsion batteries from starter and system batteries [A05]. **V**: the catalogue page of F3239/F3239M-26a does not name batteries [A07] | Accepted. True on 2024-05-30; the current status is open |
| G2 | **V**. EUROCAE calls ER-034 and AIR8466 a joint guideline, announced on 2024-11-13 [A08] | Accepted |
| G4 | **V**. Fifteen pages precede printed p. 1, and the passage runs over printed pp. 16–17, which are PDF pp. 31–32 [A09] | Accepted; split into G4a and G4b |
| G1 | **N**. The Clean Aviation PDF failed from here; the second model read p. 42 | Accepted on the second model's reading |
| DO-160 | **V(c)**. RTCA Paper No. 172-26/PMC-2854 of 2026-09-24 sets the DO-160H FRAC for November 2026 and expected publication for March 2027, marked as a six-month delay [A14] | Recorded as event `do160h-schedule` (C5) |
| IGOM | **V(c)**. The IATA catalogue page announces the 15th edition for 2027 [A16]. The release of 2026-09-07 that the event cites names the AHM, not IGOM [A17] | Recorded with successor `ramp15` (C6); the evidence needs C15 |
| Subjects | **V**. In the pinned `000-050`, the row "Below" assigns the unit or component level, the ATA subject, to the programme, with the S1000D assembly code [A18] | The binding's C7 is supported |

## 3. Replication of v0.1

| Check | Result |
|---|---|
| Integrity | 30,126 bytes, `ad6096a6…02f0`. The specification and the views match the files received before |
| Tests | 16 of 16 pass, on Python 3.13.18 and PyYAML 6.0.3 |
| Determinism | Views identical under seeds 0, 41, 983 and 424242, and equal to the delivered file |
| Plan and apply | Empty diff; idempotent; a hand-written file is refused and left untouched |
| Impact | `tax-later-act` flags E02 |
| Binding | All 22 nodes match the tree at `5246b89` |
| Mutations | 12 of 12 behave as described. Three show limits: planned dates cannot be recorded, the free text is not checked, and links on index nodes are accepted |

## 4. Replication of v0.2

The code was read before it was run. It makes no network calls. The validator writes only to an `--apply` target that carries the view marker of its binding, and the tests write only in temporary folders.

| Check | Result |
|---|---|
| Integrity | 40,704 bytes, `b3cdab70…734a`; seven entries, no unsafe paths |
| Validation | `OK 18 sources, 17 links, 6 gaps, 7 events, 3 trial nodes` |
| Tests | 24 of 24 pass. The runner uses `-I`, with the package folder appended at the end of `sys.path` |
| Determinism | `--view` under seeds 0, 41, 983 and 424242 gives four identical outputs, equal to the delivered views (`67788423…`) |
| Registry digest | The views print the SHA-256 of the registry bytes, and it matches |
| Plan and apply | `--check-view` passes and `--plan` gives an empty diff. `--apply` writes once, then reports the view current. A hand-written file is refused and left untouched |
| Impact | `tax-later-act` → E02; `tax-text-dates` → E03; `do160h-schedule` → P05; `igom15-release` → S04; each REVIEW |
| Binding | All 27 nodes match the tree at `5246b89` and at `234445e`: path, title and parent |
| Counts | 17 links, 15 questions, 15 decisions in the projection of the three trial nodes |
| A6 inputs | The views and registry given to the v0.2 reader match the filed files: `67788423…` and `c5c349f3…` |

The script `audit_stost_v02.py` makes each change below on a copy of the registry and runs the validator:

| Change to the registry | Got |
|---|---|
| Owner outside the role vocabulary | Rejected |
| Reader outside the role vocabulary | Rejected |
| Reader written on a link (it belongs to the question) | Rejected |
| Method and binding with the same ID | Rejected |
| Nine-digit node in this binding | Rejected |
| Successor equal to its source | Rejected |
| Related link to an unknown key | Rejected |
| Event dated after the snapshot | Rejected: **a planned date still cannot be recorded** (C13) |
| Passed target recorded as `schedule_review` | Accepted |
| Programme name in free text | Accepted: **the free text is not checked** (C14) |
| Direct link on a navigation node | Accepted: **no role rule** (C12, C14) |

## 5. Requests and their status in v0.2

| # | Request | Weight | Status in v0.2 |
|---|---|---|---|
| C1 | Document IDs | Required | **Done.** `STOST-SPEC-001`, `SATLAS-STOST-BND-001`, `STOST-TEST-A6-001`. The views carry the binding ID and version, the method, the snapshot and the registry digest |
| C2 | One decision, one reader | Required | **Done.** E07 moves to `corsia-method-boundary`, the reader sits on the question, and there are 15 decisions |
| C3 | KNOT and KNU by S-ATLAS chapter | Required | **Done** (binding §1) |
| C4 | Split G4 | Required | **Done.** G4a covers `074` and `024-360`; G4b covers `024-700`, `020-800` and `079`. Both are kept only in the registry |
| C5 | DO-160H trail | Recommended | **Done.** Event `do160h-schedule` |
| C6 | IGOM edition 15 | Recommended | **Done**, with successor `ramp15`. See C15 |
| C7 | Subjects | Minor | **Done.** The node pattern stops at subdivision; the claim is verified in `000-050` |
| C8 | Recital 51 against art. 2 | Recommended | **Done.** Event `tax-text-dates`; E03 is under review |
| C9 | "Function" | Recommended | **Done** (method §1) |
| C10 | Language | Decision | English, as the authority decided on 2026-12-08 |
| C11 | Controlled roles | Recommended | **Done.** Role vocabulary in the binding; readers on questions, owners on links; the validator checks membership |
| — | Gap on S02 | — | **Done.** S02 carries G2 |
| C12 | `navigation` is a role in PRP-002 v0.2.0, not a profile | Recommended | **Open**: 24 of the 27 nodes carry it as a profile |
| C13 | Dates | Recommended | **Open in part.** DO-160H uses `schedule_review`, but the passed target of 2026-09-30 on `work-lh2` has no event, so `--impact` cannot flag S02. Planned dates cannot be recorded |
| C14 | Free-text deny-list and role rule | Recommended | **Open** |
| C15 | Evidence of `igom15-release` | Minor, new | The cited release names the AHM, not IGOM; edition 15 appears on the catalogue page, which carries no date. Cite the catalogue page with its check date, or record two facts |
| C16 | Type of `tax-text-dates` | Minor, new | The reviewer's own comparison is typed `notice`. The method separates a reviewer's observation from an authority's notice, so the vocabulary needs a type such as `observation` |

## 6. "Which function of the battery"

v0.2 states the rule in method §1, which closes C9:
- the function is the node;
- the chemistry restricts the declared scope of the source;
- the credit sought is the decision.

## 7. Deviations from PRP-003, accepted

| Topic | PRP-003 v0.1.0 | SToST | Position |
|---|---|---|---|
| Inheritance | Implicit | Explicit opt-in, with a profile filter and restrictions carried down the branch | Accepted. PRP-003 v0.3.0 is aligned; binding §2 refers to v0.2.0, which was not |
| Defaults by profile | Profiles set stages | Profiles suggest; a row needs a decision, evidence and an owner | Accepted |
| Applicability | Decided downstream | Also: binding law applies by its own scope | Accepted |
| Gap record | Two new types | Also: refuted findings are kept, and a disconfirming search is required | Accepted |
| Link identity | Node × stage × decision | Also: the edition of the source | Accepted |

## 8. Not verified here

- The A6 readings themselves. Only the record and the digests of its inputs were checked.
- The Clean Aviation sheet on CONCERTO.

## 9. Conditions before ratification

This is the arbiter's position; the authority decides.

| Condition | Status |
|---|---|
| C1–C4 | Done and verified |
| Replication | Done for v0.1 and v0.2 |
| A6 | Reported 3 of 3 for both versions; the record is filed |
| Decisions | Reserved to the authority: D-S1–D-S8, D1–D7 of PRP-002, and the final home (D-S7). C12–C16 belong to the next version and do not block a trial kept in `studies/` |

## 10. Corrections carried into PRP-003

| Version | Correction |
|---|---|
| 0.2.0 | The G4 anchor is right; G2 is a joint guideline; G1 has both lists; M2 gives the ETSO editions; G8 is dated; G9 is refuted; G10 gains its replacement act; the §6.4 example and the §8 YAML are updated |
| 0.3.0 | Explicit inheritance in §6.2, §6.5, §7.3, §9 and D-S4; ETSO-C179b verified; the public trail of DO-160H |

## Sources

| ID | Source | URL | Note |
|---|---|---|---|
| A01 | ISO 14687:2025, preview with Table 2 | https://cdn.standards.iteh.ai/sist-preview/82660/00a0f57031654e3d81cb3cf22366ed44/ISO-14687-2025.pdf | Stored copy 2026-12-08 |
| A02 | C(2026) 8398 final | https://ec.europa.eu/finance/docs/level-2-measures/taxonomy-regulation-delegated-act-2026-8398_en.pdf | Stored copy 2026-12-04 |
| A03 | European Commission, adoption of amended taxonomy criteria | https://finance.ec.europa.eu/news/commission-adopts-amended-criteria-simplify-eu-taxonomy-2026-11-26_en | Stored copy 2026-12-03 |
| A04 | CURIA press release on T-77/24, and a search of case databases and the press | https://curia.europa.eu/site/jcms/p1_1000084694 | No appeal found |
| A05 | CMT Decision Document, thermal runaway for propulsion battery | https://www.easa.europa.eu/en/downloads/140391/en | Stored copy 2026-10-20 |
| A06 | EASA ETSO-C179a (CS-ETSO amendment 7) | https://www.easa.europa.eu/download/etso/ETSO-C179a_CS-ETSO_7.pdf | — |
| A07 | ASTM F3239/F3239M-26a | https://store.astm.org/f3239_f3239m-26a.html | Catalogue page |
| A08 | EUROCAE, joint publication with SAE | https://www.eurocae.net/eurocae-and-sae-international-publish-first-global-guidelines-for-airport-hydrogen-fueling-stations/ | — |
| A09 | FAA Annual Modal Research Plan FY2026–2027 | https://www.transportation.gov/sites/dot.gov/files/2026-09/AMRP%20FY2026-2027%20FAA.pdf | — |
| A10 | RTCA, DO-160 | https://www.rtca.org/do-160/ | — |
| A11 | EASA CS-ETSO Amendment 16, ETSO-C179b | https://www.easa.europa.eu/sites/default/files/dfu/CS-ETSO%20%20Amendment%2016.pdf | Page 235 of 365 |
| A12 | RTCA, 2025 Year-in-Review | https://www.rtca.org/news/rtca-2025-year-in-review/ | — |
| A13 | RTCA SC-135, agenda of the 98th meeting | https://www.rtca.org/wp-content/uploads/2026/07/135agn98_wg14_109.pdf | — |
| A14 | RTCA SC-135, terms of reference approved 2026-09-24 | https://www.rtca.org/wp-content/uploads/2026/09/SC-135-TOR-Approved-2026-09-24.pdf | Stored copy 2026-12-08; p. 2 |
| A15 | General Court, judgment in T-77/24 | https://juris.curia.europa.eu/juris/document/document.jsf?docid=312830&doclang=EN | Paragraphs 185–186 and the operative part |
| A16 | IATA, Ground Operations Manual | https://www.iata.org/en/publications/manuals/iata-ground-operations-manual/ | Stored copy 2026-10-27 |
| A17 | IATA, release of 2026-09-07 | https://www.iata.org/en/pressroom/2026-releases/09-07-iata-releases-2027-cargo-ground-operations-manuals/ | — |
| A18 | S-ATLAS `000-050` at `5246b89` | https://github.com/AmedeoPelliccia/S-ATLAS/blob/5246b891c6e7367fe83a1c7177d5f29faecd2edf/000-009_General-Information-and-Service/000_General/000-000_General-Introduction/000-050_Numbering-and-Structure-Orientation/README.md | Row "Below" |

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-08 | First issue: arbitration of the SToST v0.1 specification and views |
| 0.2.0 | 2026-12-08 | Replication of the v0.1 package; C2, C4, C5, C6 and C8 confirmed by the registry; C12–C14 added |
| 0.3.1 | 2026-12-08 | Records `STOST-SPEC-001` 0.2.1: section 0 added at the authority's request, no rule changes. Corrects §1: the v0.2 registry has seven events, not four; four of them are still to review |
| 0.3.0 | 2026-12-08 | Replication of v0.2; C1–C11 verified as done; C15 and C16 added; G10 §§185–186, the DO-160H schedule, the IGOM edition and the subject level verified. Filed with the package in the repository |
