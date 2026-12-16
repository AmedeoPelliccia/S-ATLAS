[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/sources/dynamics.json)

# Modello dinamico a due gradi di libertà

`AMPEL360/VIB-2DOF-21-50`

Pack da 20 kg · Sensore FLOOR-P01-Z.

La simulazione combina i parametri del supporto e quelli del pavimento. Le risposte sono calcolate a regime per singole frequenze.

## In uscita

- Qui → modella → [ECS integrato](../sns/SNS-21-90.md) · `SNS-21-90`

## In ingresso

- [Risposta in frequenza · STD · STACK-L](VIB-STD-STACK-L.md) → usa → Qui · `VIB-STD-STACK-L`
- [Risposta in frequenza · STD · STACK-I](VIB-STD-STACK-I.md) → usa → Qui · `VIB-STD-STACK-I`
- [Risposta in frequenza · CUSTOM · STACK-L](VIB-CUSTOM-STACK-L.md) → usa → Qui · `VIB-CUSTOM-STACK-L`
- [Risposta in frequenza · CUSTOM · STACK-I](VIB-CUSTOM-STACK-I.md) → usa → Qui · `VIB-CUSTOM-STACK-I`
- [Verifica della vibrazione](../doc/COMFORT.md) → descrive → Qui · `COMFORT`
