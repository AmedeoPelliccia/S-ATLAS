[Indice dei rapporti](../../docs/REPORTS.md) · [PDF originale](S-ATLAS_X21_v0.1.0.pdf)

# Una staffa scartata torna in valutazione

**S-ATLAS / AMPEL360 · X21 0.1.0 · SNS 21-50 · G1 · Studio sintetico · 16 dicembre 2026**

Su tre velivoli di serie la proposta più leggera supera il limite di vibrazione al pavimento. Due nuove matricole hanno già una diversa interfaccia di cabina. AGES recupera la proposta e chiede un nuovo calcolo a parità di requisito.

## 1. Esito

| Serie | Matricole (MSN) | Stack · layout G1 | Picco maggiorato (m/s²) | Frequenza (Hz) | Margine (m/s²) | Esito e destinazione |
| --- | --- | --- | ---: | ---: | ---: | --- |
| STD | 001–003 | L · 597 | 0,388 | 54 | −0,138 | **FAIL** · Resta nella CLDB |
| STD | 001–003 | I · 682 | 0,157 | 45 | +0,093 | **PASS** · Bozza per STD |
| CUSTOM | 004–005 | L · 597 | 0,202 | 45 | +0,048 | **PASS** · Bozza per CUSTOM |
| CUSTOM | 004–005 | I · 682 | 0,046 | 45 | +0,204 | **PASS** · Alternativa di riserva |

Il margine è il limite di 0,250 m/s² meno il picco maggiorato. MSN indica la matricola di produzione. Le matricole, le interfacce e il requisito sono simulati.

### Che cosa cambia alla stessa eccitazione

**Il verdetto rimane legato alla cabina.** La valutazione `X21-002` resta negativa per L sulla serie STD, con 16 frequenze fuori limite. La nuova valutazione `X21-010` passa su tutti i 31 punti della serie CUSTOM. Lo stack L e il requisito hanno le stesse impronte digitali nei due casi.

Tra le opzioni ammissibili abbiamo scelto la staffa più leggera. La 597 pesa **6,942 g in meno** della 682. Sulla serie CUSTOM lo stack I garantisce più margine nel modello. Una priorità diversa potrebbe quindi cambiare la scelta.

![Accelerazione verticale RMS maggiorata delle quattro combinazioni tra 45 e 75 Hz. L sulla serie STD supera 0,250 m/s² da 45 a 60 Hz.](assets/x21-vibrazioni.png)

#### Dati del grafico di pagina 1

La tabella riporta l’accelerazione verticale RMS maggiorata in m/s² per ciascuna frequenza di eccitazione. Nel grafico originale le linee uniscono i 31 punti di ogni serie. Il grassetto evidenzia i superamenti della soglia di **0,250 m/s²**.

