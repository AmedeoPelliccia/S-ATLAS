# Glossary of terms and acronyms

[S-ATLAS](../readme.md) · [Reference architecture](ARCHITECTURE.md) · [Evolution ontology](AGES_Evolution_Ontology.md)

| Term | Meaning in S-ATLAS |
| --- | --- |
| **S-ATLAS** | **Sustainable Aviation Top-Level Architecture Schema**. A proposed system-of-systems reference architecture for connecting aircraft lifecycle information across tools and organisations. |
| **AGES** | **Artificial General Evolutive System**. A proposed framework for tracing how an engineered system retains its identity through change and learns from past decisions. |
| **CLDB** | **Common Latent Database**. A rebuildable index of alternatives, prior assessments and links to their evidence. It has no authority to approve changes. |
| **CSDB** | **Common Source Data Base**. The controlled repository for technical publication objects, revisions and applicability. |
| **NHA** | **Next Higher Assembly**. The immediate parent of an installed item in the selected product structure. Its role in a load path needs separate evidence. |
| **DM / DMC** | **Data Module / Data Module Code**. A technical information unit and its identifying code. |
| **MSN** | **Manufacturer serial number**. Identifies an individual aircraft within the manufacturer’s numbering scheme. |
| **DMU** | **Digital Mock-Up**. The controlled digital aircraft definition used to assess interfaces, access and maintenance tasks and to prepare technical publications. |
| **Configuration Zero** | Named physical reference baseline for the first aircraft. Document it before first flight and reconcile any differences with the planned flight configuration. Preserve the configuration actually flown separately. |
| **Documentation baseline** | A controlled list of the applicable document issues, evidence of their status and retrieval, and the aircraft configuration, event and recipient they cover. |
| **EIS** | **Entry into service**. An operational event recorded separately from aircraft delivery. Each delivery requires its own prior documentation check. |
| **XSD** | **XML Schema Definition**. Defines structural rules for XML documents. |
| **SSOT** | **Single Source of Truth**. The designated authoritative source for a particular fact and revision. Different facts can have different owners. |
| **Digital thread** | The versioned links that let a reviewer trace a requirement to its implementation, evidence and published information, in either direction. |
| **Latent knowledge** | Recorded experience that may regain relevance as requirements, resources, technologies or operating conditions change. |
| **Autonomous reactivation** | The process by which AGES detects a relevant change, checks the evidence and brings an earlier alternative back for review within delegated limits. |
| **Ratified transition** | An authorised change between configurations, with a recorded rationale, supporting evidence, approving authority, effective date and applicability. |

## Lifecycle exchanges

| Term | Meaning in S-ATLAS |
| --- | --- |
| **KAM / KAMC** | Knowledge Asset Module and its code. An accountable source manages the asset and its revisions. |
| **CEP / CEPC** | Contract Exchange Package and its code. A frozen delivery for a stated use. A retry of that delivery has a new event identifier. |
| **TCI / TCN** | Transference Configuration Item and its Transference Configuration Number. A TCI binds one KAMC and one CEPC with the selected revision and scope. |
| **L-BREX** | Lifecycle Business Rules Exchange. The [WD07 profile](../Lifecycle-Business-Rules/Guidance.md) specifies how a programme can check lifecycle exchanges. S1000D BREX governs a separate publication concern. |
| **AM / AP** | Application Module and Application Protocol in STEP. The [WD08 proposal](../Lifecycle-Architecture/README.md) borrows the composition model. Its local subcycle identifiers have no ISO standing. |
| **Stage profile** | Proposed selection of reusable information modules, roles, tools and checks for a defined activity. |
| **Lifecycle API** | Proposed application programming interface defining the permitted operations, preconditions and evidence returned at a handoff. |
| **OWL / SHACL** | Web Ontology Language and Shapes Constraint Language. [AGES](../AGES-OWL/README.md) uses them to express relationships and check the records supplied for review. |

## Engineering terms and decision records

