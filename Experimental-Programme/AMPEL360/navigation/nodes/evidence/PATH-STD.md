[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/output/load_path_trace.json)

# Load path · STD

`AMPEL360/PATH-STD`

The mounting frame is both the NHA and the load receiver.

| Role | ID | Rev. | Occurrence |
| --- | --- | --- | --- |
| Support | SUP-I | 01 | PACK-01-SUPPORT-A |
| NHA | FRM-2150-01 | 01 | PACK-01-FRAME-A |
| Load receiver | FRM-2150-01 | 01 | PACK-01-FRAME-A |

### Wording in the DM

The cooling pack mounting frame is the next higher assembly (NHA) of the support.

The support transfers the cooling pack loads to the NHA.

XPath `./content/description/levelledPara[1]/para[position() >= 3]`

## Outgoing relationships

- This node → relies on → [Occurrence catalogue · STD](SIM-CAT-A.md) · `SIM-CAT-A`
- This node → relies on → [Next higher assembly · STD](SIM-PLM-2150-A.md) · `SIM-PLM-2150-A`
- This node → relies on → [Load receiver · STD](SIM-STRESS-2150-A.md) · `SIM-STRESS-2150-A`
- This node → applies → [When the DM can name the NHA as the load receiver](SAT-X21-NHA-001.md) · `SAT-X21-NHA-001`
- This node → reaches → [FRM-2150-01 · STD](FRM-2150-01.md) · `FRM-2150-01`
- This node → references → [STD · STACK-I · PASS](../event/X21-003.md) · `X21-003`
- This node → references → [STD · Decision on STACK-I](../event/X21-005.md) · `X21-005`

## Incoming relationships

- [STD · Draft request to the CSDB](../event/X21-006.md) → specifies → This node · `X21-006`
- [Cooling pack support · STD · 000-02](../dm/DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-02_EN-US.md) → documents → This node · `DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-02_EN-US`
- [MSN 003 · STD documentation checks](../review/DOC-2150-003.md) → checks the receiver against → This node · `DOC-2150-003`
