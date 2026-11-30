# Turni personali su iOS — Application Flow

**Simulazione documentale.** Ruoli, fonti del caso, decisioni e prove qui dichiarate sono fittizi. Nessun dispositivo, utente o sistema esterno è stato esercitato. [Registro di esecuzione](ESECUZIONE.md)

## Identità e basi

`turni-fixture::ART-003@2`, IE assegnato, ordine 20, candidato, scope `semplice` e mandato `MAN-011@1`. Baseline SDP Foundation + DEC-060 e DEC-066. Oggetto di verifica con `turni-fixture::ART-004@2` in `turni-fixture::ART-200@2`. Dipende da `turni-fixture::ART-001@1` e `turni-fixture::ART-002@2` adottato con `APP-001`. Custode del documento, PO di prodotto simulato. [PRD WP-010](../../../prd/examples/CASO-A-TURNI.md) · [Design System](DESIGN-SYSTEM.md)

Consultazione e modifica dei propri turni esistenti, offline. Inserimento iniziale, cancellazione e sincronizzazione esclusi.

## Compiti, contesto e gerarchia

Il viaggio di controllo va dalla comunicazione esterna della rettifica alla lettura del proprio prospetto e all’eventuale correzione. L’elenco è la destinazione principale. Dettaglio e modifica sono destinazioni contestuali. Ritorno nel punto di accesso precedente quando disponibile. La gerarchia dà precedenza a giorno e stato, seguiti da orari, nota e azione. Un compito può attraversare più superfici. La stessa superficie partecipa a più compiti.

| Compito e flusso | Ruolo | Requisiti | Situazione | Intenzione e azioni | Aspettative e carico | Esito atteso |
| --- | --- | --- | --- | --- | --- | --- |
| TASK-01 · FLOW-01 | lavoratore | REQ-001@2, REQ-103@1, REQ-104@1 | Prima del lavoro, anche senza rete. Parte da elenco di turni locali. | Vuole capire l’orario valido. Legge il prossimo turno e decide se aprire il dettaglio. | Ipotesi di attenzione ridotta. Dare precedenza a giorno, stato e fascia. Distinguere il riposo senza ricerca empirica. | Dettaglio leggibile o assenza riconosciuta e ritorno all’elenco. |
| TASK-02 · FLOW-02 | lavoratore | REQ-102@1, REQ-103@1, REQ-104@1, REQ-105@1 | Turno aperto con intervallo e nota, rettifica già comunicata. | Immette orari, decide se confermare o tornare al dettaglio, verifica l’esito. | Ipotesi di errore di trascrizione. Mostrare nota e intervallo prima e dopo, chiedere solo la scelta pertinente. | Intervallo valido identificato come rettifica, oppure correzione o annullamento senza cambio. |
| TASK-03 · FLOW-03 | lavoratore | REQ-105@1, REQ-104@1 | Riapertura dopo conferma o interruzione. | Rilegge l’effetto confermato o una versione intera e prosegue. | La condizione di interruzione è un dato del caso, l’interpretazione lato utente resta ipotesi. | Dati integri e focus riportato alla lettura. |

| REQ | CA adottato | Condizione o esito di fonte |
| --- | --- | --- |
| REQ-001@2 | CA-01@2 | Consultazione, assenza e distinzione riposo. Soglia adottata di 8 s, profilo e campione in PRD. |
| REQ-102@1 | CA-02@1 | Modifica nello stesso giorno, intervalli validi, identità e nota persistenti, indicazione della rettifica. |
| REQ-103@1 | CA-03@1 | Compiti senza rete e riservatezza dei dati dei turni. |
| REQ-104@1 | CA-04@1 | Compiti operabili con VoiceOver e riscontro percepibile. |
| REQ-105@1 | CA-05@1 | Dati dopo salvataggio o interruzione, identità e nota integre. |

## Superfici

