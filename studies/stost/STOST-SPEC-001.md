# SToST — Standard of Standard

| Document ID | Version | Date | Status | Language |
|---|---|---|---|---|
| `STOST-SPEC-001` | 0.2.2 | 2026-12-09 | Ratified on 2026-12-09 for the first release (D-S1–D-S8) | English |

## 0. What SToST is

**SToST — Standard of Standard** is a rule for how an engineering record uses external sources: regulations, certification specifications and their means of compliance, industry standards, guidance, roadmaps and research reports. It adds no technical requirement. It standardises the link between a source and a decision, so that a reader can see, for each decision, which edition of which source supports it, how far, with what authority, and what remains to prove.

**Why.** A list of "applicable documents" says neither which decision a document supports nor where it stops. When an edition changes, a court annuls a provision or a draft slips, nobody can tell which decisions to review. For a new technology, a missing standard stays invisible unless it is recorded. SToST makes these visible and traceable:
- a **reference** ties one decision to one source edition, with its coverage, its limit, the evidence expected and the role that owns it;
- a **finding** records what no source covers yet, with a type, a closure test and the search that tried to refute it;
- an **event** records a change of the source and opens a review on every reference that depends on it.

**What a decision is.** A decision is a question asked at a node of a controlled taxonomy, at a stage of a controlled lifecycle: node × stage × question. The same source can serve one decision fully, another in part and a third not at all. TSO-C179b supports the qualification of an installed battery (`024-360` in S-ATLAS), but the authorities declare it insufficient for a propulsion battery (`074`). The key is never the source alone, nor the stage alone.

**What SToST is not.**
- Not a catalogue of standards: the catalogue is a by-product of the references.
- Not a determination of applicability, compliance or certification basis. The register states pertinence at class level. A programme decides applicability, the edition it adopts and the credit it seeks, with the competent authority.
- Not a substitute for the sources: a reference points to the text and never restates a requirement.

**Outputs.** A register, which is the editing source; generated views that a README can project; a review queue driven by events; and a register of findings that can inform the bodies that write standards.

**Neutrality.** The method names no taxonomy. A binding supplies the taxonomy, the lifecycle and the roles. S-ATLAS with the Q+ATLANTIDE lifecycle (LC-A to LC-N) is the first binding, `SATLAS-STOST-BND-001`.

## 1. Decision and source

For an object at a particular lifecycle stage, a reader needs to know which source supports the decision, who owns the evidence, and what remains to demonstrate. A register describes that relationship at class level. A binding supplies a versioned taxonomy, a lifecycle and a vocabulary of roles. The same method can be used with a different tree or different stage names.

| Unit | Identity within one binding | Editorial rule |
|---|---|---|
| Decision | Node, stage, stable question ID | Give the question one reader role. Reuse an ID when the decision and expected answer stay the same. Split questions when the reader must decide something different. One person may perform several roles. |
| Source edition | Publisher identifier and edition, represented by a catalogue key | Record aliases for a joint issue and the evidence of co-publication. A later edition receives a separate key when its status or content needs tracking. |
| Reference | Decision and one source-edition key | Record the source's contribution and its limit individually, even when several sources support the same decision. |
| Finding | Stable finding ID | Preserve the original proposition, its scope, state and evidence, including evidence that refutes it. |
| Source event | Source edition, event ID and date | Distinguish publication, recognition, application, legal effect, scheduled work and a reviewer's observation. State what happened and cite the record. |

The binding qualifies identities by taxonomy and lifecycle revision. Product function is represented by its authoritative node. Characteristics such as chemistry restrict the declared scope of a source. The credit sought belongs in the decision. For example, an article approval and an installation approval call for different decision IDs. If a node covers several functions, identify the appropriate functional home or refine the question before adding a key dimension.

## 2. Register content

| Record | Required information | Use by a reviewer |
|---|---|---|
| Binding and method | Distinct document IDs and versions, snapshot date, taxonomy and lifecycle revisions, anchors, nodes, parentage, profiles, roles and pilot nodes | Recover the precise context and resolve a reference. |
| Question | ID, question text and reader role | Find what the reader must decide. A shared role alone does not establish a shared decision. |
| Source | Identifier(s), edition, publisher, jurisdiction or remit, type, title, access, URL, locator, date checked, declared scope expressed as named terms | Reopen the catalogue, excerpt or authoritative text at the same place. Record an undetermined edition with its check date rather than guessing it. |
| Reference | Node, stage, question and source keys, kind, subset of source scope, owning role(s), coverage, limit, required evidence, its home, repeatable check, review date, acknowledged events and linked findings | Establish who must obtain what evidence and where it belongs. A node's reader may differ from the evidence owner. |
| Finding | Type, question, start date, candidate nodes, source keys, closure test and home | Test the proposition against contrary evidence. Closing or refuting it at source requires a dated finding with a source and reason. A research plan may identify missing evidence without supplying results. |
| Event | Date, type, source, fact and authoritative URL, optionally a separately catalogued successor | Find every direct or inherited use that needs review. Link a successor explicitly to preserve the edition used for earlier work. |
| Inheritance override | Parent reference ID, descendant node, narrowed scope, reason, date and events acknowledged locally | Make the review of a descendant reproducible. An empty scope suppresses that reference on the branch. |

