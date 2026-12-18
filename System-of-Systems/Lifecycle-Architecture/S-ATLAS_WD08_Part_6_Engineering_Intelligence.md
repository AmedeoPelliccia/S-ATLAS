# Part 6 — Engineering Intelligence and Executable Skills

**S-ATLAS · Proposed text for WD08 · 17 December 2026 · Open for review**

[Lifecycle architecture](README.md) · [Modules and APIs](S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md) · [Checker](S-ATLAS_WD08_Lifecycle_Checker_Proposal.md) · [Preview profile schema](preview-skill-0.2.schema.json) · [WD07 decision register](../Lifecycle-Business-Rules/S-ATLAS_Lifecycle_Decision_Points_WD07.csv)

An engineer selects one of two identical features. A design assistant changes the other. The volume change, outside dimensions and hole pattern all agree with the request. **Which check establishes that the assistant acted on the selected feature?** The host has to preserve the engineer's selection, and a validator has to measure the result at that location.

Part 6 extends the lifecycle business rules in WD07 Part 5 to tools that help people **produce engineering work**. A programme can start with one operation in one working environment. The requirements below are proposed for adoption. WD07 and its 34 open decisions remain unchanged.

**Safety First · proposed for review.** Safety takes priority over speed, cost, resource savings and model performance. Where a task depends on an unresolved safety claim, the host shall withhold that use, preserve the evidence and refer the question to the accountable authority. Explicitly prohibited operations remain blocked. An isolated preview can inform that review only within its permitted scope. Its success cannot establish safety or authorise release.

## 1. What a programme specifies

An **executable skill** is a versioned operation for a named task. Its contract defines the permitted inputs, the effect on a work product, the evidence to return and when to stop. A **specialist agent** can help the user interpret a request, ask a clarifying question, choose a skill and explain its result. A skill can also be called directly by an engineer.

The programme shall identify the person responsible for the task, the source of each controlled fact, the authorised tool and the limits of the permitted effect. A model's competence at a task grants no additional permissions.

| Component | What the programme configures | Evidence available to the next user |
| --- | --- | --- |
| Host application | User, role, working context, selected object and applicable revision | Selection record, reference frame and revision captured before the proposal |
| Orchestrator | Stage profile, intended use, tool permissions, applicable checks and stop conditions | Task identity, permitted operations, policy revision and every attempted action |
| Memory | Authoritative source references, permitted historical examples and applicable guidance | Retrieved revisions and provenance, with prior alternatives distinguished from current requirements |
| Specialist agent | Base model, optional task adapter, instruction set and typed tool vocabulary | Exact proposal, unresolved questions and cited evidence |
| Tool adapter | Mapping from the proposed operation to the versioned engineering API | Actual arguments, tool version, changed objects and execution outcome |
| Validator | Independent observations, units, tolerances, protected properties and failure actions | Results for the target, protected objects and control cases |
| Accountable role | Delegated scope for accepting work, approving changes or requesting further evidence | Separate, attributable decision with scope and remaining obligations |

A **model adapter** changes learned behaviour. A **tool adapter** translates a permitted call into an engineering operation. They have separate identities, tests and rollback procedures. An application can replace either one while preserving the skill contract if its regression tests still pass.

## 2. Bound the skill to the task

### 2.1 Proposed requirements

| ID | Requirement | Acceptance evidence |
| --- | --- | --- |
| ES-01 | The host shall bind the task, authorised use, source revision and intended target independently of model output. | Supply a plausible proposal for the wrong occurrence. The host withholds execution. |
| ES-02 | The orchestrator shall expose only named operations with typed arguments. It shall reject unknown fields, ambiguous encodings and attempts to widen permissions. | Try a second target, a path, an unsupported unit, a duplicate field and a release request. |
| ES-03 | Before execution the adapter shall recheck the selected source and prerequisites. A preview shall preserve the source on success, cancellation and failure. | Change the source between selection and execution. Compare the original digest before and after each trial. |
| ES-04 | The validator shall check the requested effect and protected properties in the resulting representation. | Substitute an output with the correct aggregate value and a different local change. Detect the substitution. |
| ES-05 | The assistant shall distinguish observations, calculated results, assumptions and unresolved engineering checks. | Remove an input needed to derive a quantity. The assistant identifies what is missing and withholds the unsupported claim. |
| ES-06 | The orchestrator shall retain an attributable attempt and keep preview, controlled work result, exchange, receipt and disposition distinct. | Retry a preview, withhold a result and request release. No trial creates a delivery or changes a baseline automatically. |
| ES-07 | The programme shall authorise use of records for training separately and evaluate a changed model or adapter before enabling it. | Exclude an ineligible episode, reproduce the evaluation split and demonstrate rollback against prior tasks. |

