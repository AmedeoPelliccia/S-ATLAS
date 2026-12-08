# SATLAS-RVW-PRP-001 — S-ATLAS: normative depth and a clean tree

| Field | Value |
|---|---|
| Document ID | `SATLAS-RVW-PRP-001` |
| Version | 0.4.0 |
| Date | 2026-12-07 |
| Author | Claude, at the request of the architecture authority |
| Base | The S-ATLAS tree in Q-plus-A at commit `4da4efdd` |
| Figures | From read-only scripts run on that tree, kept outside this repository |
| Status | Proposal. The choices of §7 are proposed and not ratified |

> **Planes.** §2 is plane 1: the ATA standard, read on an FAA source and on secondary sources, not in the text of iSpec 2200. The rest is plane 2: the doctrine of the authority and proposals on it. The three variants of §4 are each coherent; the choice is the authority's.

---

## 1. The problem in one sentence

The canonical README of Q+ATLANTIDE declares one grammar and the tree realised a hybrid. Between the sections on the grid (`NNN-S00`) and the subjects (`NNN-S00-T00`) stood a third kind of node that no rule foresaw: the **off-grid section** `NNN-SD0`, such as `032-110` or `024-360`. The tree also carried files that are not taxonomy: registers, metadata, an OEM crosswalk and placeholders. Whatever the depth, that third kind must either leave or become the rule.

## 2. How far ATA standardises (plane 1)

- The FAA JASC code table uses **four-digit** codes and states that the ATA code does not use the fourth digit, which is left free to identify components.
- Secondary sources give the chapter–section format `CC-SS`, second-level numbers in multiples of 10, and a third pair that identifies the unit or subject.
- **Not read:** the text of iSpec 2200. Its numbering extract is sold separately.

ATA therefore standardises **up to the third digit**: the chapter and the first digit of the section (`32-1x`). The fourth digit (`32-11`) is free. In the ×10 grammar of S-ATLAS (`CC-SD` → `NNN-SD0`), the third ATA digit is the hundreds digit of the section: **the group `NNN-S00` is exactly the depth ATA standardises.**

**Form, not meaning.** A number of the ×10 form does not carry the meaning of the ATA or JASC code with the same digits. In the source tree, `032-410` is a main brake by wire, while JASC `3241` is the brake anti-skid section. An equivalence with ATA needs the ATA entry, its edition and a comparison of meaning. *(Corrected in 0.3.0: an earlier version called the correspondence arithmetic.)*

## 3. The source tree

| Kind of node | Folders |
|---|---:|
| Chapters `NNN` | 87 |
| Sections on the grid `NNN-S00` | 717 |
| Off-grid sections `NNN-SD0`, beside their group | 323 |
| Sections nested in a section (two-part codes at subject level) | 305 |
| Subjects flattened beside the sections | 17 |
| Named subjects on the grid | 122 |
| Section generals `NNN-S00-000` | 407 |
| Reserved subjects | 3,600 |
| **All folders** | **5,589** |

The tree held 5,944 files: 5,088 `README.md`, 496 `.gitkeep`, 265 named `.md`, 58 `subject.yaml`, 35 `.yaml`, one `.csv` and one `.xlsx`.

**Inner contradictions found:**
- 400 section READMEs said "slots 001-009 are reserved" while the folders were `100`–`900`;
- 16 READMEs and the metadata of one chapter named an OEM;
- a crosswalk used the retired key `gatlas`;
- 104 subject entries were flat files beside a README, against the rule of one README per node.

**Use by design.** The programmes that consume S-ATLAS cite it mostly at chapter level, some sections, and subject-level addresses in one chapter. The impact on each programme is studied in that programme's repository, not here.

## 4. Three coherent variants

### L2 — S-ATLAS standardises what ATA standardises

- Ranges, chapters and groups `NNN-S00` remain: 804 coded folders.
- Everything below the group is the programme's.
- 4,774 folders leave the tree.

### L3 — the hundreds grid, completed

- Subjects `NNN-S00-T00` remain: 1,571 coded folders.
- The fourth ATA digit becomes the hundreds digit of the subject: `NNN-SD0` → `NNN-S00-D00`. That means 645 recodings, with no collision and no missing parent.

### L2×10 — six digits, the ×10 grammar taken literally

