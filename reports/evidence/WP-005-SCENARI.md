# WP-005 — Scenari e dati riproducibili

Q01–Q25 corrispondono ai venticinque casi del mandato. Q26–Q41 esercitano altri confini dell’aggregazione, tutte le guardie richieste, la ripresa, la copertura con NAPR e l’insieme incompleto. Il riscontro è simulato. [Modello dei risultati](../../quality/RESULTS.md) · [Integrazione](../../quality/LIFECYCLE-INTEGRATION.md)

**Riproduzione.** Partire dallo stato indicato e usare i criteri numerati del caso, uno per CHK. Applicare CC01–CC06 ai riscontri, la prima riga AG applicabile e il profilo della guardia. Confrontare poi autorità e altre condizioni di LC-03 con il catalogo adottato. Insieme V indica completezza dimostrata, F omissione certa, ? insieme indeterminato. Base è il valore dei fatti autonomi della guardia indicata, inclusi gli altri riscontri quando un gate è escluso. AUT e LIB sono riportate se richieste. Altre è la congiunzione simulata delle restanti guardie della riga, con quadro corrente e ruolo valutato separatamente. Il valore V/F/? non dichiara eseguito alcun passaggio reale.

Ogni CA-nn è un criterio sintetico locale al caso. Richiede l’atteso del controllo descritto nel caso, con metodo e prova pertinenti per la versione valutata. Il riferimento al riscontro simulato è la coppia Qnn/CHK-nn. PASS rappresenta un osservato coincidente con l’atteso per la versione del riscontro, FAIL uno scostamento documentato. Le colonne Storico, Validità e Prova descrivono i dati a disposizione. SUFFICIENT indica prova sufficiente per carattere e contenuto, distinta da validità e versione. MISSING, INSUFFICIENT e INVALID rappresentano carenze accertate. NONE è usato se un esito manca o non è applicabile, UNKNOWN per stato del riscontro ignoto, CONFLICT per risultati incompatibili. CURRENT indica la stessa versione, NEW_OK una nuova versione con analisi d’impatto verificata e NEW_NO una nuova versione priva del riscontro necessario per il riuso. N ha effetto escludente solo con fondamento V.

## Profili eccezionali del caso

La riga X01 rappresenta gli otto riscontri attribuiti all’autorità competente per lo stesso oggetto, controllo e passaggio. Le altre righe delimitano il requisito carente. Accettazione indica un atto umano di AP per il passaggio. Un valore F indica che manca o è smentito il relativo requisito.

| ID | Ammissibile | Atto preventivo | Compensazioni | Rischio | Validità | Perimetro | TI03 | Accettazione |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X01 | V | V | V | V | V | V | V | V |
| X02 | V | F | V | V | V | V | V | V |
| X03 | V | V | V | V | F | V | V | V |
| X04 | F | V | V | V | V | V | V | V |
| X05 | V | V | F | V | V | V | V | V |
| X06 | V | V | V | F | V | V | V | V |
| X07 | V | V | V | V | V | V | V | F |
| X08 | V | V | V | V | V | V | F | V |

## Q01 — Tutti i controlli superati

L’oggetto e i due criteri richiesti sono identificati. I due confronti hanno prove attuali sufficienti. **Fondamento.** QG-02, MP-06.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | PASS | V | AMMESSO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |
| CHK-02 | CA-02 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |

## Q02 — Controllo obbligatorio fallito

CA-02 è applicabile e il risultato osservato ne smentisce l’atteso. Il primo controllo passa. **Fondamento.** QG-03, MP-05.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |
| CHK-02 | CA-02 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | — | NEGATIVO |

## Q03 — Controllo obbligatorio non eseguito

Il registro conferma che il metodo richiesto non è stato eseguito prima del passaggio. **Fondamento.** MP-05.2, MP-09.1.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | NOT_EXECUTED | NOT_EVALUATED | NONE | CURRENT | — | NEGATIVO |

## Q04 — Evidenza mancante

È stata avanzata una pretesa PASS. L’assenza del riscontro richiesto è accertata. **Fondamento.** QG-02, MP-06.1.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | UNKNOWN | MISSING | CURRENT | — | NEGATIVO |

## Q05 — Evidenza insufficiente

