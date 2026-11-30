# Catalogo delle transizioni

Il catalogo applica LC-03 e LC-04. Ogni riga aggiunge guardie testate in congiunzione, un’autorità competente per l’evento e riscontri specifici. `NEW` denota un’identità nuova del tipo indicato dal prefisso della transizione. `=` conserva lo stato di origine. **N** applica la disciplina comune di passaggio negato o in attesa, senza aggiornamento operativo e con registrazione di causa, valori delle guardie e riferimenti. Il rifiuto umano di una consegna è invece l’evento di TE11. [Norma](LIFECYCLE.md) · [Stati e ruoli](STATI.md) · [Matrice](MATRICE-TRANSIZIONI.md)

Il mandato AUT è richiesto ogni volta che la riga dispone un’operazione ordinaria o correttiva sul perimetro. Gli atti di proposta, protezione, scadenza, registrazione delle cause e chiusura negativa hanno le autorità e i vincoli propri della riga. Le righe con evento `inoltra` da E2 o E3 si distinguono con REV/NREV e APR/NAPR. Il soggetto che decide MUST risolvere tali condizioni dalla fonte identificata, secondo LC-03. Un tentativo diretto di scegliere la riga incompatibile è negato.

## Guardie

| ID | Condizione dimostrabile |
| --- | --- |
| REG | Nuova identità univoca, perimetro e fonte di competenza per l’atto identificati. Per la segnalazione RI la fonte è MP-09.1. La nuova istanza non eredita esiti. |
| CON | Atto umano esplicito con mandato, ambito, condizioni di validità, deleghe e vincoli superiori identificati. |
| SOSP | Decisione restrittiva competente, decorrenza e ambito accertati. Una restrizione nota opera per l’ambito coinvolto anche prima della registrazione contabile. |
| RIA | Cessazione documentata delle condizioni di sospensione, atto umano di riattivazione e mandato ancora efficace con gli stessi vincoli. |
| CES | Atto umano di revoca o cessazione con perimetro e decorrenza. |
| RIT | Ritiro o rifiuto esplicito della proposta dall’autorità competente. |
| SCAD | Termine o condizione di fine efficacia del mandato accertati secondo il relativo atto. |
| AUT | Mandato M1 efficace, con autorità, perimetro, operazione, ruolo, tempo e delega dimostrati. Baseline e limiti esterni consentono l’evento. La fase precedente, un esito positivo o una deroga da soli non soddisfano AUT. |
| LIB | Pertinenza determinata, nessuna causa aperta applicabile, nessuna sospensione vigente e, se c’è stato un fermo, ripresa TE17 valida per l’attività e il quadro corrente. |
| AVV | Condizioni d’ingresso, assegnazioni, baseline, versioni, input, dipendenze e criteri applicabili verificati secondo MP-04.1 e PS-04. |
| ESE | Fatto eseguito documentato, consegna e versione identificabili, riscontri e perimetro consegnati ai verificatori. |
| PRO | Insieme dei controlli richiesti determinato. Per ciascuno esito adeguato e prova valida, oppure risoluzione eccezionale valida e applicabile allo specifico controllo secondo MP-05.2. Registra l’eccezione, mantenendo separato l’esito originario. |
| REV | La fonte applicabile richiede revisione per il passaggio, l’oggetto e la versione. |
| NREV | La fonte applicabile rende la revisione non richiesta per lo stesso oggetto e passaggio. Deriva dalla stessa valutazione di REV. |
| APR | La fonte applicabile richiede approvazione per l’oggetto e il passaggio. |
| NAPR | La fonte applicabile rende l’approvazione non richiesta per lo stesso oggetto e passaggio. Deriva dalla stessa valutazione di APR. |
| RIV | Se REV è vero, giudizio adeguato sulla versione corrente da Reviewer idoneo, con provenienza e indipendenza documentate. Se NREV è vero, inapplicabilità documentata. Se entrambe sono indeterminate, RIV è indeterminato. |
| APP | Se APR è vero, decisione favorevole esplicita di AP e valida per la versione e l’ambito correnti. Se NAPR è vero, inapplicabilità documentata. Altrimenti APP è indeterminato o falso secondo il dato disponibile. |
| RICH | Le modifiche richieste da RV competente sono identificate per oggetto, revisione e motivi. |
| COR | L’operazione è analisi, correzione o controllo necessario già autorizzato, praticabile e ammesso da ogni restrizione vigente. Nessun ampliamento di obiettivi, requisiti, ruoli, criteri, versioni fissate o perimetro. Eventuali atti formali richiesti sono già efficaci. |
| CAM | Mutamento o non conformità identificati con perimetro, base precedente, impatti su esiti e lavoro da riaprire. Esiti interessati o incerti restano inservibili finché rivalutati. L’assenza d’impatto per il riuso è verificata per ciascun esito. |
| APER | Esito negativo di chiusura assente. Un intento positivo precedente può essere riesaminato, con conservazione dei giudizi storici. |
| FAV | Atto favorevole di AP per versione e perimetro correnti, con motivazione, revisione quando richiesta, rischio residuo e fondamento del passaggio. Se il passaggio si basa su risoluzioni eccezionali, AP documenta quali controlli coperti accetta secondo MP-05.2. |
| RIN | Atto motivato di rinvio della decisione per il perimetro identificato. |
| RIF | Atto di rifiuto motivato, emesso da AP competente per la consegna e la versione identificate. |
| ANN | Atto esplicito di annullamento da PO nel perimetro assegnato e identificazione delle attività da fermare. |
| POS | Intento positivo riferito alla versione corrente; registrazione finale con esiti, perimetro, decisioni e questioni residue pronta. |
| NEG | Intento RIFIUTATO o ANNULLATO con atto valido, perimetro, versioni, effetti e impedimenti ancora aperti registrati. |
| COL | Nuovo mandato valido per l’identico perimetro operativo, atto esplicito di collegamento nell’autorità assegnata, decisioni di modifica formale efficaci e impatti rivalutati. Nessun trasferimento automatico di esiti o di ripresa. |
| RIP | Fermo precedente registrato, tutte le cause pertinenti risolte, sospensioni cessate, validità di eventuali eccezioni, adeguatezza degli esiti necessari alla specifica attività e assenza di effetti concorrenti incompatibili accertate. |
| IMP | Causa, riscontro originario e perimetro determinato o potenzialmente coinvolto registrati. L’incertezza sull’impatto resta visibile. |
| ORD | Causa rimossa, prove e controlli interessati adeguati alla versione valutata. Nuovo esito, responsabile e nesso con il riscontro originario documentati. |
| ECC | Deroga ammissibile secondo MP-08, preventiva, esplicita e valida per causa, versione, ambito e tempo. Decisione di AP umano, accettazione del rischio dal PO quando richiesto, controlli compensativi adeguati e riscontro originario conservato. |
| AGG | Nuova osservazione identificabile e collegata alla stessa causa aperta. Impatto, variazioni della pertinenza e riscontri di chiarimento registrati. |

