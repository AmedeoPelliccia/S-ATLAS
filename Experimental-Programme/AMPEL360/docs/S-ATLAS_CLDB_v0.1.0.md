[Indice dei rapporti](REPORTS.md) · [PDF originale](S-ATLAS_CLDB_v0.1.0.pdf)

# S-ATLAS / AGES · CLDB 0.1.0

**Schema ed esiti della validazione 21-50**  
SNS 21-50 / G1 · Studio sintetico · 16 dicembre 2026

## 01 · Risultato — Quando una scelta torna utile

La CLDB (Common Latent Database) conserva i collegamenti tra alternative, calcoli e motivi di una scelta. AGES li usa per proporre un riesame quando cambia il contesto.

### Esito della validazione · 50 controlli superati

Il nuovo motore ha ricostruito i tre fronti dell’esperimento `AGES-21-50-001`. I 3.072 esiti, incluse le ragioni di esclusione, coincidono con l’archivio. Due proposte attendono revisione. **Nessuna transizione di configurazione è stata ratificata.**

### Lo stesso insieme di 1.024 staffe, tre scenari

| Caso | Limite | Carichi | Ammesse | Pareto | Massa minima (ID / massa) |
|:---|---:|---:|---:|---:|---:|
| A | 0,550 mm | 100% | 107 | 19 | 597 / 155,689 g |
| B | 0,650 mm | 100% | 108 | 20 | 341 / 154,287 g |
| C | 0,550 mm | 115% | 38 | 5 | 869 / 159,318 g |

Il fronte di Pareto raccoglie le configurazioni ammissibili per le quali migliorare la massa richiede di peggiorare l’indice di costo, o viceversa. B e C sono due variazioni indipendenti di A.

### Due motivi per riaprire la valutazione

**B · Cambia la soglia. Si riusano le risposte fisiche.**

La 341 si sposta di 0,55579 mm. Prima superava il limite di 0,00579 mm. Con il limite ipotetico di 0,650 mm diventa la più leggera ammissibile. La soglia è variata per studiare la sensibilità del risultato.

**C · Cambiano i carichi. Si ricalcolano tutte le risposte.**

Con il 15% di carico in più, tutte le 19 soluzioni del vecchio fronte vengono escluse. Entrano cinque alternative prima dominate. La più leggera è la 869, con appena 0,00060 mm di margine nominale sullo spostamento.

### Perché la 869 era stata accantonata?

In A, ben 21 alternative erano migliori o equivalenti per entrambi gli obiettivi e migliori per almeno uno. Undici erano sul fronte. Con i nuovi carichi la 869 diventa la più leggera fra le 38 ammesse. La sua geometria è rimasta identica.

### Perché conservare anche gli esiti negativi

Se si fossero conservati solo i vincitori di A, la memoria non avrebbe potuto segnalare nessuna delle cinque soluzioni del nuovo fronte. La CLDB conserva i risultati precedenti insieme alle condizioni che li rendevano validi.

> Studio sintetico di un telaio piano. Costi e accessibilità sono ipotesi. La validazione riguarda lo schema e la riproducibilità numerica. Restano aperte le verifiche di fabbricabilità e idoneità al volo.

## 02 · Modello informativo — Quale dato cambia la decisione?

La configurazione del prodotto e la storia delle alternative procedono su due percorsi distinti. Una proposta di riesame può collegarli. Serve una decisione autorizzata per modificare il prodotto.

### Le dipendenze di una valutazione

```mermaid
flowchart TD
    G["Alternativa e geometria"] --> R["Risposta fisica"]
    C["Contesto fisico"] --> R
    R --> V["Valutazione"]
    A["Regola e popolazione"] --> V
```

| Oggetto | Contenuto | Dipende da |
|:---|:---|:---|
| Alternativa | ID e geometria | — |
| Contesto fisico | Carichi, modello, unità | — |
| Regola e popolazione | Vincoli, obiettivi e insieme | — |
| Risposta fisica | Risultato e impronta delle evidenze | Alternativa e contesto fisico |
| Valutazione | Esclusa, dominata o sul fronte di Pareto | Risposta fisica, regola e popolazione |

### Relazioni nello schema

| Oggetto | Relazione nello schema | Esempio verificato |
|:---|:---|:---|
| Evento | `change_event` lega nuova revisione, padre e ambito. | B e C derivano da A. Non sono revisioni di un aeromobile. |
| Geometria e risposta | `candidate` e `physical_context` identificano ogni `response`. | Due contesti fisici producono 2.048 risposte. B riusa quelle di A. |
| Regola e insieme | `assessment_rule` e `population` restano indipendenti. | A e C condividono la regola. D cambia solo la popolazione. |
| Valutazione | `assessment` riferisce la risposta e il gruppo di confronto. | `dominance` conserva le 7.672 relazioni di dominanza nei tre scenari. |
| Proposta | `proposal` e `subject` collegano il riesame alle alternative. | B propone un ingresso. C propone cinque ingressi e segnala 19 uscite. |
| Storia del prodotto | `disposition_ref` e `transition_ref` rinviano alle autorità esterne. | Le tabelle di configurazione, decisione e transizione sono vuote. |

