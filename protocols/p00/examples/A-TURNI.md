# Caso A — Turni iOS

Esecuzione interamente fittizia. Persone, risposte, assegnazioni e atti umani sono **simulati**. Il caso usa una categoria di prodotto, senza dati personali, accesso a Timbry o interventi su repository altrui.

## Ricezione

`turni::ART-VISION@r1`, mandato `turni::MAN-A`, istanza `E-A`. Baseline **simulata** con MP, PS, LC, QG, ETS nelle edizioni Foundation e P00/G-000 0.1.0. M-A è autorizzato per idea, dossier, verifica e giudizi. Il termine è la chiusura di E-A. Assegnazioni documentate simulate: PO A, AV/RA A, IE A, RV A, AP A, cinque attori distinti per le rispettive attività. PO A contribuisce materialmente alla scelta di perimetro, AP A è umano designato e indipendente. RV A e AP A sono estranei all’elaborazione.

> Voglio sviluppare un’applicazione iOS per aiutare i lavoratori a organizzare i propri turni.

Fonte `turni::SRC-A@r1`, testo riprodotto nell’ordine A01, dichiarazione originaria `turni::EV-IDEA-A`. Esplicito: iOS, lavoratori, organizzazione dei turni. Interpretazione IE: un prospetto personale aggiornabile. Ipotesi: prevalenza di rettifiche in fonti diverse. Mancante: chi aggiorna, bisogno specifico, frequenza. Decisioni pendenti: gruppo, collaborazione, limiti. Vincolo iniziale espresso: esaminare la candidata per iOS. L’indirizzo può essere riesaminato dal PO.

Domanda A04 al PO simulato: «In quale momento una rettifica crea un errore, e per chi?» Risposta simulata: «Una persona riceve l’orario via messaggio e il cambio da un’altra fonte. Rilegge entrambe per sapere quando presentarsi». A05: «Serve condividere il piano con colleghi?» Scelta PO A simulata: «No, approfondiamo solo il prospetto personale». Entrambe sono dichiarazioni o decisioni simulate, con nessuna ricerca utenti.

## Problem Statement

OBI-001 deriva dalla fonte e dalle risposte. Il gruppo candidato deve ricostruire quale turno è valido dopo una rettifica. L’uso avviene prima del turno e al momento della comunicazione. Orologi, calendario e messaggi separati sono rimedi ipotizzati. La conseguenza attesa è maggior tempo di controllo o arrivo all’ora errata. Frequenza e gravità nella popolazione restano ipotesi. Problema secondario ipotizzato: distinguere giorno di riposo da dato mancante. Vale esplorare un modo per distinguere chiaramente orario valido e rettifiche. L’applicazione iOS rimane una candidata motivata.

## Utenti

Primari e beneficiari coincidono nella prima versione: lavoratori con turni variabili e accesso iOS, che gestiscono il proprio prospetto. Nessun ruolo secondario svolge attività nel prodotto candidato, come per A05. Contesti: controllo rapido in viaggio o a casa, attenzione ridotta, disponibilità di aggiornamenti discontinua. Obiettivo: decidere quando presentarsi. Bisogni: orario, stato di un giorno e indicazione di quale aggiornamento vale. Difficoltà: incrocio delle fonti e copia manuale. Aspettativa e comportamento ipotizzati: controllo rapido a partire dal prossimo turno, imputazione manuale delle sole rettifiche pertinenti.

## Product Vision

**Missione** Rendere più semplice verificare i propri turni. **Visione** Una pianificazione personale leggibile anche quando un orario cambia. **Valore e promessa** Sapere quale turno vale e perché è cambiato. **Principi** Chiarezza dell’aggiornamento, controllo personale e raccolta minima. **Esperienza** Una persona può controllare i prossimi impegni e riconoscere incertezza o cambiamento senza rileggere ogni messaggio. **Distintivo ipotizzato** Rendere comprensibile la rettifica rispetto a una vista generica di calendario.

