# S-ATLAS X21 | Which assembly receives the load?

[AMPEL360](../../README.md) is Amedeo Pelliccia’s personal implementation of S-ATLAS. This demonstrator belongs to that implementation.

**Exchange profile 0.2.0 · SNS 21-50 · 16 December 2026 · Synthetic data and unverified drafts**

A sentence in a cooling pack description passed the S1000D Issue 6 XML schema and the structural business rules we tested. It still named the wrong assembly. This example follows the sentence back to the product structure and the load path to show how the error was caught.

[Explore the Italian viewer offline](X21_NHA.html) · [Read the exchange contract](CONTRACT.md) · [Inspect the evidence](output/load_path_trace.json) · [Check the results](checks/verification.json)

## Two aircraft configurations, two descriptions

The **next higher assembly (NHA)** is the immediate parent of the support in the selected product structure. Only a separate structural engineering record identifies the first receiver of the loads. Both records must resolve to the same installed occurrence before the author can call the receiver the NHA.

| Evidence | STD · MSN 001–003 | CUSTOM · MSN 004–005 |
| --- | --- | --- |
| Selected bracket and support | 682 and SUP-I | 597 and SUP-L |
| Parent assembly | [Cooling pack mounting frame](sources/plm_STD.json) | [Cooling pack installation assembly](sources/plm_CUSTOM.json) |
| First load receiver | [Cooling pack mounting frame](sources/stress_STD.json) | [Cabin floor crossbeam](sources/stress_CUSTOM.json) |
| Wording permitted by SAT-X21-NHA-001 | Define the NHA and refer to it | Name the crossbeam |
| Previous work version | [A, 000-01](output/csdb/history/DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-01_EN-US.XML) | [B, 000-01](output/csdb/history/DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-01_EN-US.XML) |
| Current work version | [A, 000-02](output/csdb/current/DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-02_EN-US.XML) | [B, 000-02](output/csdb/current/DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-02_EN-US.XML) |

**The deliberate error** was to assign the CUSTOM loads to the NHA. The [independent XML audit](checks/dm_mutations.json) rejected the sentence. The [source comparison](checks/verification.json) found that the engineering record required “the cabin floor crossbeam”. When evidence is incomplete, ambiguous or stale, the build stops for engineering review. Both load paths are synthetic inputs. The vibration calculation explains the choice of support, while structural engineering supplies the evidence for the wording.

## How AGES recovered an earlier rejection

Each candidate changes the bracket first, then its dependent support. The [comfort screen](COMFORT.md) imposes a ceiling of **0.250 m/s²** at each of 31 discrete frequencies. Peaks include a 10% excitation allowance. The decision policy minimises bracket mass among feasible candidates.

| Series | Stack / G1 | Peak m/s² | Margin m/s² | Decision |
| --- | --- | ---: | ---: | --- |
| STD | L / 597 | 0.388123 | −0.138123 | Rejected at 16 of 31 tones. Retained in the CLDB. |
| STD | I / 682 | 0.157451 | +0.092549 | Sole feasible choice. Draft A. |
| CUSTOM | L / 597 | 0.201951 | +0.048049 | Re-evaluated. Lightest feasible bracket. Draft B. |
| CUSTOM | I / 682 | 0.046106 | +0.203894 | Feasible reserve with greater vibration margin. |

The custom aircraft already have a different cabin damping treatment by assumption. Only the equivalent floor damping changes in the physical model. The same proposal remains rejected on STD and selected on CUSTOM. The 6.942 g difference covers the bracket alone. Installed mass, support hardware, treatment costs and energy savings remain unassessed.

The [Italian dossier for X21 0.1.0](S-ATLAS_X21_v0.1.0.md) describes the original comparison and its eight XML instances. Version 0.2.0 adds two revised descriptions and preserves all eight earlier files. Use the current reports below for the NHA rule and its validation.

## Follow one statement through the exchange

1. Start with the [four assessments](output/trace.csv). Each refers to 31 [calculated responses](output/engineering/) and one of the 15 events in the [journal](output/events.jsonl).
2. Open the [SQLite projection](output/cldb.sqlite) read-only. The first [query](queries.sql) joins each MSN to the two engineering sources, the wording decision and the current XML. Other queries show the original rejection and its reactivation.
3. Use the [load path trace](output/load_path_trace.json) to find the request, receipt, source revisions, paragraph location and hashes for each work version. The [CSDB index](output/csdb/index.json) identifies the three descriptive modules applicable to each serial.
4. Compare the [current XML](output/csdb/current/) with [the history](output/csdb/history/). The two 21-90 modules, common 21-20 description and both applicability tables retain their previous bytes.

