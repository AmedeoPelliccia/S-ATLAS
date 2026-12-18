# AMPEL360 · Lifecycle phases by epoch

**WD08 · Programme example · 18 December 2026 · Open for review**

[AMPEL360](../README.md) · [Common lifecycle model](../../../System-of-Systems/Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md) · [Documentation checks](../../../System-of-Systems/Lifecycle-Architecture/Documentation_Readiness.md) · [System 21 study](../studies/system-21/README.md)

AMPEL360 groups its work by the result each phase primarily supports. This example uses the seventeen phase names from the earlier lifecycle model. The current concept study uses LC-A. The remaining phases illustrate a possible programme organisation. A label records neither progress nor approval.

| Epoch | AMPEL360 phases | Principal result |
| --- | --- | --- |
| **E1** · Digital aircraft definition | LC-A to LC-D | An integrated Digital Mock-Up (DMU), early maintenance planning, maintainability checks and draft technical publications. |
| **E2** · Physical aircraft and demonstration | LC-E to LC-J | The first green aircraft, documented Configuration Zero before first flight, test and certification evidence and complete aircraft documentation before each delivery. |
| **E3** · Aircraft in service and its digital twin | LC-K to LC-N | A time-indexed record of each aircraft as operated, maintained and modified, reconciled with its digital twin. |
| **E4** · Retirement and material recovery | LC-O to LC-Q | A documented disposition for the airframe, each removed item and the resulting material and waste streams. |

Different organisations can use different phases for the same result. Record the responsible organisation, its local phase, the intended output and the subject of each exchange. A phase can support other epochs without changing its identifier. The four subcycles in the WD08 API proposal describe exchanges and do not determine the phase grouping.

## Follow one 21-50 support

The [documentation replay](../demonstrators/documentation-21-50/README.md) evaluates each event for both installations. The two flight cases are alternatives for the same demonstration question.

In **E1 / LC-C**, a maintainer checks access to the cooling pack support in the DMU. A technical author drafts the inspection task and illustration against the same occurrence and revision. In **E2 / LC-E and LC-F**, the team checks that the Configuration Zero instructions cover the installed support. If a temporary sensor obstructs access, the first-flight documentation review stays open until the team resolves the discrepancy and verifies the revised instructions.

