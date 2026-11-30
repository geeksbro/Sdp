# Ritiri coordinati — Technical Requirements Document

**Simulazione documentale.** Tutti i ruoli, gli atti e gli esiti di prodotto sono fittizi. Le prove sono ispezioni dei documenti. [Registro di esecuzione](ESECUZIONE.md)

## Identità, ambito e fonti

`ritiri-fixture::ART-005@2` proposto, ordine 20, IE e custode simulati. Mandato MAN-012@1, Product Baseline `ritiri-fixture::ART-300@3`, Foundation e DEC-060/066/071. Vision `ritiri-fixture::ART-001@1`, PRD `ritiri-fixture::ART-002@3`, Flow `ritiri-fixture::ART-003@3` e DS `ritiri-fixture::ART-004@3` in vigore nel caso. [Data Architecture](DATA.md) · [Baseline di esperienza correttiva](EXPERIENCE-CORRETTA.md)

Richiesta, conferma su ricevuta, errori, ritento, impegno verso il vettore e letture attribuite. Nessuna cancellazione irreversibile o pagamento. Il PO ha espresso i vincoli di ruolo, perimetro del vettore e unicità del risultato nel perimetro illustrativo. IE ha redatto scelte e prove.

| REQ | CA | Contratto osservabile e fonte | Contratti tecnici | Impegno |
| --- | --- | --- | --- | --- |
| REQ-001@3 | CA-01@3 | INT-REVIEW / SEND / ACCEPT | CTR-SUBMIT, CTR-RECEIPT | Attesa entro soglia PRD e conferma solo a ricevuta positiva. |
| REQ-002@3 | CA-02@3 | INT-FAIL / RETRY | CTR-RETRY | Timeout e ritento sicuro attribuibile, niente doppia assegnazione. |
| REQ-203@1 | CA-03@1 | INT-ACCEPT | CTR-RECEIPT | Conferma finale solo dopo ricevuta positiva verificata. |
| REQ-204@1 | CA-04@1 | INT-DENY / DRIVERREAD / AUDIT | CTR-READ, CTR-AUDIT | Manifesti propri e audit privi di indirizzo. |
| REQ-205@2 | CA-05@2 | INT-REPEAT / RETRY / ACCEPT | CTR-RETRY, CTR-RECEIPT | Al più una assegnazione e storia attribuibile. |
| REQ-206@1 | CA-06@1 | INT-REVIEW / ABORT / SEND | CTR-SUBMIT | Consenso esplicito prima dell’impegno. Rientro senza invio. |

## Componenti e decomposizione

| CMP | Responsabilità | Motivazione | Confine | Dipendenze di controllo |
| --- | --- | --- | --- | --- |
| CMP-PORTAL | Superfici operatore e autista | Esporre soli dati e comandi di ruolo con stati da Flow | confine client | CMP-DOMAIN, CMP-AUDIT |
| CMP-DOMAIN | Gestione titolare delle richieste | Accertare titoli, conferme e rifiuti prima dell’effetto | servizio applicativo | CMP-AUTH, CMP-STORE, CMP-CARRIER |
| CMP-AUTH | Decisione di accesso per ambito | Applicare identità e privilegi di ruolo con negazione sicura | confine fidato | nessuna interna |
| CMP-STORE | Commit locale di richiesta ed eventi | Conservare richiesta, tentativi e storia senza duplicati interni | confine store autorevole | nessuna interna |
| CMP-CARRIER | Integrazione con vettore | Adattare contratti esterni, ritardi e ripetizioni | confine esterno CON-301 | nessuna interna |
| CMP-AUDIT | Proiezione minima di audit | Offrire solo sequenza, atti e stato pertinenti al revisore autorizzato | servizio applicativo | CMP-AUTH, CMP-STORE |

Client e servizio hanno autorità distinte. L’autorizzazione scatta prima della proiezione o dell’impegno. Il servizio comunica con il confine vettore e conserva richieste, tentativi e storia in archivio. Audit legge una vista ristretta. Rientro da sessione scaduta, comunicazione tardiva ed errore preservano confini e stato pertinente.

La ricevuta attraversa il confine come evento asincrono in ingresso. Il verso informativo del callback è distinto dalle dipendenze statiche dei componenti. CTR-RECEIPT fissa correlazione, ordine, fine dell’effetto e trattamento del risultato tardivo. Il confine CTR-RETRY resta incompatibile con questa strategia finché può avviare un nuovo impegno.

## Contratti tecnici

