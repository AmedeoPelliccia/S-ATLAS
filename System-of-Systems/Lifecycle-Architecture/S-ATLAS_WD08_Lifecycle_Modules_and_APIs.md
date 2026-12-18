# S-ATLAS · Lifecycle modules, protocols and APIs

**WD08 design proposal · 18 December 2026 · Open for review**

[Lifecycle architecture](README.md) · [Part 6 · Executable skills](S-ATLAS_WD08_Part_6_Engineering_Intelligence.md) · [WD07 technical specification](../Technical-Specification/S-ATLAS_Technical_Specification_WD07.md)

**Proposed requirement.** Each organisation shall define its own phases and map the outputs of its activities to the applicable lifecycle epochs. Each stage profile shall identify the information modules it produces and consumes. Each subcycle shall specify the activities, allowed exchanges, prerequisites, completion criteria, return paths and delegated decisions that connect its stages. Each receiving task shall have a versioned exchange contract and a repeatable test. The Lifecycle API shall expose the permitted operations and their evidence without granting authority beyond the applicable delegation.

## 1. Two structures to keep separate

The **information model** defines what an observation, criterion, configuration, work instruction or disposition means. Modules can be reused by several protocols. The **activity model** defines who can act next, what inputs must converge and how corrected or deferred work returns. A workflow may branch, repeat or stop. Its execution order does not determine the definitions of its information objects.

In the modular architecture of ISO 10303-1:2024, §§5.2.3.2–5.2.3.3, a modular application protocol uses a set of application modules for a business process, with a top-level AP module, an activity model and conformance classes. S-ATLAS borrows the composition principle. The profiles below are project proposals. They carry no ISO part numbers or claim of STEP conformance.

| Design element | Question it answers | Example |
| --- | --- | --- |
| Reusable information module, inspired by a STEP AM | Which semantics and mappings can different tasks share? | Criterion, observation point, units, scope and evidence class |
| Lifecycle stage profile | Which modules, tools, roles and tests does the stage need for a particular use? | VER consumes predictions and requirements and produces a scoped assessment. |
| Subcycle protocol, inspired by a modular AP | Which activities form an implementable business process and how do they close? | Engineering verification from analysis inputs to a scoped disposition |
| Exchange contract | What must one receiver be able to extract, process and return? | The verification planner needs coverage requirements for a specified population. |
| Lifecycle API | Which operation is available, to whom, with which preconditions and observable effects? | Submit a delivery, inspect a finding or request an authorised disposition. |
| L-BREX and delegations | What checks and authority limits apply? | An accepted prediction cannot close a required physical test. |

A KAM is a governed knowledge asset with identifiable revisions. The module defines reusable information requirements. A CEP is a frozen delivery. Its contract defines the conditions for use. Each TCI binds one CEPC and KAMC pair under its own TCN. A retry of the same delivery has a new event ID and preserves the bindings. An OASIS PLCS DEX is a potential external mapping for an exchange with defined PLCS semantics. An S-ATLAS contract still needs that mapping and its conformance evidence before claiming DEX support.

The twelve three-letter codes identify activities in this study. A stage profile groups requirements for a particular use of those activities. A programme may map one activity to several phases or repeat it in the same phase. Any mapping to local phase identifiers needs its own version and authority.

### 1.1 Four lifecycle epochs

**S-ATLAS defines each epoch by what the organisations are working to produce. Each organisation defines the phases, tools and responsibilities it needs to produce its share of that result.**

An **epoch** identifies the result that a group of activities is intended to produce for a defined subject. A **phase** is how an organisation arranges that work within its own process. An **activity** is the work performed, such as design, verification or publication. A **milestone** records an event or decision for a particular configuration.

#### The four results

| Epoch | What the participants produce | What identifies the result | Evidence the next team can use |
| --- | --- | --- | --- |
| **E1 · Digital aircraft definition** | An integrated Digital Mock-Up (DMU), early maintenance engineering and draft technical publications. | A type, variant or design change at a controlled revision. | Trace requirements, functions, interfaces, analyses and verification plans to the model. Include maintainability findings, task drafts, illustrations and document requirements for first flight and delivery. |
| **E2 · Physical aircraft and demonstration** | The physical aircraft, its test evidence and the documentation for each intended use. | A specific airframe or test article at a given configuration and time. | Document Configuration Zero before first flight. Record the actual flight configuration and test results. Verify the complete, released set for the individual aircraft before each delivery. |
| **E3 · Aircraft in service and its digital twin** | An operating aircraft and a digital counterpart kept aligned through operations, support, maintenance, repairs and new integrations. | An individual aircraft, the items installed at a given time and the applicable software and configuration revisions. | Installation history, operating exposure, observations, estimates, interventions, unresolved discrepancies and the resulting configuration. |
| **E4 · Retirement and material recovery** | An accounted end of use for the aircraft and a traceable outcome for its components, materials and waste. | The retiring aircraft, a serialised item or a material lot with documented origin and custody. | Removal records, life history, destination, evidence of reuse, recovery, recycling or disposal, and quantities that remain unaccounted for. |

