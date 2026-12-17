# S-ATLAS · Lifecycle modules, protocols and APIs

**WD08 design proposal · 17 December 2026 · Open for review**

[Lifecycle architecture](README.md) · [Part 6 · Executable skills](S-ATLAS_WD08_Part_6_Engineering_Intelligence.md) · [WD07 technical specification](../Technical-Specification/S-ATLAS_Technical_Specification_WD07.md)

**Proposed requirement.** Each lifecycle stage shall declare a versioned profile of the reusable information modules it produces and consumes. Each subcycle shall specify the activities, allowed exchanges, prerequisites, completion criteria, return paths and delegated decisions that connect its stages. Each receiving task shall have a versioned exchange contract and a repeatable test. The Lifecycle API shall expose the permitted operations and their evidence without granting authority beyond the applicable delegation.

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

## 2. Suggested subcycles

The proposed allocation groups the **14 existing contracts** by purpose. The identifiers `S-ATLAS AP-01` to `S-ATLAS AP-04` are local labels for these subcycles. They have no standing as ISO 10303 application protocols. Programme milestones remain unchanged. A stage may participate in several subcycles. The closing condition concerns one scoped use.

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
| `resolveTask()` | Receiving role, activity, intended use and configuration | Applicable contract revision, required inputs, policy digest, authorised tools and missing prerequisites |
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
