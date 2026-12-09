# SATLAS-AUD-ARB-005 — Wave W1: arbitration of the re-audit of pull request 5

| Field | Value |
|---|---|
| Document ID | `SATLAS-AUD-ARB-005` |
| Version | 0.1.0 |
| Date | 2026-12-09 |
| Author | Claude, arbitrating and executing |
| Object | Re-audit of pull request 5 by another model, report `Ri-audit-S-ATLAS-PR5-4271877` v1.0 of 2026-12-09 on head `4271877`, relayed by the authority. It asks for changes before merge: four reproduced findings, a navigation point on `028-130`, five source checks and a note on ISO/IEC 17025 |
| Status | Arbitration. Nothing here is ratified |

> **Planes.** The verdicts, the fixes and the review order are plane 2. The facts behind the source verdicts are recorded with their sources in [SATLAS-RES-BAND-001](https://github.com/AmedeoPelliccia/S-ATLAS/blob/e8e2f6e23c58c175aa4688096185155fd1ca1a49/studies/research/band/SATLAS-RES-BAND-001_common-sources_v0.3.0_2026-12-09.md) 0.3.0 and in the [band register](https://github.com/AmedeoPelliccia/S-ATLAS/blob/e8e2f6e23c58c175aa4688096185155fd1ca1a49/studies/research/band/stost_band.yaml).

---

## 1. Method

No claim of the report was taken on trust. Before any change, a script exported `4271877` into temporary folders and repeated the auditor's four tests; every observation matched the report, digests included (§2). Each source claim was then read at the source (§3). After the fixes, the same script run on head `0607c6b` shows each finding refused or repaired.

ARB-004 had upheld comment 7 of the earlier review, "an inherited reference can be kept over an unacknowledged event", in the text of the brief only. The checker did not enforce it, and finding 2 is the consequence. That was my error.

## 2. Verdicts on the findings

| # | Finding | At `4271877` | Verdict | Fix | At `0607c6b` | Commits |
|---|---|---|---|---|---|---|
| 1 | `--apply` writes a view from the wrong register: the first line is the same, because both registers share the binding ID | Reproduced: band register on a copy of the pilot view gives `OK updated`, digest `67788423a8af` to `6d176e26a01d`; the reverse also succeeds | Upheld | An existing view is replaced only when its header names the same register file, for `--apply` and `--plan`. Lint T9 refuses two registers with the same file name | Both crossings exit 1 with "target is the view of register …", the file unchanged | `7826fa4`, `586a767` |
| 2 | A child can acknowledge an event still open at the root; a later check at the root then validates an older local check | Reproduced: validator, `--check-project` and lint pass; the README shows "B19 kept" and one reference reviewed while `--impact` shows REVIEW; with the root acknowledging, the row of `032-110` turns SEEN on a local check of 1 December | Upheld | The validator refuses an override that acknowledges an event before the record above it on the branch. An override whose check is older than the check above it no longer counts. The README block lists the open reviews of inherited rows and marks the override `review open` | First case refused by the validator. Second case: REVIEW in `--impact`, `kept · review open` and an open line in the README | `7826fa4` |
| 3 | T9 can pass without comparing the required block | Reproduced: with the root block removed, `--check-project` gives `0 differ` and T9 passes; with `register=./studies/…` an altered header passes both | Upheld | Binding field `readme_blocks`, set to `[S-ATLAS]`. The lint checks every register of the repository, not only those named by a block. Marker paths are written from the root; `./`, `..`, `//`, backslashes and absolute paths are refused | Block removed: `--check-project` exits 1 and T9 fails. `./` marker: refused | `586a767`, `7826fa4`, `964dda8`, `0607c6b` |
| 4 | Writing the block changes the file around it | Reproduced: 85 CRLF line ends outside the markers become LF, and mode 0644 becomes 0600 | Upheld | The bytes outside the markers are kept, the block takes the line ending of its begin marker, and the permission bits are kept, for views too | 129 CRLF kept, mode 0644 kept | `7826fa4` |
| 5 | `028-130`: the Views link of a block opens the whole file | Not repeated: the auditor's own test of the refusal and of the section passed | Upheld | The link opens the node's section, through the anchor GitHub gives its heading. The root, whose title repeats its code, is headed `S-ATLAS` alone | Test on the pilot | `7826fa4` |

Eleven regression tests join `test_stost_project.py`; ten of them fail on the previous checker, and the eleventh, a legitimate view update, passes on both. The 24 tests of the pilot pass unchanged, and the pilot view keeps its digest, so the A6 record holds.

## 3. Verdicts on the sources

| Reference | Claim | Read at the source | Verdict | Change |
|---|---|---|---|---|
| B22 · S1000D | The register calls Issue 6 the latest; the official catalogue offers Issue 7 | The S-Series news announces that the Steering Committee released Issue 7, dated 10 September 2026 in the search index (the stored copy shows no date). The s1000d.org data dictionaries page lists the S1000D 7 Data Dictionary of 2026-8-27. The catalogue page that the report cites could not be read from this session | Upheld | `s1000d` keeps Issue 6 without "latest". New key `s1000d-7` and publication event `s1000d-issue7`, so the review of B22 is open at four uses. The authority had said that Issue 7 was out; W1 kept Issue 6 after a search that missed the announcement. My error |
| B19 · Annex 19 | The register cites the second edition of 2016; the third dates from November 2025. The record lists three uses of `annex19-amdt2`, `--impact` gives four | ICAO catalogue, Supplement No. 11, stored copy: third edition, November 2025. ICAO APAC presentation: Amendment 2 adopted on 2025-06-23, applicable on 2026-11-26. `--impact annex19-amdt2`: four uses | Upheld | Card corrected, catalogue as supporting text; record §6 gives four uses |
| G11 · ARP4754B | Generic exit; EASA MOC-5 SC-VTOL Issue 2 and FAA item T-0321 bear on it | MOC-5 SC-VTOL Issue 2, 2026-11-05, section 10(b): ED-79B/ARP4754B recognised for the aircraft and systems of FDAL A to D, extent variable, early concurrence essential. FAA Transport Airplane Issues List, Q1 2026, item T-0321, stored copy: AC 20-174 addresses required aspects of ARP4754B; AC 25.1309-1B from Amendment 152 | Upheld | Two source cards. The exit asks for a position per category frame, and names the two recorded and those still to verify |
| G12 · Regulation (EU) 2024/1781 | The exit still admits a working-plan entry; Article 18(3) sets priorities and timelines, Article 5(7) allows horizontal requirements | Article 5(7): horizontal ecodesign requirements for several product groups. Article 18(3): a working plan of prioritised product groups with estimated timelines, for at least three years. Article 1(2): aircraft are not named among the exclusions | Upheld | The exit closes on a delegated act, with its scope and dates. B26 and the card of `espr` no longer say "product-specific" delegated acts, which ignored horizontal requirements: my error |
| B11 · NASA-STD-7009B | Change 1 belongs to Revision A | PDF, stored copy of 2026-12-08: cover gives Revision B of 2024-03-05, superseding 7009A with Change 1; the history log dates Change 1 2016-12-07 under Revision A | Upheld | Card corrected; the PDF is its supporting text |
| LC-G · ISO/IEC 17025 | ISO confirms edition 3, reviewed in 2023 | ISO catalogue: edition 3 of 2017-11, corrected 2018-03, confirmed in 2023, current | Upheld | Record §4: status given; it goes to chapter researches whose decisions rest on laboratory competence |

## 4. Beyond the report

- **Review order.** The register keeps one check date per record, so a later check of the band reference reopens every review below it, even for an event acknowledged long before. A finer rule needs per-event acknowledgement dates, a change of format for STOST-SPEC-001. The record puts the choice to the authority (§8).
- **Register names.** The view identity rests on the file name in the header, so lint T9 refuses two registers with the same file name.
- **Links in ARB-004.** The move of the record to its 0.3.0 file name updated one link in ARB-004; nothing else in ARB-004 changes.
- **Local copies.** Finding 4 had already hit this session: the old writer left the README and the band views at mode 0600 in the working copy. Git records only the executable bit, so the published files were not affected.

## 5. Verification

- Every commit from `586a767` to this record, each on a clean checkout: lint T1–T9 on 1,868 nodes; the 24 tests of the pilot; the tests of the projection, 8 at `586a767` and 19 from `7826fa4`.
- The band views are byte-identical under `PYTHONHASHSEED` 1, 27, 42 and 32767, and `--check-project` accepts the root block.
- The register: 30 sources, 20 questions, 27 references, 3 findings and 3 events. `--impact`: `air4757` three uses, `annex19-amdt2` four, `s1000d-issue7` four.
- Not repeated here: the integration check on the real base after pull request 4 is merged, which the report also asks for.

## 6. What changed and what stays open

**Changed.** Eight commits on pull request 5: `586a767` lint, `7826fa4` checker and tests, `964dda8` binding 0.5.0, `0607c6b` register, `88e72b5` and `b0af6f6` moves, `949be27` record and brief 0.3.0, and this record.

**Open.**
- The three event reviews, `air4757`, `annex19-amdt2` and `s1000d-issue7`, which belong to the band review.
- Findings G11–G13: the G11 perimeters still to verify, and the search of delegated acts for G12.
- S1000D Issue 7: the release date rests on the search index, and the issue date of its schemas was not read at source.
- The review order of §4, binding 0.5.0, record 0.3.0, brief 0.3.0 and decisions R1–R7: all for ratification.
- C12, C17 and C18.
- The integration check after pull request 4.

## Revisions

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-09 | First issue |
