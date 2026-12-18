# AMPEL360 · A personal implementation of S-ATLAS

[Programme-agnostic architecture](../../System-of-Systems/readme.md) · [Reference architecture](../../System-of-Systems/docs/ARCHITECTURE.md)

**AMPEL360 — Aircraft Master Programme for the Engineering Lifecycle** is Amedeo Pelliccia’s personal implementation of S-ATLAS. The eWTW study uses synthetic data for the cooling pack in **System 21, Environmental Control · SNS 21-50**. The design choices, software, identifiers and test results below belong to this example. Other programmes define their own profiles.

S-ATLAS is a proposed system-of-systems reference architecture for the aircraft engineering lifecycle. It connects a design change to the work it affects and a published statement to the evidence that justifies it.

> “The support transfers the cooling pack loads to the NHA.”

In our five-aircraft example, that sentence correctly identifies the next higher assembly as the load receiver on three aircraft. On the other two, the loads go to a cabin floor crossbeam. **The incorrect sentence still passes XML validation.** How can a technical author tell which wording applies?

Follow [MSN 003 and 004 through FIRST_FLIGHT and DELIVERY](demonstrators/documentation-21-50/README.md) or [compare the attempts interactively](demonstrators/documentation-21-50/documentation.html). Both source Data Modules are unverified drafts. Only counterfactual checks use simulated dispositions. Their results are confined to the 21-50 support.

