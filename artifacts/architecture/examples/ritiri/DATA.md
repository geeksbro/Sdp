# Ritiri coordinati — Data Architecture

**Simulazione documentale.** Tutti i ruoli, gli atti e gli esiti di prodotto sono fittizi. Le prove sono ispezioni dei documenti. [Registro di esecuzione](ESECUZIONE.md)

## Identità, ambito e fonti

`ritiri-fixture::ART-006@2`, candidato, IE e custode simulati. Ordine 20, mandato MAN-012@1. Baseline `ritiri-fixture::ART-300@3` e riferimenti esatti `ritiri-fixture::ART-002@3`, `ritiri-fixture::ART-003@3`, `ritiri-fixture::ART-004@3`. Definizioni di dominio e ruoli in custodia Data. Meccanismi e contratti nel [TRD](TRD.md).

## Modello concettuale e logico

| Entità@1 | Significato | Provenienza | Titolare della regola | Identità | Fonte di custodia |
| --- | --- | --- | --- | --- | --- |
| ENT-RICHIESTA | Richiesta di ritiro | Richiesta conferita e decisioni sotto autorità locale | CMP-DOMAIN | id | STORE-SERVICE |
| ENT-TENTATIVO | Tentativo attribuito a una richiesta | Cronologia di invio e riscontro nel confine integrazione | CMP-DOMAIN | attempt_id | STORE-SERVICE |
| ENT-EVENTO | Evento di audit attribuibile | Effetto osservabile con ordine di riferimento | CMP-AUDIT | event_id | STORE-SERVICE |

| Entità | Attributo | Tipo | Semantica e precisione | Presenza | Classificazione | Origine |
| --- | --- | --- | --- | --- | --- | --- |
| ENT-RICHIESTA | id | text | identità locale stabile della richiesta | required | internal | sistema di prodotto |
| ENT-RICHIESTA | state | enum | bozza, in attesa, ignoto, rifiutato, confermato | required | internal | esiti attribuiti |
| ENT-RICHIESTA | rev | integer | revisione monotona del record | required | internal | commit locale |
| ENT-RICHIESTA | assignee | text | riferimento ad autista nel perimetro di assegnazione | nullable | private | decisione attribuita di assegnazione |
| ENT-RICHIESTA | address | text | indirizzo relativo a incarico, escluso dalla proiezione audit | required | restricted | richiesta sintetica di operatore |
| ENT-TENTATIVO | attempt_id | text | identità di tentativo locale unica | required | internal | sistema locale |
| ENT-TENTATIVO | external_key | text | chiave dell’impegno da mantenere stabile per la richiesta nel contratto adottato | required | restricted | correlazione CON-301 |
| ENT-EVENTO | event_id | text | identità immutabile e senza riuso | required | internal | commit del dominio |
| ENT-EVENTO | sequence | integer | ordine logico attribuito nella traccia pertinente | required | internal | origine documentata del fatto |

| Relazione | Partenza | Destinazione | Destinazioni per partenza | Partenze per destinazione | Regola |
| --- | --- | --- | --- | --- | --- |
| REL-01 | ENT-TENTATIVO | ENT-RICHIESTA | 1..1 | 0..* | Il tentativo appartiene a una sola richiesta. Un impegno ammette più tentativi attribuiti. |
| REL-02 | ENT-EVENTO | ENT-RICHIESTA | 1..1 | 0..* | Ogni evento registrato appartiene a una richiesta. |

Identificativi di entità sono unici secondo il contesto dichiarato. Valore ignoto non coincide con assenza semantica. Assegnazione assente nella bozza e ordine ignoto dopo timeout rimangono condizioni distinte. La fonte vettore è autorità sul riscontro esterno e il record locale conserva il suo riferimento. Le rappresentazioni fisiche dipendono dalla tecnologia motivata nel TRD.

## Integrità e operazioni

| Invariante@1 | Entità | Campi | Regola autorevole | Applicatore | Contratto | Verifica prevista |
| --- | --- | --- | --- | --- | --- | --- |
| INV-01 | ENT-RICHIESTA | id, state, rev | Un solo stato efficace per versione. Conferma solo a ricevuta positiva | CMP-DOMAIN | CTR-RECEIPT | Esercita esito tardivo, duplicato e assente. |
| INV-02 | ENT-TENTATIVO | external_key | Al più un impegno efficace per richiesta. Riutilizzare la chiave e accertare esito prima del retry | CMP-CARRIER | CTR-RETRY | Ripetere dopo risposta persa sul vettore sintetico e contare gli impegni effettivi. |
| INV-03 | ENT-EVENTO | event_id, sequence | Evento di una richiesta esistente, ordine protetto e immutabile | CMP-STORE | CTR-COMMIT | Confronta commit atomico, cronologia ed effetti dopo arresto. |
| INV-04 | ENT-RICHIESTA | address, assignee | Indirizzo solo per il ruolo con incarico. Escluso dall’audit | CMP-AUDIT | CTR-AUDIT | Ispeziona proiezioni per permessi, caso negato e campi restituiti. |

La validazione UI abilita il feedback e precede i controlli al confine. Dominio e store mantengono titolarità dei vincoli. L’assegnazione esterna ha una sola chiave efficace per richiesta. Il candidato TRD infrange INV-02 e G-003 rende esplicito il conflitto.

## Persistenza, sicurezza e migrazioni

| STORE | Mezzo | Tipo di fonte | Confine | Custode | Durata e condizioni | Recupero |
| --- | --- | --- | --- | --- | --- | --- |
| STORE-SERVICE | database di dominio | authority | service | CMP-STORE | Richieste e audit da conservare entro perimetro. Durata operativa da decidere prima dell’archiviazione | Commit atomico e backup prima di evoluzioni. Ripristino in ambiente isolato e verifica per ID |
| STORE-EXTERNAL | fonte vettore | authority | external | CMP-CARRIER | Ricevute esterne da CON-301@1 entro perimetro e condizioni del contratto | Rilettura correlata. Una copia locale non sostituisce la ricevuta |

| MIG | Origine | Destinazione | Compatibilità | Trasformazione | Backup e recupero | Stato |
| --- | --- | --- | --- | --- | --- | --- |
| MIG-01 | SCHEMA@1 | SCHEMA@2 | compatibile | Copie sintetiche v1. Aggiungere revisione e backfill da ordine logico, conservando identità, relazione e nota della fonte. Quarantena sui casi non tracciabili. | Backup protetto, ripresa per gruppo idempotente e confronto conteggi, relazioni, identità. Rientro alla copia se causa accertata. Confermare senza perdita. | PLANNED |

I dati sensibili o limitati hanno classificazione. Privilegi, protezione, log, backup e recupero si valutano prima di cambiare scopo o durata. La proiezione audit esclude l’indirizzo. Il vettore non acquisisce credenziali o dati oltre il contratto. La migrazione mantiene effetti e proprietà di prodotto. Durate e cancellazione non autorizzate rimangono esplicite questioni.

## Verifiche, decisioni e storico

@2, prima specifica, custodia nel quadro di esecuzione. Riferire contratti e piani nella fonte competente. Test, riscontri e migrazioni future restano distinti dalle osservazioni del dossier. [Registro G-003](ESECUZIONE.md)
