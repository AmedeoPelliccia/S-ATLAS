[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../docs/Lifecycle_Epochs.md)

# LC-J · Serial production and delivery

`AMPEL360/LC-J`

E2 · Physical aircraft and demonstration

Capture final assembly line (FAL) installation records, cabin completion, acceptance testing and the actual configuration of each aircraft. Resolve differences against the applicable released design, including authorised deviations. Keep individual airworthiness certification, customer acceptance and delivery as separately dated records.

**Publication intake at the FAL.** Send the authorised design and as-built evidence to the Common Source Data Base (CSDB) for review against the E1 drafts. Include the manufacturer serial number (MSN), installed part, occurrence and location, modification state, deviations, restrictions, source revisions and affected publications. A receipt leaves the release decision open.

**Before each delivery**, reconcile the complete documentation set against the final as-delivered configuration for that MSN. Check the required operating manuals and supplements, maintenance programme inputs, ICA, parts, wiring, repair and supplier data, conformity and aircraft records. Account for customer options, software and late changes. Record the basis for each exclusion.

For each applicable item, check the exact issue, effectivity, release evidence and recipient access. Hold delivery for that MSN if any required item is missing, obsolete, inapplicable, unreleased or inaccessible. Retain the checked manifest and decision separately from the handover receipt. Repeat the check for the next aircraft even if it shares a nominal configuration.

## Outgoing relationships

- This node → provides evidence for → [LC-K · Fleet operations and maintenance](LC-K.md) · `LC-K`
- This node → uses the DELIVERY example in → [21-50 · Documentation before flight and delivery](../doc/DOC-2150.md) · `DOC-2150`

## Incoming relationships

- [E2 · Physical aircraft and demonstration](../epoch/E2.md) → includes → This node · `E2`
- [LC-I · Supply chain and first article](LC-I.md) → provides evidence for → This node · `LC-I`
- [LC-M · Configuration and change management](LC-M.md) → provides evidence for → This node · `LC-M`