| Frequenza (Hz) | L · STD | I · STD | L · CUSTOM | I · CUSTOM |
| ---: | ---: | ---: | ---: | ---: |
| 45 | **0,266113** | 0,157451 | 0,201951 | 0,046106 |
| 46 | **0,274346** | 0,142013 | 0,200812 | 0,044493 |
| 47 | **0,284952** | 0,125698 | 0,199469 | 0,042853 |
| 48 | **0,297941** | 0,110542 | 0,197761 | 0,041204 |
| 49 | **0,313217** | 0,097322 | 0,195538 | 0,039564 |
| 50 | **0,330423** | 0,086110 | 0,192671 | 0,037949 |
| 51 | **0,348691** | 0,076692 | 0,189069 | 0,036372 |
| 52 | **0,366339** | 0,068784 | 0,184689 | 0,034842 |
| 53 | **0,380648** | 0,062114 | 0,179544 | 0,033367 |
| 54 | **0,388123** | 0,056452 | 0,173700 | 0,031953 |
| 55 | **0,385635** | 0,051610 | 0,167269 | 0,030603 |
| 56 | **0,372103** | 0,047438 | 0,160394 | 0,029318 |
| 57 | **0,349321** | 0,043817 | 0,153229 | 0,028098 |
| 58 | **0,320995** | 0,040651 | 0,145929 | 0,026942 |
| 59 | **0,290926** | 0,037867 | 0,138631 | 0,025849 |
| 60 | **0,261831** | 0,035402 | 0,131452 | 0,024816 |
| 61 | 0,235167 | 0,033208 | 0,124483 | 0,023841 |
| 62 | 0,211465 | 0,031246 | 0,117791 | 0,022921 |
| 63 | 0,190728 | 0,029481 | 0,111419 | 0,022053 |
| 64 | 0,172710 | 0,027888 | 0,105392 | 0,021235 |
| 65 | 0,157081 | 0,026443 | 0,099721 | 0,020462 |
| 66 | 0,143504 | 0,025128 | 0,094406 | 0,019733 |
| 67 | 0,131670 | 0,023927 | 0,089437 | 0,019044 |
| 68 | 0,121312 | 0,022826 | 0,084802 | 0,018394 |
| 69 | 0,112204 | 0,021814 | 0,080483 | 0,017779 |
| 70 | 0,104157 | 0,020881 | 0,076462 | 0,017198 |
| 71 | 0,097014 | 0,020019 | 0,072718 | 0,016647 |
| 72 | 0,090642 | 0,019219 | 0,069232 | 0,016126 |
| 73 | 0,084935 | 0,018477 | 0,065985 | 0,015631 |
| 74 | 0,079801 | 0,017786 | 0,062960 | 0,015162 |
| 75 | 0,075164 | 0,017141 | 0,060137 | 0,014717 |

I valori in tabella sono arrotondati a sei decimali. I quattro file JSON del pacchetto X21 0.2.0 coincidono byte per byte con le risposte dello studio 0.1.0. Il campo `upper_m_s2` contiene i valori rappresentati nel grafico.

[Curva L · STD](output/engineering/STD_STACK-L.json) · [Curva I · STD](output/engineering/STD_STACK-I.json) · [Curva L · CUSTOM](output/engineering/CUSTOM_STACK-L.json) · [Curva I · CUSTOM](output/engineering/CUSTOM_STACK-I.json)

## 2. Ingegneria

### Due modifiche per ogni alternativa

Le due proposte partono da `PACK-REF-00`. Ciascuna sostituisce prima la staffa e poi il relativo supporto. Il secondo intervento richiede il primo. La personalizzazione riguarda la struttura lato cabina ed è indipendente dai due stack.

| Oggetto | STACK-L · revisione 01 | STACK-I · revisione 01 |
| --- | --- | --- |
| 1. Staffa | `MOD-2150-L1` · `SIM-2150-597` | `MOD-2150-I1` · `SIM-2150-682` |
| Layout G1 | `1010101001` | `0101010101` |
| Massa della staffa | 155,689 g | 162,631 g |
| Freccia | 0,548742 mm | 0,533219 mm |
| Tensione | 95,40 MPa | 90,50 MPa |
| 2. Supporto | `MOD-2150-L2` · `SUP-L` | `MOD-2150-I2` · `SUP-I` |
| Rigidezza | 1,40 MN/m | 0,40 MN/m |
| Smorzamento | 850 N·s/m | 700 N·s/m |

Entrambe le staffe appartengono al fronte di Pareto dello scenario A dello studio G1. Rispettano i limiti sintetici di 0,550 mm e 140 MPa. La verifica statica originale copre la sola staffa. Il supporto e l’installazione completa richiederebbero verifiche dedicate.

### Quale requisito può bloccare la modifica

1. **Requisito di comfort · `REQ-COMF-21-50-001` · rev. 01**  
   In `FLOOR-P01-Z` l’accelerazione verticale RMS, senza ponderazione in frequenza e con una maggiorazione del 10%, deve restare entro 0,250 m/s² a ogni frequenza intera fra 45 e 75 Hz. Un solo superamento basta per scartare la proposta in quel contesto.
2. **Modello dinamico · `VIB-2DOF-21-50` · rev. 01**  
   Il modello accoppia un pack equivalente di 20 kg più la staffa e una massa modale del pavimento di 60 kg. Una forza sinusoidale di 5 N RMS eccita il pack a una frequenza per volta. L’analisi comprende 4 combinazioni e 124 risposte.
