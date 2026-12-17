# S-ATLAS · Rapporti tecnici

[README del progetto](../README.md) · [Glossario](../../../System-of-Systems/docs/GLOSSARY.md) · [Guida alla riproduzione](REPRODUCE.md)

I rapporti documentano [AMPEL360](../README.md), l’implementazione personale di S-ATLAS realizzata da Amedeo Pelliccia.

System 21 · Environmental Control · SNS 21-50 Cooling

Apri il titolo di ciascun rapporto per leggerlo su GitHub. I PDF conservano la paginazione e le figure originali. I cinque studi utilizzano dati sintetici.

| Rapporto in Markdown | Domanda | PDF |
| --- | --- | --- |
| [01 · System 21, Environmental Control](../studies/system-21/S-ATLAS_21_ECS_v0.1.0.md) | Dove rischia di perdersi l’informazione nei 70 passaggi tra strumenti, funzioni e responsabilità? | [Originale](../studies/system-21/S-ATLAS_21_ECS_v0.1.0.pdf) |
| [02 · Staffa del pack, ottimizzazione e memoria AGES](S-ATLAS_21-50_AGES.md) | Quali delle 1.024 geometrie ritrovano i metodi classici e QAOA simulato? | [Originale](S-ATLAS_21-50_AGES.pdf) |
| [03 · CLDB 0.1.0, schema e validazione](S-ATLAS_CLDB_v0.1.0.md) | Quando si può riusare una risposta fisica e quando occorre ricalcolarla? | [Originale](S-ATLAS_CLDB_v0.1.0.pdf) |
| [04 · X21 0.1.0, una staffa scartata torna in valutazione](../demonstrators/x21/S-ATLAS_X21_v0.1.0.md) | Come si passa dalla verifica di vibrazione alla scelta per matricola e ai Data Module? | [Originale](../demonstrators/x21/S-ATLAS_X21_v0.1.0.pdf) |
| [05 · AGES e CLDB, quando una staffa torna in gioco](../experiments/21-50-windows/S-ATLAS_AGES_CLDB_21-50.md) | Che cosa si perde conservando solo i picchi di vibrazione o le configurazioni iniziali e finali? | [Originale](../experiments/21-50-windows/S-ATLAS_AGES_CLDB_21-50.pdf) |

## Seguire una decisione fino alle pubblicazioni

Nel rapporto 04, il supporto più leggero supera il limite di vibrazione nella serie STD. Il medesimo requisito è soddisfatto in CUSTOM grazie a una diversa interfaccia di cabina. Il rapporto 05 mostra come un aumento dei carichi possa far scartare di nuovo la stessa staffa per una ragione diversa.

Il successivo [contratto X21 0.2.0](../demonstrators/x21/CONTRACT.md) distingue l’assieme superiore dalla struttura che riceve i carichi. Il rapporto storico descrive otto XML. La [verifica aggiornata](../demonstrators/x21/README.md) comprende sette XML correnti e tre storici dopo la revisione dei due moduli descrittivi 21-50.

## Dati e verifiche

- [Dossier strutturato del System 21](../studies/system-21/dossier.json) e [controlli locali](../studies/system-21/test-results.txt)
- [Confronto tra ricerca esaustiva, ricottura simulata e QAOA](../experiments/21-50-qaoa/README.md)
- [Schema SQL della CLDB](../demonstrators/cldb/CLDB_schema_v0.1.0.sql) e [50 verifiche](../demonstrators/cldb/reports/validation.json)
- [Traccia del percorso dei carichi](../demonstrators/x21/output/load_path_trace.json) e [102 controlli X21](../demonstrators/x21/checks/verification.json)
- [Intervalli di Pareto](../experiments/21-50-windows/derived/windows.csv) e [221 confronti](../experiments/21-50-windows/derived/sweep.csv)

Le copie del rapporto CLDB nelle cartelle dei documenti e del dimostratore coincidono. La copia del rapporto AGES inclusa nell’archivio dello studio originale è identica al rapporto 02. Il contenuto pubblicato qui non autorizza modifiche a un aeromobile o il rilascio di istruzioni operative.
