# Aircraft Products Lifecycle Model

[System of Systems](../readme.md) · [Lifecycle Database List](../Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md) · [Glossary](../docs/GLOSSARY.md) · [AGES evolution ontology](../docs/AGES_Evolution_Ontology.md)

**APLM-SATLAS-A-00 · Proposed reference model**

Use this model to identify the result a team is producing, the subject it applies to and the evidence needed by the next team. The [Lifecycle Database List](../Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md) identifies the source and owner of each fact. The current exchange studies reach final assembly and publication intake.

## 1. Lifecycle and decision paths

An epoch groups work by its intended output. Organisations define their own phases, processes, tools and supplier arrangements. One activity can contribute to different epochs. Work can overlap for the same programme, and the same component can connect the histories of different aircraft.

```mermaid
flowchart TD
    E1["E1 · Digital aircraft definition"] -->|Design, maintenance tasks and draft publications| E2["E2 · Physical aircraft and demonstration"]
    E2 -->|Test and task validation findings| E1
    E2 -->|Aircraft and complete delivery documentation| E3["E3 · Aircraft in service and its digital twin"]
    E3 -->|Design change request| E1
    E3 -->|Integration and test request| E2
    E3 -->|Withdrawal and records| E4["E4 · Retirement and material recovery"]
    E4 -->|Item for eligibility review| E3
    E4 -->|Recovery experience| E1
```

An arrow identifies an information dependency. Authority, configuration scope and evidence must be checked for each receiving task. The [WD08 proposal](../Lifecycle-Architecture/S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md) explains how to map activities and subcycles to that task.

## 2. Epoch register

### E1 · Digital aircraft definition

An integrated Digital Mock-Up (DMU) with controlled interfaces, requirements, verification evidence, a maintenance concept and draft technical publications.

**Start maintenance engineering and technical publications in E1.** Maintenance engineers assess access, tooling, isolation, inspection and removal paths. Technical authors use the same equipment occurrences to draft tasks, parts information and illustrations. Record the design revision, assumptions, applicability and physical validation still required. If the task cannot be performed as drawn, return the finding to design and track the affected instructions.

Define separate lists of documents required for first flight and for aircraft delivery. Assign an owner, evidence source and acceptance criterion to each requirement. Revisit both lists when the design changes.

Connect the model to its requirements and verification basis. Retain the applicability and limitations of each released subset. A new review can reopen part of the design without withdrawing unrelated results.

### E2 · Physical aircraft and demonstration

The first green aircraft, documented Configuration Zero, the configuration flown, test and certification evidence and a complete documentation set for each aircraft delivered.

Define the build scope, baseline and configuration actually tested. Record differences, findings and approvals separately. Production work and testing can overlap with further design work.

Apply the [two documentation checks](../Lifecycle-Architecture/Documentation_Readiness.md) to the aircraft and event in question.

- **Before first flight**, document Configuration Zero. Reconcile all differences with the aircraft prepared for flight and verify that the flight and ground teams can retrieve the controlled instructions, limitations and procedures applicable to that installation. Record the configuration actually flown after the event.
- **Before each delivery**, verify that the complete set of applicable documents is released and accessible to the recipient for the specific aircraft as delivered. A late configuration or document change reopens the affected check. A previous delivery supplies no clearance for the next aircraft.

Keep the documentation assessment, flight authorisation, delivery acceptance and entry into service (EIS) as separate records.

### E3 · Aircraft in service and its digital twin

A time-indexed record of each aircraft as operated, maintained and modified, reconciled with its digital twin.

Preserve the aircraft's delivery manifest as the starting point for the in-service publication history. Keep the effective configuration of the individual aircraft distinct from a proposed change. Carry source identity, observation time, confidence and missing evidence with the relevant twin state.

### E4 · Retirement and material recovery

A documented disposition for the airframe, each removed item and the resulting material and waste streams.

Identify each item or lot, its origin, custody, recovery status and destination. Use separate records for reuse eligibility and subsequent installation. Account for residual waste and unreconciled quantities.

