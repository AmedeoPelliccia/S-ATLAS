# Aircraft Products Lifecycle Model

[System of Systems](../readme.md) · [Lifecycle Database List](../Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md) · [Glossary](../docs/GLOSSARY.md) · [AGES evolution ontology](../docs/AGES_Evolution_Ontology.md)

**APLM-SATLAS-A-00 · Proposed reference model**

Use this model to identify the decision a team must make, the evidence it receives and the record it returns. Use the Lifecycle Database List (LDBL) to locate the source and owner of each fact. The initial implementation scope extends through final assembly and publication intake. LC-K through LC-Q describe how service, change and retirement inform future decisions.

## 1. Lifecycle and decision paths

Arrows show selected dependencies between activities. Work may overlap. Certification planning starts during development, manufacturing teams can prepare tooling before type approval and configuration control applies at every stage. A gate applies to a named activity, product configuration and scope. No arrow by itself grants approval.

```mermaid
flowchart TD
    A["LC-A · Concept definition"] -->|Requirements review| B["LC-B · Preliminary design"]
    B -->|Architecture baseline| C["LC-C · Detailed design and digital mock-up"]
    C -->|Design review| D["LC-D · Virtual and rig verification"]
    D -->|Build evidence| E["LC-E · Prototype and test assembly"]
    E -->|Article readiness| F["LC-F · Ground and flight tests"]
    F -->|Test evidence| G["LC-G · Type certification"]
    G -->|Approved type design| H["LC-H · Manufacturing engineering and tooling"]
    H -->|Production readiness| I["LC-I · Supply chain and first article"]
    I -->|Serial build release| J["LC-J · Serial production and delivery"]
    J -->|Aircraft and records| K["LC-K · Fleet operations and maintenance"]
    K -->|Service evidence| L["LC-L · Continuing airworthiness"]
    L -->|Change request| M["LC-M · Configuration and change management"]
    M -->|Study request| N["LC-N · Product evolution"]
    N -->|Proposal only| M
    M -->|Design work| B
    M -->|Released production change| J
    M -->|Released retrofit instructions| K
    K -->|Withdrawal decision| O["LC-O · Phase-out and decommissioning"]
    O -->|Recoverable items| P["LC-P · Component recovery and reuse"]
    O -->|Residual material| Q["LC-Q · Dismantling and recycling"]
    P -->|Ineligible items for disposal| Q
    P -->|Eligible item for installation review| K
```

Record failed reviews, open findings and revised evidence against the affected stage. A failed verification can return a design to LC-B or LC-C. Repeat the affected checks against the revised configuration and keep the original result.

## 2. Stage register

### LC-A · Concept definition

Define the mission, top-level aircraft requirements, operating conditions, feasibility, cost and environmental objectives. Retain the trade studies, including rejected options, units, assumptions and uncertainty. Set a common service requirement and system boundary for lifecycle comparisons.

### LC-B · Preliminary design

Allocate functions, requirements and interfaces. Record the initial architecture, aerodynamic and structural sizing, supplier assumptions, functional hazard assessment, certification plan and proposed means of compliance. Identify support and publication needs.

### LC-C · Detailed design and digital mock-up

Control the three-dimensional definition, engineering bill of materials, interface documents, software and hardware configurations, stress and fatigue analyses and safety evidence. Identify the design revisions used for verification and start preparing affected instructions for continued airworthiness (ICA).

### LC-D · Virtual and rig verification

Before each campaign, conduct a test readiness review (TRR) for the applicable rig, specimen, instrumentation, procedures and safety limits. Link simulations, hardware-in-the-loop tests, integration rig results and coupon tests to the requirements and configurations assessed. Record discrepancies separately from readiness.

### LC-E · Prototype and test assembly

Build each structural or flight-test article against its authorised test definition. Record serialised parts, instrumentation, concessions, conformity evidence and configuration differences from the proposed production design. Identify the permitted production route and the conditions for the next test.

### LC-F · Ground and flight tests

Review readiness before each ground campaign. Before the relevant flight, record the flight readiness review (FRR), applicable flight authorisation, approved conditions and operating limits separately. Record first flight only when it occurs. Link ground, fatigue, envelope expansion and performance results to the tested article, flight or run and test conditions.

### LC-G · Type certification

Evaluate evidence against the applicable certification basis and environmental requirements. Track findings, limitations and the disposition of each compliance claim. Record the competent authority's type decision and the applicable approved design at exit. Test completion permits evidence review while unresolved findings can keep the decision open.

