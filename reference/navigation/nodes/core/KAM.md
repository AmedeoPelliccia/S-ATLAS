[System of Systems](../../README.md) · [Source](../../core.json)

# Knowledge Asset Module

`core/KAM`

Which source owns the fact, and at which revision?

A KAM is the smallest unit of knowledge that a programme can identify, revise and govern independently. Its KAMC stays stable across revisions. Record the source owner, revision and authorised scope. A CAD model and a STEP export of it can represent the same KAM. A separately governed exporter can have its own KAM.

## Outgoing relationships

- This node → is selected through → [Transference Configuration Item](TCI.md) · `TCI`

## Incoming relationships

- [Technical specification · WD05](../doc/WD05.md) → defines → This node · `WD05`
- [Authoritative sources](SSOT.md) → controls the revision of → This node · `SSOT`
