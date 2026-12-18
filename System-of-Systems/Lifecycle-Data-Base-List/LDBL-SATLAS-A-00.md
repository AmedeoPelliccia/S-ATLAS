# Lifecycle Database List

[System of Systems](../readme.md) · [Aircraft Products Lifecycle Model](../Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md) · [Reference architecture](../docs/ARCHITECTURE.md) · [AGES ontology](../docs/AGES_Evolution_Ontology.md)

**LDBL-SATLAS-A-00 · Proposed reference model**

The Aircraft Products Lifecycle Model (APLM) identifies the intended result and the decision it supports. This catalogue identifies the owner of each fact that supports it. For example, the design team defines the permitted part, manufacturing records the part installed and the publications team controls the instruction for that installation. A change to one record triggers a review of the others.

The catalogue covers the digital aircraft definition (E1), physical aircraft and demonstration (E2), the aircraft in service and its digital twin (E3), and retirement and material recovery (E4). The initial implementation extends through the final assembly line (FAL) and publication intake. E3 and E4 illustrate how service and retirement evidence could inform future design work.

## 1. Authoritative sources by domain

A **single source of truth (SSOT)** is the designated authority for a fact at a specific revision and scope. Several domains may share a platform. Each programme identifies the responsible role, repository, record identifier, revision, effective scope, retention rule and authorised recipients for each record class.

The arrows identify information transfers. Each recipient checks the evidence before using it. The numbers refer to the catalogue below.

```mermaid
flowchart TD
    REQ["1.1 Requirements and architecture"] -->|Allocated requirements| DESIGN["1.2 Product definition"]
    REQ -->|Acceptance criteria| VERIFY["1.3 Verification and certification"]
    DESIGN -->|Model revision| VERIFY
    DESIGN -->|Released definition| BUILD["1.4 Manufacturing and as-built records"]
    BUILD -->|Prototype configuration| VERIFY
    DESIGN -->|Design revisions and draft tasks| CSDB["3. CSDB"]
    VERIFY -->|Task validation and test limits| CSDB
    CSDB -->|Applicable first-flight documents| VERIFY
    BUILD -->|As-built evidence| CSDB
    BUILD -->|Delivered configuration| FLEET["1.5 Fleet and retirement records"]
    CSDB -->|Applicable publications| FLEET
    FLEET -->|Embodiment records| CSDB
```

Epochs identify the result sought. Each organisation maps its own phases to those results. A single record can support several epochs under different conditions of use. Source owners maintain the records through subsequent changes. References are examples for programme tailoring. For each adopted reference, specify the edition, jurisdiction where applicable, scope and role as a requirement, accepted method, contractual rule or background information.

### 1.1 Requirements and architecture

**Systems engineering** records mission assumptions, top-level aircraft requirements, functional and logical models, allocations and preliminary safety analyses for the E1 definition. Requirements management and model-based systems engineering tools retain the rationale and verification criteria for each revision. Changes reopen the affected allocations and assessments.

Examples include ISO/IEC/IEEE 15288 for processes, SysML for models, ReqIF for requirements exchange and SAE ARP4754B for development guidance.

### 1.2 Product definition

**Design engineering** controls the engineering bill of materials, CAD models, digital mock-up, interfaces and software and hardware definitions for E1. The product lifecycle management (PLM) system identifies each occurrence in the assembly tree. Structural evidence in 1.3 identifies the load receiver for the specified conditions.

**Maintenance engineering and technical publications** start together in E1 as the Digital Mock-Up (DMU) takes shape. Maintenance engineers link each candidate task to a requirement, equipment occurrence and design revision. They assess access, removal paths, tooling, isolation and inspection needs on the DMU. Authors draft the corresponding instructions and illustrations in the CSDB. Trace an access problem back to design, then record which change resolved it and which tasks need physical validation.

**Configuration management** records baseline revisions, change decisions, effectivity and authorised releases. Keep the approved design, production instructions and physical installation separately identifiable. Examples include STEP AP242 for model exchange, EIA-649 for configuration management and DO-178C or DO-254 for applicable development assurance activities.

### 1.3 Verification and certification

**Analysis and test teams** retain simulation inputs, solver revisions, load cases, rig reports, telemetry and the exact configuration tested. Link E1 design analyses and verification to the applicable E2 prototype and test campaign. Record the programme's green aircraft state, Configuration Zero and the configuration actually flown. Identify the article, date, revision and differences for each, even if the same baseline applies. **Certification teams** maintain the compliance matrix, open findings and references to decisions by the competent authority. A completed test can support a still-open compliance finding.

Examples include DO-160 for environmental tests and ISO/IEC 17025 for testing and calibration laboratory competence.

### 1.4 Manufacturing and as-built records

