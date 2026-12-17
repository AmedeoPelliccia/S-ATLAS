# Lifecycle Database List

[System of Systems](../readme.md) · [Aircraft Products Lifecycle Model](../Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md) · [Reference architecture](../docs/ARCHITECTURE.md) · [AGES ontology](../docs/AGES_Evolution_Ontology.md)

**LDBL-SATLAS-A-00 · Proposed reference model**

The Aircraft Products Lifecycle Model (APLM) identifies the decision at each stage. This catalogue identifies the owner of each fact that supports it. For example, the design team defines the permitted part, manufacturing records the part installed and the publications team controls the instruction for that installation. A change to one record triggers a review of the others.

The catalogue spans LC-A to LC-Q. The initial implementation scope extends through the final assembly line (FAL) and publication intake. The later stages show where service and retirement evidence can inform a future design.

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
    DESIGN -->|Source revisions| CSDB["3. CSDB"]
    BUILD -->|LC-J as-built evidence| CSDB
    BUILD -->|Delivered configuration| FLEET["1.5 Fleet and retirement records"]
    CSDB -->|Applicable publications| FLEET
    FLEET -->|Embodiment records| CSDB
```

Stage labels indicate when work typically begins or a transfer occurs. Source owners maintain the records through subsequent changes. References are examples for programme tailoring. For each adopted reference, specify the edition, jurisdiction where applicable, scope and role as a requirement, accepted method, contractual rule or background information.

### 1.1 Requirements and architecture

**Systems engineering** records mission assumptions, top-level aircraft requirements, functional and logical models, allocations and preliminary safety analyses from LC-A. Requirements management and model-based systems engineering tools retain the rationale and verification criteria for each revision. Changes reopen the affected allocations and assessments.

Examples include ISO/IEC/IEEE 15288 for processes, SysML for models, ReqIF for requirements exchange and SAE ARP4754B for development guidance.

### 1.2 Product definition

**Design engineering** controls the engineering bill of materials, CAD models, digital mock-up, interfaces and software and hardware definitions from LC-B. The product lifecycle management (PLM) system identifies each occurrence in the assembly tree. Structural evidence in 1.3 identifies the load receiver for the specified conditions.

**Configuration management** records baseline revisions, change decisions, effectivity and authorised releases. Keep the approved design, production instructions and physical installation separately identifiable. Examples include STEP AP242 for model exchange, EIA-649 for configuration management and DO-178C or DO-254 for applicable development assurance activities.

### 1.3 Verification and certification

**Analysis and test teams** retain simulation inputs, solver revisions, load cases, rig reports, telemetry and the exact configuration tested. Link LC-C design analyses and LC-D verification to the LC-E prototype and LC-F test campaign as applicable. **Certification teams** maintain the compliance matrix, open findings and references to decisions by the competent authority at LC-G. A completed test can support a still-open compliance finding.

Examples include DO-160 for environmental tests and ISO/IEC 17025 for testing and calibration laboratory competence.

### 1.4 Manufacturing and as-built records

**Manufacturing and quality teams** record the prototype build and conformity evidence in LC-E. During LC-H to LC-J they control manufacturing bills of materials, routings, supplier and first article inspections, batch and serial traceability, deviations and actual installations. Manufacturing execution, enterprise resource planning and quality systems exchange those records under agreed controls. Examples include AS9102 for first article inspection, AS9145 for production planning and ISA-95 for integration.

For an EU profile, distinguish the [Part 21 forms](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=34) by issuer, subject and purpose. Form 1 is an Authorised Release Certificate for an item within its stated scope. Form 52 is an Aircraft Statement of Conformity. Form 25 is the individual Certificate of Airworthiness. A Form 52 alone leaves the certificate of airworthiness field open. Record delivery and entry into service separately.

### 1.5 Fleet and retirement records

**Operators and responsible maintenance and continuing airworthiness organisations** maintain the aircraft configuration by manufacturer serial number (MSN) from handover. During LC-K to LC-N, link flight hours and cycles, life-limited part status, maintenance logs, health monitoring, applicable directives, service bulletins and actual embodiment. Examples include ATA Spec 2000 for exchanges and S3000L for support analysis.

In LC-O to LC-Q the **asset owner** records the retirement decision and links the relevant registry records. The **disassembly organisation** traces each recovered component to its removal and service history. The responsible release and installation roles verify eligibility before reuse. The **disposal operator** records the fate of the residual airframe and scrapped items. Reconcile both outcomes against the same aircraft inventory. Record the governing rule or contract for each disposition. [SAE AIR7501](https://saemobilus.sae.org/standards/air7501-aircraft-asset-lifecycle-digital-data-standards-overview) provides background on lifecycle data standards.

## 2. CLDB

The **Common Latent Database (CLDB)** is a rebuildable index of engineering experience from LC-A onward. It links alternatives, assumptions, source revisions, analyses, exchange attempts, receipts and reasons for acceptance, hold or rejection. Permitted snapshots are derivative copies. The CLDB has no authority to alter a source, approve a configuration or release a publication.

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

The **Common Source Data Base (CSDB)** controls publication objects, revisions, applicability and release status. In this model, preparation of the affected instructions begins in LC-C. For EU projects, check the obligations for instructions for continued airworthiness in [Part 21, point 21.A.7](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02012R0748-20260807). The database flow and timing described here are S-ATLAS proposals.

- **Prepare.** Use controlled source revisions to draft procedures, descriptions, illustrated parts data and graphics under the selected [S1000D](https://s1000d.org/) issue and project business rules.
- **Reconcile at LC-J.** Before handover, compare each affected claim with the as-built evidence from 1.4. Resolve applicability by model, MSN, installation and embodied changes using the project's applicability, conditions and product cross-reference tables (ACT, CCT and PCT) where applicable.
- **Release and maintain.** Record intake, editorial review, authorised release and delivery as distinct events. Trace each issued page or interactive electronic technical publication to its data modules and source revisions. Reassess affected content when the fleet reports an embodied change.

## 4. Exchange records and receiver checks

For each transfer, record the contract revision, intended use, sender, recipient, source revisions, applicability, units, permitted transformations and evidence. The sender records the dispatch. The receiver records the checks, rule and tool versions, verdict and rationale. The CLDB indexes both records, including failed attempts.

| APLM activity | Transfer | Receiver check and decision |
| --- | --- | --- |
| LC-C to LC-D | Design to analysis | Check that the selected revisions of geometry, interfaces and loads apply to the same configuration and operating condition. Verify units before analysis. |
| LC-E to LC-F | Prototype build to test team | Match the article, instrumentation and configuration to the approved plan. Record readiness and actual test execution separately. |
| LC-F to LC-G | Test team to certification | Link each result to a requirement and tested configuration. Keep unresolved compliance items open. |
| LC-J | FAL to CSDB | Match installed part, MSN, location, modifications, deviations, restrictions and affected publications to the authorised sources. Admit supporting evidence for editorial review only. |
| LC-K to LC-N | Fleet to engineering | Reconcile the reported occurrence with its maintenance history. Open a review proposal when warranted. |
| LC-O to LC-Q | Asset owner to recovery and disposal teams | Trace each removed item to a disposition. Hold reuse if eligibility evidence is missing. |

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
