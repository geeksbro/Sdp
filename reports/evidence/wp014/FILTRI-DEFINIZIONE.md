# Quanti giorni ha il filtro? — definizione proporzionata

Caso originale e fittizio. Tutti gli accertamenti sui documenti sono dell’agente autore. Le persone, i mandati, le revisioni e le approvazioni riportati per esercitare la metodologia sono **simulati**. Le verifiche di prodotto sono future.

## Indice, baseline e contributi

Namespace `filtri`. Il PO simulato Ada assume obiettivi e titoli. IE A redige e osserva. AV/RA B indice per operazione e controlla i passaggi. RV C è assegnato indipendentemente nella simulazione. AP D è umano simulato e distinto da autori ed evidenze. Tutti hanno lo scope di definizione assegnato, senza rete, interventi sul prodotto o accessi esterni. `filtri::BASE@6` fissa le sette revisioni logiche sotto, le norme Foundation e le adozioni DEC-060/066/071/076/081. Storia append-only nell’[esecuzione](FILTRI-ESECUZIONE.md). Custodia e responsabilità di ogni sezione sono logiche, anche in un file unico. Profilo personale, un solo utente, un dispositivo, un record. Le sezioni condividono accesso, unità di manutenzione e scope; separazione fisica tornerebbe utile con flussi, custodi o permessi diversi.

## Product Vision

`filtri::VISION@1`, MAN-F0, custode PO, proposta fissata a ordine 3 e adottata nel caso da APP-F0. L’idea era «Non ricordo quando ho cambiato il filtro della caraffa». SRC-F0 registra una dichiarazione simulata, senza ricerca esterna. Il problema è l’incertezza alla successiva consultazione, che induce a stimare la data. Il rimedio attuale sono promemoria generici, difficili da riconciliare con sostituzioni effettive. Missione e promessa PIL-F0: aiutare una persona a ricordare l’ultima sostituzione effettiva e interpretarne la data, con un gesto semplice e autonomia offline. Prima versione per una sola caraffa domestica, nessun account. Non prescrive qualità dell’acqua o vita utile reale.

O-F1, trovare quando è stato sostituito il filtro e se è raggiunto il termine scelto. O-F2, aggiornare il ricordo con una conferma chiara e coerente. Risultato concettuale: un utilizzatore rilegge una data registrata e distingue attesa, termine raggiunto e dato assente. Ipotesi H-F1: la superficie unica riduce la ricerca. Persona interessata: abitante che esegue entrambe le operazioni; condivisione esclusa. Alternativa valutata: etichetta cartacea più calendario, che evita software ma richiede due registrazioni. PO sceglie una singola superficie locale con data e stato, senza ricerca di efficacia né scelta tecnologica vincolante.

## Product Requirements Document

`filtri::PRD@1`, MAN-F1, IE A con custodia requisiti, ordine 13. Dipende da VISION@1/APP-F0. Tutti i requisiti seguenti sono obbligatori nel perimetro personale. Costo ignoto, nessuna data assegnata. Rischi e impegni tecnici riportati alla fonte.

| REQ e fonte | Capacità e limite | CA, caso e metodo futuro |
| --- | --- | --- |
| REQ-F1@1 FR · SRC-F1, O-F1 | Mostra ultima data e stato; dopo 30 giorni civili scelti nel caso il termine è raggiunto. Senza data mostra «Nessuna data registrata». Una data futura indica anomalia. Niente allarmi. | CA-F1@1 · ultima 1 marzo a mezzanotte locale, snapshot date 30 marzo, 31 marzo, 1 aprile e 28 febbraio. Test tabellare attende 29/30/31 giorni e rispettivi stati, anomalia per data futura; un disaccordo fallisce. Osservare testo, giorno e condizione. |
| REQ-F2@1 FR · SRC-F2, O-F2 | Registra solo con conferma esplicita nella data civile del gesto. Annullamento mantiene la precedente. Ripetizione nello stesso giorno conserva la stessa registrazione effettiva. | CA-F2@1 · annulla, poi due conferme il 31 marzo, verifica stato e record dopo ciascuna. Fallisce se annullare scrive o se si producono due mutazioni effettive lo stesso giorno. |
| REQ-F3@1 NFR · SRC-F3, O-F1/2 | Stato e sostituzione disponibili offline. Scrittura interrotta preserva un intero. I due compiti si possono svolgere via tastiera e stato percepibile senza colore. | CA-F3@1 · senza rete, test da tastiera e riapertura con scrittura interrotta prima/dopo commit. Osserva assenza di web richiesto, focus, testo e record coerente. Fallisce un compito bloccato o un record parziale. |

Fonte SRC-F1 è la durata promemoria scelta dal PO come esempio, non una durata di sicurezza. SRC-F2 è l’accettazione esplicita della conferma per evitare una sostituzione registrata per errore. SRC-F3 è l’uso in cucina offline e con tastiera, vincolo preciso confermato nel caso. Priorità, dipendenze REQ-F3→F1/F2 e cambi sono governati qui. Nessun budget numerico di velocità o carico: un record, consultazione su azione, nessun requisito di prestazioni del PO; riesame se orientamento o latenza ostacolano il compito. Disponibilità locale, integrità, riservatezza, accessibilità e recupero applicabili. Compatibilità limitata al profilo del singolo browser locale scelto dal TRD; supporto multipiattaforma, manutenzione per terzi, account, sincronizzazione e importazione sono fuori perimetro. Prova di recupero e riservatezza rimangono nel piano, senza misure.