| ID | Superficie | Compiti e motivazione | Attori | Accesso, dati, priorità e azioni | Feedback, accessibilità e uscita |
| --- | --- | --- | --- | --- | --- |
| VIEW-01 | Elenco personale | TASK-01, TASK-03 | lavoratore | Entrata ordinaria o ritorno. Data e stato prima della fascia. Apertura turno, sola consultazione offline. | TESTO e focus sul turno selezionato al ritorno. |
| VIEW-02 | Dettaglio del turno | TASK-01, TASK-02, TASK-03 | lavoratore | Turno scelto, orari validi e nota, recente rettifica quando presente. Modifica o ritorno, stato assente gestito. | Nome, valore e stato annunciabili. Ritorno a elenco. |
| VIEW-03 | Modifica dello stesso turno | TASK-02, TASK-03 | lavoratore | Dal dettaglio esistente. Intervallo e nota in quest’ordine. Salva e torna senza salvare. | Etichette inizio/fine, errore associato al campo. Conferma o ritorno al dettaglio. |

## Stati e interazioni

La fonte autorevole è la tabella delle interazioni della presente revisione. Il registro strutturato è una vista di prova da confrontare con questa revisione. Un percorso elenca una sequenza verificabile, con alternative e ritorni pertinenti.

| ST locale | VIEW | Classe | Condizione osservabile | Usabile |
| --- | --- | --- | --- | --- |
| ST-LIST | VIEW-01 | ready | Dati presenti, elenco navigabile | sì |
| ST-EMPTY | VIEW-01 | empty | Nessun turno disponibile, riposo esplicito distinto dal dato mancante | sì |
| ST-LOAD | VIEW-02 | loading | Lettura del turno. Contesto di attesa e ritorno disponibili | rientro necessario |
| ST-READ | VIEW-02 | ready | Turno corrente leggibile e ultimo aggiornamento distinguibile | sì |
| ST-MISSING | VIEW-02 | error | Turno selezionato assente, nessuna modifica | rientro necessario |
| ST-EDIT | VIEW-03 | ready | Orari ed eventuale nota osservabili nel contesto corrente | sì |
| ST-INVALID | VIEW-03 | error | Orari non validi, campi conservati per correzione | rientro necessario |
| ST-SAVED | VIEW-02 | success | Rettifica confermata | sì |
| ST-INTERRUPT | VIEW-03 | interrupted | Salvataggio interrotto, ultima versione intera riesaminabile | rientro necessario |
| ST-RESTORE | VIEW-02 | recovery | Riapertura con turno intero e nota integra | sì |

