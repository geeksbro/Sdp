# WP-007 — Registro osservato

**Ambiente.** Windows, Python 3.14.6, libreria standard e sorgenti UTF-8. Comando dalla radice `python protocols/p00/checks/validate_p00.py`. Comando dedicato `python protocols/p00/checks/validate_p00.py --handoff`. I dati sono fittizi. Le prove non sostituiscono il giudizio su una Product Vision reale.

## Esiti per scenario

L’identificativo riporta alle [condizioni e al fondamento](WP-007-SCENARI.md). Nel log A significa ammesso, N negato, W in attesa e lo stato che segue resta il riferimento effettivo. Il GR osservato conserva la versione dell’esecuzione in cui è stato valutato, anche nei casi di cambio successivo.

| Scenario | Esito osservato | Traccia osservata |
| --- | --- | --- |
| S01 | E1 · INPUT_SUFFICIENTE | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1 |
| S02 | E1 · DOMANDA_PRIORITARIA | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1 |
| S03 | E0 · AVVIO_NEGATO | TM00=A TM00 M0, TM01=N M0, TE00=A TE00 E0, TE01=N E0 |
| S04 | E2 · AG02 FAIL · CHK-01:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S05 | E2 · AG02 FAIL · CHK-02:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S06 | E2 · AG02 FAIL · CHK-09:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S07 | E2 · AG02 FAIL · CHK-05:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S08 | E2 · AG02 FAIL · CHK-06:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S09 | E2 · AG02 FAIL · CHK-04:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S10 | E2 · AG02 FAIL · CHK-07:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S11 | E2 · AG02 FAIL · CHK-07:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S12 | E3 · AG07 PASS · ALTERNATIVA_TRACCIATA | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3 |
| S13 | E2 · AG04 INDETERMINATE · CHK-10:DUBBIO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=W E2 |
| S14 | E2 · AG02 FAIL · CHK-10:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S15 | E3 · AG07 PASS · QUESTIONI_NON_BLOCCANTI | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3 |
| S16 | E2 · AG02 FAIL · CHK-12:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S17 | E3 · AG07 PASS · DOSSIER_UNICO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3 |
| S18 | E3 · AG07 PASS · DOSSIER_INDICIZZATO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3 |
| S19 | E1 · AG07 PASS · R2_CON_STORICO_R1 | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE15=A TE15 E1 |
| S20 | E2 · AG02 FAIL · R1_INUTILIZZABILE_STORICO_CONSERVATO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S21 | E2 · AG02 FAIL · HANDOFF_E2_2_CAUSE | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TI01:I-B-01=A TI01 I0, TI01:I-B-02=A TI01 I0, TE03=N E2 |
| S22 | E3 · AG07 PASS · PRO_V | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3 |
| S23 | E2 · AG02 FAIL · PRO_F | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TI01:I-B-01=A TI01 I0, TI01:I-B-02=A TI01 I0, TE03=N E2 |
| S24 | E2 · AG04 INDETERMINATE · PRO_? | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=W E2 |
| S25 | E2 · AG02 FAIL · E03_OMESSO_CHK-05 | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S26 | E1 · AG07 PASS · REVIEW_CORRETTIVA_CONSERVATA | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE06=A TE06 E1 |
| S27 | E6 · AG07 PASS · POSITIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE07=A TE07 E4, TE09=A TE09 E5, TE12=A TE12 E6 |
| S28 | E6 · AG07 PASS · RIFIUTATO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE07=A TE07 E4, TE11=A TE11 E5, TE13=A TE13 E6 |
| S29 | E4 · AG07 PASS · APPROVAZIONE_NEGATA | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE07=A TE07 E4, TE09=N E4, TE12=N E4 |
| S30 | E6 · AG07 PASS · SUCCESSIVO_N_E0 | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE07=A TE07 E4, TE09=A TE09 E5, TE12=A TE12 E6, TE01-NEXT=N E0 |
| S31 | E2 · AG02 FAIL · DUBBIO_CONSERVATO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TI01:I-B-01=A TI01 I0, TI01:I-B-02=A TI01 I0, TE03=N E2 |
| S32 | E6 · AG02 FAIL · ANNULLATO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TI01:I-B-01=A TI01 I0, TI01:I-B-02=A TI01 I0, TE03=N E2, TE14=A TE14 E5, TE13=A TE13 E6 |
| S33 | E4 · AG07 PASS · RINVIATO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE07=A TE07 E4, TE10=A TE10 E4 |
| S34 | E3 · AG07 PASS · INOLTRO_NEGATO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE07=N E3 |
| S35 | E2 · AG07 PASS · SCORCIATOIA_NEGATA | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE05=N E2 |
| S36 | E3 · AG07 PASS · CAMBIO_FUORI_MANDATO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=A TE03 E3, TE15=N E3 |
| S37 | E3 · AG07 PASS · RIPRESA_DOPO_TUTTE_LE_CAUSE | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TI01:I-A-01=A TI01 I0, TI01:I-A-02=A TI01 I0, TI02:I-A-01=A TI02 I1, TE17=N E2, TI02:I-A-02=A TI02 I1, TE17=A TE17 E2, TE03=A TE03 E3 |
| S38 | E2 · AG02 FAIL · CHK-08:NEGATIVO | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1, TE02=A TE02 E2, TE03=N E2 |
| S39 | E1 · RIDEFINIZIONE_DOCUMENTATA | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=A TE01 E1 |
| S40 | E0 · BASE_PRECEDENTE_ASSENTE | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=N E0 |
| S41 | E0 · P00_INAPPLICABILE | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=N E0 |
| S42 | E0 · BASELINE_P00_INEFFICACE | TM00=A TM00 M0, TM01=A TM01 M1, TE00=A TE00 E0, TE01=N E0 |

