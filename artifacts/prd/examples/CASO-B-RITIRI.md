# Ritiri coordinati — Product Requirements Document

**Simulazione.** Dati, ruoli, fonti interne, osservazioni di caso e atti umani sono fittizi. Le prove di G-001 qui registrate consistono in ispezioni del dossier illustrativo. [Fixture ETS](FIXTURES.json) · [Standard PRD](../STANDARD.md)

## Identità e fonti

| Campo | Valore |
| --- | --- |
| PRD | `ritiri-fixture::ART-002@2`, tipo PRD, autore IE edizione e baseline Foundation 0.1.0 + WP-009 adottato. P01-R1 esercitato come candidato |
| Custodia e revisione | Questa sezione e il registro JSON, snapshot ordine 20. Contributi espliciti per provenienza. Riferimento storico PRD `ART-002@1` |
| Mandato | `MAN-001@1`, PO simulato, redazione, verifica e giudizio P01 per il perimetro sotto. P02–P04 e implementazione fuori mandato |
| Vision adottata del caso | `ART-001@1` e `APP-201`, atto P00 simulato. Fonte per identità e finalità. [Contesto WP-009](../../examples/CASO-B-RITIRI.md) |
| Stato redazionale ed effetto | Candidato alla consegna @2. Nessun atto favorevole. DC-001 dispone l’annullamento simulato di questa esecuzione. |

Gli ID brevi risolvono al namespace `ritiri-fixture`. La Vision e il PRD hanno custodia separata per autorità informativa.

| Fonte | Provenienza nel caso | Obiettivo operativo |
| --- | --- | --- |
| SRC-001@1 | Vision P00 adottata, obiettivo 1, coordinare richiesta e stato | obiettivo-1 |
| SRC-002@1 | Vision P00 adottata, obiettivo 2, tracciare i passaggi | obiettivo-2 |
| SRC-203@1 | Richiesta operativa fittizia di indicare la conferma entro 30 s | obiettivo-1 |
| SRC-204@1 | Vincolo fittizio di correttezza, conferma soltanto su ricevuta del vettore. Alcune ricevute arrivano a 120 s | obiettivo-1 |
| SRC-205@1 | Decisione di accesso dei soli ruoli assegnati e controllo di tracciabilità | obiettivo-2 |
| SRC-206@1 | Contratto preliminare, comportamento di retry e ordine callback non forniti | obiettivo-2 |

## Obiettivi, attori, bisogni e perimetro

| Obiettivo | Esito operativo | Fonte e requisiti che lo coprono |
| --- | --- | --- |
| obiettivo-1 | Coordinare richiesta, stato e assegnazione fra operatore e autista | SRC-001@1, REQ-001@2, REQ-203@1 |
| obiettivo-2 | Tracciare passaggi, recupero e accessi per ruolo | SRC-002@1, REQ-002@2, REQ-204@1, REQ-205@1 |

Operatore richiede e gestisce eccezioni. Autista assegnato consulta il manifesto. Revisore dati legge la traccia autorizzata. Il vettore esterno produce le ricevute. Inclusi ritiro, conferma, rifiuto, timeout, ritento e riapertura di una richiesta. Esclusi pagamenti, ottimizzazione itinerari, gestione dispositivi e cancellazione irreversibile. Periodo di conservazione fuori decisione in questa iterazione, da definire con fonte e responsabile prima di un mandato che preveda cancellazione o archiviazione.

## Catalogo requisiti

| Requisito e tipo | Fonte e obiettivo | Attore | Contesto | Risultato richiesto | Criteri | Priorità e dipendenze |
| --- | --- | --- | --- | --- | --- | --- |
| REQ-001@2 · FR | SRC-203@1, obiettivo-1 | Operatore | Richiesta inviata, anche se il vettore risponde dopo 30 s | Mostrare la conferma finale entro 30 s dalla richiesta. | CA-01@2 | obbligatorio · REQ-203@1 |
| REQ-002@2 · FR | SRC-002@1, obiettivo-2 | Operatore e autista assegnato | Rifiuto o timeout per una richiesta in corso | Rendere distinguibile l’eccezione e consentire nuovo invio attribuibile senza doppia assegnazione. | CA-02@2 | obbligatorio · REQ-203@1 |
| REQ-203@1 · FR | SRC-204@1, obiettivo-1 | Operatore e autista | Per la stessa richiesta, ricevuta positiva assente o tardiva | Consentire lo stato confermato soltanto dopo ricevuta positiva verificata. | CA-03@1 | obbligatorio · nessuna dipendenza tra requisiti |
| REQ-204@1 · NFR · sicurezza e riservatezza | SRC-205@1, obiettivo-2 | Operatore, autista, revisore dati | Richieste e manifesti visibili nei rispettivi ambiti di ruolo | Rendere visibili all’autista solo i manifesti assegnati e al revisore soltanto la traccia necessaria. | CA-04@1 | obbligatorio · REQ-203@1 |
| REQ-205@1 · NFR · integrità e affidabilità | SRC-206@1, obiettivo-2 | Operatore e revisore dati | Callback duplicati o fuori ordine dopo timeout e nuovo invio | Conservare una sola assegnazione efficace per richiesta e ricostruire l’ordine delle decisioni osservabili. | CA-05@1 | obbligatorio · REQ-002@2, REQ-203@1 |

