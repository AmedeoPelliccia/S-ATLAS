# PR 5 · Integrated review

**18 December 2026 · Review snapshot · Merge pending**

[Entry point](README.md) · [Reference Navigator](System-of-Systems.html) · [Combined Navigator](S-ATLAS_Navigator.html) · [Aircraft lifecycle model](System-of-Systems/Aircraft-Products-Lifecycle-Model/APLM-SATLAS-A-00.md) · [AMPEL360 phase register](Experimental-Programme/AMPEL360/docs/Lifecycle_Epochs.md)

## Scope and provenance

This revision integrates the four epochs with the response to AUD-SATLAS-PR005-001 v0.2.0. The source baseline is PR 5 at `b8031b5a6144`. The earlier local correction commit `871d1f23b3ea` was unavailable in this workspace. The changes were reconstructed from retained material and tested against the available evidence. Byte identity with that unpublished commit remains unverified. The review preserved signed history and granted no approval or release.

Each epoch identifies what the organisations are producing. Work may overlap, including assembly of a released subset while the rest of the digital definition is still evolving. The reference model lets each organisation define its own phases, responsibilities, tools and supplier interfaces.

| Epoch | Result | What to identify at a handoff |
| --- | --- | --- |
| E1 | Digital aircraft definition | The controlled Digital Mock-Up, requirements, maintainability reviews, draft technical publications and separate document requirements for first flight and delivery |
| E2 | Physical aircraft and demonstration | Documented Configuration Zero before first flight, the configuration actually flown, test and certification evidence and complete documentation before each aircraft delivery |
| E3 | Aircraft in service and its digital twin | The individual aircraft, operation, maintenance and integration records, effective dates and discrepancies with its twin |
| E4 | Retirement and material recovery | The donor, item or material, disposition, evidence of reuse or waste treatment and any receiving aircraft |

Only the programme example assigns the 17 local phase identifiers. The combined reader includes the example. The reference reader remains usable on its own. The programme tests cover the assignments, 22 links between phases and the distinction between donor recovery and installation on a recipient.

## Response to the audit