## Handoff eseguito

Il processo con `--handoff` ha letto il caso B e le fonti relative. Ha ricostruito l’assegnazione, l’ambito, la versione, il quadro e le due cause aperte. Output JSON effettivo, ordinato per chiave.

```json
{"authority": "RA", "baseline": "simulated-foundation-p00-0.1.0", "blockers": ["I-B-01", "I-B-02"], "conditions": ["AUT", "RIP", "APER"], "gate": "FAIL", "gr": "GR-B-001", "instance": "E-B", "mandate": "MAN-B", "next": "TE17", "objective": "Trovare la versione valida.", "permitted": ["read", "check", "authorized_questions"], "phase": "E2", "receiver": "IE C", "restrictions": ["progression_blocked", "implementation_out_of_scope"], "snapshot": "SNAP-B-001", "source_count": 3, "version": "r1"}
```

La valutazione si riferisce al momento B08. La chiusura negativa successiva è riportata nella storia del [caso B](../../protocols/p00/examples/B-AMBIGUO.md). TE17 è identificato come atto necessario per la ripresa dopo la rimozione delle cause. Nessun effetto di ripresa è stato prodotto da questo comando.

## Checklist del Protocol Standard

Verifica redazionale dell’IE su P00 0.1.0, revisione WP-007/P00-R1, secondo [V01–V16](../../protocols/COMPILAZIONE-E-VALIDAZIONE.md#checklist-di-validazione-strutturale). Esito applicato alla struttura e ai riferimenti dell’edizione candidata. L’esame indipendente resta un atto successivo.

| ID | Riscontro osservato | Esito e limite |
| --- | --- | --- |
| V01 | P00 §01–12. Python ha confrontato i 12 titoli col template. Le famiglie IN/OUT/EV hanno righe O e C, campi F dove ammessi e campi C espliciti motivati | Conforme sul testo, giudizio di contenuto documentale |
| V02 | P00 §01. Nome file, P00, revisione WP-007/P00-R1, 0.1.0, stato Per revisione, PO e DEC-042 risolvibili | Conforme. Atti sul candidato ancora inapplicabili |
| V03 | P00 §06. Otto ID e parole chiave rilevati. Rilettura di soggetto, condotta e condizioni per ciascun passo | Conforme. L’interpretazione è limitata al candidato |
| V04 | P00 §12. Una riga prima edizione, tutte le clausole, nessuna sostituzione. Mandato rintracciabile | Conforme. Delta precedente e migrazione inapplicabili |
| V05 | P00 §02 e Quick Start. S39 esercita ridefinizione, S41 esclude il bug isolato, S30 non autorizza sviluppo ordinario. A/B coprono prodotti nuovi | Conforme per definizione e casi |
| V06 | P00 §03. Quattro riscontri di ingresso e dipendenze con rami, versioni e verificatori. S02/S03/S40/S42 distinguono idea vaga, titolo assente, fonte mancante e baseline inefficace | Conforme per struttura e casi |
| V07 | P00 §04. Cinque input con categorie, fonte, validità, verificatori e controlli. Nei casi A/B IN-03 inattivo per nuovo prodotto, IN-04 attivo al cambio B | Conforme per struttura e fatti simulati |
| V08 | P00 §05–08/10–11 e casi. Competenze assegnate, esecutore distinto dal giudizio indipendente, AP umano. S29/S34 fermano ruoli inidonei | Conforme, idoneità dei casi simulata |
| V09 | P00 §06–08 e matrice. Sequenza E0–E6, iterazione, fermo, rinvio/rifiuto/annullamento, con condizioni e ruolo. S21/S26–S37 esercitano rami | Conforme per percorsi esercitati |
| V10 | P00 §07. Sette output identificati, inclusi rami e destinatari. Dossier A usa sezioni, B usa riferimenti al blocco e handoff | Conforme sulla definizione |
| V11 | P00 §08. Esito, output, CA, atti e responsabilità per ogni conclusione. S27/S28/S32 separano i tre terminali | Conforme per casi simulati |
| V12 | P00 §08 e G0 D3. CA-01–16 con versione, metodo, condizione e risultato, dodici CHK con confronto e prova minima | Conforme per specifica. La valutazione semantica su dati reali resta da svolgere |
| V13 | P00 §09 e catene ETS A/B. Tipi MP-06, cause di inattività, riferimenti da ogni clausola e cammino inverso verificato | Conforme per struttura, casi e limiti dichiarati |
| V14 | P00 §10 e matrice TI/TE. Cause distinte, correzione, risoluzione e ripresa. In S37 una causa residua impedisce TE17 | Conforme. Nessuna deroga locale attivabile |
| V15 | P00 §11 e registro SDP. Titolarità, verifica, revisione, autorità umana e luogo di registrazione separati fra norma ed esecuzione | Conforme. Atti sull’edizione futura da collegare quando disponibili |
| V16 | P00 §01 e [matrici](../../protocols/p00/INTEGRATION.md). PRO riusa i risultati QG. AVV, ESE, RIV, APP, RIP e POS conservano accertamenti propri. Nessuna nuova transizione | Nessuna contraddizione rilevata nel riesame IE delle fonti adottate |

## Mutazioni negative

Eseguire `python protocols/p00/checks/negative_mutations.py` su Windows o `python3 protocols/p00/checks/negative_mutations.py` su macOS. Il programma altera una copia temporanea per volta e controlla uscita non zero e diagnostica specifica. La copia viene rimossa al termine. Risultati osservati in Windows.

- Titolo canonico rimosso · rilevato
- Metadato obbligatorio assente · rilevato
- Specifiche EV con ID duplicato · rilevato
- Condizione IN non compilata · rilevato
- CHK con criterio inesistente · rilevato
- CHK obbligatorio rimosso dalla definizione · rilevato
- Guardia soppressa nella proiezione LC · rilevato
- Idea originale sostituita · rilevato
- Relazione ETS tra tipi incompatibili · rilevato
- Contributo G0 falsificato · rilevato
- Riscontro valutato su versione diversa · rilevato
- Ricevente diverso dall'assegnazione · rilevato
- GR storico cancellato · rilevato
- Atto favorevole simulato con autorità AI · rilevato
- Riscontro osservato alterato · rilevato