NFR attivi su prestazioni e timeout, sicurezza, riservatezza, integrità, affidabilità, recuperabilità e compatibilità con il contratto vettore. Usabilità e accessibilità del flusso restano da esaminare con gli operatori prima della correzione per una nuova consegna. Nessun modo offline richiesto per la conferma, causata da ricevuta remota. Portabilità, assistenza e budget di risorse non stabiliti per questo perimetro. La disponibilità del vettore resta una dipendenza aperta.

## Vincoli, regole, preferenze e priorità

- **Vincolo**. Il vettore fittizio è esterno e può restituire la ricevuta positiva a 120 s secondo SRC-204. Soltanto la ricevuta positiva consente conferma definitiva. Il ritento sicuro richiede chiarimento del contratto SRC-206.
- **Regola**. Visibilità secondo assegnazione e minimo di informazioni per ruolo da SRC-205. Indicatore frequente dello stato come preferenza dell’operatore.
- **Priorità**. REQ-001, 002 e 203 governano stato e recupero. REQ-204 e 205 limitano accessi impropri e doppi incarichi. L’aggiornamento anticipato «in attesa» è un’alternativa condizionata dall’atto del PO. Costi ignoti con dipendenza esterna. Rischio alto su assegnazione e lettura impropria.

## Criteri di accettazione e piano

| Criterio e requisito | Condizione e input | Metodo | Atteso, successo e fallimento | Prova futura e limiti | Fonte del giudizio |
| --- | --- | --- | --- | --- | --- |
| CA-01@2 · REQ-001@2 | Richiesta valida, anche con simulatore vettore a 120 s | Misura tra invio e conferma finale su orologio monotono | Conferma entro 30 s per ogni caso. Fallisce oltre soglia | Sequenza di eventi, clock e contratti del profilo | SRC-203@1 |
| CA-02@2 · REQ-002@2 | Richiesta rifiutata oppure in timeout. Operatore ritenta | Prova sintetica con sequenza di rifiuto e ritento attribuito | Errore esplicito e nuovo invio tracciato, al più una assegnazione. Fallisce se uno manca | Registro eventi e stato corrente, applicabile dopo chiarimento retry | SRC-002@1 |
| CA-03@1 · REQ-203@1 | Richiesta, ricevuta positiva al secondo 120 | Ispezione di stato prima della ricevuta e dopo | Prima della ricevuta lo stato non è confermato. Una conferma anticipata fallisce | Traccia di stato e ricevuta, ambiente simulato | SRC-204@1 |
| CA-04@1 · REQ-204@1 | Due autisti e due manifesti assegnati, un operatore e un revisore | Confrontare letture consentite/negate e campi presenti per ciascun ruolo | Autista accede solo ai propri manifesti, revisore vede soltanto la traccia ammessa. Ogni accesso o campo non autorizzato fallisce | Matrice ruoli, risposte osservate e dati sintetici | SRC-205@1 |
| CA-05@1 · REQ-205@1 | Due ricevute uguali e una in ritardo dopo nuovo invio | Riprodurre ordine e duplicati, confrontare identità di richiesta e cronologia | Al più una assegnazione efficace, storia attribuibile. Fallisce con doppioni o causa irricostruibile | Riproduzione con fonte vettore versionata da acquisire prima del giudizio | SRC-206@1 |

`VFY-201`–`VFY-205` sono piani per CA-01–05 sulla baseline PRD @2. L’esecuzione futura selezionerà oggetto software e ambiente, tester e prove. Il soddisfacimento dei cinque requisiti resta da valutare. I risultati sotto sono esclusivamente documentali.

## Dipendenze, rischi, ipotesi e questioni

- Caso di conflitto. Con ricevuta positiva al secondo 120, CA-01 richiede conferma entro 30 s e CA-03 la vieta prima del secondo 120. Al secondo 31 gli obblighi sono incompatibili. Alternativa 1, distinguere «in attesa» da «confermato», dotando entrambi di criteri. Alternativa 2, ridefinire la soglia o escludere il profilo tardivo con limiti chiari. Serve decisione del PO. Qualsiasi proposta tocca entrambi i requisiti e il flusso dei ruoli.
- Fattibilità incerta di ritento senza duplicati. Il responsabile vettore deve fornire semantica versionata dei callback e condizioni di ripetizione prima di un nuovo giudizio su REQ-205. Il revisore del dominio deve identificare eventuali obblighi esterni di conservazione prima di decidere in merito. Nessun accertamento legale svolto.

