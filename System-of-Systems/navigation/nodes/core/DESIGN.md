[System of Systems](../../README.md) · [Source](../../core.json)

# Product definition

`core/DESIGN`

The design model identifies components, installed occurrences and assembly relationships.

The functional classification and the bill of materials may intersect at several points. Keep separate references for the function, drawing, occurrence and revision. An assembly relationship alone does not establish a load path. Maintenance engineers and technical authors use the same occurrence in E1 to review tool access and draft the task and illustration.

## Outgoing relationships

- This node → provides inputs to → [Engineering analysis](ANALYSIS.md) · `ANALYSIS`
- This node → specifies the product for → [Production](PRODUCTION.md) · `PRODUCTION`
- This node → provides E1 task and illustration sources for → [Publications and training](PUB.md) · `PUB`

## Incoming relationships

- [Authoritative sources](SSOT.md) → identifies → This node · `SSOT`
- [Requirement](REQ.md) → guides → This node · `REQ`