**Risultati osservabili candidati.** Dato un esempio con turno dalle 08 rettificato alle 10, la persona identifica le 10 e riconosce l’aggiornamento recente. Dato un giorno marcato riposo accanto a un giorno senza dati, distingue i due casi. Regola proposta per una futura sessione: quattro esempi su quattro interpretati correttamente. La verifica in G0 esercita la descrizione della regola. Nessuna sessione utente è stata svolta. Calendario, importazione o promemoria sono mezzi da valutare, non obiettivi approvati.

## Scope & Non-Goals

Prodotto: gestione del prospetto personale con orari, variazioni e stati dei giorni. Prima versione ipotizzata: una settimana con inserimento personale e gestione di una rettifica già comunicata. Fuori da entrambi i perimetri buste paga, turnazione aziendale e chat. Condivisione, import automatico e promemoria avanzati sono fuori dalla prima versione. iOS è la piattaforma da valutare. Il dato di ingresso deve essere conferito dal lavoratore. Accuratezza di trascrizione, uso nel tempo e affidabilità delle rettifiche sono rischi. Per questo perimetro il dossier non prevede dipendenze da sistemi aziendali per il perimetro candidato.

## Assumptions Register

| ID | Ipotesi, stato e origine | Verifica futura e responsabilità |
| --- | --- | --- |
| H-A-01 | Correzioni frequenti e diffuse, plausibile ma non confermata, dalla risposta A04. OBI-001 | PO incarica ricerca autorizzata sui contesti e frequenza prima della scelta di realizzazione |
| H-A-02 | La spiegazione della rettifica è più leggibile di un calendario, non confermata, proposta IE | Confronto su esempi equivalenti e criteri sopra, responsabile di futura ricerca prima di preferire un formato |
| H-A-03 | Inserimento manuale sufficiente, ipotesi in esame, proposta IE | Osservare correzioni e carico manuale, responsabile da designare con nuovo mandato |

## Open Questions Register

- Q-A-01. Frequenza delle rettifiche e vantaggio sul calendario. Incide su futura scelta di realizzazione. PO la assegna prima di quella decisione. Per la visione l’ipotesi resta registrata e G0 CA-12 può essere valutato.
- Q-A-02. Come ridurre errori di trascrizione. IE propone confronto dei casi dopo autorizzazione. La decisione qui riguarda il bisogno, non la sua soluzione dettagliata.

## Concept Review

**Desiderabilità:** una rettifica leggibile è plausibile in base alla dichiarazione, senza studio di utenti. **Fattibilità preliminare:** un prospetto personale evita integrazioni aziendali, richiede comunque verifiche di disponibilità dati e fattibilità sulla piattaforma. **Sostenibilità:** bassa dipendenza nel perimetro ipotizzato, costo di manutenzione e adozione ancora ignoti. Un calendario esistente con etichetta di aggiornamento rimane l’alternativa credibile. L’automazione aziendale avrebbe costi, permessi e rischi sproporzionati al bisogno. L’agente propone un test futuro fra calendario e vista dedicata. PO A simula la scelta di proseguire la definizione limitata al caso personale, non una decisione di costruzione.

## Esecuzione G0

`turni::GR-A-001`, G-000 0.1.0, ordine A08, E-A, `turni::ART-VISION@r1`, MAN-A e baseline simulata sopra. IE A esegue il metodo di ciascun CHK sulla versione consegnata dopo TE02. Applicabilità A per tutti, insieme CHK-01–12 dichiarato. Tutti i riferimenti EV in tabella sono documenti prodotti e osservazioni del confronto fittizio sul dossier r1, registrati da IE A, pertinenti e correnti per il giudizio documentale. Non certificano osservazioni empiriche. Prima esecuzione, nessun GR precedente. Ramo prodotto esistente inattivo per oggetto nuovo, ramo di handoff inattivo perché IE A resta assegnato. G0 non derogabile, nessun atto invocato e nessun riuso.

