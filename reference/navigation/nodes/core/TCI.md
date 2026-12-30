[System of Systems](../../README.md) · [Source](../../core.json)

# Transference Configuration Item

`core/TCI`

Which asset revision and representation were selected for this transfer?

A TCI binds one KAMC to one CEPC. The configuration register assigns its Transference Configuration Number (TCN). Keep the revision, selected extract, permitted use and predecessor alongside the binding. A corrected selection requires a new package and linked bindings.

## Outgoing relationships

- This node → binds an asset to → [Contract Exchange Package](CEP.md) · `CEP`

## Incoming relationships

- [Knowledge Asset Module](KAM.md) → is selected through → This node · `KAM`
