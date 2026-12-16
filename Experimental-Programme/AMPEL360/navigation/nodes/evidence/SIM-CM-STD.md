[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/sources/disposition_STD.json)

# Decisione di configurazione · STACK-I

`AMPEL360/SIM-CM-STD`

L’autorità simulata autorizza esclusivamente la preparazione della bozza.

Emittente `SIMULATED_CONFIGURATION_AUTHORITY`. Mandato `AUTHORISE_DRAFT_ONLY`. Pubblicazione disabilitata.

## In uscita

- Qui → seleziona → [STACK-I · Staffa 682](STACK-I.md) · `STACK-I`
- Qui → respinge → [STACK-L · Staffa 597](STACK-L.md) · `STACK-L`

## In ingresso

- [STD · Decisione su STACK-I](../event/X21-005.md) → registra → Qui · `X21-005`
- [STD · Richiesta di bozza alla CSDB](../event/X21-006.md) → attua → Qui · `X21-006`
