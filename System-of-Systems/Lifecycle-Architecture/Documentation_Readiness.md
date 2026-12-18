# Aircraft documentation before first flight and each delivery

**WD08 · Proposed lifecycle checks · 18 December 2026**

[Four epochs](S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md#11-four-lifecycle-epochs) · [Aircraft lifecycle model](../Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md) · [Evidence owners](../Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md#two-documentation-checks) · [Executable example](test_documentation.py)

**Maintenance engineering and technical publications begin in E1, alongside the Digital Mock-Up.** Before first flight, the test team needs a documented Configuration Zero and instructions that match the aircraft prepared for flight. Before each delivery, the recipient needs the complete documentation for the aircraft being handed over.

These are proposed S-ATLAS programme requirements. Determine the applicable regulatory and contractual obligations separately and meet any earlier deadlines. Each organisation chooses its own phases and tools.

## 1. E1 · Use the design to prepare and test the instructions

Consider an inspection of a cooling pack support. The maintenance engineer finds that the proposed tool cannot reach a fastener. The technical author can show the obstruction on the same model occurrence. The designer can then change the installation or propose another means of access while the definition is still open.

| Responsible team | E1 output | What the next team can do |
| --- | --- | --- |
| Maintenance engineering | Candidate tasks, access and removal paths, inspection points, isolation, skills, tooling and open assumptions | Review task feasibility on the DMU and identify the checks that need a physical article. |
| Technical publications | Information plan, draft procedures, illustrations, parts references and proposed applicability | Trace each step to its source and identify which tasks a design change affects. |
| Design and verification | Disposition of each finding, revised occurrence and verification evidence | Repeat the affected task review and schedule physical validation on an identified article. |
| Configuration management and document owners | Two versioned lists of required documents with owners, applicability rules, validation needs and release authorities | Resolve a complete list for the planned flight and a separate list for each aircraft delivery. |

For a programme using S1000D, authors can plan Data Modules, illustrations and applicability in E1. The CSDB controls their issues and status. An accepted intake records receipt. The authorised publication decision establishes the permitted use.

## 2. E2 · Check two different events

| Question | Before first flight | Before each delivery |
| --- | --- | --- |
| Which aircraft? | Identify the test article, Configuration Zero and the verified installation prepared for flight. | Identify the manufacturer serial number (MSN), final hardware and software, customer options, embodied modifications and concessions. |
| Which evidence? | Document Configuration Zero. Compare the planned flight configuration with it, including temporary instrumentation and limitations. Record even a finding of no differences. | Resolve the complete required list for the aircraft, recipient and delivery event. Record the basis and responsible decision for exclusions. Reconcile last-minute changes. |
| What must be ready? | The controlled issues authorised for the test, including applicable flight and emergency procedures, limitations, ground servicing, maintenance and inspection instructions. | Every applicable issue released for delivery, including operating manuals and supplements, maintenance and continuing airworthiness information, parts, wiring, repair and supplier data, conformity and individual aircraft records. |
| Who verifies usability? | Flight and ground teams retrieve and review the instructions against the actual installation. | The receiving organisation retrieves the required issues in the agreed formats and languages and verifies that the aircraft effectivity is usable. |
| What remains separate? | Flight readiness review, flight authorisation and the subsequent record of the aircraft actually flown. | Aircraft acceptance, handover receipt and entry into service. A previous aircraft's result cannot cover another delivery. |

**Completeness is measured against the independently controlled list of requirements.** Counting the files received cannot reveal a missing manual. Resolve the expected list from the applicable requirements and final configuration before comparing it with the supplied set. A general fleet manual may serve several aircraft when its issue and effectivity cover each installation.

## 3. Preserve the result and reopen it when necessary

For each event retain the aircraft identifier, configuration revision, intended recipient, required list revision, exact document issues, release references, validation and access evidence, assessment time, reviewer and findings. Keep links to the source records. Preserve the prior assessment when a change requires another check.

- **DOCUMENTED** means the submitted evidence satisfies the documentation check for this scope. The competent roles retain their authority over flight and delivery.
- **HOLD** means the affected check remains open. Identify the missing or inconsistent evidence, refer it to its owner and repeat the check before the event. An unresolved hold prevents the programme from treating that milestone's documentation prerequisite as met.

If the final configuration changes, reassess the affected tasks, illustrations, limitations and document issues. Verify the current set again before the event. Once the aircraft has been delivered, preserve that manifest as the starting point for E3. Subsequent revisions follow the aircraft's in-service configuration history.

## 4. Repeatable example

The [documentation profile](../Lifecycle-Business-Rules/documentation_rules.json) implements the two gates using L-BREX 0.7 in replay mode. See the [rule catalogue](../Lifecycle-Business-Rules/Guidance.md#documentation-completeness-for-a-specific-use) and [adapter](../Lifecycle-Business-Rules/documentation_gate.py). Run `python -B -m unittest discover -s System-of-Systems/Lifecycle-Business-Rules` from the repository root to test the interpreter and policy. The smaller example below checks the original timing and list semantics independently.

Run the following command from the repository root with Python 3.10 or later.

```sh
python -B System-of-Systems/Lifecycle-Architecture/test_documentation.py -v
```

The example uses a small artificial list and integer clock ticks. The host supplies the current approved plan independently of the records under review. Each observation must fall within the plan's effective period and be available by the check time. The check must precede the event.

| Test condition | Expected result |
| --- | --- |
| The documented baseline and planned configuration match, with an explicit comparison. | DOCUMENTED when the required controlled issues are available. |
| The installation changed but the comparison still points to an earlier build, or the ground maintenance task is a draft. | HOLD before first flight. |
| One issue is missing, duplicated, obsolete, inaccessible, or bound to another recipient. | HOLD for the affected delivery. |
| The check occurs at or after the event. | HOLD. A retrospective record cannot establish a timely check. |
| A late change requires revised maintenance data. | HOLD until the revised issues are checked. The unaffected aircraft keeps its own result. |

The example assumes authenticated inputs, correct upstream applicability decisions and an independently defined list. It checks consistency and timing. It cannot establish the adequacy of the actual manuals, authenticate a release or authorise an aircraft operation.
