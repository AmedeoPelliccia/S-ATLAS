[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/sources/cabin_CUSTOM.json)

# CUSTOM · Interfaccia CAB-ISO

`AMPEL360/OPT-CUSTOM`

CR-002 · Minima massa della staffa fra le alternative ammissibili.

Massa modale del pavimento 60 kg. Rigidezza 4e+06 N/m. Smorzamento 11000 N·s/m.

## In uscita

- Qui → eredita → [Verifica statica ereditata da G1](STATIC-G1-A.md) · `STATIC-G1-A`

## In ingresso

- [CUSTOM · Richiesta di modifica CR-002](../event/X21-008.md) → configura → Qui · `X21-008`
- [Risposta in frequenza · CUSTOM · STACK-L](VIB-CUSTOM-STACK-L.md) → simula → Qui · `VIB-CUSTOM-STACK-L`
- [Risposta in frequenza · CUSTOM · STACK-I](VIB-CUSTOM-STACK-I.md) → simula → Qui · `VIB-CUSTOM-STACK-I`