## 3. Decision and exchange matrix

The rows describe example exchanges by output. Organisations choose the internal phases and reviews that implement them. Preserve the subject, scope, decision authority, date and evidence of each transfer.

| Intended use | Evidence and receiving decision | Responsible roles |
| --- | --- | --- |
| Concept definition → Preliminary design | Mission concept review (MCR) and system requirements review (SRR) establish the mission, requirements and comparison baseline. | Programme lead and chief engineer |
| Preliminary design → Detailed design and digital mock-up | Review the architecture, interfaces, maintainability criteria, initial maintenance tasks and publication plan at preliminary design review (PDR). | Design, systems, maintenance and publications leads |
| Detailed design and digital mock-up → Virtual and rig verification | Critical design review (CDR) identifies the design to verify. A separate campaign TRR admits the rig test. | Design lead for CDR, test lead for TRR |
| Virtual and rig verification → Prototype and test assembly | Review rig reports, build definition, intended use and open risks before authorising the specified prototype build. | Design, test and manufacturing leads |
| Prototype and test assembly → Ground and flight tests | Accept the article for the named ground campaign. Before first flight, review the documented Configuration Zero, changes and applicable instructions. Keep the flight readiness review (FRR) and flight authorisation separate. | Configuration, publications and flight test leads and competent flight authorisation issuer |
| Ground and flight tests → Type certification | Receive configuration-specific results, deviations and unresolved findings for compliance assessment. | Test team and applicant's compliance lead |
| Type certification → Manufacturing engineering and tooling | Record the type certificate (TC) decision and applicable approved design for the industrial release that requires it. | Type certification authority, then manufacturing engineering for incorporation |
| Manufacturing engineering and tooling → Supply chain and first article | Production readiness review (PRR) checks tooling, process qualification, work instructions and capacity for the proposed activity. | Industrial and quality leads |
| Supply chain and first article → Serial production and delivery | Check applicable production approval or other permitted route, released definition, supplier evidence, FAI and any required PCA. | Responsible production and quality roles |
| Serial production and delivery → Fleet operations and maintenance | Before each delivery, check document coverage, issue, release, applicability and recipient access against the final aircraft configuration. Preserve the manifest. Record delivery and EIS separately. | Configuration, publications and delivery leads and the receiving operator |
| Fleet operations and maintenance → Continuing airworthiness | Assess operational evidence against affected configurations and continuing airworthiness obligations. | Operator and responsible continuing airworthiness organisation |
| Continuing airworthiness → Configuration and change management | Review a change request with affected installations, safety impact and urgency. | Continuing airworthiness and change control leads |
| Configuration and change management → Product evolution | Commission a study with a question, constraints, population and reconsideration trigger. | Change control lead and study owner |
| Product evolution → Configuration and change management | Assess the proposal, evidence, uncertainty and applicability. An accepted study still requires the relevant change process. | Study owner and configuration authority |
| Configuration and change management → Preliminary design | Reopen design work with controlled requirements and a plan to revisit affected approvals. | Configuration authority and design lead |
| Configuration and change management → Serial production and delivery | Verify change approval, released manufacturing instructions and serial effectivity before cut-in. Record installation after execution. | Design approval holder or competent authority within scope, production release and installation teams |
| Configuration and change management → Fleet operations and maintenance | Check applicable approval, retrofit instructions and aircraft eligibility. Record work performed and release to service separately. | Responsible design, maintenance and certifying roles |
| Fleet operations and maintenance → Phase-out and decommissioning | Approve the withdrawal or storage plan and transfer the aircraft records. | Owner, operator and records custodian |
| Phase-out and decommissioning → Component recovery and reuse | Identify items for controlled removal and assessment against their records. | Asset owner and responsible removal organisation |
| Phase-out and decommissioning → Dismantling and recycling | Document residual material, hazardous substances, custody and authorised disposal. | Asset owner and dismantling organisation |
| Component recovery and reuse → Dismantling and recycling | Record the disposition of condemned items and prevent unintended return to service. | Component custodian and disposal organisation |
| Component recovery and reuse → Fleet operations and maintenance | Verify item release, history and installation eligibility against the receiving configuration. Record the installation only after it occurs. | Receiving maintenance organisation and authorised certifying personnel |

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

