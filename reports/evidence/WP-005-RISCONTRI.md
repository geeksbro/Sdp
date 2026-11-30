# WP-005 — Riscontri osservati

Il comando `python quality/checks/validate_model.py` ha calcolato la tabella dagli [input dei casi](WP-005-SCENARI.md), dalla [matrice AG](../../quality/RESULTS.md) e dal catalogo adottato. Ogni riga Q identifica stato iniziale, transizione, condizioni, ruoli e prove simulate. I motivi normativi si leggono insieme al caso. La colonna Decisione riproduce la risposta sul quadro simulato. Un esito diverso da AMMESSO conserva lo stato iniziale nel caso locale.

- Struttura: 7 righe AG, 25 combinazioni astratte, 16 coppie transizione-guardia, 15 categorie, 2 esempi.
- Scenari: 41, 53 controlli, 8 ammessi, 26 negati, 7 in attesa.

| Caso | Riga AG | Gate Result osservato | Guardia osservata | Decisione osservata | Fase risultante | Contributi osservati nell’ordine dei CHK |
| --- | --- | --- | --- | --- | --- | --- |
| Q01 | AG07 | PASS | V | AMMESSO | E3 | SOSTENUTO, SOSTENUTO |
| Q02 | AG02 | FAIL | F | NEGATO | E2 | SOSTENUTO, NEGATIVO |
| Q03 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q04 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q05 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q06 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q07 | AG04 | INDETERMINATE | ? | IN_ATTESA | E2 | DUBBIO |
| Q08 | AG07 | PASS | V | AMMESSO | E3 | SOSTENUTO, ESCLUSO |
| Q09 | AG04 | INDETERMINATE | ? | IN_ATTESA | E2 | SOSTENUTO, DUBBIO |
| Q10 | AG04 | INDETERMINATE | ? | IN_ATTESA | E2 | DUBBIO |
| Q11 | AG06 | PASS_WITH_EXCEPTION | V | AMMESSO | E3 | COPERTO |
| Q12 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q13 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q14 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q15 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q16 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q17 | AG06 | PASS_WITH_EXCEPTION | V | AMMESSO | E5 | SOSTENUTO, COPERTO, ESCLUSO |
| Q18 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q19 | AG07 | PASS | V | AMMESSO | E3 | SOSTENUTO |
| Q20 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q21 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q22 | AG07 | PASS | V | NEGATO | E4 | SOSTENUTO |
| Q23 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q24 | AG07 | PASS | V | NEGATO | E2 | SOSTENUTO |
| Q25 | AG02 | FAIL | F | NEGATO | E2 | SOSTENUTO, SOSTENUTO, SOSTENUTO, SOSTENUTO, NEGATIVO |
| Q26 | AG05 | INDETERMINATE | ? | IN_ATTESA | E2 | ESCLUSO, ESCLUSO |
| Q27 | AG01 | NOT_APPLICABLE | V | AMMESSO | E3 | ESCLUSO |
| Q28 | AG06 | PASS_WITH_EXCEPTION | V | NEGATO | E3 | COPERTO |
| Q29 | AG02 | FAIL | F | NEGATO | E2 | DUBBIO, NEGATIVO |
| Q30 | AG04 | INDETERMINATE | ? | IN_ATTESA | E2 | DUBBIO |
| Q31 | AG07 | PASS | F | NEGATO | E5 | SOSTENUTO |
| Q32 | AG07 | PASS | F | NEGATO | E0 | SOSTENUTO |
| Q33 | AG07 | PASS | V | AMMESSO | E2 | SOSTENUTO |
| Q34 | AG07 | PASS | ? | IN_ATTESA | E3 | SOSTENUTO |
| Q35 | AG06 | PASS_WITH_EXCEPTION | V | AMMESSO | E2 | COPERTO |
| Q36 | AG07 | PASS | F | NEGATO | E5 | SOSTENUTO |
| Q37 | AG06 | PASS_WITH_EXCEPTION | F | NEGATO | E5 | COPERTO |
| Q38 | AG02 | FAIL | F | NEGATO | E3 | NEGATIVO |
| Q39 | AG02 | FAIL | F | NEGATO | E2 | SOSTENUTO |
| Q40 | AG02 | FAIL | F | NEGATO | E2 | NEGATIVO |
| Q41 | AG03 | INDETERMINATE | ? | IN_ATTESA | E2 | DUBBIO |

## Verifica documentale degli esempi

Sono state percorse le sezioni D1–D5 ed E1–E6 con QV01–QV14. Per ripetere, applicare i metodi riportati nello [standard](../../quality/STANDARD.md) alle posizioni indicate. Le decisioni e le assegnazioni sono ipotesi del caso. [G-901](../../quality/examples/G-901-DOSSIER.md) · [G-902](../../quality/examples/G-902-ARCHIVIO.md)

