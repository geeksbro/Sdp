# Integrazione di P01 con Lifecycle, QG ed ETS

## Matrice Lifecycle

La tabella proietta [id, fasi, guardie e autorità del modello adottato](../../lifecycle/TRANSIZIONI.md). Il fatto P01 non sostituisce alcuna guardia. Applicare verifiche di competenza, ordine e coerenza previste da LC-03/04. Esiti, fase, impedimenti e mandato restano dati autonomi.

| Transizione | Da | A | Guardie | Ruolo | Applicazione e prova P01 |
| --- | --- | --- | --- | --- | --- |
| TE00 | NEW | E0 | REG | AV | Preparazione amministrativa, anche in assenza di mandato efficace se il quadro la consente. |
| TE01 | E0 | E1 | AUT,LIB,AVV | RA | AVV comprende Vision adottata e IN applicabili. P00 concluso da solo non attesta AUT. |
| TE02 | E1 | E2 | AUT,LIB,ESE | RA | PRD immutabile, verifica documentale avviabile e riscontri di consegna. |
| TE03 | E2 | E3 | AUT,LIB,PRO,REV | RA | GR corrente PASS e REV richiesta. I piani software rimangono futuri. |
| TE04 | E2 | E4 | AUT,LIB,PRO,NREV,APR | RA | Percorso escluso in P01. REV è richiesta. |
| TE05 | E2 | E5 | AUT,LIB,PRO,NREV,NAPR | RA | Percorso escluso in P01. REV e APR sono richieste. |
| TE06 | E3 | E1 | AUT,COR,RICH,CAM | RA | Verbale CHANGES REQUESTED, mappa d’impatto e correzione autorizzata. |
| TE07 | E3 | E4 | AUT,LIB,PRO,REV,RIV,APR | RA | GR valido, verbale indipendente corrente e approvazione richiesta. |
| TE08 | E3 | E5 | AUT,LIB,PRO,REV,RIV,NAPR | RA | Percorso escluso in P01. APR è richiesta. |
| TE09 | E4 | E5 | AUT,LIB,PRO,RIV,APR,FAV | AP | Atto umano indipendente, GR e decisione sulla stessa revisione. |
| TE10 | E4 | E4 | RIN | AP | L’AP rinvia motivando. E4 persiste. |
| TE11 | E4 | E5 | RIF | AP | L’AP idoneo rifiuta motivando in E4. |
| TE12 | E5 | E6 | AUT,LIB,PRO,RIV,APP,POS | RA | RA verifica uso corrente di GR, atti e condizioni e registra esito POSITIVO. |
| TE13 | E5 | E6 | NEG | RA | RA registra RIFIUTATO o ANNULLATO e pendenze. Un gate FAIL senza atto resta fermo. |
| TE14 | E0,E1,E2,E3,E4,E5 | E5 | ANN,APER | PO | PO annulla con atto identificato, dalla fase aperta pertinente. |
| TE15 | E1,E2,E3,E4,E5 | E1 | AUT,COR,CAM,APER | RA | Delta o non conformità e analisi d’impatto. Rientro se autorizzato. |
| TE16 | E0,E1,E2,E3,E4,E5 | = | COL,APER | RA | Atto umano efficace per lo stesso perimetro, con impatto accertato. |
| TE17 | E0,E1,E2,E3,E4,E5 | = | AUT,RIP,APER | RA | Verifiche e risoluzioni per il solo perimetro di ripresa. Nessuna promozione automatica. |
| TI01 | NEW | I0 | REG,IMP | RI | Si registra il difetto o l’incertezza che blocca la decisione. |
| TI02 | I0 | I1 | ORD | RA | Nuova prova ordinaria adeguata e collegata alla causa originaria. |
| TI03 | I0 | I1 | ECC | RA | Indisponibile per derogare ai criteri P01 e ai CHK G-001. |
| TI04 | I0 | I0 | AGG | RA | Si aggiorna la causa aperta o il perimetro senza autorizzare ripresa. |

Un GR valido è la prova documentale G-001 per il contributo a PRO nei passaggi TE03, TE07, TE09 e TE12. G-001 può contribuire a RIP quando pertinente al fermo risolto. Per ogni decisione usare il [profilo QG adottato](../../quality/LIFECYCLE-INTEGRATION.md) e il [quadro ETS](../../evidence/SNAPSHOTS.md). La chiusura fissa l’esito della specifica esecuzione. Un nuovo passo richiede il proprio mandato.

## Matrice normativa

