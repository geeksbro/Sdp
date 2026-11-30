# P03 — Technical Architecture

## 01 Metadati

| Campo | Valore |
| --- | --- |
| ID e titolo | P03 — Technical Architecture |
| Edizione, revisione e stato | 0.1.0 · WP-012/P03-R1 · Per revisione |
| Titolare e assegnazione | Project Owner SDP · [mandato WP-012](../work-packages/WP-012-TECHNICAL-ARCHITECTURE.md#mandato-del-project-owner), DEC-071 |
| Standard applicato | [Protocol Standard](PROTOCOL-STANDARD.md) 0.1.0 WP-003-R1, PS-01–PS-09 |
| Fonti normative | Foundation 0.1.0, MP DEC-019, PS DEC-026, LC DEC-031, QG DEC-036, ETS DEC-042, P00/G-000 DEC-047. Sviluppo v0.2.0, architettura WP-009 DEC-060, P01/PRD/G-001 DEC-066, P02/Flow/DS/G-002 DEC-071. [Registro](../DECISIONS.md) |
| Decisione e attivazione (C) | Il candidato WP-012 attende revisione, approvazione e atto di adozione sul proprio perimetro |

## 02 Obiettivo e applicabilità

Tradurre Product Vision, requisiti e contratti di esperienza vigenti in una definizione tecnica verificabile. Il TRD governa organizzazione, dipendenze, tecnologie, contratti e responsabilità di applicazione. Data Architecture governa significato, struttura, integrità, fonti, conservazione ed evoluzione dei dati. P03 si applica al primo assetto o ai cambi autorizzati, per software locale, remoto o distribuito, indipendentemente da linguaggio e piattaforma. Codice di prodotto, prove di concetto implementate durante questo WP, pianificazione P04 e rilascio sono fuori perimetro. [Glossario](../artifacts/architecture/GLOSSARIO.md)

## 03 Prerequisiti, dipendenze e ingresso

| Prerequisito | Fonte e disponibilità | Ramo e verificatore |
| --- | --- | --- |
| Autorità e norme | Atto efficace, assegnazioni, scope, limitazioni, edizioni risolte | Tutti, AV e RA |
| Premesse di prodotto | Vision adottata, PRD adottato e vigente, versioni e criteri esatti, Product Baseline e atti | Tutti, AV |
| Esperienza | Flow e DS applicabili, adottati, compatibili con PRD e fra loro, o inapplicabilità motivata dalla fonte competente | Giudizio ordinario, AV e RA |
| Vincoli e incertezze | Fonti di vincoli tecnici autorizzati, rischi, dipendenze e questioni con responsabilità | AV e IE, esecuzione |
| Continuità | Registri ETS/LC, custode, impatti, prove e custodia | Riesame, ripresa o handoff, AV e RA |

| Controllo | Fatto richiesto | Ruolo |
| --- | --- | --- |
| ING-01 | Perimetro amministrativo, fonte, incarico e identificabilità per TE00 se consentita | AV |
| ING-02 | IN-01–04 risolti secondo ramo. AVV, AUT e LIB separatamente per TE01 | AV accerta AVV, RA decide |
| ING-03 | IN-05 attivo con base, atto, permessi, delta e titoli. In ripresa si accerta TE17 | AV e RA |

E0 consente repertorio, lettura autorizzata e registrazione di lacune. Il ramo preliminare richiede un mandato efficace espressamente circoscritto, Vision e PRD adottati, domande verificabili e limiti. Può attivare uno studio in E1 con AVV pertinente al suo perimetro, anche con P02 in corso. Produce ipotesi e opzioni con custodia separata dal candidato da giudicare. Non usa la consegna ordinaria TE02 di P03. Un nuovo perimetro operativo richiede un proprio mandato e ingresso. Il riuso del materiale preliminare richiede verifica di vigenza e dipendenze. La conclusione di P02 non conferisce AUT. [Guida](p03/GUIDA.md)

## 04 Input

| ID e nome | Classe | Provenienza | Minimo | Validità e ruolo | Ingresso |
| --- | --- | --- | --- | --- | --- |
| IN-01 Mandato | O | PO o delegato competente | Oggetto, capacità operative, ruoli, ambito, limiti e ordine | AV/RA accertano efficacia | ING-01/02 |
| IN-02 Baseline di prodotto e norme | O | Custodi P00/P01 e registri | Vision/PRD esatti, atti, soglie, norme applicabili e limitazioni | AV verifica vigenza e allineamento | ING-02 |
| IN-03 Esperienza | C · ramo ordinario e artefatti applicabili | P02, custodi e atti | Flow e DS esatti, punti d’uso e contratti osservabili, adozione e compatibilità | AV verifica condizioni, fonti ed eventuale inapplicabilità | ING-02 |
| IN-04 Contesto tecnico | O | Mandato, fonti tecniche e registri | Vincoli efficaci, rischio, quesiti, ambiente, sistemi e compatibilità note | AV e IE verificano provenienza e rilevanza | ING-02 |
| IN-05 Cambio o continuità | C · iterazione, ripresa o riassegnazione | Registri ETS/LC e custodi | Baseline prima del delta, atti, valutazione d’impatto, cause, prove e handoff | AV e RA verificano vigenza e autorità | ING-03 |
| IN-06 Supporti | F | Valutatori, fonti tecniche, esperti | Versione, metodo, condizioni, limiti e custodia | IE accerta pertinenza e accesso | P03.2–.6 |

## 05 Ruoli e responsabilità

| Ruolo | Compito | Assegnazione |
| --- | --- | --- |
| PO o delegato competente | Mandati, limiti, nomine, scelte di prodotto, adozione. PO annulla ove applicabile | Baseline e atti |
| AV | Inventario, autorizzazioni e prove d’ingresso | Designazione LC |
| IE | Valuta alternative, redige TRD/Data, registra decisioni, verifica G-003 se assegnato e prepara handoff | Mandato e assegnazione di verifica |
| RA | Accerta guardie, passaggi, correzioni, cause, riprese e chiusure | Designazione LC |
| RV | Esamina indipendentemente versioni, fonti, scelte e prove | Nomina e MP-02.2 |
| AP | Approva, rinvia o rifiuta con giudizio umano competente e indipendente | Nomina, MP-02.2 e MP-10.2 |
| RI e referente (C) | RI registra la causa. Referente contribuisce per dominio, dati, sicurezza o dipendenze | LC oppure incarico pertinente |

## 06 Procedura operativa

### P03.1 — Accertare mandato, ramo e fonti

AV MUST fissare baseline, atti, risorse, vincoli e perimetro. RA MUST accertare ING-01–03 secondo applicabilità. Nel ramo preliminare IE MUST limitare lo studio alle domande e ai limiti del mandato e registrare assunzioni, esiti e possibili impatti come materiale preparatorio.

### P03.2 — Mappare contratti e decomposizione

IE MUST derivare esiti, guardie, responsabilità e dati necessari da PRD, Flow e DS applicabili. MUST distinguere domini, componenti, confini di fiducia e integrazioni e spiegare motivazione, flussi informativi, controllo ed errori. MUST formulare contratti con semantica temporale e trattamento proporzionato di ripetizione, concorrenza e recupero. [TRD](../artifacts/architecture/STANDARD-TRD.md) · [Contratti](../artifacts/architecture/CONTRATTI.md)

### P03.3 — Confrontare alternative e fattibilità

IE MUST motivare tecnologie, versioni, compatibilità, costi e rischi. Ogni decisione rilevante MUST identificare fonte, alternative, criteri, esito di giudizio, limiti e condizioni di riesame. MUST distinguere vincolo autorizzato, scelta, preferenza e ipotesi. MUST qualificare le prove e conservare incertezza o incompatibilità. [Fattibilità](../artifacts/architecture/FATTIBILITA.md)

### P03.4 — Definire dati, integrità e ciclo di vita

IE MUST fissare titolarità, provenienza, identità, attributi, cardinalità, regole, tipi, stati, persistenza e responsabilità. MUST descrivere errori, invarianti di dominio, controlli non delegati alla sola UI, atomicità, conservazione, versioni, migrazioni e recupero secondo condizioni. TRD cita e assegna l’applicazione delle invarianti governate dalla Data Architecture. [Data Architecture](../artifacts/architecture/STANDARD-DATA.md)

### P03.5 — Trattare qualità, sicurezza e dipendenze

IE MUST riferire al PRD per soglie e criteri applicabili. MUST modellare perimetro di fiducia, ruoli, segreti se presenti, minimizzazione, accesso, osservabilità e recupero proporzionati. MUST attribuire rischio, tipo di prova e stato della mitigazione. MUST presentare incompatibilità alla fonte competente con alternativa e prova necessaria. [Sicurezza](../artifacts/architecture/SICUREZZA.md)

### P03.6 — Fissare e verificare la coppia

IE MUST fissare revisioni esatte, dipendenze compatibili, evidenze, delta, trattamento di questioni aperte e profilo. RA MUST accertare ESE e le altre guardie per TE02 nel ramo ordinario. In E2 il verificatore MUST applicare G-003 a TRD/Data, distinguendo ispezione, esecuzioni effettive e piani futuri. L08 identifica la specifica versione oggetto, L27 una dipendenza documentale. [G-003](p03/G003-ARCHITECTURE-REVIEW.md)

### P03.7 — Giudicare e concludere

RV MUST giudicare indipendentemente la coppia e i suoi riscontri. AP MUST emettere un atto umano competente sul quadro pertinente. RA MUST accertare guardie, conservare cause e pendenze e registrare conclusioni. I risultati P03 sono input del futuro P04. L’operazione successiva richiede mandato proprio, distinto dal giudizio di architettura.

### P03.8 — Rivalutare cambi, impedimenti e consegne

IE e RA MUST applicare MP-07, ETS-04, QG-05 e LC-05/06 conservando ID, esiti ed effetti storici. MUST percorrere L17/L27, fissare impatti prima del riuso e documentare chi può decidere rispetto alla fonte di autorità. Il ricevente MUST risolvere risultati, limiti, restrizioni e propria assegnazione prima di agire.

**Sequenza.** P03.1 → .2 → .3 → .4 → .5 → .6 → .7. P03.8 governa delta, ripresa e continuità. Lo studio preliminare si ferma nel perimetro esplicito, con registrazione dei fatti e condizioni residue. [Matrice](p03/INTEGRAZIONE.md)

## 07 Output e artefatti

| ID | Classe | Produttore | Contenuto | Identità e custodia |
| --- | --- | --- | --- | --- |
| OUT-01 TRD | O · consegna ordinaria | IE | Architettura, contratti, decisioni e verifiche previste | ART@rev, repository prodotto |
| OUT-02 Data Architecture | O · consegna ordinaria | IE | Significato, modello, integrità, fonti, persistenza e recupero | ART@rev, repository prodotto |
| OUT-03 GR e quadro | O · verifica esercitata o passaggio positivo | Verificatore e RA | Condizioni, evidenze, esiti e Snapshot | GR e SNAP, ETS/QG |
| OUT-04 Cambio, fermo o handoff | C · fatto attivo | IE, RI, RA | Delta, perimetro, concessioni di autorità, pendenze, cause o ricevente | ETS/LC |
| OUT-05 Chiusura | O · a conclusione ordinaria | RA | Esito, coppia, atti, limiti e condizioni | Registro LC |
| OUT-06 Studio preliminare | C · studio esplicitamente autorizzato | IE | Ipotesi, alternative, scopo, limiti e riuso da valutare | Registro versionato, distinguibile dalla coppia ordinaria |

## 08 Uscita e accettazione

| Conclusione | Condizioni e output | Giudizi e registrazione |
| --- | --- | --- |
| Positiva | OUT-01–03/05, CA-01–05, CA-06 se attivo, TE12 accertata | RV e AP pertinenti. RA registra |
| Rifiutata o annullata | OUT-05 e CA-07, altri output secondo attività effettiva | Rifiuto AP o annullamento PO, poi TE13 con NEG, RA |
| Limite preliminare | OUT-06, domanda, evidenze o ipotesi e condizioni registrate secondo CA-08 | Autorità dello studio risolve il proprio titolo. Nessuna conclusione positiva P03 ordinaria |

| ID | Applicabilità e oggetto | Metodo e atteso | Ruolo | Prova |
| --- | --- | --- | --- | --- |
| CA-01 | O, quadro corrente | Risolvere mandato, versioni, vincoli e autorità applicabili | AV, RA | EV-01 |
| CA-02 | O, OUT-01@rev | Controllare copertura, contratti, componenti, decisioni, qualità, rischi e fattibilità | Verificatore | EV-02 |
| CA-03 | O, OUT-02@rev | Controllare modello, significati, invarianti, persistenza, migrazioni e sicurezza | Verificatore | EV-02 |
| CA-04 | O, coppia@rev | Verificare compatibilità, tracciabilità e GR utilizzabile per il passaggio | Verificatore, RA | EV-02/03 |
| CA-05 | O per uscita positiva, coppia e quadro | Accertare attualità, autorevolezza e indipendenza, chiudere via TE12 | RV, AP, RA | EV-04 |
| CA-06 | C · cambio, ripresa o handoff, quadro corrente | Individuare impatti, nuovi riscontri, autorità e riuso ammesso | IE, RA | EV-05 |
| CA-07 | C · chiusura negativa | Rifiuto o annullamento, pendenze e prove, TE13 | AP o PO e RA | EV-04/05 |
| CA-08 | C · studio preliminare | Ispezionare scope, atti, condizioni e natura preparatoria delle risultanze | IE, RA | EV-06 |

Percorso positivo TE00–TE01–TE02–TE03–TE07–TE09–TE12. TE06 applica CHANGES REQUESTED quando autorità e impatti sono accertati. TE15 governa delta o non conformità trattabili. TE10 conserva il rinvio, TE11 prepara il rifiuto, TE14 prepara l’annullamento. Un FAIL G-003 attesta un difetto del passaggio.

## 09 Evidenze e tracciabilità

| ID e tipo MP-06.1 | Classe | Criteri | Contenuto | Produttore e custodia |
| --- | --- | --- | --- | --- |
| EV-01 Atti e documenti | O | CA-01 | Mandato, ruoli, adozioni, baseline e riscontri d’ingresso | AV, RA, registri ETS e di prodotto |
| EV-02 Artefatto e ispezione | O | CA-02–04 | Versioni, cataloghi, contratti, decisioni, fonti e limiti | IE, repository prodotto/ETS |
| EV-03 Verifiche e risultati | O per passaggio positivo | CA-04 | Riscontri effettivi per la coppia e GR corrente | Verificatore, registri ETS/QG |
| EV-04 Giudizi e conclusione | O a chiusura | CA-05/07 | Verbali, atti, Snapshot, conclusione e condizioni | RV, AP, PO, RA per competenza, ETS/LC |
| EV-05 Riscontri e impatti | C · cambio, fermo, ripresa o handoff | CA-06/07 | Delta, cause, diritti, versioni e pendenze | IE, RI, RA, ETS/LC |
| EV-06 Riscontro dello studio | C · ramo preliminare | CA-08 | Fonti, metodo, ipotesi, stato probatorio e limiti | IE e RA, registro dello studio |

Metodo, oggetto effettivo, contesto, autore, ordine, limiti e custodia accompagnano i risultati. Un piano senza esecuzione resta privo di prove e risultati di esecuzione. [Tracciabilità](p03/INTEGRAZIONE.md)

## 10 Impedimenti ed eccezioni

RI registra TI01 e segnala al RA. Cause tipiche sono baseline o titolo non risolti, contratto incompatibile, invarianti prive di applicazione, rischio determinante non risolto o autorità in conflitto. RA limita il fermo alle operazioni esposte, aggiorna via TI04 e usa TI02 con nuovi riscontri. TE17 accerta ripresa nella fase e nel perimetro autorizzato. I criteri locali per i passaggi P03 sono inderogabili. TI03 resta nel catalogo LC, senza potere di copertura su tali criteri. [Guida](p03/GUIDA.md)

## 11 Revisione e approvazione

Per il ramo ordinario, REV e APR sono richieste. RV indipendente e AP umano competente e indipendente applicano MP-02.2 e MP-10.2 per le versioni e attività esaminate. La dichiarazione di vincoli da parte del PO va attribuita. La partecipazione materiale a elaborazione o prove del giudizio si valuta separatamente. Provider diversi non costituiscono prova di indipendenza. RM-009-01 resta applicabile. Per il testo WP-012, il PO SDP assegna verifica PS-09, revisione e approvazione e registra manutenzione e possibile adozione nel fascicolo. [Guida e checklist](p03/GUIDA.md)

## 12 Storico delle modifiche

| Edizione, revisione e ordine | Classificazione | Clausole e responsabilità | Atti e impatti |
| --- | --- | --- | --- |
| 0.1.0 · WP-012/P03-R1 · 2026-11-30 | Prima edizione | P03.1–P03.8, IE | Mandato DEC-071, prima proposta, adozione pendente |
