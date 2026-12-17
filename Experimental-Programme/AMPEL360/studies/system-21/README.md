# S-ATLAS • 21 Environmental control

This first LC-A proposal, version 0.1.0 of 16 December 2026, assumes one PBS tree and one active configuration. The sample records are independent of any actual aircraft configuration.

## Using the dossier

1. Open the [Markdown dossier](S-ATLAS_21_ECS_v0.1.0.md) or the [PDF](S-ATLAS_21_ECS_v0.1.0.pdf). Page numbers refer to the PDF.
2. In `dossier.json`, select a record in `subsystems` by its `sns` value. Each entry in `links` records the risk ID, work environment, exchange, hypothesis to test and status. Look up `stage` in the `stages` dictionary to retrieve the common contract and its references. The references for each subsystem supplement the common ones. Look up each reference ID in `sources`.
3. The `owner` field identifies the proposed coordinator for the subsystem. The `exchange_keys` list names the attributes that the connectors must handle. The `p0` object proposes a DMRL entry. The test key names are local conventions.
4. To record a real result, copy `review-template.json` into a study environment, link it to one of the 70 handoff IDs and complete it using actual exchange files. Keep test data, design revisions and approval status separate.

## Repeating the checks

Run `python validate.py` from the extracted directory with Python 3.10 or later. The script reads both JSON files, checks coverage and exits with an error if any result differs from the expected outcome. See `test-results.txt` for the reference run.

For each SNS entry, the contract in `test.required` specifies an exact match on four keys in the corresponding `synthetic.json` record. The script changes the distinguishing field in one copy of the record and omits it from another. The change propagation test follows explicit links from CP-A. It checks five objects that require review and one independent control. The script does not convert units, perform aerothermodynamic calculations, import STEP files, validate XML or make compliance decisions. The extended scenarios remain proposals.

## Regenerating the report

Run `python render.py` in a working copy of this directory to regenerate the PDF, Markdown and test log. The renderer uses ReportLab 4.4.10 and the Calibri, Calibri Bold and Calibri Light fonts. Set `FONTDIR` to specify the font directory. The tables use the JSON records and the narrative comes from the print template. Check the page layout after any change.

## Working abbreviations

- RM, MBSE and ICD stand for requirements management, model-based systems engineering and interface control document.
- PDM, PLM and MES stand for product data management, product lifecycle management and manufacturing execution system.
- EBOM and MBOM refer to the engineering and manufacturing bills of materials. HIL means hardware-in-the-loop.
- V&V means verification and validation. CM means configuration management. ICA are the instructions for continued airworthiness.
- LSA means logistics support analysis. DMRL stands for Data Module Requirements List. P0 is a local planning level.
- CSDB and IETP stand for Common Source Data Base and Interactive Electronic Technical Publication.
- PBS denotes the product breakdown structure. TPuBS is the technical publications view. The DMC identifies a Data Module and the ICN identifies an information object such as an illustration.
- In the programme model a KNOT records a decision. A KNU is a linked unit of work or evidence.

The archive excludes the full text of standards and the repository’s design files. `SHA256.txt` identifies the files as supplied before any local changes.