### LC-H · Manufacturing engineering and tooling

Develop the manufacturing bill of materials, routings, tooling, automation, work instructions and inspection plans. Reconcile preliminary tooling and process definitions with the approved design before the release that relies on it. Track production approval and industrial readiness independently.

### LC-I · Supply chain and first article

Qualify suppliers and special processes. Identify the part, revision and process covered by each first article inspection (FAI). Record its findings and any separate physical configuration audit (PCA). Confirm the applicable production basis before authorising serial build.

### LC-J · Serial production and delivery

Capture final assembly line (FAL) installation records, cabin completion, acceptance testing and the actual configuration of each aircraft. Resolve differences against the applicable released design, including authorised deviations. Keep individual airworthiness certification, customer acceptance and delivery as separately dated records.

**Publication intake at the FAL.** Send the authorised design and as-built evidence to the Common Source Data Base (CSDB) for review. Include the manufacturer serial number (MSN), installed part, occurrence and location, modification state, deviations, restrictions, source revisions and affected publications. Record receipt, applicability review, editorial release and delivery separately. Check the initial package against the obligations and due dates for the aircraft. A receipt leaves the release decision open.

### LC-K · Fleet operations and maintenance

Record entry into service (EIS) when the operator's defined event occurs. Track flight hours and cycles, defects, inspections, maintenance, repair and overhaul (MRO), installed parts and actual retrofit embodiment. Keep the as-maintained configuration by aircraft and date.

### LC-L · Continuing airworthiness

Assess service findings, airworthiness directives (ADs), service bulletins (SBs), life limits and inspection status. Record applicability, the basis for any mandatory action, compliance deadlines and evidence of completion. Route proposals requiring design change to LC-M. Track required operational or maintenance action independently.

### LC-M · Configuration and change management

Classify the change, establish the applicable approval route and identify affected installations and deliverables. Where necessary, return to design, compliance and industrial reviews. Record the authorised predecessor and successor revisions, decision authority, supporting evidence, effective scope and release instructions. Require a separate installation record for each actual embodiment.

### LC-N · Product evolution

Assess candidate technologies, derivatives and earlier alternatives against current constraints. A technology readiness level (TRL) describes maturity under stated conditions. Even a TRL 8 demonstration can only support a proposal here. Within its delegated scope, AGES can trigger reassessment and index the result in the Common Latent Database (CLDB). The responsible authority records any disposition at LC-M.

### LC-O · Phase-out and decommissioning

Distinguish temporary storage, lease return and permanent withdrawal. Identify the applicable preservation instructions and revision, custody, records transfer and registration status. Allocate components to recovery and residual material to disposal as appropriate. One aircraft can feed both paths.

### LC-P · Component recovery and reuse

Identify removed components by part and serial number. Reconcile history, life consumption, condition, applicable release evidence and receiving installation eligibility. Hold items with unresolved traceability. Record each authorised installation separately. Send items condemned for disposal to LC-Q under controlled disposition.

### LC-Q · Dismantling and recycling

Record material separation, hazardous substance handling, custody transfers, recycling yields and disposal evidence against the applicable rules and contracts. Reconcile recovered components and residual materials to avoid double counting in the lifecycle assessment.

## 3. Decision and exchange matrix

The roles below are illustrative. Each programme identifies the competent organisation and any delegated privilege for each decision. Keep evidence receipt, review, authorisation and execution distinct. Record the source revision, scope, decision, responsible role, date and reason, including a hold or rejection.

