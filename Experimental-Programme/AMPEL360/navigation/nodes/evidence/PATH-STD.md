[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/output/load_path_trace.json)

# Percorso dei carichi · STD

`AMPEL360/PATH-STD`

Il telaio è sia NHA sia destinatario dei carichi.

| Ruolo | ID | Rev. | Occorrenza |
| --- | --- | --- | --- |
| Supporto | SUP-I | 01 | PACK-01-SUPPORT-A |
| NHA | FRM-2150-01 | 01 | PACK-01-FRAME-A |
| Destinatario | FRM-2150-01 | 01 | PACK-01-FRAME-A |

### Testo nel DM

The cooling pack mounting frame is the next higher assembly (NHA) of the support.

The support transfers the cooling pack loads to the NHA.

XPath `./content/description/levelledPara[1]/para[position() >= 3]`

## In uscita

- Qui → si basa su → [Catalogo delle occorrenze · STD](SIM-CAT-A.md) · `SIM-CAT-A`
- Qui → si basa su → [Assieme superiore · STD](SIM-PLM-2150-A.md) · `SIM-PLM-2150-A`
- Qui → si basa su → [Destinatario dei carichi · STD](SIM-STRESS-2150-A.md) · `SIM-STRESS-2150-A`
- Qui → applica → [Quando il DM può indicare la NHA](SAT-X21-NHA-001.md) · `SAT-X21-NHA-001`
- Qui → raggiunge → [FRM-2150-01 · STD](FRM-2150-01.md) · `FRM-2150-01`
- Qui → richiama → [STD · STACK-I · PASS](../event/X21-003.md) · `X21-003`
- Qui → richiama → [STD · Decisione su STACK-I](../event/X21-005.md) · `X21-005`

## In ingresso

- [STD · Richiesta di bozza alla CSDB](../event/X21-006.md) → specifica → Qui · `X21-006`
- [Supporto del pack · STD · 000-02](../dm/DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-02_EN-US.md) → documenta → Qui · `DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-02_EN-US`
