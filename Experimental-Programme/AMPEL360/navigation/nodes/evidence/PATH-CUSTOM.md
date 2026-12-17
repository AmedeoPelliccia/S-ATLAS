[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/output/load_path_trace.json)

# Percorso dei carichi · CUSTOM

`AMPEL360/PATH-CUSTOM`

I carichi passano alla traversa del pavimento. La NHA è l’assieme di installazione.

| Ruolo | ID | Rev. | Occorrenza |
| --- | --- | --- | --- |
| Supporto | SUP-L | 01 | PACK-01-SUPPORT-B |
| NHA | ASSY-2150-02 | 01 | PACK-01-INSTALL-B |
| Destinatario | XBM-5300-02 | 01 | FLOOR-01-XBEAM-B |

### Testo nel DM

The support transfers the cooling pack loads to the cabin floor crossbeam.

XPath `./content/description/levelledPara[1]/para[position() >= 3]`

## In uscita

- Qui → si basa su → [Catalogo delle occorrenze · CUSTOM](SIM-CAT-B.md) · `SIM-CAT-B`
- Qui → si basa su → [Assieme superiore · CUSTOM](SIM-PLM-2150-B.md) · `SIM-PLM-2150-B`
- Qui → si basa su → [Destinatario dei carichi · CUSTOM](SIM-STRESS-2150-B.md) · `SIM-STRESS-2150-B`
- Qui → applica → [Quando il DM può indicare la NHA](SAT-X21-NHA-001.md) · `SAT-X21-NHA-001`
- Qui → raggiunge → [XBM-5300-02 · CUSTOM](XBM-5300-02.md) · `XBM-5300-02`
- Qui → richiama → [CUSTOM · STACK-L · PASS](../event/X21-010.md) · `X21-010`
- Qui → richiama → [CUSTOM · Decisione su STACK-L](../event/X21-013.md) · `X21-013`

## In ingresso

- [CUSTOM · Richiesta di bozza alla CSDB](../event/X21-014.md) → specifica → Qui · `X21-014`
- [Supporto del pack · CUSTOM · 000-02](../dm/DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-02_EN-US.md) → documenta → Qui · `DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-02_EN-US`
