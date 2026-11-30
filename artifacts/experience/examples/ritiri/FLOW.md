# Ritiri coordinati — Application Flow

**Simulazione documentale.** Ruoli, fonti del caso, decisioni e prove qui dichiarate sono fittizi. Nessun dispositivo, utente o sistema esterno è stato esercitato. [Registro di esecuzione](ESECUZIONE.md)

## Identità e basi

`ritiri-fixture::ART-003@2`, IE assegnato, ordine 20, candidato, scope `complesso` e mandato `MAN-011@1`. Baseline SDP Foundation + DEC-060 e DEC-066. Oggetto di verifica con `ritiri-fixture::ART-004@2` in `ritiri-fixture::ART-200@3`. Dipende da `ritiri-fixture::ART-001@1` e `ritiri-fixture::ART-002@3` adottato con `APP-301`. Custode del documento, PO di prodotto simulato. [PRD corretto](PRD-CORRETTO.md) · [Design System](DESIGN-SYSTEM.md)

Richiesta, conferma su ricevuta, errori, ritento, impegno verso il vettore e letture attribuite. Nessuna cancellazione irreversibile o pagamento.

## Compiti, contesto e gerarchia

Il viaggio va dall’inserimento della richiesta e dall’invio al vettore alla conferma positiva e ai ruoli di lettura. Coda operatore, manifesti e audit hanno accessi principali distinti. Riepilogo, dettaglio e selezione sono contestuali. L’ordine atteso è verifica dei dati e decisione, poi stato provvisorio o definitivo. Un collegamento in app attraversa le stesse condizioni di accesso del suo ingresso ordinario.

| Compito e flusso | Ruolo | Requisiti | Situazione | Intenzione e azioni | Aspettative e carico | Esito atteso |
| --- | --- | --- | --- | --- | --- | --- |
| TASK-01 · FLOW-01 | operatore | REQ-001@3, REQ-203@1, REQ-206@1 | Portale, sessione autorizzata, richiesta in preparazione. | Riepiloga, decide se inviare, legge stato provvisorio e confermato. | Ipotesi di attività concorrenti. Etichette distinte riducono la necessità di ricordare la sequenza. | Stato provvisorio entro soglia o conferma dopo ricevuta. |
| TASK-02 · FLOW-02 | operatore | REQ-002@3, REQ-205@2 | Rifiuto, timeout o callback tardivo sulla stessa richiesta. | Distingue esito, decide se è sicuro ritentare e legge il risultato. | Ritento dipende da CON-301. Ricontrollo prima della reiterazione. | Errore o attesa leggibile, una sola assegnazione. |
| TASK-03 · FLOW-03 | autista | REQ-204@1 | App, selezione di un incarico proprio o accesso contestuale fuori assegnazione. | Consulta il proprio manifesto o torna a un accesso disponibile. | Progettare uso breve e percorso sicuro anche da link ricevuto per errore. | Manifesto proprio o accesso negato senza mostrare contenuti. |
| TASK-04 · FLOW-04 | revisore | REQ-204@1, REQ-205@2 | Portale di audit, ricerca con autorizzazione limitata. | Legge sequenza e atti assegnati al suo ruolo. | Ipotesi di indagine su ordine dei callback. Tenere traccia attribuibile senza caricare dati superflui. | Traccia di stato e ordine, nessun indirizzo di consegna. |

| REQ | CA adottato | Condizione o esito di fonte |
| --- | --- | --- |
| REQ-001@3 | CA-01@3 | Entro 30 s indicare ricezione locale e stato in attesa quando la ricevuta non è disponibile. La conferma finale attende il vettore. |
| REQ-002@3 | CA-02@3 | Timeout o rifiuto espliciti. Ritento dopo verifica esito e stessa richiesta. Mai doppia assegnazione. |
| REQ-203@1 | CA-03@1 | Conferma soltanto dopo ricevuta positiva verificata, anche al secondo 120. |
| REQ-204@1 | CA-04@1 | Autista vede solo il manifesto assegnato. Revisore vede solo tracce autorizzate, senza indirizzi. |
| REQ-205@2 | CA-05@2 | Una sola assegnazione efficace e storia attribuibile con callback riordinati e ripetuti. |
| REQ-206@1 | CA-06@1 | Prima dell’invio irreversibile al vettore, riepilogo e conferma esplicita. Prima di confermare l’operatore può ritornare alla revisione senza inviare. |