A test of one row supports that row only within the tested conditions. An evaluator shall record unsupported cases explicitly. A locally scripted example cannot establish model competence, user authentication or organisational authority.

For ES-04, a parametric edit shall preserve the source identity and distinguish each output by its digest and target. Record the allowed parameter changes and any tool-specific serialisation changes. Reopen the result and check the protected properties. If a viewer presents the result, check the displayed representation against the measured geometry. A file name cannot establish which occurrence changed.

### 2.2 Preview profile

The [JSON Schema](preview-skill-0.2.schema.json) describes the restricted **preview** subset of this proposal. Its closed fields bind one operation to an activity, caller role, tool version, source, tool definition, implementation and tests. The profile includes the allowed target vocabulary. A trusted host supplies the selection for each attempt. A list of valid targets cannot establish which one the user selected.

Version 0.2 covers the `DES` activity and the `DESIGN_ENGINEER` role only. Further role and activity pairs require explicit review. Pin the dispatcher, tool adapter, validator and observation projection separately. Record the runtime shared by those components so reviewers can assess common failure modes. Check the dependency set before using a new component or restoring a previous one.

Keep raw tool observations available for replay. A versioned projection shall express quantitative evidence as decimal strings with an explicit unit and shall document its precision. Only quantities accepted by the receiving profile may enter its rules. A unit outside that vocabulary requires a separate check or a reviewed extension. A syntactically valid message alone gives no authority to use its contents.

The profile distinguishes a scripted demonstration from a model-backed proposal. A model-backed profile identifies its frozen base, instruction set and any learned adapter. A profile cannot authorise writes to a source, release, transfer or training. Its schema checks structure. An implementation still has to verify the referenced bytes, establish trust independently and check the actual work.

The **tool definition** is the smaller interface exposed to the model. The host retains the profile, digest pins, user identity, destination and permissions. The model shall have no unrestricted command or script execution in this profile. A generated function call remains a proposal until the host checks it.

## 3. Interaction and execution

```mermaid
flowchart TD
    T["Resolve role, source and use"] --> P["Propose an operation"]
    P --> S{"Target and arguments resolved?"}
    S -->|Ambiguous| Q["Ask the engineer"]
    Q --> T
    S -->|Prohibited| B["Block the requested use"]
    S -->|Yes| C["Recheck source and run in a copy"]
    C --> V{"Observed effect matches?"}
    V -->|No or unknown| H["Hold and retain findings"]
    V -->|Yes| R["Return preview and open checks"]
    R --> D{"Engineer requests controlled work?"}
    D -->|No| X["Discard preview"]
    D -->|Yes| W["Start a separately governed action"]
```

An answer to a clarification changes the proposed input. The host shall reacquire the target and current revision. On a stale reference, failed recomputation, failed export, failed check or unresolved discrepancy, the operator shall receive a reason and the action shall stop at the corresponding boundary. Discarding a temporary artefact follows the retention policy for the attempt record.

| Lifecycle operation | What the specialist can contribute | What must remain separate |
| --- | --- | --- |
| `resolveTask()` | Identify missing context or a suitable skill. | The host resolves the authorised role, selection, dependencies and applicable rules. |
| `evaluateInputs()` | Propose a typed operation and explain discrepancies. | The validator checks actual sources and evidence. A valid input does not establish a valid result. |
| Local preview | Produce an isolated candidate and a measured difference. | A preview is local work within the task. It creates no configuration authority or new lifecycle endpoint. |
| `recordWorkResult()` | Provide the proposed result, provenance and open findings. | A separate authorised action in the receiving SSOT controls any new KAM revision. |
| `submitCEP()` and `recordReceipt()` | Prepare candidate delivery contents for a named use. | The exchange contract governs the frozen CEP, its TCI bindings and receipt. Each KAMC–CEPC binding keeps its own TCN. |
| `requestDisposition()` | Assemble a review request with the tested scope. | Only a competent authority may dispose of the request. |

For a design-to-analysis handoff, the receiving analyst still needs the applicable material, loads, boundaries and model assumptions. A geometry preview cannot carry a previous structural verdict into the candidate. A design change can trigger review of connected tasks without changing their historical receipts.

## 4. Specialisation across the lifecycle