The labels E1–E4 are proposed references. They do not prescribe a calendar or replace activity codes, configuration identifiers or the identifiers of knowledge assets and deliveries.

#### How epochs overlap

A programme can start E2 for a released assembly while the wider DMU is still being completed in E1. The receiver needs the exact revision, permitted use, affected interfaces and applicable restrictions. A separate team may still be closing unrelated interfaces. Record readiness for the assembly in question.

In E2, define what “green aircraft” includes for this programme. For this proposal, **Configuration Zero** is the named physical reference baseline for the first aircraft. Identify its article, date, scope and outstanding differences. If the green aircraft and Configuration Zero coincide, record that fact. Record the configuration that actually flies. If it differs, preserve the change record between them. The first flight is a milestone in the demonstration programme. Record any certification decision separately. The same build logic can apply to later production aircraft without repeating the programme’s first-flight milestone.

The first test aircraft can already supply observations to its digital counterpart in E2. E3 makes continued alignment with the aircraft in service an explicit deliverable. A proposed retrofit can give rise to new E1 design work and E2 physical integration or test work while the aircraft continues in service under its existing configuration. The twin changes the installed configuration only when supported by an applicable installation record. Distinguish measured, inferred, stale and unknown state.

In E4, the aircraft may retire while some components remain useful. Follow the component identity into its next use. If a batch is divided or mixed, preserve its input and output quantities, units and provenance. Record unresolved balances explicitly and avoid counting the same material twice.

#### How organisations choose phases

One organisation may divide E1 into interface definition, preliminary layout and detailed design. A supplier may organise the same work around model deliveries and joint reviews. Either may outsource the analysis. Their shared contract specifies the expected output, applicable revision, receiving task and evidence of acceptance. Neither party needs to adopt the other party’s internal calendar.

Keep a versioned mapping from each local phase to the activities and results it supports. A phase may contribute to more than one epoch. The same activity may recur in several epochs. The existing WD08 subcycles group exchanges by business purpose. There is no one-to-one mapping between the four subcycles and the four epochs.

For a new exchange, identify the result sought, the subject and configuration, the producing and receiving organisations, the intended use and the evidence required. A transfer can cross epochs. Record the source and receiving context separately. Keep the existing KAM, CEP and TCI identifiers and link to their controlled revisions. A phase name alone cannot authorise an action.

#### Maintenance engineering and technical publications

In E1 the maintenance engineer shall assess task feasibility against the DMU and the author shall prepare the draft instructions and illustrations from the same controlled sources. Resolve access and tooling findings with design. Plan any physical validation that must wait for an article. Prepare separate, controlled requirement lists for the [two documentation checks](Documentation_Readiness.md).

**Before first flight**, the programme shall document Configuration Zero, account for differences on the aircraft prepared for flight and verify the instructions for that test configuration. **Before each delivery**, it shall verify the complete, released documentation against the individual as-delivered aircraft and confirm recipient access. Record each result against its own event and scope. Repeat the affected check after a relevant change. The WD07 publication intake receipt alone satisfies neither check.

An installation instruction may support a build in E2, a replacement task may support maintenance in E3 and a removal instruction may support recovery in E4. Classify the intended use of each exchange even when several exchanges share the same source information.

#### A repeatable test with the 21-50 pack support

The following example is illustrative. It does not assert that a study model was manufactured or flown.

| Condition | Expected behaviour |
| --- | --- |
| The support definition is available for a stated build scope. Other areas of the DMU remain open. | E1 and E2 can overlap. Check the support revision, build authority and affected interfaces before starting that work. |
| A tool cannot reach the support fastener on the DMU. | Refer the finding to design, then revisit the installation and the draft instruction together. |
| A test instrument is added after Configuration Zero. | Hold the first-flight documentation check until its effect on access, limitations and instructions is resolved. Bind subsequent test evidence to the configuration actually flown. |
| A delivered support differs from the one fitted on the previous serial number. | Reconcile the current installation, parts information, task and illustration. A previous aircraft's complete set cannot close this delivery check. |
| A new support revision is approved while an earlier one remains installed. | Retain the actual installation in the E3 twin. Track the proposed replacement separately. |
| A support is recovered from a retiring aircraft for possible installation on a second aircraft. | Record E4 removal on the donor. Missing life history holds the reuse decision. Even a favourable eligibility decision leaves the recipient's E3 installation unchanged until installation is evidenced. |
| The supplier changes its internal phase names or moves the analysis to a subcontractor. | Recheck any changed delegation, access or evidence requirements. A name change alone leaves the epoch, product identities and previous decisions intact. |

**Scope.** The current WD07 routes reach final assembly and publication intake. This proposal extends the lifecycle model to operations and end of life. The E3 and E4 cases above are acceptance scenarios for future contracts. No operational twin, recycling outcome or certification result is claimed.

## 2. Suggested subcycles

