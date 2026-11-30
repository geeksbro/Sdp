# Turni personali su iOS — Technical Requirements Document

**Simulazione documentale.** Tutti i ruoli, gli atti e gli esiti di prodotto sono fittizi. Le prove sono ispezioni dei documenti. [Registro di esecuzione](ESECUZIONE.md)

## Identità, ambito e fonti

`turni-fixture::ART-005@2` proposto, ordine 20, IE e custode simulati. Mandato MAN-012@1, Product Baseline `turni-fixture::ART-300@2`, Foundation e DEC-060/066/071. Vision `turni-fixture::ART-001@1`, PRD `turni-fixture::ART-002@2`, Flow `turni-fixture::ART-003@2` e DS `turni-fixture::ART-004@2` in vigore nel caso. [Data Architecture](DATA.md) · [Flow adottato WP-011](../../../experience/examples/turni/FLOW.md)

Turni personali esistenti, iOS locale, consultazione e correzione anche offline. Dati di prova sintetici. Inserimento iniziale, cancellazione e sincronizzazione esclusi. Il PO ha espresso il vincolo di iOS locale e assenza di trasmissione nel perimetro illustrativo. IE ha redatto scelte e prove.

| REQ | CA | Contratto osservabile e fonte | Contratti tecnici | Impegno |
| --- | --- | --- | --- | --- |
| REQ-001@2 | CA-01@2 | INT-OPEN / READ / MISS / EMPTY | CTR-READ, CTR-EMPTY | Lettura e assenza accertata. Tempo di consultazione 8 s nelle condizioni PRD. |
| REQ-102@1 | CA-02@1 | INT-EDIT / BAD / SAVE | CTR-EDIT | Convalida nello stesso giorno e conserva identità e nota. |
| REQ-103@1 | CA-03@1 | INT-OPEN / EDIT / SAVE | CTR-READ, CTR-EDIT | Locale e disponibile senza rete. Nessuna trasmissione di turni. |
| REQ-104@1 | CA-04@1 | Compiti TASK-01–03 · AX-01/02 | CTR-READ, CTR-EDIT, CTR-RECOVER | Riscontri semantici a presentazione con nome, stato e valore previsti dal DS. |
| REQ-105@1 | CA-05@1 | INT-INTR / RESUME | CTR-EDIT, CTR-RECOVER | Ultimo commit intero o precedente al riavvio, senza note perse. |

## Componenti e decomposizione

| CMP | Responsabilità | Motivazione | Confine | Dipendenze di controllo |
| --- | --- | --- | --- | --- |
| CMP-UI | Presentazione e riscontri accessibili | Rendere leggibile esito del dominio secondo Flow e DS | app locale | CMP-DOMAIN |
| CMP-DOMAIN | Validazione e decisione sul turno | Applicare intervallo, distinguere riposo, governare revisione e recupero | app locale | CMP-STORE |
| CMP-STORE | Custodia e commit locale | Conservare identità, nota e record intero tramite confine atomico | app locale | nessuna interna |

Un solo processo di prodotto. La presentazione invia richiesta con contesto al dominio. Il dominio valuta modifiche e letture e accede al custode locale. Il ritorno contiene stato, errore, revisione e dati consentiti, senza accesso diretto della UI al supporto. Gli stati solo di presentazione sono volatili.

## Contratti tecnici

| CTR@1 | Tipo | Chiamante | Responsabile | Prima e input | Evento | Rivalutazione | Effetto | Dopo e output | Errori e recupero | Autorizzazione | Dati | Condizioni |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CTR-READ | osservabile | CMP-UI | CMP-DOMAIN | Identità di selezione e contesto di richiesta | Lettura richiesta riferita all’ultima selezione | Controlla risultato e ambito della selezione | Legge snapshot coerente del dominio | Turno corrente con identità, orari e nota o assenza esplicita, senza modifica | Errore distinto da assenza. Indica ritorno al contesto precedente | Accesso a turni del dispositivo | ENT-TURNO.id, ENT-TURNO.day, ENT-TURNO.note | offline, performance |
| CTR-EMPTY | osservabile | CMP-UI | CMP-DOMAIN | Vista ST-LIST con precedente lettura e contesto di richiesta | Conclusione di nuova lettura attribuita al suo contesto | Assenza certa dalla nuova lettura pertinente. Risposta tardiva, parziale o errore non la dimostrano | Pubblica vuoto. Distingue riposo esplicito da dato mancante | ST-EMPTY solo per lettura pertinente vuota | Mantieni precedente contesto utilizzabile e indica errore o attesa | Nessuna modifica ai dati persistenti | ENT-LETTURA.contesto, ENT-LETTURA.esito | temporal |
| CTR-EDIT | interno | CMP-DOMAIN | CMP-STORE | ID e revisione nota, orari proposti, nota mantenuta | Salva la modifica sul turno esistente | Intervallo valido nello stesso giorno, versione corrente e identità immutata | Commit atomico di orari, revisione e nota. Effetto singolo sulla stessa modifica | Conferma dopo il commit con lo stesso ID e la nota | Revisioni discordanti o scrittura fallita preservano l’ultimo intero. Rileggi prima di ritentare | Solo attore locale, nessuna trasmissione | ENT-TURNO.id, ENT-TURNO.start, ENT-TURNO.end, ENT-TURNO.note, ENT-TURNO.rev | atomic, conflict, offline, partial, repeat |
| CTR-RECOVER | interno | CMP-DOMAIN | CMP-STORE | Riapertura con archivio locale e un esito precedente registrato | Riapri dopo conferma o interruzione | Identifica ultima versione intera e accesso consentito | Rende disponibile il record intero corrente o precedente, senza scritture derivate | Identità e nota utilizzabili. Un esito confermato resta disponibile | Se risorsa non leggibile, comunica errore e recupero autorizzato | Riservatezza locale entro profilo del dispositivo | ENT-TURNO.id, ENT-TURNO.note, ENT-TURNO.rev | recovery, offline |

