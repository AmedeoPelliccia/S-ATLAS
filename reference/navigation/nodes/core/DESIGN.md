[System of Systems](../../README.md) · [Source](../../core.json)

# Product definition

`core/DESIGN`

The design model identifies components, installed occurrences and assembly relationships.

The functional classification and the bill of materials may intersect at several points. Keep separate references for the function, drawing, occurrence and revision. An assembly relationship alone does not establish a load path.

## Outgoing relationships

- This node → provides inputs to → [Engineering analysis](ANALYSIS.md) · `ANALYSIS`
- This node → specifies the product for → [Production](PRODUCTION.md) · `PRODUCTION`

## Incoming relationships

- [Authoritative sources](SSOT.md) → identifies → This node · `SSOT`
- [Requirement](REQ.md) → guides → This node · `REQ`
