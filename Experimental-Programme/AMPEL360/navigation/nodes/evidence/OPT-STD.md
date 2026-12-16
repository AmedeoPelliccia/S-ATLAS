[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/sources/cabin_STD.json)

# STD · Interfaccia CAB-STD

`AMPEL360/OPT-STD`

CR-001 · Minima massa della staffa fra le alternative ammissibili.

Massa modale del pavimento 60 kg. Rigidezza 4e+06 N/m. Smorzamento 2200 N·s/m.

## In uscita

- Qui → eredita → [Verifica statica ereditata da G1](STATIC-G1-A.md) · `STATIC-G1-A`

## In ingresso

- [STD · Richiesta di modifica CR-001](../event/X21-001.md) → configura → Qui · `X21-001`
- [Risposta in frequenza · STD · STACK-L](VIB-STD-STACK-L.md) → simula → Qui · `VIB-STD-STACK-L`
- [Risposta in frequenza · STD · STACK-I](VIB-STD-STACK-I.md) → simula → Qui · `VIB-STD-STACK-I`