| Clausola P01 | Fonti applicate | Controlli P01, G-001 e prova |
| --- | --- | --- |
| P01.1 | MP-01.2, MP-04.1, MP-10.1, PS-04/05, LC-01–04, ETS-05, P00 | CA-01, CHK-01/02, EV-01 |
| P01.2 | MP-01.3, MP-03, PS-05, ETS-01/02, profilo WP-009 | CA-02, CHK-03/04/13, EV-02 |
| P01.3 | MP-03, MP-05, PS-06/07, ETS-03, autorità informativa WP-009 | CA-02/03, CHK-04/05/09/12, EV-02 |
| P01.4 | MP-05/06, PS-06/07, ETS-02/03, QG-02 | CA-02/03, CHK-03/07/08/09, EV-02/03 |
| P01.5 | MP-01.3, MP-03, MP-05, MP-09, PS-06/08, QG-06, proporzionalità WP-009 | CA-03, CHK-05/06/10–13, EV-02 |
| P01.6 | MP-04/05/06, PS-06/07, LC-02/03, QG-01–04, ETS-02/03/05 | CA-04, CHK-14–16 e GR, EV-03 |
| P01.7 | MP-02.2, MP-04/10, PS-06/09, LC-03/07, ETS-05, baseline WP-009 | CA-06/07, GR/PRO, verbale, atto e chiusura, EV-05 |
| P01.8 | MP-07/09, PS-03/07–09, LC-05/06, QG-05, ETS-04/07, dipendenze WP-009 | CA-05, CHK-17, EV-04 |

## Matrice ETS

| Relazione | Origine → destinazione | Controllo d’uso |
| --- | --- | --- |
| L01 | Fonte → requisito | Identifica Vision, obiettivo, bisogno, regola o atto con versione. Risale al fondamento e ritrova tutti i requisiti collegati |
| L02 | Requisito → criterio di prodotto | Versioni esatte, applicabilità e copertura |
| L07 | Criterio → verifica | Il criterio P01 alimenta le verifiche documentali. Quello di prodotto alimenta i piani e le proprie verifiche eseguite |
| L08 | Versione oggetto → verifica | PRD fissato per verifica documentale. Per il piano fissare la baseline PRD di tracciamento. Aggiungere la versione oggetto effettiva al momento della prova, senza inventarne una |
| L09–L11 | Verifica e prova → risultato | Registrare dopo esecuzione o accertamento documentato della mancata esecuzione. Un piano privo di esito non possiede queste relazioni |
| L12 | Risultato → decisione | Solo se usato come fondamento diretto dichiarato |
| L13 | Risultato → Gate Result | I risultati validi contribuiscono al GR G-001 nella loro applicabilità. Conservare anche le cause negative e incerte |
| L14–L15 | Premesse → Snapshot → decisione | Versioni, atti e prove già disponibili prima della decisione. Il giudizio risultante non è la propria premessa |
| L17 | Cambio → oggetti da valutare | Propaga il riesame, conservando precedenti e incertezze |
| L27 | Versione da cui si dipende → versione o verifica dipendente | Risolvere revisioni e motivo. Percorrere anche i legami indiretti |
| L03–L05 | Requisito o mandato → attuazione → versione | Soltanto dopo attività autorizzata ed effettuata. Nessuna relazione con un’implementazione futura presunta |

I registri conservano ID TL, ordine, autorità e perimetro. [Definizioni ETS](../../evidence/RELATIONS.md) · [Decision Snapshot](../../evidence/SNAPSHOTS.md)

## Interfacce a valle

| Destinazione futura | Dati offerti e fonte | Restituzione |
| --- | --- | --- |
| P02, Application Flow e Design System | Attori, comportamento, esiti, contesti anche limite, vincoli di esperienza e accessibilità con REQ/CA esatti | Incoerenze o nuovi bisogni motivati, con percorsi e utenti interessati |
| P03, TRD e Data Architecture | FR/NFR, vincoli tecnici adottati e loro fonte, persistenza, protezioni, prestazioni, integrità e recupero | Evidenze di limiti, alternative, dipendenze e scostamenti da soglie |
| P04, Implementation Plan | Scope, priorità, criteri, dipendenze, verifiche pianificate e limiti | Piano di esecuzione con responsabilità e proposte di cambio motivate |

Ogni destinatario legge la baseline pertinente tramite [Context Loading](../../artifacts/CONTEXT-LOADING.md), risolve le revisioni ed espone propri contenuti senza modificare le responsabilità informative. Una proposta torna al PRD come richiesta con delta e prove. Se accolta dall’autorità, si rivalutano gli artefatti derivati. Queste sono interfacce documentali secondo [WP-009](../../artifacts/INTERFACCE-P01-P04.md).
