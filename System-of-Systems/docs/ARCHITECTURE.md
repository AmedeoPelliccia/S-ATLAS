# Reference architecture and decision authority

[S-ATLAS](../readme.md) · [Glossary](GLOSSARY.md) · [Evolution ontology](AGES_Evolution_Ontology.md)

S-ATLAS defines the questions an engineering team needs to answer at an information handoff. A programme profile supplies the product identifiers, tools, applicable standards, decision rules and authorised roles. Teams can test an individual exchange independently.

## Founding principles

Building on the principles of neutrality and modularity embodied in [S1000D](https://s1000d.org/), S-ATLAS aims to publish an **exchange contract** and a **repeatable test** for every information handoff across the aircraft lifecycle.

- **Neutrality** — Define what the exchange must preserve independently of any vendor, tool or implementation.
- **Modularity** — Design information objects and exchange contracts that teams can reuse, combine and test independently.
- **Verifiability** — Require evidence that each exchange preserves meaning, identity, configuration and provenance.
- **Continuity** — Preserve the evidence behind each decision and the conditions under which it can be reconsidered.

## One aircraft, multiple authoritative sources

A programme can use the S1000D Standard Numbering System (SNS) to navigate aircraft functions and map those functions to its own product identifiers. Each programme retains its own product structure, part identities and installation records. One physical component can serve several functions, and one function can depend on several components.

For each fact and revision, the programme designates a single source of truth (SSOT). The digital thread connects those records through explicit, versioned relationships. S-ATLAS studies six dimensions together.

| Dimension | Question for each SNS subsystem |
| --- | --- |
| Product architecture | Which functions, physical occurrences and interfaces are involved? |
| Information architecture | What does each requirement, model, drawing, calculation, source file or result mean? |
| Standards | Which specification, issue, project rule or regulatory provision applies to the exchange? |
| Working environments | Which tool creates the record, which repository controls it and which tool consumes it? |
| Digital thread | Which identities, conditions, units, revisions and dependencies must survive the transfer? |
| Computational architecture | What can software verify, where can AI assist and who has authority to decide? |

A profile might use ReqIF and SysML v2 for requirements and system models, STEP AP242 for product definitions, STEP AP243 for simulation studies, S3000L for support analysis and S1000D for technical publications. For each mapping, record the editions and tool versions tested, the source and destination identifiers, and any change in meaning, scope or units.

## AGES and system identity

**AGES (Artificial General Evolutive System)** describes how an engineered system retains its identity through change. Its proposed [evolution ontology](AGES_Evolution_Ontology.md) distinguishes two histories.

- **Configuration history** tells us which configuration applied to a particular system at a given time. The system’s identity persists through the authorised, evidence-backed transitions that connect its ratified configurations.
- **Engineering experience** tells us which alternatives engineers considered, what they learned and under which conditions their conclusions hold. It includes failed checks, feasible alternatives set aside in a trade-off and decisions later superseded.

> AGES preserves engineering experience beyond the validity of individual decisions. Every rejected alternative remains a potentially valuable knowledge asset, available for contextual re-evaluation whenever requirements, resources, technologies or operating conditions evolve.

A **review proposal** connects the two histories. To reconstruct a ratified transition, a reviewer must be able to identify the predecessor and successor configurations, the change and its rationale, the supporting evidence, the approving authority, the effective date and the affected installations. Applicability distinguishes branches when different aircraft retain different configurations.

A new analysis can change what engineers know while the aircraft configuration stays the same. Demonstrating an improvement requires comparing the alternatives under equivalent conditions against explicit objectives, constraints and uncertainties.

### Common Latent Database

The **Common Latent Database (CLDB)** is a shared index of engineering experience that complements the **Common Source Data Base (CSDB)**. *Latent* means that an alternative set aside today may become useful under different conditions. Rebuilding the CLDB requires the retained evidence, source revisions, policies and change events. AGES and the CLDB are S-ATLAS proposals, separate from the S1000D specification.

| System | Information | Authority |
| --- | --- | --- |
| Engineering and configuration sources | Requirements, models, approved changes, product definitions and installation records | The responsible engineering and configuration authorities |
| CSDB | Publication objects, revisions, applicability and release status | Authorised publication roles |
| CLDB | Links to candidate designs, input revisions, responses, verdicts and reasons for reconsideration | Derived index only. Access to the CLDB grants no right to modify source records. |

```mermaid
flowchart TD
    E["Engineering records"] -->|Versioned evidence| L["CLDB"]
    P["CSDB"] -->|Publication references| L
    L --> A["AGES reassessment"]
    A -->|Recorded findings| H["Analysis archive"]
    H -->|Index new evidence| L
    A -->|Proposal| R{"Authority review"}
    R -->|Defer or reject| H
    R -->|Ratify| T["Configuration transition"]
    T -->|Record applicability| E
    T -->|Assess publication impact| I["Publication review"]
```

In this proposed workflow a reassessment may produce a review proposal. The responsible authority records its disposition and any ratified change. Publication teams assess the impact on data modules, illustrations and training objects. Each programme defines the review sequence and the roles authorised to make these decisions.

## How to test a digital thread

> Where does engineering meaning change or disappear as information moves between systems, and how can we detect that loss before anyone relies on the result?

The **exchange contract** identifies the authoritative source, the receiving system and the information objects involved. It specifies which transformations are permitted, which properties must survive and how the receiver decides whether to accept the result.

The **repeatable test** supplies a valid input, a deliberate error, an unaffected control and the expected outcome for each case. Each run records the tool versions, the data received and the evidence behind the verdict so another team can reproduce the comparison.

A successful file import proves little if the receiving tool silently drops the measurement conditions. A failed transfer may expose a limitation in the standard, a project rule, a tool implementation, the source data or the workflow. Each finding should identify the cause supported by the evidence and record what remains uncertain.

Keep **candidate identity**, **physical context**, **assessment rule** and **comparison population** independently traceable. The exchange must preserve their identifiers, units, source revisions, evidence references and reasons for each verdict.

| Change | Required response | Repeatable check |
| --- | --- | --- |
| Only the acceptance threshold changes | Reuse the applicable physical responses and issue new verdicts | Compare against a fresh calculation and retain both assessments |
| A load, material property or solver revision changes | Recalculate within the authorised scope or hold for review | Reject a stale lookup and retain the original evidence under its old key |
| Only the comparison population changes | Reuse valid responses and recompute dominance | Detect a change of front membership even if the count stays constant |
| An alternative becomes competitive | Submit a proposal with the previous and current evidence | Confirm that no baseline or publication was modified |

### Additional checks for publication wording

Consider an installation description that identifies the parent assembly as the first receiver of a load. The product structure establishes the parent. Structural evidence establishes the receiver. A profile can test the statement by comparing the two records for the same installation, revision and operating condition.

| Change | Required response | Repeatable check |
| --- | --- | --- |
| Receiver changes but product parent stays fixed | Resolve both relations against the same installed occurrence and revision | Verify the new receiver is named and unrelated instructions stay unchanged |
| Evidence on either relation is ambiguous or missing | Suspend the draft request and log the cause | Omit the structural receiver and restore it from an authorised source |

Record the decision for each affected statement, including the source references, applicability and reason for withholding or accepting the wording. A successful schema check establishes structural validity within its scope. The engineering comparison establishes whether the claim is supported.

## Automation and decision authority

For technical publications and training, S-ATLAS proposes the following division of responsibilities.

| Function | Proposed allocation of responsibility |
| --- | --- |
| Authoring | Authors may use a language model to draft content from controlled sources. Technical values retain explicit source references. |
| CSDB management | The CSDB governs publication objects and revisions. AGES can flag dependencies for review using the CLDB. Only authorised roles can update publication records. |
| Publication generation | A deterministic engine resolves applicability and builds page-oriented and interactive publications from a recorded baseline. |
| Exchange | A workflow engine checks manifests, dependencies and authorisation before dispatch or acceptance. |
| Commenting | Automated checks and semantic review produce findings. Authorised reviewers decide their disposition and record the rationale. |

For S1000D publications, Business Rules Exchange (BREX) carries applicable publication rules. Separate controls cover engineering provenance, workflow permissions and release decisions. AI can suggest a relationship or challenge a claim. Only a designated authority can accept the evidence or authorise release.
