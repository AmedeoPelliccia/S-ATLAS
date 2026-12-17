# S-ATLAS · A FreeCAD design assistant for the 21-50 study

**Experimental skill proposal · 0.1 · Design (DES) · Synthetic fixture · 17 December 2026**

[Study index](../README.md) · [WD08 Part 6](../../../../System-of-Systems/Lifecycle-Architecture/S-ATLAS_WD08_Part_6_Engineering_Intelligence.md) · [Lifecycle checker](../../../../System-of-Systems/Lifecycle-Architecture/S-ATLAS_WD08_Lifecycle_Checker_Proposal.md) · [Modules and APIs](../../../../System-of-Systems/Lifecycle-Architecture/S-ATLAS_WD08_Lifecycle_Modules_and_APIs.md)

Open **[the offline viewer](S-ATLAS_FreeCAD_21-50.html)**. Ask for the rib change, choose A and then B, and rotate the support. Try the mass and release requests. The dialogue is scripted. Each mesh comes from a recorded run of FreeCAD 1.0.0. No language model or live connection is needed.

## What should the assistant learn?

An engineer asks to reduce a rib by 0.30 mm while preserving the mounting interfaces. The current CAD document has two ribs. A good assistant asks which one, waits for a selection, proposes a typed action and explains the measured change. The host supplies the selection independently of the model. If the two disagree, the operation stops.

| Stored trial | Rib A at Y = 16 mm | Rib B at Y = 44 mm | Volume in mm³ | Change in mm³ |
| --- | ---: | ---: | ---: | ---: |
| [Source](base.FCStd) · [STEP](base.step) | 3.00 | 3.00 | 44,964.601837 | 0 |
| [Preview A](A.FCStd) · [STEP](A.step) | 2.70 | 3.00 | 44,702.101837 | −262.50 |
| [Preview B](B.FCStd) · [STEP](B.step) | 3.00 | 2.70 | 44,702.101837 | −262.50 |

**A numeric match can hide a selection error.** Each triangular rib has a section of 50 × 35 / 2 = 875 mm². Removing 0.30 mm from either rib reduces volume by exactly 262.50 mm³. One test deliberately substitutes B when A was requested. The independent location check detects the error even though volume, envelope and hole pattern agree.

The fixture `DEMO-2150-CAD-01@01` was invented for this test. It has no correspondence to any historical aircraft part, layout 597, signed WD05 delivery or validated loads case. All dimensions serve the example only. The STEP files carry the FreeCAD exporter's AUTOMOTIVE_DESIGN schema declaration (AP214). No AP242 or conformance assessment is claimed. No density, mass, structural margin, vibration, manufacturability, approval or environmental benefit is inferred.

## The skill and its boundaries

| Owner | Function in this pilot | Extension to an engineering environment |
| --- | --- | --- |
| Engineer and host | Select the rib independently. The approved demonstration operation fixes both thicknesses. | Bind an occurrence, revision, selection, units and exact allowed change to a review session. A chat message alone cannot establish that selection. |
| Model | The [six dialogue traces](examples.jsonl) illustrate questions, tool use, limits and stopping. | Use a shared small model first. Add a task adapter only if a held-out comparison shows a benefit. |
| Orchestrator | [skill.py](skill.py) checks the selected feature against [the single tool contract](tool.json). It accepts no code or file path from the model. | Resolve the approved work instruction, source digest, allowed operations and role from controlled records. Supply these separately from generated arguments. |
| CAD adapter | [pilot.py](pilot.py) opens a temporary copy, edits one symmetric extrusion, recomputes, saves, reopens and exports STEP. | Version the CAD integration separately from the training adapter. Requalify it on a FreeCAD or schema change. |
| Validator | Measures a single valid solid, envelope, four cylindrical faces, plate geometry, two rib regions and volume in both reopened CAD and STEP. | Run the receiving analyst's checks before admitting a package to analysis. A same-kernel round trip cannot establish cross-vendor interoperability. |
| Accountable role | The only successful tool outcome is `PREVIEW_ONLY`. | A separate authorised action may register a new KAM revision in the design SSOT. A subsequent CEP needs its own contract, TCI bindings, receipt and evidence. |

The historical CLDB may index attempts, rejected previews and their reasons. Design authority stays in the source system. The analytical model and its prior conclusions require a fresh applicability review. No database or publication is updated here.

## Check the skill profile

The [preview profile](skill-profile.json) binds the source, tool definition, adapter, CAD implementation and tests to exact file digests. The [WD08 schema](../../../../System-of-Systems/Lifecycle-Architecture/preview-skill-0.1.schema.json) fixes the effect to `PREVIEW_ONLY`. The [model-facing interface](tool.json) exposes just the operation arguments. The trusted selection never comes from those arguments.

