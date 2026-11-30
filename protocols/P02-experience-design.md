# P02 — Experience Design

## 01 Metadati

| Campo | Valore |
| --- | --- |
| ID e titolo | P02 — Experience Design |
| Edizione, revisione e stato | 0.1.0 · WP-011/P02-R1 · Per revisione |
| Titolare e assegnazione | Project Owner SDP · [mandato WP-011](../work-packages/WP-011-EXPERIENCE-DESIGN.md#mandato-del-project-owner), DEC-066 |
| Standard applicato | [Protocol Standard](PROTOCOL-STANDARD.md) 0.1.0 WP-003-R1, PS-01–PS-09 |
| Fonti normative | Foundation 0.1.0, MP DEC-019, PS DEC-026, LC DEC-031, QG DEC-036, ETS DEC-042, P00/G-000 DEC-047. Sviluppo v0.2.0, architettura WP-009 DEC-060, P01/PRD/G-001 DEC-066. [Registro](../DECISIONS.md) |
| Decisione e attivazione (C) | Il candidato WP-011 attende revisione, approvazione e atto di adozione che specifichi identità e perimetro |

## 02 Obiettivo e applicabilità

Tradurre requisiti di prodotto adottati in contratti osservabili per l’esperienza. Application Flow governa compiti, comportamento, navigazione e interazioni. Design System governa identità di presentazione, elementi riutilizzabili e regole visive, interattive e temporali. P02 è applicabile a prodotti nuovi o cambi di esperienza autorizzati, anche per superfici vocali, testuali e non grafiche. Codice di prodotto, architettura tecnica, modello dati, piano d’implementazione e certificazioni sono fuori perimetro. [Glossario](../artifacts/experience/MODELLO-ESPERIENZA.md)

## 03 Prerequisiti, dipendenze e ingresso

| Prerequisito | Fonte e disponibilità | Ramo | Verifica |
| --- | --- | --- | --- |
| Mandato e baseline normativa | Atto efficace, assegnazioni, scope, edizioni risolte | Operativo | AV e RA |
| Baseline di prodotto | PRD immutabile adottato, Vision e criteri con revisioni, autorità e compatibilità di ambito | Operativo | AV e RA |
| Versioni pregresse e continuità | Registri di prodotto, LC, ETS, custode e uscente | Iterazione, ripresa, handoff | AV e RA |

| Controllo | Fatto richiesto | Ruolo |
| --- | --- | --- |
| ING-01 | Identità, provenienza, designazione e perimetro per l’eventuale TE00 | AV |
| ING-02 | IN-01–03 risolti e correnti. AUT, LIB e AVV per TE01 | AV accerta AVV, RA decide |
| ING-03 | IN-04/05 attivi, con versioni, base d’impatto, restrizioni e autorità risolte. TE17 per ripresa dopo fermo | AV e RA |

In E0, se consentito, AV può repertoriare materiale ricevuto e lacune. Un PRD bocciato, obsoleto o senza adozione applicabile non soddisfa AVV. Una chiusura positiva P01 può contribuire alla base di ingresso, mentre AUT richiede il mandato P02. Un’incertezza secondaria attribuita è ammissibile durante l’esecuzione autorizzata se il giudizio rimane determinabile.

## 04 Input

| ID e nome | Classe | Provenienza | Minimo | Validità e ruolo | Ingresso |
| --- | --- | --- | --- | --- | --- |
| IN-01 Mandato | O | PO o delegato competente | Oggetto, ambito, autorità, attività, ordine, limiti e designazioni | AV e RA accertano efficacia | ING-01/02 |
| IN-02 Baseline prodotto | O | Registro P01 e P00, custodi | Vision, PRD adottato, criteri, vincoli e priorità esatti, atto ed effetti | AV verifica vigenza e compatibilità | ING-02 |
| IN-03 Profilo e norme | O | Baseline normativa e prodotto | Canali, ruoli, piattaforme, convenzioni applicabili e casi pertinenti | AV e IE risolvono provenienza, condizioni e perimetro | ING-02 |
| IN-04 Base precedente | C · iterazione o artefatti preesistenti | Titolare e registri | Versioni, esiti, delta, decisioni e dipendenze | AV e RA accertano validità e impatto | ING-03 |
| IN-05 Quadro di continuità | C · passaggio tra esecutori o fermo | Uscente e registri LC/ETS | Handoff se applicabile, fase, impedimenti, pendenze e prove | AV e RA accertano condizioni operative | ING-03 |
| IN-06 Supporti | F | Ricerca eseguita, prototipo, esperto o piattaforma | Oggetto, autore, condizioni, accessibilità, fonte e limiti | IE qualifica osservazioni e pertinenza | P02.2–.6 |

## 05 Ruoli e responsabilità

| Ruolo | Compito | Assegnazione |
| --- | --- | --- |
| PO o delegato umano competente | Mandati, designazioni, adozione e decisioni di prodotto. PO annulla ove applicabile | Baseline e atti |
| AV | Preparazione e verifica premessa | Designazione di ingresso |
| IE | Elabora Flow e DS, contesta, documenta, verifica G-002 se assegnato, prepara prove e consegna | Mandato e assegnazione di verifica |
| RA | Accerta guardie, registra avanzamenti, correzioni, impedimenti, riprese e conclusioni | Designazione LC |
| RV | Valuta indipendentemente versioni e riscontri | Nomina per giudizio, MP-02.2 |
| AP | Approva, rinvia o rifiuta con atto umano competente e indipendente | Nomina per giudizio, MP-02.2 e MP-10.2 |
| RI e referente (C) | RI registra la causa. Referente contribuisce per ruolo, piattaforma o accessibilità quando pertinente | LC e atto d’incarico, secondo operazione |

## 06 Procedura operativa

### P02.1 — Accertare ingresso e perimetro

AV MUST fissare baseline, mandato, ruoli, accesso e revisioni. RA MUST accertare ING-01–03 applicabili prima di TE01. In assenza di premesse, limitare attività a preparazione E0 consentita e attribuire le lacune.

### P02.2 — Mappare compiti e informazioni

IE MUST derivare compiti, attori, obiettivi e bisogni da PRD e Vision risolti. IE MUST qualificare osservazioni, ipotesi e scelte adottate, rappresentare contesto e carico decisionale, motivare gerarchia, raggruppamenti, destinazioni e ingressi. IE MUST dimostrare la ragione di ciascuna superficie e la copertura dei requisiti comportamentali. [Standard Flow](../artifacts/experience/STANDARD-FLOW.md)

### P02.3 — Specificare contratti osservabili

IE MUST fissare compiti, superfici, azioni, condizioni, stati, feedback, effetti e percorsi normali, alternativi e di recupero. IE MUST risolvere riuso, ripetizioni, uscita e azioni irreversibili applicabili. IE MUST dichiarare la fonte autorevole e il rapporto delle viste derivate con la relativa versione. IE MUST restituire alla fonte competente conflitti con PRD, limiti tecnici o decisioni incompatibili.

### P02.4 — Definire il Design System

IE MUST definire principi, foundations, componenti, token e regole pertinenti al canale. IE MUST accertare responsabilità di componenti, usi, varianti, temi, riferimenti e assenza di cicli. IE MUST preservare l’autorità del Flow sul comportamento e del PRD su requisiti, priorità e soglie. [Standard DS](../artifacts/experience/STANDARD-DESIGN-SYSTEM.md)

### P02.5 — Accessibilità e comportamento temporale

IE MUST integrare accesso ai compiti, strutture percepibili, comunicazione multimodale, focus e adattabilità nelle scelte pertinenti. IE MUST attribuire regole di piattaforma o standard esterni con versione, contesto e verifica. Ogni movimento MUST avere motivo, trigger, esito anche se interrotto e profilo ridotto pertinente. I metodi pianificati MUST identificare l’evidenza futura senza presentarla come prova esistente. [Accessibilità](../artifacts/experience/ACCESSIBILITA.md) · [Motion](../artifacts/experience/MOTION.md)

### P02.6 — Fissare e verificare la consegna

IE MUST fissare una coppia Flow/DS compatibile e tracciabile e documentare il profilo scelto. RA MUST accertare ESE e le altre guardie di TE02. In E2 il verificatore assegnato MUST applicare G-002 alle versioni esatte e registrare prove documentali, esclusioni, cause e GR. Qualora esistano prototipi o prove effettive pertinenti, il verificatore MUST identificarne oggetto e metodo separatamente.

### P02.7 — Giudicare e concludere

RA MUST accertare la ripercorribilità del quadro a ogni passaggio. RV MUST giudicare indipendentemente la coppia e le prove. AP MUST emettere un atto umano motivato sulla stessa versione. RA MUST registrare limiti, atti e conclusione. I futuri P03, P04 e implementazione richiedono mandati propri.

### P02.8 — Rivalutare cambi, impedimenti e consegne

IE e RA MUST applicare MP-07, ETS-04, QG-05 e LC-05/06 conservando ID, esiti e versioni. IE MUST ripercorrere L17/L27 e la matrice WP-009 e isolare impatti certi o incerti prima del riuso. In caso di handoff, l’uscente MUST consegnare limiti, prove, revisioni e pendenze. Il ricevente MUST risolvere i riferimenti e accertare l’assegnazione prima di agire.

**Sequenza.** P02.1 → .2 → .3 → .4 → .5 → .6 → .7. P02.8 si applica al cambio, al blocco o alla continuità. RA applica le condizioni dei rami nella [matrice](p02/INTEGRAZIONE.md).

## 07 Output e artefatti

| ID | Classe | Produttore | Contenuto | Identità e custodia |
| --- | --- | --- | --- | --- |
| OUT-01 Application Flow | O · consegna a verifica | IE | Compiti e contratti osservabili, tracce, decisioni e viste | ART@rev, repository prodotto |
| OUT-02 Design System | O · consegna a verifica | IE | Regole di presentazione, elementi riutilizzabili e profilo di canale, anche minimo | ART@rev, repository prodotto |
| OUT-03 GR e quadro | O · verifica esercitata o passaggio positivo | Verificatore e RA | Verifiche, evidenze, esiti, applicabilità, Snapshot e tracce | GR e SNAP, registri QG/ETS |
| OUT-04 Cambio, fermo o handoff | C · condizione attiva | IE, RI, RA | Delta, impatti, cause, pendenze, atti e ricevente | Relative chiavi ETS/LC, registri |
| OUT-05 Chiusura | O · a conclusione | RA | Esito, coppia di versioni, limiti, atti e riferimenti | Registro LC riferito al quadro |

## 08 Uscita e accettazione

| Conclusione | Condizioni e output | Giudizi e registrazione |
| --- | --- | --- |
| Positiva | OUT-01–03/05, CA-01–05 e CA-06 se attivo, TE12 accertata | Revisione RV e atto AP pertinenti. RA registra |
| Rifiutata o annullata | OUT-05 e CA-07, altri output secondo attività effettiva | Rifiuto AP o annullamento PO, poi TE13 con NEG, RA |

| ID | Applicabilità e oggetto | Metodo e atteso | Ruolo | Prova |
| --- | --- | --- | --- | --- |
| CA-01 | O, quadro corrente | Risolvere mandato, PRD e prerequisiti, scope coerente | AV, RA | EV-01 |
| CA-02 | O, OUT-01@rev | Percorrere compiti, gerarchia, stati, recovery e requisiti con condizioni risolte | Verificatore | EV-02 |
| CA-03 | O, OUT-02@rev | Confrontare regole e usi con Flow, token e componenti risolvibili e regole pertinenti verificabili | Verificatore | EV-02 |
| CA-04 | O, coppia@rev | Controllare profilo, accessibilità, motion applicabile, tracce, versioni e prove, GR corrente | Verificatore, RA | EV-02/03 |
| CA-05 | O per uscita positiva, coppia@rev e quadro | Accertare indipendenza, prove, atti e guardie fino a TE12 | RV, AP e RA | EV-04 |
| CA-06 | C · cambio, ripresa o handoff, quadro corrente | Tracciare impatti, rivalutazioni, nuove prove e autorità | IE, RA | EV-05 |
| CA-07 | C · chiusura negativa, esecuzione e versioni disponibili | Atto pertinente, esiti e cause conservati, TE13 | AP o PO e RA | EV-04/05 |

Ciclo positivo TE00–TE01–TE02–TE03–TE07–TE09–TE12. CHANGES REQUESTED può attivare TE06 con correzione autorizzata. Delta autorizzato può attivare TE15. TE10 conserva il rinvio, TE11 prepara il rifiuto, TE14 prepara l’annullamento. Un FAIL del gate, da solo, attesta la carenza del passaggio.

## 09 Evidenze e tracciabilità

| ID e tipo MP-06.1 | Classe | Criteri | Contenuto | Produttore e custodia |
| --- | --- | --- | --- | --- |
| EV-01 Atti e documenti | O | CA-01 | Mandato, PRD adottato, fonti, nomine | AV/RA, ETS e registro di progetto |
| EV-02 Artefatto e ispezione | O | CA-02–04 | Versioni, percorsi verificati, stati, regole, fonti e limiti | IE, repository prodotto e ETS |
| EV-03 Verifiche e risultati | O per giudizio positivo | CA-04 | Verifica documentale, EV, VR e GR correnti | Verificatore, ETS/QG |
| EV-04 Giudizi e registrazione | O a chiusura | CA-05/07 | Verbali e atti, Snapshot, conclusione e condizioni | RV, AP, PO e RA per competenza, ETS/LC |
| EV-05 Riscontri e analisi d’impatto | C · cambio, causa, ripresa, handoff o chiusura negativa con pendenze | CA-06/07 | Delta, riscontri, esiti storici, limitazioni, autorità e istruttoria di ripresa | IE, RI, RA, registri ETS e LC |

Il verificatore registra esecutore, metodo, condizioni, osservato, versione, ordine, limiti e custodia. L08 indica la versione oggetto della verifica. L27 documenta la dipendenza di una versione o di un piano da una baseline, anche prima che un oggetto futuro esista. [Matrice clausole, criteri e prove](p02/INTEGRAZIONE.md)

## 10 Impedimenti ed eccezioni

RI segnala a RA e registra TI01 nel registro LC. RA delimita l’operazione interessata. Cause locali sono PRD fuori ambito, conflitto con un obbligo, stato applicabile non risolto, incompatibilità delle revisioni, prova fuori versione e giudice in conflitto. TI04 aggiorna la causa, TI02 richiede rimedio e riscontro, TE17 accerta ripresa autorizzata senza promozione di fase. I criteri P02 e G-002 necessari ai passaggi sono inderogabili. TI03 rimane parte del modello adottato e non copre queste carenze. [Guida e cause](p02/GUIDA.md)

## 11 Revisione e approvazione

Per ogni coppia Flow/DS REV e APR sono richieste. RV indipendente e AP umano competente e indipendente applicano MP-02.2 e MP-10.2. Il contributo materiale a oggetto o prova impedisce il giudizio nel perimetro coinvolto. In assenza di persona idonea RA conserva la fase. RM-009-01 resta applicabile. Per l’edizione WP-011 il PO SDP assegna verifica PS-09, revisione e approvazione. I giudizi di edizione, la manutenzione e l’eventuale adozione richiedono atto e registrazione nel fascicolo WP-011. [Checklist](p02/GUIDA.md)

## 12 Storico delle modifiche

| Edizione, revisione e ordine | Classificazione | Clausole e responsabilità | Atti e impatti |
| --- | --- | --- | --- |
| 0.1.0 · WP-011/P02-R1 · 2026-11-30 | Prima edizione | P02.1–P02.8, IE | Mandato DEC-066, prima proposta, adozione pendente |