The register-level reviewer is the default for checks. A reference can name its reviewer separately. A related-reference pointer carries a reason for following another decision, for example when operating data feed a design comparison. The accountable owner is a role from the binding's controlled vocabulary. Institutions can be named as publishers, issuers or competent authorities in a source record.

### Scope and authority

A reference can be a **process** source for how to perform an analysis, a **product-class** source for the characteristics of an object, or a **frame** source for the rule or jurisdiction within which a decision is assessed. Assign the kind to the reference.

Describe the scope as the publisher states it. Record the strength of the evidence actually read. Catalogue metadata can establish a title, issue or advertised scope. A claim about a performance clause requires the text or an authoritative excerpt that contains it. A deadline provides evidence of a schedule. The release or recognition requires its own record. A binding legal rule operates according to its own scope and dates. The programme documents its application to the product or reporting period and the credit accepted by the competent authority.

### Scope propagation

A direct reference belongs to its declared node. An author explicitly enables propagation to descendants and may select profiles. A descendant initially receives a candidate reference. A local review can keep, narrow or suppress it. Children inherit restrictions already made along the branch. The allowed set can only shrink. An index can forward the reader to a functional home. Profiles suggest stages to examine. A published row requires an actual decision, evidence and owner.

### Findings and review

The pilot uses seven finding types: regulatory question, standard in development, technical evidence, search limit, interoperability, edition recognition and legal status change. Search for evidence that would disprove or narrow the proposition. A source-level resolution retains its original question and the basis for the outcome. A project may settle its particular decision with project evidence and the appropriate authority. Those outcomes have separate records.

A source event opens a review on every reference to that edition. A reviewer acknowledges the specific event after reading it and records the check date. For an inherited reference, an outstanding review at the origin or in a recorded branch review stays visible. A new legal or editorial event changes the review queue. Determining the substantive consequence requires a reviewer.

## 3. Outputs and acceptance

The register is the editing source. Generated views name the binding ID, version, representation, snapshot and SHA-256 of the exact registry bytes. They expose only the decisions that resolve at the pilot nodes. A reader can follow a local reference to its edition, owner, coverage, limit, residual evidence and findings. A stage-only view is useful for process sources. A cross-cutting finding can live in the registry without creating a README row.

| Check | Acceptance |
|---|---|
| A1 | A reviewer can identify the edition or the dated uncertainty about it. |
| A2 | Source scope, decision, coverage, limit, evidence, owner and repeatable check can be recovered. |
| A3 | The register uses class-level roles and subjects. Programme values, applicability and effectivity belong to programme records. Editorial review checks meaning as well as schema. |
| A4 | Every inherited reference is opt-in. Branch reviews retain or narrow scope, and suppressed scope cannot reappear below the branch. |
| A5 | The same input bytes produce the released views. Changes can be planned, applied to a generated destination and compared byte for byte. |
| A6 | A separate reader receives only the frozen views and registry, starts at the views and reports the route, source edition/status, owning role, evidence needed and limits for each scenario. Record ambiguity and any need to open the registry. |
| A7 | An event lists the affected references, including descendants. The review state stays observable until the event is acknowledged. |

The validator tests structure, referential integrity, role membership, scope propagation, event acknowledgements and reproducibility. Editorial review addresses source completeness, real-world scope, legal interpretation and whether the role label actually describes a role. A successful automated check or reading test leaves formal adoption with the authority.

## Revision

| Version | Change |
|---|---|
| 0.2.2 | Status: the architecture authority ratified D-S1–D-S8 on 2026-12-09 (SATLAS-RVW-PRP-003 v0.4.0 §10). No rule changes: a register built on 0.2.0 or 0.2.1 remains valid. |
| 0.2.1 | Section 0 states what SToST is, why it exists and what it is not, at the request of the architecture authority. No rule changes: a register built on 0.2.0 remains valid. |
| 0.2.0 | Separately identified neutral method. Decision-level reader, controlled roles, explicit source-edition references and traceable generated views. The 0.1.0 trial combined method and binding in one Italian document. |