## Esecuzione di G-001

Identità `GR-001`, definizione `SDP::G-001@WP-010/P01-R1`, oggetto `ART-002@2`. IE assegnato ispeziona il PRD, le fonti e i casi limite. Le righe di seguito riportano le osservazioni documentali della simulazione. Per ogni controllo, metodo nella definizione G-001 e provenienza nel caso collegato. Gli esiti eseguiti collegano VFY, EV e VR con suffisso corrispondente a `1` + numero CHK nel registro. [Controlli definiti](../../../protocols/p01/G001-REQUIREMENTS-REVIEW.md)

| Check | Osservazione | Giudizio osservato e trattamento |
| --- | --- | --- |
| CHK-01 | Mandato MAN-001@1 copre la definizione per i tre ruoli e la valutazione documentale. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-02 | ART-001@1 e APP-201 risolvono Vision e adozione rispetto ai due obiettivi. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-03 | La mappa collega entrambi gli obiettivi a requisiti, inclusi timeout e accessi. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-04 | Le richieste contraddittorie hanno fonti distinte e la fonte vettore è qualificata preliminare. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-05 | Gli enunciati identificano attori, condizioni, segnali osservabili e alternative senza fissare UI. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-06 | Al secondo 31, CA-01 impone conferma e CA-03 la proibisce fino al secondo 120 per la stessa richiesta. | A · FAIL, VALID, prova sufficiente, NEGATIVO |
| CHK-07 | Per tutti e cinque i requisiti c’è un criterio esprimibile. I casi in conflitto sono registrati da CHK-06. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-08 | 30 s e 120 s sono dati del caso, con unità, origini e condizione. Si distingue obiettivo da limite. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-09 | Sono documentati sicurezza, accessi, affidabilità, integrità e categorie non attive. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-10 | I cinque obbligatori sono motivati. Le alternative aperte richiedono decisione. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-11 | Il comportamento del vettore su ritenti e ordine dei callback è ignoto e rende incerta la fattibilità preliminare di REQ-205. | A · INDETERMINATE, validità e sufficienza ignote, DUBBIO |
| CHK-12 | Vincolo conferma e preferenze d’aggiornamento sono attribuiti con effetto documentato. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-13 | L’assenza di dati su retry è attribuita ed esplicitata. Si richiede il contratto versione e la matrice di ripetizione. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-14 | La revisione fissa identità, ruoli, fonti, criteri, ipotesi e storia. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-15 | La traccia collega Vision, criteri, verifiche documentali, GR e decisione di annullamento. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-16 | I piani CA-01–05 hanno metodo ed evidenza attesa. Nessun risultato di software dichiarato. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-17 | Estensione del contesto illustrativo WP-009. Nessuna base prima giudicata con P01 su cui invocare riuso. | N motivato, ESCLUSO |

**AG02 · FAIL**, 14 controlli sostenuti, uno negativo, uno dubbio e uno escluso. Il difetto CHK-06 precede il dubbio indipendente di CHK-11. Nessuna copertura eccezionale locale. PRO è falsa.

## Traccia, decisioni e percorso

- Da Vision `ART-001@1` con L27 a PRD `ART-002@2`. Gli obiettivi e le fonti in tabella determinano con L01 i REQ esatti. L02 identifica il criterio di prodotto. Risalire dallo stesso criterio al requisito, alla fonte e alla Vision attraverso obiettivo, PRD e atto.
- L07 collega i CA di prodotto ai piani. L27 fissa PRD per il piano. Un piano senza oggetto software già prodotto non ha risultato. Le VFY documentali con oggetto PRD ricevono L08 e riferiscono il criterio **P01** con L07. L09–L11 collegano osservazioni di caso ed esito. L13 collega l’aggregato. L14 fissa lo Snapshot anteriore all’atto, L15 collega DC-001. L12 usa l’esito CHK-06 indicato. L24 collega il risultato negativo all’impedimento.
- RA simula TE00, TE01 e TE02. RI registra IMP-001 via TI01. TE03 rimane negata per PRO e LIB. Il PO simula l’annullamento con DC-001, TE14. RA registra TE13, E6 ANNULLATO. Restano distinti esito negativo del gate e atto umano. Per una correzione successiva occorrono decisione sulla contraddizione, chiarimento della dipendenza e titolo valido per operare.

## Storico e impatto

Riferimento storico `ART-002@1` nel contesto illustrativo WP-009. @2 esplicita il vincolo di conferma, i due obblighi in conflitto e gli accessi, censisce la dipendenza incerta. La proposta di distinguere attesa e conferma coinvolge PRD, Flow, Design System, TRD e piano. Riesaminare Data Architecture per integrità del manifesto e retry. Cambio solo proposto, con nuova base, prove e atti ancora da acquisire. Le risultanze negative e i limiti restano consultabili. Non si invoca riuso di esiti precedenti.
