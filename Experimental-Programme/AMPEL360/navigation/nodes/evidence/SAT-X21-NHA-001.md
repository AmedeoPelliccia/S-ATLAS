[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/checks/verification.json)

# Quando il DM può indicare la NHA

`AMPEL360/SAT-X21-NHA-001`

L’assieme superiore e il destinatario dei carichi devono coincidere nella stessa configurazione.

Si confrontano identificatore, revisione e occorrenza delle due destinazioni. Se divergono, il DM nomina il destinatario documentato dall’analisi dei carichi.

### Controllo negativo CUSTOM

**REJECT** · The support transfers the cooling pack loads to the next higher assembly (NHA).

**Testo atteso** · The support transfers the cooling pack loads to the cabin floor crossbeam.

## In ingresso

- [Contratto X21 · 0.2.0](../doc/X21.md) → applica → Qui · `X21`
- [Percorso dei carichi · STD](PATH-STD.md) → applica → Qui · `PATH-STD`
- [Percorso dei carichi · CUSTOM](PATH-CUSTOM.md) → applica → Qui · `PATH-CUSTOM`
