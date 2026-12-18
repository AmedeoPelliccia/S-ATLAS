# AGES · An ontology of engineering evolution

**Artificial General Evolutive System · S-ATLAS working proposal 0.1.0 · 17 December 2026**

An engineered system can keep its identity while successive definitions change. The engineering team can also learn from alternatives it never installed. AGES records those two histories separately and links them through proposals and accountable decisions.

“General” refers to applicability across lifecycle activities. The ontology defines how to describe engineering evidence, proposals and authorised transitions. It grants no decision rights.

Version 0.1.0 identifies the S-ATLAS ontology. AGES preserves the history of the same subject across governed configurations. A change of epoch or local phase does not ratify a configuration. A candidate for reuse remains a proposal until a decision records the relevant scope, authority and evidence.

[System of Systems](../readme.md) · [Lifecycle checker proposal](../Lifecycle-Architecture/S-ATLAS_WD08_Lifecycle_Checker_Proposal.md) · [Independent checks](#run-the-independent-checks)

## Read the vocabulary

| Question | Where to start |
| --- | --- |
| What can a tool infer from linked assessments? | [ages.owl](ages.owl) in RDF/XML or the same graph in [Turtle](ages.ttl) |
| What evidence must a supplied record contain? | [Core SHACL shapes](ages.shacl.ttl) and the [partial exchange profile](tests/exchange.ttl) |
| What constitutes a configuration change? | [Transition fixture](tests/transition-fixture.ttl) and [history query](queries/05-configuration-history.rq) |
| Which external modelling patterns might apply? | [PLCS notes](plcs/README.md), [template register](plcs/template-map.csv) and [candidate mapping query](queries/07-plcs-review.rq) |

The core has 573 triples, no example individuals and no imports. The reserved namespace `https://s-atlas.example/ages#` is provisional. The optional [PLCS module](plcs/ages-plcs.owl) declares imports separately. Nine of the 83 reviewed template entries have candidate mappings. The other 74 remain pending. The tests read the local annotations without resolving the external reference data library. No PLCS exchange conformance is claimed.

## Two histories and a decision boundary

```mermaid
flowchart TD
    C["Candidate"] --> A["Earlier assessment"]
    C --> B["Reassessment"]
    E["Change in context"] --> B
    A --> B
    B --> P["Review proposal"]
    P --> D{"Delegated decision"}
    D -->|Defer or reject| H["Retained evidence"]
    D -->|Ratify within scope| T["Authorised transition"]
    R["Prior configuration"] --> T
    T --> S["Successor configuration"]
```

The diagram describes a potential workflow. A graph inference cannot sign or execute its steps. A configuration transition is a separate record with source evidence, distinct endpoints for one system, scope, effective date and a ratification referring to a proposal. Branches may coexist. No single global “current configuration” is asserted.

A candidate's outcome belongs to its assessment. OWL can infer that a candidate was assessed in two contexts, was reconsidered and is the subject of a proposal. The proposal always requests review and has `writeBack false`. An accepted receipt, favourable comparison or simulation disposition supplies no authority to alter a ratified definition.

## Run the independent checks

Use a separate Python 3.11+ environment. From the repository root, install the [dependencies](requirements.txt) and run the [validator](verify.py). Once the packages are installed, the checks run offline.

```sh
python -m pip install -r System-of-Systems/AGES-OWL/requirements.txt
python -B System-of-Systems/AGES-OWL/verify.py
```

The [shared validation code](ages_validation.py) checks graph equivalence, local mapping references, SHACL constraints and OWL RL inference. The fictional bench has one transition. Seven deliberate errors test missing authority, evidence or mandate, broader scope, a self-transition, premature effectivity and a different system. Use `--quick` to skip those mutations.

[OWL 2](https://www.w3.org/TR/owl2-primer/) expresses the vocabulary and its implications. [SHACL](https://www.w3.org/TR/shacl/) checks the supplied graph against a local profile. A missing assertion alone cannot establish that an event never occurred. Exact scope matching is specific to this profile. Access control, legal authority, release and real-world configuration changes require separate governed systems.
