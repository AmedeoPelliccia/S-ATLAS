[System of Systems](../../README.md) · [Fonte](../../core.json)

# Data Module Code

`core/DMC`

Il DMC identifica un modulo informativo S1000D. La revisione e la lingua selezionano una sua istanza.

### Leggere un indirizzo

Il codice comprende l’identificazione del modello, la differenziazione, il segmento di sistema, assieme e disassemblaggio, il tipo di informazione con la sua variante e il codice di ubicazione.

L’identificatore della versione conserva separatamente numero di edizione, in-work e lingua con paese. L’applicabilità si verifica sui record pertinenti. Requisiti, analisi, alternative e decisioni mantengono gli identificativi delle proprie fonti.

## In uscita

- Qui → identifica nella → [CSDB](CSDB.md) · `CSDB`

## In ingresso

- [S1000D](S1000D.md) → identifica i moduli → Qui · `S1000D`
- [SNS](SNS.md) → contribuisce al codice → Qui · `SNS`
