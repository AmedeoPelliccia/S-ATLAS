[System of Systems](../../README.md) · [Source](../../core.json)

# Verification and validation

`core/VV`

To repeat a verification, record the requirement, model or test article, conditions, measurements and outcome.

Check that the criteria are met and confirm with system users that the result serves the intended purpose. Leave the conclusion open if the conditions are missing or cannot be compared.

## Outgoing relationships

- This node → documents → [Evidence](EVIDENCE.md) · `EVIDENCE`

## Incoming relationships

- [Production](PRODUCTION.md) → supplies the test article for → This node · `PRODUCTION`
- [Requirement](REQ.md) → defines the criterion for → This node · `REQ`
- [Engineering analysis](ANALYSIS.md) → provides responses for → This node · `ANALYSIS`
