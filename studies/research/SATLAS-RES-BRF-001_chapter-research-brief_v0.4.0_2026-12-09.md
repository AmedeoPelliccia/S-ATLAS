# SATLAS-RES-BRF-001 — S-ATLAS: brief for the chapter researches

| Field | Value |
|---|---|
| Document ID | `SATLAS-RES-BRF-001` |
| Version | 0.4.0 |
| Date | 2026-12-09 |
| Author | Claude, for wave W1 of the README plan approved by the architecture authority on 2026-12-08 |
| Base | README model `SATLAS-RVW-PRP-002` v0.3.0. SToST method `STOST-SPEC-001` 0.2.1 and binding `SATLAS-STOST-BND-001` 0.5.0. Band register [`SATLAS-RES-BAND-001`](https://github.com/AmedeoPelliccia/S-ATLAS/blob/5d8a818d97615301a9b01ee26108dc61dc8f111c/studies/research/band/SATLAS-RES-BAND-001_common-sources_v0.4.0_2026-12-09.md) v0.4.0. Lifecycle: Q-plus-A `02_LIFECYCLE_MODEL/README.md` at `4da4efd`. S-ATLAS at `main` `234445e` |
| Status | Ratified by the architecture authority on 2026-12-09: decisions R1–R7, with the positions of §13. The wave plan was approved on 2026-12-08 |

> **Planes.** The brief is a method, plane 2. Plane-1 sources enter a research only through the register, each with its edition and status. The doctrine of each node is the authority's text in Q-plus-A (plane 2). A research never presents plane 2 or 3 as plane 1.

---

## 1. Purpose

One research per chapter turns the stub READMEs of that chapter into drafts. The same research records the external sources of its decisions in SToST. This brief fixes what every run reads, asks, checks and delivers, so that 95 runs stay comparable and the audit of one run looks like the audit of any other.

A run does three things. It does not do the other three:

| It does | It does not |
|---|---|
| Draft each README from the node's own text in Q-plus-A, under PRP-002 | Write doctrine. The Q-plus-A text is the doctrine; the run structures it and flags its gaps |
| Record each source in the register, with its edition, scope, limit and status as read | Decide applicability, effectivity or values. Those belong to a programme |
| List the open questions, the findings and the points for the authority | Ratify. Only the authority does, at merge |

"Personalise" means adapting each README to its node, never to a programme.

## 2. The cycle of a run

```mermaid
flowchart LR
    I["Inputs, frozen by revision (§3)"] --> R["Research and drafts<br/>researcher model"]
    R --> D["Deliverables (§11)"]
    D --> A["Audit<br/>second model"]
    A --> X["Arbitration and execution<br/>Claude"]
    X --> P["Pull request, one per chapter"]
    P --> M["Ratification at merge<br/>architecture authority"]
    X -. "corrections" .-> D
```

| Step | Who | Output |
|---|---|---|
| Research and drafts | Researcher model, one run per chapter | Register delta, README drafts, research record |
| Audit | The second model | Findings, each with its evidence |
| Arbitration and execution | Claude | Arbitration record, corrected deliverables, pull request |
| Ratification | Architecture authority | Merge, or a request for changes |

## 3. Inputs

The run records the revision of every input in its research record, and none of them changes during the run.

| Input | Revision | Use |
|---|---|---|
| The chapter tree and its stubs | S-ATLAS revision named in the run | Nodes, levels, titles, children |
| The source text of each node in Q-plus-A | `4da4efd`, linked from each stub | Doctrine and the starting point of each draft |
| README model PRP-002 | v0.3.0 | Roles, profiles, common core, lifecycle criterion, audit checklist |
| SToST method and binding | 0.2.1 and 0.5.0 | Register format and vocabulary |
| Band register | `SATLAS-RES-BAND-001` | Common sources: reused, never re-researched |
| Pilot register | `studies/stost/` | Sources already checked for `012-110`, `000-470` and `028-110` |
| Lifecycle model | `4da4efd` | Stages `LC-A` to `LC-N` and their names |

## 4. Order of work

1. **Classify each node.** Give each node a role (index, home, template, pointer or closure) with the decision tree of PRP-002 §6.1. Give each home and each template a profile list, primary first. Write down every assumption.
2. **Build the audit grid.** For each home and template, add one row per stage in which the node is used: the reader, the decision, the evidence and the home (PRP-002 §8.1).
3. **Write the questions.** Each row becomes a question with a stable ID and one reader role. Reuse a band question when the decision is the same.
4. **Review the inherited candidates.** For each band reference the node inherits, decide to keep, narrow or suppress it, and record that as an override with a reason. Never widen one. A reference whose source has an event not yet acknowledged, shown as REVIEW by `--impact`, is not kept as usable until the event is read. The band review acknowledges the event on the root reference with a dated check, and the override then lists it in `seen`; an override cannot acknowledge an event that the root reference has not, and an override checked before the root reference's last check does not count until the node checks again. Until then the reference stays a candidate, and the READMEs of the root and of the node show the open review.
5. **Research the chapter sources.** These are product-class sources, chapter frames, standards in development and research plans, under the rules of §5.
6. **Record the findings.** Where no source answers a decision, record a finding and search to refute it (§6).
7. **Draft the READMEs** under §7, and generate their SToST blocks.
8. **Self-check and record.** Run the checks of §9 and write the research record and its measures (§10).

## 5. Rules for sources

**Order of authority.**
1. Legal texts and authority material: EU regulations, EASA CS, AMC, GM, CM, SC and MoC; FAA CFR, AC, TSO and policy; ICAO SARPs. These are frame sources.
2. Standards of recognised bodies: EUROCAE, RTCA, SAE, ASTM, ISO, IEC, ASD, A4A, IAQG. These are process or product-class sources.
3. Guidance, roadmaps, research plans and project reports. These are frame sources, or evidence for a finding.
4. Secondary pages: vendors, law firms, encyclopaedias. They are leads only. They never stand alone as evidence of an edition, a status or a scope.

**Rules.**
- **Read at source.** Use the publisher's page or the authority's text. Record what was read as `access`: catalogue scope, excerpt or official text.
- **Edition always.** Record the edition, or write "edition not determined, checked on ‹date›". Joint publications get one record with every identifier and the evidence of co-publication.
- **Status per check.** The research record gives each source a code: V (verified at source), V(c) (verified on a stored copy), P (partly verified), C (carried from an earlier check) or N (not verified).
- **No clause restated.** A reference points to the text; a claim about a clause needs the text or an authoritative excerpt.
- **Dates are events.** A target date is a schedule, not a publication. Publication, recognition, application, legal effect and replacement are distinct events.
- **Nothing invented.** An identifier that no catalogue shows is reported as not found, with the search that failed. A number, a date or a title is never completed from memory.
- **Reuse keys.** Use band and pilot keys first. A new key only for a new edition or an uncatalogued source.
- **Public material only.** Do not claim to have read a paywalled text.

## 6. Findings and the duty to refute

Before writing that no source covers a decision, the run searches the catalogues and work programmes of:
- EUROCAE, RTCA, SAE, ASTM, ISO and IEC;
- ASD and A4A;
- EASA: CS, AMC, CM, SC, MoC and rulemaking tasks;
- the FAA: AC, TSO, policy and research plans;
- ICAO.

It records each query with its date and result.

- **Type and record.** Each finding takes one of the seven SToST types, a question, a closure test, candidate nodes, sources and a home.
- **Refuted findings stay.** A refuted finding remains in the register with its refutation, like G9 in the pilot.
- **Not a KNOT.** A finding is a fact about the sources. A KNOT and its KNU exist only when a programme decision is blocked, and they are filed downstream, by S-ATLAS chapter.

## 7. README drafts

- **Model.** Follow the common core of PRP-002 §6. Set `status: draft`. Set the front-matter field `role`, and `profile` only for homes and templates: PRP-002 gives index, pointer and closure READMEs no profile. Both fields follow decision D2 of PRP-002 v0.3.0: one role per README, and for a home or a template a second profile only when it brings a question that the first does not answer.
- **Starting point.** Start from the Q-plus-A text of the node. Keep its doctrine and mark its plane.
- **Programme-agnostic.** The draft contains no programme name, applicability, effectivity or value. A programme example points downstream.
- **Lifecycle table.** Only rows that pass PRP-002 §8.1. A row backed by an external source cites its SToST reference by ID; the generated block carries the details.
- **SToST block.** "Evidence and references" holds the generated block of the node between SToST markers (binding §6): its own references, a summary of the inherited ones with a link to the README that anchors them, its overrides with their reason, and its open reviews and findings. `stost_check.py --project-apply` writes it and lint T9 checks it; nobody edits it by hand. The node must be a trial node of the register. Once its README is drafted, add the node to the binding's `readme_blocks`, so that lint T9 requires the block. Marker paths are written from the repository root. The band's common sources stay in the root README, section "Common sources by stage" (decision R2).
- **Evidence and references.** Every reference is tagged with its plane. External equivalences appear only where a document states them. An ATA mapping is a cross-reference.
- **Diagrams.** Mermaid where an architecture or a flow benefits from one. SVG only where Mermaid cannot express it.
- **Tree rules.** Lint T1–T8 hold:
  - one README per coded folder;
  - front matter with code, document ID, level and `agnostic: true` (T3);
  - a children table for every child, with its title (T8);
  - no subject folders, because the nine-digit level belongs to the programme (`000-050`).
- **Hand-written content.** Content written by hand is flagged and never overwritten.

## 8. Strata

| Stratum | Chapters | READMEs | What the research emphasises | Extra rules |
|---|---|---|---|---|
| `000–059` | 55 | 1,315 | Boundaries of functions, and mature product-class sources: TSO and ETSO, SAE AS and ARP, RTCA DO | Many subdivisions follow the model, so a run uses the index role where PRP-002 §6.1 allows it |
| `060–079` | 20 | 254 | New technology: special conditions, their means of compliance, standards in development, research plans | Every standard-in-development finding cites the working-group page and its date. A target date is a schedule event |
| `080–089` | 10 | 122 | Physical constraints (plane 1), doctrine (plane 2) and hypotheses (plane 3), with maturity classes. Standards are not expected | A declared obstacle stays declared. A research paper is not a standard. Algebraic regularisation is not physical selection |
| `090–099` | 10 | 177 | Architecture classes: category frames (CS-23, CS-25, CS-27, CS-29, SC-VTOL, 14 CFR, and unmanned rules for platforms) and the comparison criteria of `090-600` | Category frames are catalogued here, not at band level. The criteria are the same for every class |

The counts include the READMEs of the ranges, six, two, one and one: 1,868 READMEs in all, ten of them range indexes.

## 9. Acceptance of a run

| Check | Passes when |
|---|---|
| Tree | Lint T1–T8 pass on the branch |
| Register | The validator accepts it, the views regenerate byte for byte, `--impact` lists every use of each event, and `--check-project` and lint T9 find every required README block present and current |
| Drafts | The PRP-002 §11 checklist passes on every draft |
| Reading | A6 on a sample: the chapter README and at least two homes |
| Facts | The auditor re-verifies at least one source in five, from its URL, and every source marked P or N |
| Agnosticism | No programme name, applicability or value appears (T5 and a manual reading) |
| Openness | Every assumption, finding and point for the authority is listed in the research record |

## 10. Measures

Each run records the same measures, so that W2 can calibrate the following waves.

| Measure | How |
|---|---|
| Time | Hours for research, drafting, audit and arbitration |
| Sources | New and reused keys, by status V, V(c), P, C and N |
| References | Direct; inherited and kept, narrowed or suppressed |
| Findings | By type and state |
| Audit errors | By kind: edition, status, scope, wrong node, programme leak, invented reference |
| A6 | Routes, ambiguities, and any need to open the registry |
| READMEs | Nodes by role, and lifecycle rows per home |

## 11. Deliverables

| Deliverable | Where |
|---|---|
| Register delta | In the band register `studies/research/band/stost_band.yaml`: the chapter's nodes in the binding subset, plus its questions, sources, references, overrides and findings. One run at a time edits it (decision R4) |
| Generated views and README blocks | `--apply` to the view file next to the register, then `--project-apply .` for the README blocks. Every node whose README carries a block is a trial node listed in `readme_blocks` |
| README drafts | In the coded folders of the chapter, replacing the stubs |
| Research record | `studies/research/<chapter>/`, document `SATLAS-RES-<chapter>-001`: inputs, assumptions, research log with queries and dates, statuses, findings, measures, points for the authority |
| Pull request | One per chapter: what, commits, verification, reserved decisions, open points |

## 12. Instruction for the researcher model

The text below is handed over with the inputs of §3. The run fills in the placeholders.

```text
Task: research chapter <NNN> of S-ATLAS and draft its READMEs.
Follow SATLAS-RES-BRF-001 v0.1.0. Read these inputs at these revisions: <list of §3>.

1. Classify every node: role and, for homes and templates, profiles (PRP-002 §6.1). List assumptions.
2. For every home and template, build the audit grid: stage, reader role, decision, evidence, home.
3. Turn rows into questions with stable IDs and one reader role. Reuse band questions where the decision is the same.
4. For each band reference the node inherits, record keep, narrow or suppress, with a reason. Never widen.
   Do not keep a reference whose source has an unacknowledged event (REVIEW in --impact) until it is reviewed.
5. Research chapter-specific sources at source: publisher or authority page first, edition always,
   access as read, status V/V(c)/P/C/N. Secondary pages are leads only. Never complete an identifier,
   date, title or number from memory: report it as not found, with the query.
6. Where no source answers a decision, record a finding of one of the seven types, after searching
   EUROCAE, RTCA, SAE, ASTM, ISO, IEC, ASD, A4A, EASA, FAA and ICAO; log every query with its date.
7. Draft each README from its Q-plus-A text under PRP-002: no programme names, applicability or values;
   lifecycle rows only where the question, evidence or home changes; profile only for homes and templates.
   Put the SToST markers in Evidence and references, add the node to readme_blocks in the binding,
   then run --project-apply; never edit inside the block.
8. Keep the three planes apart in every statement: standards and established engineering;
   the authority's doctrine; hypotheses.
9. Deliver: register delta, README drafts, research record with log, findings, measures and open questions.
State what you did not verify. Do not ratify anything.
```

## 13. Decisions for the authority

| ID | Decision | Position of this brief | Ratified by the authority, 2026-12-09 |
|---|---|---|---|
| R1 | Adopt this brief for W2, with `028` and `032` as pilots | Yes; revise after W2 with its measures | Yes; revise after W2 with its measures |
| R2 | The band's common sources live in the root README, section "Common sources by stage". A node README does not repeat them: its generated block summarises them in one line and lists its overrides | Yes | Yes |
| R3 | Binding 0.3.0: PRP-002 profiles and thirteen class-level roles | Yes, as working positions | Yes, as working positions. The binding is now 0.5.0, which also carries the README projection, the required blocks and the review order |
| R4 | W2 edits the band register one run at a time. Before W3 runs chapters in parallel, decide how the register is partitioned, for instance per-chapter fragments assembled by a tool (new SToST request C17) | Serial in W2; decide C17 before W3 | Serial in W2; decide C17 before W3 |
| R5 | Profile filters of the band references; for instance structure nodes do not inherit ARP4754B or ARP4761A | Yes, subject to W2 | Yes, subject to W2 |
| R6 | A draft README takes `status: draft` and version 0.1.0; `reviewed` follows PRP-002 §6.2 | Yes | Yes |
| R7 | README projection: generated blocks between SToST markers, written by `--project-apply` and checked by lint T9 (binding §6) | Yes | Yes |

## 14. What changed and what stays open

**Changed in 0.4.0.** The authority ratified decisions R1–R7 on 2026-12-09 with the positions of §13; through R3 it ratifies binding 0.5.0 as working positions. PRP-002 v0.3.0, with D1–D7 ratified, replaces v0.2.0 as the README model, and §7 states the two front-matter fields under D2. The inputs of §3 name binding 0.5.0 instead of 0.4.0. The band record is at 0.4.0.

**Changed in 0.3.0.** The re-audit of pull request 5 is arbitrated in SATLAS-AUD-ARB-005. Step 4 gains the date order of acknowledgements, and the README of the node shows the open reviews of inherited references. A drafted README joins `readme_blocks`, so lint T9 requires its block. Binding 0.5.0.

**Changed in 0.2.0.** The review of pull request 5 is arbitrated in SATLAS-AUD-ARB-004: profile only for homes and templates; no inherited reference kept over an unacknowledged event; counts that include the range READMEs. The README projection is new: generated blocks, lint T9, and the root README for the common sources.

**Open.**
- C12, about `navigation` as a profile, which W2 meets on every index node.
- C17, partitioning before W3.
- C18, a verification status in the source records.
- The trial of PRP-002 on its four sample nodes with an A6 reading, still pending from W0.
- The hardening of the generators and the lint, also pending from W0.

## Revisions

| Version | Date | Change |
|---|---|---|
| 0.4.0 | 2026-12-09 | Decisions R1–R7 ratified by the authority (§13); PRP-002 v0.3.0 in the base, §3 and §7; binding 0.5.0 in §3 |
| 0.3.0 | 2026-12-09 | Re-audit of pull request 5 arbitrated (SATLAS-AUD-ARB-005): date order of acknowledgements in §4, required README blocks in §7, §9, §11 and §12 |
| 0.2.0 | 2026-12-09 | Review of pull request 5 arbitrated (SATLAS-AUD-ARB-004). README projection by generated blocks: §4, §7, §9, §11, §12, R2 and R7 |
| 0.1.0 | 2026-12-08 | First issue, for audit |
