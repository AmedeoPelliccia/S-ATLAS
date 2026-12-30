# S-ATLAS

**Sustainable Aviation Top-Level Architecture Schema**

S-ATLAS is a programme-agnostic proposal for connecting engineering decisions to the aircraft configurations they affect. Drawing on S1000D’s neutrality and modularity, the project aims to publish **an exchange contract and a repeatable test for every handoff**.

[Glossary](reference/docs/GLOSSARY.md) · [Both branches offline](readers/S-ATLAS_Navigator.html) · [Reference model only](readers/System-of-Systems.html) · [Navigation contract](reference/navigation/CONTRACT.md)

## Two entry points

| Start here | What you can trace | Browse |
| --- | --- | --- |
| **01 / [System of Systems](reference/readme.md)** | Requirements, design, analysis, production, verification, compliance evidence, decisions, latent knowledge and publication. | [Reference nodes and routes](reference/navigation/README.md) |
| **02 / [Experimental Programme / AMPEL360](programmes/AMPEL360/README.md)** | Amedeo Pelliccia’s personal implementation. Follow a synthetic cooling pack study from the bracket selection to draft Data Modules for individual aircraft. | [Experimental nodes and routes](programmes/AMPEL360/navigation/README.md) |

The reference architecture stands on its own. Each [programme profile](programmes/README.md) owns its configurations, software choices, assumptions, tests and results. Any programme can adopt the reference model without adopting this example.

## Working draft 05

The [technical specification](reference/Technical-Specification/S-ATLAS_Technical_Specification_WD05.md) follows an engineering asset through an exchange, a signed receipt and an authorised decision. The [19 decision points](reference/Lifecycle-Data-Base-List/CLDB/BREX-SATLAS-TPL-A-00.csv) identify the choices each programme must resolve.

In the [AMPEL360 21-50 experiment](programmes/AMPEL360/demonstrators/wd05-21-50/README.md), a receiver holds a delivery because the parts list selects the wrong support. Follow the [signed hold](programmes/AMPEL360/navigation/nodes/event/EVT-2150-001.md), the [correction](programmes/AMPEL360/navigation/nodes/event/EVT-2150-002.md) and the [retry](programmes/AMPEL360/navigation/nodes/event/EVT-2150-003.md). The configuration authority's [disposition](programmes/AMPEL360/navigation/nodes/evidence/WD05-BH0002.md) allows simulation only.

In either offline reader, choose **System of Systems → Technical specification · WD05**. The combined reader also offers **AMPEL360 → WD05 · Bracket experiment → Register**. The [application note](programmes/AMPEL360/demonstrators/wd05-21-50/AMPEL360_21-50_Application_Note_WD05.md) explains how to verify the evidence independently.

## Try a round trip

Start with the [Aircraft Products Lifecycle Model](reference/Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md) to see when a decision is needed. Follow the [Lifecycle Database List](reference/Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md) to identify the source owner and the evidence required for publication review.

**Does the next higher assembly always receive the loads?** Compare [MSN 001](programmes/AMPEL360/navigation/nodes/msn/MSN-001.md) with [MSN 004](programmes/AMPEL360/navigation/nodes/msn/MSN-004.md). Open the applicable cooling pack support description, follow the evidence for its load path, then return to the description. The two installations call for different wording. The [X21 contract](programmes/AMPEL360/demonstrators/x21/CONTRACT.md) explains the rule.

For an example of a rejected alternative that becomes relevant again, start from [the first rejection](programmes/AMPEL360/navigation/nodes/event/X21-002.md) and follow the guided route for bracket 597. The CLDB preserves the earlier decision. A new review must establish whether the alternative is eligible in the new context.

## Read locally

- Open **readers/S-ATLAS_Navigator.html** in a recent browser with JavaScript enabled. The file contains the reader, graph, study documents and source snapshots. No account or local server is required. External references open separately when selected.
- Use **Routes** for guided walks, **Map** for nearby nodes, **Relationships** for the complete list and **Source / XML** for the underlying record. Use **/** to search by code, serial number, term or document title. Use your browser’s Back button to return.
- In a Markdown viewer, follow the relative links in either index. Incoming and outgoing links show the original direction. The core stays independent, so cross-profile references are listed in the implementation.
- The interface and reference documents are in English. All five [technical reports](programmes/AMPEL360/docs/REPORTS.md) are available in English as Markdown and PDF.

## Identification

The SNS classifies a system or function. A DMC identifies an S1000D Data Module. The navigator distinguishes issue, in-work status and language for each version. Engineering objects keep their source identifiers within their programme namespace. These graph conventions are part of the S-ATLAS proposal.

## Rebuild

From the repository root, use Python 3.10 or later. HTML generation also uses Pandoc. With Graphviz installed the reader embeds diagrams. A build without Graphviz renders the same links in tables. Load only a trusted profile, as its adapter is Python code. A normal reader needs neither tool.

```sh
python -B reference/navigation/build.py --html readers/System-of-Systems.html
python -B reference/navigation/build.py --profile programmes/AMPEL360 --html readers/S-ATLAS_Navigator.html
python -B reference/navigation/verify.py --html readers/System-of-Systems.html
python -B reference/navigation/verify.py --profile programmes/AMPEL360 --html readers/S-ATLAS_Navigator.html
python -B reference/navigation/test_lifecycle.py
python -B reference/navigation/test_wd05.py
```

The first command works with only the `reference` directory present. The second includes the experimental profile. The builder checks source paths, node identities, reachability and consecutive steps in each route. Each build regenerates the Markdown index, node cards and graph in each selected namespace.

The two verification commands check article coverage, the graph, routes, cards, embedded source bytes and invariance of the reference graph. The lifecycle tests compare the diagrams with the stage register, decision matrix and data catalogue. They also check that the verifier rejects an unregistered article. See the [reproduction notes](programmes/README.md#reproduction-notes) for the separate engineering checks.

The WD05 navigation tests check the common draft and the decision template, then exercise the signed case when the profile is present. The [evidence verifier](programmes/AMPEL360/demonstrators/wd05-21-50/README.md#check-the-supplied-snapshot) is a separate step that requires Python 3.11 or later and the cryptography package.

**Research status** · S-ATLAS is a proposal by Amedeo Pelliccia. The experimental outputs are synthetic. All XML examples are unverified drafts. Nothing here authorises maintenance, publication release or an airworthiness decision.
