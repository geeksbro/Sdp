# Integrazione Lifecycle, QG ed ETS di P04

## Matrice Lifecycle

Stati e guardie proiettati dal [catalogo adottato](../../lifecycle/TRANSIZIONI.md). G-004 sostiene PRO per TE03, TE07, TE09, TE12 nel perimetro. Può contribuire a RIP dopo riscontro pertinente. AUT, LIB, RIV, FAV e APP richiedono fatti propri.

| Transizione | Da | A | Guardie | Ruolo | Applicazione P04 |
| --- | --- | --- | --- | --- | --- |
| TE00 | NEW | E0 | REG | AV | Preparazione amministrativa. |
| TE01 | E0 | E1 | AUT,LIB,AVV | RA | AVV sulla definizione o sullo studio esplicitamente autorizzato. |
| TE02 | E1 | E2 | AUT,LIB,ESE | RA | Consegna del piano esatto nel ramo ordinario. |
| TE03 | E2 | E3 | AUT,LIB,PRO,REV | RA | GR ordinario corrente e REV richiesta. |
| TE04 | E2 | E4 | AUT,LIB,PRO,NREV,APR | RA | Esclusa perché REV è richiesta. |
| TE05 | E2 | E5 | AUT,LIB,PRO,NREV,NAPR | RA | Esclusa perché REV e APR sono richieste. |
| TE06 | E3 | E1 | AUT,COR,RICH,CAM | RA | CHANGES REQUESTED, impatti e correzione autorizzata. |
| TE07 | E3 | E4 | AUT,LIB,PRO,REV,RIV,APR | RA | Gate attuale e revisione indipendente. |
| TE08 | E3 | E5 | AUT,LIB,PRO,REV,RIV,NAPR | RA | Esclusa perché APR è richiesta. |
| TE09 | E4 | E5 | AUT,LIB,PRO,RIV,APR,FAV | AP | Atto umano indipendente sul piano e perimetro esatti. |
| TE10 | E4 | E4 | RIN | AP | Rinvio motivato in E4. |
| TE11 | E4 | E5 | RIF | AP | Rifiuto AP umano idoneo in E4. |
| TE12 | E5 | E6 | AUT,LIB,PRO,RIV,APP,POS | RA | POS, prove, limiti e chiusura del piano. Nessun titolo di attuazione. |
| TE13 | E5 | E6 | NEG | RA | Rifiuto o annullamento, prove e condizioni residue. |
| TE14 | E0,E1,E2,E3,E4,E5 | E5 | ANN,APER | PO | Atto PO d’annullamento nel perimetro. |
| TE15 | E1,E2,E3,E4,E5 | E1 | AUT,COR,CAM,APER | RA | Delta o carenza con correzione autorizzata. |
| TE16 | E0,E1,E2,E3,E4,E5 | = | COL,APER | RA | Atto efficace dello stesso perimetro. |
| TE17 | E0,E1,E2,E3,E4,E5 | = | AUT,RIP,APER | RA | Ripresa nella fase con cause risolte, nuovo riscontro e autorità. |
| TI01 | NEW | I0 | REG,IMP | RI | Registra causa, evidenza e ambito. |
| TI02 | I0 | I1 | ORD | RA | Rimedio ordinario, nuovo riscontro e risoluzione. |
| TI03 | I0 | I1 | ECC | RA | Indisponibile per carenze dei criteri locali inderogabili. |
| TI04 | I0 | I0 | AGG | RA | Aggiorna causa e perimetro preservando la storia. |

## Matrice normativa

| Clausola P04 | Fonte adottata o baseline | Criteri e prove |
| --- | --- | --- |
| P04.1 | MP-01.2/04/10, PS-04/05, LC-01–04, ETS-05, P01–P03 adottati | CA-01/08, CHK-01–03, EV-01/06 |
| P04.2 | MP-03/05, PS-05–07, ETS-01–03, WP-009 fonti e responsabilità | CA-02, CHK-04–07/20, EV-02 |
| P04.3 | MP-03/05/06, PS-05–07, QG-02/06, ETS-02–05 | CA-02/03, CHK-08–10/13/14/17/18/21, EV-02 |
| P04.4 | MP-01/05/07/09, PS-05–08, ETS-03, LC-03 | CA-03, CHK-11/12/15, EV-02 |
| P04.5 | MP-05/06/09, QG-02/06, ETS-02/07, WP-009 interfacce | CA-02/03, CHK-14–16/19/23, EV-02 |
| P04.6 | MP-04–06, LC-02/03, QG-01–04, ETS-02–05 | CA-04, CHK-19/22, EV-02/03 |
| P04.7 | MP-01.2/02.2/04/10.2, PS-06/09, LC-03/07, ETS-05 | CA-05/07, GR, RV, AP, EV-04 |
| P04.8 | MP-07/09, PS-03/07–09, LC-05/06, QG-05, ETS-04/07 | CA-06, CHK-24, EV-05 |

## Matrice ETS

| Passo | Legame e regola | Controllo |
| --- | --- | --- |
| Vision → PRD → esperienza → architettura → Plan | L27 fra versioni, L01/L02 già governati nel PRD | Risolvere atti, applicabilità, revisioni e contenuti senza duplicare autorità. Ogni artefatto pertinente collega il Plan |
| Piano → unità → contratto o criterio → verifica | Identità di contenuto nelle versioni ART, L07 per criterio | Percorrere responsabilità, unità, dipendenze e requisiti nei due versi |
| Oggetto → verifica | L08 dalla specifica versione oggetto | Ispezione su Plan esatto. Prova eseguita su oggetto effettivo identificato |
| Baseline → verifica futura | L27 da fonte documentale, L07 da criterio | Piano privo di prove ed esiti d’esecuzione. Una dipendenza non rende la baseline oggetto della futura prova |
| Verifica → evidenza → esito, GR | L09–L11 e L13 per acquisizione, esecuzione, risultati e pretesa | Provare sufficienza, versione, natura, limiti e ordine |
| Premesse → Snapshot → decisione | L14/L15, L12 quando fondamento diretto, L21/L22 per atti e versioni | Snapshot anteriore e atto competente, distinto da un eventuale mandato successivo |
| Cambio → elementi e versioni dipendenti | L17 e L27, L18 per rettifica o sostituzione pertinente | Conservare storia, impatti e fonti di eventuale riuso. Ripianificare unità, prove e precedenze |

[Relazioni ETS adottate](../../evidence/RELATIONS.md) · [Osservazioni](../../reports/evidence/WP-013-OSSERVAZIONI.md)

## Interfaccia futura

La consegna rende risolvibili le condizioni per un eventuale [dossier per unità](../../artifacts/planning/TEMPLATE-DOSSIER.md). Accertare contesto, titolo, operazioni, arresti e ricevuta di handoff secondo le autorità vigenti. Conservare atti di pianificazione e atti operativi separati. La chiusura di P04 non apre un procedimento di sviluppo.
