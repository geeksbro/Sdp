# Turni personali iOS — Product Requirements Document

**Simulazione.** Dati, ruoli, fonti interne, osservazioni di caso e atti umani sono fittizi. Le prove di G-001 qui registrate consistono in ispezioni del dossier illustrativo. [Fixture ETS](FIXTURES.json) · [Standard PRD](../STANDARD.md)

## Identità e fonti

| Campo | Valore |
| --- | --- |
| PRD | `turni-fixture::ART-002@2`, tipo PRD, autore IE edizione e baseline Foundation 0.1.0 + WP-009 adottato. P01-R1 esercitato come candidato |
| Custodia e revisione | Questa sezione e il registro JSON, snapshot ordine 20. Contributi espliciti per provenienza. Riferimento storico PRD `ART-002@1` |
| Mandato | `MAN-001@1`, PO simulato, redazione, verifica e giudizio P01 per il perimetro sotto. P02–P04 e implementazione fuori mandato |
| Vision adottata del caso | `ART-001@1` e `APP-101`, atto P00 simulato. Fonte per identità e finalità. [Contesto WP-009](../../examples/CASO-A-TURNI.md) |
| Stato redazionale ed effetto | Candidato alla consegna @2. L’atto simulato APP-001 adotta @2 per la prima versione personale, con prove di prodotto pendenti. |

Gli ID brevi risolvono al namespace `turni-fixture`. La Vision e il PRD hanno custodia separata per autorità informativa.

| Fonte | Provenienza nel caso | Obiettivo operativo |
| --- | --- | --- |
| SRC-001@1 | Vision P00 adottata, consultazione in mobilità e distinzione fra riposo e dato mancante | obiettivo-1 |
| SRC-102@1 | PO simulato espone il bisogno di correggere i propri turni | obiettivo-2 |
| SRC-103@1 | Decisione PO su iOS, dati personali e uso al lavoro senza rete | obiettivo-1 |
| SRC-104@1 | Esigenza di uso autonomo mediante lettore di schermo discussa nel caso | obiettivo-1 |
| SRC-105@2 | Budget d’esempio del PO per consultazione durante una pausa, 8 secondi | obiettivo-1 |

## Obiettivi, attori, bisogni e perimetro

| Obiettivo | Esito operativo | Fonte e requisiti che lo coprono |
| --- | --- | --- |
| obiettivo-1 | Consultare un turno personale in mobilità anche offline | SRC-001@1, REQ-001@2, REQ-103@1, REQ-104@1 |
| obiettivo-2 | Correggere i dati di un turno senza perdita di informazioni associate | SRC-102@1, REQ-102@1, REQ-105@1 |

Lavoratore singolo, telefono iOS personale e turni propri. I bisogni sono consultazione rapida, correzione, uso offline e autonomia con lettore di schermo. Inclusi elenco, dettaglio, modifica di intervalli nello stesso giorno e recupero locale. Condivisione, funzioni aziendali, turni fra giorni, eliminazione e sincronizzazione esclusi. Se l’intervallo è invalido o la modifica si interrompe, conservare un record utilizzabile. La rettifica è esercitata su turni già inseriti dal lavoratore in un archivio sintetico. L’inserimento iniziale è differito dal PO simulato e non è oggetto di questi criteri. Il perimetro non presume migrazioni pregresse. [Esempio P00](../../../protocols/p00/examples/A-TURNI.md)

## Catalogo requisiti

