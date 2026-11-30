# Integrazione Lifecycle, QG ed ETS di P03

## Matrice Lifecycle

Stati e guardie proiettati dal [catalogo adottato](../../lifecycle/TRANSIZIONI.md). G-003 sostiene PRO nella base ordinaria di TE03, TE07, TE09 e TE12. Può contribuire a RIP su retest pertinente. AUT, LIB, RIV, FAV e APP richiedono fatti propri.

| Transizione | Da | A | Guardie | Ruolo | Applicazione P03 |
| --- | --- | --- | --- | --- | --- |
| TE00 | NEW | E0 | REG | AV | Preparazione amministrativa circoscritta. |
| TE01 | E0 | E1 | AUT,LIB,AVV | RA | AVV sulla baseline nel ramo ordinario, oppure studio preliminare con titolo e limiti espliciti. |
| TE02 | E1 | E2 | AUT,LIB,ESE | RA | Consegna della coppia TRD/Data fissata. Il ramo preliminare è fuori perimetro. |
| TE03 | E2 | E3 | AUT,LIB,PRO,REV | RA | GR ordinario corrente e REV richiesta. |
| TE04 | E2 | E4 | AUT,LIB,PRO,NREV,APR | RA | Esclusa perché REV è richiesta. |
| TE05 | E2 | E5 | AUT,LIB,PRO,NREV,NAPR | RA | Esclusa perché REV e APR sono richieste. |
| TE06 | E3 | E1 | AUT,COR,RICH,CAM | RA | Giudizio CHANGES REQUESTED, impatto e correzione autorizzata. |
| TE07 | E3 | E4 | AUT,LIB,PRO,REV,RIV,APR | RA | Gate attuale e revisione indipendente. |
| TE08 | E3 | E5 | AUT,LIB,PRO,REV,RIV,NAPR | RA | Esclusa perché APR è richiesta. |
| TE09 | E4 | E5 | AUT,LIB,PRO,RIV,APR,FAV | AP | Atto umano indipendente sul quadro della stessa coppia e perimetro. |
| TE10 | E4 | E4 | RIN | AP | Rinvio motivato in E4. |
| TE11 | E4 | E5 | RIF | AP | Rifiuto AP umano idoneo in E4. |
| TE12 | E5 | E6 | AUT,LIB,PRO,RIV,APP,POS | RA | Registra POSITIVO, versioni, limiti e prove pertinenti. |
| TE13 | E5 | E6 | NEG | RA | Registra RIFIUTATO o ANNULLATO con atto e pendenze. |
| TE14 | E0,E1,E2,E3,E4,E5 | E5 | ANN,APER | PO | Atto di annullamento PO nel perimetro. |
| TE15 | E1,E2,E3,E4,E5 | E1 | AUT,COR,CAM,APER | RA | Delta o non conformità con analisi e correzione autorizzata. |
| TE16 | E0,E1,E2,E3,E4,E5 | = | COL,APER | RA | Collegamento atto efficace sul medesimo perimetro. |
| TE17 | E0,E1,E2,E3,E4,E5 | = | AUT,RIP,APER | RA | Ripresa nella fase con cause risolte, nuovo riscontro e autorità. |
| TI01 | NEW | I0 | REG,IMP | RI | RI registra causa, riscontro e limiti. |
| TI02 | I0 | I1 | ORD | RA | Rimedio ordinario, nuovo riscontro e chiusura della causa. |
| TI03 | I0 | I1 | ECC | RA | Indisponibile per carenze dei criteri locali inderogabili. |
| TI04 | I0 | I0 | AGG | RA | Nuovo dato, riesame del perimetro e storia della causa. |

## Matrice normativa