## Application Flow

`filtri::FLOW@1`, MAN-F2, custodia esperienza, ordine 23. PRD@1/APP-F1. Un attore locale vuole prima leggere lo stato e poi eventualmente confermare una sostituzione. J-F1 entra e legge data/stato; J-F2 passa a conferma e torna allo stato da cui è partito. Niente link esterni, credenziali o contesti multipli. Informazione prioritaria: stato e data prima dell’azione.

| Superficie, stato | Evento e guardia | Effetto e destinazione, ritorno | PRD e resa |
| --- | --- | --- | --- |
| VIEW-F1 riepilogo, ST-INIT | Apri o ritorna, leggi record/clock | Stato ST-EMPTY con assenza certa, ST-WAIT se prima del termine, ST-DUE al termine, ST-ERROR su errore o data futura. Il rientro rilegge. | CA-F1, CMP-F-STATUS |
| VIEW-F1, ST-EMPTY/WAIT/DUE | Attiva «Registra sostituzione» | ST-CONFIRM in VIEW-F2, focus sul titolo e conferma/annulla. Nessuna scrittura. | CA-F2, CMP-F-CONFIRM |
| VIEW-F2, ST-CONFIRM | Annulla o Esc | Ritorna allo stato di origine con focus sull’azione. | CA-F2, CMP-F-CONFIRM |
| VIEW-F2, ST-CONFIRM | Conferma mediante azione esplicita; clock e store disponibili | Su successo ST-WAIT, annuncio di successo dopo commit e focus nel riepilogo. Replay dello stesso giorno ripresenta l’esito corrente. Su guasto ST-ERROR e conserva stato precedente disponibile. | CA-F2/03, CMP-F-STATUS |
| VIEW-F1, ST-ERROR | Richiedi nuova lettura dopo il guasto | Prima di un nuovo invio accerta stato effettivo, nessuna scrittura implicita. | CA-F3, CMP-F-STATUS |

Accesso a VIEW-F2 solo dalla prima vista e con gesto attribuito allo stesso utente. Mancanza di record significa ST-EMPTY, clock non valido o record non leggibile significa ST-ERROR. Chiusura e rientro vanno verificati mediante CA-F3. Nessuno stato si attribuisce a colore o animazione.

## Design System

`filtri::DS@1`, MAN-F2, custodia resa, ordine 23. Coppia con FLOW@1 e PRD@1. Resa sobria, gerarchia e riscontro testuale prima del segnale cromatico perché CA-F3 si esercita senza colore. Layout a una colonna, stato e data prima dell’azione; elementi nativi per tastiera e focus. Usa misure testuali di sistema, due livelli (titolo e corpo), spaziatura base in rem. Contrasto da verificare in profilo chiaro previsto con dimensioni reali. Tema aggiuntivo non offerto. Icone, ombre, illustrazioni e forme distintive non servono; moti assenti. Il testo cresce, ritorna a capo e non tronca stato/azione. Opzione valutata: codici cromatici da soli, respinta per CA-F3.

| Token o componente | Regola di resa |
| --- | --- |
| P-F-INK, P-F-PAPER, P-F-GAP | colore #202020, colore #FFFFFF, dimensione 1 rem |
| T-F-TEXT, T-F-BG, T-F-GAP | Alias alle rispettive primitive nel profilo chiaro. Bordo/focus nativo visibile senza sostituzione. |
| CMP-F-STATUS | Usa testo/stato e data nell’ordine Flow, live region non intrusiva al ritorno di un esito. Varianti assente, attesa, raggiunto ed errore, tutte con parole. |
| CMP-F-CONFIRM | Gruppo titolo/azione/conferma/annulla, layout a flusso. Il criterio di successo/diniego rimane nel Flow. |

## Technical Requirements Document

`filtri::TRD@1`, MAN-F3, custode tecnico, ordine 33. Legge PRD/Flow/DS adottati dal caso. CMP-F-VIEW rende, CMP-F-RULE applica, CMP-F-STORE governa commit/lettura. VIEW → RULE → STORE è unidirezionale. L’orologio di piattaforma fornisce giorno e zona civile allo snapshot. Contratto locale tra componenti senza credenziali o sistemi remoti. ADR-F1 valuta dati in memoria (perdita al riavvio), file esportato (custodia più onerosa) e record transazionale locale. Seleziona candidato browser locale con IndexedDB, soggetto a P-F-COMMIT su profilo ancora da fissare. Snapshot ADR-F1 fissa PRD e alternative al suo giudizio. Nessun uso affidabile su dispositivo derivato da questa scelta.

