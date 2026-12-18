# Reproduce the 21-50 lifecycle studies

[Programme](../README.md) · [Technical specification](../../../System-of-Systems/Technical-Specification/S-ATLAS_Technical_Specification_WD07.md) · [WD08 proposals](../../../System-of-Systems/Lifecycle-Architecture/README.md)

Start with the bracket on the cooling pack. The receiving engineer wants to know whether a reported result uses the right requirement. A reviewer also needs to reconstruct what was accepted, who could act and which facts changed. The same records support both questions.

| Study | What to inspect | What the check establishes |
| --- | --- | --- |
| [Documentation · 21-50](documentation-21-50/README.md) | [Two events, two aircraft](documentation-21-50/documentation.html) and [rule results](documentation-21-50/report.json) | Compare the stored draft, a deliberate fault and a hypothetical recheck for each aircraft and event. |
| [WD05 · Signed history](wd05-21-50/README.md) | [Hold](../navigation/nodes/event/EVT-2150-001.md), [correction](../navigation/nodes/event/EVT-2150-002.md) and [retry](../navigation/nodes/event/EVT-2150-003.md) | 16 attempts for 15 deliveries. The retry preserves the package. |
| [WD06 · Earlier rule set](wd06-21-50/README.md) | [Offline explorer](wd06-21-50/AMPEL360_21-50_PLCS2_WD06.html) | The first retrospective screen reproduces the signed receipt classes and exercises 22 hypothetical variations. |
| [WD07 · Receiver tasks](wd07-21-50/README.md) | [Offline explorer](wd07-21-50/AMPEL360_21-50_LBREX_WD07.html), [cases](wd07-21-50/case_index.csv) and [coverage](wd07-21-50/rule_coverage.csv) | 16 attempts, 38 hypothetical variations and 16 engineering assessments exercise 25 rules in 335 checks. Six contracts still use only the common checks. |
| [WD08 · Review experiments](wd08-21-50/README.md) | [Pilots](wd08-21-50/pilots08.py) and [controls](wd08-21-50/test_pilots08.py) | Events 004 and 009 share a criterion. For the proposed LB-006 change, 27 repeated checks reproduce all 62 historical check results under the new rule. |
| [WD08 · Receiver contracts](wd08-21-50/RECEIVER.md) | [Routing and verification coverage](wd08-21-50/receiver08.py) | A delivery can support planning while the physical claim remains open. |
| [WD08 · Deflection margin](wd08-21-50/QUANTITIES.md) | [Supplemental rules](wd08-21-50/quantity_profile.json) | A positive numerical margin alone cannot justify an additional uncertainty claim. |
| [WD08 Part 6 · FreeCAD](freecad-21-50/README.md) | [3D viewer](freecad-21-50/S-ATLAS_FreeCAD_21-50.html), [skill profile](freecad-21-50/skill-profile.json) and [tool](freecad-21-50/tool.json) | A change on the wrong rib passes the volume check and fails the location check. The dialogue is scripted. |
| [AGES · Knowledge graph](ages-21-50/README.md) | [Example ontology](ages-21-50/ages-21-50.owl) | Six alternatives return for review. The example records two proposals and no ratified aircraft transition. |

Open the explorers locally with JavaScript enabled. They display stored results. Only the WD05 test signatures cover their original scope. The later analyses cannot authorise a physical installation or a publication.

Run the [FreeCAD pilot](freecad-21-50/README.md#reproduce-the-cad-actions) separately. It uses a native CAD runtime. Its [profile checks](freecad-21-50/README.md#check-the-skill-profile) run without CAD. The lifecycle runner below discovers the new WD08 tests. Install `jsonschema` for the optional schema comparison and the profile suite.

## Verify the repository edition

Use Python 3.11 or later with SQLite 3.38 or later and JSON support. Install the two dependency lists in an isolated environment outside the checkout. Once installed, the checks run offline. From the repository root run

```sh
python -m pip install -r Experimental-Programme/AMPEL360/demonstrators/wd05-21-50/requirements.txt -r System-of-Systems/AGES-OWL/requirements.txt
python -B Experimental-Programme/AMPEL360/demonstrators/check_lifecycle.py --anchor-sha256 d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a
```

The digest is included for reproduction. Independently authenticate the expected anchor and verification code before relying on them. The [runner](check_lifecycle.py) verifies the signed snapshot first and stops on a failed command. It runs each suite in a separate Python process, compares both editions’ reports and explorers byte for byte, checks the policy comparisons and WD07 indexes, then tests WD08 and the ontology. The AGES run includes the independent core tests.

For a focused WD07 check, run the following in [wd07-21-50](wd07-21-50/) after installing the WD05 dependency.

```sh
python -B replay07.py --anchor-sha256 d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a --check
python -B impact07.py --anchor-sha256 d1e1b2e3ba6be3e2ef4072f2bc6494f58d2923b9e89fe1f537e357fb4cbf6a4a --check
python -B indexes07.py
python -B -m unittest -q
```

### Why the WD07 digests differ from the review archive

The [source adapter](wd07-21-50/source07.py) reads WD05 and WD06 from sibling directories in this checkout. The adapter's digest enters every WD07 evidence record. Rebuilding the unsigned report, explorer, comparison, case index and downstream references therefore changes their digests. All 70 cases retain the same inputs, results, margins and diagnostics. The signed WD05 records remain unchanged.

| Edition | Internal `report_sha256` in the WD07 report |
| --- | --- |
| Pre-freeze review archive | `700b6cfa4d0532c1b9254ea2cd08bf49f6796164651fe24ca4347990b11f484a` |
| Repository | `73e8a8287cffc0aefaee25f097fec1dc6cf5eb2a780b71f59197ee82140b3e72` |

With the original review ZIP available separately, run the [read-only comparison](wd08-21-50/compare_archive.py) from the repository root. The script checks the pinned archive, its inventories, the adapter relocation and propagation of all derived digests. It compares the rebuilt report, impact assessment, case index and explorer byte for byte.

```sh
python -I -B Experimental-Programme/AMPEL360/demonstrators/wd08-21-50/compare_archive.py /path/to/S-ATLAS_WD07_Review_21-50.zip
```

The internal digest excludes its own field. WD08 also pins the complete report file. Keep the two values distinct when comparing distributions.

The [earlier CLDB study](cldb/README.md), [X21 exchange](x21/README.md) and [load sweep](../experiments/21-50-windows/README.md) have separate reproduction procedures. This runner checks recorded results and selected inputs. It does not rerun the optimisation, a physical test or an S1000D release workflow.