| Clausola P03 | Fonte adottata o baseline | Criteri e prove |
| --- | --- | --- |
| P03.1 | MP-01.2/04/10, PS-04/05, LC-01–04, ETS-05, P01 DEC-066, P02 DEC-071 | CA-01/08, CHK-01, EV-01/06 |
| P03.2 | MP-03/05, PS-05–07, ETS-01–03, WP-009 fonti e responsabilità | CA-02, CHK-02–08, EV-02 |
| P03.3 | MP-03/05/06, PS-05–07, QG-02/06, ETS-02–05 | CA-02, CHK-09–11, EV-02 |
| P03.4 | MP-05/07/09, PS-05–08, ETS-03, WP-009 interfacce | CA-03, CHK-12–15, EV-02 |
| P03.5 | MP-05/06/09, QG-02/06, ETS-02/05, PRD adottato | CA-02/03, CHK-10/16/17, EV-02 |
| P03.6 | MP-04–06, LC-02/03, QG-01–04, ETS-02–05 | CA-04, CHK-18–21, EV-02/03 |
| P03.7 | MP-02.2/04/10.2, PS-06/09, LC-03/07, ETS-05 | CA-05/07, GR, RV, AP, EV-04 |
| P03.8 | MP-07/09, PS-03/07–09, LC-05/06, QG-05, ETS-04/07, WP-009 impatto | CA-06, CHK-22, EV-05 |

## Matrice ETS

| Passo | Legame e regola | Controllo |
| --- | --- | --- |
| Vision → PRD → requisiti → Experience | L27 fra versioni, L01/L02 già governati nel PRD | Risolvere versioni e atti di scope pertinenti, percorrendo i punti d’uso |
| Requisiti e contratti osservabili → componenti → decisioni → dati → invarianti | Riferimenti a identità di contenuto nelle versioni ART. TRD assegna applicatori di INV della Data Architecture | Controllare responsabilità, copertura, dati richiesti e versioni. Il riferimento locale non istituisce un nuovo tipo ETS |
| Premesse, prove e decisione | L14/L15, L12 quando fondamento diretto, L21/L22 per atti e versioni | Snapshot anteriore e atto competente. ADR e registro puntano alla stessa DECISION |
| Criterio e versione → verifica | L07 per il criterio. L08 dalla specifica versione oggetto della verifica | Ispezionare le versioni TRD/Data. Per PoC o benchmark identificare il relativo oggetto effettivo |
| Baseline → piano futuro | L27 da fonte documentale, L07 per criterio. L08 quando l’oggetto specifico esiste ed è identificato come oggetto | Un piano senza esecuzione non espone prove o risultati di esecuzione |
| Verifica → evidenza → esito, GR | L09–L11 e L13 per acquisizione, esecuzione, risultati e pretesa | Provare sufficienza, versione, natura, limiti e ordine |
| Cambio → elementi e versioni dipendenti | L17 e L27, L18 per rettifica o sostituzione pertinente | Conservare storia, impatti certi o incerti e fonti di eventuale riuso |

[Relazioni ETS adottate](../../evidence/RELATIONS.md) · [OBS-020 e OBS-021](../../reports/evidence/WP-012-OSSERVAZIONI.md)

## Portata delle verifiche

| Tipo | Oggetto e riscontro | Pretesa coperta |
| --- | --- | --- |
| Ispezione documentale | Revisione, metodo, condizioni, confronto e traccia | Adeguatezza osservabile della specifica |
| PoC realmente eseguita | Oggetto, revisione, ambiente, operazioni, osservazioni e reversibilità | Capacità e limiti dimostrati nel profilo provato |
| Benchmark realmente eseguito | Oggetto, ambiente, campione, metrica, fonte, distribuzione o condizioni e risultati | Misure pertinenti alla configurazione effettiva |
| Verifica pianificata | Criterio, metodo, prerequisiti, condizioni, prova prevista e baseline L27 | Intenzione verificabile e limiti, senza esito di esecuzione |
| Collaudo del futuro software | Versione, condizioni, dati, esecutore, metodo e riscontri effettivi | Criteri del software effettivamente esercitati |

## Interfaccia P04

P04 riceve coppia adottata, componenti, contratti, dipendenze, tecnologie, vincoli e autorità, dati, invarianti, persistenza, rischi, migrazioni previste e limiti, prove pianificate, prerequisiti empirici e decisioni aperte. Usare [Context Loading](../../artifacts/CONTEXT-LOADING.md) per fissare chiavi e condizioni. Un limite emerso torna alla fonte competente. Il futuro Implementation Plan è responsabile di priorità operative, unità e sequenza, riferendo le fonti adottate secondo [WP-009](../../artifacts/INTERFACCE-P01-P04.md).
