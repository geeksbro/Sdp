# WP-004 — Riscontri di validazione

Il controllo locale ha letto il [catalogo](../../lifecycle/TRANSIZIONI.md) e i [dati di scenario](WP-004-SCENARI.md). Lo stato iniziale, il ruolo, l’evento, le condizioni, il passaggio richiesto, il risultato atteso e la fonte sono nel caso identificato qui sotto. Questa tabella registra la sequenza osservata in esecuzione del controllo. A indica AMMESSO e mostra ID e destinazione. N indica NEGATO e W indica IN ATTESA, entrambi con lo stato conservato.

- Struttura: 13 stati, 29 transizioni, 50 archi, 34 guardie, 13 invarianti dichiarate.
- Raggiungibilità, uscite, riferimenti, disgiunzione, vincoli e proiezioni: OK
- Scenari: 30, 93 passi, 54 ammessi, 36 negati, 3 in attesa.

| Scenario | Osservato |
| --- | --- |
| S01 | m A TM01 M1, e A TE01 E1, e A TE02 E2, e A TE03 E3, e A TE07 E4, e A TE09 E5, e A TE12 E6 |
| S02 | e N E0 |
| S03 | e N E2, e N E2 |
| S04 | i A TI01 I0, e A TE15 E1, e N E1, i A TI02 I1, e A TE17 E1, e A TE02 E2 |
| S05 | e N E3, e A TE06 E1 |
| S06 | e A TE11 E5, e N E5, e A TE13 E6 |
| S07 | e N E3, e A TE15 E1, e A TE02 E2, e N E2 |
| S08 | e N E2 |
| S09 | a A TI01 I0, b A TI01 I0, e N E2 |
| S10 | a A TI02 I1, e N E2, e N E2 |
| S11 | a A TI02 I1, b A TI02 I1, e N E2, e A TE17 E2, e A TE03 E3 |
| S12 | i A TI03 I1, e A TE17 E2, e A TE03 E3 |
| S13 | i N I0, e N E2 |
| S14 | e A TE15 E1, e A TE02 E2 |
| S15 | e N E1, e N E1, n N E0 |
| S16 | e N E4, e N E4 |
| S17 | e A TE14 E5, e A TE13 E6, e N E6 |
| S18 | successivo N E0, precedente N E6 |
| S19 | e W E2, e A TE05 E5, e A TE12 E6 |
| S20 | e N E5, e A TE15 E1 |
| S21 | m A TM02 M2, e N E2, m A TM03 M1, e N E2, e A TE17 E2, e N E2, e A TE03 E3 |
| S22 | m A TM06 M3, m N M3, n A TM01 M1, e A TE16 E2, e A TE17 E2 |
| S23 | m A TM00 M0, e A TE00 E0, m A TM05 M3, e N E0 |
| S24 | e A TE04 E4, e A TE10 E4, e N E4, e A TE09 E5 |
| S25 | e A TE08 E5, e N E5 |
| S26 | i A TI04 I0, m A TM04 M3, e N E2 |
| S27 | e W E2, e N E2, e A TE03 E3 |
| S28 | e N E2, e A TE03 E3 |
| S29 | e W E2 |
| S30 | e N E5, e N E5, e A TE13 E6 |

## Riscontri documentali

| Oggetto | Metodo e osservato | Portata |
| --- | --- | --- |
| Esiti indipendenti | In S01, TE02 porta E1 a E2 con il fatto «eseguito». TE09 registra una decisione favorevole in E5. TE12 accerta le condizioni ed è il solo passaggio che registra la conclusione positiva. S24 conserva E4 al rinvio | Le tre registrazioni hanno significati distinti nel catalogo. L’esercizio calcola le fasi a partire dalle guardie date |
| Versioni e storia | In S07 la prova di v1 lascia PRO falso per v2. In S20, l’intento, le verifiche, la revisione e l’approvazione su v1 restano storici e non sostengono v2. TE15 registra la nuova base e la mappa d’impatto. LC-05 richiede un nuovo giudizio o una dimostrazione di assenza d’impatto per ogni riuso | Confronto delle istruzioni di registrazione. Il controllo non dispone di un archivio operativo |
| Fallimento e deroga | S12 conserva il fallimento, registra il fondamento umano e la compensazione separatamente e torna idoneo solo per il controllo coperto. S13 non ha un atto di deroga e mantiene la causa aperta. L’accettazione dell’Approver per un passaggio applica FAV e MP-05.2 | Ammissibilità, indipendenza, validità e rischio sono dati motivati del caso, valutati secondo le fonti |
| Cause simultanee | S10 risolve a, lascia b in I0 e blocca TE17. S11 mantiene fermo l’inoltro anche dopo aver risolto entrambe le cause e prima del distinto TE17 | La pertinenza e il numero delle cause sono dati dello scenario; il resoconto locale controlla la decisione risultante |
| P90 e P91 | P90 termina l’attività illustrata dopo CA-01 ed EV-01 con decisioni di esecuzione non richieste. P91 E-11 richiede il ripristino G2 prima di riprendere, mentre E-12 chiude con l’avviso di restituzione e gli atti richiesti. Per la singola esecuzione, una restituzione prevista e regolarmente eseguita può conseguire un esito POSITIVO, distinto da un rifiuto AP della consegna | Confronto delle sezioni 03–11 e dei riscontri illustrativi. Gli attori e le decisioni dei due esempi sono fittizi. [P90](../../protocols/examples/P90-dossier-documentale.md) · [P91](../../protocols/examples/P91-verifica-pacchetto.md) |
| Concorrenza | In S21 il mandato sospeso arresta il passaggio. La riattivazione lascia dovuta la ripresa. Una vista vecchia resta inutilizzabile anche dopo la ripresa. S27 differisce il quadro indeterminato e nega quello noto superato. LC-04 richiede identità e ordine documentati per eventi incompatibili e consente la registrazione idempotente dello stesso evento | Ripetizione locale con BASE e guardie note. Il controllo non implementa scritture concorrenti o un registro |

## Sensibilità del controllo strutturale

Su copie temporanee separate è stata introdotta una sola alterazione per volta ed eseguito `python lifecycle/checks/validate_model.py`. La copia integra ha restituito codice 0. Ogni copia alterata ha restituito codice diverso da zero nel controllo indicato. Per ripetere, copiare il pacchetto estratto, applicare ciascuna modifica a una copia nuova ed eseguire lo stesso comando.

| Modifica nel documento di prova | Controllo che ha rilevato il difetto |
| --- | --- |
| In TE01 sostituire la destinazione E1 con E98 | Destinazione assente dal catalogo stati |
| In TM00 sostituire la destinazione M0 con M1 | M0 irraggiungibile da NEW |
| In TE04 sostituire NREV con REV | Guardie sovrapposte per due alternative di inoltro da E2 |
| Togliere AUT da TE01 | Invariante di autorizzazione all’ingresso operativo |
| Sostituire il ruolo AP con RA in TE09 | Autorità dell’approvazione incompatibile con il catalogo |
| Togliere APP da TE12 | Guardia di approvazione dichiarata ma non utilizzata. Il controllo specifico di TE12 richiede comunque APP |
| Dichiarare M3 non terminale, senza aggiungere uscite | Natura terminale incoerente con le uscite |
| Nel diagramma cambiare la destinazione della freccia TE00 in E1 | Divergenza tra Mermaid e catalogo |
| Nella matrice sostituire TE00 con TE01 in NEW → E0 | Divergenza tra matrice e catalogo |
| Nella fonte di INV13 sostituire MP-12.1 con MP-99.1 | Riferimento normativo assente |