## Passaggi

| ID | Origini | Destinazione | Evento | Guardie | Autorità | Evidenze richieste | Effetto e registrazione specifica | In caso di rifiuto o attesa | Fonti |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TM00 | NEW | M0 | proponi_mandato | REG | PO | Proposta, autorità e perimetro | Iscrive la proposta con ID autonomo, ambito e fonte | N. Nessun mandato creato | MP-01.2, MP-04.1 |
| TM01 | M0 | M1 | concedi_mandato | CON | PO | Atto esplicito e condizioni di validità | Registra concessione, deleghe, decorrenza e durata o condizione. AUT resta da verificare per ogni operazione | N. La proposta resta inefficace | MP-01.2, MP-07.1, MP-10.2 |
| TM02 | M1 | M2 | sospendi_mandato | SOSP | PO | Atto restrittivo e perimetro | Registra sospensione e fermo per gli avanzamenti pertinenti. Ogni ripresa precedente incompatibile perde effetto | N. Segnalare incognite e rispettare il limite noto | MP-01.2, MP-04.3, MP-09.1 |
| TM03 | M2 | M1 | riattiva_mandato | RIA | PO | Atto umano e riscontri di efficacia | Registra riattivazione del medesimo ID e i suoi limiti. Le esecuzioni fermate attendono TE17 | N. Il mandato resta sospeso | MP-01.2, MP-07.1, MP-09.2 |
| TM04 | M1,M2 | M3 | cessa_mandato | CES | PO | Atto di cessazione e decorrenza | Registra cessazione, fermo delle operazioni pertinenti e riferimenti dell’atto | N. Il limite noto continua ad applicarsi | MP-01.2, MP-07.1, MP-09.1 |
| TM05 | M0 | M3 | ritira_proposta | RIT | PO | Atto motivato sulla proposta | Registra ritiro o rifiuto della proposta e ragioni | N. Nessuna concessione implicita | MP-01.2, MP-10.2 |
| TM06 | M1,M2 | M3 | accerta_scadenza | SCAD | RA | Termine del mandato e fatto che lo determina | Registra cessazione per scadenza verificata e fermo pertinente. L’efficacia cessa secondo l’atto | N. Verificare l’efficacia attuale prima di usare AUT | MP-01.2, MP-04.1, MP-10.1 |
| TE00 | NEW | E0 | prepara_esecuzione | REG | AV | ID, perimetro, fonte e designazione | Iscrive la preparazione amministrativa. Nessun effetto sul mandato o sulla facoltà di operare | N. Nessuna esecuzione dedotta | MP-01.2, MP-04.1, PS-04 |
| TE01 | E0 | E1 | avvia | AUT,LIB,AVV | RA | Mandato efficace e riscontri d’ingresso, designazioni, versioni e criteri | Registra avvio, base di decisione e attività autorizzate | N. Restano praticabili le sole operazioni di E0 | MP-04.1, MP-05.2, MP-10.1, PS-04 |
| TE02 | E1 | E2 | sottoponi_verifica | AUT,LIB,ESE | RA | Consegna identificata, fatto eseguito, criteri e riscontri disponibili | Registra consegna a verifica e versione. Conserva il fatto eseguito distinto dai controlli | N. Nessun passaggio a verifica formale | MP-04.2, MP-05.1, MP-06.2, PS-06 |
| TE03 | E2 | E3 | inoltra | AUT,LIB,PRO,REV | RA | Controlli validi e revisione richiesta con perimetro identificato | Registra invio alla revisione e riferimenti della versione | N. Nessuna revisione dedotta | MP-04.2, MP-05.2, PS-09 |
| TE04 | E2 | E4 | inoltra | AUT,LIB,PRO,NREV,APR | RA | Controlli validi, fonte di inapplicabilità della revisione e obbligo di approvazione | Inoltra all’Approver e registra il percorso applicabile | N. Nessun inoltro per omissione della revisione | MP-04.2, MP-05.2, MP-10.2, PS-06 |
| TE05 | E2 | E5 | inoltra | AUT,LIB,PRO,NREV,NAPR | RA | Controlli validi e fonti di inapplicabilità dei due giudizi | Registra intento positivo e riferimenti alle condizioni di uscita | N. Nessun intento positivo | MP-04.3, MP-05.2, PS-06 |
| TE06 | E3 | E1 | rientra_correzione | AUT,COR,RICH,CAM | RA | CHANGES REQUESTED di RV e piano con gli impatti | Conserva il giudizio. Registra il rientro, gli esiti da rivalutare e il perimetro autorizzato | N. Il giudizio rimane conservato | MP-02.2, MP-07.1, MP-07.2, MP-09.2, PS-09 |
| TE07 | E3 | E4 | inoltra | AUT,LIB,PRO,REV,RIV,APR | RA | Verifiche, revisione indipendente adeguata e approvazione richiesta | Registra invio ad AP con origine del giudizio e riferimenti | N. Nessun inoltro ad AP | MP-04.2, MP-05.2, MP-02.2, PS-09 |
| TE08 | E3 | E5 | inoltra | AUT,LIB,PRO,REV,RIV,NAPR | RA | Verifiche, revisione adeguata e inapplicabilità dell’approvazione | Registra intento positivo con riferimenti alle condizioni di uscita | N. Nessun intento positivo | MP-04.3, MP-05.2, PS-06 |
| TE09 | E4 | E5 | approva | AUT,LIB,PRO,RIV,APR,FAV | AP | Atto umano indipendente, prove, revisione applicabile e motivazione | Registra approvazione riferita a oggetto/versione e prepara chiusura positiva | N. Nessun atto favorevole efficace per il passaggio | MP-02.2, MP-04.2, MP-05.2, MP-10.2, PS-09 |
| TE10 | E4 | E4 | rinvia | RIN | AP | Atto motivato e perimetro | Registra il rinvio come giudizio amministrativo in E4 | N. Nessun esito favorevole dedotto | MP-02.1, MP-02.2, MP-04.2, MP-10.2 |
| TE11 | E4 | E5 | rifiuta | RIF | AP | Atto umano e indipendente di rifiuto con oggetto e versione | Registra intento RIFIUTATO e sospende l’attività sul perimetro chiuso | N. L’esecuzione resta in E4 | MP-02.2, MP-04.3, MP-10.2, PS-06 |
| TE12 | E5 | E6 | chiudi_positiva | AUT,LIB,PRO,RIV,APP,POS | RA | Verifiche, giudizi, approvazione quando richiesta, versione e riscontro finale | Registra esito POSITIVO, perimetro, prove, decisioni e pendenze. Nessun effetto su altri mandati | N. La chiusura positiva resta sospesa | MP-04.3, MP-05.1, MP-05.2, MP-07.2, PS-06 |
| TE13 | E5 | E6 | chiudi_negativa | NEG | RA | Rifiuto o annullamento con atto valido, riscontri osservati e pendenze | Registra RIFIUTATO o ANNULLATO e conserva le cause aperte e gli esiti. Nessun effetto autorizzativo | N. Il solo arresto non costituisce chiusura | MP-04.3, MP-09.2, PS-06 |
| TE14 | E0,E1,E2,E3,E4,E5 | E5 | annulla | ANN,APER | PO | Atto di annullamento e perimetro da fermare | Registra intento ANNULLATO e il fermo. Preserva giudizi già emessi per le rispettive versioni | N. Il lavoro non si considera annullato per deduzione | MP-01.2, MP-04.3, MP-10.2 |
| TE15 | E1,E2,E3,E4,E5 | E1 | riapri_lavorazione | AUT,COR,CAM,APER | RA | Delta o non conformità e mappa degli esiti interessati | Registra nuova base di lavoro e ritira l’uso a fini di passaggio degli esiti impattati o incerti. Conserva gli esiti originali | N. I dati divenuti inutilizzabili restano tali anche se il rientro è negato | MP-07.1, MP-07.2, MP-09.2, PS-03, PS-07 |
| TE16 | E0,E1,E2,E3,E4,E5 | = | collega_mandato | COL,APER | RA | Nuovo atto umano efficace, legame con l’esecuzione e valutazione d’impatto | Registra nuovo riferimento di mandato. Conserva fase e storia, aggiorna premesse ed esiti utilizzabili. Nessuna ripresa implicita | N. Il mandato precedente non è sostituito | MP-01.2, MP-05.2, MP-07.1, MP-07.2 |
| TE17 | E0,E1,E2,E3,E4,E5 | = | autorizza_ripresa | AUT,RIP,APER | RA | Atti di risoluzione, verifiche pertinenti, autorizzazione e quadro corrente | Registra ripresa nella fase corrente per l’operazione già autorizzata. Nessuna promozione di fase | N. L’avanzamento resta sospeso | MP-04.3, MP-09.2, MP-10.1, PS-08 |
| TI01 | NEW | I0 | rileva_impedimento | REG,IMP | RI | Riscontro iniziale, impatto, perimetro e incertezze | Registra causa separata e avvisa RA. Il fermo si applica al perimetro pertinente o potenzialmente interessato | N. Il fermo prudenziale per fatti già noti resta applicabile | MP-01.3, MP-09.1, MP-10.1, PS-08 |
| TI02 | I0 | I1 | risolvi_ordinario | ORD | RA | Prove di correzione, nuova verifica e collegamento al riscontro originario | Registra risolto per la sola causa. Preserva fallimento/esito e richiede verifica separata per TE17 | N. La causa rimane aperta | MP-07.2, MP-09.2, PS-08 |
| TI03 | I0 | I1 | risolvi_eccezionale | ECC | RA | Atto di AP, ammissibilità, rischio accettato, compensazioni e limiti | Registra risolto per deroga per la sola causa. Preserva esito originario e vincola il riuso alla validità | N. La causa rimane aperta | MP-05.2, MP-08.1, MP-08.2, MP-09.2, MP-10.2, PS-08 |
| TI04 | I0 | I0 | aggiorna_impedimento | AGG | RA | Nuovo dato e perimetro rivisto con fatto originario conservato | Registra aggiornamento e ricalcola le operazioni potenzialmente coinvolte | N. L’aggiornamento non autorizza una ripresa | MP-09.1, MP-09.2, MP-10.1, PS-08 |
