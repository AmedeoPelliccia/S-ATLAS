[System of Systems](../../README.md) · [Source](../../core.json)

# Identity and configuration

`core/IDENTITY`

The system history links ratified configurations. The assessment history also retains rejected alternatives.

To reconstruct a transition, record the previous and new configurations, the reason for the change, the evidence, the authorising body, the date and the scope of applicability. A new analysis can change our understanding of the product without changing its configuration.

## Outgoing relationships

- This node → preserves the history for → [AGES](AGES.md) · `AGES`

## Incoming relationships

- [Digital thread](THREAD.md) → preserves → This node · `THREAD`
- [Authorised decision](DECISION.md) → records a transition in → This node · `DECISION`
