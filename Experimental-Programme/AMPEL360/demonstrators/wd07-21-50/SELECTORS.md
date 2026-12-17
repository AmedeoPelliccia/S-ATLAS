# From signed payloads to L-BREX facts

**SAT-DP-024 · AMPEL360 21-50 · Selector catalogue 01 · Contract revision 01**

[Selector catalogue](selectors.json) · [Adapter](source07.py) · [Regression tests](test_source07.py)

The catalogue defines how to read a field. The [rule set](lbrex.json) defines the consequence for its intended use. The original signed WD05 verdict remains historical evidence.

## Source boundary

1. Copy regular evidence files into a private directory. Reject symlinks, junctions and special files. Verify the complete snapshot with the WD05 audit and an independently retained anchor.
2. Check the digest of the local selector catalogue against the trusted adapter. The digest covers the file's actual bytes, including white space and line endings. Protect the adapter independently.
3. Match the receipt and manifest on contract ID and revision. The catalogue covers 14 contract keys, 15 distinct deliveries and 16 receipt attempts. An empty list of domain selectors still requires the common identity, integrity and routing checks.
4. For each selected input resolve exactly one role, full KAMC, revision, TCN and representation in the verified manifest. Read the file, recompute its SHA-256 and match the internal KAMC and revision. Verify the envelope binding separately for a carried BH0002 disposition.
5. Extract domain facts and retain a provenance entry for each. The selected engineering data are JSON and CSV. The audit covers the STEP and Python bytes. The adapter does not interpret STEP geometry, load the exporter or parse S1000D XML.

The module reuses the archived snapshot, manifest, cryptographic verification and correction utilities. The 18 declarative source definitions contain 72 target fields. The new implementation derives the domain values directly from the selected bytes. Its tests independently compare every earlier WD06 key for all 16 receipts.

## Read one fact in reverse

Take `planned_lot` at EVT-2150-015. The current record reports the lot actually used in the simulation. The expected lot comes from a different event. To recover the distinction:

| Step | Retained reference |
| --- | --- |
| Identify the receiving task | `CTR-PRD-FAL-01@01` |
| Resolve the plan | The contract's `prior` entry names EVT-2150-013 and `CTR-MFG-PRD-01@01`. That event must precede the current event in signed append order. Both packages must carry identical TC0001 drawing bytes. |
| Select the source | `PLAN_PA0001` selects the material allocation PA0001 r01 from the earlier package. Look up `provenance.planned_lot` for the TCN ending in 48, full identifiers, representation digest and path. |
| Apply the declared transform | Read `/allocation`. Remove exactly one leading `Synthetic lot ` prefix, retaining `LOT-004`. A changed prefix stops extraction. |
| Recover the comparator | `part_lot` uses WT0002 r01 at the current TCN ending in 57. It reads `/lot` directly. |
| Review the boundary | A matching simulation lot says nothing about availability of qualified material. Inspection acceptance remains OPEN and conformity release is false. |

Each provenance entry identifies the original event, CEPC, KAMC, revision, TCN, file, digest, selector and path. Resolve the selector against the pinned catalogue to recover row filters, header order, units and transformations. A hypothetical change to a projected fact retains the base evidence reference. It does not change the source or acquire its signature.

## Allowed selectors

| Source | Semantics and stopping conditions |
| --- | --- |
| Route | Keyed by exact `contract@revision`. Each current input comes from that package. Only an explicit prior binding may resolve data from another package. Missing, mismatched and future references stop the projection. |
| JSON scalar | A slash followed by a single field name. No wildcard, expression, nested path or fallback. Duplicate keys, non-finite numbers and floating-point JSON tokens are rejected. Text must be non-empty with no surrounding white space. Booleans and integers are distinct. |
| Revision reference | Derive `shortCode@revision` only from a field that matched the complete, scoped KAMC and revision. The short form is local to this fixture. |
| CSV | Ordered, unique header and fixed row width and count. A `column` preserves all rows in order. A `uniform` field requires one identical value across rows. A `one` selector requires exactly one match, by literal equality or a declared non-empty filter. |
| Quantities | Preserve decimal strings exactly, including trailing zeros. This acceleration input accepts unsigned fixed-point values of up to nine integral and nine fractional digits. The catalogue associates `m/s2` with the acceleration headings and `Hz` with integer frequency. No rescaling, implicit conversion or rounding occurs. |
| Record set | Check the complete ordered source header, unique column names, row count and width. Resolve columns by declared name. Duplicate logical keys stop projection. |
| Missing inputs | A malformed, missing or ambiguous mandatory source invalidates the extraction. Stop before issuing a screening result. For validly projected data, a separate hypothetical removal of a fact exercises the rule engine's missing-evidence policy. |

## Prediction boundary

At EVT-2150-004, DB0001 r01 supplies the upper limit `0.250 m/s2`, the metric, the sensor and the 31 permitted frequencies. DD0001 r01 supplies four predictions keyed by interface and layout. The heading `upper_m_s2` identifies the predicted upper value. The adapter verifies each governing frequency against the permitted set. The signal is unweighted vertical acceleration **RMS at each tone**. The highest upper value across the modelled tones is not an instantaneous waveform peak.

A predicted value exceeding the limit can be legitimate input to verification. The saved screen and numerical value are preserved separately so the rule engine can compare them. No claim is made about measured acceleration, actual installation substantiation or certification.

## Revision and verification

Treat a change to any selector, prefix, cardinality, transformation or route as a candidate revision. Review the mapping and test existing positive, negative and unaffected records before updating the independently controlled profile. Never recompute the expected digest from an untrusted file at the start of a run.

Run `python -B -m unittest -v test_source07` from this directory. The negative selector tests operate on in-memory values after or outside the cryptographic audit. They do not modify signed evidence. A separate wrong-anchor test checks that verification stops before projection.
