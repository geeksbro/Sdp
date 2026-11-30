# Integrazione Lifecycle, QG ed ETS di P02

## Matrice Lifecycle

La tabella proietta gli ID, le guardie e le autorità dal [catalogo adottato](../../lifecycle/TRANSIZIONI.md). Un GR ordinario può sostenere PRO, mentre altre guardie richiedono fatti propri. RIV, FAV e APP richiedono giudizi competenti e pertinenti. G-002 può fornire prova specifica per RIP in TE17 se risolve la causa che ostruiva l’operazione.

| Transizione | Da | A | Guardie | Ruolo | Applicazione P02 |
| --- | --- | --- | --- | --- | --- |
| TE00 | NEW | E0 | REG | AV | Preparazione amministrativa circoscritta. |
| TE01 | E0 | E1 | AUT,LIB,AVV | RA | AVV richiede PRD adottato e vigente. AUT vale per il mandato P02. |
| TE02 | E1 | E2 | AUT,LIB,ESE | RA | Consegna della coppia Flow/DS fissata. |
| TE03 | E2 | E3 | AUT,LIB,PRO,REV | RA | GR corrente, revisione richiesta. |
| TE04 | E2 | E4 | AUT,LIB,PRO,NREV,APR | RA | Esclusa perché REV è richiesta. |
| TE05 | E2 | E5 | AUT,LIB,PRO,NREV,NAPR | RA | Esclusa perché REV e APR sono richieste. |
| TE06 | E3 | E1 | AUT,COR,RICH,CAM | RA | Riscontro CHANGES REQUESTED, impatto e correzione autorizzata. |
| TE07 | E3 | E4 | AUT,LIB,PRO,REV,RIV,APR | RA | Gate corrente e revisione indipendente. |
| TE08 | E3 | E5 | AUT,LIB,PRO,REV,RIV,NAPR | RA | Esclusa perché APR è richiesta. |
| TE09 | E4 | E5 | AUT,LIB,PRO,RIV,APR,FAV | AP | Atto umano indipendente sul quadro della stessa coppia e perimetro. |
| TE10 | E4 | E4 | RIN | AP | Rinvio motivato in E4. |
| TE11 | E4 | E5 | RIF | AP | Rifiuto AP umano idoneo in E4. |
| TE12 | E5 | E6 | AUT,LIB,PRO,RIV,APP,POS | RA | Registra POSITIVO, versioni, limiti e prove pertinenti. |
| TE13 | E5 | E6 | NEG | RA | Registra RIFIUTATO o ANNULLATO con atto e pendenze. |
| TE14 | E0,E1,E2,E3,E4,E5 | E5 | ANN,APER | PO | Atto di annullamento PO nel perimetro. |
| TE15 | E1,E2,E3,E4,E5 | E1 | AUT,COR,CAM,APER | RA | Delta o non conformità con analisi e correzione autorizzata. |
| TE16 | E0,E1,E2,E3,E4,E5 | = | COL,APER | RA | Collegamento atto efficace sul medesimo perimetro. |
| TE17 | E0,E1,E2,E3,E4,E5 | = | AUT,RIP,APER | RA | Ripresa nella fase con cause risolte, autorizzazione e prove correnti. |
| TI01 | NEW | I0 | REG,IMP | RI | RI registra causa, riscontro e limiti. |
| TI02 | I0 | I1 | ORD | RA | Rimedio ordinario, nuovo riscontro e chiusura della causa. |
| TI03 | I0 | I1 | ECC | RA | Indisponibile per carenze dei criteri locali inderogabili. |
| TI04 | I0 | I0 | AGG | RA | Nuovo dato, riesame del perimetro e storia della causa. |

## Matrice delle fonti normative

| Clausola P02 | Fonte adottata o baseline | Criteri e prove |
| --- | --- | --- |
| P02.1 | MP-01.2/04/10, PS-04/05, LC-01–04, ETS-05, P01 DEC-066 | CA-01, CHK-01, EV-01 |
| P02.2 | MP-01.3/03/05, PS-05–07, ETS-01–03, WP-009 titolarità | CA-02, CHK-02–04/08, EV-02 |
| P02.3 | MP-05/07/09, PS-05–08, ETS-03, WP-009 interfacce | CA-02, CHK-03–07/18, EV-02 |
| P02.4 | MP-03/05, PS-05–07, QG-06, WP-009 profilo comune | CA-03, CHK-09/10, EV-02 |
| P02.5 | MP-05/06, PS-06/07, QG-02/06, P01 e PRD | CA-04, CHK-11/12, EV-02 |
| P02.6 | MP-04–06, LC-02/03, QG-01–04, ETS-02–05 | CA-04, CHK-13–16, EV-02/03 |
| P02.7 | MP-02.2/04/10.2, PS-06/09, LC-03/07, ETS-05 | CA-05/07, GR, RV, AP, EV-04 |
| P02.8 | MP-07/09, PS-03/07–09, LC-05/06, QG-05, ETS-04/07, WP-009 impatto | CA-06, CHK-17, EV-05 |

