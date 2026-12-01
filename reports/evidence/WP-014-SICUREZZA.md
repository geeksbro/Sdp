# Sicurezza e pubblicabilità del candidato

L’audit riusa [audit_history.py](../../tools/audit_history.py), esercitato anche con firme sintetiche. Scansiona nomi, blob Git distinti, snapshot, messaggi, metadati autore/committer/tagger, tipi speciali e artefatti. La modalità generale comprende ref e reflog accessibili; quella mirata riguarda l’ascendenza selezionata e il materiale locale presente alla verifica. I report usano categorie, conteggi e percorsi non identificativi. [Audit originale WP-008](WP-008-SICUREZZA.md)

| Oggetto | Riscontro e disposizione |
| --- | --- |
| Destinazione | Verificata in sola lettura come `geeksbro/Sdp`, visibilità PRIVATE, ramo predefinito main. `main` remoto e tag Foundation puntano al commit stabile atteso. Nessuna configurazione cambiata. |
| Credenziali, chiavi, token e file di configurazione | Nessuna firma bloccante nella linea verificata. Verificati nomi sensibili, configurazioni e contenuti secondo i pattern del programma; endpoint Git è la destinazione autorizzata. La prova non implica rilevazione di qualsiasi forma di segreto. |
| Contatti e metadati | In modalità generale rimane il contatto storico che impedisce la distribuzione indiscriminata. L’audit per la sola destinazione privata classifica 17 commit pertinenti sotto DEC-053, nessuna identità scoperta nella relativa ascendenza. Il conteggio più ampio include reperti locali fuori ramo. Il commit del candidato usa attribuzione tecnica. |
| Dati del dossier | I tre domini d’esempio usano persone e dati fittizi, senza dati di prodotto reale o accessi al vettore. I riferimenti storici al percorso della postazione sono documentali e conservati in origine. La copia del mandato WP-014 omette la posizione assoluta effettiva. |
| Artefatti locali e oggetti Git | Gli ZIP di revisione rimangono file locali esclusi; archivio candidato costruito dai soli file tracciati. Ref interne del client e oggetti non raggiungibili non appartengono alla linea candidata. `git fsck` non ha rilevato errori di integrità. |
| Diritti e contenuti proprietari | Tutti i diritti riservati. Documenti del progetto e fixture sintetiche, strumenti locali con libreria standard. Le guide rinviano a fonti esterne tramite link e la CI fa riferimento ad azioni fissate. Nessuna copia di software di prodotto o risorsa redistribuita introdotta in WP-014. |
| Destinazione e atto | L’esito mirato è DA_DECIDERE. Il futuro trasferimento deve identificare commit, ref e repository privato e ricontrollare il candidato. Per altra visibilità o per metadati ulteriori occorre un atto esplicito; DEC-053 rimane limitata alla fonte indicata nel registro. |

Riproduci con `python tools/validate_v020.py --section security --require-git --json` in un clone con storia. L’audit generale può segnalare la condizione storica anche sul candidato. Nessuna fonte o storia è stata riscritta. La revisione deve valutare anche autorizzazioni e diritti che una scansione locale non può attestare.