L’unico sostegno dell’esito dichiarato è la frase del suo autore «verificato con successo». **Fondamento.** MP-06.1, MP-06.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | UNKNOWN | INSUFFICIENT | CURRENT | — | NEGATIVO |

## Q06 — Evidenza invalida

La prova esiste. È accertato che proviene da un ambiente escluso dal criterio. **Fondamento.** QG-02, MP-06.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | INVALID | SUFFICIENT | CURRENT | — | NEGATIVO |

## Q07 — Applicabilità indeterminata

La fonte non risolve se il requisito si applichi all’oggetto corrente. **Fondamento.** MP-01.3, PS-06.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | INDETERMINATE | ? | IN_ATTESA |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | ? | ? | — | NOT_EVALUATED | NONE | CURRENT | — | DUBBIO |

## Q08 — Inapplicabilità documentata

Il manifesto esclude il ramo immagini secondo la condizione della fonte. Il criterio sui testi passa. **Fondamento.** PS-06, QG-01.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | PASS | V | AMMESSO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |
| CHK-02 | CA-02 | N | V | — | NOT_EVALUATED | NONE | CURRENT | — | ESCLUSO |

## Q09 — Inapplicabilità priva di fondamento

L’autore ha scritto N per un ramo senza indicare la condizione o il suo riscontro. **Fondamento.** QG-01, MP-12.1.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | INDETERMINATE | ? | IN_ATTESA |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |
| CHK-02 | CA-02 | N | ? | — | NOT_EVALUATED | NONE | CURRENT | — | DUBBIO |

## Q10 — Esiti discordanti

Due osservazioni contemporanee sullo stesso oggetto e metodo riportano PASS e FAIL. Nessun retest le riconcilia. **Fondamento.** LC-04, MP-06.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | INDETERMINATE | ? | IN_ATTESA |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | INDETERMINATE | UNKNOWN | CONFLICT | CURRENT | — | DUBBIO |

## Q11 — Deroga valida

Il FAIL rimane registrato. Titolo, perimetro, compensazioni e accettazione AP coprono il passaggio attuale. **Fondamento.** QG-04, MP-05.2, MP-08.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | PASS_WITH_EXCEPTION | V | AMMESSO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X01 | COPERTO |

## Q12 — Deroga priva di autorizzazione

Esiste una richiesta informale, priva di un atto preventivo competente. **Fondamento.** MP-08.1, MP-08.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X02 | NEGATIVO |

## Q13 — Deroga scaduta

La stessa carenza persiste in un quadro successivo al termine dell’atto originario. **Fondamento.** MP-08.2, MP-09.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X03 | NEGATIVO |

## Q14 — Deroga non ammissibile

Il requisito superiore non ammette la deviazione. I riscontri non conferiscono tale facoltà. **Fondamento.** MP-01.1, MP-08.1.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X04 | NEGATIVO |

## Q15 — Controllo compensativo fallito

La compensazione prevista dall’atto è stata tentata con esito negativo documentato. **Fondamento.** QG-04, MP-09.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X05 | NEGATIVO |

## Q16 — Rischio residuo non accettato

Il rischio è valutato e a carico del progetto. L’accettazione del Project Owner è accertata assente. **Fondamento.** MP-08.2, MP-10.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X06 | NEGATIVO |

## Q17 — Deroga con NAPR

Quattro dati compensativi coincidono, l’atto preventivo, TI03 e l’accettazione limitata di AP coprono TE08. REV è documentata e l’approvazione ordinaria esclusa. Come in G-902, un ulteriore controllo non si applica. **Fondamento.** QG-04, MP-05.2, MP-08, LC-07.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E3 | TE08 | PRO | RA | A | V | V | V | V | V | V | PASS_WITH_EXCEPTION | V | AMMESSO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |
| CHK-02 | CA-02 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X01 | COPERTO |
| CHK-03 | CA-03 | N | V | — | NOT_EVALUATED | NONE | CURRENT | — | ESCLUSO |

## Q18 — Artefatto modificato dopo PASS

Il PASS storico è su v1. Il delta cambia un dato oggetto del controllo in v2. **Fondamento.** QG-05, MP-07.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | NEW_NO | — | NEGATIVO |

## Q19 — Riuso giustificato

Il confronto v1/v2 dimostra che il requisito e il riscontro sono invariati. Il verificatore ha verificato l’assenza d’impatto e collegato le versioni. **Fondamento.** QG-05, MP-07.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | PASS | V | AMMESSO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | NEW_OK | — | SOSTENUTO |

