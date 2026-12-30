[System of Systems](../../README.md) · [Source](../../core.json)

# Authoritative sources

`core/SSOT`

Every fact must be traceable to its authoritative source and the applicable revision.

Requirements, product structure, calculations and publications may have different owners. To resolve discrepancies, link the identity of each object to its source, revision and conditions of validity.

## Outgoing relationships

- This node → supplies facts to → [S-ATLAS](S-ATLAS.md) · `S-ATLAS`
- This node → governs → [Requirement](REQ.md) · `REQ`
- This node → identifies → [Product definition](DESIGN.md) · `DESIGN`
- This node → controls the revision of → [Knowledge Asset Module](KAM.md) · `KAM`

## Incoming relationships

- [Programme profile](PROFILE.md) → designates → This node · `PROFILE`
- [Lifecycle Database List](../doc/LDBL.md) → identifies the owner of each fact in → This node · `LDBL`
