# Turni personali su iOS — Data Architecture

**Simulazione documentale.** Tutti i ruoli, gli atti e gli esiti di prodotto sono fittizi. Le prove sono ispezioni dei documenti. [Registro di esecuzione](ESECUZIONE.md)

## Identità, ambito e fonti

`turni-fixture::ART-006@2`, candidato, IE e custode simulati. Ordine 20, mandato MAN-012@1. Baseline `turni-fixture::ART-300@2` e riferimenti esatti `turni-fixture::ART-002@2`, `turni-fixture::ART-003@2`, `turni-fixture::ART-004@2`. Definizioni di dominio e ruoli in custodia Data. Meccanismi e contratti nel [TRD](TRD.md).

## Modello concettuale e logico

| Entità@1 | Significato | Provenienza | Titolare della regola | Identità | Fonte di custodia |
| --- | --- | --- | --- | --- | --- |
| ENT-TURNO | Turno personale nello stesso giorno | Articolazione del turno riferita dal lavoratore | CMP-DOMAIN | id | STORE-LOCAL |
| ENT-LETTURA | Contesto di una richiesta di lettura in corso | Stato volatile di correlazione, distinto dai turni persistenti | CMP-UI | contesto | STORE-VOLATILE |

| Entità | Attributo | Tipo | Semantica e precisione | Presenza | Classificazione | Origine |
| --- | --- | --- | --- | --- | --- | --- |
| ENT-TURNO | id | text | identità stabile, unica e immutabile | required | private | identificativo generato nel prodotto, senza riuso |
| ENT-TURNO | day | civil_date | giorno civile locale dell’orario | required | private | giorno del turno preesistente |
| ENT-TURNO | start | integer | minuti dal principio del giorno, precisione minima 1 minuto | required | private | intervallo conferito dal lavoratore |
| ENT-TURNO | end | integer | minuti nello stesso giorno, maggiore di start | required | private | intervallo conferito dal lavoratore |
| ENT-TURNO | note | text | nota conservata o assenza esplicita, senza default sintetico | nullable | private | nota del turno esistente |
| ENT-TURNO | rev | integer | revisione crescente, appartiene all’identità del record | required | private | autorità commit locale |
| ENT-LETTURA | contesto | text | identità unica della lettura finché il contesto è attivo | required | internal | presentazione locale |
| ENT-LETTURA | esito | enum | trovato, vuoto, riposo esplicito, non disponibile, errore, incompleto | required | internal | risultato dominio attribuito alla lettura |

| Relazione | Partenza | Destinazione | Destinazioni per partenza | Partenze per destinazione | Regola |
| --- | --- | --- | --- | --- | --- |
| REL-01 | ENT-LETTURA | ENT-TURNO | 0..1 | 0..* | Una lettura di dettaglio può riferire un turno. Le letture sono volatili. |

Identificativi di entità sono unici secondo il contesto dichiarato. Valore ignoto non coincide con assenza semantica. Una nota assente rimane assente e non viene rimpiazzata con un valore convenzionale. Un risultato non disponibile è un esito di lettura, distinto da riposo e assenza certa. Le rappresentazioni fisiche dipendono dalla tecnologia motivata nel TRD.

## Integrità e operazioni

| Invariante@1 | Entità | Campi | Regola autorevole | Applicatore | Contratto | Verifica prevista |
| --- | --- | --- | --- | --- | --- | --- |
| INV-01 | ENT-TURNO | id, note, rev | Identità e nota si conservano, revisione coerente | CMP-STORE | CTR-EDIT | Confronta ID, nota, revisione e orari dopo modifica valida. |
| INV-02 | ENT-TURNO | day, start, end | Fine strettamente dopo inizio nel giorno dichiarato | CMP-DOMAIN | CTR-EDIT | Controlla parità, ordine inverso e limite giorno. Nessun commit per esito invalido. |
| INV-03 | ENT-TURNO | rev, note | Solo versione intera confermata o precedente può essere restituita | CMP-STORE | CTR-RECOVER | Interrompi in profili futuri e confronta record completati e ancora utilizzabili. |

Per una revisione discordante il dominio rifiuta e il custode conserva il record intero. Salvataggio parziale non conferma. La riapertura restituisce ultima versione intera e preserva l’identità.

## Persistenza, sicurezza e migrazioni

| STORE | Mezzo | Tipo di fonte | Confine | Custode | Durata e condizioni | Recupero |
| --- | --- | --- | --- | --- | --- | --- |
| STORE-LOCAL | database locale | authority | device | CMP-STORE | Record finché mantenuti dal prodotto. Backup OS dei turni escluso dal profilo locale se disponibile, da verificare | Commit intero. Accessi locali. Recupero entro il supporto previsto |
| STORE-VOLATILE | memoria del processo | derived | device | CMP-UI | Contesto e feedback fino a riapertura o nuova richiesta | Ricostruibile da lettura, nessun effetto di dominio |

Schema logico SCHEMA@1. Prima edizione senza dati di versioni precedenti nel profilo. Nessuna migrazione da verificare ora. Una futura evoluzione deve fissare prova, trasformazione e politica di recupero.

I dati sensibili o limitati hanno classificazione. Privilegi, protezione, log, backup e recupero si valutano prima di cambiare scopo o durata. Non si propone sincronizzazione. La condivisione e la cancellazione restano fuori ambito. L’eventuale backup di sistema è una condizione del profilo da verificare.

## Verifiche, decisioni e storico

@2, prima specifica, custodia nel quadro di esecuzione. Riferire contratti e piani nella fonte competente. Test, riscontri e migrazioni future restano distinti dalle osservazioni del dossier. [Registro G-003](ESECUZIONE.md)