| Requisito e tipo | Fonte e obiettivo | Attore | Contesto | Risultato richiesto | Criteri | Priorità e dipendenze |
| --- | --- | --- | --- | --- | --- | --- |
| REQ-001@2 · FR | SRC-001@1, obiettivo-1 | Lavoratore | Lista dei propri turni. Turno presente oppure non più disponibile | Mostrare data, intervallo e nota del turno valido. Distinguere il riposo esplicito da un dato mancante. Se il turno selezionato è assente, indicare l’indisponibilità e tornare all’elenco senza cambiare i dati. | CA-01@2 | obbligatorio · nessuna dipendenza tra requisiti |
| REQ-102@1 · FR | SRC-102@1, obiettivo-2 | Lavoratore | Turno presente con nota. Intervallo proposto valido o fine precedente all’inizio | Mostrare il nuovo orario come rettifica recente e conservare nota e identità. Rifiutare gli orari non validi lasciando il turno precedente intatto. | CA-02@1 | obbligatorio · REQ-001@2 |
| REQ-103@1 · NFR · offline e riservatezza | SRC-103@1, obiettivo-1 | Lavoratore | Telefono iOS personale, senza account o connettività, con turni esistenti | Consultazione e modifica disponibili offline. Nessun dato dei turni trasmesso dal prodotto nei compiti osservati. | CA-03@1 | obbligatorio · REQ-001@2, REQ-102@1 |
| REQ-104@1 · NFR · accessibilità e usabilità | SRC-104@1, obiettivo-1 | Lavoratore con VoiceOver | Percorso elenco → lettura → modifica valida, dati locali fittizi | Completare i compiti con comandi VoiceOver e percepire data, orari, nota e conferma. | CA-04@1 | obbligatorio · REQ-001@2, REQ-102@1 |
| REQ-105@1 · NFR · integrità e recupero | SRC-103@1, obiettivo-2 | Lavoratore | Chiusura e riapertura dopo salvataggio confermato o interruzione durante la modifica | Conservare il turno confermato. In caso di interruzione, recuperare una versione intera corrente o precedente, con identità e nota integre. | CA-05@1 | obbligatorio · REQ-102@1 |

NFR attivi su latenza per la consultazione, uso offline, riservatezza, accessibilità, usabilità, integrità, affidabilità e recupero. iOS è il vincolo di compatibilità. La soglia si applica al profilo fittizio indicato in CA-01. Un eventuale ampliamento richiede una nuova scelta di perimetro e metodo. Disponibilità di servizio, portabilità verso altre piattaforme e interoperabilità sono fuori perimetro. Nessun obbligo specifico di manutenzione o limite di risorse è emerso per questo profilo personale. Riaprire l’esame se i dataset o il perimetro cambiano.

## Vincoli, regole, preferenze e priorità

- **Vincolo**. iOS e lavoratore singolo, decisione simulata SRC-103. Il comportamento offline è requisito osservabile. Un riepilogo in una schermata è preferenza del proponente, da valutare come progettazione.
- **Regola**. Intervallo nello stesso giorno con fine dopo inizio secondo SRC-102. La conservazione di identità e nota è obbligatoria per la modifica.
- **Priorità**. REQ-001 e REQ-102 realizzano i due bisogni operativi principali. REQ-103 e REQ-104 rendono possibili i compiti nel contesto dato. REQ-105 limita il rischio di perdere modifiche. Sincronizzazione esclusa, riepilogo sintetico desiderabile e candidato da valutare a valle. Costi ignoti, senza scadenza in questo caso.

## Criteri di accettazione e piano

