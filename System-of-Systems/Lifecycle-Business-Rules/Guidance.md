# Lifecycle Business Rules · Discipline guides

[WD07 technical specification](../Technical-Specification/S-ATLAS_Technical_Specification_WD07.md) · Part 5 companion · Informative

**Choose the decision first.** A design engineer may need a geometry export for analysis and a drawing for assembly. The same source revision can serve both requests. The analyst needs coordinate frames and boundary conditions. The assembler needs installed orientation and the applicable work instruction. Give each recipient the rules for that use.

[Stage map](#1-stage-map) · [Guide catalogue](#2-guide-catalogue) · [Worked entries](#3-worked-entries) · [Revision review](#4-revision-review)

## 1. Stage map

The Aircraft Products Lifecycle Model (APLM) groups work by the intended result. Each organisation maps its own phases to those results. An activity code identifies the work a sender or recipient performs. The examples below grant no approval privileges and prescribe no sequence.

| Epoch and intended result | Relevant activities | Question for the receiving team |
| --- | --- | --- |
| E1 / Concept comparison | CPT, REQ, ANA | Do competing concepts use the same mission, service unit and environmental boundary? |
| E1 / Preliminary design | REQ, ARC, ANA, CMP | Can we trace the allocation, interface assumptions and proposed compliance method to the same concept? |
| E1 / Detailed design and digital mock-up | ARC, DES, ANA, VER | Which occurrences and source revisions define the model to verify? |
| E1 / Early maintenance engineering and technical publications | REQ, DES, VER | Can the maintainer reach, inspect and remove the item? Which source revisions support the proposed task, illustration and applicability? |
| E1 / Virtual and rig verification of the definition | DES, ANA, VER | Can we distinguish a modelling discrepancy from a measured failure on the rig? |
| E2 / Prototype and test assembly | REL, MFG, PRD, VER | Which test definition was authorised, what was built and where does the prototype differ from the production candidate? |
| E2 / Before first flight | DES, VER, REL, PUB | Is Configuration Zero documented? Have all differences on the planned flight aircraft been assessed against the applicable instructions and limitations? |
| E2 / Ground and flight test evidence | VER, ANA, CMP | Which test conditions, permissions and instrument records apply to this run? |
| E2 / Type certification evidence | VER, CMP, REL | Which claims remain open and which design revision does each recorded decision cover? |
| E2 / Manufacturing process and tooling | DES, REL, MFG | Does the planned process correspond to the applicable released design? |
| E2 / Supply chain and first article records | MFG, PRD, VER, REL | Which part, revision, supplier and process does the inspection cover? |
| E2 / Before each aircraft delivery | PRD, FAL, PUB, REL | Does the complete released set match the actual aircraft and can the intended recipient retrieve each required issue? |
| E3 / Aircraft in service and its digital twin | Service context only | Which installation records support the twin at the specified time? Which observations are stale or missing? |
| E4 / Retirement and material recovery | Retirement context only | Can each removed item or material lot be traced to its disposition, including any unresolved quantity? |

Use the WD07 activity catalogue for code definitions. `PUB` covers publication intake. The [WD08 documentation checks](../Lifecycle-Architecture/Documentation_Readiness.md) use separate evidence of release and availability. Operational rules for E3 and E4 remain outside this profile.

Configuration control applies throughout. An E1 analysis can support an E2 build while the wider digital mock-up remains open. Check the applicable revision, interfaces and authorised scope for the item being built. An E3 service finding can reopen E1 design work. Preserve the recorded installation until the actual change is evidenced.

### Documentation completeness for a specific use

> An aircraft configuration is incomplete until its applicable technical documentation is complete, verified and available for its intended use.

The [WD08 documentation profile](documentation_rules.json) uses the [L-BREX 0.7 interpreter](engine07.py). Each invocation selects one gate. A programme must specify the required issues independently of the files received. Retain the exact source revisions, evidence and findings for each attempt. A later correction creates a new assessment.

| Rules | Receiving task | What the reviewer must recover |
| --- | --- | --- |
| LB-910 | Restrict the run to a documentation assessment. Block a request to authorise an event. | Requested use, mode and attempted action |
| LB-911–913 | Check the scope of every record, the exact set of required issues and the time of the assessment. | Event ID, aircraft, configuration, recipient, requirement revision, issue lists and observation window |
| LB-914–916 | Check identity, payload integrity, applicability, access, engineering meaning and verification for the intended use. | Evidence tied to the exact source bytes, expected and observed statements, verification and disposition records |
| LB-917–918 · `FIRST_FLIGHT` | Document Configuration Zero and reconcile the test installation. Check the controlled flight and ground instructions. | Comparison endpoints, disposition of differences and the test issue list |
| LB-919–920 · `DELIVERY` | Reconcile the complete, released set for the individual as-delivered aircraft. Repeat on each delivery. | MSN or equivalent identifier, final configuration, issue status and access for the intended recipient |

The [adapter](documentation_gate.py) derives exact set comparisons, timestamps and bindings. The interpreter retains rule IDs, observed facts, failed predicates and missing fields. Missing evidence holds the check. A prohibited use returns `BLOCK`. Only `PASS` maps to `DOCUMENTED` for the assessed scope. A CSDB receipt establishes intake alone.

This is a test-only profile. The host must authenticate sources, identify the authorised reviewer, resolve the complete applicable list and substantiate each verification claim. The profile does not sign a release or change the 34 open WD07 decisions.

## 2. Guide catalogue

Each row gives a starting point for a discipline lead. The numbers are row references. The last column cites existing S-ATLAS decision points. A programme can combine guides, split them by work environment or issue several views of one controlled rule.

For each selected guide, identify the owner, revision, applicable product and task, permitted tools and versions, authoritative inputs, transformations, required evidence and exception route. For each check, record whether software, a person or both perform it. The examples below describe proposed checks. They do not claim executable coverage in the demonstrator.

**Using the lifecycle governance engine.** Start with an approved decision in the governance record. The guide explains the action to the producer and reviewer. Where a condition can be evaluated from defined facts, link it to a versioned L-BREX rule and to the receiving contract. Retain the source of each fact and the result of the check. Identify any remaining judgement explicitly so that a successful automated check cannot silently close it.

### Definition and representation

| Discipline and guide | Producer instructions and environment | Receiving check | Accountable judgement and decision points |
| --- | --- | --- | --- |
| 01 · Requirements writing | In the requirements register, give each obligation an ID, subject, condition, measurable criterion and verification method. Separate rationale from the obligation. | Resolve the parent and method. Check units, bounds and missing conditions. | The requirements lead reviews ambiguity and feasibility. SAT-DP-001, SAT-DP-004 |
| 02 · Systems modelling | In the architecture model, name each port and identify direction, owner, units and operating mode on interface diagrams. | Match both ends of each allocated interface by revision and mode. | Interface owners agree operating assumptions. SAT-DP-001, SAT-DP-002 |
| 03 · Configuration and numbering | In the configuration register, distinguish part, occurrence, serial and revision. Preserve native identifiers and their namespaces. | Resolve a binding in both directions. Check that a retry preserves its TCNs and a correction receives fresh ones. | The configuration lead resolves collisions and proposed effectivity changes. SAT-DP-010, SAT-DP-011, SAT-DP-012 |
| 04 · Mechanical design and drawing | In CAD, identify datums, units, tolerances, material and installed occurrence. Declare the governing model or drawing and export settings. | Import the exchange view. Compare contracted dimensions and coordinate frames against the identified source. | The design lead evaluates acceptable geometric loss. SAT-DP-003, SAT-DP-008 |
| 05 · Engineering graphics | In the illustration tool, retain view direction, source revision, callout keys and line conventions. Distinguish assembly links from physical interfaces in the legend. | Resolve every callout against the applicable parts selection. Check that the legend survives export. | The illustrator and engineer review visibility and possible misinterpretation. SAT-DP-002, SAT-DP-003 |

### Analysis and implementation

| Discipline and guide | Producer instructions and environment | Receiving check | Accountable judgement and decision points |
| --- | --- | --- | --- |
| 06 · Structural analysis | In the analysis repository, label mesh regions, load cases, axes, units, restraints, material curves and solver settings. Identify the physical load receiver. | Match the loaded occurrence and restraint interfaces to the design. Compare a repeat run against agreed tolerances. | The stress engineer judges idealisation, convergence and model limits. SAT-DP-002, SAT-DP-004 |
| 07 · Thermal and fluid analysis | In the simulation environment, label inlet and outlet conditions, humidity basis, fluid properties, time window and operating point. | Check compatible units, reference states and time bases before comparing curves or energy totals. | The analyst reviews transient behaviour and uncertainty. SAT-DP-003, SAT-DP-004 |
| 08 · Electrical design | In the wiring database, label nets, pins, connector views, power sources, return paths and applicable variants. | Reconcile terminal identities and viewing direction between the schematic and the connection list. | The electrical lead reviews segregation and failure propagation. SAT-DP-002, SAT-DP-005 |
| 09 · Software development | In version control, identify source revision, target, toolchain, dependencies, build options and tests. Distinguish delivered software from engineering scripts. | Rebuild in the declared environment and compare outputs using the agreed method. Bind each result to its build. | The software lead evaluates differences and target suitability. SAT-DP-008, SAT-DP-009, SAT-DP-016 |
| 10 · AI-assisted work | In the authorised workspace, record permitted use, model revision, instruction template, source revisions, output and reviewer. Mark generated text as a proposal. | Check access boundaries and resolve each factual citation to the applicable source. | A named specialist judges meaning and any proposed reuse. SAT-DP-001, SAT-DP-006, SAT-DP-014 |

### Assurance and disposition

| Discipline and guide | Producer instructions and environment | Receiving check | Accountable judgement and decision points |
| --- | --- | --- | --- |
| 11 · Safety assessment | In the hazard register, identify the function, failure condition, assumptions, mitigation and dependency links. Label logic diagrams consistently. | Locate assumptions affected by a changed interface and retain an unaffected comparison case. | The safety lead evaluates completeness and residual concerns. SAT-DP-004, SAT-DP-005 |
| 12 · Verification and validation | In the test system, separate expected behaviour, observations and assessment. Identify requirement, article, method, run and instrument status. | Check comparability and retain a valid failed test with its conditions. | The verification lead decides whether the evidence supports the criterion. SAT-DP-004, SAT-DP-007 |
| 13 · Certification evidence | In the compliance matrix, link each claim to the applicable basis, method, evidence revision, exceptions and finding status. | Verify scope, decision references, delegation and historical signature evidence. | The competent authority determines the finding within its remit. SAT-DP-006, SAT-DP-018, SAT-DP-019 |

### Production and publication intake

| Discipline and guide | Producer instructions and environment | Receiving check | Accountable judgement and decision points |
| --- | --- | --- | --- |
| 14 · Manufacturing planning | In process planning, map design occurrences to manufacturing items, operation numbers, tools and inspection points. | Reconcile the design and manufacturing bills of materials, including splits, substitutions and omissions. | The industrial lead reviews process suitability and deviations. SAT-DP-002, SAT-DP-003 |
| 15 · Additive manufacture | When selected, record orientation, build file, material lot, machine, parameter set, post-processing and inspection route in the build record. | Verify the controlled file digest and trace the individual part to its build and material history. | The process owner assesses departures from the qualified scope. SAT-DP-004, SAT-DP-016 |
| 16 · Assembly instructions | In the work instruction editor, order operations, label views and reference tools, consumables, limits and prerequisites at the relevant step. | Resolve every referenced revision and confirm orientation and work location against the build plan. | The assembly lead reviews access, sequence and clarity at the station. SAT-DP-003, SAT-DP-009 |
| 17 · Quality and inspection | In the quality system, link each characteristic to its drawing zone, criterion, measured value, equipment and item identity. | Reconcile results, open findings and concessions against the inspection scope. | The designated authority disposes of a discrepancy. SAT-DP-004, SAT-DP-006 |
| 18 · Final assembly | In the installation register, identify aircraft, station, serial, occurrence, modifications, deviations and work records. | Compare actual installation with the released scope. Verify journal continuity and checkpoint custody. | The responsible installation team resolves discrepancies. SAT-DP-002, SAT-DP-017 |
| 19 · Technical publication inputs | In the CSDB intake queue, preserve source references, applicability, restrictions and affected publication candidates. Keep engineering information classes distinct from publication information codes. | Verify each proposed assertion against the installed scope and permitted use. Preserve restrictions in the receipt. | The publication authority controls subsequent Data Module identification and release. SAT-DP-013, SAT-DP-015 |

## 3. Worked entries

These illustrative guide entries show how one decision can support different work instructions and checks. Their values are local examples. The adopting programme records its own answers and test evidence.

### A. Which structure receives the load?

**Scope.** Mechanical design to structural analysis, with a later illustration impact. Apply SAT-DP-001, SAT-DP-002 and SAT-DP-004.

**Authoring instruction.** For each mounting occurrence, identify the next higher assembly (NHA) from the product structure and the physical load receiver from the mechanical interface definition. Cite both revisions. In the drawing legend, use separate symbols for assembly membership and load transfer.

| Controlled input | Candidate restraint | Expected review result |
| --- | --- | --- |
| NHA A, load receiver B | B | The identity check succeeds. The analyst still reviews the restraint model. |
| NHA A, load receiver B | A | Hold the analysis input. Return the interface reference and the conflicting selection. |
| NHA A, load receiver A, both independently supported | A | The identity check succeeds. Equality is allowed. |
| NHA A, load receiver unknown | A | Request interface evidence. Leave the structural assessment unevaluated. |

**Evidence.** Preserve both source references, the selected occurrence, the comparison, the reviewer and the receipt. If the sender corrects an issued extract, link its new package and bindings to the originals. A change to the illustration alone can trigger a graphics review without changing the interface definition.

### B. Can an AI assistant draft an installation statement?

**Scope.** Editorial preparation from controlled installation records. Apply SAT-DP-001, SAT-DP-006, SAT-DP-014 and SAT-DP-015. Assume the programme permits drafting in a restricted workspace and permits only references to the source records in the CLDB.

**Authoring instruction.** Supply an authorised extract for one aircraft and one occurrence. Request a draft sentence and a separate list of claims with source locations. Preserve the exact input and output in the authorised workspace under its retention policy. Record the model and template revisions. Keep the draft outside released content.

| Source or condition | Generated claim or request | Expected review result |
| --- | --- | --- |
| Installation record R7, aircraft 041, item P at station S | “Aircraft 041 has item P at station S.” | The structured fields agree. A reviewer checks the sentence against R7. |
| Same record | “All aircraft have item P at station S.” | Hold the claim. The scope exceeds the evidence. |
| Same record, no load-path evidence | “Item P transfers loads to the primary structure.” | Withhold the statement pending an applicable interface definition. |
| Workspace lacks permission to receive R7 | Request to draft from R7 | Stop before sending the extract. Record the denied request within policy. |

**Evidence.** Reapply deterministic checks to the saved structured claims, cited records and rule revisions. A fresh generation is a separate attempt and can produce different text. Record the specialist's assessment, any correction and the independent editorial decision. Index only authorised references in the CLDB.

## 4. Revision review

When a guide changes, identify the underlying decision, affected contracts and prior uses. Compare the old and proposed revisions using one permitted case, one conflicting or incomplete case and one unaffected control. Record separately whether the programme decided the rule, implemented the check and verified its behaviour. Preserve earlier outcomes under their original revisions. AGES may propose reassessment. The responsible authority decides which uses to reopen.