| Term | Meaning in S-ATLAS |
| --- | --- |
| **Applicability** | The products, installations, dates and conditions for which a record or decision is valid. |
| **Baseline** | A formally agreed set of revisions used as a controlled reference for subsequent changes. |
| **Candidate** | An identifiable alternative under consideration, with its own design identity and revision. |
| **Configuration** | The product definition or installed state of an identified system at a specified time. |
| **Digital twin** | A digital representation linked to a particular physical system, updated and validated for a defined use. |
| **Dominated alternative** | A feasible candidate for which another feasible candidate is at least as good on every objective and better on at least one. |
| **Evolution ontology** | The concepts and relationships used to describe system identity, engineering experience and change across configurations. |
| **Evidence** | A traceable record supporting or challenging a claim within stated conditions. |
| **Exchange contract** | An agreement specifying which information and meaning a handoff must preserve and how a receiver checks them. |
| **Infeasible alternative** | A candidate that fails at least one mandatory constraint in the assessed context. |
| **Pareto front** | The set of feasible trade-offs that no other feasible candidate dominates for the stated objectives. |
| **Provenance** | The history of a result, including sources, revisions, methods and transformations. |
| **Response** | A measured or calculated quantity with units and an explicit physical context. |
| **Scenario** | A set of assumptions and rules used to assess alternatives. A scenario can change without altering a product baseline. |
| **Verdict** | The outcome of applying a rule to evidence in a specific context. A new rule may change the verdict while the response stays the same. |

## Standards, aircraft systems and computational methods

| Acronym or designation | Meaning and use |
| --- | --- |
| **S1000D** | International specification for technical publications using a common source database. |
| **SNS** | Standard Numbering System. A classification within S1000D for locating systems and subsystems. |
| **BREX** | Business Rules Exchange. The S1000D mechanism for communicating applicable business rules. |
| **ReqIF** | Requirements Interchange Format. Used to exchange requirements between tools. |
| **SysML** | Systems Modeling Language. Used to describe the system, its structure and behaviour. |
| **STEP** | Standard for the Exchange of Product Model Data. Examples include AP242 for product definitions and AP243 for simulation studies. |
| **S3000L** | International procedure specification for logistics support analysis. |
| **CAD** | Computer-aided design. |
| **ALM** | Additive Layer Manufacturing. |
| **AI** | Artificial intelligence. |
| **Executable skill** | A [versioned operation](../Lifecycle-Architecture/S-ATLAS_WD08_Part_6_Engineering_Intelligence.md) with a defined task, permitted inputs, observable effect, tests and stop conditions. |
| **SFT** | Supervised fine-tuning. A model learns from selected examples and target responses. |
| **LoRA** | Low-rank adaptation. Training updates small adapter matrices while keeping the base weights fixed. |
| **QLoRA** | Quantised low-rank adaptation. A LoRA adapter is trained over a frozen quantised base model. |
| **Tool adapter** | Software that translates an authorised operation into calls to a working environment and returns observations for validation. |
| **MPC** | Model predictive control. |
| **QAOA** | Quantum Approximate Optimization Algorithm. A hybrid method for exploring discrete optimisation problems. |
| **QUBO** | Quadratic unconstrained binary optimisation. Represents an objective as a quadratic function of binary variables. |
| **CPU** | Central processing unit. |
| **EASA** | European Union Aviation Safety Agency. |
| **MDO** | Multidisciplinary design optimisation. A framework for modelling coupled decisions across engineering disciplines. |
| **PLM** | Product lifecycle management. The programme assigns authority to particular records and workflows within that environment. |
| **FEM** | Finite element method. A numerical method for approximating a physical response over a discretised domain. |
| **RMS** | Root mean square. The square root of the mean of the squared values. |
| **XML** | Extensible Markup Language. A structured format used by S1000D Data Modules. |
| **ACT / PCT** | Applicability Cross-reference Table / Products Cross-reference Table. These S1000D tables describe applicability properties and product configurations. |
| **IETP** | Interactive Electronic Technical Publication. |
| **NASA** | National Aeronautics and Space Administration. |