| INT locale | ST iniziale | ST risultante | Attore | Evento o azione | Condizione | Feedback | Effetto | DS | Modalità | Caso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INT-OPEN | ST-LIST | ST-LOAD | lavoratore | Selezione turno | Turni presenti, online o offline | In lettura | Nessuna modifica | CMP-01 | text | offline |
| INT-EMPTY | ST-LIST | ST-EMPTY | lavoratore | Accertamento elenco vuoto | Nessun turno, riposo distinto da mancanza | Nessun turno disponibile | Nessuna modifica | CMP-01 | text | empty |
| INT-READ | ST-LOAD | ST-READ | lavoratore | Lettura termina | Turno trovato entro le condizioni PRD | Data, fascia e nota | Mostra turno valido | CMP-01 | text | ordinary |
| INT-MISS | ST-LOAD | ST-MISSING | lavoratore | Lettura termina senza turno | Turno assente | Turno non disponibile | Nessuna modifica | CMP-02 | text, visual | error |
| INT-BACK | ST-MISSING | ST-LIST | lavoratore | Torna all’elenco | Visualizzazione errore presente | Elenco attivo | Mantiene dati | CMP-02 | text | recovery, alternate |
| INT-CANCELLOAD | ST-LOAD | ST-LIST | lavoratore | Torna durante la lettura | Qualsiasi esito tardivo resta nel vecchio contesto | Elenco attivo | Mantiene dati | CMP-01 | text | alternate |
| INT-EXIT | ST-READ | ST-LIST | lavoratore | Torna al proprio elenco | Turno corrente | Elenco e focus sul turno | Mantiene dati | CMP-01 | text | alternate |
| INT-EDIT | ST-READ | ST-EDIT | lavoratore | Apri modifica | Turno presente, anche offline | Titolo, orari e nota | Prepara input senza modificare il turno | CMP-03 | text | offline |
| INT-BAD | ST-EDIT | ST-INVALID | lavoratore | Salva intervallo errato | Fine uguale o precedente all’inizio | Fine successiva all’inizio | Nessuna scrittura | CMP-02, CMP-03 | text, visual | error |
| INT-FIX | ST-INVALID | ST-EDIT | lavoratore | Correggi campo | Ultimo input disponibile | Focus sul campo fine | Nessuna scrittura | CMP-03 | text | recovery |
| INT-SAVE | ST-EDIT | ST-SAVED | lavoratore | Salva intervallo valido | Stesso giorno, fine successiva a inizio. Riscontro locale, anche offline | Turno salvato, orario valido e nota | Conferma stesso ID e nota e nuovo orario | CMP-02, CMP-03 | text, visual | ordinary, offline |
| INT-REPEAT | ST-SAVED | ST-SAVED | lavoratore | Doppio input Salva pendente | Stessa modifica già confermata | Mantiene Turno salvato | Un solo effetto di modifica | CMP-02 | text | repeat |
| INT-LEAVE | ST-SAVED | ST-LIST | lavoratore | Torna durante il riscontro | Esito già confermato | Elenco attivo e focus sul turno | Salvataggio permane | CMP-01 | text | motion_interrupt, alternate |
| INT-ABANDON | ST-EDIT | ST-READ | lavoratore | Torna senza salvare | Input non confermato | Turno precedente | Nessuna scrittura | CMP-03 | text | alternate |
| INT-INTR | ST-EDIT | ST-INTERRUPT | lavoratore | Interruzione mentre salva | Conferma non ancora percepibile | Riscontro di stato al riavvio | Versione intera corrente o precedente | CMP-02 | text | interrupted |
| INT-RESUME | ST-INTERRUPT | ST-RESTORE | lavoratore | Riapri il prodotto | Turno corrente o precedente intero | Orario e nota leggibili | Identità e nota recuperate | CMP-01, CMP-02 | text | recovery |
| INT-HOME | ST-RESTORE | ST-LIST | lavoratore | Torna al prospetto | Ripristino concluso | Elenco attivo | Mantiene versione recuperata | CMP-01 | text | alternate |

| Percorso | Inizio | Sequenza nell’ordine |
| --- | --- | --- |
| FLOW-01 | LIST | OPEN, READ, EXIT |
| FLOW-02 | READ | EDIT, SAVE, LEAVE |
| FLOW-03 | EDIT | INTR, RESUME, HOME |
| FLOW-ALT-01 | LIST | OPEN, MISS, BACK |
| FLOW-ALT-02 | READ | EDIT, BAD, FIX, ABANDON |

Il profilo esclude sessione, permesso fra attori, invio esterno e azioni irreversibili, nuovi turni e sincronizzazione. Ripristino e stato dell’attesa riferiscono requisiti P01. Motion entra soltanto come resa della conferma.

## Riferimenti, decisioni e storia

### Vista derivata della consultazione

Proiezione di ART-003@2, limitata a FLOW-01 e FLOW-ALT-01. Condizioni, riscontri e altri rami restano nella tabella delle interazioni.

```mermaid
flowchart LR
    LIST["Elenco"] -->|OPEN| LOAD["Lettura"]
    LOAD -->|READ| READ["Dettaglio"]
    READ -->|EXIT| LIST
    LOAD -->|MISS| MISSING["Turno assente"]
    MISSING -->|BACK| LIST
```

Versioni e prove nel [registro G-002](ESECUZIONE.md). L27 dal PRD alla coppia e dal Flow al DS per i contratti di presentazione. I punti d’uso citano il DS esatto. Le interfacce P03 e P04 riceverebbero le informazioni in questo stato e con queste restrizioni sotto propri mandati.

@2, prima specifica P02 del caso. Le versioni concettuali WP-009 rimangono riferimenti storici. La scelta progettuale ordina giorno, stato e fascia prima dei dettagli e rende azione e conferma distinguibili, attribuita all’IE e giudicata nel dossier simulato.
