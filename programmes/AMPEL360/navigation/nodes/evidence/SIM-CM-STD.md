[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/sources/disposition_STD.json)

# Configuration decision · STACK-I

`AMPEL360/SIM-CM-STD`

The simulated authority authorises preparation of the draft only.

Issuer `SIMULATED_CONFIGURATION_AUTHORITY`. Purpose `AUTHORISE_DRAFT_ONLY`. Publication is disabled.

## Outgoing relationships

- This node → selects → [STACK-I · Bracket 682](STACK-I.md) · `STACK-I`
- This node → rejects → [STACK-L · Bracket 597](STACK-L.md) · `STACK-L`

## Incoming relationships

- [STD · Decision on STACK-I](../event/X21-005.md) → records → This node · `X21-005`
- [STD · Draft request to the CSDB](../event/X21-006.md) → implements → This node · `X21-006`
