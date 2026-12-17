# S-ATLAS

**Sustainable Aviation Top-Level Architecture Schema**

S-ATLAS is a programme-agnostic proposal for connecting engineering decisions to the aircraft configurations they affect. Drawing on S1000D’s neutrality and modularity, the project aims to publish **an exchange contract and a repeatable test for every handoff**.

[Glossary](System-of-Systems/docs/GLOSSARY.md) · [Both branches offline](S-ATLAS_Navigator.html) · [Reference model only](System-of-Systems.html) · [Navigation contract](System-of-Systems/navigation/CONTRACT.md)

## Two entry points

| Start here | What you can trace | Browse |
| --- | --- | --- |
| **01 / [System of Systems](System-of-Systems/readme.md)** | Requirements, design, analysis, production, verification, compliance evidence, decisions, latent knowledge and publication. | [Reference nodes and routes](System-of-Systems/navigation/README.md) |
| **02 / [Experimental Programme / AMPEL360](Experimental-Programme/AMPEL360/README.md)** | Amedeo Pelliccia’s personal implementation. Follow a synthetic cooling pack study from the bracket selection to draft Data Modules for individual aircraft. | [Experimental nodes and routes](Experimental-Programme/AMPEL360/navigation/README.md) |

The reference architecture stands on its own. Each [programme profile](Experimental-Programme/README.md) owns its configurations, software choices, assumptions, tests and results. Any programme can adopt the reference model without adopting this example.

## Start with the receiving task

Can a verification engineer accept a simulation report that shows a limit was exceeded? In the [21-50 example](Experimental-Programme/AMPEL360/demonstrators/wd07-21-50/README.md), the engineer accepts the report for review and keeps the failed criterion open. S-ATLAS records the receipt, the engineering assessment and the authority's disposition separately.