| Contratto | Before → evento → rivaluta → effetto → dopo | Invariante e prova |
| --- | --- | --- |
| CTR-F-READ | Vista aperta, record o assenza e clock da Data → leggi → record intero/date comparabili e nessuna data futura → derivazione senza scrittura → proietta data/stato o errore secondo Flow. | INV-F1, CA-F1, prove clock deterministico e record non leggibile. |
| CTR-F-WRITE | Conferma, day e rev correnti → conferma locale → valida clock e revisione → commit unico se day diverso, no-op al replay già riuscito → conferma dopo commit. Su conflitto rileggi, su guasto conserva ultimo intero. | INV-F1/2, CA-F2/3, verifica reset, concorrenza e atomicità. |
| CTR-F-RECOVER | Riapertura dopo interruzione → apri → accerta commit e leggibilità → ultima versione intera senza scritture → proietta o errore e ripresa controllata. | INV-F2, CA-F3, arresto prima/dopo e nuova lettura. |

Riservatezza per utente del dispositivo, niente dati o eventi in rete, niente autenticazione applicativa aggiunta. Vincolo CA-F3 sostiene resa nativa e risorse locali. Risorse binarie esterne, migrazioni pregresse e ingressi di rete inattivi. Modalità privata o dati cancellati da browser possono perdere disponibilità; esplicitare limite e verificare P-F-COMMIT nel profilo scelto prima dell’uso dello store. Il prodotto non promette recupero da cancellazione esplicita del dispositivo.

## Data Architecture

`filtri::DATA@1`, MAN-F3, custodia dati, ordine 33. Coppia con TRD@1. ENT-FILTER è un record al massimo, chiave locale costante `current`, nessun record prima della prima conferma. day è data civile locale di sostituzione, precisione giorno, obbligatoria se presente, senza default, fonte gesto confermato e clock di quell’evento. rev è intero positivo crescente gestito dal commit, senza reset su replay. Nessun dato sensibile condiviso, record personale locale. CLOCK-F è volatile, giorno civile sorgente di piattaforma, zona corrente, disponibilità esplicita. Il confronto usa differenze fra date civili, anche se varia il fuso, e una data futura va resa come anomalia. Il valore derivato non è persistito. Durata fino a sostituzione o cancellazione locale da piattaforma. Nessuna migrazione da dati preesistenti, backup o sincronizzazione.

| Invariante e responsabilità | Vincolo, applicatore e prova futura |
| --- | --- |
| INV-F1 · custode Data | Un solo record, day/rev attribuiti, derivazione senza mutazione. RULE valida e STORE assicura vincolo. Verificatore confronta CA-F1/2 e assenza di record. |
| INV-F2 · custode Data | Ultima versione intera e crescita di rev solo per commit effettivo; no-op su stessa data. STORE applica atomicità, conflitto e recupero. Verificatore prova CA-F2/3. |

## Implementation Plan

`filtri::PLAN@1`, MAN-F4, custodia piano, ordine 43. Risolve VISION, PRD, FLOW, DS, TRD e DATA esatti. Scope limitato a lettura, conferma, recupero, profilo locale. Il profilo di prova e i titoli richiedono atti ulteriori. Stime e capacità UNKNOWN fino a prova; competenze UI accessibile e test storage browser. Rischio R-F1 perdita dati per profilo browser, verificatore assegnato in futuro a P-F-COMMIT; regole di arresto sotto. Decisione STEP-F: un incremento integrato dopo l’accertamento del profilo; dividere lettura/scrittura in unità concorrenti aumenterebbe i dati comuni e il costo del consenso sullo store.

| Unità e controllo | Precedenza e DoR | Confine, DoD futura, prove e stop |
| --- | --- | --- |
| UNIT-F-PROFILE · verificatore futuro | Pronta a livello documentale, prima chiedere titolo e ambiente esatti | Isolare profilo e synthetic store. Dimostrare o confutare P-F-COMMIT su compatibilità, accesso e arresto. Arresto se ambiente o autorizzazione non chiariti. |
| UNIT-F-SLICE · IE futuro | PROFILE, P-F-COMMIT risolto, versione corrente e mandato esplicito | Percorso integrato CMP-F-VIEW/RULE/STORE. Prima fissare schema, stima e prove. Dopo passano VFY-F1/2/3 sul profilo, integrazione interna e recupero; ripristina base se fallisce. Arresto se commit, rientro o autorità sono incerti. |

VFY-F1 funzionale su CA-F1 con dati e clock fittizi, VFY-F2 unità e ripetizione su CA-F2, VFY-F3 integrazione/offline/tastiera e recupero su CA-F3. Oggetto futuro, esecutore assegnato in futuro, dati sintetici, registro risultati atteso. Tutti PLANNED e privi di L08/L09/L11. L07 identifica CA e L27 i documenti del contesto. A cambio di clock rivedere TRD/Data, proiezione Flow/DS e VFY-F1/3; a cambio commit esaminare VFY-F2/3. Attività seriali, nulla da parallelizzare. Per handoff leggere indice, titoli, prerequisito, data/contratti e verifiche pertinenti. Unit readiness non autorizza lavori, anche dopo G-004.