### Confine tra CLDB e CSDB

La CLDB indicizza esperienze e rimandi ai dati controllati. La CSDB (Common Source Data Base) governa gli oggetti di pubblicazione. Il prototipo usa file locali e non scrive sui sistemi di ingegneria o pubblicazione.

## 03 · Riattivazione — Come AGES riapre una decisione

AGES significa Artificial General Evolutive System. Nella versione 0.1.0, l’autonomia copre l’elaborazione locale degli eventi fino alla proposta di riesame. La scansione parte su comando.

1. **Riconoscere il cambiamento**  
   Confronta ambito, applicabilità e revisione precedente. Una consegna duplicata dello stesso evento non genera un’altra proposta, anche se cambia l’identificativo del messaggio.
2. **Controllare le evidenze**  
   Verifica ruolo, fonti, impronte, unità e limiti delegati. Se un dato è ambiguo o manca, sospende la valutazione e registra la causa. Un evento estraneo resta fuori ambito.
3. **Decidere se riusare o ricalcolare**  
   Una modifica alla sola soglia conserva le risposte. Un fattore di carico nuovo entro il perimetro ammesso avvia il calcolo. Una revisione di materiale non registrata richiede invece una verifica.
4. **Confrontare di nuovo le alternative**  
   Applica i vincoli e ricostruisce le dominanze sull’intero insieme ammesso. A parità di entrambi gli obiettivi nessuna delle due soluzioni domina l’altra.
5. **Preparare il riesame**  
   Conserva i due giudizi. Se il fronte cambia, prepara una proposta per il ruolo di revisione. Se resta uguale, registra il motivo per cui non apre una proposta.

### Tre prove aggiuntive rispetto allo scenario A

| Variazione | Ammesse / fronte | Risposta osservata |
|:---|---:|:---|
| **D** Escludi la 597 | 106 / 19 | La 405 entra e la 597 esce. Il numero di punti è identico, cambia la composizione. |
| **E** Limite 0,400 mm | 0 / 0 | Tutte le 19 soluzioni perdono il supporto delle verifiche. Si apre il riesame anche senza sostituti. |
| **F** Limite 0,551 mm | 107 / 19 | Il fronte resta identico. Si registra `NO_ACTION` senza duplicare una proposta. |

### Limite esplicito della regola

Il pilota usa come criterio di riesame la composizione del fronte. In un programma reale occorre monitorare anche la riduzione dei margini e la validità delle prove, persino se nessuna alternativa cambia posizione.

## 04 · Evidenze — Come verificare il risultato

Un secondo solutore assembla il telaio con una formulazione indipendente e risolve i tre casi di carico. Il confronto con l’archivio avviene dopo il calcolo e copre ogni identificativo.

### Scarto massimo sulle 2.048 risposte

| Grandezza | Scarto assoluto massimo | Tolleranza del confronto |
|:---|---:|---:|
| Massa | 2,84e-14 g | 1e-09 g |
| Indice di costo | 5,68e-14 | 1e-09 |
| Spostamento | 8,31e-13 mm | 1e-08 mm |
| Tensione nominale | 1,06e-10 MPa | 1e-06 MPa |
| Varchi ostruiti | 0 | 0 |

Le tolleranze sono criteri di confronto numerico. Non rappresentano tolleranze di fabbricazione. Tutti i verdetti e i motivi di esclusione coincidono con lo studio originale.

### Controlli ripetibili

1. **Integrità e ricostruzione**  
   Il test ricostruisce la base in una cartella temporanea e confronta le impronte logiche delle tabelle. Controlla chiavi esterne, risposte alterate, eventi incompleti e ripetizioni concorrenti.
2. **Sospensione e ripresa**  
   La simulazione di un calcolo interrotto annulla le scritture parziali e registra il motivo. Alla ripresa, l’evento genera una sola proposta. La lettura respinge i tentativi di scrittura.
3. **Risultati consultabili**  
   I file CSV riportano 3.072 valutazioni, 75 cambi di stato e 25 voci da riesaminare. Le due proposte JSON collegano i risultati ai criteri, alle fonti e alle alternative concorrenti.

### Riproduzione dal pacchetto estratto

Dalla radice del progetto, apri la cartella [demonstrators/cldb](../demonstrators/cldb/) ed esegui i comandi seguenti.

```bash
python ages_cldb.py history --id 869
python ages_cldb.py review --scenario C
python validate.py
```

Python 3.10+ e SQLite 3.38+ con funzioni JSON. Per le istruzioni complete vedi la [guida della CLDB](../demonstrators/cldb/README.md). Le impronte evidenziano variazioni rispetto ai dati conservati. In produzione servono identità autenticate e fonti protette.
