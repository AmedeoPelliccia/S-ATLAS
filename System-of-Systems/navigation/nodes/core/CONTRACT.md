[System of Systems](../../README.md) · [Source](../../core.json)

# Exchange contract

`core/CONTRACT`

The source and recipient agree which identities, units, conditions and relationships the handoff must preserve.

### Repeatable test

Use a valid reference case, a deliberate error and an independent control that must remain unchanged. Record the tool versions, data received, outcome and rationale. Correct syntax alone cannot establish that the information has retained its meaning.

## Outgoing relationships

- This node → requires → [Evidence](EVIDENCE.md) · `EVIDENCE`
- This node → checks → [Digital thread](THREAD.md) · `THREAD`
- This node → defines the requirements for → [Contract Exchange Package](CEP.md) · `CEP`

## Incoming relationships

- [S-ATLAS](S-ATLAS.md) → defines handoffs through → This node · `S-ATLAS`
- [Programme profile](PROFILE.md) → tailors → This node · `PROFILE`
- [Navigation contract](../doc/INTERFACE.md) → describes → This node · `INTERFACE`
- [Lifecycle modules and APIs](../doc/WD08-API.md) → scopes each operation through → This node · `WD08-API`
