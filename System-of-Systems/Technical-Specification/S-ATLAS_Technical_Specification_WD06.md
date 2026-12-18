# S-ATLAS · A programmable life cycle

**Technical specification for automating aircraft lifecycle activities** · Reference scope from development through final assembly and publication intake

S-ATLAS aims to make the aircraft life cycle programmable. For every handoff, the programme should be able to specify the work, exchange the required knowledge, run a repeatable test and explain who may decide what happens next. These capabilities let different tools and teams automate more of the work while keeping engineering responsibility explicit.

A programmable activity defines its inputs, permitted operation, execution environment, expected evidence and stopping conditions. It also names the person or role responsible when the data are incomplete or a decision requires judgement. An implementation can start with one handoff. Its wider ambition spans the product life cycle.

**Working draft 06 · 17 December 2026 · Proposal for technical review**

**Sustainable Aviation Top-Level Architecture Schema** · Founding proposal by Amedeo Pelliccia

> Govern engineering knowledge in **Knowledge Asset Modules (KAMs)**. Deliver the information needed for a specific task in a **Contract Exchange Package (CEP)**. Govern each KAM’s use in a CEP through a **Transference Configuration Item (TCI)** identified by its **Transference Configuration Number (TCN)**. For every handoff, publish an exchange contract and a repeatable receiver test within the agreed access boundaries.

**Changes since WD05.** Part 5 introduces **PLCS²**, the proposed governance mechanism for lifecycle decisions. It adds 15 decision points to the original 19, separates human guidance from executable L-BREX rules and specifies how to screen the requested use of a delivery. The profile keeps the signed history intact. The pilot evaluates historical inputs under new rules and grants no operational permissions.