| Finding | Evidence in this copy | Boundary still applicable |
| --- | --- | --- |
| H-01 | [Receiver contracts](Experimental-Programme/AMPEL360/demonstrators/wd08-21-50/receiver_contracts.json) specify 14 tasks, gate selection and next actions. The [receiver check](Experimental-Programme/AMPEL360/demonstrators/wd08-21-50/receiver08.py) reproduces 70 cases and 335 rule checks. | Routing is checked separately using the same interpreter. A match does not execute every engineering task. |
| H-02 | The [verification planner](Experimental-Programme/AMPEL360/demonstrators/wd08-21-50/RECEIVER.md) joins events 004 and 009 and checks the criterion, plan and load basis. Each of four options supplies one governing tone out of 31 required. | Planning matches. The delivery lacks individual rows for the other 30 tones per option. Physical verification stays open pending an identified article, approved method and plan, calibration and results. The historical receipt stands. |
| H-03 | The [guard study](Experimental-Programme/AMPEL360/demonstrators/wd08-21-50/QUANTITIES.md) runs six sensitivity cases. The 0.0012576403732335 mm margin of STATIC-A-597 passes a trial guard of 0.001 mm and fails one of 0.002 mm. | Both guards are hypothetical. Missing evidence blocks only the additional claim. No uncertainty model has been qualified. |
| H-04 | The checker distinguishes the illustrative S1000D reference from the programme's Issue 6 register and XML test inputs. | The programme issue decision BRDP-S1-00003 and code J remain open. |
| H-05 | The AGES ontology is scoped to the local 0.1.0 implementation and its synthetic examples. | No equivalence to another ontology or external deployment is asserted. |
| H-06 | The four epochs are distinct from activity codes, local API subcycles and the programme's phases. The [neutrality check](System-of-Systems/navigation/check_neutrality.py) scans files and embedded content and compares the readers. | The programme grouping is an example. Local subcycle identifiers do not designate ISO application protocols. |
| H-07 | The [trial profile](Experimental-Programme/AMPEL360/demonstrators/wd08-21-50/quantity_profile.json) exercises `gte_qty`, both bounds from facts and `on_missing = BLOCK`. The adapter rejects signed zero. | The structural schema admits reversed literals. The interpreter rejects them during profile construction. WD07 grammar and history remain intact. |
| H-08 | Entry points identify WD07 as pre-freeze review. The [link checker](System-of-Systems/navigation/check_links.py) separates navigation links from other relative links and checks fragments. | Link counts depend on scope. This check covers local Markdown links and anchors. |
| H-09 | [Typed observations](Experimental-Programme/AMPEL360/demonstrators/freecad-21-50/observations.json) expose fixed-point decimal widths in mm. Raw CAD results are preserved separately. | Volumes in `mm3` remain `SKILL_ONLY`. The WD07 interpreter still rejects that unit. |
| H-10 | The [0.2 profile schema](System-of-Systems/Lifecycle-Architecture/preview-skill-0.2.schema.json) restricts activity and role. The dispatcher, adapter, validator and projector have separate identities. Tests verify 14 pins and the 25-file inventory. | The inventory is unsigned. Module separation alone provides no process or kernel independence. |
| H-11 | [Document controls](Experimental-Programme/AMPEL360/demonstrators/freecad-21-50/test_document.py) compare native parameters, labels, recorded digests and permitted save effects. The shared document UID records lineage. | Cached solids and STEP pairs were checked with OCP 7.9.3.1. This is the same kernel family. Live recomputation remains pending. |
| H-12 | [Mesh tests](Experimental-Programme/AMPEL360/demonstrators/freecad-21-50/test_mesh.py) bind the viewer to measured geometry and detect swapped variants even when volume agrees. | Live regeneration from the native models still needs FreeCAD. A simulated canvas run does not establish browser usability. |
| H-13 | [Nine dialogues](Experimental-Programme/AMPEL360/demonstrators/freecad-21-50/examples.jsonl) cover two stored previews, four conversations without tools, and `ASK_RIB`, `HOLD_SELECTION_MISMATCH` and `HOLD_TOOL`. | Host selection is separate from model arguments. The examples demonstrate behaviour without training or evaluating a model. |
| H-14 | [Part 6](System-of-Systems/Lifecycle-Architecture/S-ATLAS_WD08_Part_6_Engineering_Intelligence.md) proposes Safety First, holding unresolved use and blocking prohibited action. | The proposal awaits review. The 34 WD07 decision points remain open. |
| H-15 | The [pilot scope](Experimental-Programme/AMPEL360/demonstrators/freecad-21-50/README.md) limits previews to one of two ribs from 3.00 to 2.70 mm. The text describes LoRA adapter training over fixed base weights. | Neither variant establishes structural fitness, mass savings, aircraft approval or a cross-vendor validation. |

## Local verification record

The [documentation revision](System-of-Systems/Lifecycle-Architecture/Documentation_Readiness.md) adds two preconditions to the WD08 proposal. The [21-50 replay](Experimental-Programme/AMPEL360/demonstrators/documentation-21-50/README.md) applies them using an independently pinned L-BREX 0.7 profile. This revision reran the interpreter, documentation, X21, programme and navigation tests, the XML screens, the readers and the link checks. Other results below carry forward from the preceding local integration. Signed history and the original XML remain unchanged.