## Superfici

| ID | Superficie | Compiti e motivazione | Attori | Accesso, dati, priorità e azioni | Feedback, accessibilità e uscita |
| --- | --- | --- | --- | --- | --- |
| VIEW-01 | Coda operatore | TASK-01, TASK-02 | operatore | Ingresso da Portale. Priorità di stato, ordine e richiesta. Seleziona o avvia riepilogo. | Alla coda si torna da errore, inattività o dettaglio. |
| VIEW-02 | Riepilogo e stato | TASK-01, TASK-02 | operatore | Solo su richiesta e sessione valida. Prima i dati da verificare, poi conferma. Stato e rientro per richiesta aperta. | Feedback testuale, rientro e recupero dopo timeout. |
| VIEW-03 | Manifesti | TASK-03 | autista | Entrata app o collegamento, solo assegnati. Priorità a incarico e stato. | Segnala permesso negato senza esporre contenuti. |
| VIEW-04 | Registro di audit | TASK-04 | revisore | Entrata portale di audit. Stati e sequenza prima degli atti di scope. | Consultazione limitata alla traccia, ritorno all’indice. |

## Stati e interazioni

La fonte autorevole è la tabella delle interazioni della presente revisione. Il registro strutturato è una vista di prova da confrontare con questa revisione. Un percorso elenca una sequenza verificabile, con alternative e ritorni pertinenti.

| ST locale | VIEW | Classe | Condizione osservabile | Usabile |
| --- | --- | --- | --- | --- |
| ST-QUEUE | VIEW-01 | ready | Coda utilizzabile | sì |
| ST-EMPTY | VIEW-01 | empty | Nessuna richiesta attiva | sì |
| ST-CONFIRM | VIEW-02 | confirmation | Riepilogo prima dell’invio irreversibile | sì |
| ST-WAIT | VIEW-02 | loading | Ricezione locale accertata, esito esterno in attesa | rientro necessario |
| ST-OK | VIEW-02 | success | Ricevuta positiva verificata, conferma finale | sì |
| ST-ERROR | VIEW-02 | error | Rifiuto o timeout, distinzione osservabile | rientro necessario |
| ST-SESSION | VIEW-02 | permission | Sessione scaduta, contenuto protetto non mostrato | rientro necessario |
| ST-DRIVER | VIEW-03 | ready | Manifesti assegnati | sì |
| ST-DENIED | VIEW-03 | permission | Collegamento non autorizzato chiuso | rientro necessario |
| ST-AUDIT | VIEW-04 | ready | Audit per revisore | sì |
| ST-AUDITDETAIL | VIEW-04 | ready | Sequenza verificabile, regola di mascheramento in discussione | sì |

