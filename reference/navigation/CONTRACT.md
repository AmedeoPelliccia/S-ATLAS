# S-ATLAS navigation contract

**Scope** · Programme-agnostic reference profile · Draft 0.1 · Amedeo Pelliccia

S-ATLAS describes how a fact can be traced to its source, through an exchange and into an engineering or publication decision. The architecture can be used without adopting any particular aircraft, manufacturer, repository or publishing specification.

## Scope and identity

A portable address is the pair `(namespace, local identifier)`. The reference namespace is `core`. An implementation supplies its own namespace. A local identifier may be reused in another namespace across independent builds. Joining on it alone is invalid. The included browser loads the core and at most one optional profile per build. It rejects ambiguous local identifiers within a build.

| Object | Identity | Revision and scope |
| --- | --- | --- |
| Core concept | Stable S-ATLAS concept ID | Contract revision |
| Engineering object | Native source ID with programme namespace | Owner, revision, installation, effective scope and units where relevant |
| Classified function | Scheme plus version and SNS path | Programme mapping to functions and installed items |
| Data Module | DMC under the applicable S1000D project rules | Language, country, issue number and in-work number identify the version in the reader |
| Assessment | Candidate, physical context, rule and eligible population | Input evidence and model revision |
| Proposal | Event and affected subjects | Decision maker, disposition and effective scope where ratified |

The navigator keeps the original DMC with the prefix used by the source XML files. A suffix such as `_000-02_EN-US` selects a particular work version and language. It is separate from the DMC. A current draft can still be unverified. A system number groups related functions. It does not uniquely identify an installation.

Local navigation keys, graph edges and paths are S-ATLAS conventions. They are outside the S1000D specification. The reader neither creates DMCs for other objects nor assigns new information codes.

## Traversal and evidence

Every node has an identifier, a type, a title, an explanation and a path to the governing record or documented study. An edge has a source, a destination and a predicate. Reading a relationship backwards keeps its original meaning. An incoming link to a claim locates an antecedent. It supplies no approval.

The optional S1000D projection resolves links from an XML snapshot, separates historical versions, and consults the supplied applicability index. Programme-specific dispatch, cryptographic trust, validation, authorisation and release remain outside the reader. A serial selection filters the descriptive modules for that installation. Applicability tables, historical material and cross-series reassessment evidence remain separately identified.

## Extension test

Register each authored Markdown file under the reference root as a `doc` node in [core.json](core.json) with a stable local ID, title, source path and summary. Connect it with at least one typed edge. The verifier discovers the sources independently. It skips generated navigation files and checks this contract explicitly. The source path is relative to the reference root.

The offline reader converts simple directed Mermaid flowcharts with quoted node labels into embedded diagrams or relationship tables. Review the rendered result in both readers after adding a diagram.

1. Build the reference graph with no profile. Every reference edge must resolve in that graph.
2. Load an implementation in its own namespace. Supply stable source identifiers, the applicable specification issue, owners, evidence, applicability and reproducible test cases.
3. Confirm that adding the profile leaves every reference node and every reference-to-reference edge unchanged. Reject unresolved links, duplicate identifiers and missing evidence files.
4. Test a valid exchange, a deliberate semantic defect and an unaffected control. Follow at least one decision in both directions.
5. Remove the profile. The reference graph and its sources must still be readable independently.

Source records stay with their owners. A generated graph is a read-only projection of a snapshot. Rebuild after a source revision. A navigation check confirms connectivity only. It cannot prove technical correctness, regulatory compliance or airworthiness.

