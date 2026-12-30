# System of Systems · S-ATLAS

**Sustainable Aviation Top-Level Architecture Schema**

S-ATLAS is a proposed, programme-agnostic reference architecture for the aircraft lifecycle. Its goal is to preserve engineering meaning as information moves between teams and tools. An engineer should be able to trace a design change forward to every affected deliverable. A technical author should be able to trace a published claim back to the configuration, decision and evidence that support it.

[Technical specification · WD05](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md) · [Browse the technical graph](navigation/README.md) · [Interface contract](navigation/CONTRACT.md) · [Reference architecture](docs/ARCHITECTURE.md) · [Full glossary](docs/GLOSSARY.md)

## Glossary

| Term | Meaning |
| --- | --- |
| **Digital thread** | Versioned links between requirements, designs, analyses, decisions and publications. |
| **KAM** | Knowledge Asset Module. The domain owner controls the asset and its revisions under a stable KAMC. |
| **CEP** | Contract Exchange Package. The CEPC identifies a frozen delivery for a specific use. |
| **TCI** | Transference Configuration Item. Its TCN identifies the binding between a KAMC and a CEPC, including the selected revision and scope. |
| **SSOT** | Single Source of Truth. The source authorised to define a specific fact at a given revision. |
| **AGES** | Artificial General Evolutive System. A proposed framework for preserving system identity and reconsidering earlier decisions as conditions change. |
| **CLDB** | Common Latent Database. A rebuildable index of alternatives, prior assessments and supporting evidence. |
| **CSDB** | Common Source Data Base. The controlled repository for S1000D publication objects, revisions and applicability. |

## Working draft 05

Start with the [repository roles](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#21-common-databases-and-authority) and the [code structure](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#46-code-structure). Follow the [journals](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#71-verifiable-journals-and-payloads) to check which bytes were delivered. The [signature rules](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#72-signed-receipts-and-dispositions) explain how to distinguish the receiving role from the person authorised to change a configuration.

The [programme decision template](Lifecycle-Data-Base-List/CLDB/BREX-SATLAS-TPL-A-00.csv) carries the 19 questions in [Section 6](Technical-Specification/S-ATLAS_Technical_Specification_WD05.md#6-business-rule-decision-points). Each adopting programme records its own decisions and evidence. Keep these questions separate from the [S1000D publication template](Lifecycle-Data-Base-List/CSDB/BREX-S1000D-TPL-A-00.csv).

## Founding principles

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

Engineering teams own requirements, models and verification evidence. Configuration authorities govern approved changes. Publication teams control technical content and release. A CLDB can help reviewers find earlier alternatives. Automated checks and AI-assisted tools can flag conflicts or propose a review. Acceptance and release remain with the designated authorities.

## Why this matters for sustainable aviation

A decision about a lighter component can affect installation mass, production waste, maintenance effort and mission energy. S-ATLAS calls for a traceable comparison of the alternatives under equivalent service requirements. Record the system boundary, assumptions and uncertainty, then connect the decision to measured or validated outcomes. Report environmental effects and costs separately.

## Follow a lifecycle decision

1. Use the [Aircraft Products Lifecycle Model (APLM)](Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md) to identify the stage, the decision and the evidence needed to proceed.
2. Use the [Lifecycle Database List (LDBL)](Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md) to locate the source owner and check what the recipient may do with that evidence.

For example, at final assembly (LC-J), compare the installed configuration with the proposed publication scope. If the serial numbers disagree, hold the affected claim for review. Keep the receipt and reason for later reassessment. Publication release remains a separate decision.

## Contribute an exchange

Choose a handoff from your own programme. Share the contract, a reproducible test and the evidence needed to evaluate it. Identify which rules are specific to your programme and which another team could reuse. Use only material you are authorised to share.

---

**Concept and founding proposal** · Amedeo Pelliccia
