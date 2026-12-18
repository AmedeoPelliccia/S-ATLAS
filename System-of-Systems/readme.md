# System of Systems · S-ATLAS

**Sustainable Aviation Top-Level Architecture Schema**

S-ATLAS is a proposed, programme-agnostic reference architecture for the aircraft lifecycle. Its goal is to preserve engineering meaning as information moves between teams and tools. An engineer should be able to trace a design change forward to every affected deliverable. A technical author should be able to trace a published claim back to the configuration, decision and evidence that support it.

[Technical specification · WD07](Technical-Specification/S-ATLAS_Technical_Specification_WD07.md) · [WD08 proposals](Lifecycle-Architecture/README.md) · [Browse the technical graph](navigation/README.md) · [Navigation contract](navigation/CONTRACT.md) · [Reference architecture](docs/ARCHITECTURE.md) · [Full glossary](docs/GLOSSARY.md)

## Glossary

| Term | Meaning |
| --- | --- |
| **Epoch** | Work grouped by the result being produced for a defined subject. |
| **Phase** | A local way of organising activities within an organisation. Its name, boundaries and code belong to that organisation. |
| **Digital thread** | Versioned links between requirements, designs, analyses, decisions and publications. |
| **KAM** | Knowledge Asset Module. The domain owner controls the asset and its revisions under a stable KAMC. |
| **CEP** | Contract Exchange Package. The CEPC identifies a frozen delivery for a specific use. |
| **TCI** | Transference Configuration Item. Its TCN identifies the binding between a KAMC and a CEPC, including the selected revision and scope. |
| **SSOT** | Single Source of Truth. The source authorised to define a specific fact at a given revision. |
| **AGES** | Artificial General Evolutive System. A proposed framework for preserving system identity and reconsidering earlier decisions as conditions change. |
| **CLDB** | Common Latent Database. A rebuildable index of alternatives, prior assessments and supporting evidence. |
| **CSDB** | Common Source Data Base. The controlled repository for S1000D publication objects, revisions and applicability. |

## Working draft 07 · Pre-freeze review

