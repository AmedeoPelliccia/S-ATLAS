[System of Systems](../../README.md) · [Source](../../core.json)

# Authorised decision

`core/DECISION`

Only the competent authority can ratify a configuration or authorise a release.

The authority may accept, reject or defer a proposal. The disposition must identify the accepted evidence, conditions and accountable parties. Product release and publication release require separate authorisations.

## Outgoing relationships

- This node → triggers a review of → [Publications and training](PUB.md) · `PUB`
- This node → records a transition in → [Identity and configuration](IDENTITY.md) · `IDENTITY`
- This node → requires a comparison of → [Sustainability](SUSTAIN.md) · `SUSTAIN`

## Incoming relationships

- [Compliance](COMPLIANCE.md) → submits findings for → This node · `COMPLIANCE`
- [Reactivation](REVIEW.md) → proposes → This node · `REVIEW`
- [Verifiable journals](JOURNAL.md) → preserves the signed record of → This node · `JOURNAL`