| Criterio e requisito | Condizione e input | Metodo | Atteso, successo e fallimento | Prova futura e limiti | Fonte del giudizio |
| --- | --- | --- | --- | --- | --- |
| CA-01@2 · REQ-001@2 | Profilo fittizio iPhone SE di terza generazione con iOS 18, 30 turni sintetici, 10 selezioni a freddo senza rete, un riposo esplicito e un dato mancante | Cronometro monotono da selezione a dettaglio leggibile. Ispezione di data, fascia e nota, quindi condizione di assenza | Le 10 selezioni mostrano il turno corretto entro 8 s. Riposo e dato mancante sono distinti. L’assenza del turno è segnalata con ripristino dell’elenco. Fallisce con errore dati, oltre soglia o se i casi limite sono indistinguibili | Traccia delle 10 misure, impostazioni e osservazione del percorso assente. Vale nel profilo dichiarato | SRC-105@2 |
| CA-02@1 · REQ-102@1 | Turno 09–17 con nota N. Variare a 10–18 e tentare 18–10 | Confronto prima/dopo su stesso ID, nota e intervallo | Valido conserva ID e nota, indica la rettifica e mostra 10–18 come orario valido. Invalido è segnalato e conserva gli ultimi orari validi. Ogni scostamento è un fallimento | Dati sintetici, confronto osservabile e registro errori. Solo intervallo nello stesso giorno | SRC-102@1 |
| CA-03@1 · REQ-103@1 | Turni esistenti, telefono offline e seconda prova controllata con rete. Stessi compiti | Eseguire lettura e modifica offline. Osservare traffico attribuibile all’app nella seconda prova | Compiti completati senza rete. Nessuna trasmissione di dati dei turni osservata nell’altra prova. Fallisce se compito bloccato o dato trasmesso | Registro dei compiti, ambiente e acquisizione di rete limitata agli scenari | SRC-103@1 |
| CA-04@1 · REQ-104@1 | VoiceOver attivo, lettura e modifica di turno con nota | Due esecuzioni con checklist di azioni e riscontri vocali. Un disaccordo richiede nuova osservazione | Ogni percorso completa i due compiti e rende percepibili i quattro dati previsti. Fallisce con un compito incompleto o un dato illeggibile | Checklist compilata e traccia con versione iOS/VoiceOver. Vale per il percorso descritto | SRC-104@1 |
| CA-05@1 · REQ-105@1 | Salvataggio confermato e interruzione durante due modifiche distinte | Ripristino controllato e confronto dei record prima e dopo | Ultimo dato confermato permane al riavvio. L’interruzione lascia un turno completo valido con identità e nota. Fallisce con perdita o record parziale | Record sintetici e ordini delle azioni. Prova limitata a riapertura e interruzione previste | SRC-103@1 |

`VFY-201`–`VFY-205` sono piani per CA-01–05 sulla baseline PRD @2. L’esecuzione futura selezionerà oggetto software e ambiente, tester e prove. Il soddisfacimento dei cinque requisiti resta da valutare. I risultati sotto sono esclusivamente documentali.

## Dipendenze, rischi, ipotesi e questioni

- Per ciascun compito, identità del turno stabile e dati locali disponibili. Rischio di risultato valido solo su dataset piccolo. I 30 turni sono condizioni sintetiche, la loro rappresentatività è un’ipotesi. PO e verificatore di prodotto rivedono profilo, dataset e fattibilità prima del collaudo.
- Budget di 8 s proveniente da SRC-105@2, durata disponibile nella pausa del caso. Il campione di 10 serve a delimitare il metodo e non stima i percentili della popolazione. Nessuna misura effettiva su dispositivo.

## Esecuzione di G-001

Identità `GR-001`, definizione `SDP::G-001@WP-010/P01-R1`, oggetto `ART-002@2`. IE assegnato ispeziona il PRD, le fonti e i casi limite. Le righe di seguito riportano le osservazioni documentali della simulazione. Per ogni controllo, metodo nella definizione G-001 e provenienza nel caso collegato. Gli esiti eseguiti collegano VFY, EV e VR con suffisso corrispondente a `1` + numero CHK nel registro. [Controlli definiti](../../../protocols/p01/G001-REQUIREMENTS-REVIEW.md)

