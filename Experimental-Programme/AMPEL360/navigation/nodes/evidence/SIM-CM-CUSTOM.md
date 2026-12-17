[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/sources/disposition_CUSTOM.json)

# Configuration decision · STACK-L

`AMPEL360/SIM-CM-CUSTOM`

The simulated authority authorises preparation of the draft only.

Issuer `SIMULATED_CONFIGURATION_AUTHORITY`. Purpose `AUTHORISE_DRAFT_ONLY`. Publication is disabled.

## Outgoing relationships

- This node → selects → [STACK-L · Bracket 597](STACK-L.md) · `STACK-L`

## Incoming relationships

- [CUSTOM · Decision on STACK-L](../event/X21-013.md) → records → This node · `X21-013`
- [CUSTOM · Draft request to the CSDB](../event/X21-014.md) → implements → This node · `X21-014`
