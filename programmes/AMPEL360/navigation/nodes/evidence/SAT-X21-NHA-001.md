[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/checks/verification.json)

# When the DM can name the NHA as the load receiver

`AMPEL360/SAT-X21-NHA-001`

The next higher assembly and the load receiver must be the same occurrence in the applicable configuration.

Compare the identifier, revision and occurrence of both targets. If the targets differ, the DM names the receiver documented in the load analysis.

### CUSTOM negative control

**REJECT** · The support transfers the cooling pack loads to the next higher assembly (NHA).

**Expected wording** · The support transfers the cooling pack loads to the cabin floor crossbeam.

## Incoming relationships

- [X21 contract · 0.2.0](../doc/X21.md) → applies → This node · `X21`
- [Load path · STD](PATH-STD.md) → applies → This node · `PATH-STD`
- [Load path · CUSTOM](PATH-CUSTOM.md) → applies → This node · `PATH-CUSTOM`