## Matrice ETS

| Passo | Legame e fonte | Controllo |
| --- | --- | --- |
| Vision → PRD → requisiti → criteri | Versioni L27 e L01/L02 già nella fonte di prodotto | Verificare chiavi, direzioni e titolarità secondo P01, senza ricopiare gli obblighi |
| REQ/CA → compito → flusso → superficie → interazione | ID di contenuto nelle versioni ART del Flow, con riferimenti esatti all’autorità PRD | Percorrere mappe in entrambe le direzioni. I riferimenti di contenuto non istituiscono nuovi tipi ETS |
| Interazione → componente → variante, token e regola DS | Riferimenti di contenuto con punto d’uso. L27 per versioni secondo dipendenza | Levare ambiguità fra effetto e resa. Un gruppo coordinato dichiara portata, compatibilità, e prove comuni e viene giudicato come coppia |
| Criterio e versione → verifica | L07 per criterio. L08 solo dalla specifica versione oggetto della VFY | Un’ispezione documentale indica Flow e DS applicabili. Un prototipo identifica la specifica revisione del prototipo come oggetto del suo controllo |
| Baseline → piano futuro | L27 da fonte documentale pertinente al piano VFY. L07 per il criterio futuro. L08 quando è identificabile lo specifico oggetto | Uno stesso piano può dipendere da più versioni. Un artefatto che serve di riferimento al piano non diventa l’oggetto del futuro test |
| Verifica → evidenza → esito, GR | L09–L11 e L13. L12 per il fondamento diretto dichiarato | Documentare acquisizione, esecuzione, certezza, sufficienza, versione, natura e limite. Un piano privo di esecuzione non espone prove o esiti di test |
| Riscontri → Snapshot → decisione | L14–L15, L21/L22 per atti e versioni valutate | Premesse anteriori e distinte. Documentare autorità, portata e uso dei giudizi |
| Cambio → elementi e versioni dipendenti | L17, conservazione ETS-04. L27 per effetto trasversale. L18 se rettifica o sostituzione pertinente | Registrare impatti certi o incerti, atti, ripetizioni e fondamento di eventuale riuso |

Le distinzioni di OBS-020 e l’eventuale richiesta su P01 sono riportate nel [riscontro dedicato](../../reports/evidence/WP-011-OBS-020.md). [Relazioni adottate](../../evidence/RELATIONS.md)

## Portata delle verifiche

| Tipo di verifica | Oggetto e riscontro | Pretesa coperta |
| --- | --- | --- |
| Ispezione documentale | Revisione del Flow o DS, fonte, traversamento, caso limite e osservazione tracciata | Completezza e coerenza della specifica rispetto a condizioni dichiarate |
| Verifica di un prototipo | Prototipo esistente e revisione esatta, ambiente, operazioni realmente esercitate, comportamento ancora simulato e limiti | Ciò che il prototipo consente di osservare. Gli effetti del prodotto restano da accertare |
| Test con utenti | Attività autorizzata effettivamente svolta, partecipanti descritti nei limiti consentiti, metodo, condizioni, risultati e limiti | Osservazioni nel gruppo e contesto effettivi |
| Collaudo del software | Versione del software, dati, piattaforma, strumenti e passaggi realmente eseguiti | Criteri di prodotto coperti dall’evidenza per quella versione |
| Piano futuro | Metodo, criterio, riscontro richiesto, prerequisiti e baseline documentale con L27 | Intenzione verificabile. Nessun risultato o prova di esecuzione attribuibile prima dell’osservazione |

## Interfacce successive

| Destinazione futura | Informazioni offerte | Terne di riferimenti e restituzioni |
| --- | --- | --- |
| P03 | Contratti osservabili, stati, dati e autorizzazioni per superficie, accessibilità, vincoli e dipendenze, errori e recupero, prestazioni già adottate | PRD, Flow e DS esatti. Un limite tecnico produce una proposta attribuita per PRD o Flow secondo effetto |
| P04 | Flussi, componenti, stati, priorità PRD, prerequisiti, dipendenze, verifiche pianificate e limiti | Citare le versioni in Product Baseline. Tracciare proposta di cambio alla fonte competente se il piano rivela incompatibilità |

TRD conserva l’architettura tecnica, Data Architecture la struttura e semantica dei dati, Implementation Plan la pianificazione. [WP-009](../../artifacts/INTERFACCE-P01-P04.md) · [Context Loading](../../artifacts/CONTEXT-LOADING.md)
