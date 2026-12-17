[System of Systems](../../README.md) · [Source](../../core.json)

# Verifiable journals

`core/JOURNAL`

What did the issuer send, what did the receiver decide and who had authority?

The issuer records each dispatch. The receiving journal records each attempt, including holds and retries. Check the SHA-256 of every delivered representation and the links to prior entries. Compare Merkle roots with an independently retained signed checkpoint.

A receiver can sign a hold. A separate authority signs the disposition within a defined scope. Verify identity, role, time and applicability before relying on either decision.

## Outgoing relationships

- This node → supplies evidence to → [CLDB](CLDB.md) · `CLDB`
- This node → preserves the signed record of → [Authorised decision](DECISION.md) · `DECISION`

## Incoming relationships

- [Contract Exchange Package](CEP.md) → has delivery attempts recorded in → This node · `CEP`
- [Programme decision points](SAT-DP.md) → sets programme controls for → This node · `SAT-DP`