3. **Nuova interfaccia per MSN 004–005 · `CR-002`**  
   Lo smorzamento equivalente del pavimento passa da 2.200 a 11.000 N·s/m. Massa e rigidezza del pavimento restano costanti, rispettivamente 60 kg e 4 MN/m. `CAB-ISO` è un identificatore interno. Il trattamento si assume già installato per il cliente.

A 54 Hz, L con `CAB-STD` produce 0,352839 m/s² RMS. Moltiplicando per 1,10 si ottiene 0,388123 m/s². Il margine vale quindi 0,250000 − 0,388123 = −0,138123 m/s². Il calcolo usa i valori prima dell’arrotondamento.

### Che cosa resta da dimostrare

I valori servono a provare lo scambio dei dati. Misure su velivolo, comfort percepito, altre vibrazioni, acustica e qualifica strutturale sono fuori campo. Il vantaggio di massa riguarda la sola staffa. Il bilancio di massa, costi e consumi del sistema resta da calcolare.

## 3. Contratto di scambio

### Chi può decidere e chi conserva la prova

Le fonti di ingegneria controllano requisiti, configurazioni e risultati. La **Common Latent Database (CLDB)** indicizza anche le alternative escluse. La **Common Source Data Base (CSDB)** gestisce le bozze dei Data Module e la loro applicabilità.

### Gli scambi nel profilo S-ATLAS/X21/0.1.0

| Messaggio | Flusso | Contenuto e condizione |
| --- | --- | --- |
| `CHANGE` | CM → CLDB | Baseline, modifica, interfaccia e matricole. Le serie devono essere disgiunte. |
| `REACTIVATION` | CLDB → V&V | Identità dello stack, motivo del rifiuto e contesto variato. Richiede un nuovo calcolo. |
| `ASSESSMENT` | V&V → CLDB | Riferimento alla risposta completa, requisito, margine e verdetto. Vale anche per un FAIL. |
| `REVIEW` | CLDB → CM | Opzioni ammissibili e raccomandazione secondo l’obiettivo dichiarato. |
| `DISPOSITION` | CM → CLDB | La gestione della configurazione registra la scelta e le esclusioni per la serie. |
| `DRAFT_REQUEST` | CM → CSDB | Servono un PASS e una disposizione coerente con le stesse revisioni, opzioni e matricole. |
| `RECEIPT` | CSDB → CLDB | Elenco e impronte degli XML creati, conservati e archiviati. Stato `unverified`. |

CM indica la gestione della configurazione. V&V indica verifica e validazione. I 15 eventi includono i riferimenti alle revisioni sorgente, le impronte SHA-256 e i collegamenti agli eventi precedenti.

### Come AGES recupera la proposta L

1. **Scarto per la serie STD · `X21-002` e `X21-005`**  
   La CLDB conserva la valutazione di L con margine −0,138123 m/s², il collegamento ai dati di calcolo e la disposizione di scarto. Solo I entra nella richiesta `X21-006`.
2. **Riattivazione · `X21-008` e `X21-009`**  
   La richiesta `CR-002` cambia l’interfaccia. AGES interroga la vista `latent` con le impronte dello stack e della regola. Collega l’esito originale e il nuovo contesto e chiede a V&V di ripetere l’analisi.
3. **Nuova decisione · `X21-010` e da `X21-013` a `X21-015`**  
   Con margine +0,048049 m/s², L supera la verifica. La disposizione simulata per le matricole 004–005 permette di generare la bozza. La ricevuta chiude lo scambio.

**Limite dell’autonomia.** AGES può proporre il riesame. Solo una disposizione esterna simulata abilita le bozze. Nessun evento autorizza la pubblicazione o la scrittura nelle fonti di ingegneria.

## 4. Data Module

### Che cosa vede ogni matricola

La tabella ACT definisce gli attributi di prodotto. La PCT associa ogni matricola a serie, supporto e interfaccia. I tre valori devono coincidere insieme per selezionare i moduli descrittivi della variante.

