# SATLAS-AUD-ARB-004 — Wave W1: arbitration of the review of pull request 5

| Field | Value |
|---|---|
| Document ID | `SATLAS-AUD-ARB-004` |
| Version | 0.1.0 |
| Date | 2026-12-09 |
| Author | Claude, arbitrating and executing |
| Object | Automated review of pull request 5 by Sourcery: nine comments on head `4d59763`. Also the authority's question of 2026-12-09 on where the research results belong, and the change it approved |
| Status | Arbitration. Nothing here is ratified |

> **Planes.** The verdicts and the README projection are plane 2. The facts they rest on are recorded with their sources in [SATLAS-RES-BAND-001](https://github.com/AmedeoPelliccia/S-ATLAS/blob/42718779b97ac76a152c86d0290ef3eaede1d965/studies/research/band/SATLAS-RES-BAND-001_common-sources_v0.2.0_2026-12-09.md).

---

## 1. Verdicts on the nine comments

| # | Comment | Verdict | Action | Commit |
|---|---|---|---|---|
| 1 | `4845977749`: the limit of B26 presents as settled that no delegated act covers aircraft | Upheld | B26 reworded. The record's summary and G12 narrowed: the delegated acts were not searched, and that legal review is what G12 asks for | `60b5a87`, `0594891` |
| 2 | `4845977762`: the root receives profile-filtered references as direct, and `--impact` lists the root | Not upheld, documented | The band references are anchored at the band's own node on purpose. A profile filter governs inheritance only: the validator accepts `profiles` only with `descendants`. The root README now shows these references, so the root use that `--impact` lists is real. Binding §5 states this | `94c8705` |
| 3 | `4845977774`: the brief asks for a `profile` in every README | Upheld | Brief §7 and §12: profile only for homes and templates. Binding §5: `navigation` is a register value, not a README field | `94c8705`, `0594891` |
| 4 | `4845977781`: index nodes need an invented profile in the register | Upheld, deferred | This is C12. The change to the validator belongs to SToST v0.3 | — |
| 5 | `4845977793`: the source records carry no verification status | Upheld, deferred | New request C18: an optional status, V, V(c), P, C or N, on each source record, shown in its card. Until then the research record keeps the status by key | — |
| 6 | `4845977804`: the negative search behind G13 cannot be audited | Upheld | A search log of twelve queries and fetches in the research record. G13 narrowed to the searches made; EUR-Lex and ICAO were not searched directly | `0594891` |
| 7 | `4845977814`: an inherited reference can be kept over an unacknowledged event | Upheld | Brief §4 step 4 and §12: such a reference is not kept as usable until the band review acknowledges the event. An override cannot acknowledge what the root reference has not | `0594891` |
| 8 | `4845977824`: structure nodes lose the safety-management reference | Upheld | B19 also reaches structure nodes, so `032-110` receives 19 candidates | `60b5a87`, `0594891` |
| 9 | `4845977835`: the strata omit ten READMEs | Upheld | Brief §8 counts include the range READMEs: 1,315, 254, 122 and 177, that is 1,868 | `0594891` |

Six comments are upheld and fixed, two are upheld and deferred to SToST v0.3, and one is not upheld, with its reason documented.

## 2. README projection

**Question of the authority, 2026-12-09.** Why is the result of the research in `studies/research/band/stost_band_views.md` and not in the READMEs of `028-110` and `032-310`?

**Answer.**
- The band research holds the common sources, anchored at the root, and the two nodes only preview them as unreviewed candidates.
- The two READMEs are generator stubs (T6).
- No mechanism yet carried the register into a README.

**Approved change.**

| Part | Content | Commit |
|---|---|---|
| Checker | `stost_check.py` gains `--project-plan`, `--project-apply` and `--check-project`. A README opts in with one pair of markers; the lines between them are generated. The view code is unchanged, so the pilot views regenerate byte for byte. Eight new tests | `68e4a8a` |
| Lint | T9 refuses a block that differs from its generated form | `cbdb7a7` |
| Binding | 0.4.0, §6: markers, commands and rules. The root becomes a trial node | `94c8705`, `60b5a87` |
| Root README | Section "Common sources by stage" with the generated block of the 27 band references | `d725eb8` |
| Brief | Drafted READMEs carry their block in "Evidence and references" (R2, R7) | `0594891` |

The READMEs of `028-110` and `032-310` get their blocks in W2, once they are drafts and their inherited candidates are reviewed.

## 3. SToST requests

C17 (partitioning the register before W3, from the brief) and C18 (verification status, §1) join C12–C16, recorded in SATLAS-AUD-ARB-003.

## 4. What changed and what stays open

**Changed.** Nine commits on pull request 5, from `68e4a8a` to this record.

**Open.**
- C12, C17 and C18.
- The two event reviews, `air4757` and `annex19-amdt2`.
- Findings G11–G13.
- Decisions R1–R7 of the brief.
- Binding 0.4.0.
- Ratification of everything here.

## Revisions

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-09 | First issue |
