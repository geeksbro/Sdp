# Filtri — dall’idea alle cinque decisioni

La richiesta originaria era «Non ricordo quando ho cambiato il filtro della caraffa». L’[indice e la definizione](FILTRI-DEFINIZIONE.md) riportano soltanto i contenuti consolidati. Questo registro attribuisce ciò che è cambiato durante l’esercizio. Atti umani, persone e prove di prodotto sono **simulati**; la revisione del caso esercita il processo, senza un secondo giudizio indipendente realmente osservato.

| Disciplina, titolo e ordine | Informazione mancante, domanda e scelta registrata |
| --- | --- |
| P00 · MAN-F0, 1 | Cosa si vuole sapere, per quante caraffe e da chi? Scelta DC-F0: una caraffa e un abitante, consultazione intenzionale; dato storico assente va mostrato. Un calendario anticipa scadenze ma non conserva il gesto reale. Manifestazione di interesse, nessuna ricerca. |
| P01 · MAN-F1, 11 | Il termine è tecnico o solo un promemoria? SRC-F1 lo stabilisce a 30 giorni civili come soglia illustrativa del PO, senza promessa sanitaria. Serve notifica? SRC-F2 chiarisce conferma su gesto ed esclude push. SRC-F3 precisa offline e tastiera. |
| P02 · MAN-F2, 21 | Cosa succede all’annullamento o se la data non si legge? Il disegno iniziale accorpava assenza ed errore: separati nella proposta prima del fissaggio a ordine 23. Una codifica a colori da sola contraddiceva CA-F3; le varianti includono testo e focus. |
| P03 · MAN-F3, 31 | Un browser può mantenere conoscenza esatta dopo un arresto? Non c’è prova. IndexedDB resta scelta condizionata. Definizione del giorno civile e replay idempotente esplicitate. Doppio tentativo dal profilo utente resta caso di verifica. Nessun dato del dispositivo. |
| P04 · MAN-F4, 41 | Si può iniziare uno store prima del profilo? No. Piano seriale con prova e unità integrata, prerequisito P-F-COMMIT e titoli separati. |

Per ogni riga MAN-Fn è un atto simulato M1 da PO per E0–E6 del solo P0n, efficace nell’intervallo di lavoro 10n+1…10n+9. IE consegna la revisione fissata, con TE01 e TE02 e perimetro di sola definizione. RV C valuta oggetto ed evidenze a 10n+6, AP D agisce a +8 dopo SNAP-Fn a +7. La chiusura E6 è a +9. Una copia locale del risultato è la sola dimostrazione qui. L’obbligo di approvazione umana effettiva resta esterno al caso.

| Quadro | Dossier osservato · aggregazione simulata e chiusura | Evidenza e condizioni |
| --- | --- | --- |
| GR-F0 · G-000 | VISION@1 · AG07 PASS; REV-F0/APP-F0, TE03→TE07→TE09→TE12 | Considerati problema, persona, promessa, alternativa cartacea, perimetro, limiti e cause. |
| GR-F1 · G-001 | PRD@1 · AG07 PASS; REV-F1/APP-F1 con lo stesso ordine | Origine soglia, casi prima/al/dopo termine, fonte, risposta al guasto e tipi di prova futura. Dipendenza di fattibilità e vincoli attivi, il ramo cambio di una base giudicata è inattivo. |
| GR-F2 · G-002 | FLOW/DS@1 · AG07 PASS; REV-F2/APP-F2 | Attraversati normale, annullato ed errore; token e uso da tastiera verificati nel documento. Movimento, effetti irreversibili ulteriori, ruoli e cambio post giudizio inattivi. |
| GR-F3 · G-003 | TRD/DATA@1 · AG07 PASS; REV-F3/APP-F3 | Contratti e campi confrontati in andata e ritorno, regole di commit soggette a prova. Ramo dipendenze tecnologiche e NFR attivo; migrazione e cambio post giudizio inattivi. |
| GR-F4 · G-004 | PLAN@1 · AG07 PASS sul piano; REV-F4/APP-F4 | Dipendenza e prova empirica attive. Handoff operativo o ripianificazione successiva inattivi. Risorse e tempi ignoti. Non abilita l’esecuzione di UNIT-F-PROFILE o UNIT-F-SLICE. |

Per ciascun GR, L08 riguarda le revisioni sopra, L09/L10/L11 riscontro documentale e risultato, L13 l’aggregazione. L14 fissa i prerequisiti adottati, il titolo, il GR, la revisione e le pendenze. L15 lega SNAP alla decisione. L21/L22 identificano oggetto e ambito. L07/L27 sono la traccia per prove future. La [scheda dei controlli](FILTRI-CONTROLLI.md) registra metodi, riscontri e applicabilità per controllo. La [suite](../../../docs/VALIDAZIONE-v0.2.0-CANDIDATO.md) verifica la coerenza di questa proiezione su QG e LC.

Per P00 letti protocollo, G-000, template e guida. Per P01–P04 letti protocolli, quattro gate, sei standard e template, interfacce e profilo comune. Per gli atti riletti MP, LC, QG, ETS, registri e contesto. La ripetizione degli stessi campi «revisione, custode, mandato» nei template è stata ridotta mediante l’indice e queste due fonti. I cinque giudizi restano distinti. La difficoltà maggiore è stata attribuire guasto, assenza e ripetizione allo strato giusto (PRD, Flow, TRD o Data), e distinguere una soglia di promemoria da una pretesa di qualità dell’acqua. Tempi di uso, prove di browser, efficacia dei controlli su altri modelli e risultati di implementazione sono ignoti.
