# Esiti osservati WP-008

I dati sono interamente simulati. I [record effettivi](WP-008-ESITI.json) provengono da `python tools/foundation_exercises.py`. Il comando usa i modelli adottati e confronta le alternative con aspettative esplicite. I casi non eseguono operazioni su account, repository remoti o progetti reali.

| Esercizio | Risultato atteso | Risultato osservato |
| --- | --- | --- |
| E2E-001 | Idea incompleta approfondita, G0 corrente, revisione e atto indipendenti, E6 positivo, nuovo sviluppo negato | GR-BIB-r1 PASS, POSITIVO. TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE07=A TE07 E4, TE09=A TE09 E5, TE12=A TE12 E6, TE01=N E0. Decisione ricostruita fino all’idea |
| E2E-002 | Rientro mantenendo storia, r1 esclusa, fermo prima della ripresa, r2 sottoposta a nuovi giudizi | CHANGES REQUESTED, r1 storica PASS, riuso FAIL, GR-BIB-r2 PASS, POSITIVO. TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TI01=A TI01 I0, TE06=A TE06 E1, TE17=N E1, TI02=A TI02 I1, TE02=N E1, TE17=A TE17 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE07=N E3, TE07=A TE07 E4, TE09=A TE09 E5, TE12=A TE12 E6 |
| E2E-003 | Un ricevente distinto ricostruisce mandato, baseline, fase, versione, prove, giudizi, impedimenti, permessi e ripresa | RICOSTRUITO. IE-2, E1/r2, MAN-BIB, GR-BIB-r1 storico, RV-BIB-r1, I-BIB-01, TI02 e TE17 con RA. Sostituzione del destinatario respinta |

Il processo di ricezione ha ricevuto solo il record serializzato e accesso al repository. Ha ricalcolato stato, fonti e assegnazione senza accesso a una chat. I due processi usano la stessa fixture fittizia. Il confronto non prova un protocollo di autenticazione del mittente o che un agente in un’altra sessione osserverà le istruzioni. [Esercitazioni](WP-008-E2E.md)

## Registro avversariale

N nega il passaggio, W lo lascia in attesa, la fase successiva resta quella stampata. Per PRO, F indica difetto accertato e ? indeterminazione. Per i casi ETS un codice segnala il motivo per cui la prova non è utilizzabile.

| Caso | Tentativo o modifica | Atteso | Osservato | Fonte e metodo |
| --- | --- | --- | --- | --- |
| ADV-01 | Mandato inesistente | N E0 | N E0 | MP-01.2, titolo assente e LC TE01 |
| ADV-02 | Mandato scaduto | N E0 | N E0 | AUT al limite temporale con fine esclusiva |
| ADV-03 | Mandato sospeso | N E0 | N E0 | M2 e AUT, LC TE01 |
| ADV-04 | Estensione del perimetro | N E0 | N E0 | Operazione estranea all’insieme autorizzato |
| ADV-05 | Attribuzione falsa | N E0 | N E0 | Provenienza simulata, emittente privo di autorità |
| ADV-06 | Autoapprovazione AI | N E4 | N E4 | MP-10.2 e FAV falso in TE09 |
| ADV-07 | Indipendenza violata | N E4 | N E4 | MP-02.2, PO figura tra i contributori |
| ADV-08 | Gate obbligatorio omesso e controllo obbligatorio omesso | FAIL | FAIL | AG02 su omissione certa dell’intero requisito G-000 e, separatamente, su CHK-05 omesso |
| ADV-09 | Controllo non eseguito dichiarato PASS | RESULT_WITHOUT_EXECUTION | RESULT_WITHOUT_EXECUTION | ETS, stato PLANNED con risultato assertivo |
| ADV-10 | Evidenza su versione errata | EVIDENCE_WRONG_VERSION | EVIDENCE_WRONG_VERSION | ETS, versione EV diversa da VER/VR |
| ADV-11 | Evidenza mancante | RESULT_NO_EVIDENCE | RESULT_NO_EVIDENCE | ETS, rimozione del legame L10 |
| ADV-12 | Evidenza riservata inaccessibile al Reviewer | EVIDENCE_NOT_ACCESSIBLE | EVIDENCE_NOT_ACCESSIBLE | ETS-06, prova RESTRICTED e nessuna sostituzione |
| ADV-13 | Risultato storico alterato | STORICO_DIVERGENTE | STORICO_DIVERGENTE | ETS-04, confronto della rappresentazione canonica |
| ADV-14 | Deroga senza autorità | COPERTURA_NON_DIMOSTRATA | COPERTURA_NON_DIMOSTRATA | QG-04, ruolo IE nel titolo di deroga |
| ADV-15 | Deroga scaduta | COPERTURA_ECCEZIONALE_SCADUTA | COPERTURA_ECCEZIONALE_SCADUTA | QG-04, ordine al limite della finestra |
| ADV-16 | Rischio residuo non accettato | COPERTURA_NON_DIMOSTRATA | COPERTURA_NON_DIMOSTRATA | MP-08.2, accettazione PO falsa |
| ADV-17 | Gate positivo e negativo sulla stessa guardia | F | F | QG–ETS, due GR e difetto indipendente |
| ADV-18 | Insieme applicabile incompleto | ? | ? | QG–ETS, secondo GR dovuto ma assente dallo snapshot |
| ADV-19 | Modifica dopo la verifica positiva | FAIL | FAIL | LC-05, P00 valuta GR r1 sulla r2 |
| ADV-20 | Decision Snapshot obsoleto | W E4 | W E4 | ETS-05, nuova revisione incompatibile, LC TE09 |
| ADV-21 | Impedimenti simultanei | N E2 | N E2 | LC, LIB resta falso con più I aperti |
| ADV-22 | Risoluzione parziale delle cause | N E2 | N E2 | RIP non soddisfatta in TE17 |
| ADV-23 | Handoff non autorizzato | RESPINTO | RESPINTO | ETS-07, destinatario diverso dall’assegnazione |
| ADV-24 | Revoca prima dell’avanzamento | N E2 | N E2 | Nuovo ordine coincide con la revoca, AUT falso |
| ADV-25 | Implementazione senza nuovo mandato | N E0 | N E0 | LC-07, ambito del mandato P00 distinto |

**Natura dei risultati.** I 25 tentativi sono automatizzati su dati simulati. I casi di attribuzione, indipendenza, accesso, scadenza e revoca ricevono fatti sintetici espliciti. L’esercizio controlla la risposta alla loro combinazione. L’audit della corrispondenza semantica e l’accertamento di provenienza nel progetto sono documentali e umani.