| INT locale | ST iniziale | ST risultante | Attore | Evento o azione | Condizione | Feedback | Effetto | DS | Modalità | Caso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INT-REVIEW | ST-QUEUE | ST-CONFIRM | operatore | Apri riepilogo | Ruolo operatore e richiesta modificabile | Dati essenziali e invio da confermare | Nessun invio | CMP-01, CMP-03 | text | ordinary |
| INT-ABORT | ST-CONFIRM | ST-QUEUE | operatore | Torna alla coda | Invio non confermato | Ritorno alla coda | Nessun invio | CMP-03 | text | alternate |
| INT-SEND | ST-CONFIRM | ST-WAIT | operatore | Conferma invio | Riepilogo identificato e conferma esplicita | In attesa, con ricevuta locale entro 30 s | Impegno verso il vettore una sola volta | CMP-02, CMP-03 | text, visual | irreversible, ordinary |
| INT-REPEAT | ST-WAIT | ST-WAIT | operatore | Ripete la conferma | Tentativo corrente non concluso | Invio già in attesa | Nessun secondo invio | CMP-02 | text | repeat |
| INT-ACCEPT | ST-WAIT | ST-OK | operatore | Arriva ricevuta positiva | Ricevuta verificata anche dopo 120 s | Confermato e attribuito | Conferma finale | CMP-01, CMP-02 | text, visual | ordinary |
| INT-FAIL | ST-WAIT | ST-ERROR | operatore | Esito rifiutato o timeout | Nessuna ricevuta positiva validata per il tentativo | Rifiutato o esito ancora ignoto, indicazione distinta | Mantiene la stessa richiesta | CMP-02 | text, visual | error |
| INT-RETRY | ST-ERROR | ST-WAIT | operatore | Ritenta | Esito verificato e il contratto consente stesso ID di richiesta | Nuovo tentativo attribuito | Al più una assegnazione | CMP-02, CMP-03 | text | recovery |
| INT-ERRBACK | ST-ERROR | ST-QUEUE | operatore | Torna alla coda | Errore riconosciuto | Coda con stato corrente | Conserva i dati | CMP-01, CMP-02 | text | alternate |
| INT-HOME | ST-OK | ST-QUEUE | operatore | Torna alla coda | Conferma percepibile | Coda aggiornata | Conserva l’esito | CMP-01 | text | ordinary |
| INT-LOCK | ST-WAIT | ST-SESSION | operatore | Sessione scaduta | Ruolo non più attribuibile | Occorre rientrare | Nasconde i dati senza forzare l’esito | CMP-02 | text | permission |
| INT-REAUTH | ST-SESSION | ST-QUEUE | operatore | Rientro autorizzato | Nuova sessione valida | Coda con ultima informazione disponibile | Mantiene storia e limita dati per ruolo | CMP-01 | text | recovery |
| INT-DENY | ST-DRIVER | ST-DENIED | autista | Apri manifesto fuori assegnazione | Nessun incarico associato | Accesso negato | Nessun contenuto del manifesto esposto | CMP-02 | text, visual | permission, alternate |
| INT-DRIVERBACK | ST-DENIED | ST-DRIVER | autista | Torna ai propri incarichi | Ruolo valido | Manifesti assegnati | Nessuna esposizione fuori contesto | CMP-01 | text | recovery |
| INT-DRIVERREAD | ST-DRIVER | ST-DRIVER | autista | Apri manifesto assegnato | Autista associato all’incarico | Dettaglio dell’incarico | Mostra solo il manifesto assegnato | CMP-01 | text | ordinary |
| INT-AUDIT | ST-AUDIT | ST-AUDITDETAIL | revisore | Espandi la traccia | Accesso a metadati di audit | Sequenza e indirizzo di consegna nella variante proposta | La proposta espone un indirizzo al revisore, in conflitto con PRD | CMP-01, CMP-02 | text | conflict |
| INT-AUDITBACK | ST-AUDITDETAIL | ST-AUDIT | revisore | Ritorna all’indice | Dettaglio aperto | Indice audit | Conserva le tracce | CMP-01 | text | alternate |
| INT-EMPTY | ST-QUEUE | ST-EMPTY | operatore | Coda accertata vuota | Nessuna richiesta attiva | Nessuna richiesta | Conserva lo storico | CMP-01 | text | empty |

| Percorso | Inizio | Sequenza nell’ordine |
| --- | --- | --- |
| FLOW-01 | QUEUE | REVIEW, SEND, ACCEPT, HOME |
| FLOW-02 | WAIT | FAIL, RETRY, LOCK, REAUTH |
| FLOW-03 | DRIVER | DRIVERREAD |
| FLOW-04 | AUDIT | AUDIT, AUDITBACK |
| FLOW-ALT-01 | DRIVER | DENY, DRIVERBACK |
| FLOW-ALT-02 | QUEUE | REVIEW, ABORT |

Autorizzazione, perdita di sessione, permesso negato e recupero sono condizioni attive. Il tempo contrattuale è una soglia di stato del PRD. Nessun invio offline richiesto. Un timeout senza esito certo mantiene l’attesa di chiarimento e non abilita automaticamente il ritento. Indirizzo in INT-AUDIT è la scelta in conflitto conservata per giudizio. Il requisito di limitazione dei campi rimane nella sua fonte.

## Riferimenti, decisioni e storia

Versioni e prove nel [registro G-002](ESECUZIONE.md). L27 dal PRD alla coppia e dal Flow al DS per i contratti di presentazione. I punti d’uso citano il DS esatto. Le interfacce P03 e P04 riceverebbero le informazioni in questo stato e con queste restrizioni sotto propri mandati.

@2, prima specifica P02 del caso. Le versioni concettuali WP-009 rimangono riferimenti storici. La scelta di proporre l’indirizzo a un revisore è registrata come alternativa in conflitto, con rigetto per passaggio e cambio richiesto al Flow. Il PRD @2 storico resta respinto.
