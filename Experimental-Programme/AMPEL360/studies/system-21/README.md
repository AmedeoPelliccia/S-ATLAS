# S-ATLAS • 21 Environmental control

Prima proposta LC-A, versione 0.1.0 del 16 dicembre 2026. Si assume un solo albero PBS e una configurazione attiva. I record forniti sono esempi indipendenti dalla configurazione di un velivolo reale.

## Come usare il dossier

1. Aprire il [dossier in Markdown](S-ATLAS_21_ECS_v0.1.0.md) o il [PDF originale](S-ATLAS_21_ECS_v0.1.0.pdf). Le pagine indicate si riferiscono al PDF.
2. In `dossier.json` scegliere la scheda da `subsystems` tramite `sns`. Ogni elemento `links` conserva la chiave del rischio, l’ambiente, lo scambio, l’ipotesi da provare e lo stato. Unire `stage` al dizionario `stages` per ricostruire il contratto comune e le relative fonti. Le fonti specifiche della scheda si sommano a quelle comuni. I codici delle fonti si risolvono in `sources`.
3. Il campo `owner` è il ruolo proposto per coordinare la scheda. `exchange_keys` elenca gli attributi da implementare nei connettori. `p0` contiene una proposta per la DMRL. I nomi delle chiavi di prova sono convenzioni locali.
4. Per registrare un risultato reale, duplicare `review-template.json` in un ambiente di studio, riferirlo a uno dei 70 ID e compilare i campi con file reali. Mantenere separati dati di prova, revisioni di progetto e stato di approvazione.

## Ripetere i controlli

Con Python 3.10 o successivo, dalla cartella estratta, eseguire `python validate.py`. Il programma legge i due JSON, controlla la copertura e termina con errore se le attese non sono rispettate. `test-results.txt` conserva l’esito di riferimento.

Per ogni SNS il contratto di prova in `test.required` definisce un confronto esatto di quattro chiavi con il record in `synthetic.json`. Il programma modifica e poi omette il campo discriminante in due copie indipendenti. Il test di propagazione percorre i collegamenti espliciti da CP-A. Verifica cinque oggetti da riesaminare e un controllo indipendente. Il programma non esegue conversioni dimensionali, calcoli aerotermodinamici, importazioni STEP, controlli XML o decisioni di conformità. Gli scenari estesi restano proposte.

## Rigenerare la vista

Il file facoltativo `render.py` rigenera PDF, Markdown e log nella cartella corrente usando ReportLab 4.4.10 e i font Calibri, Calibri Bold e Calibri Light. La directory dei font è configurabile con la variabile FONTDIR. Usare una copia di lavoro. Le tabelle derivano dal JSON, mentre le parti narrative appartengono al modello di stampa. Controllare nuovamente l’impaginazione dopo le modifiche.

## Sigle operative

- RM, MBSE, ICD — gestione requisiti, ingegneria di sistema basata su modelli, documento di controllo interfacce.
- PDM, PLM, MES — gestione dati di prodotto, gestione ciclo di vita, sistema di esecuzione della produzione.
- EBOM e MBOM — distinta di progetto e distinta di produzione. HIL — hardware-in-the-loop.
- V&V — verifica e validazione. CM — gestione della configurazione. ICA — istruzioni per il mantenimento dell’aeronavigabilità.
- LSA — analisi del supporto logistico. DMRL — Data Module Requirements List. P0 — livello locale di pianificazione.
- CSDB e IETP — banca dati comune dei contenuti e pubblicazione tecnica elettronica interattiva.
- PBS e TPuBS — struttura di prodotto e vista delle pubblicazioni tecniche. DMC e ICN — identificatori dei Data Module e degli oggetti informativi per le illustrazioni.
- KNOT e KNU — nodo decisionale e unità di lavoro o evidenza collegata nel modello di programma.

L’archivio non include testi normativi integrali o file di progetto del repository. `SHA256.txt` identifica i file forniti prima di eventuali modifiche.