| Handoff | Evidence and receiving decision | Responsible roles |
| --- | --- | --- |
| LC-A → LC-B | Mission concept review (MCR) and system requirements review (SRR) establish the mission, requirements and comparison baseline. | Programme lead and chief engineer |
| LC-B → LC-C | Preliminary design review (PDR) accepts the architecture, allocations, interfaces and safety assumptions for detailed design. | Design and systems leads |
| LC-C → LC-D | Critical design review (CDR) identifies the design to verify. A separate campaign TRR admits the rig test. | Design lead for CDR, test lead for TRR |
| LC-D → LC-E | Review rig reports, build definition, intended use and open risks before authorising the specified prototype build. | Design, test and manufacturing leads |
| LC-E → LC-F | Accept the identified article for the named ground campaign. Check FRR and applicable flight authorisation separately before flight. | Test lead, flight test lead and competent flight authorisation issuer |
| LC-F → LC-G | Receive configuration-specific results, deviations and unresolved findings for compliance assessment. | Test team and applicant's compliance lead |
| LC-G → LC-H | Record the type certificate (TC) decision and applicable approved design for the industrial release that requires it. | Type certification authority, then manufacturing engineering for incorporation |
| LC-H → LC-I | Production readiness review (PRR) checks tooling, process qualification, work instructions and capacity for the proposed activity. | Industrial and quality leads |
| LC-I → LC-J | Check applicable production approval or other permitted route, released definition, supplier evidence, FAI and any required PCA. | Responsible production and quality roles |
| LC-J → LC-K | Reconcile individual aircraft status, as-built records, required publication issues and delivery acceptance. Record EIS separately. | Competent issuer for the aircraft certificate, publication authority for release, delivery team and operator for their events |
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

## 4. Approval routes and reference selection

Use the programme's jurisdiction, certification basis, approved plans and contracts to identify the applicable edition or amendment for each activity. Record the identifier, revision, scope, role and applicability rationale with the evidence. Distinguish binding rules, accepted means of compliance, adopted methods and background material. An example in this section does not impose a role or reference on every programme.

### Civil aircraft examples

