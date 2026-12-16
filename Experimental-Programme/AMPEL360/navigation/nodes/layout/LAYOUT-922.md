[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 922 · G1

`AMPEL360/LAYOUT-922`

A dominata · B dominata · C sul fronte

### Geometria G1

`0101100111` da R01 a R10. Nervature presenti: R02, R04, R05, R08, R09, R10. Massa **162,861 g**. Indice di costo **176,233**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,46441898 | 0,08558102 | 92,51870 | 0 | — |
| B | Dominata | 0,46441898 | 0,18558102 | 92,51870 | 0 | — |
| C | Sul fronte | 0,53408183 | 0,01591817 | 106,39651 | 0 | — |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,1157571622283142 ; 1,15]`. Dominatori in A: 17. L’ultima geometria dominante è la 410. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `5dcd9809e9ef9dfcf846ea8e4c9e1d965b9a5b37b8fa4611defd106f7f383f5d`
- C · `a9193e5000fe776c5076bec2c23547b3305593388996959736cf850063dd7dbe`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 410 · G1](LAYOUT-410.md) · `LAYOUT-410`

## In ingresso

- [Scenario C · Carichi maggiorati del 15%](../scenario/SCENARIO-C.md) → include nel fronte → Qui · `SCENARIO-C`
- [Staffa 427 · G1](LAYOUT-427.md) → ha come ultimo dominatore → Qui · `LAYOUT-427`
- [Staffa 442 · G1](LAYOUT-442.md) → ha come ultimo dominatore → Qui · `LAYOUT-442`
- [Staffa 619 · G1](LAYOUT-619.md) → ha come ultimo dominatore → Qui · `LAYOUT-619`
- [Staffa 634 · G1](LAYOUT-634.md) → ha come ultimo dominatore → Qui · `LAYOUT-634`
- [Staffa 667 · G1](LAYOUT-667.md) → ha come ultimo dominatore → Qui · `LAYOUT-667`
- [Staffa 679 · G1](LAYOUT-679.md) → ha come ultimo dominatore → Qui · `LAYOUT-679`
- [Staffa 694 · G1](LAYOUT-694.md) → ha come ultimo dominatore → Qui · `LAYOUT-694`
- [Staffa 697 · G1](LAYOUT-697.md) → ha come ultimo dominatore → Qui · `LAYOUT-697`
- [Staffa 954 · G1](LAYOUT-954.md) → ha come ultimo dominatore → Qui · `LAYOUT-954`
