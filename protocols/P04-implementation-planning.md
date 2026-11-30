# P04 — Implementation Planning

## 01 Metadati

| Campo | Valore |
| --- | --- |
| ID e titolo | P04 — Implementation Planning |
| Edizione, revisione e stato | 0.1.0 · WP-013/P04-R1 · Per revisione |
| Titolare e assegnazione | Project Owner SDP · [mandato WP-013](../work-packages/WP-013-IMPLEMENTATION-PLANNING.md#mandato-del-project-owner), DEC-076 |
| Standard applicato | [Protocol Standard](PROTOCOL-STANDARD.md) 0.1.0 WP-003-R1, PS-01–PS-09 |
| Fonti normative | Foundation 0.1.0, MP DEC-019, PS DEC-026, LC DEC-031, QG DEC-036, ETS DEC-042, P00/G-000 DEC-047. Sviluppo v0.2.0, WP-009 DEC-060, P01 DEC-066, P02 DEC-071, P03 DEC-076, standard e gate adottati. [Decisioni](../DECISIONS.md) |
| Decisione e attivazione (C) | Il candidato WP-013 attende revisione, approvazione e adozione nel perimetro pertinente |

## 02 Obiettivo e applicabilità

Tradurre una definizione di prodotto adottata e tecnicamente coerente in un piano incrementale, motivato e verificabile. L’Implementation Plan governa unità, ordine, punti di integrazione, verifiche e condizioni di arresto. Product Vision, PRD, Application Flow, Design System, TRD e Data Architecture conservano le rispettive responsabilità. P04 si applica al primo piano o alla ripianificazione autorizzata. Il giudizio può limitarsi a un perimetro coerente e autonomo. Implementazione, esecuzione di prove di prodotto, rilascio o revisione delle fonti adottate richiedono atti e perimetri distinti. [Standard](../artifacts/planning/STANDARD-PLAN.md)

## 03 Prerequisiti, dipendenze e ingresso

| Prerequisito | Fonte e disponibilità | Ramo e verificatore |
| --- | --- | --- |
| Autorità e norme | Atto efficace di pianificazione, scope, limiti, assegnazioni, versioni normative | Tutti, AV e RA |
| Premesse di prodotto | Product Vision vigente e PRD adottato, requisiti, criteri, decisioni e vincoli esatti | Tutti, AV |
| Esperienza e definizione tecnica | Flow, DS, TRD e Data Architecture applicabili, adottati, pertinenti, compatibili e accessibili. Esclusioni motivate e attribuite | Ordinario, anche parziale, AV e RA |
| Base operativa | Vincoli, questioni di fattibilità, disponibilità delle prove, rischi, custodi, stime note e limiti | AV e IE |
| Continuità | Baseline prima del delta, registri ETS/LC, custodia, assegnazione e conseguenze | Ripianificazione, ripresa o handoff, AV e RA |

| Controllo | Fatto richiesto | Ruolo |
| --- | --- | --- |
| ING-01 | Mandato o fonte amministrativa, identità, perimetro e incarico per TE00 se consentita | AV |
| ING-02 | IN-01–04 applicabili, versioni e adozioni risolte. AUT, LIB e AVV per TE01 | AV accerta AVV, RA decide |
| ING-03 | IN-05 attivo con base, delta, prove, custodia e titolo. TE17 in ripresa | AV e RA |

E0 consente repertorio, lettura autorizzata e registrazione di lacune. Un mandato esplicito di studio può consentire in E1 opzioni preliminari con Vision e PRD risolti e limiti dichiarati, anche se mancano basi successive. Lo studio produce materiale preparatorio senza consegna ordinaria TE02. Un piano parziale ordinario può accedere a G-004 solo per un perimetro esplicito autonomo, con tutte le premesse e dipendenze del proprio ambito accertate. L’esito resta limitato a tale perimetro. Documenti presenti ma in bozza, obsoleti, respinti o incompatibili non sostengono AVV. Per cambiare perimetro o operazioni accertare il titolo e l’ingresso pertinenti.

## 04 Input

| ID e nome | Classe | Provenienza | Minimo | Validità e ruolo | Ingresso |
| --- | --- | --- | --- | --- | --- |
| IN-01 Mandato | O | PO o delegato competente | Oggetto, capacità operative, scope, designazioni, ordine e limiti | AV/RA accertano efficacia | ING-01/02 |
| IN-02 Baseline di prodotto e norme | O | Custodi P00/P01 e registri | Vision, PRD, criteri, vincoli e atti, edizioni normative | AV verifica vigenza e compatibilità | ING-02 |
| IN-03 Artefatti di definizione | C · ordinario e artefatti applicabili | P02/P03 e custodi | Flow/DS/TRD/Data esatti, punti d’uso e atti | AV verifica ambito, versioni e inapplicabilità motivata | ING-02 |
| IN-04 Contesto operativo e rischi | O | Fonti di prodotto, prove e registri | Decisioni, limiti, fattibilità, risorse, fattori di rischio e questioni | AV/IE accertano provenienza e rilevanza | ING-02 |
| IN-05 Cambio o continuità | C · iterazione, ripresa, handoff | ETS/LC e custodi | Base, delta, test, cause, mandato e ricevuta di continuità se applicabili | AV/RA verificano attualità e autorità | ING-03 |
| IN-06 Supporti | F | Valutatori e fonti specialistiche | Versione, condizioni, metodo, atteso e limiti | IE accerta pertinenza | P04.2–.6 |

## 05 Ruoli e responsabilità

| Ruolo | Compito | Assegnazione |
| --- | --- | --- |
| PO o delegato competente | Mandati, limiti, nomine, cambi e atti di adozione. PO annulla ove applicabile | Baseline e atti |
| AV | Inventario, autorizzazioni e prove d’ingresso | Designazione LC |
| IE | Compone unità, dipendenze, strategie e prove future, verifica G-004 se assegnato e prepara handoff | Mandato e assegnazione di verifica |
| RA | Accerta guardie, passaggi, correzioni, cause, riprese e chiusure | Designazione LC |
| RV | Esamina indipendentemente versioni, fonti, scelte e prove | Nomina e MP-02.2 |
| AP | Approva, rinvia o rifiuta con giudizio umano competente e indipendente | Nomina, MP-02.2 e MP-10.2 |
| RI e referente (C) | RI registra la causa. Referente contribuisce per dominio, dipendenze, risorse o verifica | LC oppure incarico pertinente |

## 06 Procedura operativa

### P04.1 — Accertare mandato, perimetro e fonti

AV MUST fissare baseline, atti, limiti e risorse. RA MUST accertare ING-01–03 secondo applicabilità. IE MUST tenere uno studio preliminare nel titolo e dichiarare risultati, ipotesi e limiti come materiale preparatorio.

### P04.2 — Decomporre obiettivi e lavoro

IE MUST derivare obiettivi, esclusioni, unità e deliverable dagli artefatti esatti, assegnando responsabilità, criteri di completamento, rischi, prove e stop. MUST motivare granularità e riferire componenti, contratti, entità e invarianti. [Modello delle unità](../artifacts/planning/UNITA-DIPENDENZE.md)

### P04.3 — Governare dipendenze, risorse e incrementi

IE MUST rappresentare precedenze, prerequisiti empirici e di autorità, cicli, vincoli e integrazioni. MUST motivare strategia incrementale, parallelismo effettivamente compatibile, stime e trattamenti d’incertezza. Un prerequisito irrisolto MUST impedire l’operazione che ne dipende.

### P04.4 — Separare readiness, completamento e autorizzazione

IE MUST specificare DoR e DoD per unità. MUST separare giudicabilità del piano, prontezza documentata, condizioni future, impedimenti e titolo operativo. MUST rappresentare verifica pianificata, oggetto effettivo, evidenza, risultato e giudizio separatamente. [Readiness e Done](../artifacts/planning/READY-DONE.md)

### P04.5 — Definire verifica, integrazione e contesto

IE MUST attribuire verifiche, regressioni, soglie, condizioni e prova richiesta. MUST esplicitare confini dei cambi, strategia d’integrazione progressiva, compatibilità, verifiche prima/dopo, ripristino ove pertinente e contesto minimo esatto. MUST proporre alla fonte competente conflitti o lacune, senza cambiare arbitrariamente i presupposti. [Strategie](../artifacts/planning/VERIFICHE-INTEGRAZIONE.md) · [Dossier](../artifacts/planning/TEMPLATE-DOSSIER.md)

### P04.6 — Fissare e verificare il piano

IE MUST fissare versione, fonti, autorità e limiti del piano. RA MUST accertare ESE e le altre guardie per TE02 ordinaria. In E2 il verificatore MUST applicare G-004 al piano esatto, distinguendo prove documentali e verifiche future. L08 indica la specifica versione oggetto, L27 una dipendenza documentale. [G-004](p04/G004-IMPLEMENTATION-READINESS-REVIEW.md)

### P04.7 — Giudicare e concludere

RV MUST giudicare indipendentemente il piano e i riscontri. AP MUST emettere un atto umano competente sul quadro pertinente. RA MUST accertare guardie, conservare cause e pendenze e registrare esito e limiti. Un’approvazione del piano MUST NOT essere usata come mandato di implementazione.

### P04.8 — Rivalutare cambi, impedimenti e consegne

IE e RA MUST applicare MP-07, ETS-04, QG-05 e LC-05/06 conservando ID, esiti ed effetti storici. MUST percorrere L17/L27, fissare impatti prima del riuso e documentare fonte e autorità. Il destinatario MUST risolvere risultati, limiti e assegnazione prima di agire.

**Sequenza.** P04.1 → .2 → .3 → .4 → .5 → .6 → .7. P04.8 governa delta, ripresa e continuità. Lo studio preliminare conserva i fatti nel proprio perimetro, senza concludere positivamente il ramo ordinario. [Matrice](p04/INTEGRAZIONE.md)

## 07 Output e artefatti

| ID | Classe | Produttore | Contenuto | Identità e custodia |
| --- | --- | --- | --- | --- |
| OUT-01 Implementation Plan | O · consegna ordinaria | IE | Unit, grafo, strategie, prove future, limiti e contesto | ART@rev, repository di prodotto |
| OUT-02 GR e quadro | O · verifica esercitata o passaggio positivo | Verificatore e RA | Condizioni, evidenze, esiti, Snapshot | GR e SNAP, ETS/QG |
| OUT-03 Chiusura | O · a conclusione ordinaria | RA | Versione, portata, decisioni, cause o condizioni | LC |
| OUT-04 Cambio, fermo o handoff | C · fatto attivo | IE, RI, RA | Impatti, restrizioni, riscontri e ricevente | ETS/LC |
| OUT-05 Studio preliminare | C · studio esplicitamente autorizzato | IE | Questioni, alternative, assunzioni e limiti | Registro dello studio |
| OUT-06 Dossier per unità | C · consegna o predisposizione prevista dal mandato | IE e RA | Contesto risolvibile, condizioni, ricevuta se applicabile e luogo del futuro atto | Riferimenti ART/ETS e LC |

## 08 Uscita e accettazione

| Conclusione | Condizioni e output | Giudizi e registrazione |
| --- | --- | --- |
| Positiva | OUT-01–03, CA-01–05, CA-06 se attivo, TE12 accertata | RV e AP pertinenti. RA registra |
| Rifiutata o annullata | OUT-03 e CA-07, altri output secondo attività effettiva | Rifiuto AP o annullamento PO, poi TE13 con NEG, RA |
| Limite preliminare | OUT-05 e CA-08, fatti, limiti e condizioni | Il titolo dello studio governa attività e registrazione |

| ID | Applicabilità e oggetto | Metodo e atteso | Ruolo | Prova |
| --- | --- | --- | --- | --- |
| CA-01 | O, quadro corrente | Risolvere titolo, adozioni, scope e compatibilità | AV, RA | EV-01 |
| CA-02 | O, OUT-01@rev | Controllare copertura, unità, dipendenze, integrazione e stop | Verificatore | EV-02 |
| CA-03 | O, OUT-01@rev | Accertare DoR/DoD, prove, fattibilità, rischi, risorse e contesto | Verificatore | EV-02 |
| CA-04 | O, piano esatto | Verificare tracciabilità e GR utilizzabile per il passaggio | Verificatore, RA | EV-02/03 |
| CA-05 | O per uscita positiva | Accertare validità, indipendenza, chiusura e limiti | RV, AP, RA | EV-04 |
| CA-06 | C · cambio, ripresa o handoff | Individuare impatti, riscontri, autorità e riuso | IE, RA | EV-05 |
| CA-07 | C · chiusura negativa | Rifiuto o annullamento, pendenze e prove, TE13 | AP o PO e RA | EV-04/05 |
| CA-08 | C · studio preliminare | Scope e natura preparatoria delle risultanze | IE, RA | EV-06 |

Percorso positivo TE00–TE01–TE02–TE03–TE07–TE09–TE12. TE06 applica CHANGES REQUESTED quando autorità e impatti sono accertati. TE15 governa nuovi delta o non conformità trattabili. TE10 conserva il rinvio, TE11 prepara il rifiuto, TE14 prepara l’annullamento. Un FAIL del gate attesta una carenza del passaggio, conservata nel quadro.

## 09 Evidenze e tracciabilità

| ID e tipo MP-06.1 | Classe | Criteri | Contenuto | Produttore e custodia |
| --- | --- | --- | --- | --- |
| EV-01 Atti e documenti | O | CA-01 | Mandato, ruoli, adozioni e baseline | AV, RA, registri |
| EV-02 Artefatto e ispezione | O | CA-02–04 | Versioni, cataloghi, unità, grafo, fonti e limiti | IE, repository/ETS |
| EV-03 Verifiche e risultati | O per passaggio positivo | CA-04 | Riscontri effettivi per il piano e GR corrente | Verificatore, ETS/QG |
| EV-04 Giudizi e conclusione | O a chiusura | CA-05/07 | Verbali, atti, Snapshot, conclusione e condizioni | RV, AP, PO, RA, ETS/LC |
| EV-05 Riscontri e impatti | C · cambio, fermo, ripresa o handoff | CA-06/07 | Delta, cause, diritti, versioni e pendenze | IE, RI, RA, ETS/LC |
| EV-06 Riscontro dello studio | C · preliminare | CA-08 | Fonti, metodo, ipotesi, stato probatorio e limiti | IE e RA, registro |

Metodo, oggetto effettivo, contesto, autore, ordine, limiti e custodia accompagnano risultati ed esiti. Un piano senza esecuzione non espone prove o risultati di esecuzione. [Tracciabilità](p04/INTEGRAZIONE.md)

## 10 Impedimenti ed eccezioni

RI registra TI01 e segnala al RA. Cause tipiche sono titolo o baseline inefficace, dipendenze cicliche, prerequisito empirico privo di stop, dato indispensabile ignoto o idoneità in conflitto. RA limita il fermo alle operazioni esposte, aggiorna via TI04 e usa TI02 con nuovi riscontri. TE17 accerta ripresa nella fase e nel perimetro autorizzato. I criteri locali per i passaggi P04 sono inderogabili. TI03 resta nel catalogo LC, senza potere di copertura su tali criteri.

## 11 Revisione e approvazione

REV e APR sono richieste nel ramo ordinario. RV indipendente e AP umano competente e indipendente applicano MP-02.2 e MP-10.2 per le versioni e le attività esaminate. Il PO può formulare vincoli. Contributi materiali alla definizione o alle prove richiedono valutazione di idoneità. RM-009-01 resta applicabile. Per il testo WP-013, il PO SDP assegna verifica PS-09, revisione e approvazione e registra manutenzione ed eventuale adozione. [Checklist](p04/GUIDA.md)

## 12 Storico delle modifiche

| Edizione, revisione e ordine | Classificazione | Clausole e responsabilità | Atti e impatti |
| --- | --- | --- | --- |
| 0.1.0 · WP-013/P04-R1 · 2026-11-30 | Prima edizione | P04.1–P04.8, IE | Mandato DEC-076, prima proposta, adozione pendente |