- The code stops at six digits: group `NNN-S00`, subdivision `NNN-SD0` nested in its group.
- The recoding is the inverse of L3: `NNN-S00-T00` → `NNN-ST0`; `NNN-S00-0D0` → `NNN-SD0`; the section general `NNN-S00-000` leaves and becomes the README of its group.
- 1,571 coded folders: 87 chapters, 717 groups, 767 subdivisions.
- 139 recodings, with no collision and no missing group. The 323 off-grid sections and the 305 nested ones keep their codes.
- **Capacity:** nine subdivisions per group. Eight groups of the source tree already hold nine.
- **Units digit:** no folder uses `NNN-SDu` with u ≠ 0.
- **Warning:** the fourth digit is the level where OEM breakdowns entered the source tree. In L2×10 it becomes taxonomy, so the programme-agnostic rule must hold there: functional titles, no OEM origin.

### Comparison

| | L2 | L3 | L2×10 |
|---|---|---|---|
| Relation to ATA | Stops where ATA stops | One level beyond: a nine-digit subject | One digit beyond, in the form of ATA (`CC-SS` ×10), not its meaning |
| Digits of a code | 6, groups only | 9 | 6 |
| Coded folders | 804 | 1,571 | 1,571 |
| Recoded nodes | 0, but 4,774 leave | 645 | 139 |
| Where the programme starts | Below the group | Below the subject | The units digit and below |

The depth is a rule of Q+ATLANTIDE, not of one band. Another band of Q+ATLANTIDE has nine-digit subjects; whether bands may differ is the authority's decision.

## 5. A clean tree: one README per folder

Whatever the depth:
- every coded folder keeps one file, its `README.md`;
- a named `.md` without a README becomes the README, with its content kept;
- a folder that held only `.gitkeep` or metadata gets a README written from its name or metadata, with OEM origins left out;
- registers, crosswalks, master registers and scaffolding scripts leave the tree. They stay in the history of the source repository.

## 6. How it is executed

The authority chose on 2026-12-07 to rebuild S-ATLAS **in this repository, node by node**, each node audited before it enters, rather than migrating the source tree in one pass.

1. **Pilot node:** `000-000` (General Introduction), rebuilt in L2×10 with audit [SATLAS-AUD-000-000](../audits/SATLAS-AUD-000-000_node-000-000_v0.1.0_2026-12-07.md).
2. **New group:** `000-400` (Top-Level Aircraft Requirements — Template). The authority asked that chapter `000` serve as a template for the TLAR of every programme. The template is a class and carries no value; each programme keeps its instance in its own requirements view.
3. **Afterwards:** the other groups of chapter `000`, then range by range.

## 7. Decisions

| ID | Question | State |
|---|---|---|
| D1 | Normative depth | **L2×10 proposed** on 2026-12-07; not ratified |
| D2 | Depth for every band or for S-ATLAS only | **S-ATLAS only proposed**; not ratified |
| D3 | Named `.md` files and flat entries of the source | Open; in node `000-000` the named files became READMEs |
| D4 | OEM content of the source (READMEs, crosswalk, metadata) | Open; nothing of it enters this repository |
| D5 | Registers of the source (TRL, acquisition, upgradeability, master register) | Open; none enters this repository |
| D6 | Scaffolding scripts of the source | Open |
| D7 | A source subject that refers to the reserved chapter `038` | Open |
| D8 | A verifiable migration plan before any change | **Proposed**; executed as the node-by-node reconstruction of §6 |
| D9 | Subdivisions nested in, or beside, their group | **Nested proposed**; applied in this repository |
| D10 | The units digit | **Zero in the published taxonomy; 1–9 not assigned**, proposed |

## 8. What changed and what stays open

**Changed:** the study moves to this repository, in English and without programme content. The choices proposed on 2026-12-07 are recorded, and the execution becomes node by node.

**Open:**
- the ratification of D1, D2, D8, D9 and D10, and the decisions D3–D7;
- the text of iSpec 2200;
- the S1000D issue S-ATLAS aligns to: the source says 4.2, and the latest is 6.

## 9. Sources

- FAA, *Joint Aircraft System/Component Code Table and Definitions* (JASC), sdrs.faa.gov, read on 2026-12-07.
- Secondary sources on ATA numbering read on 2026-12-07: Wikipedia, "ATA 100"; ReliaSoft, "Managing ATA Chapters".
- S-Series, S1000D page, read on 2026-12-07: the latest released issue is Issue 6.

## 10. Revisions

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-07 | First issue (outside this repository, in Italian): depth L2 or L3 and a clean tree |
| 0.2.0 | 2026-12-07 | Variant L2×10 proposed by the authority |
| 0.3.0 | 2026-12-07 | The correspondence with ATA corrected to "form, not meaning"; choices proposed by a second reader; migration plan and pilot |
| 0.4.0 | 2026-12-07 | Moved into this repository, in English. Programme-specific consumer analysis left out, as this repository is programme-agnostic. Execution node by node; group `000-400` added |