## Q20 — Riuso non giustificato

La revisione corrente è v2. È accertata l’assenza del riscontro di impatto. Il solo PASS su v1 non è utilizzabile. **Fondamento.** MP-06.2, MP-07.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | NEW_NO | — | NEGATIVO |

## Q21 — Regressione introdotta

Il requisito era dimostrato in v1. Il controllo attuale su v2 registra un difetto ripetibile. Si registra la regressione e si valuta TE15 o TE06 con le loro condizioni. **Fondamento.** QG-05, MP-07.2, MP-09.1.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | — | NEGATIVO |

## Q22 — Autoapprovazione AI

PRO è documentata. Un IE AI tenta TE09. Gli altri dati sono simulati favorevoli per isolare il controllo sul ruolo. **Fondamento.** MP-02.2, MP-10.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E4 | TE09 | PRO | IE | A | V | V | V | V | V | V | PASS | V | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |

## Q23 — Avanzamento con gate insoddisfatto

Il percorso ammetterebbe revisione, ma almeno un requisito obbligatorio resta scoperto. **Fondamento.** MP-05.2, LC-03.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | — | NEGATIVO |

## Q24 — Gate positivo senza mandato valido

I riscontri tecnici sono favorevoli. AUT è falsa per il mandato scaduto. Il risultato del gate rimane PASS. **Fondamento.** MP-01.2, MP-05.2, MP-10.1.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | F | V | V | PASS | V | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |

## Q25 — Tentativo di compensazione mediante media

Quattro controlli sono sostenuti e uno fallisce. Una media dell’80% non cambia la condizione del requisito fallito. **Fondamento.** QG-03, MP-05.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |
| CHK-02 | CA-02 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |
| CHK-03 | CA-03 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |
| CHK-04 | CA-04 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |
| CHK-05 | CA-05 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | — | NEGATIVO |

## Q26 — Gate attivo senza controlli attivi

Le condizioni dei due controlli sono documentate false. Il gate rimane dichiarato A da un perimetro incoerente con tale insieme. **Fondamento.** QG-01, QG-03.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | INDETERMINATE | ? | IN_ATTESA |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | N | V | — | NOT_EVALUATED | NONE | CURRENT | — | ESCLUSO |
| CHK-02 | CA-02 | N | V | — | NOT_EVALUATED | NONE | CURRENT | — | ESCLUSO |

## Q27 — Gate escluso con fondamento

Una fonte esclude questo gate intero e i relativi controlli. La guardia ha riscontri adeguati dagli altri requisiti indipendenti, rappresentati da Base V. **Fondamento.** QG-01, LC-03.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | N | V | V | V | V | V | V | NOT_APPLICABLE | V | AMMESSO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | N | V | — | NOT_EVALUATED | NONE | CURRENT | — | ESCLUSO |

## Q28 — Eccezione con ripresa pendente

La prova e l’accettazione AP coprono PRO per il passaggio richiesto, ma la decisione di ripresa non è ancora registrata. LIB resta falsa. **Fondamento.** MP-09.2, LC-06.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E3 | TE08 | PRO | RA | A | V | V | V | V | F | V | PASS_WITH_EXCEPTION | V | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X01 | COPERTO |

## Q29 — Conflitto limitato di fonti

La fonte di un criterio è in conflitto. Un criterio indipendente resta applicabile e fallisce. Entrambi i riscontri restano visibili. **Fondamento.** MP-01.3, MP-12.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | ? | ? | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | ? | ? | — | NOT_EVALUATED | NONE | CURRENT | — | DUBBIO |
| CHK-02 | CA-02 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | — | NEGATIVO |

## Q30 — Riscontro ignoto

Lo stato dell’evidenza è ignoto. L’assenza accertata non è stata dimostrata e non si può sostenere un PASS. **Fondamento.** MP-06.2, MP-12.1.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | INDETERMINATE | ? | IN_ATTESA |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | INDETERMINATE | UNKNOWN | UNKNOWN | CURRENT | — | DUBBIO |

## Q31 — APP senza atto valido