**Read first.** [Part 5](#6-part-5--lifecycle-business-rules) · [Programme choices](#62-additional-programme-choices) · [Outcome table](#66-run-checks-and-decide-what-follows) · [Executable example](#610-executable-l-brex-profile-06) · [Adoption tests](#611-evidence-required-to-adopt-a-profile)

**Continuity with WD05.** Two extensions protect the handoff. The first binds chronological journal entries to the bytes actually delivered and to independently retained Merkle checkpoints. The second uses digital signatures to distinguish the recipient's receipt from the competent authority's disposition. The KAMC, CEPC and TCN structures, the three repository roles and the FAL boundary are unchanged.

**Design principle.** Technical accountability is explicit, assigned to a named person and governed through a hierarchy of delegated authority. A journal proves what was recorded against a trusted reference. Its custodian has no implied power to approve the recorded engineering change.

[Terms](#1-terms) · [Databases](#21-common-databases-and-authority) · [Code structure](#46-code-structure) · [KAM](#3-knowledge-asset-module) · [CEP](#4-contract-exchange-package) · [TCI and TCN](#42-transference-configuration-item) · [Lifecycle map](#5-lifecycle-map) · [Lifecycle Business Rules](#6-part-5--lifecycle-business-rules) · [Trace](#7-trace-and-reactivation) · [Verifiable journals](#71-verifiable-journals-and-payloads) · [Signatures](#72-signed-receipts-and-dispositions) · [Tests](#8-conformance-and-tests) · [Standards](#annex-a-standards-crosswalk)

## 1. Terms

| Term | Meaning in this draft |
| --- | --- |
| PLCS · Product Life Cycle Support | The application protocol specified by ISO 10303-239. Identify its edition when mapping data. |
| PLCS² · Programmable Lifecycle Control Specification for Product Life Cycle Support | The proposed S-ATLAS governance mechanism for selecting obligations, checking evidence and routing decisions to the responsible roles. |
| L-BREX · Lifecycle Business Rules Exchange | The S-ATLAS rule representation. Its 0.6 interpreter is limited to replay. It is separate from an S1000D BREX data module. |
| BRDP · Business Rule Decision Point | A reusable question in the originating specification. Preserve its native ID and edition. S-ATLAS uses local SAT-DP references for its own questions. |
| NHA · Next Higher Assembly | Parent in the identified product structure view. A separate engineering relationship identifies a physical load receiver. |
| APLM · Aircraft Products Lifecycle Model | The S-ATLAS reference map of lifecycle decision contexts. |
| ICC · Information kind classification code | The two-letter information class under IEC 81355-1:2024, selected by content. |
| DMC · Data Module Code | S1000D identifier for a data module. It provides the structural inspiration for the profile in Section 4.6. |
| FAL · Final assembly line | The last production activity covered by this draft. |
| Lifecycle activity | A unit of work with an intended outcome, accountable role, inputs, decision and completion criteria. A programme may group activities into its own phases and milestones. |
| Project knowledge | Statements and evidence the programme needs to preserve, including what was required, assumed, predicted, built, observed, assessed and decided. Each statement retains its status. |
| SSOT · Single Source of Truth | The designated authoritative source for a particular fact, revision and scope. Authority can be distributed across several systems. |
| KAM · Knowledge Asset Module | The smallest unit of project knowledge that a programme can identify, revise and govern independently within a defined scope. |
| CEP · Contract Exchange Package | The smallest complete delivery that a recipient can accept, hold or reject as a whole for a declared use under a specific exchange contract revision. |
| CEPC · Contract Exchange Package Code | The code that identifies one immutable issued CEP within its namespace. |
| KAMC · Knowledge Asset Module Code | The stable code of a KAM within its namespace. Revisions share the same KAMC. |
| TCI · Transference Configuration Item | The configuration record that governs how one KAM, or its recognised equivalent, participates in one CEP or equivalent delivery. Its two components are the CEPC and the KAMC. |
| TCN · Transference Configuration Number | The persistent identifier of one TCI. The issuing authority allocates it once and preserves its association with the same pair throughout the retained history. |
| Representation | A form in which the content of a KAM revision is made available, such as a native model, an export or a controlled view. |
| Manifest | The inventory of an issued CEP. It carries the TCIs and binds the contract, use and scope to the actual source revisions, representations and dependencies. |
| Handoff | A recorded attempt to transfer a CEP to its intended recipient. Its event ID distinguishes attempts, including retries. |
| Exchange contract | The versioned agreement on the information to exchange, its meaning, representation, permitted transformations and receiver checks. |
| Receipt | The receiver’s record of what arrived, what was checked, what use is permitted and why. |
| CLDB · Common Latent Database | A non-authoritative store of CEP snapshots and a rebuildable index of source references, alternatives, assessments, receipts and reasons for reconsideration. |
| AGES · Artificial General Evolutive System | The proposed mechanism for preserving engineering experience across configurations and proposing reassessment when a dependency changes. |
| CSDB · Common Source Data Base | The controlled environment for publication objects, their versions, applicability and publication workflow. |
| Decision point | A question an adopting programme must resolve within a stated scope. Its answer, implementation and verification are separate records. |
| Hash chain | An ordered journal in which each entry commits to the preceding entry digest. |
| Merkle tree | A binary tree of hashes used to prove inclusion of a leaf and consistency of successive tree sizes. |
| Checkpoint | A signed commitment to specific journal identities, sizes, roots and last entries at a stated time. |
| PKI · Public key infrastructure | The certificates, trust anchors, procedures and status services used to bind public keys to identities under a policy. |
| X.509 certificate | A signed binding between a subject and a public key with a validity interval and constraints. The programme separately controls delegation. |
| Disposition | A scoped decision by an authorised role, with the evidence, limits and effective conditions that apply to it. |

## 2. Scope and organisation

S-ATLAS addresses the continuity of engineering meaning across organisations, disciplines and tools. A **KAM** answers “What do we know and who controls it?” A **CEP** answers “What exactly can this recipient use for this task?” A **TCI** answers “Which revision of this asset is permitted here, in what form and for which purpose?” The **contract** defines the rules. The **handoff** records what happened when a particular package was sent.

For example, design maintains a native bracket model. Structural analysis needs its geometry, the installed support, the load cases and a criterion. Manufacturing needs a different selection of definition and process data. Both teams may use the same model revision. Each receives a package appropriate to its work and makes a separate acceptance decision.

The following example shows how two recipients can share a source revision and require different evidence.

```mermaid
flowchart TD
    D["KAM · Design model r3"] --> S["CEP · Structural analysis"]
    D --> M["CEP · Manufacturing planning"]
    I["KAM · Installed support"] --> S
    L["KAM · Load cases"] --> S
    R["KAM · Process constraints"] --> M
    S --> A{"Analysis intake"}
    M --> B{"Planning intake"}
    A -->|Accepted| P["KAM · Predicted response"]
    A -->|Held| H["Request corrected inputs"]
    B -->|Accepted| W["KAM · Process plan"]
```

After acceptance, the responsible team performs the work and creates the new KAM. A hold affects the stated use. A shared dependency change prompts review of both paths.

A complete implementation should let a reviewer move both ways. Starting from a changed model, identify affected decisions and deliverables. Starting from a released statement, recover the evidence, applicable configuration and authority that justified it at the time.

### 2.1 Common databases and authority

**KAM → domain SSOT. CEP → CLDB. TCI and TCN → configuration register in the SSOT. Publication objects → CSDB.** The arrows describe record placement. Source ownership and recipient access are separate decisions. SSOT is a role that may be distributed across several controlled databases.

| Record | Where it is written and who controls it | What other stores retain |
| --- | --- | --- |
| KAM, KAMC and revisions | The domain SSOT. The responsible engineer or data owner controls the source and its revisions. | The CLDB indexes the exact revisions used by each CEP. A representation may travel with a package. |
| Exchange contract, authorised dispatch and manifest | The configuration SSOT. The issuing role retains the frozen manifest, access rules, content evidence and dispatch journal. | The CLDB receives the issued snapshot and the contract reference. |
| CEP and CEPC | Each issued delivery is deposited in the CLDB, including one later held or rejected. The recipient receives the same authorised package for the named use. | The retained dispatch record and sources allow reconstruction. The CLDB never approves a design. |
| TCI, TCN and pair | A controlled register within the configuration SSOT allocates TCNs and freezes bindings. This draft retains the placement proposed in WD04. | Each CEP includes the relevant TCNs and bindings. The CLDB indexes predecessor and successor links. |
| Handoff event, receipt and finding | Sender journal and receiving system retain their respective records. The recipient signs for its own decision. | CLDB links them to the CEPC and affected TCNs, including unsuccessful attempts. |
| Analysis, disposition or new conclusion | A new or revised KAM in the relevant receiving SSOT. A competent role controls each decision. | CLDB records the provenance, alternatives and reasons. AGES may propose reassessment. |
| Publication source request and editorial objects | CSDB intake receives the authorised subset. The publication authority controls subsequent objects and DMCs. | CLDB retains the intake reference, affected TCNs and receipt. Engineering facts remain with their source owners. |
| Signed receipts and dispositions | The receiving system retains receipts. The competent authority retains the decision, scope, signature and evidence. | CLDB indexes the signed bytes or an authorised reference, including historical holds and refusals. |
| Checkpoints and trust evidence | The records custodian protects checkpoint history. The trust and delegation authorities govern identities and grants. | Keep an independently authenticated copy outside the journal writer's control. |

```mermaid
flowchart TD
    K["Domain SSOT · KAM revision"] --> C["Configuration SSOT · TCI and TCN"]
    C --> P["Issued CEP"]
    P --> L["CLDB · CEP history"]
    P --> R{"Receiver check"}
    R -->|Held| F["Finding and receipt"]
    R -->|Accepted| N["Receiving SSOT or CSDB intake"]
    F --> L
    N -->|Receipt and references| L
    L -->|Reassessment proposal| A["Authorised review"]
    A -->|Recorded decision| K
```

**Deposit policy.** When copying is permitted, retain the exact delivered content and manifest in the CLDB. When restricted, retain only permitted metadata and immutable references to protected evidence. Record the retrieval policy, custodian, integrity evidence and replay limits. Preserve a blocked or incomplete deposit explicitly. The source custodian shall retain sufficient evidence to recover the authorised content independently of the CLDB. An index alone cannot recover lost payloads.

### Proposed structure of the specification

| Part | Subject | What an implementer should find |
| --- | --- | --- |
| 1 | Fundamentals and terminology | Scope, roles, identity, authority, applicability, status and time |
| 2 | Lifecycle activities | Required knowledge, completion decisions, dependencies, expected consumers and feedback paths |
| 3 | Knowledge Asset Modules | Identity, revisions, authority, claims, quantities, context, maturity and evidence |
| 4 | Contract Exchange Packages | Contracts, TCIs, manifests, representations, transformations, dependencies, receiver checks and receipts |
| 5 | Lifecycle Business Rules, guidance and exchange | Section 6 defines PLCS² governance, discipline guides, L-BREX, tests and decision authority |
| 6 | Experience and change | Event history, retention, CLDB reconstruction, AGES triggers, review and disposition |
| 7 | Conformance | Test data, expected outcomes, negative cases, independent controls and evidence of execution |
| Annexes | Domain mappings and examples | Optional mappings to existing standards, tools and programme-specific demonstrations |

Parts 1–7 form the proposed common specification. A programme profile binds these rules to its lifecycle, identities, standards, tools and authorities. Examples are informative. A functional classification such as the S1000D Standard Numbering System (SNS) provides one way to navigate the model. The activity identifies the work. The product occurrence identifies the installation. The contract identifies the applicable rules. The CEP identifies the delivery. The event identifies the attempt.

**Draft convention.** “Shall” identifies a proposed obligation for a future S-ATLAS profile. No provision in this document claims regulatory authority, adoption as an industry standard or approval of any product.

## 3. Knowledge Asset Module

### 3.1 What the programme knows and what it delivers

| Question | KAM · Project knowledge | CEP · Information for a receiving activity |
| --- | --- | --- |
| Why does it exist? | To establish what is known, by whom and under which conditions | To enable a named recipient to perform a defined task |
| Who controls it? | The owner of the source fact or decision | The sender controls the delivery. The receiver controls acceptance for use. |
| What identifies it? | KAMC and revision, mapped to a designated source record | CEPC, bound to a manifest and contract revision |
| What is the completion test? | Required facts and evidence are available at the specified maturity, with any unresolved items explicitly handled | The receiver can use the information for the declared purpose and records the outcome |
| What survives? | Authoritative revisions and supporting evidence under retention rules | Manifest, delivered representations or recoverable references, checks and links to receipts and subsequent work |

A test laboratory owns a measurement. A verification team owns its assessment against a requirement. The same measurement can support a verification decision, a model update and a design review. Those uses can require different content and different acceptance criteria.

**Knowledge can be authoritative about a failure.** The source can establish that a specific test failed even while the requirement remains open. A prediction, observation and decision are separate claims and can legitimately differ.

### 3.2 How to draw a KAM boundary

**Independence is the test.** If the programme can change, review or approve one part independently, give that part its own KAM identity and link the two. A single native computer-aided design (CAD) model may span several files. A parts list may be a view of that model or an independent bill of materials (BOM) with its own owner and revision history. The profile shall document which case applies.

| Required KAM information | What a reviewer must be able to recover |
| --- | --- |
| Identity and revision | KAMC, exact revision, predecessor where applicable and corresponding key in the authoritative source |
| Meaning | Kind of knowledge, subject and claim, such as a design definition, calculation method, observation, assumption or decision |
| Authority and status | Responsible role, designated SSOT, maturity, permitted uses and evidence for the recorded status |
| Applicability and validity | Product or activity scope, applicable configurations, conditions, units and limitations relevant to the claim |
| Content and provenance | Controlled content or exact reference, representation, integrity evidence and the activity that produced it |
| Dependencies | Typed links to the revisions used, their roles and what would require reassessment |

A profile may use the source system’s existing identifier with its namespace. Classification, such as an SNS code or an information kind, shall remain distinguishable from identity. A locator for the latest version alone cannot identify the revision used in a decision.

**Example.** A design office controls a CAD definition. A tools team separately controls the Python code that exports it. Each has a KAM. The resulting STEP file is a derived representation in this example. If a programme instead controls an exchanged model as a design authority record, its profile must declare that role and its change process.

### 3.3 Activity record

For each activity, the profile shall declare the following.

1. **Decision and authority.** What will be decided, for which subject and configuration, and by which role?
2. **Required knowledge.** Which KAMs supply the required statements, evidence and assumptions? Identify the responsible SSOT, revision policy, minimum maturity and validity conditions for each.
3. **Knowledge produced.** Which KAMs will this activity create or revise? To which earlier revisions will they refer?
4. **Completion.** Which conditions allow completion, limited progression, return for correction or suspension? Missing evidence shall remain visible.
5. **Successors.** Which recipients depend on the result, for what purpose and under which triggers? Specify parallel consumers, returns, iterations and justified terminal outcomes.

A phase can inherit earlier knowledge by reference. Importing an object shall not silently transfer ownership. When a recipient creates a new conclusion it shall record it in a KAM under the appropriate authority and link it to the input revisions and any CEPs used.

## 4. Contract Exchange Package

### 4.1 Specify the receiving task first

Start with the recipient’s question. Identify the minimum evidence needed to answer it. Agree on the permitted representation only after establishing the meaning to preserve.

A CEP can serve **further processing** or **direct use**. The proposed unit is one recipient role, one intended use and one applicability scope per logical CEP. A physical shipment may group several CEPs and share files between them. Each use retains its own acceptance record. For example, inspection and numerical analysis may require different checks on the same drawing.

One KAM revision may contribute to many CEPs. Each CEP shall identify one or more source KAM revisions. The exchange contract is reusable. The issued CEP fixes exactly which inputs were supplied on a particular occasion.

### 4.2 Transference Configuration Item

**Each TCI shall have one Transference Configuration Number (TCN).** The TCN identifies the TCI. The two codes `(CEPC, KAMC)` define its composition.

The **CEPC** selects the issued delivery. The **KAMC** selects the knowledge asset within that delivery. A programme can retain both native codes. A reviewer can use the TCN alone within its issuing namespace to retrieve the two codes and the controlled terms of use.

| Field | Meaning | Rule |
| --- | --- | --- |
| CEPC | Contract Exchange Package Code | Each issued package has one CEPC. Its manifest fixes the contract revision, recipient, use and applicability. |
| KAMC | Knowledge Asset Module Code | Each logical asset has one stable KAMC in its namespace. The source owner controls the asset and its revisions. |
| TCN | Transference Configuration Number | Each TCI has exactly one TCN. The issuing authority shall never reassign it, even after rejection or withdrawal. |

**Registration rule.** This profile retains one TCI per distinct asset in an issued package. The register shall enforce both a unique TCN and a unique pair `(CEPC, KAMC)` after namespace qualification. A lookup by either shall resolve the same record. A missing TCN, an existing TCN assigned to a different pair, or a second TCN for an existing pair shall block acceptance. A repeat lookup or delivery of the unchanged record shall preserve the original number.

The programme profile shall specify the allocating authority, namespace and syntax. A TCN can be opaque. The registry shall retain the composition and the exact bindings without relying on a number’s spelling, position in a manifest or order of issue.

**What the TCI controls.** For each pair, the sender shall record the role of the asset, the exact source revision, the applicable subject or occurrence, the allowed representations, any transformation and the receiver checks required by the contract. The record may refer to shared values in the manifest. Each effective value shall resolve unambiguously. Source authority stays with the designated owner. The receiver records the outcome of each check against the TCN and handoff event.

**How to count.** A CEP comprising six distinct KAMs has six TCIs and six distinct TCNs. A native CAD model and its STEP export share one TCI when they represent the same governed KAM. A separately managed exporter has its own KAMC and TCI. In a change comparison, the same KAM may appear at two revisions under one pair. Identify each revision explicitly by role, such as `before` and `after`, and associate the relevant representations with each role. A profile that cannot distinguish the roles shall withhold acceptance.

**How to use equivalent objects.** A programme may recognise an external package identifier as the CEPC and an external asset identifier as the KAMC if their identity and revision semantics match this section. Qualify each code with its issuing namespace where necessary. If a native package number is reused, include the native issue in the CEPC mapping so that the value identifies one immutable delivery. If a source assigns a new key to every revision, retain a stable KAMC and record the native revision keys under it. Preserve the mapping and its version for replay. A classification, file name or unversioned link alone cannot establish equivalence.

**What changes when the package changes.**

| Event | TCI identity | Evidence retained |
| --- | --- | --- |
| Send the identical package again | Same CEPC, KAMCs and TCNs | New handoff event linked to the earlier attempt |
| Correct a binding or revise an input | New CEPC and new TCNs for all participating KAMCs | Earlier receipt, predecessor TCNs where applicable and differences between bindings |
| Deliver the same asset to a different task | Same KAMC, different CEPC and TCN | New purpose, contract revision and checks for that task |

An unresolved mandatory TCI prevents acceptance of the CEP for the declared use. A package can also fail a check across TCIs, for example when a valid load case and a valid model refer to different installations. A failed transfer check alone establishes no technical verdict on the design.

### 4.3 Minimum exchange contract

| Element | Required information |
| --- | --- |
| Identity and purpose | Contract ID and revision, CEPC and KAMC namespaces, TCN allocation and TCI mapping rules, sender, recipient, activity, intended use and triggering event |
| Scope | Function, product and occurrence identifiers as applicable, baseline, applicability, effective period, exclusions |
| Authority | Source of each required fact, source revision, status, permitted use, access and disclosure conditions |
| Payload | Field names and meanings, types, required and conditional fields, cardinality, units, coordinate frames, time basis, uncertainty, missing-value policy |
| Representation | Format, schema or profile revision, package manifest, references and dependency closure. State how a recipient resolves external references. |
| Transformation | Mapping of source to received fields, algorithm or tool version, permitted conversion, rounding, tolerance and prohibited loss |
| Acceptance | Receiver checks for structure, semantic equivalence, scope, maturity and evidence. Specify the consequence of each failure. |
| Receipt and recovery | Event ID, CEPC, receipt ID, affected TCNs, input and output digests where applicable, executed checks, receiver, time, outcome, reason and correction route |
| Trace and review | Retention owner, evidence location, dependencies to index, change triggers and authority to dispose of findings |
| Test | Reproducible valid input, deliberate defect, independent control and expected evidence for each |

A transfer to a second recipient shall declare its own use and acceptance criteria. The profile may reuse common field definitions and transformation rules. The same physical file may satisfy several contracts.

### 4.4 Issue a CEP and verify it

The **contract** states what the receiver needs. The **manifest** states what the sender supplied. The **receipt** states what the receiver checked and decided. Keep all three independently identifiable.

1. **Bind the package.** Assign the CEPC. Record the contract ID and revision, sender, recipient role, intended use, product scope, baseline and applicability. Identify any earlier CEP this instance corrects.
2. **Build the TCIs.** Register each pair, include its TCN in the manifest and verify the mapping in both directions. For each KAMC record the source revision and role, each representation, its format and version, delivery method, integrity evidence and any transformation. Classify each dependency as mandatory, conditional or optional under the contract. Evaluate the conditions for the actual scope.
3. **Resolve dependencies.** Include content directly or reference a controlled revision that the recipient can retrieve and verify. Record the exact tool, script, parameters and environment when needed to reproduce a transformation. An unavailable mandatory reference blocks acceptance even when the manifest is valid.
4. **Check the meaning.** Match configuration, occurrence, units, coordinate frames, assumptions and permitted losses against the intended use. Keep the comparison results. Record a receipt for the attempt, including the permitted use or reason for withholding it.
5. **Preserve the record.** Keep the issued manifest and its bound content immutable. A corrected binding, changed input revision, different purpose or changed representation requires a new CEPC. A new attempt to deliver the identical CEP retains its CEPC and TCNs and receives a new event ID. A replay of an already processed event shall have no duplicate business effect.

The profile shall specify which checks apply to each representation. It may add useful supporting material if access rules permit. Optional material shall not silently become a prerequisite for reproducing the declared result.

For the WD05 integrity and attribution profile, apply Section 7.1 to the actual payloads and both journals. Apply Section 7.2 to each receipt and disposition. Preserve the earlier issue and its receipt when an exchange is corrected.

### 4.5 Separate outcomes

| Record | Example states | Question |
| --- | --- | --- |
| Handoff receipt | ACCEPTED, HELD, REJECTED | Did the right information arrive in a usable state for this purpose? |
| Technical assessment | PASS, FAIL, INDETERMINATE, NOT EVALUATED | Does the evidence support the specified criterion? |
| Engineering disposition | SELECTED, RESERVE, REJECTED, DEFERRED | What did the authorised decision maker choose for this scope? |
| Release | DRAFT, AUTHORISED, WITHDRAWN, NO RELEASE | What may be distributed or used, by whom and when? |

These state names illustrate independent decisions. A programme may map its own vocabulary. A transport acknowledgement alone cannot stand in for acceptance. A valid FAIL shall be retainable. A missing condition shall not be silently treated as a failed physical test. A technical PASS alone shall never initiate a release.

### 4.6 Code structure

**Adoption scope.** The rules below define a proposed S-ATLAS profile for aircraft systems using two-digit system codes. A programme can retain other native identifiers if it provides an unambiguous mapping. The profile draws on the separation of product identification and information type in S1000D Issue 7, Chapter 4.3. These three identifiers do not constitute S1000D Data Module Codes.

| Identifier | Canonical form | What the reader can recover |
| --- | --- | --- |
| KAMC | `KAM-NS-FM-SY-SS-UNIT-LLNNNN` | Stable engineering subject and the information kind assigned at registration |
| CEPC | `CEP-NS-FM-SY-SS-UNIT-SRC-DST-UU-NNNNNN` | Delivery scope, activity pair, use and exact issue |
| TCN | `TCN-ISSUER-NNNNNNNNNN` | The authority and a permanent reference to one TCI. Resolve the pair through its register. |

The templates use placeholders. Their names are not literal values. The separator is an ASCII hyphen. Canonical strings are uppercase ASCII. Define **A** as the letters A–Z with I and O excluded, **D** as a decimal digit and **X** as A or D. Reject malformed input, including leading and trailing spaces. Require an explicit correction. Preserve zero padding. Restricting the alphabet of the complete profile is a local choice.

| Field | Width and allowed values | Assignment rule |
| --- | --- | --- |
| NS | 2–14 X | Registered programme or model namespace. Maintain an authority directory to prevent duplicate assignments. |
| FM | 2 X | Stable product family or differentiation field. Reserve `00` for a common definition. Keep effectivity and serial applicability outside this field. |
| SY, SS | 2 D each | System and subsystem pair under the declared breakdown. The second group can represent the combined subsystem and sub-subsystem positions of the adopted SNS. |
| UNIT | 4 X | Stable local unit or assembly definition in that context. A programme may reserve `0000` for the wider scope. Installed occurrences require separate records. |
| LL | 2 A | Published ICC entry class and subclass. Validate against the adopted edition and the profile’s approved subset. Syntax alone is insufficient. |
| NNNN | 4 D, 0001–9999 | Distinguishing number within the full product address and ICC. Opaque and never reassigned. |
| SRC, DST | 3 A each | Registered accountable sending and receiving activities from Section 5. SRC may assemble inputs from many source stages. |
| UU | 2 D, 01–99 | Intended use from the contract catalogue for the namespace and activity pair. Contract revision is separate. |
| NNNNNN | 6 D, 000001–999999 | Immutable package serial allocated once within NS. A corrected package gets a new serial even under the same contract. |
| ISSUER | 2–14 X | Registered TCN allocation authority. It may share the namespace value if the programme is the issuer. |
| NNNNNNNNNN | 10 D, 0000000001–9999999999 | Opaque TCN serial unique within ISSUER. No embedded stage, part, sequence dependency or source revision. |

A programme shall prevent number reuse and reserve a successor namespace or adopt an explicit format revision before exhaustion. A code is never truncated or wrapped. Store the profile edition and registry version with each record.

**Illustrative parse.** In a neutral demonstration namespace, `KAM-DEMX-00-21-50-0100-TB0001` identifies a detailed geometry asset. `CEP-DEMX-00-21-50-0100-DES-ANA-01-000002` identifies an issued design-to-analysis delivery. A registry lookup of `TCN-DEMX-0000000007` would return that pair, revision and permitted role. The same geometry can participate in another package under another TCN. The KAMC remains unchanged.

### 4.7 Applying ICC and preserving identity

Use the inherent content of the information container to select its ICC. First identify what the information states, then select the matching class in IEC 81355-1:2024, Annex B. Record the decision, edition and responsible classifier. A programme shall hold unclassified assets for review before issuing a code in this profile. It shall not invent an ICC for missing coverage.

- **IEC designation.** For the example above, the information container designation within the registered address is `&TB0001`. The KAMC serialises the same two letters and number without the ampersand. Its longer syntax belongs to S-ATLAS. The four digits carry no lifecycle semantics.
- **Representation.** The same CAD geometry may be represented in native format and STEP. A manufacturing drawing, assembly view or installation instruction can have a different purpose and distinct controlled content even when derived from that geometry.
- **Multiple kinds.** Give separately controlled contents their own KAMCs. If a single source is controlled as a unit with mixed kinds, preserve its separately designated subcontainers under IEC 81355-1 §5.4 and map each bound view and role. Do not concatenate several ICCs into LL.
- **Change.** Freeze the registered address and classification of origin. Keep current applicability, stage, responsible role, review state, files, content revision and superseding mappings as metadata. A correction to classification is recorded with its effective date and justification. Resolve issued codes through the original mapping. A genuinely different knowledge asset receives a new KAMC linked to its predecessor.
- **Delivery.** A CEP may contain KAMs with other origins or subjects. Record the reason and permitted applicability in the TCI. The receiver checks the effective relationship rather than requiring identical address strings.
- **Publication.** An ICC classifies engineering content. A publication infoCode is selected separately for the editorial purpose. A publication mapping may be many-to-many.

## 5. Lifecycle map

This profile starts with a need and ends at the final assembly line (FAL). PUB is the receiving interface. The rows describe information responsibilities. Stages can overlap, send work back or join contributions from different origins. An early publication impact assessment is permitted. The handover at FAL marks the boundary of this example, while engineering retains responsibility for the product definition.

| Code | Work and environment | Knowledge to control in KAMs | Test before the next use |
| --- | --- | --- | --- |
| CPT | **Concept and operating need** · Systems engineering · mission scenarios | Operating envelope, user need and relevant hazards | Define which behaviour the system must deliver and how the end user will judge it. |
| REQ | **Requirements and validation** · Requirements management · trace matrix | Allocated targets, units, boundary conditions and verification method | Validate the constraints, scope and acceptance logic with the responsible roles. |
| ARC | **Architecture and interfaces** · Model-based systems engineering · interface register | Functions, physical boundary, interfaces and safety assumptions | Agree the allocation and name each occurrence, load path or port. |
| DES | **Detailed design** · CAD, product lifecycle management (PLM) and code repository | Controlled definition, properties, tools, parts and changes | Resolve the proposed configuration and export the required views. |
| ANA | **Analysis and optimisation** · Simulation environment · controlled run store | Model, assumptions, predictions and rejected alternatives | Demonstrate reproducibility and applicability before comparing results. |
| VER | **Verification and validation** · Test management · laboratory and evidence store | Method, article identity, observation and assessment | Check comparability. Retain valid failures and unresolved evidence. |
| CMP | **Compliance evidence review** · Compliance matrix · evidence vault | Applicable basis, claims, limitations and findings | Link the claim to its method and evidence. Escalate unresolved findings. |
| REL | **Design release decision** · Configuration management · release register | Selected definition, change authority and effective scope | Record the decision for the intended build. A technical pass cannot grant release. |
| MFG | **Industrialisation** · Manufacturing planning · process and tooling definitions | Manufacturing views, routing and controls | Reconcile the build plan with the applicable design definition. |
| PRD | **Part production and inspection** · Manufacturing execution and quality systems | Serial or lot, build records, inspection and concessions | Match the physical output to the applicable build plan and address deviations. |
| FAL | **Final assembly line** · Station records · as-built configuration | Installed occurrence, work record and final checks | Reconcile actual installation, product effectivity and evidence with the released definition. |
| PUB | **Technical publication intake** · CSDB intake queue | Source references, scope, restrictions and publication impact | Interface only. Verify intake prerequisites and record a receipt. |

### 5.1 Tailor the entities to the product

For each product family the programme shall identify the required KAMs, conditional items and exclusions with rationale. A receiving contract shall identify the subset needed for that activity. The same kind of information can appear at several stages. Decisions on applicability shall be retained with the profile.

| Stage | Passive mechanical bracket | Electric drive | Embedded control |
| --- | --- | --- | --- |
| REQ / ARC | Mechanical function, mounting envelope, structural interface | Torque and power envelope, electrical interfaces and thermal limits | Allocated functions, external signals and failure responses |
| DES | Detailed geometry, material and attachment definition | Windings, electrical circuit, insulation and mechanical interfaces | Software items, input and output definitions, controlled build and parameters |
| ANA / VER | Loads, vibration, margins and physical test evidence | Electromagnetic, rotor and thermal models, bench evidence | Timing analysis, coverage, integration and target behaviour evidence |
| MFG / PRD | Fabrication view, process, lot and inspection | Assembly process, insulation tests and serial trace | Reproducible build, load image identification and target compatibility |
| FAL | Installed occurrence and verified support | Serial, installed connections and integrated checks | Target hardware identity, loaded version and load verification |

A script used to convert a bracket model belongs to the engineering toolchain. It does not convert the bracket into an airborne software item. Additive manufacture would trigger extra process, material, monitoring and inspection records. Activate that branch only after the process is selected.

### 5.2 Final assembly and the S1000D interface

The last CEP shall identify the aircraft and installed item, effectivity, applicable definition and modifications, work and check records, outstanding exceptions, publication impact and approved technical sources. The publication intake function records a receipt and any limitations. The CSDB can relate many source TCIs to a publication object and one source TCI to many planned objects. The publishing team controls DMC assignment, issue, language, applicability and verification under its chosen S1000D project rules.

An accepted source package does not release a data module or certify a product. Downstream publication production, operations and in-service workflows fall outside this profile.

## 6. Part 5 — Lifecycle Business Rules

**PLCS² · Programmable Lifecycle Control Specification for Product Life Cycle Support** is the proposed S-ATLAS governance mechanism. The superscript distinguishes the project name from ISO 10303-239 (PLCS). It denotes neither an ISO edition nor an industrial programmable logic controller. PLCS² answers a specific question. Given this source revision, configuration, intended use and delegation, what may the receiving team do next, and what evidence can another reviewer check?

A decision about **information fitness** and a decision about **product fitness** shall remain distinct. A complete test report can document a failed component. A validly signed exchange can contain the wrong configured item. A receipt can acknowledge a complete source file while publication remains prohibited.

The following clauses define Part 5. Section numbering is retained for continuity with WD05. Sections 6.1–6.2 identify the choices. Sections 6.3–6.9 define control and evidence. Section 6.10 specifies the limited, reproducible test profile. Section 6.11 defines adoption criteria.

### 6.1 Existing business rule decision points

The common specification shall identify which obligations are invariant and which choices belong to programmes. Keep a reusable question separate from the programme answer. Where an external specification already defines a question, preserve its original identifier, title, source issue and reference. Map it to the relevant contract and fields.

The following codes are provisional S-ATLAS examples. They have no standing in another specification.

| Local reference | Question for the programme | Minimum evidence for closure |
| --- | --- | --- |
| SAT-DP-001 | Which source owns each required claim at each maturity level? | Authority map with one unambiguous owner for each scoped claim |
| SAT-DP-002 | What identity and applicability must survive this handoff? | Mapping and an example that rejects the wrong occurrence |
| SAT-DP-003 | What may be transformed, rounded or omitted? | Source-to-target mapping, equivalence rule and boundary tests |
| SAT-DP-004 | What evidence is sufficient to let the next activity proceed? | Receiver criteria and handling of missing or conflicting evidence |
| SAT-DP-005 | Which changes require reuse, recalculation, suspension or review? | Dependency rules and an unaffected control |
| SAT-DP-006 | Which roles may select a candidate, ratify a change or release a deliverable? | Responsibility matrix and refused unauthorised action |
| SAT-DP-007 | What is retained, for how long and under which access policy? | Retention plan and successful reconstruction from controlled records |
| SAT-DP-008 | Which assets are revised independently and which files are representations of an existing KAM? | Source mapping and a test in which only the export tool changes |
| SAT-DP-009 | Which CEP entries must travel with the package and which may be resolved by reference? | Dependency list, access conditions and a test with an unavailable mandatory revision |
| SAT-DP-010 | Which native codes map to CEPC and KAMC and how are their namespaces, revisions and roles preserved? | Reversible mapping and tests for a duplicate pair, a revised package and reuse of one asset in another delivery |
| SAT-DP-011 | Who issues TCNs and how are collisions, retries and corrections handled when organisations exchange packages? | Namespace and allocation rules, a two-way lookup test and preserved links between original and corrected TCIs |
| SAT-DP-012 | Which product addresses, stage routes, issuer namespaces and number ranges are allowed? | Versioned catalogues, allocation authority and boundary tests |
| SAT-DP-013 | Which ICC applies to each information kind and how is a disputed allocation handled? | Classifier rationale, edition, mixed-content rule and one rejected mapping |
| SAT-DP-014 | What may the CLDB copy and what must it store by reference? | Domain authority map, restricted-location test and recovery evidence |
| SAT-DP-015 | Which source package can reach CSDB intake at FAL? | Scope, unresolved limits, source permissions and a receipt distinct from publication release |
| SAT-DP-016 | Which byte boundary, encoding, identifier ordering and hash suite apply to every representation? | Known inputs and expected digests, including one changed byte and one unchanged control |
| SAT-DP-017 | Who serialises each log, closes a checkpoint and independently preserves it, and how frequently? | Log IDs, atomic append rule, checkpoint schedule, custody record and detected rollback |
| SAT-DP-018 | Which identity and delegation permit each recipient, disposition or checkpoint signature? | Approved trust policy, scope matrix, key custody controls and an otherwise valid wrong-role signature refused |
| SAT-DP-019 | How will historical validity be evidenced after expiry, revocation, migration or compromise? | Retention and renewal policy, proof of time, archived status evidence, escalation and tested recovery |

A programme decision record shall link the question to the profile, scope, rule text, rationale, decision status, responsible authority, effective revision and test references. Track **decision status** separately from **implementation status** and **verification status**. A closed decision may still await a tested implementation.

### 6.2 Additional programme choices

All 34 questions are reusable templates. Each programme shall resolve applicable questions with a separately controlled answer. An executable example does not close a decision. A programme may record a justified exclusion with an owner, evidence and review trigger.

| Local reference | Topic | Question for the programme | Minimum evidence for closure |
| --- | --- | --- | --- |
| SAT-DP-020 | Authoring | How shall the author distinguish an observation, an assumption, a prediction and an authorised instruction? | A guide entry, a sourced claim and an unsupported claim withheld |
| SAT-DP-021 | Representation | How shall graphics and models distinguish assembly membership, physical interfaces and load paths? | Legend, reference frames and two examples with coincident and distinct identities |
| SAT-DP-022 | Work environments | Which tool, exporter, solver or execution environment versions may create, transform or check each representation? | Versioned environment description, dependencies, approved use and an incompatible version test |
| SAT-DP-023 | Composition | Which layers apply together, and who resolves conflicting requirements? | Applicability matrix, conflict test and named resolution owner |
| SAT-DP-024 | Source selectors | How shall each extracted field retain its source path, type, unit, reference frame and applicability? | Field mapping with one alternate occurrence, an absent value and a unit boundary test where relevant |
| SAT-DP-025 | Outcomes | Which outcomes hold a transfer, block a use or call for specialist review? | Decision table including missing data, a valid adverse result and a prohibited request |
| SAT-DP-026 | Human review | Which judgements require an independent specialist and what records the conclusion? | Checklist, reviewer delegation, evidence and a pending review that cannot be auto-closed |
| SAT-DP-027 | Exceptions | Which obligations can be waived, by whom, on what evidence and until when? | Scoped disposition plus expired, self-approved and non-waivable negative cases |
| SAT-DP-028 | AI assistance | Which inputs, models and tools may assist a named task, and which actions remain prohibited? | Authorised workspace, source references, output capture, review record and a denied write |
| SAT-DP-029 | Sustainability | Which service unit, lifecycle boundary and uncertainty govern comparisons of mass, energy, cost and environmental impact? | Comparable baselines, allocation method, uncertainty and one comparison refused for mismatched boundaries |
| SAT-DP-030 | External mappings | Which semantics and versions cross the external interface and what cannot be mapped? | Versioned crosswalk, preserved identifiers, loss register, round-trip test and explicitly unmapped field |
| SAT-DP-031 | Profile binding | How is the applicable rule set frozen for each contract and made independently recoverable? | Controlled profile, trusted digest, contract binding and detection of a changed rule or stale revision |
| SAT-DP-032 | Reactivation | Which change may initiate a new assessment and which historical decisions must remain untouched? | Impact query including a held input, an unaffected control and a separate review proposal |
| SAT-DP-033 | Test coverage | Which data, expected findings and regression evidence are sufficient for each rule revision? | Positive, negative and boundary tests, explicit coverage exclusions and independent reproduction |
| SAT-DP-034 | Permitted use | Which transitions are permitted for a particular configuration, maturity and intended use? | Scoped transition table and separate tests for analysis, preparation, technical approval and release |

### 6.3 Rule ownership and documents

A rule has one controlled meaning and may have several presentations. A programme shall distinguish the following records and link them in both directions. Use a KAM where the subject has independent revision, authority and retention. Keep the stable identifier of a rule inside its owning KAM when it has no independent lifecycle.

| Record | Authority and location | Required content |
| --- | --- | --- |
| Decision point | Specification custodian, common catalogue | Stable ID, question, origin, source issue, clause and evidence required for closure |
| Programme answer | Delegated domain owner, governance SSOT | Decision ID, question IDs, scope, answer, rationale, authority, dates, revision, review triggers and independent statuses |
| Guide or procedure | Discipline lead, domain SSOT | Intended user, input sources, writing and visual conventions, examples, prohibited operations, escalation and applicable rule IDs |
| L-BREX rule | Policy owner, controlled rule KAM or clause | Rule ID and revision, implementing decision, scope, operands, predicate or review step, consequence, evidence, owner and tests |
| Applicable profile | Configuration authority, configuration SSOT | Selected rules, policies, controlled exceptions, toolchain, contract and validity window, frozen as a versioned set |
| Run and findings | Executing function, controlled verification store | Versioned inputs, selected rules, checks performed or pending, observations, outcomes, test references and reconstruction data |
| Receipt or disposition | Receiver or competent named authority, signed record | Event or decision, use, scope, limitations, signer and evidence link under Sections 7.1–7.2 |
| Experience record | CLDB, permitted projection | Event, profile, outcome, dependencies, provenance, references, supersession links and access restrictions |

**Lifecycle Business Rules Exchange (L-BREX)** is the S-ATLAS representation of a rule set. A human procedure remains a controlled obligation when only part of it can be checked by software. A rule shall designate each control as automatic, human or mixed. A mixed control shall name the machine result and the unresolved human judgement separately.

When a guide, rule set or checker is exchanged as independently controlled knowledge, distribute it under a CEP. Give each participating KAM a TCI and TCN as in Section 4. A contract may instead reference an accessible, frozen policy. A rule ID identifies a clause. A TCN identifies a transfer binding. Each serves a different lookup.

### 6.4 Writing a discipline guide

Begin with one work product and the next decision. Name the accountable author, the receiving role and the question that the receiver must be able to answer. Specify the following content or document a justified exclusion.

| Guide section | What to specify | Evidence of useful guidance |
| --- | --- | --- |
| Authoring | Distinguish observation, assumption, forecast, requirement and instruction. Define language, units, precision and cited sources. | A supported statement and a superficially plausible statement that the reviewer must withhold |
| Graphical representation | Define view, origin, axes, scale, legend, symbols, orientation and meaning of each relationship. | A drawing and a machine-readable selection that describe the same occurrence |
| Identity and numbering | Define product address, occurrence, configuration, native identifiers, classification, revision and code mappings. | Forward and inverse lookups, including a reused part and a second installation |
| Environment and security | Record allowed tools, versions, solver settings, transformations, data access, export restrictions, AI permissions and retention. | A reproducible run and a denied input or prohibited operation |
| Exchange and review | Define mandatory content, representation losses, receiver checks, manual decisions, escalation, exceptions and rework. | One normal handoff, one hold and a corrected issue linked to the earlier attempt |

For example, the structural guide shall identify the interface from which a boundary condition is taken. The CAD guide shall identify the datum and occurrence to which that interface is attached. The illustrator shall distinguish attachment from load transfer in the legend. The shared decision concerns one physical relationship. The three roles consume it differently.

For lifecycle planning, distinguish the APLM stage that owns the decision from the activity that supplies evidence. A design guide can remain active during verification, industrialisation and change review. Separate product software from scripts that generate engineering data. In either case, changes to tool versions or dependencies require an impact assessment for their declared use.

### 6.5 Compose and freeze the applicable rules

The programme shall identify the profile **before** evaluating an exchange. Resolve it from the issuer and recipient, contract revision, product family, occurrence or applicability, activity, maturity, intended use, time, tool environment and security context. Never use a favourable result to choose the rules retrospectively.

| Layer | Responsibility | Example |
| --- | --- | --- |
| Common | Preserve identity, scope, provenance, authority and trace | An unchanged retry has no second engineering effect |
| Organisation | Define delegated roles, data access and tool qualification policy | Restrict export of supplier geometry |
| Programme | Identify controlled vocabularies, source owners and authority limits | Bound a decision to one serialised item |
| Discipline | Define methods, representations and review obligations | Compare the extract with the applicable mechanical interface |
| Activity | Define entry criteria for the next task | Admit a source to editorial review while withholding release |
| Product | Select the actual product variant and installation | Apply the correct support for the selected configuration |
| Environment | Constrain execution and allowed actions | Permit drafting inside an approved workspace with human review |

Independent dimensions combine by conjunction. A narrower scope may add constraints within delegated authority. It shall never silently remove a governing obligation. An unknown mandatory layer, unresolved version, conflicting obligations or indeterminate applicability shall stop the affected use. Record the conflict and refer it to the designated authority. A missing required fact during an otherwise valid run shall fail the applicable check under Section 6.6.

A live implementation shall freeze the effective profile ID, revision and digest, the decision and guide revisions, authority and validity, selection logic, rule IDs and versions, approved deviations, tools, data mappings, tests and expected coverage. Bind that snapshot to the exchange contract revision. Include its digest, or a reference that resolves to it without ambiguity, in the signed evidence for the affected use. Preserve earlier bindings when the policy changes. A replay against a later policy shall have its own run ID and link to the original evidence.

```mermaid
flowchart TD
    Q["Decision point"] --> D["Scoped programme answer"]
    D --> G["Discipline guidance"]
    D --> R["Rules and review steps"]
    G --> P["Frozen contract profile"]
    R --> P
    P --> V["Evaluate evidence"]
    I["Delivered data and scope"] --> V
    V --> F["Findings and pending reviews"]
    F --> A["Named recipient or authority"]
    A --> E["Receipt or disposition"]
    E --> L["CLDB history"]
    L --> C["AGES review proposal"]
    C --> D
```

The loop represents a new proposal for a controlled decision. It does not update a ratified answer automatically.

### 6.6 Run checks and decide what follows

1. Authenticate the required sources, profile and trust evidence. Confirm freshness to the extent required for the proposed use. If validation cannot run, record the failure and issue no positive decision.
2. Select all applicable rules, verify coverage, resolve operands and preserve source identity, revision and meaning. Retain the selected and excluded rules with reasons.
3. Execute deterministic checks. Record actual operands and expected conditions or access-controlled references. List each failed predicate and each missing fact. Keep all findings even when one already blocks use.
4. Route required specialist judgements to the designated reviewers. Keep each pending item open. No automatic check or language model may clear it.
5. Present the result to the receiving role for the authorised use. Preserve any receipt separately from an engineering assessment, disposition or publication release.
6. Retain the controlled evidence. Project the permitted event history to the CLDB and register the affected dependencies.

| Machine result | Meaning | Permitted response |
| --- | --- | --- |
| `PASS` | Every selected automatic check passed | Continue to the next required review. A person or a separately authorised process decides the actual transition. |
| `HOLD` | The input is incomplete, inconsistent or unsuitable for the specified task | Withhold the affected input, cite the finding and request correction or additional evidence |
| `BLOCK` | The proposed use falls outside authority, violates an invariant or is explicitly forbidden | Refuse that use and notify the responsible function. Preserve concurrent holds. |
| No valid run | Profile, integrity, identity, selection or execution failure | Stop. Preserve the diagnostic. Previous approvals cannot be extended by this attempt. |

For a valid run, `BLOCK` takes precedence over `HOLD`, which takes precedence over `PASS`. These are screening results. They are separate from receipt states such as `ACCEPTED` and `HELD`, a physical result such as `FAIL`, and an authority's disposition. A missing approval keeps the transition pending even after a machine pass.

### 6.7 Exceptions, assistance and environmental claims

**Exceptions.** Identify the specific waivable rule, scope, reason, compensating evidence, approver, delegation, dates, expiry test and permitted uses. Store the disposition in the authority's SSOT. Reference it in a new effective profile. Preserve the original finding. A receiver cannot self-authorise an exception. No exception shall rewrite a signed fact, create a missing delegation or relax a non-waivable obligation.

**AI assistance.** Before transmitting any input, check authorisation for the model, workspace, data class and purpose. Capture model and template versions, retrieval references and exact output under access controls. Validate structured claims against controlled sources. A human reviewer owns technical adequacy and publication disposition. Preserve rejected suggestions and reasons only under the retention policy. A new generation is a new attempt. Replay of a saved claim checks the same operands without invoking the model again.

**Sustainability.** For a comparison of mass, cost, energy use or emissions, identify the service delivered, functional unit, baseline, operating assumptions, production and mission boundaries, allocation and uncertainty. Isolate observed data from predictions. A lighter alternative alone cannot substantiate a net benefit. Keep an incomparable candidate available for reassessment under a consistent boundary.

### 6.8 Change, retention and AGES

The programme shall keep decision, implementation and verification status independent. A closed decision may have an unimplemented control. A tested experiment may address a question that remains open for adoption. Record who may activate or withdraw each rule revision.

When a requirement, rule, tool, source or applicability changes, AGES may use the CLDB to find candidate KAM revisions, TCNs, receipts, failed alternatives and downstream claims. Identify direct dependencies, unresolved references, excluded records and the search boundary. Report the reason for each match. Compare an affected case and an unaffected control. Request a new evaluation under an explicitly selected profile. A new result shall not replace a historical receipt or extend a disposition to a different configuration.

For example, changing a parts selection rule can reopen analysis inputs previously held. The same change may leave an independent requirements transfer untouched. A prior retry stays in the chronology and contributes no duplicate engineering conclusion. The domain authority decides whether to reissue the affected package or retain its previous scope.

### 6.9 PLCS and the publication interface

Maintain a versioned crosswalk between the selected product model, the exchange contract and the publication project's source requirements. The table defines semantic obligations for a profile. It does not specify EXPRESS entities, an XML binding or an approved DEX.

| Meaning to preserve | Contract evidence | Editorial intake check |
| --- | --- | --- |
| Product definition and version | Authoritative part, revision, breakdown view and owner | Resolve the intended definition even when the same part occurs twice |
| Installed occurrence | Station, aircraft identity, serial, full occurrence path and actual work record | Reconcile the installed item with the applicable definition |
| Applicability and permitted use | Effectivity expression, evaluated scope and disposition limits | Do not widen a one-aircraft decision to the population of a study |
| Assembly membership | Parent relationship and product structure reference | Keep the next higher assembly as a configuration claim |
| Physical load receiver | Mechanical interface and independent supporting engineering evidence | Withhold an unsupported statement. Equality with the parent is permitted if both relationships are established. |
| Publication impact | Source TCIs, changed claims, unresolved evidence and applicable publication rules | Request review of affected content. The CSDB owns DMC allocation, verification and release. |

A TCN resolves a transfer binding. It shall not generate a DMC by substitution. Derive a many-to-many impact list by comparing claims, applicable occurrences and controlled revisions. A profile claiming interchange shall define the external version, selectors, transformations, permitted information loss, inverse checks, unavailable data and test files. Report a loss explicitly when the target cannot represent a source relationship.

Use [ISO 10303-239:2024, Edition 3](https://www.iso.org/standard/78832.html) as one candidate model for configuration and through-life information. Record the issue selected in the contract. S1000D Issue 7, Chapter 2.2, Table 2 cites Edition 1 and Chapter 2.3 §3 describes work on the relationship. Neither reference provides this draft with an Edition 3 mapping. [OASIS Business DEX guidance](https://docs.oasis-open.org/plcs/dexlib/R4/dexlib/help/dex/techdes_bus_concept.htm) distinguishes the technical definition from the business agreement. [S1000X Issue 1.0](https://users.s1000d.org/ProductDescription.aspx?ProductID=16) identifies S2000M, S3000L and GEIA-STD-0007 as input sources.

S1000D Issue 7, Chapter 2.5.2 §3 distinguishes guidance documents and exchanges of rules. L-BREX applies a similar separation to engineering. At publication intake preserve the applicable BRDP identifiers and issue, then use the selected S1000D schemas, BREX and editorial checks within the publication project. An L-BREX result shall never be presented as evidence that an S1000D object has passed those checks.

### 6.10 Executable L-BREX profile 0.6

**Purpose.** This restricted profile allows a reviewer to reproduce a proposed screening rule against a verified historical input. It has no production mode, signer or write access to the engineering, CLDB or publication services. It implements a subset of the governance model. Its outputs are unsigned observations. Every original receipt and disposition remains unchanged.

A profile is a UTF-8 JSON object with the following members. Revision strings preserve leading zeros. The compact example below is a complete one-rule test profile for an illustrative structural handoff.

```json
{
  "format": "L-BREX/0.6",
  "id": "EXAMPLE-LOAD-PATH",
  "revision": "01",
  "mode": "REPLAY_ONLY",
  "layers": ["DISCIPLINE"],
  "gates": {"CLAIM": ["LB-001"]},
  "rules": [{
    "id": "LB-001",
    "revision": "01",
    "title": "Check the proposed physical receiver",
    "layer": "DISCIPLINE",
    "owner": "Structures reviewer",
    "decisions": ["SAT-DP-001", "SAT-DP-024"],
    "state": "TEST_ONLY",
    "check": [
      ["present", "stress_record"],
      ["same", "claim_receiver", "load_receiver"]
    ],
    "on_false": "HOLD",
    "reason": "Resolve the physical receiver from the applicable stress record."
  }]
}
```

The rule identity is scoped by profile ID. A rule reference shall include both profile and rule revisions. Resolve each decision reference in the common catalogue and retain a separate programme answer before activation. In a test-only run the references identify questions under examination. An owner label in a test record confers no delegated authority.

| Predicate | Operands | Test |
| --- | --- | --- |
| `present` | Field | A non-blank string is supplied. Resolution and technical adequacy are separate checks. |
| `unique` | Field | A non-empty array of distinct, non-blank strings is supplied. |
| `eq` | Field, literal | Both values have the same scalar type and value |
| `same` | Field, field | Both fields contain matching scalars with the same type |
| `all_same` | Array field, field | Every element of a non-empty array equals the reference scalar with the same type |

Only non-blank strings, integers and Booleans are comparable scalars. No implicit unit conversion, truth conversion, text trimming for equality, expression evaluation or embedded scripts are permitted. Resolve units and reference frames before evaluation. Decimal quantities require a separately agreed representation and checker. Missing or null operands cannot compare equal. The author shall supply a non-empty conjunction and a failure action for each rule. For one profile revision, a gate is a non-empty list of distinct rule IDs. Combine selected gates by union, evaluate each selected rule once in ascending ID order and retain all failures.

Reject duplicate JSON keys, unknown operators, malformed predicates, unknown or empty gates, unreferenced rules and conflicting constant equalities on the same field. The latter is a limited static check. Review cross-field, conditional and semantic conflicts separately. The programme adapter shall enforce the approved contract-to-gate mapping. An untrusted request shall never be allowed to drop a mandatory check.

**Repeatable test for the example.** With a supplied stress reference and `load_receiver = B`, claim B passes. Claim A produces a hold, even if the NHA is A. Removing the stress reference also produces a hold. With a separately established receiver A and NHA A, claim A passes. These tests assess agreement of the declared fields. They cannot establish the validity of the stress analysis.

**Evidence encoding.** Hash the exact profile, route catalogue and test files as received. For this test profile compute a context digest over the declared run metadata, excluding results. For each check group compute an evidence digest over the entire record before adding its own digest. Compute the report digest before inserting its own digest. Use SHA-256 printed as lowercase hexadecimal. For these derived digests serialise sorted JSON object keys in Unicode code-point order, preserve array order and string content, encode UTF-8, omit whitespace between tokens and omit a final newline. The reference encoder is Python `json.dumps` with `sort_keys=True`, `ensure_ascii=False`, `allow_nan=False` and compact separators. Restrict inputs to the agreed test vocabulary and types. This encoding is independent of the historical WD05 signature encoding. A computed digest alone cannot authenticate a record.

### 6.11 Evidence required to adopt a profile

| Review question | Required demonstration |
| --- | --- |
| Can another recipient select the same rules? | Supply versioned contracts, selection facts and a frozen profile. Reject a missing mandatory layer and unknown revision. |
| Can another tool reproduce the findings? | Retain test inputs, expected rule IDs, observed fields, failure effects and implementation identity. Compare field by field. |
| Are the limits visible? | Identify rules with only refusal tests, routes with common checks only, unverified references, pending reviews and representation losses. |
| Can history be recovered? | Replay the original revision, compare a changed policy in a separate run and recover independent signed evidence. |
| Can an unauthorised transition slip through? | Test a wrong occurrence, a valid signature outside scope, overbroad effectivity, a changed retry, a self-waiver and a forbidden AI write. |
| Can a change be contained? | Produce the affected and unaffected lists, preserve the old decision and demonstrate that a proposal cannot write a new approved state. |

A test run may demonstrate an individual control. Adoption requires the programme to resolve the outstanding decisions, validate the actual tools and delegations, approve the specified uses and retain accountable evidence. An assessment shall enumerate any missing capabilities. Automated coverage shall never be reported as a general declaration of conformity.

### 6.12 Measure automation by task and consequence

For each claim of increased automation, the programme shall name the task population, reference workflow, configuration mix, reviewer effort and test period. Count a handoff as automatically checked only for the obligations actually exercised. Separate data extraction, transformation, screening, routing, execution of engineering work and authority decisions. Report the work still requiring judgement.

| Measure | Numerator and denominator, or comparison |
| --- | --- |
| Coverage | Applicable obligations exercised automatically divided by all applicable obligations for the declared population. Report unknown applicability separately. |
| Decision quality | Erroneous permissions on prohibited cases and erroneous holds on permitted cases, each divided by its own independently labelled population |
| Reconstruction | Assessments reproduced from their retained sources, policy and execution context divided by all replay attempts |
| Human effort | Median hands-on minutes and review queue time per equivalent handoff, with dispersion and number of observations |
| Resource use | Compute energy, rework and material impacts per equivalent service delivered, with boundary, assumptions and uncertainty |

Prefer the automation level that meets the agreed constraints for the measured task. A rule count, a ratio of automated checks or a reduction in handoff time alone cannot establish technical superiority, environmental benefit or readiness for release.

## 7. Trace and reactivation

Each attempted handoff shall generate an event in a retained journal. Record the event ID, time, actor, purpose, CEPC, contract revision, manifest reference, TCNs with their CEPC and KAMC pairs and bound revisions, scope, transformation version and available evidence. Link the receiver’s receipt, outcome and reason when available. Link subsequent assessments, dispositions and releases as they occur. If no receipt arrives, record the missing receipt and do not infer acceptance.

The CLDB stores the CEP history and indexes its events and references under the applicable access policy. Retain the source snapshots or other sufficient evidence with their designated custodians. A digest can detect a change but cannot reconstruct a lost record. Restricted exchanges may expose only authorised metadata. Record any resulting limit on replay.

The CLDB shall support three lookups. By TCN, resolve the TCI, both codes, source bindings, handoff events and any successor records. By CEPC, reconstruct every participating TCN, KAMC, bound revision and role. By KAMC and revision, identify the CEPs that used that revision and retrieve their receipts. A held delivery proves attempted use. Establish actual use from the receiving activity’s evidence before attributing downstream impact.

A reviewer shall be able to follow a result KAM back through the receipt and CEP manifest to the exact input KAM revisions. In the other direction, a changed KAM shall lead to the CEPs that used it, the affected results and the decisions that cited them. The journal and controlled sources remain the evidence base if the CLDB must be rebuilt.

For each alternative distinguish candidate identity, physical context, assessment rule and comparison population. A changed rule may permit reassessment using unchanged responses. A change to a physical input requires a justified new calculation or new evidence. A population change can alter the ranking without changing a physical response.

AGES may detect a dependency change, identify affected uses, rerun authorised checks and propose review. It shall retain the previous conclusion under its original scope. New evidence does not change the ratified configuration by itself. A transition requires a separately authorised disposition with its own applicability and effective date.

### 7.1 Verifiable journals and payloads

**Integrity profile retained from WD05.** Sections 7.1 and 7.2 form the integrity and attribution profile. A programme claiming this profile shall implement both sections, identify the records in scope and state the time interval for which it can supply the evidence. These controls can be applied to later lifecycle events under additional contracts. The common development profile here ends with FAL and controlled publication intake.

**Responsibility stays with the designated roles.** The configuration authority governs the approved configuration. The recipient owns its receipt. A records custodian attests a journal snapshot. The CLDB preserves discoverable links and permitted copies. A programme can implement these controls in existing repositories. The design uses hash links and authenticated commitments without distributed consensus, tokens or a transfer of decision rights.

#### 7.1.1 Evidence at issuance

For each delivery, the issuer shall freeze the CEPC, the contract revision, all TCIs, the authorised recipient, purpose, permitted use, source references and declared scope. The manifest shall include the following descriptor for every delivered representation.

| Field | Rule |
| --- | --- |
| TCN, KAMC, revision and selection | Identify the binding and the actual extract. Two views of one engineering parts list may differ. |
| Relative path or controlled locator | Use an unambiguous representation identifier. Reject duplicate paths, ambiguous normalisation, traversal and aliases. |
| Length and digest | Record the octet count and SHA-256 of the exact delivered octets, including line endings, encoding and any container headers. |
| Representation and method | Identify format, interpretation, generation inputs and applicable transform or tool revision through the binding and contract. Record whether each digest covers a transported container, decoded content or both. |

Hash the actual octets before interpretation. Preserve the bytes of scripts and their generated outputs as distinct representations. Never run a received script to determine its hash. If a mandatory object travels by reference, the receiver shall obtain the authorised revision and check its digest before acceptance. A missing object leaves the corresponding check unresolved. A root or a locator cannot recreate lost content.

The reference encoding uses UTF-8 JSON with no byte order mark, no insignificant whitespace and no trailing newline. Its keys are unique ASCII strings in ascending byte order. String values use valid Unicode scalar values with no normalisation. Use the string escaping of RFC 8785. Arrays retain their order. Allowed scalars are strings, booleans, null and integers between −9007199254740991 and 9007199254740991 inclusive. For other numeric domains use a contract-defined decimal string and explicit unit or preserve the data as opaque payload bytes. Reject duplicate keys, alternative encodings, unsupported numbers and unknown critical fields. This restricted encoding applies to control records, never to the original payloads.

Let `C(x)` be those bytes and `H(x)` the 32-byte SHA-256 result. Persist hashes as 64 lowercase hexadecimal characters. Construct the payload root over `C(descriptor)` in ascending order of TCN and representation path, using the tree below. Store `H(C(manifest))` separately. In the example the manifest contains the entire descriptor list. The payload root allows a specific file commitment to be checked without disclosing every other descriptor.

#### 7.1.2 Two ordered histories

| Journal | One entry represents | Minimum links |
| --- | --- | --- |
| `ssot_dispatch` | One frozen issue of one CEP | Profile and journal ID, sequence, predecessor digest, issue time, issuer, CEPC, manifest digest, payload root and file count |
| `ssot_journal` | One delivery attempt with its recorded outcome | Profile and journal ID, sequence, predecessor digest, event and retry IDs, CEPC, precise dispatch digest, manifest digest, payload root, receiver, time and receipt evidence |

For each journal separately, the first sequence is 1 and its previous hash is 64 zeros. Every other entry carries the hash of its immediate predecessor. Compute `entry_hash = hex(H(C(entry)))`. The entry excludes its own calculated hash, database indexes and convenience columns. For a dispatch the entry is the dispatch body. For a completed attempt in the reference implementation the entry is the signed receipt envelope, including its signature. An event or package number need not be chronological.

A writer shall atomically check the expected prior head, assign the next position, append the entry and advance the head. Reject stale heads, reused identifiers with different contents, gaps, reordering and deletion. Corrections append new records. A retry of identical bytes and bindings reuses the CEPC and TCNs and creates a new event linked to the earlier attempt. Enforce idempotency at the receiving application. If a receipt is missing, record the outstanding attempt without inventing a recipient signature. Append any later receipt as a linked event. The supplied replay covers completed attempts only.

#### 7.1.3 Merkle checkpoints and independent custody

The predecessor chain supports sequential replay. A separate binary Merkle tree supports proof of inclusion and comparison of two snapshots. Apply the RFC 9162 tree algorithms to the ordered byte strings `C(entry)` in each journal. The empty root is `H(empty)`. A single leaf is `H(0x00 || leaf_bytes)`. For more than one leaf split at the largest power of two strictly below the leaf count. Combine subtrees as `H(0x01 || left_root || right_root)` using raw 32-byte child roots. Never duplicate the final odd leaf. Proof indexes start at zero. The same construction is used for payload descriptors.

At the declared interval and before relying on a closed delivery set, a designated custodian shall sign a checkpoint. Bind the profile, programme scope, journal identities, tree sizes, Merkle roots, last entry hashes, predecessor checkpoint digest, signer, time and applicable policy. A common checkpoint may cover both histories. Retain the checkpoint or its fingerprint independently of the journal writer under access and retention controls. The verifier shall obtain the trust anchor and the expected latest checkpoint from an authenticated channel independent of the evidence being audited.

| Question | Required evidence | Limit |
| --- | --- | --- |
| Was this exact event recorded? | Entry bytes, index, proof, tree size and authenticated root | Inclusion says nothing about technical correctness. |
| Does this snapshot extend the previous one? | Two authenticated roots and sizes for the same log, plus a consistency proof | Compare against the previously retained checkpoint. A log cannot establish its own latest state. |
| Was the expected history shortened or replaced? | Independent expected head, pinned trust material and comparison of the applicable scope | A valid old signature alone cannot establish freshness. Events after the last known checkpoint need separate reconciliation. |
| Was every required event recorded? | Reconcile issuer and receiver populations, delivery obligations, missing receipts and exceptions | An event omitted before logging cannot be discovered from the tree alone. |

Preserve any conflicting heads, suspend reliance on the affected interval and refer the discrepancy to the designated authority. A local verification result shall identify the scope and last independently evidenced head. Full replay may replace a compact proof when all protected data are available.

### 7.2 Signed receipts and dispositions

**Trust model.** Before acceptance, the verifier shall establish the signer's identity, the validity of the signature and the signer's delegated authority for this exact action. The programme identifies the responsible person, accountable organisation, delegating authority, permission, scope, validity period and revocation path. A certificate identifies a key holder under an issuing policy. A separate authorisation record establishes the holder's powers.

| Signed object | Accountable signer | Required binding |
| --- | --- | --- |
| Receipt | Designated recipient for the named workspace | Event ID, retry link, CEPC, TCNs, dispatch and manifest digests, payload root, target, purpose, applicability, performed checks, decision, reason, time and permitted use |
| Disposition | Competent configuration authority | KAMC, revision, exact decision payload digest, supporting evidence and prior decision where relevant, effectivity, limits, rationale and the specific rights granted or withheld |
| Checkpoint | Delegated records custodian | Journal heads, sizes, roots, predecessor checkpoint, policy and observation time |

A failed receiver check can produce a valid signed `HELD` receipt. The package stays held. A valid `ACCEPTED` receipt binds only the stated receiving task. Disposition and release each require their own authorised decision. A disposition that recurs unchanged in multiple packages can retain one signature when the scope is unchanged. Each manifest shall commit to the envelope it actually carries or references. A wider package scope cannot expand a narrower disposition.

#### 7.2.1 Signature envelope and validation

The reference envelope has two members, `body` and `signature`. The body includes its profile, record kind, signer ID, named identity, SHA-256 certificate fingerprint over DER, authority scope, policy digest, claimed UTC time and object-specific fields. The detached signature member includes the signer ID, the same fingerprint and the signature encoded in standard padded Base64. Sign the ASCII prefix `S-ATLAS/WD05/` followed by the lowercase kind (`receipt`, `disposition` or `checkpoint`), a single zero octet and `C(body)`. The example uses Ed25519 over those exact bytes. SHA-256 is used for commitments. A project shall identify approved algorithms, supported parameters, policy revision, canonicalisation and migration rules in its contract.

1. Obtain the expected profile, identifiers, action, scope, trust anchors, delegation policy and validation time from controlled sources. Treat values inside the envelope as claims until verified.
2. Check encoding, mandatory fields and all applicable references. Recompute file, manifest, event and checkpoint commitments. Confirm that the presented decision describes the expected product, occurrence, task and revision.
3. Validate the X.509 certification path to an approved trust anchor under the applicable policy. Check issuer signatures, validity, constraints, key usage, extended usage, critical extensions, revocation status and the freshness of that information. Bind the verified public key to the named actor.
4. Verify the detached signature, role, delegation chain, scope, separation of duties and event time. Retain the verification evidence and applicable policy. Never use a receiving credential to ratify a configuration solely because it signed an earlier receipt.
5. Record the result independently from the business outcome. A failed or unresolved trust check blocks reliance on the affected action. Preserve the evidence and escalate for review. A successful check alone cannot alter an installed configuration or issue a Data Module.

| Audit state | Interpretation | Action |
| --- | --- | --- |
| VERIFIED | All claimed checks under the stated profile and time basis passed | Read the signed decision and enforce its limits. |
| INVALID | A contradiction, wrong signature, unauthorised scope or failed integrity check was established | Quarantine the affected evidence. Preserve the discrepancy and refer it for disposition. |
| INDETERMINATE | Mandatory evidence, trustworthy time, status data or an independent checkpoint is unavailable | Withhold reliance and obtain evidence. Do not infer a technical failure. |

#### 7.2.2 Continuity of evidence

The programme shall define key custody, identity proofing, delegation changes, incident handling, revocation and evidence renewal. For historical reliance, retain the signed bytes, original payloads or controlled references, certificate chain, policy and delegation history, relevant revocation evidence, independent checkpoints, validation outcomes and suitable evidence of time. A claimed timestamp alone cannot establish when a signature existed. A programme may use an RFC 3161 time-stamp authority. Plan revalidation and new evidence before algorithms weaken or required records become unavailable. Link any renewed evidence to the old evidence without overwriting it.

These records support a finding of attribution and can provide evidence in a dispute. A conclusion about legal non-repudiation depends on the applicable law, identity assurance, custody of the private key, authority and reliable time evidence. Signature validity alone cannot establish those conditions, physical conformity or compliance with all airworthiness obligations.

### 7.3 Decision boundaries in a verified exchange

```mermaid
flowchart TD
    S["Controlled source revisions"] --> D["Frozen dispatch"]
    D --> R["Signed receipt"]
    D --> H["Independent checkpoint"]
    R --> H
    R --> L["CLDB history"]
    L --> A["AGES reassessment"]
    A --> C["Authority review"]
    C --> B["Signed disposition"]
    B --> S
    B --> P["Publication impact review"]
```

The example shows one feedback path. The relevant input evidence precedes each decision. A later authorised revision may be used in a new dispatch. The loop never edits an earlier signed object. The CSDB governs editorial review and any subsequent publication release.

## 8. Conformance and tests

**WD06 reporting.** State the applicable parts, revisions and excluded capabilities. Report results for the exchange contract, the retained WD05 integrity profile and the Part 5 policy checks separately. A retrospective assessment shall clearly distinguish the original signed evidence, the newly selected policy and any hypothetical changes. See Section 6.11 for adoption tests.

The initial unit of conformance is **one specified contract revision, one intended use, one toolchain and one declared scope**. Record the actual versions and retain the evidence from both sides.

| Test | Deliberate condition | Required observation |
| --- | --- | --- |
| Positive | Valid, comparable record | Receiver accepts for the declared use and can trace all mandatory facts |
| Semantic negative | Valid structure and value, wrong operating condition or occurrence | Receiver withholds the affected use, names the conflict and keeps the claim open |
| Valid adverse result | Complete, comparable evidence fails a performance limit | Receiver accepts the result, records FAIL and blocks unsupported selection |
| Unaffected control | An independent subject has no shared changed dependency | Its status and content remain unchanged |
| Missing dependency | One required KAM revision can no longer be resolved | Receiver withholds acceptance, identifies the missing revision and requests recovery |
| TCN integrity | A TCN is missing or is reassigned to a different pair | Block acceptance. Keep the original registered mapping intact. |
| Syntax and semantics | Valid character pattern but unknown ICC, route or use | Withhold acceptance pending a registered mapping |
| Storage boundary | A historical CLDB record is presented as authority to change a KAM | Refuse the change and identify the SSOT owner |
| FAL intake | A conforming transfer is offered as a publication release | Record intake only. Require a separate editorial process. |
| Duplicate pair | Two TCIs carry the same CEPC and KAMC | Reject the duplicate and retain evidence of the conflicting entries |
| Revision comparison | One TCI binds two revisions of the same KAM | Check both explicit roles. Hold if either role is ambiguous. |
| Retry | The unchanged CEP is sent again | Same CEPC and TCNs, new linked event and no duplicate engineering decision |
| Replay | The same event ID and content arrive twice | Receiver recognises the duplicate and preserves the original outcome |
| Correction | A revised exporter generates identical geometry | New exporter revision, CEPC and TCNs, unchanged CAD KAM revision, recorded comparison and new receipt |
| Change | The same candidate is evaluated in a new physical context | Earlier verdict remains visible. New evidence receives its own scope and disposition. |
| Recovery | Rebuild the CLDB from the retained journal and evidence | The same decision lineage, unresolved items and review candidates can be recovered |
| Actual bytes | Alter one byte in a representation while keeping the manifest unchanged | Payload comparison fails even if the manifest digest still matches. |
| Journal continuity | Delete an entry, exchange positions, break a link or replay a valid old checkpoint | Identify the discrepancy relative to the independently retained head. |
| Inclusion and consistency | Alter a sibling hash or use the wrong tree size or log | Reject the proof under the expected authenticated checkpoint. |
| Attribution | Change HELD to ACCEPTED, replace the signed scope or substitute a receiver signature for an authority signature | Refuse reliance. Preserve the earlier recorded business outcome. |
| Time and delegation | Present revoked credentials, stale status evidence or an unsupported historical time | Distinguish invalid evidence from missing evidence. Neither permits release. |
| Independent control | Verify the unchanged history, then replay an unchanged delivery under a fresh event ID | The original remains verifiable. The retry has its own receipt and no duplicate operational effect. |

An activity is covered when its required knowledge is accounted for and each necessary outgoing use has a named contract or a justified termination. A contract is demonstrated only for the cases and environment actually tested. A synthetic example does not establish operational interoperability or airworthiness.

### Review measures

Report the number of required facts with identified authoritative sources over all required facts. Separately report the number of necessary handoffs with successful receiver tests over all necessary handoffs. For reconstruction, report how many sampled decisions can be traced to the exact evidence and authority that applied at the time. Record scope, exclusions and unknown denominators.

## Annex A. Standards crosswalk

**TCI terminology.** TCI, TCN, CEPC and KAMC are S-ATLAS proposals. The mappings below are candidates for the objects that the two codes may identify. An implementation must document the mapping before accepting an external equivalent.

**Informative review · 17 December 2026.** The names *Knowledge Asset Module* and *Contract Exchange Package* are proposed S-ATLAS terms. No established use of either exact expression in this sense was identified in the public sources checked. The underlying concepts have substantial precedents. This review uses official scopes, public definitions and industry guidance. It does not establish novelty, full normative equivalence or conformance. ISO/TS denotes a Technical Specification. A programme must select its editions and verify the detailed requirements before claiming compliance.

### A.1 Knowledge, classification and representations

| Question | Existing reference and scope | Proposed S-ATLAS use |
| --- | --- | --- |
| What can be managed as knowledge? | [ISO/TS 10303-1761:2010](https://www.iso.org/standard/56323.html) models an information product, including file identification and product views. [ISO/TS 10303-1290:2023](https://www.iso.org/standard/87097.html) distinguishes a document, its versions, representations and files. | Reuse existing identifiers. Add a scoped claim, its designated authority, permitted uses and change dependencies to the KAM record. |
| What information should an activity produce? | [ISO/IEC/IEEE 15289:2019](https://www.iso.org/standard/74909.html) connects lifecycle activities with documentation items. Its scope excludes models and software that fall outside those items and their records. | Start with the process mapping. Explicitly cover governed executable code, models and observations where the activity depends on them. |
| How can a KAM be classified? | [IEC 81355-1:2024](https://webstore.iec.ch/en/publication/68281) classifies information containers by content through the **information kind classification code (ICC)**. | Record the ICC edition and value as metadata. This profile also embeds the assigned kind in the KAMC. Keep the publication infoCode separate. |
| What constitutes the digital design definition? | [ISO 16792:2021](https://www.iso.org/standard/73871.html) addresses digital product definition with a 3D model alone or accompanied by a digital 2D drawing. [STEP AP242:2025](https://www.iso.org/standard/84300.html) covers managed engineering data, geometry, assemblies, interfaces and design changes. | Declare which data set governs the definition. Identify what the chosen STEP export preserves, what it omits and what the receiver measures after import. |
| How does a publication object fit? | [S1000D](https://s1000d.org/?page_id=101) identifies a Data Module by its Data Module Code (DMC) within the publication environment and separates status from content. | A controlled DM can fulfil a publication KAM role. Preserve its native identity, issue, language and status. Assigning a DMC to a CAD model is unnecessary. |

### A.2 Package, contract and acceptance

**The closest general engineering analogue to the CEP is the Technical Data Package (TDP) in [ISO 10303-232:2002, STEP AP232](https://www.iso.org/standard/27831.html), confirmed in 2025.** Its public scope refers to a TDP element (§3.5.27) and a TDP (§3.5.28). It relates disclosure to the business purpose and supports configuration, parts lists, geometry, placement, revisions and change records. A TDP element can correspond to a KAM representation. A KAM may supply several elements.

AP232 explicitly identifies groups of finite element models, controls and results. Its scope excludes prescribing the technical content of analysis or test data used as evidence when considering a design change. A receiver still needs to know which load case, support and requirement apply.

| Engineering question | Existing reference and scope | Proposed S-ATLAS use |
| --- | --- | --- |
| Which rules specify the exchange? | [OASIS PLCS Business DEX guidance](https://docs.oasis-open.org/plcs/dexlib/R4/dexlib/help/dex/techdes_bus_concept.htm) describes tailoring data exchange specifications to a business context. | Map the reusable technical requirements to a contract revision. Each CEP records the actual values and revisions delivered. |
| How can several files and links travel together? | [ISO 10789:2011 §3.5](https://www.iso.org/standard/46101.html) describes a ZIP-based TDP for space projects. [ISO 21597-1:2020](https://www.iso.org/standard/74389.html) supports linked local and remote resources for the built environment. | Treat these as domain examples. Select packaging and resolution rules in the profile. A CEP is a logical delivery regardless of the carrier. |
| What was received? | [ISO/TS 10303-1265:2024](https://www.iso.org/standard/89651.html) addresses envelope metadata and acknowledgement. | Keep delivery acknowledgement distinct from acceptance for the stated engineering task. |
| What does testing establish? | [ISO/TS 10303-332:2002](https://www.iso.org/standard/27832.html) specifies abstract AP232 conformance tests. Its scope excludes executable test creation, interoperability and acceptance testing. | Supply a repeatable receiver test with a valid case, a deliberate semantic defect and an unaffected control. Record the observed results separately from any standards conformance verdict. |

### A.3 Domain content and evidence

| Scope | Candidate reference | What the profile still needs to decide |
| --- | --- | --- |
| Simulation | [STEP AP209:2014](https://www.iso.org/standard/59780.html) addresses multidisciplinary analysis and design. [STEP AP243:2021, MoSSEC](https://www.iso.org/standard/72491.html) covers study context, model definitions, assumptions, justification and results history. AP243 leaves detailed simulation formats and particular business processes open. | Select actual solver inputs and outputs, allowable simplifications, units, uncertainty, numerical comparison criteria and accountable reviewers. |
| Software used to create a representation | [ISO/IEC 5962:2026, SPDX 3.0](https://www.iso.org/standard/93810.html) provides metadata for software composition, builds, dependencies and provenance. | Specify the exact script, parameter values, environment and test needed to reproduce the conversion. Distinguish the software BOM from the aircraft parts list. |
| Configuration through life | [STEP AP239:2024, PLCS](https://www.iso.org/standard/78832.html) covers effectivity, installation positions, configurations and predicted or observed states. | Bind each claim to the correct installed occurrence and define which changes require a new assessment. |
| Additive manufacturing | [ISO/ASTM 52951:2026](https://www.iso.org/standard/76828.html) covers part data packages from design to acceptance. Its detailed reference process is laser powder bed fusion of metals. | Check the actual process, task and evidence required by the manufacturer. A simulation CEP cannot by itself authorise manufacture. |
| Evidence retention | [ISO 20104:2015, PAIS](https://www.iso.org/standard/67056.html) separates digital information objects from submission packages for archive transfer and validation. [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) describes entities, activities, agents and derivation. | Decide who retains original evidence and which provenance links allow CLDB reconstruction and AGES reassessment. Keep archive intake and engineering acceptance separate. |

**Practical adoption rule.** For each contract field, record the external scheme and edition, source field, target field, mapping quality, any loss and the receiver test. Use an existing representation where it carries the required meaning. Document a local extension only for a demonstrated gap. No universal ICC to S1000D infoCode mapping is assumed.

### A.4 Cryptographic integrity and attribution

| Reference | Use and boundary |
| --- | --- |
| [NIST FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) and [RFC 9162 §2.1](https://www.rfc-editor.org/rfc/rfc9162.html#section-2.1) | SHA-256 and the binary tree, inclusion and consistency algorithms. S-ATLAS defines the journal semantics and signed checkpoints. The example does not implement a public Certificate Transparency service. |
| [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785.html) | Canonical JSON for interchange. The control encoding in Section 7.1 deliberately restricts keys and numbers. |
| [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html) and [RFC 8410](https://www.rfc-editor.org/rfc/rfc8410.html) | X.509 certification paths, usage constraints and Ed25519 public keys. The example accepts a direct issuer and a closed synthetic roster. |
| [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032.html) and [NIST FIPS 186-5](https://csrc.nist.gov/pubs/fips/186-5/final) | Signature method and evidentiary purpose. An implementation and its approval status must be assessed separately. |
| [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161.html) | A time-stamp protocol option for evidence of existence. The demonstrator uses a simulated clock. |

## Basis for review

- [S-ATLAS reference architecture](https://github.com/AmedeoPelliccia/S-ATLAS/blob/4d0213d4f46f081e671dc868863580c7d2f0f5f4/System-of-Systems/docs/ARCHITECTURE.md) and [evolution ontology](https://github.com/AmedeoPelliccia/S-ATLAS/blob/4d0213d4f46f081e671dc868863580c7d2f0f5f4/System-of-Systems/docs/AGES_Evolution_Ontology.md), English review snapshot.
- [S1000D](https://s1000d.org/?page_id=101), Issue 7, 16 July 2026, Chapter 4.3, Tables 2 and 3, and Chapter 8.2.5, Table 4. The common profile borrows the segmentation principle. Each adopter selects the actual applicable issue and project rules.
- [IEC 81355-1:2024](https://webstore.iec.ch/en/publication/68281), §§4–5 and Annex B, Tables B.1 and B.2. The [published preview](https://cdn.standards.iteh.ai/sist-preview/104994/20b5e340376145c2800cf6f316fd3fe2/IEC-81355-1-2024.pdf#page=13) covers classification and designation. The allocation of a class to any specific asset is an engineering judgement for review.

**Open for review.** Can a second recipient reproduce the selected rules and the reason a use was held, while keeping human approval separate? The activity map, decision codes and conformance vocabulary remain working choices. The catalogue and profile require validation by each adopting programme.
