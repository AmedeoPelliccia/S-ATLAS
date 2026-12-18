[System of Systems](../../README.md) · [Source](../../core.json)

# Publications and training

`core/PUB`

Each technical statement must remain traceable to the configuration, evidence and intended audience for which it is valid.

Authoring begins in E1 from controlled design sources. Review draft tasks with maintenance engineers. Before first flight, verify the documented Configuration Zero and instructions for the planned aircraft. Before each delivery, check the full set of applicable released issues for that aircraft and recipient.

## Outgoing relationships

- This node → may adopt → [S1000D](S1000D.md) · `S1000D`
- This node → supplies controlled issues for → [Aircraft documentation before first flight and each delivery](../doc/WD08-DOCS.md) · `WD08-DOCS`

## Incoming relationships

- [Digital thread](THREAD.md) → extends to → This node · `THREAD`
- [Authorised decision](DECISION.md) → triggers a review of → This node · `DECISION`
- [Product definition](DESIGN.md) → provides E1 task and illustration sources for → This node · `DESIGN`