**Manufacturing and quality teams** record the E2 prototype build and conformity evidence. They can prepare tooling while E1 design work continues. Identify the released scope before starting physical work. For production, these teams control manufacturing bills of materials, routings, supplier and first article inspections, batch and serial traceability, deviations and actual installations. Manufacturing execution, enterprise resource planning and quality systems exchange those records under agreed controls. Examples include AS9102 for first article inspection, AS9145 for production planning and ISA-95 for integration.

For an EU profile, distinguish the [Part 21 forms](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=34) by issuer, subject and purpose. Form 1 is an Authorised Release Certificate for an item within its stated scope. Form 52 is an Aircraft Statement of Conformity. Form 25 is the individual Certificate of Airworthiness. A Form 52 alone leaves the certificate of airworthiness field open. Record delivery and entry into service separately.

### 1.5 Fleet and retirement records

**Operators and responsible maintenance and continuing airworthiness organisations** maintain the aircraft configuration by manufacturer serial number (MSN) from handover. For E3, link flight hours and cycles, life-limited part status, maintenance logs, health monitoring, applicable directives, service bulletins and actual embodiment. Keep the digital twin linked to the aircraft and its installed configuration at the time of each observation. Distinguish measured, inferred, stale and unknown state. Examples include ATA Spec 2000 for exchanges and S3000L for support analysis.