| Check | Osservazione | Giudizio osservato e trattamento |
| --- | --- | --- |
| CHK-01 | Mandato MAN-001@1 comprende definizione, verifica e giudizio P01 per turni personali. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-02 | Vision ART-001@1 e APP-101 identificano prodotto e uso individuale. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-03 | Obiettivi 1 e 2 raggiungono cinque schede. Turni assenti e record al riavvio sono coperti. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-04 | Le cinque schede risolvono le fonti numerate e la nuova soglia è attribuita a SRC-105@2. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-05 | Il caso intervallo non valido conserva identità e dati. Nessuna scheda prescrive un controllo UI. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-06 | CA-01 e CA-04 misurano risultati distinti dello stesso compito. Conservazione e modifica sono compatibili. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-07 | CA-01–05 hanno input, metodo, regola positiva e negativa e prova attesa. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-08 | Gli 8 s sono fissati per la pausa nel caso. CA-04 identifica VoiceOver, compiti e regola di giudizio. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-09 | Il registro NFR motiva attività offline, riservatezza, accessibilità, integrità e categorie escluse. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-10 | Cinque obbligatori sostengono i due compiti. Sincronizzazione e condivisione restano fuori versione. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-11 | Vision fissata e dipendenze interne risolte. iOS è ambiente del caso, con fattibilità da verificare a valle. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-12 | Decisione piattaforma tracciata. Preferenza sul riepilogo interpretata come orientamento. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-13 | Dimensione del dataset di prodotto resta ipotesi, con test delle condizioni del caso e responsabile. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-14 | Identità, revisione, ambito, catalogo, criteri, storico e pendenze collegati. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-15 | Le tracce ETS risolvono PRD, fonti, CA, controlli e Snapshot. Il risultato corrente riguarda @2. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-16 | Le verifiche di prodotto hanno piano senza EV, VR o dichiarazione di soddisfacimento. | A · PASS, VALID, prova sufficiente, SOSTENUTO |
| CHK-17 | Il delta da 10 a 8 s ha soglia e scopo attribuiti. Riferimenti @1 conservati. Il giudizio documentale è eseguito su @2. | A · PASS, VALID, prova sufficiente, SOSTENUTO |

**AG07 · PASS**, 17 controlli sostenuti. Nessuna eccezione. PRO può essere accertata per il dossier @2 con le altre condizioni applicabili.

## Traccia, decisioni e percorso

- Da Vision `ART-001@1` con L27 a PRD `ART-002@2`. Gli obiettivi e le fonti in tabella determinano con L01 i REQ esatti. L02 identifica il criterio di prodotto. Risalire dallo stesso criterio al requisito, alla fonte e alla Vision attraverso obiettivo, PRD e atto.
- L07 collega i CA di prodotto ai piani. L27 fissa PRD per il piano. Un piano senza oggetto software già prodotto non ha risultato. Le VFY documentali con oggetto PRD ricevono L08 e riferiscono il criterio **P01** con L07. L09–L11 collegano osservazioni di caso ed esito. L13 collega l’aggregato. L14 fissa lo Snapshot anteriore all’atto, L15 collega DC-001. L12 usa l’esito CHK-06 indicato. L21 e L22 registrano oggetto esatto di revisione e approvazione simulate.
- RA simula TE00, TE01, TE02, TE03, TE07, TE09, TE12. RV indipendente emette REV-001, REVIEW PASSED sull’oggetto @2. PO ha espresso il bisogno, mentre IE è l’autore dei requisiti e delle prove. Il PO, AP indipendente designato nel caso, emette APP-001 sull’oggetto @2 dopo il verbale e lo Snapshot. RA chiude E6 POSITIVO. I piani e i loro limiti restano pendenti.

## Storico e impatto

Riferimento precedente `ART-002@1` in WP-009. La formulazione `REQ-001@1` con `CA-01@1` usava 10 s. La richiesta del PO fittizio preserva la capacità ma cambia soglia e specifica il possibile turno assente. Il cambio `CHANGE-001` con atto simulato `DC-002` e premesse `SNAP-002` consente la revisione. `REQ-001@2`, `CA-01@2`, PRD @2 e piano VFY-201 sono risolti. L17 collega identità prima del delta e piano da riesaminare. Il passaggio di versione cambia la base del giudizio. Non si invoca riuso di esiti precedenti.

Applicare la matrice WP-009. Riesame su Application Flow per l’attesa e lo stato assente, Design System per feedback e accessibilità del cambiamento, TRD per budget temporale, Data Architecture per eventuali effetti su lettura e recupero, Implementation Plan per prove e dipendenze. I documenti a valle menzionati in WP-009 sono riferimenti illustrativi. Questo mandato P01 non li aggiorna. Nell’insieme corrente l’IE ha verificato i riferimenti e rieseguito i controlli del dossier @2 prima del giudizio.
