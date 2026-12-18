[System of Systems](../../README.md) · [Source](../../../Lifecycle-Architecture/S-ATLAS_WD08_Lifecycle_Checker_Proposal.md)

# Lifecycle rules checker

`core/WD08-CHECKER`

WD08 proposal · Decide which checks need to run again after a policy change.

[Open the full document](../../../Lifecycle-Architecture/S-ATLAS_WD08_Lifecycle_Checker_Proposal.md)

## Outgoing relationships

- This node → builds on → [L-BREX 0.7 · Interpreter](../core/ENGINE07.md) · `ENGINE07`
- This node → can consult past evidence in → [CLDB](../core/CLDB.md) · `CLDB`

## Incoming relationships

- [WD08 · Design proposals](WD08.md) → outlines evaluation in → This node · `WD08`
- [Part 6 · Engineering intelligence and executable skills](WD08-SKILLS.md) → separates proposed actions from checks in → This node · `WD08-SKILLS`
- [Lifecycle modules and APIs](WD08-API.md) → defines the receiving tasks examined by → This node · `WD08-API`