| Activities | Examples and role |
| --- | --- |
| Concept and design | ISO/IEC/IEEE 15288 for lifecycle processes, SAE ARP4754B for development, SAE ARP4761A for safety assessment and ISO 14040/14044 for lifecycle assessment. For large transport aeroplanes, identify the applicable CS-25 or 14 CFR Part 25 basis. |
| Definition and demonstration | ISO 10303-242 (STEP AP242) for product definition exchange. Select applicable assurance and qualification methods such as DO-178C/ED-12C for airborne software, DO-254/ED-80 for airborne electronic hardware and DO-160G/ED-14G for environmental testing. |
| Prototype and production | AS9100/EN 9100 for quality management, AS9145 for advanced product quality planning, AS9103 for key characteristics, AS9102 for first article inspection and AS9120 for distributors, as adopted. |
| Design through service | Determine ICA obligations and delivery timing under the applicable rules, including Part 21 point 21.A.7 for an EU profile. Select publication conventions such as S1000D or ATA iSpec 2200 by agreement. CSDB intake timing is a proposed S-ATLAS control. |
| In-service support and changes | Select applicable continuing airworthiness and maintenance rules, for example EU Part-M, Part-CAMO and Part-145 or US 14 CFR Parts 39, 43, 121 and 145. Define configuration procedures using the adopted EIA-649 or ISO 10007 guidance. |
| Product evolution | [ISO 16290](https://www.iso.org/standard/56064.html) provides a space systems maturity framework. Document any adaptation to an aircraft study. A programme may set a review threshold without granting production authority. |
| Retirement and recovery | Use applicable aircraft preservation instructions, disposal law and custody agreements. Consider AFRA best management practices for disassembly and recycling. [SAE AIR7501](https://saemobilus.sae.org/standards/air7501-aircraft-asset-lifecycle-digital-data-standards-overview) provides background on lifecycle data exchange. |
| All stages | For each record class identify the owner, preservation method, retrieval test, retention trigger and period under the applicable rule or contract. [LOTAR](https://lotar-international.org/why-lotar/legal-business-motivation/) and the EN 9300/NAS 9300 series support long-term digital preservation. |

## 5. Repeatable review cases

| Input | Expected record |
| --- | --- |
| A tool clashes with the proposed installation during a DMU review | Return the finding to design. Recheck the task and illustration against the revised model. |
| A test instrument is installed after Configuration Zero and the flight instructions still describe the earlier installation | Hold the first-flight documentation check until the change and its effects on the required instructions are resolved. |
| The previous aircraft has a complete set but the next aircraft has an option missing from its manual | Hold the second delivery's documentation check and retain the first aircraft's record. |
| FRR completed, first flight postponed | Keep the readiness decision. Leave the first-flight event unset. |
| Test results delivered with an open compliance finding | Record receipt for compliance review. Keep the affected type decision open. |
| Form 52 provided without an individual CoA | Record conformity only. |
| Complete, applicable FAL package | Accept the CSDB intake for editorial review. Preserve the existing publication release until a separate release decision. |
| A source identifies a different aircraft from the FAL package | Hold the affected claim. Preserve the previous issue and the records of aircraft outside scope. |
| Mature technology with no applicable change approval | Record the proposal. Block production cut-in and retrofit. |
| A released change applies to one aircraft, with no installation evidence yet | Preserve its existing installed state and leave every other aircraft unchanged. |
| A retired aircraft yields a serviceable component and scrap | Record separate recovery and disposal histories. Require a receiving installation check before reuse. |

## 6. Lifecycle glossary

The [core glossary](../docs/GLOSSARY.md) defines the common information model. These terms help distinguish evidence, decisions and events in the lifecycle model.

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
