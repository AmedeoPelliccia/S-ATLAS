# AMPEL360 · Cooling pack bracket from concept to the FAL

**S-ATLAS application note · Working draft 05 · 17 December 2026**

AMPEL360 — Aircraft Master Programme for the Engineering Lifecycle is Amedeo Pelliccia’s personal experimental implementation. This example tests identification, storage and transfer of information for the 21-50 cooling pack bracket. All new code allocations and physical records are synthetic. No flight hardware, CAD conversion, structural calculation, inspection or production release is claimed.

[Specification](../../../../System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD05.md) · [Interactive register](AMPEL360_21-50_Register_WD05.html) · [Storage](#1-where-the-records-live) · [Codes](#2-read-the-three-codes) · [Development](#3-from-concept-to-final-assembly) · [Transfers](#4-delivery-register) · [Correction](#5-investigate-a-held-package) · [FAL](#6-close-the-example-at-the-fal) · [KAM catalogue](#annex-a-knowledge-assets) · [Signed evidence](#7-read-the-signed-evidence) · [Checks](#annex-b-repeat-the-checks)

**WD05 result.** The receiver signed the original hold, the corrected intake and a later retry as separate events. The configuration authority signed a single simulation-only disposition for MSN 004. The recording of that disposition grants no right to manufacture, install or publish. All people, credentials and event times in this example are fictitious.

**Try this lookup.** Search for `TCN-AMPEL360-0000000009`. It identifies the corrected parts list for the CUSTOM study. Follow its earlier TCN to see why the first exchange was held. Search for `TB0001` to see where the design model is reused. The same geometry participates in the first attempt, the corrected delivery and manufacturing planning.

## 1. Where the records live

| What to find | Common database or controlled environment | Example |
| --- | --- | --- |
| KAM and KAMC | The responsible **SSOT** holds the exact revision. The source varies by discipline. | CAD in PLM, exporter in source control, comfort specification in requirements management, station log in manufacturing execution. |
| CEP and CEPC | The **CLDB** retains the delivered snapshot, including unsuccessful exchanges. The issuing SSOT keeps the dispatch evidence. | The original and corrected deliveries remain accessible under separate codes. |
| TCI and TCN | The configuration register in the **SSOT** controls the assignment. The CEP carries the binding. The **CLDB** indexes the lineage. | The earlier and later TCNs both refer to the same parts-list KAMC at revision 04. |
| Handoff and receipt | The dispatch and receiving journals supply authoritative events. The **CLDB** retains the trace. | A retry adds an event for the same CEPC and TCNs. |
| Publication intake | The **CSDB** receives references and restrictions from the final package. The CLDB indexes the receipt. | One review-only intake covers the test installation on MSN 004. No DM has been released. |

The included database uses separate tables in a single demonstration file. It models these roles without claiming production isolation or access control. Its snapshots describe the metadata supplied in this exercise. They do not contain native CAD files, solver data or signed approvals.

## 2. Read the three codes

| Object | Worked code | Interpretation |
| --- | --- | --- |
| KAMC | `KAM-AMPEL360-00-21-50-0100-TB0001` | First detailed geometry container for this subject. Its local IEC designation is `&TB0001`. The revision is stored separately as 03. |
| CEPC | `CEP-AMPEL360-00-21-50-0100-DES-ANA-01-000002` | Issued package 2, design to analysis, use 01 for structural preparation. The contract is `CTR-DES-ANA-01` revision 01. |
| TCN | `TCN-AMPEL360-0000000007` | Registered link between the two codes above. The number remains unchanged when the same delivery is retried. |

**Product address.** `AMPEL360` identifies the example namespace. `00` groups common product definitions. `21-50` identifies Cooling within Environmental control. `0100` is the local bracket definition. Neither the family field nor the bracket number is prescribed by S1000D. The installed occurrence, part number, layout, serial applicability and design status stay in the controlled record. The demonstration uses the same issuer and product namespace.

**Information classification.** The last six characters of the KAMC combine two ICC letters with an opaque four-digit discriminator. The classifier considers the content of each asset, independently of its stage or file extension. This is a proposed profile of IEC 81355-1:2024. The following distinctions affect this example.

| Decision | Allocation in this example |
| --- | --- |
| Two technical specifications | `DB0001` explains the allocated comfort criterion. `DB0002` explains the structural design basis. Both describe project engineering intent. A governing regulation or external standard would require a separate classification review. |
| Four views of the same bracket | `TA0001` describes the outline, `TB0001` the part detail, `TC0001` its fabrication geometry and `TL0001` its assembly. A change of file format alone creates no new KAM. |
| Python and CAD | `FT0001` contains the controlled generator. The STEP output represents the design KAM `TB0001`. Build metadata accompanies the controlled generator. |
| Two kinds of BOM | `PB0001` counts components. `PA0001` enumerates material inputs. `PB0002` records the actual installed items for the demonstration. |
| Test and release | `BQ0001` plans the work. `DC0001` describes how to perform it. `WT0001` records events. `QC0001` assesses the criterion. `QE0001` concerns part conformity. Each has a separate owner or purpose. |

The stage codes, use codes and counters are local choices. Project-assigned KAMCs, CEPCs and TCNs exclude I and O. Source references such as `CAB-ISO` retain their existing spelling. A type label such as TCI is not an identifier value. The identifier policy remains separate from the S1000D business rule register.

## 3. From concept to final assembly

This example contains **35 KAMs in 11 originating stages**, **15 CEPs**, **67 TCIs** and **16 handoff events**. PUB receives the last delivery. It is the boundary of the exercise. In the table, a short label such as `FT0001` is the ending of a KAMC within the single address defined above.

| Origin | New assets by KAMC ending | Decision |
| --- | --- | --- |
| CPT · Concept and operating need | `FA0001` pack mounting context · `TA0001` candidate bracket envelope | Define which behaviour the system must deliver and how the end user will judge it. |
| REQ · Requirements and validation | `DB0001` comfort requirement specification · `DB0002` structural design basis · `BQ0001` verification plan | Validate the constraints, scope and acceptance logic with the responsible roles. |
| ARC · Architecture and interfaces | `LU0001` support placement · `MB0001` mechanical interface and load path · `RB0001` equipment protection study | Agree the allocation and name each occurrence, load path or port. |
| DES · Detailed design | `TB0001` bracket detail geometry · `FT0001` python step exporter · `PB0001` engineering parts list · `BH0001` ordered change stack · `DA0001` candidate material properties | Resolve the proposed configuration and export the required views. |
| ANA · Analysis and optimisation | `DB0003` structural model definition · `DD0001` predicted response study · `DD0002` alternative comparison | Demonstrate reproducibility and applicability before comparing results. |
| VER · Verification and validation | `DC0001` verification procedure · `WT0001` test execution log · `QC0001` comfort verification assessment | Check comparability. Retain valid failures and unresolved evidence. |
| CMP · Compliance evidence review | `QC0002` claim and evidence review | Link the claim to its method and evidence. Escalate unresolved findings. |
| REL · Design release decision | `BH0002` configuration disposition | Record the decision for the intended build. A technical pass cannot grant release. |
| MFG · Industrialisation | `TC0001` fabrication geometry · `PA0001` material allocation · `DC0002` manufacturing instruction · `TL0001` assembly geometry · `DC0003` fal work instruction · `BQ0002` production inspection plan | Reconcile the build plan with the applicable design definition. |
| PRD · Part production and inspection | `WT0002` part build history · `QC0003` part inspection result · `QE0001` part conformity record | Match the physical output to the applicable build plan and address deviations. |
| FAL · Final assembly line | `WT0003` installation record · `PB0002` as-built installed parts · `QC0004` installation check · `QE0002` assembly conformity status · `BH0003` publication impact notice | Reconcile actual installation, product effectivity and evidence with the released definition. |

**What varies with the system?** A passive bracket needs detailed geometry, a load path and installed evidence. The Python exporter is an engineering tool. An electric compressor would also need electrical and thermal definitions, performance characteristics and bench records. An embedded controller would need its own software baseline, signal definitions, hardware compatibility and loading evidence. Each would have its own product address and contract. The code grammar remains the same. Additive manufacture would call for process-specific evidence if selected.

## 4. Delivery register

Each row resolves to one archived CEP in the CLDB. The registry identifies each KAM’s original SSOT. The serial is an identifier. The order below follows dependencies. Early serials 1–3 preserve continuity with WD03. The receiver combines deliveries where the task needs independent evidence.

| CEPC | Intended use | Receiver action | Metadata |
| --- | --- | --- | --- |
| `CEP-AMPEL360-00-21-50-0100-CPT-REQ-01-000004` | Validate the mounting need · 2 TCIs | Confirm the boundary and access envelope before allocating any targets. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-REQ-ARC-01-000005` | Allocate constraints · 3 TCIs | Require named quantities, units, conditions and proposed verification methods. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-ARC-DES-01-000006` | Start bracket design · 5 TCIs | Resolve mounting position, receiver, interface and equipment hazards. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-DES-ANA-01-000001` | Prepare structural simulation · 6 TCIs | Hold on the STD support in a CUSTOM extract. Preserve the attempted delivery. | HELD |
| `CEP-AMPEL360-00-21-50-0100-DES-ANA-01-000002` | Prepare structural simulation · 6 TCIs | Resolve the CUSTOM support. Check the six required bindings before analysis. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-DES-ANA-02-000007` | Complete analysis inputs · 2 TCIs | Match material and structural basis to this study. Join with the corrected geometry package. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-ANA-VER-01-000003` | Review predictions · 4 TCIs | Check the common excitation, observation point, scope and alternative population. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-REQ-VER-01-000008` | Check verification coverage · 3 TCIs | Match the plan and acceptance basis independently of the predictions. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-VER-CMP-01-000009` | Review the evidence set · 5 TCIs | Distinguish predicted response from measurement. Keep physical evidence open. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-CMP-REL-01-000010` | Review selection and limitations · 4 TCIs | Trace the decision to evidence. Keep real manufacturing authorisation blocked. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-REL-MFG-01-000011` | Prepare the industrial plan · 6 TCIs | Match selected definition, material and installed interface to the simulated scope. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-MFG-PRD-01-000012` | Plan part manufacture · 5 TCIs | Reconcile process references, drawing, material and plan with the decision. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-MFG-FAL-01-000013` | Plan station installation · 5 TCIs | Verify work instruction and assembly view against the installation and release scope. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-PRD-FAL-01-000014` | Accept the part at the station · 4 TCIs | Check mock serial, build history, inspection and status against station prerequisites. | MATCH |
| `CEP-AMPEL360-00-21-50-0100-FAL-PUB-01-000015` | Assess publication impact · 7 TCIs | Resolve MSN, installed support, actual load receiver, restrictions and sources. Permit intake review only. | MATCH |

**MATCH** is the expected result of the limited metadata screen in this example. It does not assert that the engineering checks listed above were performed. The mock project continues to illustrate the remaining stages. Real release and manufacture remain blocked because the engineering evidence has not been produced. **HELD** records an actual conflict in the synthetic inputs.

The analysis owner needs both the corrected `DES-ANA-01` package and the `DES-ANA-02` material and structural basis. An earlier six-KAM delivery remains a valid transfer unit even when other inputs are needed to run the solver. The FAL likewise needs the planned assembly definition from manufacturing engineering and the part record from production.

## 5. Investigate a held package

The early case specifies layout 597 and the CUSTOM configuration `CR-002`, MSNs 004–005. A shared BOM at revision 04 can yield two different extracts. For an otherwise valid design, choosing the wrong support changes the boundary conditions.

| Earlier TCN ending | Corrected TCN ending | KAMC ending and revision | Role |
| --- | --- | --- | --- |
| `0000000001` | `0000000007` | `TB0001` · r03 | Bracket detail geometry |
| `0000000002` | `0000000008` | `FT0001` · r02 | Python STEP exporter |
| `0000000003` | `0000000009` | `PB0001` · r04 | Engineering parts list |
| `0000000004` | `0000000010` | `BH0001` · r02 | Ordered change stack |
| `0000000005` | `0000000011` | `DB0001` · r01 | Comfort requirement specification |
| `0000000006` | `0000000012` | `MB0001` · r02 | Mechanical interface and load path |

All TCNs above start with `TCN-AMPEL360-`. The two columns belong to `DES-ANA-01-000001` and `DES-ANA-01-000002`, respectively.

1. `EVT-2150-001` reports the wrong occurrence. The earlier BOM TCN ending in 3 resolves to `CAB-STD`. The interface requires `CAB-ISO`. Hold the package and preserve it in CLDB. Do not assign a physical FAIL.
2. `EVT-2150-002` contains the corrected selection under the TCN ending in 9. The source revision and CAD definition are unchanged. The new CEPC gives all six pairs fresh TCNs. Each successor points to its predecessor.
3. `EVT-2150-003` retries the corrected package. It creates no additional TCI or duplicate engineering conclusion.

### Distinguish the old engineering result from the new transfer test

The earlier X21 synthetic study used a comfort limit of 0.250 m/s². Layout 597 on the STD support reached 0.388123 m/s² and failed. On the CUSTOM support the same layout reached 0.201951 m/s² and passed the simulated criterion. Those are historical results from WD03. The WD05 replay does not rerun them. CLDB preserves both interpretations with their original scopes. An AGES review can find the earlier rejection without treating it as permission to install a part.

## 6. Close the example at the FAL

The FAL portion narrows the illustration to **MSN 004**, bracket serial `BRK-004`. The serial, article and station records are invented for the example. No effectivity for MSN 005 is inferred from this installation.

**Final CEPC** · `CEP-AMPEL360-00-21-50-0100-FAL-PUB-01-000015`

| TCN | KAMC ending | Source selected for the handover |
| --- | --- | --- |
| `TCN-AMPEL360-0000000061` | `WT0003` | Installation record |
| `TCN-AMPEL360-0000000062` | `PB0002` | As-built installed parts |
| `TCN-AMPEL360-0000000063` | `QC0004` | Installation check |
| `TCN-AMPEL360-0000000064` | `QE0002` | Assembly conformity status |
| `TCN-AMPEL360-0000000065` | `BH0003` | Publication impact notice |
| `TCN-AMPEL360-0000000066` | `MB0001` | Mechanical interface and load path |
| `TCN-AMPEL360-0000000067` | `BH0002` | Configuration disposition |

The CSDB intake reviewer checks whether the selected support, next higher assembly (NHA) and physical load receiver are supported by the same installed occurrence and revision. If the NHA differs from the receiver, preserve both references. Withhold any unsupported load-transfer statement. Under the historical CUSTOM example the cabin floor crossbeam receives the load. Only the source and applicability review belongs here. DMC allocation, authoring, review and release follow the publication project rules.

## 7. Read the signed evidence

**Question for the auditor.** Did the original parts list change, did someone replace the hold, or did an authorised receiver record a new decision for a new selection? The following trace is available in the offline register and in the evidence directory of the ZIP.

| Journal position | Event suffix | Package suffix | Signed outcome | Effect |
| --- | --- | --- | --- | --- |
| 4 | 001 | 000001 | HELD | The BOM extract contains CAB-STD. The mechanical interface requires CAB-ISO. Hold the simulation input. |
| 5 | 002 | 000002 | ACCEPTED | The corrected BOM selects CAB-ISO. A new CEPC and six new TCNs preserve the earlier issue. |
| 16 | 003 | 000002 | ACCEPTED | The delivery retry references event 002 and the same dispatch digest. It adds a receipt without a second package or a second authorised effect. |

The journal sequence follows the input list, including a late retry. The event suffix is an identifier. Simulation receiver `R-ANA` (Sara Aster, test 03) signs these three receipts. Her receiving permission cannot be used to sign the configuration disposition.

### 7.1 Delivered content

The issuer and receiver bind the bytes of 72 files for 67 TCIs and 35 KAMs. The set contains 38 distinct byte sequences and 34,985 delivered bytes including copies. The native study representation is a JSON centreline model. A Python exporter and its generated STEP wireframe are each hashed independently. The [payload guide](PAYLOADS.md) describes the geometry transfer test and limitations.

| Binding | SHA-256 of PB0001.csv at revision 04 |
| --- | --- |
| TCN ending 03 · CAB-STD | `e9489181c6c6e6c7514b45f73d68b8cef8276b0dcf649c4d1fbb92040bd21347` |
| TCN ending 09 · CAB-ISO | `553d88ebe05026c6118031beb8442ad4792ca8db0328c1ae5f094894dbaaf824` |

These extracts share the source KAM and revision. The delivered content differs. The corresponding geometry bytes and exporter bytes are identical across the correction. The verifier hashes the files without executing the exporter. It checks the BOM selection and the FAL occurrence and load path against the fixture. The remaining receiver checks are limited to the defined registration, scope and integrity controls. No signed ACCEPTED outcome asserts that all engineering activities in Section 4 took place.

### 7.2 Authority boundary

After the compliance intake at position 10, configuration authority `AUTH-01` (Teo Aster, test 02) signs the exact `BH0002` revision 01 decision, the digest of its canonical bytes, upstream evidence digests and the compliance receipt hash. This synthetic decision is `SIMULATION_ONLY` for layout 597, CUSTOM, MSN 004 and BRK-004. Physical verification remains open.

The same disposition travels by reference to the signed envelope in CEPs 11, 12, 13 and 15, with four identical copies of the decision payload. Their bindings end in 41, 51, 56 and 67. The signed decision covers MSN 004 even where the upstream study includes MSN 005. The broader study does not extend the authority granted. The last package permits editorial assessment only.

**BH0002 payload SHA-256** · `7bca5b567f539bed5ba37cf5962d2911e9b48e93b51c185888f8b9861136f169`

### 7.3 Two independently checkable histories

A fixture custodian (`AUDIT-01`) signs a first checkpoint after five dispatches and five receipts. The final checkpoint commits to 15 dispatches and 16 receipts. The first signed envelope digest is carried into the second. The package supplies 31 inclusion proofs and two consistency proofs.

| Journal | First tree size | Final tree size | Final SHA-256 Merkle root |
| --- | --- | --- | --- |
| `ssot_dispatch` | 5 | 15 | `6a02d08c72380f43e95ccae9ba7cb5618c9959283608268e76412e5fced94e18` |
| `ssot_journal` | 5 | 16 | `45cc643cd6eaa37f72ea14f1b81b4fdd3f1066088c70454f04759badc6602a78` |

The file `anchor.json` commits to the test root certificate, the trust bundle, the prior registration fixture and the latest signed checkpoint. An auditor must compare its digest with an independently retained value. The included copy and HTML view are convenient for comparison only. The supplied case can demonstrate substitution detection against a known reference. It does not operate an independent timestamp or witness service.

### 7.4 Limits of the trust demonstration

There are eleven synthetic receiving identities, one configuration authority and one checkpoint custodian. A single test issuer signs their X.509 certificates and a purpose-and-scope policy with simulated revocation status. Private keys are generated in one test process and never exported. One process operating all test roles cannot demonstrate real separation of custody.

The verifier uses the fixture clock on 17 December 2026 UTC. It validates direct issuance, critical extensions, usages, identities, status freshness, signatures and grants against that historical test context. It has no evidence of real signing time. There is no live OCSP or CRL service, production identity proofing, hardware key custody, general certificate path construction, independently operated time-stamp service or legal assessment. A new test run generates fresh keys and a different anchor. Do not compare a newly signed run with the pinned snapshot as if they were the same issue.

## Annex A. Knowledge assets

Each row records the native owner, repository and revision for one KAM. The catalogue groups records by where they originate. Reuse creates another TCI while preserving the original KAMC.

### CPT · Concept and operating need

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-FA0001` · r01 | **Pack mounting context.** Show the cooling pack, its mounting function and cabin boundary. Do not select a support yet. | Concept repository · Systems architect |
| `KAM-AMPEL360-00-21-50-0100-TA0001` · r01 | **Candidate bracket envelope.** Reserve space for the pack bracket and access. Keep the candidate outline separate from the detailed model. | Concept repository · Concept team |

### REQ · Requirements and validation

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-DB0001` · r01 | **Comfort requirement specification.** REQ-COMF-21-50-001 sets the synthetic floor response criterion, measurement point, frequency range and allowance. | Requirements repository · Requirements lead |
| `KAM-AMPEL360-00-21-50-0100-DB0002` · r01 | **Structural design basis.** Describe the design load cases, reference axes and acceptance logic. Numerical structural limits remain open. | Requirements repository · Structures lead |
| `KAM-AMPEL360-00-21-50-0100-BQ0001` · r01 | **Verification plan.** Identify analysis and physical test responsibilities, article requirements and coverage. No test article is claimed. | Verification planning register · V&V lead |

### ARC · Architecture and interfaces

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-LU0001` · r01 | **Support placement.** Locate the mounting position in the pack installation. Distinguish the position from the bracket definition. | Architecture and interface register · Installation lead |
| `KAM-AMPEL360-00-21-50-0100-MB0001` · r02 | **Mechanical interface and load path.** Identify the pack, support and actual load receiver, including selected restraint and load-case references. The assembly parent is a separate relation. | Architecture and interface register · Interface authority |
| `KAM-AMPEL360-00-21-50-0100-RB0001` · r01 | **Equipment protection study.** Identify the equipment consequences of loss of restraint and record follow-up actions. No safety closure is claimed. | Architecture and interface register · System safety lead |

### DES · Detailed design

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-TB0001` · r03 | **Bracket detail geometry.** Layout 597. Check scale, axes and mounting features. The two forms share a KAMC when they carry the same controlled definition. | PLM / PDM · Design office |
| `KAM-AMPEL360-00-21-50-0100-FT0001` · r02 | **Python STEP exporter.** Identify export_step.py, environment, settings and dependency versions. The script is governed independently of the shape. | Controlled source repository · Engineering tools lead |
| `KAM-AMPEL360-00-21-50-0100-PB0001` · r04 | **Engineering parts list.** Count bracket and support occurrences. Revision 04 contains both installation variants. Filter by the correct configuration. | PLM / PDM · Configuration lead |
| `KAM-AMPEL360-00-21-50-0100-BH0001` · r02 | **Ordered change stack.** Trace the earlier STD case and the CUSTOM request. Retain the ordered modification references and scope. | Configuration register · Change control |
| `KAM-AMPEL360-00-21-50-0100-DA0001` · r01 | **Candidate material properties.** State the property source, units, temperature range and revision. No alloy or process qualification is assumed. | Materials database · Materials lead |

### ANA · Analysis and optimisation

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-DB0003` · r01 | **Structural model definition.** Document assumptions, solver settings, material reference and boundary conditions for the calculation. Keep executable routines separate. | Simulation run store · Analysis lead |
| `KAM-AMPEL360-00-21-50-0100-DD0001` · r01 | **Predicted response study.** Bind the numerical observations to the run, inputs and limitations. A prediction remains separate from a physical measurement. | Simulation run store · Analysis lead |
| `KAM-AMPEL360-00-21-50-0100-DD0002` · r01 | **Alternative comparison.** Preserve feasible, rejected and reserve candidates with their objective and comparison population. | Simulation run store · Optimisation lead |

### VER · Verification and validation

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-DC0001` · r01 | **Verification procedure.** Define how to collect evidence for the approved plan. This example contains no real test instructions. | Verification repository · Test engineering |
| `KAM-AMPEL360-00-21-50-0100-WT0001` · r01 | **Test execution log.** Identify the proposed article, run, calibration references and conditions. This record is a placeholder for measured evidence. | Verification repository · Test laboratory |
| `KAM-AMPEL360-00-21-50-0100-QC0001` · r01 | **Comfort verification assessment.** Compare the synthetic evidence with the scoped comfort criterion. Identify all outstanding physical evidence separately. | Verification repository · V&V lead |

### CMP · Compliance evidence review

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-QC0002` · r01 | **Claim and evidence review.** Trace the requirement, verification method, outcome and open findings. This is a mock review record. | Compliance evidence register · Compliance lead |

### REL · Design release decision

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-BH0002` · r01 | **Configuration disposition.** Identify the selected layout and installation scope. Any simulated permission is restricted to this exercise. | Configuration register · Configuration authority |

### MFG · Industrialisation

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-TC0001` · r01 | **Fabrication geometry.** Describe the manufacturing view of the bracket and its relationship to the engineering model. | Manufacturing planning repository · Manufacturing engineering |
| `KAM-AMPEL360-00-21-50-0100-PA0001` · r01 | **Material allocation.** Identify feedstock and material quantities for planning. Countable assemblies are recorded in a separate parts list. | Manufacturing planning repository · Production planning |
| `KAM-AMPEL360-00-21-50-0100-DC0002` · r01 | **Manufacturing instruction.** Identify the manufacturing operations and required process references without setting unqualified process parameters. | Manufacturing planning repository · Process engineering |
| `KAM-AMPEL360-00-21-50-0100-TL0001` · r01 | **Assembly geometry.** Show bracket, support and attachment geometry as a set. Distinguish this view from the individual detail. | Manufacturing planning repository · Industrial engineering |
| `KAM-AMPEL360-00-21-50-0100-DC0003` · r01 | **FAL work instruction.** Identify the controlled installation task and station prerequisites for the selected installation. | Manufacturing planning repository · Assembly planning |
| `KAM-AMPEL360-00-21-50-0100-BQ0002` · r01 | **Production inspection plan.** Identify controlled characteristics and acceptance responsibilities. An inspection result has its own record. | Manufacturing planning repository · Quality planning |

### PRD · Part production and inspection

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-WT0002` · r01 | **Part build history.** Link the demonstration lot and bracket serial to the routing and used material references. | Manufacturing execution system · Production lead |
| `KAM-AMPEL360-00-21-50-0100-QC0003` · r01 | **Part inspection result.** Bind the inspection result to the item, drawing and plan. No dimensional measurement has been performed. | Quality management system · Production quality |
| `KAM-AMPEL360-00-21-50-0100-QE0001` · r01 | **Part conformity record.** Capture the simulated part status, limitations and deviation references before assembly intake. | Quality management system · Production quality |

### FAL · Final assembly line

| KAMC and revision | Engineering content | SSOT and accountable role |
| --- | --- | --- |
| `KAM-AMPEL360-00-21-50-0100-WT0003` · r01 | **Installation record.** Link mock bracket serial BRK-004 to the actual position for the demonstration aircraft MSN 004. | FAL station records · FAL station lead |
| `KAM-AMPEL360-00-21-50-0100-PB0002` · r01 | **As-built installed parts.** Record the counted installed occurrences and selected support on MSN 004. Keep the design parts list distinct. | As-built configuration register · Aircraft configuration lead |
| `KAM-AMPEL360-00-21-50-0100-QC0004` · r01 | **Installation check.** Check actual serial, position and support against the installation plan and scope of the design decision. | Quality management system · FAL quality |
| `KAM-AMPEL360-00-21-50-0100-QE0002` · r01 | **Assembly conformity status.** Record status and outstanding exceptions for this installation only. No aircraft-level approval is implied. | Quality management system · FAL quality |
| `KAM-AMPEL360-00-21-50-0100-BH0003` · r01 | **Publication impact notice.** Identify the affected installation, selected sources, effectivity and unresolved restrictions for CSDB intake. | Configuration register · Technical data liaison |

## Annex B. Repeat the checks

Use a trusted copy of the verifier and an isolated Python environment. The delivered snapshot was checked with Python 3.13.2, cryptography 46.0.3 and SQLite 3.45.3. See [README](README.md) for the file map and separate regeneration command.

**Reference fingerprint for this run.** Before relying on the result, obtain this SHA-256 value from the record kept outside the ZIP. A value copied only from the same material being checked establishes internal consistency.

```sh
python -m pip install -r requirements.txt
python verify05.py --anchor-sha256 d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a
python -B -m unittest -v
python verify04.py
```

**Recorded outcome.** The supplied run verified 16 signed receipts, comprising 15 ACCEPTED and one HELD. Of 15 distinct packages, 14 were accepted at least once. The repeated attempt used an existing CEPC. One disposition and two checkpoint signatures verified. The 28 WD05 unit tests passed, including individual mutations of all 72 payload instances, altered proofs, a deleted journal tail, wrong-role signing, scope changes, credential revocation and rollback to the authentic earlier checkpoint. The inherited WD04 metadata tests also detected their 16 deliberate defects.

**Audit the records.** Open `evidence/register05.sqlite` read-only. These queries inspect the two-way binding and the retained history.

```sql
SELECT tcn, cepc, kamc, rev, repository, prior_tcn, selection, intake
FROM cldb_trace
WHERE tcn = 'TCN-AMPEL360-0000000009';

SELECT cepc, tcn, rev, intake
FROM cldb_trace
WHERE kamc = 'KAM-AMPEL360-00-21-50-0100-TB0001'
ORDER BY cepc;

SELECT seq, event, result, retry_of, dispatch_hash, prev_hash, entry_hash
FROM ssot_journal
WHERE event IN ('EVT-2150-001', 'EVT-2150-002', 'EVT-2150-003')
ORDER BY seq;

SELECT path, length, sha256 FROM ssot_payload
WHERE path LIKE '%/BH0002.json' ORDER BY tcn;
```

**Interpreting the database.** The WD04 JSON supplies registration facts and expected metadata outcomes. The WD05 issue manifests exclude the later receiver status. The verifier rebuilds the expected register from the source facts, actual bytes and independently checked envelopes, reconstructs the CLDB copies and compares all relations with the persisted SQLite snapshot. A failure anywhere returns a non-zero status. The reference verifier reports NOT VERIFIED for any unresolved or invalid check. A human auditor classifies the reason before taking further action. The prototype is a sealed historical replay. It does not implement a concurrent production journal.

### Continuity with WD03

The first eight asset aliases retain the IDs used in the earlier draft. The first three packages and the first twelve TCNs also have explicit alias fields. These are mappings for the example. No previously issued record has been overwritten.

| WD03 alias | WD04 and WD05 KAMC | Meaning |
| --- | --- | --- |
| `KAM-2150-001` | `KAM-AMPEL360-00-21-50-0100-TB0001` | Bracket detail geometry |
| `KAM-2150-002` | `KAM-AMPEL360-00-21-50-0100-FT0001` | Python STEP exporter |
| `KAM-2150-003` | `KAM-AMPEL360-00-21-50-0100-PB0001` | Engineering parts list |
| `KAM-2150-004` | `KAM-AMPEL360-00-21-50-0100-BH0001` | Ordered change stack |
| `KAM-2150-005` | `KAM-AMPEL360-00-21-50-0100-DB0001` | Comfort requirement specification |
| `KAM-2150-006` | `KAM-AMPEL360-00-21-50-0100-MB0001` | Mechanical interface and load path |
| `KAM-2150-007` | `KAM-AMPEL360-00-21-50-0100-DB0003` | Structural model definition |
| `KAM-2150-008` | `KAM-AMPEL360-00-21-50-0100-DD0001` | Predicted response study |

### References and review limits

- [S1000D](https://s1000d.org/?page_id=101), Issue 7, Chapter 4.3 and Chapter 8.2.5, Table 4. Only the DMC structure and the 21-50 classification are used as reference points.
- [IEC 81355-1:2024](https://webstore.iec.ch/en/publication/68281), §§4–5 and Annex B. The [preview](https://cdn.standards.iteh.ai/sist-preview/104994/20b5e340376145c2800cf6f316fd3fe2/IEC-81355-1-2024.pdf#page=13) explains the designation logic. The assigned classes are proposed mappings of the described contents. Validate them against actual artefacts and the controlled edition before programme adoption.
- [X21 synthetic assessment history](https://github.com/AmedeoPelliccia/S-ATLAS/blob/4d0213d4f46f081e671dc868863580c7d2f0f5f4/Experimental-Programme/AMPEL360/demonstrators/x21/output/trace.csv) and [load path evidence](https://github.com/AmedeoPelliccia/S-ATLAS/blob/4d0213d4f46f081e671dc868863580c7d2f0f5f4/Experimental-Programme/AMPEL360/demonstrators/x21/output/load_path_trace.json), historical snapshot used in WD03.