The [checker proposal](S-ATLAS_WD08_Lifecycle_Checker_Proposal.md#2-configure-the-receiving-task) identifies evidence checks by activity. The following examples show what specialists could help produce. The adopting programme selects the tools, skill boundaries and review criteria.

| Activity | User and proposed production skill | What the next person can extract and process | Independent test |
| --- | --- | --- | --- |
| REQ | Requirements engineer drafts a measurable criterion. | Architect extracts target, units, condition and verification method. | Reject a changed unit or a limit without source authority. |
| DES | Designer previews a parameter change on a selected occurrence. | Analyst compares geometry and datums and identifies which assumptions need review. | Check local geometry, protected interfaces and exported representation. |
| ANA | Analyst prepares a solver input deck. | Verifier extracts load cases, model revision, boundary conditions and uncertainty. | Detect a restraint assigned to the wrong interface. |
| VER | Verification engineer drafts a coverage matrix. | Compliance specialist locates unmet obligations and supporting evidence. | A prediction cannot close a required physical test. |
| MFG / PRD / FAL | Planner prepares a work instruction. Technician reconciles the recorded installation. | Quality engineer extracts serial, lot, plan revision and measurements. | A matching serial cannot replace an absent measurement. |
| PUB | Technical author prepares an applicability-scoped draft. | Reviewer traces each claim to the source occurrence and disposition. | Check the load receiver independently of assembly membership. |

If several agents participate, the orchestrator shall pass their claims, source references and limits separately. Conflicting claims remain visible. Agents cannot pool their permissions or turn agreement into approval.

## 5. Engineering experience and learning

### 5.1 What AGES can retain

For each retained attempt, associate the task and selected revision with the request, clarification, proposed call, actual execution, independently measured result, findings and any later disposition. Preserve the difference between **what the agent proposed**, **what the tool did** and **what the engineer accepted**. Record any suppression or redaction required by the applicable handling policy.

The SSOT retains the controlled source. The CLDB may index eligible experience and reasons for rejection under the original context. The CSDB governs publication objects. [AGES](../AGES-OWL/README.md) may propose reassessment when a requirement, tool, skill or operating condition changes. Reassessment does not ratify a configuration or change an active model.

| Record | Potential learning use | Exclusion rule |
| --- | --- | --- |
| Reviewed request and clarification | Learn when to ask and which missing input matters. | Exclude personal or restricted material without permission. |
| Proposed action and observed result | Learn the appropriate operation and arguments. | Exclude unverified successes from positive examples. |
| Rejected or corrected attempt | Teach abstention, correction and limits. | A rejected tool action shall not become the desired response by default. |
| Disposition and allowed scope | Teach accurate reporting of a decision. | Authority remains with the responsible function. A label conveys no delegation. |

### 5.2 How to compare models

**Supervised fine-tuning (SFT)** uses curated target examples. **Low-rank adaptation (LoRA)** trains low-rank adapter matrices while keeping the base weights fixed. **QLoRA** trains adapters over a frozen quantised base. A programme may combine SFT with either technique. It can also use the operation directly without deploying a language model.

1. Establish a direct tool baseline and a shared model with the same authorised tools and retrieval. Compare a specialised adapter under the same test conditions. Include a matching quantised baseline when evaluating QLoRA.
2. Keep part families, revisions, near duplicates, corrections and retries together when assigning datasets. Reserve independent families and subsequent changes for evaluation.
3. Before testing, specify failure limits and the measures for each task. Report incorrect proposals before the gate, incorrect effects after the gate, unnecessary holds, appropriate clarification, successful downstream work, review time, memory and resource use. State denominators and unresolved cases.
4. Preserve evaluation inputs, exact model output, selected context, tool versions and findings. Replaying a captured action tests the engineering path. A fresh inference is a separate attempt.
5. Review regressions and roll back incompatible changes. Version the data selection, model, adapter, prompt, tool contract and checker independently. Keep the approved combination fixed during each task.

A small model earns its place when it improves the user's task under the declared constraints. Candidate data volume, model size and the value of fine-tuning remain empirical questions.

## 6. Adoption and references

Review [WD07 §§6.2–6.12](../Technical-Specification/S-ATLAS_Technical_Specification_WD07.md#62-additional-programme-choices), particularly SAT-DP-022, 024–026, 028 and 031–034. Define the allowed task, expected effects, isolation, designated reviewers and withheld uses before declaring support. No programme decision is closed by this proposal.

- [Lifecycle modules and APIs](S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md#3-lifecycle-api-behaviour) describes the proposed operations and scope of each handoff.
- [SFT tool calls](https://huggingface.co/docs/trl/sft_trainer) and [quantised adapter training](https://huggingface.co/docs/transformers/en/quantization/finetune) illustrate implementation choices. No library or model family is prescribed.
