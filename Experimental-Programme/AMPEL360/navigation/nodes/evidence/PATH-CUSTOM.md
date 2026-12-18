[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/output/load_path_trace.json)

# Load path · CUSTOM

`AMPEL360/PATH-CUSTOM`

The cabin floor crossbeam receives the loads. The cooling pack installation assembly is the NHA.

| Role | ID | Rev. | Occurrence |
| --- | --- | --- | --- |
| Support | SUP-L | 01 | PACK-01-SUPPORT-B |
| NHA | ASSY-2150-02 | 01 | PACK-01-INSTALL-B |
| Load receiver | XBM-5300-02 | 01 | FLOOR-01-XBEAM-B |

### Wording in the DM

The support transfers the cooling pack loads to the cabin floor crossbeam.

XPath `./content/description/levelledPara[1]/para[position() >= 3]`

## Outgoing relationships

- This node → relies on → [Occurrence catalogue · CUSTOM](SIM-CAT-B.md) · `SIM-CAT-B`
- This node → relies on → [Next higher assembly · CUSTOM](SIM-PLM-2150-B.md) · `SIM-PLM-2150-B`
- This node → relies on → [Load receiver · CUSTOM](SIM-STRESS-2150-B.md) · `SIM-STRESS-2150-B`
- This node → applies → [When the DM can name the NHA as the load receiver](SAT-X21-NHA-001.md) · `SAT-X21-NHA-001`
- This node → reaches → [XBM-5300-02 · CUSTOM](XBM-5300-02.md) · `XBM-5300-02`
- This node → references → [CUSTOM · STACK-L · PASS](../event/X21-010.md) · `X21-010`
- This node → references → [CUSTOM · Decision on STACK-L](../event/X21-013.md) · `X21-013`

## Incoming relationships

- [CUSTOM · Draft request to the CSDB](../event/X21-014.md) → specifies → This node · `X21-014`
- [Cooling pack support · CUSTOM · 000-02](../dm/DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-02_EN-US.md) → documents → This node · `DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-02_EN-US`
- [MSN 004 · CUSTOM documentation checks](../review/DOC-2150-004.md) → checks the receiver against → This node · `DOC-2150-004`