Contratti a prima revisione, versioni esatte nelle righe, compatibilità per revisioni correnti della coppia TRD/Data. I limiti osservabili rimandano a PRD e Flow. La latenza è fissata in CA-01@2. Una modifica concorrente si rifiuta con rilettura e un tentativo con stessa modifica rimane singolo. Interruzione prima del commit può lasciare l’ultima versione intera. La cancellazione di turni e il retry remoto sono esclusi.

## Tecnologie, qualità e decisioni

| DECISION | Problema | Alternative | Fonte e criteri | Scelta proposta | Conseguenze e riesame | Fattibilità |
| --- | --- | --- | --- | --- | --- | --- |
| DEC-501 | Archivio locale con commit intero | File con sostituzione indivisibile, database locale con transazioni, servizio remoto | CA-02/03/05, mantenimento note, rischio scritture e assenza rete | Database SQLite locale nel profilo fittizio, porta di persistenza. Swift come scelta iOS del caso, toolchain esatta da fissare per iOS 18 | Macchina di commit locale più semplice per questo caso. Rischi su ripristino, API effettive e configurazione del backup. Rivalutare al cambio target o recupero | DOCUMENTED |

Le scelte hanno titolarità nel TRD con una sola chiave DECISION e SNAP anteriore nel registro. L’IE propone, il giudizio competente determina efficacia nel caso. Rischi e dipendenze in tabella, costo e compatibilità operativa da verificare prima del lavoro dipendente. La fonte descrive l’atomicità di una transazione SQLite e le assunzioni della configurazione a cui si riferisce. Compatibilità, modalità di journaling e comportamento sul dispositivo richiedono riscontri propri. [SQLite, Atomic Commit](https://www.sqlite.org/atomiccommit.html)

| NFR o rischio PRD | CTR | Impegno | Metodo futuro |
| --- | --- | --- | --- |
| REQ-001@2 | CTR-READ | 8 s secondo CA-01@2. Il TRD lascia la soglia nella fonte. | Benchmark su software futuro, profilo WP-010, misure e limiti |
| REQ-103@1 | CTR-EDIT | Offline e nessuna trasmissione. | Prove con rete assente e osservazione pertinente con rete |
| REQ-104@1 | CTR-RECOVER | Riscontro del dominio reso disponibile a UI e focus secondo AX. | Prova futura VoiceOver e stati pertinenti |
| REQ-105@1 | CTR-RECOVER | Versione intera o precedente, nota e ID preservati. | Prova di interruzione, confronto controllato |

## Sicurezza e dati

| SEC | Attore | Dati | Controllo | Stato |
| --- | --- | --- | --- | --- |
| SEC-01 | lavoratore | turni locali | accesso su profilo locale del dispositivo, nessun account esterno | PROGETTATA |
| SEC-02 | presentazione | contesto volatile | non registrare note o orari in log di diagnostica | PROGETTATA |

Il confine di fiducia attraversa l’accesso al profilo locale e la custodia dello store. Il dispositivo o backup di sistema richiedono condizioni e limiti espliciti. Nessuna credenziale di vettore o API. Rischi valutati di perdita dopo interruzione, accesso locale e log indebiti.

Gli applicatori di integrità e le regole autorevoli sono risolti nella [Data Architecture](DATA.md). La UI orienta il recupero senza governare l’invariante.

## Verifiche, interfaccia e storia

| VFY | Tipo pianificato | Criterio | Metodo previsto | Evidenza futura |
| --- | --- | --- | --- | --- |
| VFY-360 | POC | CA-05@1 | Provare capacità di commit e recupero del supporto locale sul profilo iOS di caso | Configurazione, sequenza di arresto, revisioni e riscontro, solo dopo titolo |
| VFY-361 | BENCHMARK | CA-01@2 | Misurare tempo da selezione a dettaglio nel campione dichiarato | Profilo, tempo, campione e osservazioni future |
| VFY-362 | SOFTWARE | CA-02@1 | Confrontare intervallo, identità e nota in modifica valida, invalida o concorrente | Registri e campioni sintetici |
| VFY-363 | SOFTWARE | CA-03@1 | Provare compiti offline e flusso dati in profilo con rete | Versione, azioni, ambiente e riscontro |
| VFY-364 | SOFTWARE | CA-04@1 | Provare lettura e modifica con VoiceOver secondo CA-04 | Checklist, osservazioni e ambiente |
| VFY-365 | SOFTWARE | CA-05@1 | Collegare interruzione, riapertura e record osservati | Versioni e confronto degli esiti |
| VFY-366 | SOFTWARE | CA-01@2 | Osservare lettura nominale, stato vuoto e risposta tardiva | Versione, condizioni e note del percorso |

@2, prima specifica P03 di questo perimetro. Riferimenti concettuali WP-009 restano storici. Il futuro P04 può leggere componenti, vincoli e piani esatti nella coppia con condizioni e questioni aperte. Le prove empiriche previste richiedono titolo, ambiente e oggetto specifici.
