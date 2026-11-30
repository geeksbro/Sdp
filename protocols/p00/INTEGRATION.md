# Matrici di integrazione P00

La [baseline adottata](../../PROJECT-STATUS.md) identifica le edizioni applicabili. Questa proiezione associa P00 ai [passaggi LC](../../lifecycle/TRANSIZIONI.md), alle [guardie QG](../../quality/LIFECYCLE-INTEGRATION.md) e alle [registrazioni ETS](../../evidence/INTEGRATION.md). `=` conserva la fase d’origine. Per P00 REV e APR si applicano al giudizio sulla Product Vision. Le righe TM e TI valgono quando i relativi eventi e atti intervengono. La forma canonica di ogni regola rimane nella sua fonte.

## Lifecycle

| Passaggio | Stati | Guardie adottate | Autorità | Registrazione o condizione P00 |
| --- | --- | --- | --- | --- |
| TM00 | NEW → M0 | REG | PO | Registrare proposta di mandato P00, identità e perimetro distinti dall’idea. |
| TM01 | M0 → M1 | CON | PO | Collegare atto umano efficace, vincoli e designazioni a IN-02. |
| TM02 | M1 → M2 | SOSP | PO | Registrare sospensione e blocco per ambito, aggiornare OUT-06. |
| TM03 | M2 → M1 | RIA | PO | Riattivazione umana del medesimo mandato. Conservare il fermo fino alla ripresa. |
| TM04 | M1,M2 → M3 | CES | PO | Registrare cessazione e limiti residui nel quadro. |
| TM05 | M0 → M3 | RIT | PO | Conservare il ritiro della proposta senza attribuire mandato. |
| TM06 | M1,M2 → M3 | SCAD | RA | Documentare termine verificato e conseguenze sul perimetro. |
| TE00 | NEW → E0 | REG | AV | Registrazione amministrativa P00.1 se consentita, senza effetto operativo. |
| TE01 | E0 → E1 | AUT,LIB,AVV | RA | CA-13, ING-01–04 e quadro IN-02. Nessun GR G0 anticipato. |
| TE02 | E1 → E2 | AUT,LIB,ESE | RA | CA-13, versione OUT-01, fatto prodotta, prove consegnate. G0 dopo E2. |
| TE03 | E2 → E3 | AUT,LIB,PRO,REV | RA | G0 per PRO sulla stessa versione, REV da P00 §11, snapshot e OUT-02. |
| TE04 | E2 → E4 | AUT,LIB,PRO,NREV,APR | RA | Esclusa da REV obbligatoria. Nessun percorso di inoltro privo di revisione. |
| TE05 | E2 → E5 | AUT,LIB,PRO,NREV,NAPR | RA | Esclusa da REV e APR obbligatorie. Nessun percorso diretto alla chiusura. |
| TE06 | E3 → E1 | AUT,COR,RICH,CAM | RA | CA-14/15, verbale CHANGES REQUESTED, correzione autorizzata e mappa impatti. |
| TE07 | E3 → E4 | AUT,LIB,PRO,REV,RIV,APR | RA | G0 per PRO, verbale RV corrente per RIV e APR da P00 §11. |
| TE08 | E3 → E5 | AUT,LIB,PRO,REV,RIV,NAPR | RA | Esclusa da APR obbligatoria. Nessuna chiusura positiva senza atto umano. |
| TE09 | E4 → E5 | AUT,LIB,PRO,RIV,APR,FAV | AP | G0 per PRO, verbale RIV e atto AP favorevole per FAV, stessa versione e quadro. |
| TE10 | E4 → E4 | RIN | AP | Rinvio motivato AP in E4, OUT-03/06, stato conservato. |
| TE11 | E4 → E5 | RIF | AP | Atto motivato AP di rifiuto in E4, versione e ambito, OUT-03. |
| TE12 | E5 → E6 | AUT,LIB,PRO,RIV,APP,POS | RA | G0 per PRO, verbale RIV, atto APP e consuntivo per POS, tutti correnti. |
| TE13 | E5 → E6 | NEG | RA | Consuntivo di rifiuto o annullamento, atto, stato e pendenze, CA-15. |
| TE14 | E0,E1,E2,E3,E4,E5 → E5 | ANN,APER | PO | Atto PO di annullamento con ragioni e fermo, OUT-03. |
| TE15 | E1,E2,E3,E4,E5 → E1 | AUT,COR,CAM,APER | RA | CA-15, nuovo lavoro autorizzato e mappa degli esiti rivalutati. Nessuna sovrascrittura. |
| TE16 | E0,E1,E2,E3,E4,E5 → = | COL,APER | RA | Nuovo mandato sullo stesso perimetro, effetti e prospetto impatti. Fase conservata. |
| TE17 | E0,E1,E2,E3,E4,E5 → = | AUT,RIP,APER | RA | CA-15/16, tutti i riscontri di risoluzione, autorizzazione e ripresa nella fase. Se la specifica attività richiede G0 corrente, applicare anche tale verifica. |
| TI01 | NEW → I0 | REG,IMP | RI | Identificare causa, riscontro, ambito e incertezze, OUT-04. |
| TI02 | I0 → I1 | ORD | RA | Nuovo esito pertinente e causa rimossa, conservare il negativo originario. |
| TI03 | I0 → I1 | ECC | RA | Esclusa per cause fondate su prescrizioni o controlli locali P00 non derogabili. Ogni altra causa segue l’ammissibilità della propria fonte. |
| TI04 | I0 → I0 | AGG | RA | Collegare nuovo dato alla causa e ridefinire perimetro senza riaprire il passaggio. |

## Composizione dei controlli