Start with [the recipient's task](Technical-Specification/S-ATLAS_Technical_Specification_WD07.md#53-what-the-recipient-does-next). For each handoff, specify the data an engineer, technician or delegated authority needs, the transformation they may perform and the evidence they must return. Use [the acceptance test](Technical-Specification/S-ATLAS_Technical_Specification_WD07.md#81-demonstrate-the-next-use) to show that the next task can proceed within its scope.

| Programme task | Reference material |
| --- | --- |
| Assign owners and decide the rules | [34 open decisions](Lifecycle-Business-Rules/S-ATLAS_Lifecycle_Decision_Points_WD07.csv) and [19 discipline guides](Lifecycle-Business-Rules/Guidance.md) |
| Define evidence and actions | [Missing and invalid inputs](Technical-Specification/S-ATLAS_Technical_Specification_WD07.md#661-evidence-status-and-action-are-independent), [exact quantities](Technical-Specification/S-ATLAS_Technical_Specification_WD07.md#6102-exact-quantity-representation) and [source selectors](Technical-Specification/S-ATLAS_Technical_Specification_WD07.md#6103-controlled-extraction-under-sat-dp-024) |
| Test an exchange rule | [L-BREX 0.7 schema](Lifecycle-Business-Rules/lbrex-0.7.schema.json), [interpreter](Lifecycle-Business-Rules/engine07.py) and [tests](Lifecycle-Business-Rules/test_engine07.py). Run `python -B -m unittest -q` in `Lifecycle-Business-Rules` with Python 3.11 or later. |

### WD08 proposals

The [four lifecycle epochs](Lifecycle-Architecture/S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md#11-four-lifecycle-epochs) identify what teams produce together. Each organisation chooses the phases, tools and division of work that fit its own processes.

**Maintenance engineering and technical publications start in E1.** Review access and task feasibility in the digital mock-up, draft the instructions and link each task to its design sources. The [documentation checks](Lifecycle-Architecture/Documentation_Readiness.md) require a documented Configuration Zero and reconciliation with the planned aircraft before first flight. Before each delivery, check the complete, released set against that aircraft's actual configuration and confirm that the recipient can use it.

The [architecture notes](Lifecycle-Architecture/README.md) describe how a stage profile selects reusable information modules, how subcycles organise the work and how a Lifecycle API could expose the permitted operations. The checker proposal separates deterministic rule evaluation from specialist assistance and offline learning. [Part 6 · Engineering Intelligence and Executable Skills](Lifecycle-Architecture/S-ATLAS_WD08_Part_6_Engineering_Intelligence.md) specifies how a specialist may propose a bounded change while the host preserves the intended target and checks the actual result. The [preview profile](Lifecycle-Architecture/preview-skill-0.2.schema.json) records the source, skill, tool and tests. All three proposals are open for review. WD07 remains the reference for the L-BREX profile.

### Earlier drafts

[WD06](Technical-Specification/S-ATLAS_Technical_Specification_WD06.md) introduced [discipline guides](Lifecycle-Business-Rules/Guidance_WD06.md), [34 decisions](Lifecycle-Business-Rules/S-ATLAS_Lifecycle_Decision_Points_WD06.csv) and the [L-BREX 0.6 schema](Lifecycle-Business-Rules/lbrex-0.6.schema.json) and [interpreter](Lifecycle-Business-Rules/plcs2.py). The name PLCS² belongs to that draft. WD07 calls this function the lifecycle governance engine.

#### Working draft 05

Start with the [repository roles](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#21-common-databases-and-authority) and the [code structure](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#46-code-structure). Follow the [journals](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#71-verifiable-journals-and-payloads) to check which bytes were delivered. The [signature rules](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#72-signed-receipts-and-dispositions) explain how to distinguish the receiving role from the person authorised to change a configuration.

The [programme decision template](Lifecycle-Data-Base-List/CLDB/BREX-SATLAS-TPL-A-00.csv) carries the 19 questions in [Section 6](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#6-business-rule-decision-points). Each adopting programme records its own decisions and evidence. Keep these questions separate from the [S1000D publication template](Lifecycle-Data-Base-List/CSDB/BREX-S1000D-TPL-A-00.csv).

## Founding principles

> **An aircraft configuration is incomplete until its applicable technical documentation is complete, verified and available for its intended use.**

Apply this principle before first flight and again before **each** delivery. The [documentation rules](Lifecycle-Business-Rules/documentation_rules.json) and [evidence adapter](Lifecycle-Business-Rules/documentation_gate.py) screen one event, aircraft, configuration, intended use and recipient at a time. A hold concerns readiness for that use. Preserve the engineering baseline, the findings and the actual configuration.

Drawing on the neutrality and modularity of [S1000D](https://s1000d.org/), S-ATLAS proposes **an exchange contract and a repeatable test for each information handoff**. Each programme chooses its product structure, applicable standards, tools and decision authorities.

- **Neutrality** — Specify the information that must survive a transfer independently of the vendor or tool.
- **Modularity** — Define small exchanges that teams can test separately and combine across disciplines.
- **Verifiability** — Show how the receiver checks meaning, identity, configuration and provenance.
- **Continuity** — Preserve the evidence behind decisions and the conditions under which they can be revisited.

## How to specify a handoff

The [architecture guide](docs/ARCHITECTURE.md) connects product functions, information objects, standards, working environments, traceability and automation. Start with one decision that depends on information from another system.

| Step | What the teams agree to record |
| --- | --- |
| Define the exchange contract | Name the source owner, receiving system, identifiers, revisions, applicability, units, permissible transformations and acceptance criteria. |
| Design a repeatable test | Provide a valid case, a deliberate error and an unaffected control. Specify the expected decision for each. |
| Check the result | Capture what arrived, the tool and rule versions, any differences and the reason for accepting the data or referring it for review. |
| Preserve the decision | Link the evidence and its limits to the responsible authority, disposition and affected deliverables. |

For instance, a test result can retain its value and unit while losing the operating condition under which it was measured. A receiver must be able to detect that loss before using the result to close a requirement.

## AGES and decision authority

> AGES preserves engineering experience beyond the validity of individual decisions. Every rejected alternative remains a potentially valuable knowledge asset, available for contextual re-evaluation whenever requirements, resources, technologies or operating conditions evolve.

The [AGES evolution ontology](docs/AGES_Evolution_Ontology.md) separates **engineering experience** from **configuration history**. An updated analysis can reopen a decision. A ratified transition records the authorised change, its rationale, the evidence and the products to which it applies.

Explore [AGES 0.1.0](AGES-OWL/README.md) in [OWL](AGES-OWL/ages.owl) or [Turtle](AGES-OWL/ages.ttl). The [SHACL shapes](AGES-OWL/ages.shacl.ttl) check submitted records. The [PLCS mapping register](AGES-OWL/plcs/README.md) identifies candidate correspondences for review. No PLCS exchange conformance is claimed.

Engineering teams own requirements, models and verification evidence. Configuration authorities govern approved changes. Publication teams control technical content and release. A CLDB can help reviewers find earlier alternatives. Automated checks and AI-assisted tools can flag conflicts or propose a review. Acceptance and release remain with the designated authorities.

## Why this matters for sustainable aviation

A decision about a lighter component can affect installation mass, production waste, maintenance effort and mission energy. S-ATLAS calls for a traceable comparison of the alternatives under equivalent service requirements. Record the system boundary, assumptions and uncertainty, then connect the decision to measured or validated outcomes. Report environmental effects and costs separately.

## Follow a lifecycle decision

1. Use the [Aircraft Products Lifecycle Model (APLM)](Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md) to identify the epoch, the decision and the evidence needed to proceed.
2. Use the [Lifecycle Database List (LDBL)](Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md) to locate the source owner and check what the recipient may do with that evidence.

For example, at final assembly, compare the installed configuration with the proposed publication scope. If the serial numbers disagree, hold the affected claim for review. Keep the receipt and reason for later reassessment. Publication release remains a separate decision.

## Contribute an exchange

Choose a handoff from your own programme. Share the contract, a reproducible test and the evidence needed to evaluate it. Identify which rules are specific to your programme and which another team could reuse. Use only material you are authorised to share.

---

**Concept and founding proposal** · Amedeo Pelliccia