| Suite or comparison | Observed result |
| --- | --- |
| Five lifecycle test suites | 128 passed. WD05 28, interpreter 29, WD06 22, WD07 25, WD08 24. The suites ran separately after the combined command was interrupted. |
| Signed synthetic history | WD05 verified 72 payloads and 31 inclusion proofs. 15 receipts accepted, one held. WD06 replayed 211 checks and WD07 replayed 335. Impact comparisons and indexes passed. |
| WD07 review archive | Compared 170 outer entries and 137 nested entries. Reproduced the path-dependent report digests `700b6cfa…` and `73e8a828…`. The comparison used an external review archive. |
| AGES | 573 core triples, 105 example individuals, SHACL conformance and 14 negative controls passed. Six reactivations yielded two proposals and zero aircraft transitions. |
| Exchange and publication | X21 passed 102 checks. The portable replay covered 20 entries and 19 digests. The local Issue 6 check passed 10 XML files and 2,280 applicable structural checks. It excluded 130 advisory and 280 out-of-context cases. A false load-path statement passed structural validation and failed semantic review. |
| CLDB and System 21 | CLDB passed 50 checks. The System 21 study covered 10 subsystems, 70 handoffs, 30 checks and a propagation case. |
| Design windows | The stored projection reproduced 3,584 dominance pairs, 107 windows, 221 fronts and the 26 false acceptances of a shortcut. Completion of a fresh optional sweep of 226,304 responses was unconfirmed. |
| Preview profile and CAD | 10 profile tests passed. Of 31 CAD and supporting tests, 24 passed and seven required an unavailable FreeCAD runtime. Three STEP solids matched their native cached solids. Each variant removes 262.50 mm³ from the requested rib. |
| Documentation | Nine timing and coverage tests, 34 interpreter and policy tests (including the 29 existing interpreter tests) and 19 programme projection and replay tests passed. The two gates cover 12 attempts and 108 rule evaluations. The stored drafts yield four holds. Only the four counterfactual rechecks pass. No flight or delivery is authorised. |
| Navigation | 12 core tests and seven programme tests passed, including three checks on the two paths to the applicable descriptions. Both readers passed embedded-source verification. The neutrality check covered 109 core files, 52 shared nodes and 49 common embedded sources in each reader. |
| Relative Markdown links | No broken links. The core contains 626 links across 72 Markdown files. The full tree contains 9,458 links across 1,424 Markdown files, including 8,632 navigation links, 826 other links and 151 fragment checks within those totals. |

| Offline reader | Nodes | Relations | Routes | Embedded sources |
| --- | ---: | ---: | ---: | ---: |
| Reference | 52 | 95 | 10 | 49 |
| Combined | 1,362 | 2,249 | 28 | 443 |

The offline readers were checked programmatically. Their interactive layouts were not manually reviewed in a browser. Where diagram rendering was unavailable, the build used the relation table fallback. The combined reader reuses verified renderings with updated programme sections rendered locally. The standard rebuild commands may produce different HTML formatting. The graph and embedded source bytes were compared against the checkout. The separate documentation explorer was checked against the replay and its three XML representations.

The local Git history starts from the verified documentation ZIP (SHA-256 `d91eb05ccb4e3123cdacc95138eb86a378b9a64f074a8397e4cd15ce92b60b67`). The branch records changes since that snapshot. Its history is independent of the PR branch. Four previously mixed or CRLF files follow the repository's LF checkout policy.

## Reproduction and publication hold

Run these commands from the extracted root with the documented dependencies. The lifecycle runner requires the independent WD05 anchor shown below. The external review archive and standards resources used for supplementary comparisons are separate inputs.

```sh
python -B Experimental-Programme/AMPEL360/demonstrators/check_lifecycle.py --anchor-sha256 d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a
python -B System-of-Systems/navigation/check_neutrality.py
python -B System-of-Systems/Lifecycle-Architecture/test_documentation.py -v
python -B System-of-Systems/navigation/verify.py --html System-of-Systems.html
python -B System-of-Systems/navigation/verify.py --profile Experimental-Programme/AMPEL360 --html S-ATLAS_Navigator.html
python -B System-of-Systems/navigation/check_links.py --core-only
python -B System-of-Systems/navigation/check_links.py
python -B -m unittest discover -s System-of-Systems/navigation
python -B -m unittest discover -s Experimental-Programme/AMPEL360/navigation
python -B -m unittest discover -s System-of-Systems/Lifecycle-Business-Rules
python -B -m unittest discover -s Experimental-Programme/AMPEL360/demonstrators/documentation-21-50
python -B Experimental-Programme/AMPEL360/demonstrators/documentation-21-50/replay.py
python -B Experimental-Programme/AMPEL360/demonstrators/documentation-21-50/view.py
```

Complete the outstanding native tests in a Python environment exposing FreeCAD 1.0, Part and Sketcher, with OCP available for the independent file read.

```sh
cd Experimental-Programme/AMPEL360/demonstrators/freecad-21-50
python -B check_profile.py
python -B view.py
python -B -m unittest -v test_pilot test_document test_mesh test_observations
```

Check the skip count explicitly. The seven outstanding checks cover both live previews, dialogue regeneration, reopening recorded models, rejection of a wrong bore and a wrong rib, in-memory parameter drift and rebuilding all meshes. Review these native results before release.
