# P01 — Requirements Engineering

## 01 Metadati

| Campo | Valore |
| --- | --- |
| ID e titolo | P01 — Requirements Engineering |
| Edizione, revisione e stato | 0.1.0 · WP-010/P01-R1 · Per revisione |
| Titolare e assegnazione | Project Owner di SDP, [mandato WP-010](../work-packages/WP-010-REQUIREMENTS-ENGINEERING.md#mandato-del-project-owner), DEC-060 |
| Standard applicato | [Protocol Standard](PROTOCOL-STANDARD.md) 0.1.0, WP-003-R1, PS-01–PS-09 |
| Fonti normative | Foundation 0.1.0. MP DEC-019, PS DEC-026, LC DEC-031, QG DEC-036, ETS DEC-042, P00 e G-000 DEC-047. Product Context Architecture adottata per lo sviluppo v0.2.0 in DEC-060. [Registro](../DECISIONS.md) |
| Decisione e attivazione (C) | Adozione del candidato pendente. Un eventuale atto futuro MUST identificare la revisione adottata e il perimetro |

## 02 Obiettivo e applicabilità

Derivare da una Product Vision adottata requisiti di prodotto motivati, coerenti, prioritizzati e verificabili. Rendere osservabili i comportamenti richiesti, le condizioni, i risultati attesi e i limiti. L’artefatto di uscita è il Product Requirements Document (PRD). Si applica a una prima definizione di requisiti o a una loro modifica autorizzata entro una Vision vigente. Se cambia la Vision, si rivaluta la base P00 prima di decidere sui requisiti. Progettazione dettagliata, implementazione, collaudo del software e rilascio sono esclusi. [Modello dei requisiti](../artifacts/prd/MODELLO.md)

## 03 Prerequisiti, dipendenze e ingresso

| Prerequisito | Fonte | Disponibilità | Ramo | Verificatore |
| --- | --- | --- | --- | --- |
| Baseline normativa | Registro di progetto e DEC applicabili | Edizioni adottate e accessibili per le operazioni | TE01 e giudizi | AV e RA |
| Vision | P00 e custode prodotto | Versione risolvibile e atto di adozione efficace nel perimetro | TE01 e giudizi | AV e RA |
| Fonti e autorità | PO, registri di mandato ed ETS | Atti, designazioni e fonti reperibili secondo le condizioni di accesso | TE01 e giudizi | AV e RA |
| Baseline prodotto e continuità | Custode, uscente, registri LC ed ETS | Versioni, delta, giudizi, limitazioni e assegnazione accessibili | Cambio o ripresa | AV e RA |

| Controllo | Condizione e prova | Ramo e responsabile |
| --- | --- | --- |
| ING-01 | Identità di prodotto, custodia, designazioni e fonte del perimetro. TE00 registra la preparazione consentita | E0, AV |
| ING-02 | IN-01–03 risolti. Baseline normativa efficace, atto P00 con Vision esatta, obiettivi, destinatari, vincoli, decisioni e ipotesi attribuite. AUT, LIB, AVV accertate separatamente | TE01, AV accerta AVV e RA dispone l’avvio |
| ING-03 | IN-04 e IN-05 attivi risolti, delta, impatti e giudizi utilizzabili nel quadro corrente. In ripresa accertare le condizioni di TE17 | Cambio, continuità, AV e RA |

Una Vision in bozza, priva di atto o fuori perimetro può essere repertoriata in preparazione, se consentito. AV MUST registrare la lacuna e RA MUST sospendere TE01. Un risultato favorevole P00 è un elemento di IN-02. AUT richiede un mandato efficace per P01. Un dato secondario mancante con responsabile e effetto delimitato può essere trattato durante l’esecuzione autorizzata. Un’omissione che rende indeterminabile il prossimo giudizio MUST fermare il passaggio pertinente. [Lifecycle](../lifecycle/LIFECYCLE.md)

## 04 Input

| ID e nome | Classe e condizione | Fonte | Minimo | Validità e verificatore | Ingresso |
| --- | --- | --- | --- | --- | --- |
| IN-01 Mandato | O | PO o delega umana valida e registro | Atto, ambito, limiti, durata, ruoli, attività e ordine | AV e RA accertano efficacia e perimetro | ING-01/02 |
| IN-02 Vision adottata | O | P00, atto competente, custode | Identità e revisione, adozione pertinente, obiettivi, destinatari e fonti originarie | AV risolve versione, limiti e autorità | ING-02 |
| IN-03 Baseline e fonti | O | Registri normativi e del prodotto | Edizioni normative e standard, decisioni, vincoli, ipotesi aperte, fonti attribuite e ordine | AV accerta applicabilità, IE pertinenza | ING-02 |
| IN-04 Base e richiesta di modifica | C · PRD precedente o cambiamento richiesto | Custode e proponente | Versione prima del delta, ragione, atto se richiesto, versioni collegate | AV e RA risolvono base e autorità | ING-03 |
| IN-05 Quadro di continuità | C · sostituzione, rinvio o fermo | Registri ETS e LC, uscente | Ultima fase, impedimenti, giudizi, riferimenti e handoff se cambia esecutore | AV e RA accertano continuità e prove | ING-03 |
| IN-06 Supporti | F | Utenti, esperto, sistemi o materiale pregresso | Origine, metodo se svolto, ambito, accesso e limiti | IE accerta utilizzabilità | Supporto a P01.2 |

## 05 Ruoli e responsabilità

| Ruolo | Compiti e autorità | Assegnazione |
| --- | --- | --- |
| PO o delegato umano competente | Emette mandato e designazioni. Stabilisce gli orientamenti di prodotto, decide cambi formali secondo MP-07 e dispone eventuale annullamento come PO | Baseline e atto di delega se applicabile |
| AV | Registra preparazione, risolve fonti e verifica l’ingresso | Nomina per operazione di avvio |
| Implementation Engineer (IE) | Elicita, contesta, redige, verifica G-001 se assegnato, prepara tracce e consegna. Registra l’autore effettivo di ogni modifica rilevante | Mandato e assegnazione di verifica |
| RA | Accerta guardie e competenze, registra transizioni, conserva esiti e limita le operazioni in presenza di un impedimento | Designazione LC per operazione |
| Reviewer (RV) | Giudica con indipendenza oggetto, versione e prove. Registra esito e ragioni | Designazione per giudizio, MP-02.2 |
| Approver (AP) | Persona competente e indipendente che emette atto di approvazione, rinvio o rifiuto sul quadro corrente | Designazione per giudizio, MP-02.2 e MP-10.2 |
| RI o referente (C) | RI registra la causa o la segnala. Il referente attribuito fornisce osservazioni o giudizi specialistici nei confini autorizzati | LC per RI, fonte e delega del contributo per referente |

## 06 Procedura operativa

### P01.1 — Presa in carico

AV MUST fissare riferimenti e provenienza di IN-01–06 secondo applicabilità. RA MUST registrare l’avvio soltanto con TE01 accertata. In E0 AV MAY indicizzare materiale ricevuto, registrare richieste e lacune entro il perimetro amministrativo consentito.

### P01.2 — Elicitation

IE MUST cercare bisogno e risultato dietro ogni richiesta. IE MUST attribuire a fonte e versione Vision, obiettivi del PO, bisogni, osservazioni, interviste svolte, vincoli organizzativi, norme, prodotti esistenti, decisioni, problemi documentati e ipotesi utilizzati. IE MUST preservare l’originale distinguendo informazione, interpretazione, proposta, ipotesi e requisito adottato. Una ricerca o un’intervista è riferibile come fatto solo se eseguita e documentabile. IE MUST registrare lacune, contraddizioni, domande mirate, responsabile e decisione condizionata.

### P01.3 — Formalizzazione

IE MUST redigere ogni capacità o qualità secondo [standard PRD](../artifacts/prd/STANDARD.md), con identità, fonte legittima, contesto, effetto osservabile e condizioni. IE MUST distinguere FR, NFR, regole di dominio, vincoli, preferenze e ipotesi. Un vincolo di soluzione MUST risolvere l’atto autorizzante e la sua applicabilità. IE MUST trattare obblighi esterni di interpretazione incerta come quesiti attribuiti, richiedendo il contributo specialistico pertinente prima del giudizio che ne dipende. IE MUST motivare le categorie NFR applicabili o l’esclusione pertinente.

### P01.4 — Criteri e copertura

IE MUST associare almeno un criterio di accettazione a ciascun requisito applicabile. Condizioni, input, osservazione, successo, fallimento, limiti, metodo ed evidenza prevista MUST essere ricostruibili. Quando un valore è ignoto, IE MUST registrare responsabile, condizione e momento di risoluzione. IE MUST confrontare perimetro, obiettivi, bisogni, casi limite, errori e recupero, operazioni irreversibili, ruoli e persistenza. La copertura MUST essere ricostruibile in entrambe le direzioni. IE MAY adottare Given–When–Then quando facilita la verifica.

### P01.5 — Contestazione e priorità

IE MUST verificare utilità, chiarezza, univocità, coerenza, atomicità, origine, verificabilità, completezza, neutralità di soluzione, fattibilità preliminare, duplicati e dipendenze. MUST presentare almeno una correzione o alternativa pertinente per ogni conflitto sostanziale e descrivere i compromessi. MUST attribuire perimetro, priorità e rischi, dichiarando costi ignoti e portando le decisioni alla fonte competente. [Guida operativa](p01/GUIDA.md)

### P01.6 — Consegna e verifica

IE MUST fissare OUT-01 e consegnarlo con prove accessibili per TE02. In E2 il verificatore assegnato MUST eseguire [G-001](p01/G001-REQUIREMENTS-REVIEW.md) sulla revisione esatta, registrare OUT-02 e associare OUT-03. Le prove qui richieste accertano la definizione documentale. Le verifiche del prodotto pianificate restano nel loro ambito, con metodo e prova futura, fino a una distinta esecuzione osservata.

### P01.7 — Revisione e giudizio

RA MUST verificare la base corrente e le guardie a ogni passaggio. RV MUST motivare il giudizio indipendente. AP MUST fondare l’atto umano sulla stessa revisione e sul relativo quadro corrente. RA MUST registrare chiusura e condizioni residue. Gli eventuali atti di adozione della versione e della Product Baseline MUST identificare separatamente perimetro ed efficacia. Il lavoro successivo richiede il proprio mandato.

### P01.8 — Cambi, fermo e continuità

IE MUST preservare identificativi, esiti, originali, revisioni e cause. IE e RA MUST applicare MP-07, ETS-04, QG-05 e LC-05 a ogni delta significativo, prima di riusare prove. Se serve correzione, rientrare nella fase autorizzata tramite la transizione applicabile. Se cambia l’esecutore, IE MUST produrre l’handoff e il ricevente MUST verificare versione, fonti, competenza e limiti. [Impatto e ripresa](p01/GUIDA.md)

**Sequenza.** P01.1 → P01.2 → P01.3 → P01.4 → P01.5 → P01.6 → P01.7. P01.8 si applica ai cambi, alla ripresa e alla continuità. [Matrice Lifecycle](p01/INTEGRAZIONE.md)

## 07 Output e artefatti

| ID | Classe e condizione | Contenuto e versione | Produttore e custodia |
| --- | --- | --- | --- |
| OUT-01 PRD | O · consegna alla verifica | Revisione immutabile e criteri riferibili | IE, repository prodotto e relativo indice |
| OUT-02 Gate Result G-001 | O · giudizio di passaggio positivo richiesto, o gate esercitato | GR, definizione, check, prove, aggregato, versione PRD e decisione d’uso | Verificatore assegnato, registro QG/ETS |
| OUT-03 Traccia e quadro di decisione | O · per il giudizio pertinente | Registri L01–L27 pertinenti, Snapshot, atti e prove risolvibili | IE, RA e titolari del giudizio, registri ETS e LC |
| OUT-04 Registro di cambio, impedimento o handoff | C · si verifica la condizione | Occorrenze, versione e valutazione d’impatto, atti, restrizioni e ricezione | IE, RI o RA secondo operazione, registri di progetto |
| OUT-05 Chiusura | O · si conclude | Riferimenti, esito, ambito, versioni, autorità, atti e pendenze | RA, registro LC |

## 08 Uscita e accettazione

I CA di questa sezione sono criteri di conformità a P01. I criteri di accettazione del prodotto appartengono alla revisione PRD.

| Conclusione | Condizioni, output e criteri | Decisioni richieste | Registrazione |
| --- | --- | --- | --- |
| Positiva | OUT-01–03 e OUT-05 correnti. CA-01–04, CA-06 e CA-05 se attivo. Tutte le guardie di TE12 accertate | Giudizio favorevole RV e atto AP sul medesimo quadro. Eventuale atto di adozione con portata ed efficacia | RA |
| Rifiutata o annullata | OUT-05, CA-07, prove e pendenze. OUT-02–04 secondo attività e condizioni effettive | Rifiuto umano idoneo o annullamento PO | RA tramite TE13 |

| ID | Criterio, versione e condizione | Metodo e atteso | Verificatore | Evidenza |
| --- | --- | --- | --- | --- |
| CA-01 | Ingresso · baseline e revisione applicabili · O | Risolvere mandato, Vision adottata, ruolo, decisioni e perimetro coerenti | AV, RA | EV-01 |
| CA-02 | Perimetro, provenienza e copertura · revisione OUT-01 · O | Percorrere obiettivi, bisogni, fonti, requisiti, casi rilevanti e limiti. Copertura o esclusione motivata | IE assegnato | EV-02 |
| CA-03 | Qualità e verificabilità · revisione OUT-01 · O | Giudicare requisiti e condizioni, criterio osservabile, metodo e prova futura. Risolvere conflitti e priorità | IE assegnato | EV-02, EV-03 |
| CA-04 | Tracciabilità e uso corrente · revisione OUT-01/02 · O | Risolvere relazioni, revisioni, prove distinte dai piani e controllo G-001 favorevole della stessa versione | IE assegnato, RA | EV-03 |
| CA-05 | Delta e continuità · quadro corrente · C | Ripercorrere L17/L27, autorità e atti, con prove di correzione e decisione esplicita sul riuso | IE, RA | EV-04 |
| CA-06 | Revisione, atto e chiusura · revisione consegnata · O per l’uscita positiva | Controllare indipendenza, PRO, RIV, APP e POS sul quadro corrente. Registrare TE12 | RV, AP, RA per competenza | EV-05 |
| CA-07 | Chiusura negativa · C | Verificare rifiuto o annullamento, conservare riscontri, impedimenti e limiti. Registrare TE13 | AP o PO per atto, RA per chiusura | EV-05 |

Il cammino positivo è TE00, TE01, TE02, TE03, TE07, TE09, TE12, salvo iterazioni. Un giudizio negativo del gate determina un passaggio bloccato secondo §10. AP può rinviare (TE10) o rifiutare in E4 (TE11). PO può annullare da una fase aperta ammissibile (TE14). RA chiude negativamente con TE13 quando NEG è dimostrata.

## 09 Evidenze e tracciabilità

| ID | Classe e tipo MP-06.1 | Provenienza e contenuto | Produttore e custodia |
| --- | --- | --- | --- |
| EV-01 | O · documenti e decisioni | Fonte, Vision adottata, ambito, atti e controllo ingresso | AV e RA, ETS e registro di mandato |
| EV-02 | O · artefatto e analisi riproducibile | Revisione fissata del PRD, tracce, ragioni e criterio di copertura | IE, PRD e registro verifiche |
| EV-03 | O per giudizio positivo · verifiche e risultati | Osservazioni documentali correnti L07–L13 e GR, con versione e limiti | Verificatore assegnato, QG e registro ETS |
| EV-04 | C · delta, impedimento o handoff · analisi, riscontri e decisioni | Delta, versioni, perimetro impattato, nuovi giudizi, impedimenti o consegna | IE, RI e RA secondo la causa, ETS e LC |
| EV-05 | O a chiusura · atti e riscontro finale | Verbale RV, atto AP o PO applicabile, Snapshot, transizione e pendenze | RV, AP, PO e RA secondo atto, LC ed ETS |

Le etichette EV identificano il tipo di riscontro previsto per P01. Ogni occorrenza usa la chiave ETS della fonte. IE MUST fissare condizioni, metodo, ambiente quando rilevante, autore, versione, ordine, esito osservato, limiti e validità. [Matrice normativa e relazioni](p01/INTEGRAZIONE.md) · [Catalogo evidenze](../evidence/EVIDENCE-CATALOG.md)

## 10 Impedimenti ed eccezioni

RI MUST registrare causa e ambito secondo TI01. RA MUST conservare la fase corrente e bloccare le operazioni esposte. Nuovo riscontro senza rimozione della causa usa TI04. Ordinaria risoluzione con nuove verifiche usa TI02, seguita da TE17 se tutte le guardie sono accertate. I criteri P01 e i controlli G-001 applicabili sono inderogabili nella definizione locale. TI03 resta una transizione del modello comune e non fornisce copertura per queste condizioni. Proseguire dove la causa è separabile e l’operazione rimane autorizzata. [Cause e rientri](p01/INTEGRAZIONE.md)

| Impedimento locale | Perimetro e prova per risoluzione ordinaria |
| --- | --- |
| Vision inefficace, mandato o ruolo assenti | Fermo del passaggio interessato. AV e RA risolvono nuovo atto, revisione, competenza e perimetro |
| Obblighi incompatibili o valore/condizione determinante ignoti | IE individua requisiti e cause. Dopo chiarimento competente, nuova versione e verifica G-001 pertinente. RA accerta ripresa |
| GR o evidenze fuori versione, o giudice in conflitto | Fermo dell’inoltro o della chiusura. Verificatore rinnova prove o dimostra riuso. Il titolare assegna ruolo idoneo e RA accerta nuovamente |

## 11 Revisione e approvazione

REV e APR sono richieste per la conclusione positiva. RV deve essere indipendente dalla redazione e dalle attività giudicate. AP MUST essere umano, competente e indipendente secondo MP-02.2 e MP-10.2. Esprimere un bisogno di prodotto è un contributo da valutare in base all’attività effettiva. Scrivere materialmente un requisito, il criterio o una prova giudicata richiede accertamento del conflitto per il relativo perimetro. In assenza di un ruolo idoneo RA MUST sospendere il passaggio. Il caso individuale resta soggetto a RM-009-01. Limiti e giudizi MUST essere versionati. [Guida e checklist](p01/GUIDA.md)

Per la revisione di questa edizione di P01 e dei relativi materiali, il titolare SDP assegna verifica strutturale, Reviewer indipendente e Approver umano secondo PS-09. Il verificatore consegna gli esiti PS-01–PS-09 sul candidato. Verbale, decisione di edizione ed eventuale adozione confluiscono nel fascicolo WP-010 e nel registro SDP. Per i giudizi su un singolo PRD si usano invece i ruoli assegnati dal mandato di prodotto e OUT-02–05. Il titolare affida la manutenzione normativa mediante mandato distinto e adotta la versione con atto specifico.

## 12 Storico delle modifiche

| Edizione, revisione e data | Classificazione | Modifica e responsabilità | Atti e impatti |
| --- | --- | --- | --- |
| 0.1.0 · WP-010/P01-R1 · 2026-11-30 | Prima edizione | Clausole P01.1–P01.8, IE | Mandato DEC-060. Prima proposta per revisione, senza predecessore. Attivazione pendente |
