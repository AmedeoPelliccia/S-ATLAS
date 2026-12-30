[System of Systems](../../README.md) · [Source](../../core.json)

# Data Module Code

`core/DMC`

The DMC identifies an S1000D Data Module. The revision and language select a particular instance.

### Reading a Data Module address

The code includes the model identification code, system difference code, system breakdown, assembly code, disassembly code and variant, information code and variant, and item location code.

The version identifier records the issue number, in-work number, language and country separately. Check applicability against the relevant records. Requirements, analyses, alternatives and decisions retain their source identifiers.

## Outgoing relationships

- This node → identifies a module in → [CSDB](CSDB.md) · `CSDB`

## Incoming relationships

- [S1000D](S1000D.md) → identifies modules using → This node · `S1000D`
- [SNS](SNS.md) → forms part of → This node · `SNS`
