# SATLAS-AUD-ARB-002 — Arbitration of the second reading of the band README

| Field | Value |
|---|---|
| Document ID | `SATLAS-AUD-ARB-002` |
| Version | 0.1.0 |
| Date | 2026-12-07 |
| Object | A second reading of the band README after commit `72e841e`, which also touches `000-050`, `000-060` and `000-080` |
| Reader | A second model, at the request of the authority |
| Arbiter | Claude, the hand that wrote the files. **The arbiter is not neutral; the authority ratifies at merge** |
| Result | Band README; `000-050`, `000-060` and `000-080` at version 0.3.0 |

> **Planes.** ATA, iSpec 2200 and S1000D are plane 1, read here only through secondary sources. The homes proposed for functions are plane 2 and are not ratified. No point is of plane 3.

---

## 1. Result in brief

The reader made ten points:

- six are accepted and applied;
- two are accepted in part, with the decision left to the authority;
- two are not confirmed on the files.

Checking them brought two gaps to light: the rotor functions and the propellers of combustion engines have no home.

## 2. Points and verdicts

| ID | Point of the reader | Verdict | Action |
|---|---|---|---|
| A-01 | The numbers `060–089` collide with ATA chapters 60–85 of another meaning; a table of correspondences and non-correspondences is needed | Accepted. The band README already requires an explicit mapping | `000-060` §2.5: ATA 60–85 beside S-ATLAS `060–085`, with a candidate home by title, not ratified |
| A-02 | Where propellers and rotors (ATA 61–67) go, and the functions of a conventional turbine | Accepted; checked by folder name in the source tree | The turbine functions have candidate homes in `060–069`. Gaps: O-10 and O-11 |
| A-03 | ATA 91, 95–98, 115 and 116 do not enter `000–099` | In part. Numbers 91–99 do enter: `091`–`099` hold type classes of another meaning. Only 115 and 116 fall outside | `000-060` §2.6 lists them with candidate bands; the homes stay with the authority (O-13) |
| A-04 | The ATA subject (third element, as in `32-41-00`) has no place | Accepted: it follows from D10, the units digit always 0 | README and `000-050` state that the level below the subdivision belongs to the programme. Ratified with D10 (O-14) |
| A-05 | `-900` may be confused with ATA section `-90`, reserved for airline use | Accepted, on a wider basis: an out-of-date ATA list also uses `-90` for systems (`49-90`, `57-90`), and the source tree has delta groups at `020-900`, `049-900` and `057-900` | One line in the README, one in `000-050`, a paragraph in `000-060` §2.2 |
| A-06 | "Quantum Propulsion" in `080–089` makes the whole schema look speculative to a certifier | In part. The range is named "Alternative and Quantum Propulsion". Its README demands a declared maturity for every chapter, and `088` is a discipline of falsifiability, energy accounting and prohibited claims. The name is still what a reader sees first | Not applied: the name is canonical in the Q+ATLANTIDE README (O-12) |
| A-07 | A mapping to the S1000D SNS | Accepted | `000-060` §4.1 rewritten: the SNS blocks, the fit of form, and the programme's choice between a project SNS and the maintained SNS. Two errors corrected on the way: SNS means *Standard Numbering System*, not "System/Sub-system/Subject"; the DMC has no applicability code (closes O-03 of `SATLAS-AUD-000-000`). `000-080` aligned (closes the doubt of F-080-4 on secondary sources) |
| A-08 | The links of the master-range table and the link to `000-050` lost their opening bracket | Not confirmed. All 12 links of the README are well formed; the reader's copy was likely altered by rendering | None |
| A-09 | Unbalanced parentheses around `060–089` and `090–099` | Not confirmed. No line of the README is unbalanced | None |
| A-10 | The master-range code is understood only from its example | Accepted, and wider than read: the README wrote `0T0–0T9`, `000-050` wrote `NNN-NN9` | Both now write `0T0–0T9` and define `T` as the tens digit |

## 3. Open points for the authority

The numbering continues that of `SATLAS-AUD-000-000` §4.

| ID | Point | Note |
|---|---|---|
| O-10 | The rotor functions of ATA 62–67 have no functional chapter | `094` holds the integration constraints of a type class and, by its range rule, duplicates no system chapter |
| O-11 | A propeller driven by a combustion engine has no home | `077` covers electric propulsors only; `061` has no propeller group |
| O-12 | The name of range `080–089` | Three options. (a) Keep it. (b) "Alternative and Emerging Propulsion", keeping the quantum chapters under declared maturity. (c) As (b), with `086` and `087` moved to QCSAA `900–999`, whose scope includes quantum sensing. Reading of the arbiter: `086` and `087` are classed by technology rather than by function, which favours (c) |
| O-13 | Homes for the functions of ATA 91–99, 115 and 116 | Candidates in `000-060` §2.6 |
| O-14 | The level below the subdivision belongs to the programme | To ratify with D10 |
| O-15 | The band table of the canonical Q+ATLANTIDE README names band `000–099` `ATLAS`, "Aircraft Top Level Architecture Schema/System"; elsewhere the same README uses S-ATLAS | Bears on O-09 and on the choice between *Aviation* and *Aircraft* |
| O-16 | The S-ATLAS chapter fills the SNS system code with three characters (`032`), not two (`32`) | Proposal of `000-060` §4.1, so that a project SNS stays distinct from the maintained SNS |

## 4. Sources

Read on 2026-12-07. All are secondary unless stated:

- Wikipedia, *ATA 100*, for chapter titles and for an extended list marked out of date;
- the FAA JASC code table, primary for JASC only: chapter 85 is the reciprocating engine;
- Markup UK 2018, *Standard Numbering System*: the SNS blocks;
- Adobe FrameMaker S1000D help: the DMC elements in order;
- the table of contents of S1000D Issue 6, in a copy published by the Australian Defence Aviation Safety Authority: chapter 8.2.5 and system 68;
- the source tree in Q-plus-A, by folder name: `020-900`, `049-900`, `057-900`, `061`, `062-800`, `077`, `086`–`088`, `094`.

The texts of iSpec 2200 and of S1000D were not read.

## 5. Revisions

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-07 | First issue |
