[System of Systems](../../README.md) · [Source](../../core.json)

# Contract Exchange Package

`core/CEP`

What must this recipient receive for the agreed task?

The CEPC identifies a frozen delivery under one contract revision. Each TCI links an asset revision and its representations to that issue. A retry of the same bytes and bindings keeps the CEPC and TCNs and creates a new event. Preserve both the original hold and any later correction.

## Outgoing relationships

- This node → has delivery attempts recorded in → [Verifiable journals](JOURNAL.md) · `JOURNAL`

## Incoming relationships

- [Transference Configuration Item](TCI.md) → binds an asset to → This node · `TCI`
- [Exchange contract](CONTRACT.md) → defines the requirements for → This node · `CONTRACT`
