[System of Systems](../../README.md) · [Source](../../core.json)

# Digital thread

`core/THREAD`

Follow a change forwards to see its effects. Trace a statement backwards to find its source.

### Six questions for every interface

- Which functions and physical items are involved?
- What information does the recipient receive?
- Which editions and rules apply?
- Who produces, maintains and receives the data?
- Which links and conditions must survive the handoff?
- Which checks are automatic and who makes the decision?

## Outgoing relationships

- This node → starts with → [Requirement](REQ.md) · `REQ`
- This node → extends to → [Publications and training](PUB.md) · `PUB`
- This node → preserves → [Identity and configuration](IDENTITY.md) · `IDENTITY`
- This node → connects decisions across stages defined in → [Aircraft Products Lifecycle Model](../doc/APLM.md) · `APLM`

## Incoming relationships

- [S-ATLAS](S-ATLAS.md) → connects through → This node · `S-ATLAS`
- [Exchange contract](CONTRACT.md) → checks → This node · `CONTRACT`
- [Reference architecture](../doc/ARCHITECTURE.md) → describes → This node · `ARCHITECTURE`