## Run the checks

Use a fresh extraction and preserve the original file bytes, including line endings. The reference run used CPython 3.13.2, SQLite 3.45.3 with JSON support and jsonschema 4.25.1. Run the following in the directory containing this guide. The [requirements](requirements.txt) also include lxml for the optional schema screen.

~~~sh
python -m pip install -r requirements.txt
python verify.py
~~~

The [recorded run](checks/verification.json) passed **102 checks**.

| Test group | Count | Example |
| --- | ---: | --- |
| [Exchange and replay](checks/contract.json) | 50 | Reject a stale authority record. |
| [Relations and scope](checks/load_path.json) | 37 | Stop when the structural source has no receiver, even after renewing the source hashes. |
| [XML mutations](checks/dm_mutations.json) | 15 | Detect a false claim about the NHA on CUSTOM. |

[verify.py](verify.py) reconstructs the snapshot in a temporary directory, checks the database schema and event rows, and compares the remaining snapshot files byte for byte. Platform differences in floating-point output can affect this exact comparison. It matches XML hashes to saved Issue 6 reports. Revalidation against external schemas requires the additional steps below.

To retain a new snapshot, choose an unused directory name. The builder refuses to overwrite an existing folder.

~~~sh
python exchange.py build trial
python verify.py trial
~~~

Run `python viewer.py` to regenerate the Italian viewer from the supplied `output/` directory and its associated checks.

### Optional offline validation against S1000D Issue 6

Replace `PATH_TO_ISSUE6` with a local directory containing the complete `xml_schema_flat/` folder and `DMC-S1000D-H-04-10-0301-00A-022A-D_001-00_EN-US.XML`. These official resources are excluded. The processor was tested with lxml 6.1.1. Use a new directory outside the CSDB for the deliberately incorrect example.

~~~sh
python check_s1000d.py output/csdb --resources PATH_TO_ISSUE6 --out trial-issue6.json
python test_dm.py output/csdb --export-false-nha negative-only
python check_s1000d.py negative-only --resources PATH_TO_ISSUE6 --out trial-negative.json
~~~

The [recorded Issue 6 screen](checks/issue6.json) covers seven current and three historical files. All ten passed XSD validation. Of 2,690 structural rule instances considered, 280 were outside the relevant context and 130 advisory checks were skipped. The 2,280 evaluated instances include XPath expressions that selected no nodes. No structural failure was detected. Thirteen advisory rules per file, the full project rules and technical and editorial reviews remain open. The [negative report](checks/false_nha_issue6.json) covers a separate file excluded from the CSDB.

## Evidence boundary

The [G1 extracts](sources/static.json) retain the original study and context IDs, response records, assessment keys and two CLDB 0.1.0 anchors. The local index is a separate projection. The experiment evaluates two previously enumerated designs. It does not repeat the 1,024-design search, substantiate an aircraft installation or test a live connector.

All changes, series, authority records and part numbers are simulated. The program performs a single local replay on request. The XML comprises unverified descriptive drafts and applicability tables. No maintenance procedure or publication release is authorised.

## Glossary

| Term | Meaning in this profile |
| --- | --- |
| SSOT | Single source of truth for a particular engineering object. Requirements, design, analysis and configuration decisions each have an owner. |
| AGES | Artificial General Evolutive System. A deterministic rule retrieves an earlier rejection for contextual re-evaluation. |
| CLDB | Common Latent Database. A rebuildable index of evidence and decisions with no approval authority. |
| CSDB | Common Source Data Base. The simulated editorial store owns draft XML identities, versions and receipts. |
| PLM / CM / V&V | Product lifecycle management, configuration management, verification and validation. |
| SNS / DM / DMC | Standard Numbering System, Data Module and Data Module Code. |
| ACT / PCT | Applicability cross-reference table and products cross-reference table. |
| MSN / RMS | Manufacturer serial number and root mean square. |
| XSD / BREX | XML Schema Definition and Business Rules Exchange. |