The proposed allocation groups the **14 existing contracts** by purpose. Use the subcycle names in external exchanges. The identifiers `S-ATLAS AP-01` to `S-ATLAS AP-04` are retained as local aliases for existing examples. They have no standing as ISO 10303 application protocols. Programme milestones remain unchanged. A stage may participate in several subcycles. The closing condition concerns one scoped use.

| Process | Contract routes | Completion evidence |
| --- | --- | --- |
| **S-ATLAS AP-01** · Product definition | CPT → REQ, REQ → ARC, ARC → DES | Design inputs, traced interfaces and open assumptions are available for the named design task. |
| **S-ATLAS AP-02** · Analysis, verification and disposition | DES → ANA 01, DES → ANA 02, ANA → VER, REQ → VER, VER → CMP, CMP → REL | Predictions and required coverage are reconciled. The competent role records a bounded decision or deferral. |
| **S-ATLAS AP-03** · Industrialisation and assembly | REL → MFG, MFG → PRD, MFG → FAL, PRD → FAL | The station reconciles planning and production evidence within the permitted scope and records any outstanding checks. |
| **S-ATLAS AP-04** · Publication intake boundary | FAL → PUB | The CSDB records the source request and its restrictions. Publication release remains separate. |

The diagram shows the verification subcycle. The dashed return illustrates a proposed correction path. It would require its own contract before use.

```mermaid
flowchart TD
    DES["DES · Design"] -->|"01 · Geometry and interfaces"| ANA["ANA · Analysis"]
    DES -->|"02 · Materials and loads"| ANA
    ANA -->|"Predictions"| VER["VER · Verification"]
    REQ["REQ · Requirements"] -->|"Criteria and coverage"| VER
    VER -->|"Assessed evidence"| CMP["CMP · Compliance review"]
    CMP --> REL["REL · Decision"]
    VER -.->|"Resolve model discrepancy"| ANA
```

**When to split a protocol.** A new business purpose, materially different decision authority or independent conformance obligation can justify a distinct protocol. A new stage label or software tool alone rarely justifies one. A supplier and an integrator can implement different roles under a shared protocol.

## 3. Lifecycle API behaviour

These proposed operation names describe observable behaviour. No service endpoint or transport binding is implemented here. A programme can bind them to service calls, messages or controlled offline packages. The exchange contract declares the binding and its revision.

| Operation | Required inputs | Observable result and limit |
| --- | --- | --- |
| `resolveTask()` | Receiving role, activity, intended output, epoch, subject, configuration and use | Applicable contract revision, required inputs, policy digest, authorised tools and missing prerequisites |
| `submitCEP()` | Event ID, CEPC, manifest, TCNs and evidence references | Record of the attempt. Duplicate submission of the same event has no second business effect. |
| `evaluateInputs()` | Verified source records, authoritative references, selected rules and any prerequisite receipts | Per-input findings and checks across incoming contracts. A failed comparison identifies the affected task. |
| `recordReceipt()` | Receiver identity, exact package, checks and permitted use | Receipt for that delivery. An independent hold on the combined task does not rewrite it. |
| `recordWorkResult()` | Authorised task, inputs, execution evidence and result | Controlled KAM revision in the receiving SSOT when the task creates new knowledge. CLDB retains provenance. |
| `requestDisposition()` | Evidence, open findings, applicable scope and requested decision | Review request. A separate authorised action records the actual decision. |

Per-delivery checks precede an individual receipt. A task may also need to reconcile several accepted deliveries. The orchestrator enforces the declared dependencies. The appropriate SSOT owns each authoritative change. An agent may suggest a mapping or explain a discrepancy. It cannot change a frozen criterion, suppress a required input or grant release.

## 4. Check a shared criterion

A verification task can depend on two individually accepted deliveries. The analysis team states which criterion it used. Requirements engineering supplies the coverage basis. Before combining them, check the intended use and compare the source identifier, revision, file digest and applicability. Preserve both receipts when the task needs clarification. An identical criterion alone cannot establish coverage or conformity.

Test a matching pair first. Then omit one input, switch the contracts, change one revision, remove the criterion and change the scope in separate trials. Each discrepancy should hold the combined task while preserving the original receipts. See the [checker proposal](S-ATLAS_WD08_Lifecycle_Checker_Proposal.md) for how to retain findings independently of the final result.

## References

- [ISO 10303-1:2024, §§5.2.3.2–5.2.3.3, published preview](https://standards.iteh.ai/catalog/standards/iso/8d0f2c73-2f0d-42ea-86ce-9b9e5a69953b/iso-10303-1-2024) · Application modules and modular application protocols.
- [OASIS PLCSlib 1.0 CS01, Dictionary of Terms](https://docs.oasis-open.org/plcs/plcslib/v1.0/cs01/sys/plcslib_terms_content.html) · AM, AP and DEX terminology.
- [ISO 10303-239:2024](https://www.iso.org/standard/78832.html) · The product life cycle support application protocol illustrates a scope spanning multiple engineering activities.
- S-ATLAS WD07 pre-freeze review, §§4.2–4.5, 5.3, 6.5–6.6 and 8.1. The worked example uses synthetic evidence only.