| Controllo | Esito storico r1 | Osservato secondo il metodo G0 | Reperimento della prova | Contributo |
| --- | --- | --- | --- | --- |
| CHK-01 / CA-01 | VR-A-01 · PASS | Il turno corretto è difficile da ricostruire da rettifiche in fonti separate. L’app è una candidata. | [EV-A-01](#problem-statement) | SOSTENUTO |
| CHK-02 / CA-02 | VR-A-02 · PASS | Il lavoratore con turni variabili è utente e beneficiario. I colleghi sono esclusi dall’uso diretto per la prima versione. | [EV-A-02](#utenti) | SOSTENUTO |
| CHK-03 / CA-03 | VR-A-03 · PASS | La promessa di sapere quando presentarsi corrisponde al problema di rettifiche discordanti. | [EV-A-03](#product-vision) | SOSTENUTO |
| CHK-04 / CA-04 | VR-A-04 · PASS | Capire versione e prossimi turni è il risultato. Promemoria e importazione sono opzioni. | [EV-A-04](#product-vision) | SOSTENUTO |
| CHK-05 / CA-05 | VR-A-05 · PASS | Nel caso concettuale di cambio 08→10 e riposo concordato, il dossier definisce quale dato la persona deve saper individuare. | [EV-A-05](#product-vision) | SOSTENUTO |
| CHK-06 / CA-06 | VR-A-06 · PASS | Settimana personale inclusa. Pianificazione aziendale, condivisione e buste paga escluse. | [EV-A-06](#scope--non-goals) | SOSTENUTO |
| CHK-07 / CA-07 | VR-A-07 · PASS | La fonte attesta la richiesta e le risposte. Frequenza e uso attuale in altri gruppi sono ipotesi. Nessuna ricerca empirica dichiarata. | [EV-A-07](#assumptions-register) | SOSTENUTO |
| CHK-08 / CA-08 | VR-A-08 · PASS | Tutte le sezioni del dossier e i rimandi sono reperibili. La base precedente è inattiva perché il prodotto è nuovo. | [EV-A-08](#ricezione) | SOSTENUTO |
| CHK-09 / CA-09 | VR-A-09 · PASS | Un calendario con procedura di rettifica è plausibile. Ricerca futura decide se una vista dedicata ha vantaggio. | [EV-A-09](#concept-review) | SOSTENUTO |
| CHK-10 / CA-10 | VR-A-10 · PASS | Controllo manuale e assenza di condivisione riducono dipendenze. Beneficio, fattibilità e sostenibilità sono ancora da verificare nei rispettivi perimetri. | [EV-A-10](#concept-review) | SOSTENUTO |
| CHK-11 / CA-11 | VR-A-11 · PASS | La domanda originale è collegata a OBI-001, ad ART-VISION@r1, alla verifica, a GR-A-001 e al quadro di AP. | [EV-A-11](#tracciabilità) | SOSTENUTO |
| CHK-12 / CA-12 | VR-A-12 · PASS | Frequenza e vantaggio della vista dedicata restano da misurare. Gruppo, risultato richiesto e limite della decisione sono determinati. | [EV-A-12](#open-questions-register) | SOSTENUTO |

AG07, PASS, PRO V per il quadro corrente di TE03, TE07, TE09 e TE12, con riesame di pertinenza e set completo. Baseline e MAN-A simulati non aggiungono controlli per PRO. Autorizzazioni, revisione e approvazione hanno riscontri propri. Nessuna causa di blocco accertata. Esiti e limiti rimangono nel GR.

## Decisione e consuntivo

| Ordine | Evento simulato, attore | Riscontro e stato |
| --- | --- | --- |
| A02 | TM00 e TM01, PO A | Proposta M0 e MAN-A M1 con ambito, decorrenza, termine e assegnazioni sopra |
| A03 | TE00, AV A. TE01, RA A | E0 poi E1. AUT, LIB, AVV V sul contesto e IN-01. ING-03 e ING-04 inattivi |
| A07 | TE02, RA A | E2, r1 consegnata e identificata, AUT, LIB, ESE V |
| A09 | TE03, RA A | E3, G0 corrente, AUT, LIB, PRO, REV V |
| A10 | REV-A-001, RV A | REVIEW PASSED simulato, r1, provenienza registrata e indagine limitata alla qualità del dossier |
| A11 | TE07, RA A | E4. AUT, LIB, PRO, REV, RIV, APR V. Verbale e r1 concordi |
| A12 | SNAP-A-001 poi DC-A-001 e APP-A-001, TE09 AP A | E5. AUT, LIB, PRO, RIV, APR, FAV V con atto favorevole predisposto sul quadro. Rischio empirico dichiarato, giudizio limitato alla visione |
| A13 | TE12, RA A | E6 POSITIVO, AUT, LIB, PRO, RIV, APP, POS V. SNAP-A-002 include APP-A-001 e pendenze Q-A-01/02 |

AP A simula approvazione motivata di r1 come definizione di un bisogno e perimetro leggibili, con riserva sulle ipotesi. Le deleghe e gli atti sono illustrativi. OUT-06 conserva traccia degli avanzamenti e indica arresto dell’agente rispetto a qualsiasi sviluppo. OUT-04 inattivo per assenza di causa o correzione, OUT-05 inattivo per nessuna sostituzione.

## Tracciabilità

Nel namespace `turni` e in ordine A01–A13, gli ID sotto sono qualificati con quel namespace. Tutti i requisiti e criteri usati puntano alla loro edizione. CA-01 è `P00::CA-01@0.1.0`. La prova della descrizione del problema esercita CA-01 per l’obiettivo OBI-001. Le altre undici righe seguono la stessa regola. La fonte della decisione resta consultabile andando a ritroso.

| TL | Origine | Tipo | Destinazione | Motivo |
| --- | --- | --- | --- | --- |
| TL-A-01 | SRC-A@r1 | L01 | OBI-001@r1 | Idea e risposta fondano l’obiettivo adottato, distinto dalla richiesta originaria |
| TL-A-02 | OBI-001@r1 | L02 | P00::CA-01@0.1.0 | Il criterio osserva il problema espresso dall’obiettivo |
| TL-A-03 | OBI-001@r1 | L03 | IMP-A-001 | Il lavoro documentale attua l’obiettivo |
| TL-A-04 | MAN-A | L04 | IMP-A-001 | Mandato per Product Initiation |
| TL-A-05 | IMP-A-001 | L05 | ART-VISION@r1 | Il lavoro produce la versione consegnata |
| TL-A-06 | ART-VISION | L06 | ART-VISION@r1 | Identità logica |
| TL-A-07 | P00::CA-01@0.1.0 | L07 | VFY-A-01 | Metodo G0 per il problema |
| TL-A-08 | ART-VISION@r1 | L08 | VFY-A-01 | Versione osservata |
| TL-A-09 | VFY-A-01 | L09 | EV-A-01 | Riscontro del confronto |
| TL-A-10 | EV-A-01 | L10 | VR-A-01 | Prova a fondamento dell’esito |
| TL-A-11 | VFY-A-01 | L11 | VR-A-01 | Risultato del controllo |
| TL-A-12 | VR-A-01 | L13 | GR-A-001 | Contributo SOSTENUTO |
| TL-A-13 | GR-A-001 | L14 | SNAP-A-001 | PRO e set corrente |
| TL-A-14 | SNAP-A-001 | L15 | DC-A-001 | Quadro prima dell’atto |
| TL-A-15 | REV-A-001 | L21 | ART-VISION@r1 | Revisione idonea simulata |
| TL-A-16 | APP-A-001 | L22 | ART-VISION@r1 | Approvazione idonea simulata |
| TL-A-17 | EV-IDEA-A | L16 | CLAIM-A-01 | Sostiene che la richiesta è stata formulata. H-A-01 rimane ipotesi |

SNAP-A-001 fissa anche tramite L14 SRC-A@r1, fonte P00, MAN-A, ART-VISION@r1, REV-A-001, GR, rischi e risultati. SNAP-A-002 fissa riferimento ad APP-A-001 e alla decisione DC-A-001 già storica. Le stesse pendenze osservate al giudizio compaiono nel consuntivo. Per una revisione di r1 i record sopra restano immutati e si apre l’analisi d’impatto. Tutti gli atti umani e i riscontri di prodotto di questo caso restano simulati.