| Matricole | Serie | Selezione dei DM | Contenuto leggibile nella bozza 21-50 |
| --- | --- | --- | --- |
| 001–003 | STD | Variante A · `SUP-I` · `CAB-STD` | “The cooling pack has bracket SIM-2150-682 and support SUP-I.” |
| 004–005 | CUSTOM | Variante B · `SUP-L` · `CAB-ISO` | “The cooling pack has bracket SIM-2150-597 and support SUP-L.” |

### Dove si propaga la modifica

I codici della tabella riportano il prefisso completo `AMPEL360-`. I collegamenti aprono gli XML pertinenti al rapporto X21 0.1.0.

| Oggetto | Codice del Data Module (DMC) | Effetto |
| --- | --- | --- |
| 21-50 · A | [AMPEL360-A-21-50-0100-00A-040A-A](prior/DMC-AMPEL360-A-21-50-0100-00A-040A-A_000-01_EN-US.XML) | Staffa, supporto e interfaccia della variante STD. |
| 21-50 · B | [AMPEL360-B-21-50-0100-00A-040A-A](prior/DMC-AMPEL360-B-21-50-0100-00A-040A-A_000-01_EN-US.XML) | Staffa, supporto e interfaccia della variante CUSTOM. |
| 21-90 · A | [AMPEL360-A-21-90-0000-00A-042A-A](prior/DMC-AMPEL360-A-21-90-0000-00A-042A-A_000-01_EN-US.XML) | Descrizione del percorso vibratorio STD con rinvio al modulo 21-50 A. |
| 21-90 · B | [AMPEL360-B-21-90-0000-00A-042A-A](prior/DMC-AMPEL360-B-21-90-0000-00A-042A-A_000-01_EN-US.XML) | Descrizione del percorso vibratorio CUSTOM con rinvio al modulo 21-50 B. |
| 21-20 | [AMPEL360-A-21-20-0000-00A-042A-A](prior/DMC-AMPEL360-A-21-20-0000-00A-042A-A_000-01_EN-US.XML) | Distribuzione aria comune. I condotti restano invariati. Impronta identica. |
| ACT | [AMPEL360-A-00-00-0000-00A-00WA-D](prior/DMC-AMPEL360-A-00-00-0000-00A-00WA-D_000-01_EN-US.XML) | Definisce `SerialNo`, `series`, `mountCode` e `cabinConfig`. Resta in lavorazione `000-01`. |
| PCT | [AMPEL360-A-00-00-0000-00A-00PA-D](prior/DMC-AMPEL360-A-00-00-0000-00A-00PA-D_000-02_EN-US.XML) | [Versione 000-01](output/csdb/history/DMC-AMPEL360-A-00-00-0000-00A-00PA-D_000-01_EN-US.XML) archiviata con tre matricole. Versione 000-02 corrente con tutte e cinque. |

### Controlli sui file consegnati

Sette XML correnti e una PCT storica superano gli XSD di S1000D Issue 6. Per ciascuna matricola il controllo indipendente trova una sola coppia 21-50 e 21-90, oltre al modulo comune 21-20. Le tre matricole iniziali conservano i loro abbinamenti.

### Limiti della verifica

Il verificatore ha applicato **1.824 controlli strutturali** del BREX di default, comprese le selezioni vuote, senza errori. Ha escluso 224 casi fuori contesto e lasciato alla verifica manuale 13 regole testuali per XML. Restano da definire il BREX di progetto e le verifiche tecniche ed editoriali.

I codici di progetto e il codice impresa `ZZZZZ` sono dimostrativi. Tutti gli XML sono bozze `unverified`, prive di autorizzazione all’uso operativo. Nel pacchetto completo, `output/trace.csv` riepiloga le scelte e `checks/` contiene i risultati dei controlli.

> **Nota sulla versione.** Le verifiche sopra riguardano il rapporto originale X21 0.1.0. Il [dimostratore X21 0.2.0](README.md) conserva gli otto XML dello studio precedente e aggiunge due nuove versioni delle descrizioni 21-50. I conteggi della verifica XML per la versione successiva sono documentati separatamente nel [rapporto di verifica Issue 6](checks/issue6.json).
