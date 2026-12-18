[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../docs/Lifecycle_Epochs.md)

# LC-K · Fleet operations and maintenance

`AMPEL360/LC-K`

E3 · Aircraft in service and its digital twin

Record entry into service (EIS) when the operator's defined event occurs. Track flight hours and cycles, defects, inspections, maintenance, repair and overhaul (MRO), installed parts and actual retrofit embodiment. Keep the as-maintained configuration by aircraft and date.

Use the delivery manifest as the starting point for the aircraft's in-service publications. Keep it intact as later issues take effect. Update maintenance data, technical publications and the twin against the effective installation history. Preserve observation times, estimates, data gaps and unresolved differences.

## Outgoing relationships

- This node → provides evidence for → [LC-L · Continuing airworthiness](LC-L.md) · `LC-L`
- This node → provides evidence for → [LC-O · Phase-out and decommissioning](LC-O.md) · `LC-O`

## Incoming relationships

- [E3 · Aircraft in service and its digital twin](../epoch/E3.md) → includes → This node · `E3`
- [LC-J · Serial production and delivery](LC-J.md) → provides evidence for → This node · `LC-J`
- [LC-M · Configuration and change management](LC-M.md) → provides evidence for → This node · `LC-M`
- [LC-P · Component recovery and reuse](LC-P.md) → provides evidence for → This node · `LC-P`