With Python 3.11+ and the `jsonschema` package supporting Draft 2020-12, run `python -B check_profile.py` from this directory. The [five checks](check_profile.py) validate the declared profile, reject broader permissions and substituted inputs, distinguish scripted runs from model-backed declarations and check both recorded tool calls. This is an offline consistency check. It does not authenticate the distribution or run at every call.

| Part 6 requirement | Evidence in this example | Limit |
| --- | --- | --- |
| ES-01 to ES-03 | Selection mismatch, closed argument list, digest check and execution in a temporary copy | The host identity and permissions are simulated. No live CAD session is controlled. |
| ES-04 | Both local rib regions, plate geometry, four bores, saved solids and STEP round trips | No independent solver or cross-vendor import |
| ES-05 | Six scripted dialogues include a missing density and a prohibited release. | No inference or evaluation of a trained model |
| ES-06 and ES-07 | The files show isolated preview inputs and results. | Operational journals, delegated decisions and a training campaign remain outside this pilot. |

## Reproduce the CAD actions

Run these commands from this demonstrator directory. Use an isolated working copy and a Python 3.9+ interpreter that can import `FreeCAD`, `Part` and `Sketcher`. The following Linux commands match the tested environment. Adapt the interpreter and module path to your own installation. The viewer runs independently of this setup.

```sh
export PYTHONPATH=/usr/lib/freecad-python3/lib
/usr/bin/python3 -B -m unittest -v test_pilot
/usr/bin/python3 -B skill.py --selection A --call '{"revision":"DEMO-2150-CAD-01@01","rib":"A","from_mm":"3.00","to_mm":"2.70"}'
/usr/bin/python3 -B pilot.py --out "$(mktemp -d)/replay"
```

The example call runs FreeCAD on a temporary copy, returns a JSON result and disposes of that copy. It compares the edited geometry with the original geometry from the same pinned copy. The fixture digest comes from a locally pinned report. It provides reproducibility without authenticating the source. Omit `--selection` to obtain `ASK_RIB`, or supply `--selection B` with the same model arguments to obtain `HOLD_SELECTION_MISMATCH`. A held or blocked call exits with code 2. A trusted host would own the selection and pinned digest. This command-line harness simulates that boundary. It offers no OS-level isolation or authenticated user identity.

The last command builds a complete set in a new temporary directory outside the checkout. The adapter refuses existing destinations. Compare geometric results with [results.json](results.json). Native and STEP file bytes may change with timestamps, platform and software version. Digests identify this particular run. The [file inventory](SHA256SUMS.txt) is unsigned. The 0.00001 mm and 0.0001 mm³ thresholds are numerical test tolerances only.

[The 14 tests](test_pilot.py) cover valid edits, target swaps, missing and conflicting selection, stale input, revision mismatch, dimensions, unsupported actions, unexpected arguments, duplicate keys and a deliberately enlarged bore. They also check the six payload digests, reopen all three CAD models, compare the stored STEP geometry with fresh exports, reproduce the six conversations and compare the offline viewer byte for byte. [examples.py](examples.py) recreates the two tool responses with real temporary previews and checks the illustrative dialogues and schema. [view.py](view.py) verifies the viewer using [the stored tessellations](meshes.json) and recorded results. Both checks leave the committed examples untouched. The viewer comparison can run with standard Python alone.

## When to train

SFT describes supervised learning from examples. LoRA limits the trainable parameters to adapters. QLoRA trains adapters on a frozen quantised model to reduce training memory. A LoRA adapter and a FreeCAD software adapter solve different problems.

1. Collect authorised, reviewed episodes with the user request, host state, clarification, proposed operation, tool observations, final geometry check and specialist disposition. Redact restricted content. A rejected action may teach when to abstain. Do not copy the failed action as the target.
2. Keep the same base model, tool schema, retrieval, test conditions and validation gates. Compare the untuned baseline with supervised LoRA. If memory is limiting, test QLoRA and include a matched quantised baseline.
3. Separate whole CAD families, revisions, near duplicates and retries across training and evaluation. This single fixture and its six scripted examples are development material. They cannot establish generalisation or yield an accuracy estimate.
4. Measure correct geometry on eligible requests, unauthorised proposals before the gate, wrong changes after the gate, appropriate questions, unnecessary holds, review time and peak memory. A correct refusal and a successful edit are separate outcomes.
5. Freeze the model, training adapter, tool contract, FreeCAD version, work instruction and test suite independently. Roll back changes if earlier tasks regress. Any write to an engineering baseline needs a separately governed workflow.

The JSONL uses messages, tool calls and tools for illustration. Review the chat template, tool formatting and loss mask for the chosen model. No training was run and no performance advantage is claimed.

[FreeCAD geometry guidance](https://github.com/FreeCAD/FreeCAD/blob/main/contrib/guidelines/documents-and-geometry.md) · [SFT tool calls](https://huggingface.co/docs/trl/sft_trainer) · [Quantised adapter training](https://huggingface.co/docs/transformers/en/quantization/finetune)