Drawing on the neutrality and modularity of [S1000D](https://s1000d.org/), S-ATLAS aims to publish **an exchange contract and a repeatable test for every handoff**. AGES extends that traceability to decisions made earlier in the programme. When assumptions change, it can bring a discarded alternative back for review.

[Navigate the implementation](navigation/README.md) · [Technical reports](docs/REPORTS.md) · [Glossary](#glossary) · [Results and maturity](#results-and-maturity) · [Architecture](#1-reference-architecture) · [AGES and CLDB](#2-ages-and-the-cldb) · [Exchange contracts](#3-exchange-contracts) · [Demonstrators](#4-demonstrators) · [Reproduce](#5-local-reproduction) · [Roadmap](#6-roadmap-and-contributions)

## Lifecycle epochs

[Explore the AMPEL360 phases and their handoffs](docs/Lifecycle_Epochs.md). These phase codes belong to this programme example. The organisation can choose its own sequence and allow work on several epochs at once.

| Common epoch | Local phases | Result |
| --- | --- | --- |
| E1 | LC-A to LC-D | Digital Mock-Up, early maintenance planning, maintainability checks and draft technical publications |
| E2 | LC-E to LC-J | First physical aircraft, test evidence, industrialisation and aircraft-specific documentation for first flight and delivery |
| E3 | LC-K to LC-N | Aircraft in service, digital twin, configuration changes and revised publications |
| E4 | LC-O to LC-Q | Retirement, reuse and material or waste disposition |

**Before first flight**, document Configuration Zero and reconcile the test instructions with the aircraft prepared for flight. **Before each delivery**, verify that the recipient can access the complete released documentation for that individual aircraft, including any late changes. The [21-50 example](docs/Lifecycle_Epochs.md#follow-one-21-50-support) shows why the same text can be correct for MSN 003 and wrong for MSN 004.

## Glossary

| Term | Meaning in this implementation |
| --- | --- |
| **AMPEL360** | Aircraft Master Programme for the Engineering Lifecycle. The 360 represents coverage across the aircraft lifecycle. |
| **AMPEL360 eWTW** | The study of aircraft environmental control in this personal implementation, beginning with 21-50 Cooling. |
| **ECS** | Environmental Control System. The example uses System 21 to organise its information exchanges. |
| **G1** | Synthetic mounting bracket family with ten optional ribs. |
| **X21** | Local exchange profile linking bracket selection, installation records, load paths and publication drafts. |
| **P0** | Local planning stage for data modules and illustrations. |
| **STD / CUSTOM** | Simulated standard and customer-specific installations covering different serial numbers. |
| **SNS** | Standard Numbering System. The S1000D classification used to navigate aircraft systems. |
| **SSOT** | Single Source of Truth. The source authorised to define a particular fact at a given revision. |
| **AGES** | Artificial General Evolutive System. A proposed framework for tracking system identity and reconsidering decisions as conditions change. |
| **CLDB** | Common Latent Database. A rebuildable index of alternatives, assessments and the evidence behind them. |
| **CSDB** | Common Source Data Base. The controlled repository for technical publication objects, revisions and applicability. |
| **NHA** | Next Higher Assembly. The immediate parent of an installed item in a specified product structure. |
| **DM** | Data Module. A unit of technical information identified by a Data Module Code (DMC). |
| **WD05** | S-ATLAS working draft 05. The [signed 21-50 case](demonstrators/wd05-21-50/README.md) tests delivery integrity and the authority behind a decision. |
| **L-BREX** | Lifecycle Business Rules Exchange. The [WD07 study](demonstrators/wd07-21-50/README.md) checks data and intended use against the selected rules. |

<details>
<summary><strong>Full glossary of engineering, publication and research terms</strong></summary>

[Open the S-ATLAS glossary](../../System-of-Systems/docs/GLOSSARY.md) for shared concepts and acronyms.

| Term | Working definition |
| --- | --- |
| Digital thread | Versioned links connecting a requirement to its implementation, supporting evidence and publications in both directions. |
| Latent knowledge | Recorded experience that can regain relevance as requirements, resources, technologies or operating conditions change. |
| Dominated alternative | A feasible option that another feasible option matches or improves on every objective and improves on at least one. |
| Pareto front | The feasible alternatives that no other eligible option dominates. |
| Ratified transition | A change authorised for an identified scope, with predecessor, successor, rationale, evidence, approval, effectivity and date. |
| Autonomous reactivation | Within delegated bounds, software checks a change and reopens a prior alternative for review. The responsible authority decides its disposition. |

</details>

## Results and maturity

| Question | What the local tests establish | What remains open |
| --- | --- | --- |
| [Which alternatives deserve a second look?](#41-when-the-loads-change) | CLDB 0.1.0 passed **50 of 50** checks. At 15% higher loads, all five new Pareto layouts came from previously dominated alternatives. | Physical correlation, uncertainty and authenticated decisions |
| [Which structure receives the load?](#42-when-the-installation-changes) | X21 0.2.0 passed **102 of 102** checks. An independent comparison with structural evidence detected a false statement in schema-valid XML. | Project business rules, live CSDB exchange and release |
| [What must the index remember?](#43-what-the-two-endpoints-miss) | A read-only query matched the Pareto front at **221 load factors**. Comparing only the two endpoint loads would miss **16** layouts. | Validation on different model families and changing objectives |
| [Can a supplier handoff preserve operating conditions?](specs/X21_COOLING_HANDOFF.md) | The System 21 study maps **70 candidate handoffs across ten SNS entries**. Synthetic checks cover metadata and impact propagation. | Real export and reimport between two tools |
| [Can we accept an adverse result?](demonstrators/wd07-21-50/README.md) | **70 cases and 335 checks** distinguish the signed receipt, rule outcome and numerical assessment. | Six of fourteen contracts have common checks only. Physical verification stays open. |
| [Which findings need to be reconsidered?](demonstrators/wd08-21-50/README.md) | In the LB-006 study, repeating **27 of 62** historical checks reproduces the full findings after a proposed rule change. | Different dependency structures and changes to gate membership |

**Authority boundary.** Engineers and configuration managers retain control of the product definition. Publication teams control the CSDB. AGES can propose a review. Only the designated programme authorities can ratify a configuration change or release a publication.

## 1. Reference architecture

The SNS tells a team where to look. A specific installation, revision and applicability determine which records belong together. One cooling function may involve several parts, while a single part may support several functions.

For each subsystem, the [System 21 dossier](studies/system-21/S-ATLAS_21_ECS_v0.1.0.md) follows requirements, design, calculation, production records, verification, certification evidence and publication planning. It identifies the working environments on either side of each proposed exchange.

| Source | Question it can answer |
| --- | --- |
| Requirements and verification records | Which requirement applies and what evidence satisfies it? |
| Product structure and installation records | Which part occurrence is installed, where and on which serial numbers? |
| Structural analysis | Which occurrence first receives the load under the stated conditions? |
| Configuration authority | Which decision was ratified, by whom and for which products? |
| CSDB | Which version of the description applies to this aircraft? |
| CLDB, derived from the above | What did we previously consider, why was it set aside and which evidence should we revisit? |

The [architecture guide](../../System-of-Systems/docs/ARCHITECTURE.md) maps standards, tools, ownership and the five publication functions. The [evolution ontology](../../System-of-Systems/docs/AGES_Evolution_Ontology.md) defines how authorised transitions connect successive configurations of the same system.

## 2. AGES and the CLDB

> AGES preserves engineering experience beyond the validity of individual decisions. Every rejected alternative remains a potentially valuable knowledge asset, available for contextual re-evaluation whenever requirements, resources, technologies or operating conditions evolve.

A programme needs two histories. **Configuration history** records what was authorised for a particular aircraft at a particular time. **Engineering experience** records what was tried, what happened and why a decision made sense then. A review proposal connects the two histories. Once ratified, a transition links the new configuration to its predecessor and preserves the identity of the system through change. The original judgement remains available for its own context.

AGES and the CLDB are S-ATLAS proposals outside the S1000D specification. The CLDB keeps four questions separate.

| Question | What a change requires |
| --- | --- |
| Which candidate? | Resolve the exact geometry and part revision before reusing a result. |
| Under which physical conditions? | Recalculate a changed load case within scope, or stop for review. |
| Against which rule? | Reapply a revised threshold to the recorded response when the evidence still covers it. |
| Compared with which alternatives? | Rebuild the comparison when an option enters or leaves the eligible population. |

Once a user supplies an event, AGES checks its scope and evidence, reuses or recalculates responses, compares eligible alternatives and records a proposal if front membership changes. An unchanged count can conceal a replacement. A missing dependency stops the assessment. The pilot has no background monitor or live approval service.

[CLDB validation report](docs/S-ATLAS_CLDB_v0.1.0.md) · [Data model and five rules](docs/CLDB.md) · [SQLite schema](demonstrators/cldb/CLDB_schema_v0.1.0.sql) · [Review queue](demonstrators/cldb/reports/review_queue.csv)

## 3. Exchange contracts

An **exchange contract** names the source, receiver, information objects, permissible transformations and acceptance criteria. A **repeatable test** supplies a valid case, a deliberate error and a control that should remain unaffected. The recipient records what arrived and why it accepted or challenged the claim.

The publication rule for this example, [SAT-X21-NHA-001](demonstrators/x21/CONTRACT.md), resolves two relationships independently for the same installed support. Product structure supplies `PART_OF`. Structural engineering supplies `TRANSFERS_LOAD_TO`. The author can call the receiver the NHA only when both targets match by item, revision and occurrence in the applicable configuration. Missing, stale or ambiguous evidence stops drafting.

## 4. Demonstrators

### 4.1 When the loads change

The mounting bracket has ten optional ribs, giving **1,024 layouts**. The study compares modelled bracket mass and a production cost index after screening for displacement, nominal stress and fabrication access. B and C each branch from A.

| Scenario | Tip limit | Load factor | Feasible | Pareto | Lightest feasible bracket |
| --- | ---: | ---: | ---: | ---: | --- |
| A · Reference | 0.550 mm | 1.00 | 107 | 19 | 597 · 155.689 g |
| B · Revised threshold | 0.650 mm | 1.00 | 108 | 20 | 341 · 154.287 g |
| C · Higher loads | 0.550 mm | 1.15 | 38 | 5 | 869 · 159.318 g |

In **B**, the same 0.55579 mm displacement becomes acceptable for layout 341. In **C**, all 19 original front members fail. Previously dominated layouts 869, 918, 921, 922 and 937 form the new front. Layout 869 has just **0.00060 mm** of analytical margin. A pass at that precision calls for uncertainty analysis before an engineering decision.

Of 75 changes in verdict, 25 affected front membership. AGES grouped them into two review proposals. Both remain `PROPOSED` with `write_back = 0`. [Inspect the assessments and boundary tests](docs/CLDB.md#validation-and-boundary-cases) or [read the bracket study](docs/S-ATLAS_21-50_AGES.md).

### 4.2 When the installation changes

A separate vibration study compares **two** of the original layouts, each with its own support. On STD, the lighter proposal fails at 16 of 31 frequencies. On CUSTOM, a different cabin damping treatment reduces its peak from 0.3881 to 0.2020 m/s². Both options now pass the same 0.250 m/s² screen. A minimum-mass rule selects the lighter bracket for CUSTOM and preserves the STD rejection.

The vibration test explains **which support was selected**. Separate installation and structural records establish **where its loads go**.

| Evidence | STD · serials 001–003 | CUSTOM · serials 004–005 |
| --- | --- | --- |
| Bracket and support | 682 and SUP-I | 597 and SUP-L |
| Parent assembly | Cooling pack mounting frame | Cooling pack installation assembly |
| First load receiver | Cooling pack mounting frame | Cabin floor crossbeam |
| Draft request → receipt | X21-006 → X21-007 | X21-014 → X21-015 |

**STD draft**  
*The cooling pack mounting frame is the next higher assembly (NHA) of the support. The support transfers the cooling pack loads to the NHA.*

**CUSTOM draft**  
*The support transfers the cooling pack loads to the cabin floor crossbeam.*

A deliberately incorrect CUSTOM draft named the NHA. It passed the S1000D Issue 6 XML schema and the 228 structural checks from the default Business Rules Exchange (BREX) module applied to it. The engineering comparison rejected the claim. Seven current and three historical XML files passed schema validation. Thirteen advisory rules per file remain for manual review. The project BREX and editorial review remain open. All modules are unverified drafts.

[X21 case study](demonstrators/x21/S-ATLAS_X21_v0.1.0.md) · [Inspect the exchange](demonstrators/x21/README.md) · [Follow the evidence](demonstrators/x21/output/load_path_trace.json) · [Open the offline viewer](demonstrators/x21/X21_NHA.html)

### 4.3 What the two endpoints miss

**A design can become competitive even as its own performance worsens.** At +14.6% load, layout 933 dominates 921. At +14.7%, the displacement of both increases. Layout 933 exceeds the limit, removing the last of 29 alternatives that dominated 921. The front still contains five layouts.

We tested a read-only projection of scenario A against 226,304 fresh model responses. Across 221 load factors, the predicted and recalculated fronts agreed. Of the 40 layouts that appeared on a front, 16 appeared only between the endpoints. This shortcut depends on a fixed population, fixed objectives and uniform load scaling in the linear model.

A second test shows what a shortcut can lose. At an intermediate damping of 6,200 N·s/m, the two historical peak frequencies, 45 and 54 Hz, both pass, yet four other tones fail. Retaining only those two frequencies would falsely accept **26 of 881** sampled damping values. Keep the complete evidence accessible and record the conditions under which a derived shortcut is valid.

[Read the experiment](experiments/21-50-windows/README.md) · [Inspect the SQL](experiments/21-50-windows/windows.sql) · [Read the illustrated report](experiments/21-50-windows/S-ATLAS_AGES_CLDB_21-50.md)

### 4.4 From a signed hold to a corrected delivery

The [WD05 bracket experiment](demonstrators/wd05-21-50/README.md) replays 15 deliveries and 16 receipts for 35 knowledge assets. The earlier comfort assessment and the receipt check answer different questions. A receiver can withhold an input because its parts list selects CAB-STD for a CUSTOM study, even before a simulation starts.

1. Follow [event 001](navigation/nodes/event/EVT-2150-001.md) to the held selection, [002](navigation/nodes/event/EVT-2150-002.md) to the correction and [003](navigation/nodes/event/EVT-2150-003.md) to a later retry of the same corrected package.
2. Read [BH0002](navigation/nodes/evidence/WD05-BH0002.md) for the scope of the simulation decision on MSN 004. [FAL receipt 016](navigation/nodes/event/EVT-2150-016.md) admits evidence for editorial review only.
3. Use the **Register** tab of the combined Navigator or download the [standalone register](demonstrators/wd05-21-50/AMPEL360_21-50_Register_WD05.html). Both display a saved snapshot. Follow the [verification instructions](demonstrators/wd05-21-50/README.md#check-the-supplied-snapshot) to check the signed bytes.

### 4.5 From a signed receipt to a verification task

The [historical WD06 trial](demonstrators/wd06-21-50/README.md) applies rules to a copy of the signed evidence. Its [programme vision](AMPEL360_Squared_WD06.md) preserves the terminology of that draft.

1. In [WD07](demonstrators/wd07-21-50/README.md), follow event 004. The receiver accepts the prediction. Layout 597 exceeds the simulated limit in the standard cabin case and meets it in the isolated case.
2. In [WD08](demonstrators/wd08-21-50/README.md), compare event 004 with event 009. Both refer to the same criterion. Change one revision in memory and the combined task goes on hold. The two receipts stay intact.
3. Use the [AGES graph](demonstrators/ages-21-50/README.md) to trace an earlier rejection to a new review proposal. Six reactivations lead to two proposals in this fixture. No aircraft configuration is ratified.

### 4.6 A design assistant in FreeCAD

Ask to reduce a rib by 0.30 mm. There are two candidates. In the [FreeCAD study](demonstrators/freecad-21-50/README.md) the host captures the engineer’s selection independently. Changing either rib removes 262.50 mm³, so the validator checks the location and geometry of both ribs. It also checks the four bores and the mounting plates after STEP export and reimport.

Open the [offline 3D viewer](demonstrators/freecad-21-50/S-ATLAS_FreeCAD_21-50.html) to compare both outcomes. This new synthetic example has no mapping to layout 597. The CAD runs are real, the dialogue is scripted and structural assessment remains open.

## 5. Local reproduction

The [21-50 verification guide](demonstrators/README.md) provides one command for the signed WD05 snapshot, WD06 and WD07 replays, WD08 experiments and AGES checks.

The [WD05 verification suite](demonstrators/wd05-21-50/README.md#reproduce-the-checks) runs separately from X21. Use a virtual environment outside the repository so the offline build includes only study material. The [application note](demonstrators/wd05-21-50/AMPEL360_21-50_Application_Note_WD05.md) documents the synthetic identities, evidence and limits.

From the AMPEL360 directory, use Python 3.10 or later with SQLite 3.38 or later and JSON support. The following three commands use the standard library. The reference environment used CPython 3.13.2 on Windows.

~~~sh
python demonstrators/cldb/validate.py
python experiments/21-50-windows/check_projection.py
python experiments/21-50-windows/reactivate.py --previous 1.146 --factor 1.147
~~~

Expect 50 passing checks, 221 matching fronts and a review proposal where 921 replaces 933. For the X21 exchange, use a separate virtual environment and run the following from the AMPEL360 directory.

~~~sh
python -m pip install -r demonstrators/x21/requirements.txt
python demonstrators/x21/verify.py
~~~

The archived test suite contains 102 checks. A strict comparison of the original floating-point records can return `REPLAY_MISMATCH` on another platform. For this edition, a fresh Linux run passed all 102 checks and reproduced all ten XML files exactly. See the [reproduction guide](docs/REPRODUCE.md#x21-exchange-and-publication) for the numerical difference and the fresh-build commands. This replay compares XML hashes with saved reports. Repeating schema and business rule checks needs separately supplied Issue 6 resources. The [reproduction guide](docs/REPRODUCE.md) covers those checks, event replay, the vibration study and the original search benchmark.

## 6. Roadmap and contributions

**Next exchange test.** A supplier reports the expected cooling capacity in kW at the correct operating-point ID, but the measured inlet humidity differs. The receiver should keep verification open, flag affected 21-50 and 21-90 publication entries and leave an independent 21-20 entry unchanged. The [proposed contract](specs/X21_COOLING_HANDOFF.md) sets out the acceptance criteria.

**Why sustainability depends on the evidence.** A pack can appear more efficient simply because it had less moisture to remove. A lighter bracket can require a heavier installation. The observed 6.942 g difference covers the bracket alone. Any claim of lower energy use or emissions needs an equivalent mission, a system boundary and measured or validated performance.

| Research question | Evidence and next step |
| --- | --- |
| What does correct data linkage contribute? | [Humidity experiment](experiments/21-50-neural-humidity/README.md) · Correct linkage reduced synthetic power prediction error by 87.4% versus mean imputation. Mean prediction spread across seeds rose from 0.065 to 0.069 kW. |
| Does quantum search help here? | [QAOA benchmark](experiments/21-50-qaoa/README.md) · With 320 proposals per run, annealing recovered all 19 trade-offs in 20 of 20 runs and simulated QAOA in 18. No quantum advantage was established. |
| Can a digital twin support operational decisions? | [Digital twin requirements](docs/DIGITAL_TWIN_ALIGNMENT.md) · Link the actual installation to time-stamped state estimates, sensor quality, uncertainty and model validity. |
| Does the lighter design reduce lifecycle impact? | [Sustainability and multi-objective optimisation](docs/SUSTAINABILITY_AND_MDO.md) · Compare equivalent missions and finished installations. [Build orientation](specs/ALM_BUILD_ORIENTATION.md) is a proposed manufacturing test. |

**Contribute one reproducible handoff.** Identify both tools, their versions, specification editions and the facts that must survive. Include a small shareable example, a deliberate error, an unaffected control and the evidence returned by the receiver. For an AGES case, name the earlier decision, the changed assumption, what can be reused and who can authorise the outcome.

---

**Concept and founding proposal** · Amedeo Pelliccia  
**Personal implementation by Amedeo Pelliccia** · AMPEL360 — Aircraft Master Programme for the Engineering Lifecycle  
**Study scope** · AMPEL360 eWTW, System 21 Environmental Control  
**Status** · Independent research. All configuration decisions, operational use and publication releases require the responsible programme authorities.