At **E2 / LC-J**, the [installation study](../README.md#42-when-the-installation-changes) gives a useful counterexample. A description naming the mounting frame as the load receiver fits MSN 003. For MSN 004 the receiver is the cabin floor crossbeam. Copying the earlier description would hold the documentation check for MSN 004 even if the XML were valid. Correcting a draft still requires release and a fresh check for that aircraft.

In **E3 / LC-K** the team tracks a replacement against the individual aircraft. **E4 / LC-P** records recovery from a retired donor. Only evidence of installation changes the recipient's history. The scenarios are illustrative. No physical aircraft, released publication or delivery is claimed.

## E1 · Digital aircraft definition

An integrated Digital Mock-Up (DMU) with controlled interfaces, requirements, verification evidence, early maintenance planning and draft technical publications.

Start maintenance planning and technical publications alongside the DMU. Keep two lists of required documents, one for the first-flight test article and one for each delivery configuration. For every item record the owner, design source, intended user, applicability, verification method and due event. A design change reopens the affected tasks, illustrations and document checks.

A rig result belongs here when it supports the digital definition. A test of an identified physical aircraft configuration contributes to E2. The authorised scope of an assembly may become available before the complete DMU is ready.

### LC-A · Concept definition

Define the mission, top-level aircraft requirements, operating conditions, feasibility, cost and environmental objectives. Retain the trade studies, including rejected options, units, assumptions and uncertainty. Set a common service requirement and system boundary for lifecycle comparisons.

Agree the maintenance concept, target users and publication scope for flight testing and customer deliveries.

### LC-B · Preliminary design

Allocate functions, requirements and interfaces. Record the initial architecture, aerodynamic and structural sizing, supplier assumptions, functional hazard assessment, certification plan and proposed means of compliance. Define maintainability criteria for access, isolation and removal. Plan the tasks, supplier inputs, Data Modules and illustrations needed for each configuration.

### LC-C · Detailed design and digital mock-up

Control the three-dimensional definition, engineering bill of materials, interface documents, software and hardware configurations, stress and fatigue analyses and safety evidence. Walk through the maintenance tasks in the DMU. Draft procedures, parts information, illustrations and applicable instructions for continued airworthiness (ICA). Link each draft to the design revision and installation it describes.

### LC-D · Virtual and rig verification

Before each campaign, conduct a test readiness review (TRR) for the applicable rig, specimen, instrumentation, procedures and safety limits. Link simulations, hardware-in-the-loop tests, integration rig results and coupon tests to the requirements and configurations assessed. Record discrepancies separately from readiness.

Rehearse draft tasks on the DMU or rig with maintainers. Record access, tooling and sequence findings and identify steps that still require confirmation on the physical article.

## E2 · Physical aircraft and demonstration

The first green aircraft, documented Configuration Zero before first flight, test and certification evidence and complete aircraft documentation before each delivery.

Two distinct reviews cover the physical aircraft. The first covers the test article and its intended flight. The delivery review repeats for every aircraft against its own configuration and obligations. Keep each decision with its scope, manifest revision, reviewer and timestamp. Reopen the affected review if a last-minute change alters the configuration or documentation.

Two work streams can overlap. LC-E, LC-F and LC-G cover the physical article and demonstration. LC-H, LC-I and LC-J cover industrial preparation, build and delivery. Tooling and supplier planning may begin during E1. The first flight, the type decision and delivery are separate events.

### LC-E · Prototype and test assembly

Build each structural or flight-test article against its authorised test definition. Record serialised parts, instrumentation, concessions, conformity evidence and configuration differences from the proposed production design. Identify the permitted production route and the conditions for the next test.

Define the completion scope of the green aircraft. Identify Configuration Zero by article, revision, date and open deviations. Record whether the green aircraft matches this reference. Reconcile the installed hardware, software, instrumentation and concessions with the baseline. Verify the draft instructions on the article and record outstanding findings.

### LC-F · Ground and flight tests

**Before first flight**, document Configuration Zero and every difference between that baseline and the aircraft prepared for flight. Verify the applicable test plan, flight limitations, operating and emergency procedures, ground servicing, maintenance and inspection instructions against the actual fit. Confirm that flight and ground teams can retrieve the controlled issues authorised for test use. Hold the documentation check for missing evidence or an unresolved discrepancy.

Review readiness before each ground campaign. Before the relevant flight, record the flight readiness review (FRR), applicable flight authorisation, approved conditions and operating limits separately. Record first flight only when it occurs. Link ground, fatigue, envelope expansion and performance results to the tested article, flight or run and test conditions.

Compare the configuration flown with Configuration Zero. Bind each result to the actual test configuration, including temporary instrumentation.

### LC-G · Type certification

Evaluate evidence against the applicable certification basis and environmental requirements. Track findings, limitations and the disposition of each compliance claim. Record the competent authority's type decision and the applicable approved design at exit. Test completion permits evidence review while unresolved findings can keep the decision open.

### LC-H · Manufacturing engineering and tooling

Develop the manufacturing bill of materials, routings, tooling, automation, work instructions and inspection plans. Reconcile preliminary tooling and process definitions with the approved design before the release that relies on it. Track production approval and industrial readiness independently.

### LC-I · Supply chain and first article

Qualify suppliers and special processes. Identify the part, revision and process covered by each first article inspection (FAI). Record its findings and any separate physical configuration audit (PCA). Confirm the applicable production basis before authorising serial build.

### LC-J · Serial production and delivery

Capture final assembly line (FAL) installation records, cabin completion, acceptance testing and the actual configuration of each aircraft. Resolve differences against the applicable released design, including authorised deviations. Keep individual airworthiness certification, customer acceptance and delivery as separately dated records.

**Publication intake at the FAL.** Send the authorised design and as-built evidence to the Common Source Data Base (CSDB) for review against the E1 drafts. Include the manufacturer serial number (MSN), installed part, occurrence and location, modification state, deviations, restrictions, source revisions and affected publications. A receipt leaves the release decision open.

**Before each delivery**, reconcile the complete documentation set against the final as-delivered configuration for that MSN. Check the required operating manuals and supplements, maintenance programme inputs, ICA, parts, wiring, repair and supplier data, conformity and aircraft records. Account for customer options, software and late changes. Record the basis for each exclusion.

For each applicable item, check the exact issue, effectivity, release evidence and recipient access. Hold delivery for that MSN if any required item is missing, obsolete, inapplicable, unreleased or inaccessible. Retain the checked manifest and decision separately from the handover receipt. Repeat the check for the next aircraft even if it shares a nominal configuration.

## E3 · Aircraft in service and its digital twin

A time-indexed record of each aircraft as operated, maintained and modified, reconciled with its digital twin.

An approved change can reopen E1 design work or E2 tests while the current aircraft stays in E3. LC-M groups change decisions in this example. Configuration control applies in every epoch.

### LC-K · Fleet operations and maintenance

Record entry into service (EIS) when the operator's defined event occurs. Track flight hours and cycles, defects, inspections, maintenance, repair and overhaul (MRO), installed parts and actual retrofit embodiment. Keep the as-maintained configuration by aircraft and date.

Use the delivery manifest as the starting point for the aircraft's in-service publications. Keep it intact as later issues take effect. Update maintenance data, technical publications and the twin against the effective installation history. Preserve observation times, estimates, data gaps and unresolved differences.

### LC-L · Continuing airworthiness

Assess service findings, airworthiness directives (ADs), service bulletins (SBs), life limits and inspection status. Record applicability, the basis for any mandatory action, compliance deadlines and evidence of completion. Route proposals requiring design change to LC-M. Track required operational or maintenance action independently.

### LC-M · Configuration and change management

Classify the change, establish the applicable approval route and identify affected installations and deliverables. Where necessary, return to design, compliance and industrial reviews. Record the authorised predecessor and successor revisions, decision authority, supporting evidence, effective scope and release instructions. Require a separate installation record for each actual embodiment.

### LC-N · Product evolution

Assess candidate technologies, derivatives and earlier alternatives against current constraints. A technology readiness level (TRL) describes maturity under stated conditions. Even a TRL 8 demonstration can only support a proposal here. Within its delegated scope, AGES can trigger reassessment and index the result in the Common Latent Database (CLDB). The responsible authority records any disposition at LC-M.

## E4 · Retirement and material recovery

A documented disposition for the airframe, each removed item and the resulting material and waste streams.

A donor aircraft can be in E4 while a recipient remains in E3. Keep the donor removal, eligibility decision and recipient installation separate. Track material quantities and unresolved balances through final disposition.

### LC-O · Phase-out and decommissioning

Distinguish temporary storage, lease return and permanent withdrawal. Identify the applicable preservation instructions and revision, custody, records transfer and registration status. Allocate components to recovery and residual material to disposal as appropriate. One aircraft can feed both paths.

### LC-P · Component recovery and reuse

Identify removed components by part and serial number. Reconcile history, life consumption, condition, applicable release evidence and receiving installation eligibility. Hold items with unresolved traceability. Record each authorised installation separately. Send items condemned for disposal to LC-Q under controlled disposition.

### LC-Q · Dismantling and recycling

Record material separation, hazardous substance handling, custody transfers, recycling yields and disposal evidence against the applicable rules and contracts. Reconcile recovered components and residual materials to avoid double counting in the lifecycle assessment.

## Decisions and exchanges

The rows below are dependencies between tasks. They can repeat or overlap. Their order does not impose a programme schedule.

The roles below are illustrative. Each programme identifies the competent organisation and any delegated privilege for each decision. Keep evidence receipt, review, authorisation and execution distinct. Record the source revision, scope, decision, responsible role, date and reason, including a hold or rejection.

| Handoff | Evidence and receiving decision | Responsible roles |
| --- | --- | --- |
| LC-A → LC-B | Mission concept review (MCR) and system requirements review (SRR) establish the mission, requirements and comparison baseline. | Programme lead and chief engineer |
| LC-B → LC-C | Preliminary design review (PDR) accepts the architecture, allocations, interfaces, maintainability criteria, publication plan and safety assumptions for detailed design. | Design, maintenance and publication leads |
| LC-C → LC-D | Critical design review (CDR) identifies the design and draft tasks to verify. A separate campaign TRR admits the rig test. | Design lead for CDR, test lead for TRR |
| LC-D → LC-E | Review rig reports, build definition, intended use and open risks before authorising the specified prototype build. Assign outstanding maintenance task checks on the physical article. | Design, test and manufacturing leads |
| LC-E → LC-F | Accept the article for the named ground campaign. Before first flight, verify Configuration Zero documentation and all changes to the flight article. Check FRR and flight authorisation separately. | Configuration and publication leads, test lead and competent flight authorisation issuer |
| LC-F → LC-G | Receive configuration-specific results, deviations and unresolved findings for compliance assessment. | Test team and applicant's compliance lead |
| LC-G → LC-H | Record the type certificate (TC) decision and applicable approved design for the industrial release that requires it. | Type certification authority, then manufacturing engineering for incorporation |
| LC-H → LC-I | Production readiness review (PRR) checks tooling, process qualification, work instructions and capacity for the proposed activity. | Industrial and quality leads |
| LC-I → LC-J | Check applicable production approval or other permitted route, released definition, supplier evidence, FAI and any required PCA. | Responsible production and quality roles |
| LC-J → LC-K | Before each delivery, verify the complete released documentation and recipient access for that MSN. Keep the delivery decision, handover receipt and EIS separate. | Competent issuer for the aircraft certificate, publication authority for release, delivery team and operator for their events |
| LC-K → LC-L | Assess operational evidence against affected configurations and continuing airworthiness obligations. | Operator and responsible continuing airworthiness organisation |
| LC-L → LC-M | Review a change request with affected installations, safety impact and urgency. | Continuing airworthiness and change control leads |
| LC-M → LC-N | Commission a study with a question, constraints, population and reconsideration trigger. | Change control lead and study owner |
| LC-N → LC-M | Assess the proposal, evidence, uncertainty and applicability. An accepted study still requires the relevant change process. | Study owner and configuration authority |
| LC-M → LC-B | Reopen design work with controlled requirements and a plan to revisit affected approvals. | Configuration authority and design lead |
| LC-M → LC-J | Verify change approval, released manufacturing instructions and serial effectivity before cut-in. Record installation after execution. | Design approval holder or competent authority within scope, production release and installation teams |
| LC-M → LC-K | Check applicable approval, retrofit instructions and aircraft eligibility. Record work performed and release to service separately. | Responsible design, maintenance and certifying roles |
| LC-K → LC-O | Approve the withdrawal or storage plan and transfer the aircraft records. | Owner, operator and records custodian |
| LC-O → LC-P | Identify items for controlled removal and assessment against their records. | Asset owner and responsible removal organisation |
| LC-O → LC-Q | Document residual material, hazardous substances, custody and authorised disposal. | Asset owner and dismantling organisation |
| LC-P → LC-Q | Record the disposition of condemned items and prevent unintended return to service. | Component custodian and disposal organisation |
| LC-P → LC-K | Verify item release, history and installation eligibility against the receiving configuration. Record the installation only after it occurs. | Receiving maintenance organisation and authorised certifying personnel |
