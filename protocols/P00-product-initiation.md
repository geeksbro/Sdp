# P00 — Product Initiation

## 01 Metadati

| Campo | Valore |
| --- | --- |
| ID e titolo | P00 — Product Initiation |
| Edizione, revisione e stato | 0.1.0 · WP-007/P00-R1 · Per revisione |
| Titolare e assegnazione | Project Owner di SDP, [mandato WP-007](../work-packages/WP-007-PRODUCT-INITIATION.md#mandato-del-project-owner) e DEC-042 |
| Standard applicato | [Protocol Standard](PROTOCOL-STANDARD.md) 0.1.0, WP-003-R1, PS-01–PS-09 |
| Fonti normative | SDP Foundation 0.1.0, [edizioni e identità nel registro](../DECISIONS.md). MP WP-002-R1 DEC-019, PS WP-003-R1 DEC-026, LC WP-004 DEC-031, QG WP-005 DEC-036, ETS WP-006 DEC-042 |
| Decisione e attivazione (C) | Non applicabile — sulla revisione proposta l’approvazione e l’adozione non sono ancora intervenute |

## 02 Obiettivo e applicabilità

**Obiettivo.** Ottenere una Product Vision versionata e contestata criticamente, con problema, utenti, missione, valore, esperienza, risultati, scope e incertezze ricostruibili. L’uscita ordinaria documenta il giudizio umano, l’esito e le condizioni residue.

**Applicabilità.** Avvio di un nuovo prodotto software o ridefinizione sostanziale di problema, destinatari, promessa o confini di un prodotto esistente. Progetti personali, commerciali, strumenti interni, prototipi ed esperimenti sono inclusi quando richiedono questa decisione di prodotto. Piattaforma, stack e dimensione non determinano l’applicabilità.

**Esclusioni.** Correzioni e manutenzione che preservano gli elementi sopra indicati. Progettazione dettagliata di UI, architettura, sviluppo e rilascio sono fuori dal perimetro di P00.

**Definizioni locali (C).** Idea originale è quanto ricevuto alla fonte. Visione è l’identità di prodotto nel tempo. Prima versione ipotizzata è il più piccolo perimetro candidato per ottenere l’esito iniziale. Esito osservabile identifica comportamento, contesto, osservazione e soglia o regola di giudizio. Ipotesi è un’affermazione ancora da corroborare nel perimetro indicato.

## 03 Prerequisiti, dipendenze e ingresso

| Dipendenza | Fonte e disponibilità | Ramo | Ruolo che verifica |
| --- | --- | --- | --- |
| Baseline di progetto | Adozione efficace di MP, PS, LC, QG, ETS e P00 con G-000. Edizioni risolvibili dal registro del progetto | Avvio operativo | AV |
| Autorità e ambiente documentale | Mandato umano efficace, designazioni, ubicazione relativa dei registri e accesso alle fonti necessarie | Avvio operativo | AV |
| Baseline prodotto esistente (C) | Ultima visione o decisione identificabile e delta proposto. Il responsabile del prodotto fornisce il riferimento e l’eventuale indisponibilità documentata | Ridefinizione | AV |
| Handoff e cambi in corso (C) | Registro ETS, atti e versioni correnti prima di proseguire. Il precedente IE o il custode indicato li rende reperibili | Ripresa o sostituzione | AV e RA |

| Controllo | Riscontro | Ruolo |
| --- | --- | --- |
| ING-01 | IN-01 con testo o riferimento fedele, provenienza e sequenza, anche se incompleto | AV |
| ING-02 | IN-02, identità e condizioni sopra indicate, formalizzate nel quadro. AV accerta AVV. RA accerta AUT, LIB, AVV e decide TE01 | AV e RA |
| ING-03 | IN-03 attivo con base e delta reperibili. Eventuali lacune che impediscono l’ingresso sono registrate | AV |
| ING-04 | IN-04 attivo con difformità, limiti, stato e autorità confrontati con fonti correnti. RA verifica le condizioni di TE17 quando c’è stato un fermo | AV e RA |

La registrazione amministrativa dell’idea e TE00 hanno gli effetti circoscritti dal [Lifecycle LC-02–LC-04](../lifecycle/LIFECYCLE.md). Il contesto di avvio segue [MP-04.1](../MASTER-PROTOCOL.md). Le designazioni e l’indipendenza si verificano per ciascun giudizio secondo MP-02.2.

## 04 Input

| ID e nome | Categoria e condizione | Provenienza | Minimo | Validità e ruolo | Ingresso |
| --- | --- | --- | --- | --- | --- |
| IN-01 Idea originale | O | Proponente o fonte trasmessa da PO | Testo o fonte fedele, autore o produttore, ordine, vincoli espliciti | AV verifica risoluzione e attribuzione, contenuto incompleto ammesso | ING-01 |
| IN-02 Contesto di avvio | O | PO o delegato umano competente e registro di baseline | Mandato, perimetro, ruoli, durata, limiti, versioni, criteri | AV e RA verificano gli atti per l’operazione corrente | ING-02 |
| IN-03 Base precedente | C · ridefinizione di un prodotto esistente | Custode o responsabile prodotto | Versione della visione o atto vigente, proposta di delta, condizioni note | AV confronta l’oggetto identificato con il mandato | ING-03 |
| IN-04 Quadro di continuità | C · nuova assegnazione su esecuzione aperta o fermo registrato | Registri ETS e lifecycle | HF quando cambia l’esecutore, atti, stato, riferimenti, restrizioni | AV e RA accertano versione, ordine e competenze | ING-04 |
| IN-05 Ricerca o contesto pregresso | F | Fonte dichiarata e reperibile | Materiali accessibili, versione, limiti e consensi quando dovuti | IE registra provenienza e valuta pertinenza per l’uso | Supporto |

## 05 Ruoli e responsabilità

| Ruolo | Compiti e punto decisionale | Fonte |
| --- | --- | --- |
| PO o delegato umano nei termini di MP-01.2 | Adozione nel progetto, mandato e designazioni. PO registra o conferma orientamenti di prodotto, valuta il rischio per i ruoli, decide l’eventuale annullamento | Baseline e atti del progetto |
| AV | Preparazione autorizzata, verifica di ingresso e designazioni | Nomina documentata |
| Implementation Engineer (IE) | Raccoglie, propone, contesta, redige, verifica G0, prepara registri e handoff nel perimetro | Mandato e assegnazione |
| RA | Accerta guardie, avanzamenti, risoluzioni, riprese e chiusure. Mantiene separati stato e giudizi | Designazione per operazione |
| Reviewer (RV) | Giudica indipendentemente la versione e le evidenze, registra il verbale | Assegnazione per giudizio e MP-02.2 |
| Approver (AP) | Approver umano competente emette approvazione, rinvio o rifiuto e ne motiva limiti e rischio | Assegnazione per giudizio e MP-02.2, MP-10.2 |
| RI (C) | Chi rileva un impedimento registra la causa o ne assicura la segnalazione nel proprio perimetro secondo MP-09.1 | [Catalogo LC](../lifecycle/STATI.md), quando emerge una causa |
| Referente o esperto (C) | Se autorizzato e necessario, produce contributi attribuiti su utenti, vincoli o fattibilità. Il giudizio resta al ruolo competente | Designazione o fonte di contributo |

## 06 Procedura operativa

### P00.1 — Acquisizione e attivazione

AV MUST registrare IN-01 preservando l’originale e classificando separatamente contenuto esplicito, interpretazioni, ipotesi, lacune, decisioni pendenti e vincoli. AV MUST limitare la ricezione senza mandato alle operazioni amministrative consentite. RA MUST accertare ING-01–04 secondo applicabilità prima di TE01. Con atto assente o inapplicabile l’istanza rimane in E0 se TE00 era consentita, altrimenti resta una richiesta ricevuta.

### P00.2 — Raccolta mirata e definizione del problema

IE MUST riusare informazioni pertinenti, ordinare le domande per impatto sul prossimo giudizio e formulare solo quelle che risolvono le incertezze rilevanti. IE MUST spiegare il motivo della domanda, registrare fonte, risposta e ordine e distinguere proposta, scelta attestata e dato aperto. IE MUST descrivere problema primario, secondari quando emersi, persone e contesto, frequenza, rilevanza, conseguenze, rimedi attuali, loro limiti e motivo per intervenire. IE MUST tenere la soluzione candidata distinta dal problema e classificare i dati mancanti.

### P00.3 — Persone e identità di prodotto

IE MUST identificare utenti primari, secondari e beneficiari pertinenti, contesti, obiettivi, necessità informative, difficoltà, vincoli, aspettative e comportamenti ipotizzati. IE MUST distinguere osservazioni accessibili da dichiarazioni e ipotesi e segnalare esplicitamente l’assenza di ricerca quando pertinente. IE MUST formulare missione, visione, proposta di valore, promessa, principi, esperienza desiderata, obiettivi, risultati osservabili, elementi distintivi ipotizzati e non-obiettivi, collegandoli a problema e persone. IE MUST mantenere UI, architettura e funzioni tecniche al livello di opzioni concettuali.

### P00.4 — Contestazione e decisioni di indirizzo

IE MUST documentare assunzioni implicite, contraddizioni, obiettivi vaghi, rischi e complicazioni senza contributo al valore. IE MUST confrontare la proposta con almeno un’alternativa pertinente, inclusa dove sensata una soluzione senza nuovo software o il rinvio. IE MUST valutare desiderabilità, fattibilità preliminare e sostenibilità separatamente, con limiti, e presentare al PO le contraddizioni e le scelte con effetti. IE MUST registrare quali alternative restano aperte, quali vengono scartate e la provenienza delle scelte, preservando l’autorità di prodotto del PO. Una stima preliminare resta un’ipotesi finché non è verificata con metodo pertinente.

### P00.5 — Perimetro, proporzionalità e incertezze

IE MUST separare perimetro di prodotto e prima versione candidata, con inclusioni, esclusioni, dipendenze, vincoli, presupposti e rischi. IE MUST registrare per ogni questione l’effetto sui criteri e sul prossimo passaggio. IE MAY proseguire nel lavoro autorizzato con ipotesi tracciate quando perimetro, decisione e controlli necessari restano determinabili, indicando chi le verificherà e quando. IE MUST segnalare come impedimento l’incertezza che impedisce un giudizio richiesto o lascia indeterminabili le conseguenze rilevanti. IE MUST proporzionare profondità e separazione dei supporti al rischio e conservare tutti i dati richiesti.

### P00.6 — Consegna alla verifica e G0

IE MUST consegnare la versione candidata di OUT-01 con metodo, autore, registri e prove accessibili. RA MUST accertare ESE e le altre guardie di TE02 prima della verifica formale. IE MUST eseguire G-000 sulla versione consegnata, registrare OUT-02 e dimostrare la copertura dei criteri con il [Quality Gate G0](p00/G0-CONCEPT-REVIEW.md). RA MUST acquisire il quadro corrente e accertare tutte le guardie prima di TE03. Un esito negativo o indeterminato attiva §10 per il perimetro interessato.

### P00.7 — Revisione, decisione e chiusura

RV MUST giudicare indipendentemente la versione e i riscontri, motivando l’esito. RA MUST applicare TE06 per il rientro da CHANGES REQUESTED quando le relative guardie sono provate e TE07 per l’inoltro dopo revisione adeguata. AP MUST motivare l’atto umano sul quadro corrente secondo §08 e §11. RA MUST registrare la chiusura appropriata e le pendenze tramite TE12 o TE13 quando dimostrabile. IE e RA MUST fermare qualsiasi attività di implementazione del prodotto priva di un nuovo mandato efficace.

### P00.8 — Correzione, continuità e conservazione

IE MUST conservare originali, alternative, esiti sfavorevoli, ipotesi confutate e scelte sostituite. IE MUST valutare gli impatti delle modifiche prima del riuso dei risultati e consegnare una nuova versione quando cambia l’oggetto. RA MUST registrare l’invalidazione per il passaggio e applicare TE06, TE15, TE16 o TE17 alle rispettive condizioni. Se cambia l’esecutore, IE MUST produrre OUT-05 e il ricevente MUST ricostruire il quadro e accertare l’assegnazione prima di operare.

**Sequenza.** P00.1 → .2 → .3 → .4 → .5 → .6 → .7. P00.8 accompagna mutamenti, ripresa e handoff. La [matrice P00](p00/INTEGRATION.md) identifica passaggi, guardie, riscontri e condizioni alternative. Se manca una premessa di ingresso RA resta a .1. Se emerge un blocco, RI e RA applicano §10 e conservano la fase. Se RV richiede correzioni, RA applica .8 e torna al passo impattato. Rinvio, rifiuto e annullamento seguono §08.

## 07 Output e artefatti

| ID e nome | Categoria e condizione | Produttore | Minimo | Identificazione | Destinazione |
| --- | --- | --- | --- | --- | --- |
| OUT-01 Dossier Product Vision | O | IE | Idea, Problem Statement, utenti, identità, scope e non-obiettivi, Assumptions Register, Open Questions Register, Concept Review critica, input e fonti | Artefatto e versione ETS con sezioni citabili | RA, RV, AP e PO |
| OUT-02 Registro G0 e prove | C · TE02 effettuata e G0 valutato o tentato | IE | E1–E6, risultati, applicabilità, limiti, riferimenti | GR, VFY, VR ed evidenze ETS | RA, RV e AP |
| OUT-03 Product Initiation Decision | C · AP emette un giudizio o PO annulla | AP o PO per atto, RA per registrazione | Versione se disponibile, esito, ragioni, competenza, rischi, limiti, questioni residue, quadro | Atto, SNAP e decisione ETS | PO, custode e RA |
| OUT-04 Registro di correzione o blocco | C · causa, variazione materiale, review correttiva o restrizione registrata | IE e RA per le rispettive attività | Causa, impatti, storia, atti, riscontri e condizioni di ripresa | I, CHG o record ETS pertinente | RA e ruoli coinvolti |
| OUT-05 Handoff | C · cambia l’esecutore di un’istanza aperta | IE uscente o custode autorizzato | Mandato, autorità assegnate, quadro, stato, pendenze, registri, restrizioni, operazioni | HF ETS e riscontro del ricevente | IE entrante, AV e RA |
| OUT-06 Consuntivo lifecycle | O | RA | Stato, esiti e pendenze per il passaggio o l’arresto documentato, compresa la chiusura quando intervenuta | Istanza, passaggio e snapshot o riferimento al quadro | Registro di progetto |
| OUT-07 Materiale di approfondimento | F | IE o referente | Fonti integrative pertinenti con provenienza e limiti | Riferimento portabile | Dossier |

OUT-01 può essere un dossier di lavoro se l’annullamento interviene prima della consegna. Se l’istanza operativa non viene aperta, rimane il solo riscontro amministrativo consentito. [Template e guida](p00/TEMPLATES.md)

## 08 Uscita e accettazione

| Esito | Condizioni, output e criteri | Autorità e registrazione |
| --- | --- | --- |
| Positivo | OUT-01/02/03/06, CA-01–CA-12 correnti, CA-13 e CA-14 adeguati, blocchi risolti e rami applicabili documentati secondo CA-15/16. TE03, TE07 e TE09 precedono TE12 | RV indipendente emette il giudizio, AP indipendente umano approva, RA accerta e chiude |
| Correzioni richieste | REVIEW con CHANGES REQUESTED, piano e impatto in OUT-04/06, CA-15. TE06 solo con AUT, COR, RICH e CAM | RV giudica, RA accerta e conserva |
| Informazioni insufficienti | Causa e perimetro in OUT-04/06 (CA-15). In E4 AP può rinviare via TE10 con OUT-03/06 (CA-14). Prima di E4 il fermo conserva la fase | RI/RA documentano, AP per il rinvio |
| Rifiuto (C) | In E4 atto idoneo e motivato TE11, poi TE13 su NEG. OUT-03/06, CA-14/15 per atti e condizioni applicabili | AP rifiuta, RA chiude |
| Abbandono (C) | Atto motivato di annullamento PO, TE14 poi TE13. OUT-03/06 e OUT-04 quando attivo, CA-14/15 | PO annulla, RA chiude |

**Decisioni aggiuntive (C).** Cambio formale, sostituzione mandato, risoluzione e ripresa si registrano se intervenuti secondo §10. Giudizi precedenti restano riferiti alla loro versione. Per qualsiasi lavoro successivo serve un nuovo mandato. [MP-04–MP-05](../MASTER-PROTOCOL.md)

| ID | Applicabilità | Oggetto/versione e metodo | Esito osservabile | Verificatore | Evidenze |
| --- | --- | --- | --- | --- | --- |
| CA-01 | G0 | OUT-01 candidato e IN-01 · confronto dei campi e delle fonti | Problema, effetti e rimedi sono distinguibili dalla soluzione proposta | IE | EV-01, EV-02 |
| CA-02 | G0 | OUT-01 candidato · lettura di gruppi e contesti | Primari e beneficiari identificabili. Secondari e limiti registrati o motivati | IE | EV-02 |
| CA-03 | G0 | OUT-01 candidato · percorrere valore→bisogno | Promessa e valore sostengono un bisogno attribuito a un gruppo | IE | EV-02 |
| CA-04 | G0 | OUT-01 candidato · confrontare missione, visione, principi e obiettivi | Identità coerente, obiettivi distinguibili da mezzi e funzioni | IE | EV-02 |
| CA-05 | G0 | OUT-01 candidato · esercitare la regola dei risultati attesi | Ogni obiettivo principale ha osservazione, contesto e regola o soglia | IE | EV-02 |
| CA-06 | G0 | OUT-01 candidato · confrontare scope, prima versione e vincoli | Confini distinti, esclusioni esplicite, opzioni ipotizzate separate | IE | EV-02 |
| CA-07 | G0 | OUT-01 candidato e fonti versionate · campionamento ammesso solo come supporto oltre ai fatti determinanti | Fatti determinanti attribuiti e verificabili, ricerche effettive distinte da piani o ipotesi | IE | EV-01, EV-02 |
| CA-08 | G0 | OUT-01 candidato · checklist dei contenuti e criteri | Ogni componente O e C attivo reperibile, C inattivo motivato | IE | EV-02 |
| CA-09 | G0 | OUT-01 candidato · confrontare alternative, obiettivi e contraddizioni | Critica ripercorribile, conflitti decisivi risolti o restano bloccanti | IE | EV-02 |
| CA-10 | G0 | OUT-01 candidato · confrontare tre dimensioni, rischi e dipendenze | Rischi e fattibilità distinti, limiti e prossime verifiche assegnati, nessuna criticità determinante aperta | IE | EV-02 |
| CA-11 | G0 | OUT-01 candidato, decisioni e versioni · seguire rimandi nei due versi | Idea e fonti, scelte e pendenze riconducibili ai record della versione, cambi preservati | IE | EV-01, EV-02, EV-06 se attivo |
| CA-12 | G0 | OUT-01 candidato · valutazione delle lacune sulla decisione richiesta | Ciascuna incertezza rilevante ha effetto dichiarato. Quelle determinanti impediscono un esito favorevole | IE | EV-02 |
| CA-13 | Ingresso e consegna | Quadro corrente e OUT-06 · confronto con ING e ESE quando valutato | Autorità e versione attestabili per ogni avanzamento, dalla ricezione alla consegna | AV e RA | EV-01, EV-03 |
| CA-14 | Revisione o atto umano intervenuti | Versione, deleghe, provenienza, verbale, atto e OUT-06 · confronto LC/MP | Giudizi idonei e motivati per perimetro e versione. Nessuna approvazione dedotta | RV, AP e RA per competenza | EV-03/04/05/06 secondo attivazione |
| CA-15 | Variazione, blocco, rientro, ripresa o chiusura | Versioni, stato, guardie e atti · confronto con cronologia | Risultati interessati, cause e chiusura classificati e conservati, ripresa separata | RA | EV-03, EV-05/06 se attivi |
| CA-16 | Handoff | Quadro e mandato correnti · ricostruzione da registri | Nuovo esecutore identifica fase, autorità, impedimenti e azioni consentite | Ricevente e RA | EV-07 |

## 09 Evidenze e tracciabilità

| ID e tipo MP-06.1 | Cat. e condizione | Controllo | Minimo | Produttore | Reperimento |
| --- | --- | --- | --- | --- | --- |
| EV-01 Dichiarazione | O | CA-01/07/11/13 | Originale attribuito e fonte e classificazione delle sue parti | Proponente, acquisita da AV | Ricezione nel dossier |
| EV-02 Artefatto prodotto | C · valutazione G0 tentata sulla consegna | CA-01–12 | Dossier versionato con passi e osservati, prove per ogni controllo | IE | OUT-01, GR in OUT-02 |
| EV-03 Osservazione | O | CA-13–15 quando pertinenti | Fatti amministrativi e registrazione di passaggio, inclusi condizioni, ruoli e esito | AV e RA | OUT-06 |
| EV-04 Osservazione | C · revisione intervenuta | CA-14 | Verbale RV, provenienza, indipendenza, versione e giudizio | RV | Registro revisione e snapshot |
| EV-05 Approvazione documentata | C · atto favorevole AP | CA-14/15 | Atto, autorità, indipendenza, versione, limiti, rischio e motivi | AP | OUT-03 |
| EV-06 Osservazione | C · rinvio o chiusura alternativa, causa, correzione o cambiamento registrati | CA-11/14/15 | Atto negativo o amministrativo se emesso, storia, impatto valutato, prove per il ramo | RA e autorità dell’atto | OUT-03/04 e registri ETS |
| EV-07 Verifica riproducibile | C · handoff effettuato | CA-16 | Metodo, dati, stato ricostruito, limiti e confronto d’autorità | Ricevente | OUT-05 e riscontro di ricezione |

| Clausola | Criterio o verifica | Evidenze |
| --- | --- | --- |
| P00.1 | CA-01/07/11/13 | EV-01/02/03 |
| P00.2 | CA-01/07/12 | EV-01/02 |
| P00.3 | CA-02/03/04/05/07 | EV-02 |
| P00.4 | CA-03/04/09/10/11 | EV-02/06 |
| P00.5 | CA-05/06/08/10/12 | EV-02 |
| P00.6 | CA-01–13 | EV-01/02/03 |
| P00.7 | CA-13/14/15 | EV-03/04/05/06 |
| P00.8 | CA-11/15/16 | EV-02/03/06/07 |

IE e RA registrano versione, metodo, esito osservato, limiti, prova e fatti di inattività dei campi C per l’operazione di competenza. I record ETS identificano ogni evidenza concreta separatamente dalla specifica locale EV. [Matrice delle evidenze e delle relazioni](p00/INTEGRATION.md) · [ETS-01–08](../evidence/EVIDENCE-TRACEABILITY-SYSTEM.md)

## 10 Impedimenti ed eccezioni

RI segnala a RA. RA registra le cause nel registro degli impedimenti con le pertinenti viste ETS e decide entro il mandato, applicando MP-09 e, in caso di conflitto di fonte, MP-01.3. Casi locali (C) comprendono contraddizione determinante, origine non accertabile, giudizio privo d’indipendenza, prova insufficiente, versione divergente e questioni che impediscono una decisione richiesta. Per ciascuna causa RA associa l’ambito fermato e la condizione verificabile per riprenderlo, come atto competente, nuova versione, nuova verifica o rideterminazione di autorità. TI02 e TE17 restano distinti. Correzioni nel perimetro seguono le guardie di TE06 o TE15. Cambi formali seguono MP-07, con TE16 solo alle condizioni LC per lo stesso perimetro.

**Derogabilità.** Nessuna prescrizione locale P00 e nessun controllo G0 sono dichiarati derogabili. **Deroga locale (C).** Non applicabile — l’edizione non prevede deroga locale. L’eventuale applicabilità di altri atti normativi dipende esclusivamente dalle fonti adottate.

## 11 Revisione e approvazione

**Edizione del protocollo.** Il PO titolare mantiene P00 e G-000 nella baseline. L’IE incaricato verifica questa edizione con PS-01–PS-09 e V01–V16. RV assegnato revisiona protocollo, allegati normativi e riscontri di struttura. AP umano competente decide sulla stessa revisione dopo riesame indipendente secondo MP-02.2, MP-04, MP-05 e MP-10.2. Si registrano gli atti nel [registro SDP](../DECISIONS.md) e i riscontri nel [rapporto WP-007](../reports/REPORT-007-PRODUCT-INITIATION.md). **Atti sull’edizione (C).** Non applicabile — revisione e decisione sul candidato non sono ancora intervenute.

**Esecuzione di prodotto.** La versione consegnata richiede REV e APR. Se PO ha determinato contenuti, scelte o evidenze oggetto del giudizio, la sua autorità di indirizzo resta separata dall’approvazione, che spetta a un AP indipendente. Eventuale cumulo RV/AP si valuta solo nelle condizioni di MP-02.2. In assenza d’idoneità si attende. Gli atti si registrano in OUT-03 e nei riferimenti di OUT-06.

## 12 Storico delle modifiche

| Versione e data | Classificazione | Sintesi e clausole | Atti, impatti e precedenti (C) |
| --- | --- | --- | --- |
| 0.1.0 · 2026-11-30 · WP-007/P00-R1 | Prima edizione | P00.1–P00.8, ingresso, visione, critica, G0, giudizi, correzioni e handoff | Assegnazione e mandato DEC-042. Non applicabile — nessuna edizione precedente, ID ritirato, migrazione o deprecazione. Revisione, approvazione e adozione dell’edizione da registrare quando disponibili |