| Controllo | G-901 · riscontro | G-902 · riscontro |
| --- | --- | --- |
| QV01 | D1–D5, G-901 0.1.0, G901-1 e M-ILL. C inattivi motivati | D1–D5, G-902 0.1.0, G902-1 e M-ARC-01. Derogabilità condizionale compilata |
| QV02 | D3 CHK-01 unico. Rimando a CA-01 in P90-ILL-2 §08 | D3 CHK-01–03 distinti, ciascuno collegato a un CA della fonte fittizia F-ARC |
| QV03 | D2 collega dossier versionato, R1, richiesta, ruolo e CA-01 | D2 lega il ramo TESTI ai file del manifesto M17/r2 e localizza K17/r1 e A-17/r2 |
| QV04 | D3 metodo integrale e atteso di zero divergenze. E3 mostra due righe con ID, titoli e versioni coincidenti | D3 distingue inventario, lingua e condizione immagini. E3 permette di contare due file coerenti, una lingua assente e zero immagini |
| QV05 | E1 separa IE da RA e D3 motiva un confronto semplice. Il giudizio opera sui dati di ruolo illustrativi | D1 ed E1 distinguono IE, RV, RA e AP. D3 motiva il confronto integrale e quello compensativo con fonti distinte |
| QV06 | D4 usa AG e PRO/TE05. P90 §10 esclude deroghe | D4 fissa NAPR, PRO/TE08 e regime locale solo per CA-02. TE17 ha un’accettazione distinta |
| QV07 | E1–E6 identificano GR-901-01, OUT-01 r1 e le versioni dei due input | E1–E6 identificano GR-902-01 e A-17/r2, M17/r2, K17/r1 e ordine t6 |
| QV08 | E2–E3 distinguono applicabilità A, PASS storico e VALID per la stessa revisione | E2–E3 distinguono SOSTENUTO, FAIL storico COPERTO e un escluso con fondamento. Tutti i contributi sono visibili |
| QV09 | E3 rende visibile la tabella di confronto coperta da EV-01 di P90 | E3 mostra la tabella di due file e il valore lingua mancante. E4 documenta un riscontro compensativo separato |
| QV10 | E5 applica AG07, quattro indicatori 0/0/1/0 | E5 applica AG06, indicatori 0/0/1/1. La mancanza per T2 non è stata riscritta come PASS |
| QV11 | E4 motiva l’inapplicabilità. D4 collega il divieto alla fonte | E4 separa W-ARC-02, RISK-ARC-1, EV-COMP-02, TI03, ACC-ARC-17 e ACC-ARC-08. La copertura vale prima di t9 |
| QV12 | D5 richiede analisi d’impatto. E3 dimostra identità delle versioni e non invoca riuso | D5 ed E5 fanno rivalutare scadenza e mutamento, con atto applicabile a ciascun passaggio. Il FAIL di R-ARC-02 rimane storico |
| QV13 | E5 PRO = V nella simulazione. AUT, LIB, NREV, NAPR e l’atto di RA restano condizioni autonome | E5 PRO = V per TE08. RIP, LIB e NAPR hanno basi distinte. Un atto limitato ad accettare il controllo non approva la consegna |
| QV14 | E6 identifica autore, ordine e destinatario. E3 ed E5 espongono i limiti | E6 collega riscontri, decisioni, causa, responsabili e perimetro. La registrazione finale del passaggio resta distinta |

Il confronto con P91 §09 e §10 conferma che il ripristino della versione G2 è un riscontro per la ripresa e che l’atto di ripresa conserva proprie premesse. La chiusura alternativa di P91 richiede le decisioni descritte nel suo perimetro. La deroga illustrativa di G-902 appartiene a F-ARC, mentre per le prescrizioni locali di [P91](../../protocols/examples/P91-verifica-pacchetto.md) vale il regime dichiarato nel suo §10.

## Prove negative del controllo locale

Su copie temporanee separate, la copia integra ha dato codice 0. Applicare una sola variazione per copia e rieseguire lo stesso comando. Le dieci copie alterate hanno dato ciascuna codice diverso da zero.

| Variazione eseguita | Riscontro osservato |
| --- | --- |
| D3 di G-902, chiamare CHK-03 CHK-02 | ID duplicato rilevato |
| Nel template di esecuzione, cambiare E2 in D2 | Elenco canonico non corrispondente |
| Nello standard, cambiare il rimando convenzione di PS-03 in PS-99 | Fonte normativa assente |
| Nella matrice di integrazione, sostituire APP con PRO nella riga TE12 riferita all’approvazione | Coppia APP mancante e PRO duplicata |
| Cambiare il risultato AG02 da FAIL a PASS | Difetto nel vincolo che impedisce di compensare un requisito NEGATIVO |
| Cambiare il risultato AG04 da INDETERMINATE a PASS | Difetto nel vincolo che impedisce il passaggio su fatti ignoti |
| In X07, cambiare il valore Accettazione da F a V | Q38 diverge dall’atteso. Il requisito umano è determinante per l’aggregato |
| In Q22 sostituire il ruolo IE con AP | La decisione diverge dall’atteso. L’autorità del passaggio è consultata |
| In Q09 cambiare a V il fondamento del controllo N | Q09 diverge dall’atteso. Il fondamento cambia il trattamento dell’inapplicabilità |
| In G-901 cambiare la versione osservata D-01 da 1.0.0 a 1.1.0 | Il confronto dei dati dell’esempio con P90 rileva la differenza |

La prova negativa dimostra sensibilità alla mutazione nella copia esaminata. Per applicazioni reali, la sufficienza delle evidenze e la validità degli atti restano giudizi da accertare con le fonti applicabili.