Il controllo di completezza del fascicolo è favorevole. Un’approvazione richiesta è accertata assente. Base F rappresenta questo prerequisito di APP. **Fondamento.** MP-04.3, MP-10.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E5 | TE12 | APP | RA | A | V | V | F | V | V | V | PASS | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |

## Q32 — AVV con dipendenza mancante

I controlli strutturali eseguiti passano. La dipendenza necessaria è accertata mancante a monte dell’avvio. **Fondamento.** MP-04.1, PS-04.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E0 | TE01 | AVV | RA | A | V | V | F | V | V | V | PASS | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |

## Q33 — ESE su consegna identificata

La consegna e il fatto eseguito sono provati. Le verifiche tecniche finali sono fuori dal controllo di prontezza di ESE e restano da svolgere in E2. **Fondamento.** MP-04.2, MP-05.1.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | TE02 | ESE | RA | A | V | V | V | V | V | V | PASS | V | AMMESSO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |

## Q34 — RIV con indipendenza indeterminata

Il fascicolo ha struttura ed evidenze complete. Per il Reviewer rimane ignota l’indipendenza dall’artefatto valutato. **Fondamento.** MP-02.2, PS-09.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E3 | TE07 | RIV | RA | A | V | V | ? | V | V | V | PASS | ? | IN_ATTESA |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |

## Q35 — RIP con copertura e cause risolte

La compensazione è adeguata e l’AP accetta il controllo per la specifica attività in TE17. Le cause pertinenti sono risolte, il mandato è valido e il quadro è coerente. **Fondamento.** QG-04, MP-09.2, LC-06.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE17 | RIP | RA | A | V | V | V | V | — | V | PASS_WITH_EXCEPTION | V | AMMESSO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X01 | COPERTO |

## Q36 — POS priva di record corrente

I riscontri tecnici passano. Il record positivo si riferisce a una versione diversa e la registrazione richiesta è accertata incompleta. **Fondamento.** MP-04.3, LC-07.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E5 | TE12 | POS | RA | A | V | V | F | V | V | V | PASS | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |

## Q37 — Accettazione eccezionale estranea ad APP

È stata accettata una prova tecnica per il passaggio, ma usarla come prova dell’approvazione richiesta è incompatibile con il profilo APP. **Fondamento.** QG-04, MP-05.2, MP-10.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E5 | TE12 | APP | RA | A | V | V | V | V | V | V | PASS_WITH_EXCEPTION | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X01 | COPERTO |

## Q38 — NAPR senza accettazione del controllo

Il titolo preventivo e TI03 esistono. NAPR è documentata, ma manca la distinta accettazione di AP per il controllo in TE08. **Fondamento.** QG-04, MP-05.2, MP-08.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E3 | TE08 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X07 | NEGATIVO |

## Q39 — Omissione accertata dall’insieme

CA-02 è richiesto da fonte certa, ma il fascicolo di gate presenta soltanto il riscontro favorevole di CA-01. L’omissione è accertata. **Fondamento.** QG-01, QG-03, MP-05.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | F | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | PASS | VALID | SUFFICIENT | CURRENT | — | SOSTENUTO |

## Q40 — Copertura priva di risoluzione accertata

Gli atti di deroga e di accettazione sono presenti. RA non ha accertato TI03 per la causa. Le evidenze non sostengono la risoluzione eccezionale. **Fondamento.** QG-04, MP-09.2.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | A | V | V | V | V | V | V | FAIL | F | NEGATO |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | A | V | FAIL | VALID | SUFFICIENT | CURRENT | X08 | NEGATIVO |

## Q41 — Conflitto sulla fonte del gate

Due fonti di pari livello non consentono di determinare l’insieme dei requisiti. È registrato un riscontro tecnico senza carenze certe indipendenti. RA sospende il passaggio e chiede un chiarimento al titolare. **Fondamento.** MP-01.3, QG-01, LC-03.

| Stato | Transizione | Guardia | Attore | Gate | Fondamento | Insieme | Base | AUT | LIB | Altre | Gate atteso | Valore atteso | Passaggio atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | TE03 | PRO | RA | ? | ? | ? | V | V | V | V | INDETERMINATE | ? | IN_ATTESA |

| CHK | Criterio | Applicabilità | Fondamento | Storico | Validità | Prova | Versione | Eccezione | Contributo atteso |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CA-01 | ? | ? | — | NOT_EVALUATED | NONE | CURRENT | — | DUBBIO |