| Guardia | Insieme P00 e prova di completezza |
| --- | --- |
| AVV | Controlli diretti IN/ING, verifica O e C attivi, baseline e deleghe. AV elenca condizioni, prove e rami inattivi motivati, RA accerta |
| ESE | Controllo diretto su OUT-01 identificato e prova di consegna. RA confronta versione e inventario dei riscontri disponibili |
| PRO | G-000 e tutti i dodici CHK. Il verificatore dichiara il set richiesto alla versione e confronta l’inventario con CA-01–12. RA o AP confronta inoltre mandato e baseline per requisiti ulteriori e include gate o controlli imposti da quelle fonti. Incertezza sull’insieme e difetti accertati seguono QG-03 |
| RIV | Controlli diretti su applicabilità, verbale, esito, versione, provenienza e indipendenza. RA o AP accerta sulla fonte corrente |
| APP | Controlli diretti su applicabilità, competenza, atto favorevole, versione, limiti e rischio residuo. RA verifica deleghe e attualità |
| RIP | Set derivato da ogni causa e dall’operazione specifica. RA elenca tutti gli impedimenti pertinenti, risoluzioni, prove correnti, atti e controlli richiesti. Se il lavoro ripreso richiede G0, G-000 è incluso per il relativo perimetro e la relazione è registrata |
| POS | Controlli diretti su intento, perimetro, esiti, decisioni e pendenze. RA verifica OUT-06 sul quadro della chiusura |

Per AVV, ESE, RIV, APP, RIP e POS P00 non aggiunge un gate generalizzato. La fonte del requisito aggiuntivo, il registro per ciascun esito e l’effetto sul passaggio devono essere identificabili. Per il caso di un singolo GR riusato su più passaggi l’insieme, la versione, l’attualità e la pertinenza sono ricontrollati per ciascuno. Conservare il riferimento alla vista specifica del GR e ai dati correnti. AUT e LIB conservano accertamenti propri.

## Tracciabilità normativa

| Fonte adottata | Applicazione verificabile |
| --- | --- |
| MP-01/02/03, PS-01/02/03/05 | Titolare, baseline, prescrizioni e attori di P00 §01–06. Designazioni e controllo d’indipendenza |
| MP-04/05, PS-04/06, LC-02–04 | ING ed ESE, esiti, controllo dell’autorità e passaggi della tabella, con REV e APR obbligatorie |
| MP-06, PS-07, ETS-01–04 | Evidenze, provenienza, legami tipizzati, segnaposto di raccolta distinti da riscontri acquisiti |
| MP-07/11, PS-09, LC-05/07, QG-05, ETS-05 | Versioni, rivalutazione, riuso e confronto del quadro prima dell’effetto |
| MP-08/09, PS-08, LC-06, QG-04, ETS-05/06 | Nessuna deroga locale, cause, correzione, risoluzione, ripresa separata e decisioni attuali |
| MP-10/12, QG-01–03/06/07, ETS-06–08 | Indipendenza, atti umani, G0 tracciabile, rischio, accesso alle prove, handoff e portabilità |

## Matrice delle evidenze

| Origine o attività | Record ETS concreti | Relazioni da percorrere |
| --- | --- | --- |
| Idea e mandato | SOURCE per origine identificabile, EVIDENCE di tipo dichiarazione per il testo attribuito, CLAIM per la pretesa o l’ipotesi, MANDATE per titolo operativo | L01 verso REQUIREMENT quando la fonte identifica un requisito o obiettivo adottato. L16 da evidenza a pretesa solo per quanto sostiene, ad esempio l’avvenuta espressione del desiderio. Il legame informativo con le ipotesi e le alternative usa riferimenti ai record nei rispettivi contenuti |
| Redazione e versioni | REQUIREMENT per obiettivi adottati e prescrizioni applicabili, IMPLEMENTATION per il lavoro documentale, ARTIFACT e ARTIFACT_VERSION per la visione e i suoi input documentali | L03–L06, L27 da versione della fonte documentale alla versione dipendente. L04 è il riferimento al mandato di Product Initiation |
| Verifica e riscontri | CRITERION, VERIFICATION, EVIDENCE, RESULT, GATE_RESULT | L02, L07–L11 e L13. Ogni prova riguarda il controllo e la versione. EV-01–07 sono specifiche locali |
| Revisione, approvazione e chiusura | REVIEW, APPROVAL se favorevole, SNAPSHOT, DECISION e relativi riferimenti | L21/22 alla versione. L14 per fonti, mandato, artefatto, risultati, GR, atti preesistenti, rischi e impedimenti pertinenti. L15 al nuovo atto, L12 se l’esito è fondamento diretto. I giudizi successivi usano un nuovo quadro |
| Impedimenti, impatti e storia | IMPEDIMENT, CHANGE, nuovi result o evidenze, NONCONFORMITY se accertata | L17 per elementi da rivalutare, L18 per legami storici dello stesso tipo, L24 per cause e L26 per rilievi |
| Continuità | OUT-05 con riferimenti correnti, registro della ricezione, EV-07, assegnazione | Percorrere le relazioni già registrate nei due versi. Riutilizzare il [template ETS](../../evidence/TEMPLATES.md#handoff-tra-agenti) e verificare versione, mandato e ordine |

Una scelta di indirizzo del PO è un atto di prodotto registrabile con le proprie premesse senza effetti di approvazione lifecycle. Un’ipotesi conserva stato, fonte, prova di confutazione se presente e obiettivo interessato. Il quadro di decisione congela riferimenti prima dell’effetto e si confronta con lo stato corrente. Le [esecuzioni fittizie](INDEX.md#esempi) mostrano i record separati e le connessioni.
