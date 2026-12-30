[System of Systems](../../README.md) · [Source](../../core.json)

# Requirement

`core/REQ`

A threshold is meaningful only if its units, measurement conditions and scope are defined.

Record the affected function, required value, criterion, verification method, owner and applicability. If the requirement changes, keep the revised requirement distinct from the physical response recorded earlier.

## Outgoing relationships

- This node → guides → [Product definition](DESIGN.md) · `DESIGN`
- This node → defines the criterion for → [Verification and validation](VV.md) · `VV`

## Incoming relationships

- [Digital thread](THREAD.md) → starts with → This node · `THREAD`
- [Authoritative sources](SSOT.md) → governs → This node · `SSOT`