| What to read | What to try |
| --- | --- |
| **[WD07 · Technical specification](System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD07.md)** · Current working draft under review. Follow the [receiver tasks](System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD07.md#53-what-the-recipient-does-next) and [34 open decisions](System-of-Systems/Lifecycle-Business-Rules/S-ATLAS_Lifecycle_Decision_Points_WD07.csv). | Compare a signed receipt with a [rule result](Experimental-Programme/AMPEL360/demonstrators/wd07-21-50/case_index.csv). Inspect the [source selectors](Experimental-Programme/AMPEL360/demonstrators/wd07-21-50/SELECTORS.md) behind the result. |
| **[WD08 · Design proposals](System-of-Systems/Lifecycle-Architecture/README.md)** · Reusable information modules, stage profiles, subcycles, Lifecycle APIs and a checker that can repeat selected checks. | [Reconcile two inputs at verification](Experimental-Programme/AMPEL360/demonstrators/wd08-21-50/README.md) and compare selective rule evaluation with a full replay. The API is a proposed interface. |
| **[WD08 · Part 6](System-of-Systems/Lifecycle-Architecture/S-ATLAS_WD08_Part_6_Engineering_Intelligence.md)** · Engineering Intelligence and Executable Skills. Define the operation, permitted effect and stop conditions for a specialist assistant. | [Preview a rib change in FreeCAD](Experimental-Programme/AMPEL360/demonstrators/freecad-21-50/README.md). Two edits remove exactly the same volume. Only one changes the selected feature. |
| **[AGES · Ontology 0.1.0](System-of-Systems/AGES-OWL/README.md)** · Trace engineering experience independently of ratified configurations. | [Revisit a rejected design](Experimental-Programme/AMPEL360/demonstrators/ages-21-50/README.md) and check the evidence supporting a review proposal. |

[Reproduce the 21-50 checks](Experimental-Programme/AMPEL360/demonstrators/README.md) · [Discipline guides](System-of-Systems/Lifecycle-Business-Rules/Guidance.md) · [L-BREX 0.7 interpreter](System-of-Systems/Lifecycle-Business-Rules/engine07.py)

## Earlier drafts and evidence

[WD06](System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD06.md) introduced lifecycle business rules. Its [retrospective trial](Experimental-Programme/AMPEL360/demonstrators/wd06-21-50/README.md) remains available for comparison with WD07.

[WD05](System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD05.md) follows an engineering asset through an exchange, a signed receipt and an authorised decision. The [original 19 decision points](System-of-Systems/Lifecycle-Data-Base-List/CLDB/BREX-SATLAS-TPL-A-00.csv) identify the choices in that edition.

In the [AMPEL360 21-50 experiment](Experimental-Programme/AMPEL360/demonstrators/wd05-21-50/README.md), a receiver holds a delivery because the parts list selects the wrong support. Follow the [signed hold](Experimental-Programme/AMPEL360/navigation/nodes/event/EVT-2150-001.md), the [correction](Experimental-Programme/AMPEL360/navigation/nodes/event/EVT-2150-002.md) and the [retry](Experimental-Programme/AMPEL360/navigation/nodes/event/EVT-2150-003.md). The configuration authority's [disposition](Experimental-Programme/AMPEL360/navigation/nodes/evidence/WD05-BH0002.md) allows simulation only.

In either offline reader, search for `WD07`, `WD08-API`, `WD08-SKILLS` or `AGES-OWL`. In the combined reader, select `FREECAD-CASE` and open **Explorer** to rotate the recorded CAD previews. In the combined reader, open `WD05-CASE` and select **Register** for the signed history. Open `WD07-CASE` and select **Explorer** to compare rule results. The [WD05 application note](Experimental-Programme/AMPEL360/demonstrators/wd05-21-50/AMPEL360_21-50_Application_Note_WD05.md) explains how to verify the evidence independently.

## Try a round trip

Start with the [Aircraft Products Lifecycle Model](System-of-Systems/Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md) to see when a decision is needed. Follow the [Lifecycle Database List](System-of-Systems/Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md) to identify the source owner and the evidence required for publication review.

**Does the next higher assembly always receive the loads?** Compare [MSN 001](Experimental-Programme/AMPEL360/navigation/nodes/msn/MSN-001.md) with [MSN 004](Experimental-Programme/AMPEL360/navigation/nodes/msn/MSN-004.md). Open the applicable cooling pack support description, follow the evidence for its load path, then return to the description. The two installations call for different wording. The [X21 contract](Experimental-Programme/AMPEL360/demonstrators/x21/CONTRACT.md) explains the rule.

For an example of a rejected alternative that becomes relevant again, start from [the first rejection](Experimental-Programme/AMPEL360/navigation/nodes/event/X21-002.md) and follow the guided route for bracket 597. The CLDB preserves the earlier decision. A new review must establish whether the alternative is eligible in the new context.

## Read locally

- Open **S-ATLAS_Navigator.html** in a recent browser with JavaScript enabled. The file contains the reader, graph, study documents and source snapshots. No account or local server is required. External references open separately when selected.
- Use **Routes** for guided walks, **Map** for nearby nodes, **Relationships** for the complete list and **Source / XML** for the underlying record. Use **/** to search by code, serial number, term or document title. Use your browser’s Back button to return.
- In a Markdown viewer, follow the relative links in either index. Incoming and outgoing links show the original direction. The core stays independent, so cross-profile references are listed in the implementation.
- The interface and reference documents are in English. All five [technical reports](Experimental-Programme/AMPEL360/docs/REPORTS.md) are available in English as Markdown and PDF.

## Identification

The SNS classifies a system or function. A DMC identifies an S1000D Data Module. The navigator distinguishes issue, in-work status and language for each version. Engineering objects keep their source identifiers within their programme namespace. These graph conventions are part of the S-ATLAS proposal.

## Rebuild

From the repository root, use Python 3.10 or later. HTML generation also uses Pandoc. With Graphviz installed the reader embeds diagrams. A build without Graphviz renders the same links in tables. Load only a trusted profile, as its adapter is Python code. A normal reader needs neither tool.

```sh
python -B System-of-Systems/navigation/build.py --html System-of-Systems.html
python -B System-of-Systems/navigation/build.py --profile Experimental-Programme/AMPEL360 --html S-ATLAS_Navigator.html
python -B System-of-Systems/navigation/verify.py --html System-of-Systems.html
python -B System-of-Systems/navigation/verify.py --profile Experimental-Programme/AMPEL360 --html S-ATLAS_Navigator.html
python -B -m unittest discover -s System-of-Systems/navigation -q
```

The first command works with only the System-of-Systems directory present. The second includes the experimental profile. The builder checks source paths, node identities, reachability and consecutive steps in each route. Each build regenerates the Markdown index, node cards and graph in each selected namespace.

The two verification commands check article coverage, the graph, routes, cards, embedded source bytes and invariance of the reference graph. The lifecycle tests compare the diagrams with the stage register, decision matrix and data catalogue. They also check that the verifier rejects an unregistered article. See the [reproduction notes](Experimental-Programme/README.md#reproduction-notes) for the separate engineering checks.

The navigation tests check the WD05 and WD07 decision catalogues, WD08 routes and AGES links. With the profile present they also check the signed case and explorer links. The [21-50 verification guide](Experimental-Programme/AMPEL360/demonstrators/README.md) lists the separate evidence checks and Python dependencies.

**Research status** · S-ATLAS is a proposal by Amedeo Pelliccia. The experimental outputs are synthetic. All XML examples are unverified drafts. Nothing here authorises maintenance, publication release or an airworthiness decision.