| CTR@1 | Tipo | Chiamante | Responsabile | Prima e input | Evento | Rivalutazione | Effetto | Dopo e output | Errori e recupero | Autorizzazione | Dati | Condizioni |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CTR-SUBMIT | osservabile | CMP-PORTAL | CMP-DOMAIN | Richiesta in bozza, ruolo operatore e riepilogo identificato | Conferma invio | Ricontrolla sessione, identità richiesta e conferma esatta | Registra accettazione locale e prenotazione di un impegno | Stato in attesa entro 30 s secondo PRD. Se la ricevuta esterna è ancora ignota, l’attesa resta distinguibile dalla conferma | Se esito ignoto non emette conferma definitiva. Ritorno senza invio dalla bozza | Solo operatore assegnato | ENT-RICHIESTA.id, ENT-RICHIESTA.state | performance, irreversible |
| CTR-RECEIPT | esterno | CMP-CARRIER | CMP-DOMAIN | Esiste un impegno e una richiesta correlata | Ricevuta positiva o esito non terminale | Validità, correlazione, ordine e assegnazione corrente | Processa una sola ricevuta valida per effetto interno, registra storia | Confermato dopo ricevuta positiva attribuita. Esito tardivo non riapre un impegno | Timeout con stato esito ignoto, recupero dopo interrogazione entro contratto | Identità di servizio attribuita e verifica del dato | ENT-TENTATIVO.external_key, ENT-EVENTO.sequence, ENT-RICHIESTA.state | temporal, recovery |
| CTR-RETRY | esterno | CMP-DOMAIN | CMP-CARRIER | Richiesta in attesa o in errore con ultimo tentativo noto | Comando di ritento dopo ritardo | Il candidato considera sufficiente il timeout locale senza verificare l’esito esterno | Emette un nuovo impegno con una chiave esterna diversa | Il vettore può associare un secondo impegno alla stessa richiesta | Ripristino locale non annulla un impegno esterno già accettato | Operatore attribuito e ambito richiesta | ENT-TENTATIVO.external_key, ENT-RICHIESTA.id | repeat, conflict, recovery |
| CTR-READ | osservabile | CMP-PORTAL | CMP-DOMAIN | Ingresso autista e contesto incarico | Richiesta manifesto | Ruolo attivo e assegnazione corrente | Proietta campi ammessi dell’incarico corrente | Dati propri oppure rifiuto senza esposizione | Sessione persa o ruolo fuori assegnazione riporta al percorso previsto | Solo autista assegnato | ENT-RICHIESTA.assignee, ENT-RICHIESTA.address | authorization |
| CTR-AUDIT | osservabile | CMP-PORTAL | CMP-AUDIT | Ruolo revisore con ambito audit | Richiesta sequenza della traccia | Ricontrolla scope e accesso | Proietta atti, ordine e stato senza indirizzo | Esito minimo e rientro a indice | Nessun dato dell’incarico fuori scope e accesso negato se necessario | Solo revisore autorizzato | ENT-EVENTO.sequence, ENT-RICHIESTA.state | authorization |
| CTR-COMMIT | interno | CMP-DOMAIN | CMP-STORE | Richiesta e revisione persistente note | Decisione locale dopo esito attribuito | Confronta revisione e unicità interna | Commit atomico di evento e stato, nessun invio al vettore in questa transazione | Versione intera o conflitto rifiutato | Nessuna sovrascrittura silenziosa e nessun dato orfano | Ruolo di servizio minimo | ENT-RICHIESTA.id, ENT-RICHIESTA.rev, ENT-EVENTO.sequence | atomic, conflict, partial, recovery |

Contratti a prima revisione, versioni esatte nelle righe, compatibilità per revisioni correnti della coppia TRD/Data. I limiti osservabili rimandano a PRD e Flow. CTR-SUBMIT conserva la conferma esplicita e il rientro prima dell’effetto. Il limite di 30 s governa solo riscontro provvisorio. La nuova chiave di CTR-RETRY è l’alternativa incompatibile mantenuta nel candidato per esercitare G-003. Il requisito di un solo risultato e la verifica dell’esito restano adottati.

| Ordine nel controesempio sintetico | Fatto nello stesso contesto di richiesta R | Conseguenza |
| --- | --- | --- |
| 1 | Il vettore accetta K1 e la risposta non arriva entro il tempo locale | Il servizio osserva un timeout. L’esito esterno è ancora ignoto a livello locale |
| 2 | CTR-RETRY invia K2 senza risolvere K1 | Il contratto fittizio distingue le due chiavi e ammette un secondo impegno |
| 3 | Arrivano le due ricevute | R ha due impegni esterni. Il commit atomico locale non può annullare quello già effettuato |

Il confronto sostiene CHK-03, CHK-07, CHK-13 e CHK-17 come difetti documentali per REQ-002@3 e REQ-205@2.

## Tecnologie, qualità e decisioni