| Decision | European Union example | United States example |
| --- | --- | --- |
| Type design and changes | [Regulation (EU) No 748/2012, Annex I, Part 21](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02012R0748-20260807), Subparts B, D and E. Record the configurations covered by a [major change approval](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=10). | [14 CFR Part 21](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-21), Subparts B, D and E. Determine the applicable basis for the changed product. |
| Test flights | Part 21 Subpart P where applicable. Identify [approval of flight conditions](https://www.easa.europa.eu/en/faq/21919) and permit to fly (PtF) issuance separately, including the competent authority or eligible organisation acting within its privileges. | Determine the applicable [special airworthiness certificate](https://www.faa.gov/aircraft/air_cert/aw_cert/special_aw_certificates), such as an experimental certificate for an eligible purpose, and operating limitations. |
| Production | Part 21 Subpart G for production organisation approval (POA) or Subpart F where production without POA is permitted. Record the scope and limitations of the selected route. | Use the applicable route, such as a [production certificate](https://www.faa.gov/aircraft/air_cert/production_approvals/prod_cert) under 14 CFR Part 21 Subpart G. |
| Individual aircraft | Part 21 Subpart H. Keep conformity evidence separate from the individual certificate of airworthiness (CoA). | Select the appropriate airworthiness certification route under 14 CFR Part 21 Subpart H. |

The [EASA Part 21 appendices](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=34) identify three different records.

| Record | Purpose |
| --- | --- |
| EASA Form 1 · Appendix I | Authorised Release Certificate for an item within the stated scope. Check eligibility for the intended installation separately. |
| EASA Form 52 · Appendix VIII | Aircraft Statement of Conformity. The individual CoA remains a separate record. |
| EASA Form 25 · Appendix VI | Certificate of Airworthiness for an individual aircraft. |

### Selected references by activity

| Stages | Examples and role |
| --- | --- |
| LC-A to LC-C | ISO/IEC/IEEE 15288 for lifecycle processes, SAE ARP4754B for development, SAE ARP4761A for safety assessment and ISO 14040/14044 for lifecycle assessment. For large transport aeroplanes, identify the applicable CS-25 or 14 CFR Part 25 basis. |
| LC-C to LC-G | ISO 10303-242 (STEP AP242) for product definition exchange. Select applicable assurance and qualification methods such as DO-178C/ED-12C for airborne software, DO-254/ED-80 for airborne electronic hardware and DO-160G/ED-14G for environmental testing. |
| LC-E and LC-H to LC-J | AS9100/EN 9100 for quality management, AS9145 for advanced product quality planning, AS9103 for key characteristics, AS9102 for first article inspection and AS9120 for distributors, as adopted. |
| LC-C through service | Determine ICA obligations and delivery timing under the applicable rules, including Part 21 point 21.A.7 for an EU profile. Select publication conventions such as S1000D or ATA iSpec 2200 by agreement. CSDB intake timing is a proposed S-ATLAS control. |
| LC-K to LC-M | Select applicable continuing airworthiness and maintenance rules, for example EU Part-M, Part-CAMO and Part-145 or US 14 CFR Parts 39, 43, 121 and 145. Define configuration procedures using the adopted EIA-649 or ISO 10007 guidance. |
| LC-N | [ISO 16290](https://www.iso.org/standard/56064.html) provides a space systems maturity framework. Document any adaptation to an aircraft study. A programme may set a review threshold without granting production authority. |
| LC-O to LC-Q | Use applicable aircraft preservation instructions, disposal law and custody agreements. Consider AFRA best management practices for disassembly and recycling. [SAE AIR7501](https://saemobilus.sae.org/standards/air7501-aircraft-asset-lifecycle-digital-data-standards-overview) provides background on lifecycle data exchange. |
| All stages | For each record class identify the owner, preservation method, retrieval test, retention trigger and period under the applicable rule or contract. [LOTAR](https://lotar-international.org/why-lotar/legal-business-motivation/) and the EN 9300/NAS 9300 series support long-term digital preservation. |

## 5. Repeatable review cases

| Input | Expected record |
| --- | --- |
| FRR completed, first flight postponed | Keep the readiness decision. Leave the first-flight event unset. |
| Test results delivered with an open compliance finding | Record LC-G receipt. Keep the affected type decision open. |
| Form 52 provided without an individual CoA | Record conformity only. |
| Complete, applicable FAL package | Accept the CSDB intake for editorial review. Preserve the existing publication release until a separate release decision. |
| A source identifies a different aircraft from the FAL package | Hold the affected claim. Preserve the previous issue and the records of aircraft outside scope. |
| Mature technology with no applicable change approval | Record the proposal. Block production cut-in and retrofit. |
| A released change applies to one aircraft, with no installation evidence yet | Preserve its existing installed state and leave every other aircraft unchanged. |
| A retired aircraft yields a serviceable component and scrap | Record separate recovery and disposal histories. Require a receiving installation check before reuse. |

## 6. Lifecycle glossary

The [core glossary](../docs/GLOSSARY.md) defines the common information model. These terms help distinguish evidence, decisions and events in the stage register.

| Term | Full name | Use in this model |
| --- | --- | --- |
| AD | Airworthiness Directive | Determine applicability and record the required actions and compliance status. |
| CAMO | Continuing Airworthiness Management Organisation | Identify the responsible organisation and its approved scope when applicable. |
| CCB | Configuration Control Board | Record the board's decision and the limits of its delegated authority. |
| CDR | Critical Design Review | Assess whether the design can proceed to the specified verification or build activity. |
| CoA | Certificate of Airworthiness | Identify the individual aircraft and the issuing authority. |
| DMU | Digital mock-up | Resolve the model revision and assembly occurrence used for an assessment. |
| DOA / POA | Design Organisation Approval / Production Organisation Approval | Record the separate approval scopes and privileges of the organisations involved. |
| ECR | Engineering change request | Preserve the proposed change and its rationale before disposition. |
| EIS | Entry into service | Record the operational event separately from aircraft delivery. |
| FAI / PCA | First article inspection / Physical configuration audit | Retain separate findings for the inspected article and the audited configuration. |
| FAL | Final assembly line | Reconcile the installed configuration with the approved design and publication evidence. |
| FHA / PSSA / SSA | Functional hazard assessment / Preliminary system safety assessment / System safety assessment | Link hazards, safety objectives and supporting evidence to the applicable configuration. |
| FRR / TRR | Flight readiness review / Test readiness review | Identify the activity, article and readiness decision before execution. |
| ICA | Instructions for continued airworthiness | Trace the applicable instructions to the approved sources and delivery obligations. |
| LOTAR | Long-term archiving and retrieval | Plan preservation and retrieval under the applicable retention rules. |
| MRO | Maintenance, repair and overhaul | Retain evidence of work performed and the resulting configuration. |
| PDR / PRR | Preliminary design review / Production readiness review | Distinguish architecture maturity from industrial readiness. |
| PtF | Permit to fly | Identify the aircraft, permitted purpose, conditions and issuer under the applicable framework. |
| SB | Service Bulletin | Record applicability and the basis for any required action separately. |
| TC / STC | Type certificate / Supplemental type certificate | Identify the relevant approved design and the scope of any approved change. |
| TLAR | Top-level aircraft requirements | Trace the mission assumptions and allocated objectives through verification. |
| TRL | Technology readiness level | Record maturity in the stated environment. Change approval follows its own process. |

