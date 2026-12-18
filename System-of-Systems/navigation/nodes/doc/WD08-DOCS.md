[System of Systems](../../README.md) · [Source](../../../Lifecycle-Architecture/Documentation_Readiness.md)

# Aircraft documentation before first flight and each delivery

`core/WD08-DOCS`

Start maintenance engineering and technical publications in E1. Distinguish the Configuration Zero check from the complete set required before every delivery.

[Open the full document](../../../Lifecycle-Architecture/Documentation_Readiness.md)

## Outgoing relationships

- This node → retrieves evidence from → [Lifecycle Database List](LDBL.md) · `LDBL`
- This node → is illustrated by → [First flight and delivery documentation tests](../core/WD08-DOCS-TEST.md) · `WD08-DOCS-TEST`
- This node → defines the two events checked by → [Documentation · FIRST_FLIGHT and DELIVERY](../core/WD08-DOC-RULES.md) · `WD08-DOC-RULES`

## Incoming relationships

- [Publications and training](../core/PUB.md) → supplies controlled issues for → This node · `PUB`
- [Lifecycle modules and APIs](WD08-API.md) → defines the event scope for → This node · `WD08-API`