| DECISION | Problema | Alternative | Fonte e criteri | Scelta proposta | Conseguenze e riesame | Fattibilità |
| --- | --- | --- | --- | --- | --- | --- |
| DEC-501 | Identità di impegno durante ritento | Chiave persistente unica e controllo esito, nuova chiave a ogni retry, registrazione manuale del caso incerto | CA-02/05, confine vettore e una sola assegnazione | Candidato propone nuova chiave dopo timeout per sbloccare tentativo | Rischio confermato di doppio impegno nel controesempio sintetico. Proposta rifiutata. Decidere identità stabile e riconciliazione se autorizzati | INCOMPATIBLE |
| DEC-502 | Ordine e custodia degli eventi | Archivio transazionale locale al servizio, distinzione di processi, sola memoria volatile | Storia, ruoli e recupero secondo CA-04/05 | Store relazionale per dominio, interfaccia comune senza dipendere da sintassi o linguaggio | Riduce i commit distribuiti dentro il dominio. Costi e capacità del runtime da stimare. Rivalutare al cambio contratto o profilo di carico | DOCUMENTED |

Le scelte hanno titolarità nel TRD con una sola chiave DECISION e SNAP anteriore nel registro. L’IE propone, il giudizio competente determina efficacia nel caso. Rischi e dipendenze in tabella, costo e compatibilità operativa da verificare prima del lavoro dipendente. CON-301 è una fonte fittizia alla revisione indicata nel PRD correttivo. La decisione di ritentare con chiave diversa è respinta dal confronto documentale. Il confine esterno resta da provare solo dopo correzione.

| NFR o rischio PRD | CTR | Impegno | Metodo futuro |
| --- | --- | --- | --- |
| REQ-001@3 | CTR-SUBMIT | Soglia di 30 s per esito provvisorio. Conferma solo su ricevuta. | Piano temporale in due scenari compreso vettore dopo 120 s |
| REQ-204@1 | CTR-AUDIT | Proiezione per ruolo senza indirizzo nel ruolo revisore. | Piano separato di accessi autorizzati e negati |
| REQ-205@2 | CTR-RETRY | Un solo impegno per richiesta. Contratto candidato incompatibile. | Controesempio documentale e prova futura dopo correzione |

## Sicurezza e dati

| SEC | Attore | Dati | Controllo | Stato |
| --- | --- | --- | --- | --- |
| SEC-01 | autista | manifesto | limitare accesso a incarico corrente, riesaminare perdita sessione | PROGETTATA |
| SEC-02 | revisore | audit | solo sequenza e stato, escludere indirizzo dal contratto e dalla proiezione | PROGETTATA |
| SEC-03 | servizio | credenziale del vettore | custodia riservata nel perimetro di servizio. Riferimento a un segreto senza valori in configurazione condivisa o log | PROGETTATA |

Il confine client–servizio e il confine vettore hanno titoli distinti. Validare input e correlazioni al confine, conservare segreti fuori dalle viste di progetto, limitare proiezioni e log. Valutare minacce di doppio impegno, visibilità oltre ruolo e revoca delle credenziali con owner di servizio.

Gli applicatori di integrità e le regole autorevoli sono risolti nella [Data Architecture](DATA.md). La UI orienta il recupero senza governare l’invariante.

## Verifiche, interfaccia e storia

| VFY | Tipo pianificato | Criterio | Metodo previsto | Evidenza futura |
| --- | --- | --- | --- | --- |
| VFY-360 | SOFTWARE | CA-01@3 | Osservare ricezione locale entro soglia e separare risposta di vettore | Cronologia pertinente ed esito |
| VFY-361 | SOFTWARE | CA-02@3 | Simulare risposta persa, verifica esito e retry sicuro dopo correzione | Sequenza e conteggio assegnazioni |
| VFY-362 | SOFTWARE | CA-03@1 | Provare assenza e ricevuta tardiva prima dello stato confermato | Registro del profilo e del risultato |
| VFY-363 | SOFTWARE | CA-04@1 | Ricostruire accessi tra ruoli e proiezioni di audit | Tracce e campi osservati |
| VFY-364 | POC | CA-05@2 | Confermare compatibilità della correlazione dopo correzione con vettore sintetico | Oggetto e profilo della prova futura |
| VFY-365 | SOFTWARE | CA-06@1 | Esercitare riepilogo, abbandono e conferma unica | Osservazioni e risultato |
| VFY-366 | MIGRATION | CA-05@2 | Provare backfill, ripetizione e confronto di identità e relazioni su copie | Riscontro di perdita, backup e recupero su copie future |

@2, prima specifica P03 di questo perimetro. Riferimenti concettuali WP-009 restano storici. Il futuro P04 può leggere componenti, vincoli e piani esatti nella coppia con condizioni e questioni aperte. Le prove empiriche previste richiedono titolo, ambiente e oggetto specifici.