In E4 the **asset owner** records the retirement decision and links the relevant registry records. The **disassembly organisation** traces each recovered component to its removal and service history. The responsible release and installation roles verify eligibility before reuse. The **disposal operator** records the fate of the residual airframe and scrapped items. Reconcile both outcomes against the same aircraft inventory. For material lots, record quantities, units, custody, recycling or waste destinations and any unresolved balance. Record the governing rule or contract for each disposition. [SAE AIR7501](https://saemobilus.sae.org/standards/air7501-aircraft-asset-lifecycle-digital-data-standards-overview) provides background on lifecycle data standards.

## 2. CLDB

The **Common Latent Database (CLDB)** is a rebuildable index of engineering experience across all four epochs. It links alternatives, assumptions, source revisions, analyses, exchange attempts, receipts and reasons for acceptance, hold or rejection. Permitted snapshots are derivative copies. The CLDB has no authority to alter a source, approve a configuration or release a publication.

```mermaid
flowchart TD
    OWNER["Controlled sources"] -->|Evidence and decisions| ARCH["Controlled archive"]
    OWNER -->|Versioned references| CLDB["2. CLDB"]
    ARCH -->|Evidence references| CLDB
    PUB["3. CSDB"] -->|Receipts and publication references| CLDB
    CLDB -->|Changed dependency| AGES["AGES reassessment"]
    AGES -->|Review proposal| REVIEW["Responsible authority"]
    REVIEW -->|Recorded disposition| OWNER
```

Within its delegated scope, the **Artificial General Evolutive System (AGES)** can revisit a rejected alternative after a requirement, material or operating condition changes. It preserves the original verdict and links the new assessment to the changed inputs. Evidence gaps require review. Technology maturity can prompt a proposal. Production or retrofit requires a separate applicable change decision and release, followed by evidence of actual embodiment.

**Retention and recovery.** The source owner assigns an archive custodian for the original evidence, dispatch journals, receipts and decision history. Define the retention trigger, period, legal or contractual basis, access rights, preservation method and retrieval tests per record class. [LOTAR](https://lotar-international.org/why-lotar/legal-business-motivation/) and the EN 9300 / NAS 9300 series support long-term preservation. Physical storage can be shared if rights and provenance remain distinct.

To test recovery, rebuild an isolated index from retained records. Recover a rejection, its rationale and a later proposal. Compare the source revisions and publication release states before and after replay. Both must remain unchanged.

## 3. CSDB

The **Common Source Data Base (CSDB)** controls publication objects, revisions, applicability and release status. For EU projects, check the obligations for instructions for continued airworthiness in [Part 21, point 21.A.7](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02012R0748-20260807). The database flow and timing described here are S-ATLAS proposals.

### Two documentation checks

In E1 the programme defines two controlled lists of required documents, one for first flight and one for delivery. For each item record its purpose, applicability rule, source owner, required validation and release authority. Reference evidence held by other owners in their source systems.

Where the programme adopts [S1000D](https://s1000d.org/), use the selected issue and project business rules for procedures, descriptions, illustrated parts data and graphics. Resolve applicability against the E2 build evidence in 1.4 using the project's applicability, conditions and product cross-reference tables (ACT, CCT and PCT) where applicable.

| Deadline | Responsible roles and evidence |
| --- | --- |
| **Before first flight** | Configuration management documents Configuration Zero for the identified test aircraft. Reconcile its hardware, software, instrumentation and deviations with the planned first-flight configuration and the verified installation. The flight test and maintenance leads confirm that the applicable test procedures, limitations, servicing, inspection and emergency instructions cover every difference and are released for that use. Record flight authorisation separately. |
| **Before each delivery** | The delivery team resolves the complete document list against the individual MSN, installed options, software revisions, modifications, concessions and customer scope. Match the as-delivered configuration to the applicable operating, maintenance, parts, wiring, supplier and continuing airworthiness information and aircraft records. Verify each required issue, its release for delivery and the recipient's ability to retrieve and use it. Repeat for every aircraft. |

Retain a dated manifest for each check with the aircraft identifier, configuration revision, required list revision, exact document issues, validation and release references, access check and accountable decision. Record the basis for exclusions. Hold the affected milestone if any required item is missing, obsolete, inconsistent, inaccessible or unreleased. Reopen the check after a relevant change, including a late equipment substitution. A first-flight manifest cannot establish delivery completeness.

Record CSDB intake, editorial review, authorised release, delivery and entry into service separately. Trace each issued page or interactive electronic technical publication to its data modules and source revisions. Reassess affected content when the fleet reports an embodied change.

## 4. Exchange records and receiver checks

For each transfer, identify the source and receiving epochs, the subject and the expected result. Record the contract revision, intended use, sender, recipient, source revisions, applicability, units, permitted transformations and evidence. The sender records the dispatch. The receiver records the checks, rule and tool versions, verdict and rationale. The CLDB indexes both records, including failed attempts.

| Epoch and outcome | Transfer | Receiver check and decision |
| --- | --- | --- |
| E1 / Verified definition | Design to analysis | Check that the selected revisions of geometry, interfaces and loads apply to the same configuration and operating condition. Verify units before analysis. |
| E1 / Maintenance and publication preparation | Design and maintenance engineering to technical publications | Trace each draft task to its DMU occurrence, source revision, access assessment and open validation work. |
| E2 / Test readiness | Prototype build to test team | Match the article, instrumentation and configuration to the approved plan. Record readiness and actual test execution separately. |
| E2 / First-flight documentation | Configuration management and publications to flight test | Check the Configuration Zero manifest against the aircraft prepared for flight. Hold for any undocumented difference. |
| E2 / Compliance assessment | Test team to certification | Link each result to a requirement and tested configuration. Keep unresolved compliance items open. |
| E2 / Publication intake | FAL to CSDB | Match installed part, MSN, location, modifications, deviations, restrictions and affected publications to the authorised sources. Admit supporting evidence for editorial review only. |
| E2 / Delivery documentation | Source owners and publications to delivery team | Verify complete coverage and recipient access for this MSN before delivery. A previous aircraft's acceptance provides no credit for this check. |
| E3 / Service finding | Fleet to engineering | Reconcile the reported occurrence with its maintenance history. Open a review proposal when warranted. |
| E4 / Disposition | Asset owner to recovery and disposal teams | Trace each removed item to a disposition. Hold reuse if eligibility evidence is missing. |
| E4 to E3 / Reuse on another aircraft | Recovery team to receiving operator | Trace the serial number to the donor, removal event and life history. Record reuse eligibility and actual installation separately. Recovery alone leaves the receiving aircraft's configuration unchanged. |

**Optional terminology from S-ATLAS Working Draft 04.** The domain SSOT controls each Knowledge Asset Module (KAM) and its code (KAMC). The issuer freezes the manifest of each Contract Exchange Package (CEP) identified by its package code (CEPC). A Transference Configuration Item (TCI) in the configuration register binds the KAMC and CEPC to the selected revision and scope. Its persistent identifier is the Transference Configuration Number (TCN). The CLDB retains a permitted snapshot or reference for every issued CEP and indexes its bindings and receipt. Programmes choose their own identifiers and mappings.

### Repeatable FAL to CSDB test

Choose an installed support whose next higher assembly differs from its verified load receiver. Freeze the source revisions and identify one MSN in scope and one outside it. Run each case against the same initial baseline.

| Case | Input | Expected result |
| --- | --- | --- |
| Valid | Installation, physical load path and applicability agree. | Accept the package for editorial review. Preserve both relationships. |
| Deliberate error | Substitute the parent assembly for the verified load receiver. | Hold the package and identify the conflicting sources in the receipt. |
| Serial mismatch | Supply an installation record for a different MSN. | Hold the package and record the scope mismatch. |
| Unaffected control | Check the aircraft outside the package scope. | Leave its configuration and publication applicability unchanged. |

For every case, compare the released issue with the initial baseline. Intake alone must leave it unchanged. Recover the dispatch and receipt through the CLDB and trace the decision to the original evidence.
