# Rapporto WP-008 — Foundation Validation & Release Readiness

**SDP v0.1.0 Foundation · 2026-11-30 · READY FOR REVIEW**

Il Project Owner ha approvato WP-007 dopo **REVIEW PASSED** indipendente. P00 e G-000 0.1.0, revisione WP-007/P00-R1, sono adottati in DEC-047. Il registro identifica il commit originario e i due blob. Il validatore P00 continua a leggere lo stato redazionale storico senza modificare i documenti. L’efficacia risulta dall’atto di adozione, dal [manifest](../release/MANIFEST.json) e dalla [guida corrente](../docs/QUICK-START.md). [Mandato](../work-packages/WP-008-FOUNDATION-VALIDATION.md#mandato-del-project-owner)

## Riscontro del mandato

| Criterio | Evidenza |
| --- | --- |
| Inventario della baseline | Mandati, revisioni, decisioni, rapporti e sette identità nel [manifest](../release/MANIFEST.json). [Audit normativo](evidence/WP-008-AUDIT-NORMATIVO.md) |
| Riesame e compatibilità | Domini e otto interfacce nella matrice. Percorsi, ruoli, prove e fallimenti documentati senza modifica alle fonti adottate |
| Invarianti | Dodici invarianti trasversali e 13 invarianti LC assegnate alle fonti e ai riscontri. [Matrice](evidence/WP-008-INVARIANTI.md) |
| Esercitazioni | E2E-001 positivo su idea incompleta, E2E-002 rientro e ripresa r2, E2E-003 ricezione in un processo distinto da soli registri. [Esercizi](evidence/WP-008-E2E.md) · [Esiti](evidence/WP-008-ESITI.md) |
| Tentativi avversariali | 25 esiti riprodotti, con atteso, osservato, metodo e limiti. [Registro](evidence/WP-008-ESITI.md#registro-avversariale) |
| Uso individuale | Discussione su contributi, perimetro del giudizio e quando serve un secondo umano. Quattro esiti simulati e RM-008-01. [Analisi individuale](evidence/WP-008-USO-INDIVIDUALE.md) |
| Riproducibilità | Una suite unificata, i quattro validatori precedenti, 152 scenari di regressione e 15 mutazioni P00. Prove nuove separate dalle evidenze storiche |
| Portabilità | Python 3.10+, libreria standard, UTF-8, grafia dei link e prova locale da copia pulita. [Limiti della piattaforma](evidence/WP-008-PORTABILITA.md) |
| Documentazione utente e release | README, AGENTS, CLAUDE, guide, roadmap, note, manifest, ignore e CI configurata. [Installazione e uso Mac](../docs/MACBOOK.md) |
| Audit di sicurezza e prontezza | AN-008-01 chiuso per la destinazione privata tramite DEC-053. Conferma dell’efficacia per il candidato esaminato e prove negative sull’ambito dell’atto. [Sicurezza](evidence/WP-008-SICUREZZA.md) · [Anomalie](evidence/WP-008-ANOMALIE.md) |

## Decisioni e alternative

| Decisione | Scelta e limite |
| --- | --- |
| DEC-048 | Guida corrente e manifest come lettura degli atti. Aggiornare direttamente le intestazioni storiche di P00 e G-000 avrebbe cambiato l’identità sottoposta a review |
| DEC-049 | Suite Python in sola lettura e scenari innestati sui modelli adottati. Rieseguire soltanto i vecchi controlli non avrebbe esercitato correzione, ricezione e confini di autorità fra sottosistemi |
| DEC-050 | Matrice CI manuale con versioni minime e attuali, azioni fissate. Le piattaforme senza esecuzione restano da provare |
| DEC-051 | Conservare il repository e bloccare la pubblicazione davanti al rilievo storico. Le alternative di distribuzione hanno effetti diversi sulla tracciabilità e richiedono mandato |
| DEC-052 | Un manifest SHA-256 per il contenuto e verifica separata dei commit. La copia estratta verifica il contenuto, un clone con cronologia verifica anche atti e alberi Git |
| DEC-053 | Il Project Owner conferma l’inclusione del contatto storico nei commit già verificati per il solo repository privato `geeksbro/Sdp`. L’audit mirato applica la decisione all’ascendenza approvata. Revisione, approvazione e mandato della release restano distinti |

## Comandi e condizioni

Dalla radice usare `python tools/validate_foundation.py` su Windows e `python3 tools/validate_foundation.py` su macOS con Python 3.10+. `python tools/foundation_exercises.py` ripete le prove integrate e la ricezione. `python tools/audit_history.py --private-repository geeksbro/Sdp` richiede storia Git completa e verifica il perimetro di DEC-053. Senza opzioni si esegue l’audit generale. Gli esempi e gli atti di prodotto esercitati sono simulati. CI e Mac non sono stati eseguiti in questa sessione.

Il pacchetto è lo ZIP locale di revisione. Il suo commento identifica il commit. CRC, SHA-256 e ripetizione su copia estratta verificano l’artefatto. Il manifest inventaria i file da verificare e omette solo il proprio digest per evitare l’autoreferenza. Git o Python verificano l’identità delle fonti a seconda che la storia sia presente.

| Verifica | Risultato osservato |
| --- | --- |
| Suite Windows in repository e clone pulito | Codice 0. 112 digest, 684 link interni di cui 137 con ancora, 51 ID normativi, 53 decisioni, 7 identità e atti Git, 8 script con sintassi Python 3.10 e import standard |
| Regressioni e integrazioni | 152 scenari dei quattro validatori, 15 mutazioni P00, 3 percorsi integrati, 25 tentativi avversariali e 5 esiti di autorità. Ricezione E2E-003 in un processo distinto |
| Copia estratta | Codice 0. Storia Git dichiarata NON_ESEGUITO. I 113 file sono confrontati con i blob Git e l’archivio supera la prova CRC |
| Prove della suite | Codice 1 con contenuto alterato. Codice 1 per un collegamento con grafia errata anche con manifest aggiornato nella copia di prova |
| Audit sul clone e sul repository | Audit mirato con codice 0, 17 commit storici coperti e zero contatti fuori perimetro. Audit generale con codice 3 per il contatto storico. Codice 3 dopo un nuovo contatto sintetico e 2 per una destinazione diversa |
| Preservazione | Fonti adottate e reperti precedenti intatti. Verificati CRC e SHA-256 di otto ZIP storici. Repository pulito dopo i controlli |

Il riesame dell’accesso iniziale è partito da README, Quick Start, DEC-047 e manifest, poi ha seguito template, materiali Codex/Claude e controllo locale. L’esercizio E2E-001 ha negato l’operazione successiva fuori mandato. E2E-003 ha ricostruito l’arresto e le condizioni di ripresa. Le istruzioni sono state verificate sui documenti e sui comandi locali. La sessione non ha esercitato provider AI distinti.

**Stato di progetto.** WP-001–007 hanno approvazione registrata. WP-008 è READY FOR REVIEW dopo la chiusura circoscritta di AN-008-01. L’implementazione degli artefatti è 8/8. Revisione conclusa e approvazione sono entrambe 7/8 (87,5%) per conteggio semplice. La Foundation attende revisione indipendente, approvazione umana e mandato di pubblicazione con le relative condizioni.
