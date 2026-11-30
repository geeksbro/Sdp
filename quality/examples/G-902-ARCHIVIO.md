# G-902 — Verifica di un archivio documentale con eccezione

Caso indipendente e fittizio. La fonte di progetto F-ARC 1.0.0 qui riprodotta è un’ipotesi didattica. Gli atti, gli attori e le versioni illustrano una valutazione con NAPR. G-902, GR-902-01 e i relativi riferimenti non assegnano alcuna autorità operativa.

## D1 Identità e fonte

- **Edizione e stato** G-902 0.1.0, revisione illustrativa G902-1.
- **Titolare e assegnazione** Project Owner fittizio in M-ARC-01. Assegna opera tecnica a IE-ARC, revisione a RV-ARC, avanzamento a RA-ARC e deroga e accettazione ad AP-ARC, umano e indipendente da implementazione, riscontri e revisione.
- **Fonte applicabile** F-ARC 1.0.0 stipula i requisiti sotto riportati. DEC-019, DEC-026 e DEC-031 identificano le fonti trasversali. Modello Quality Gate candidato 0.1.0.
- **Obiettivo** Sostenere PRO per il perimetro dell’archivio A-17/r2 in TE08 e indicare le condizioni di rivalutazione prima di TE12.
- **Decisioni o sostituzione** Non applicabile — prima definizione illustrativa.

## D2 Perimetro e prerequisiti

- **Oggetto e versione** Archivio interno A-17, revisione immutabile e manifesto collegato. Valutazione GR sulla revisione dichiarata.
- **Perimetro e passaggio** Integrità dell’inventario e leggibilità dei metadati nel ramo TESTI. TE08 quando REV e NAPR sono documentate. Fuori ambito distribuzione esterna.
- **Applicabilità** In F-ARC il gate è richiesto per invio alla chiusura di un archivio interno. La presenza di immagini attiva CA-03.
- **Prerequisiti** Mandato M-ARC-01, manifesto M17/r2 e catalogo descrittivo K17/r1, assegnazioni competenti e disponibilità delle versioni. RA verifica la corrispondenza delle identità.
- **Rami e vincoli** F-ARC prevede TESTI quando il manifesto non contiene immagini. Il ramo con immagini richiede descrizione alternativa. Nel caso F-ARC richiede revisione RV della consegna e rende inapplicabile l’approvazione ordinaria.

## D3 Controlli

| ID | Categoria | Criterio e fonte | Condizione | Metodo | Atteso osservabile | Prova minima | Verificatore |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CAT-08 | CA-01 · F-ARC, ogni voce del manifesto corrisponde a un file nell’archivio | Ogni archivio | Confrontare ID e nome file negli elenchi con corrispondenza uno a uno | Tutte e sole le voci del manifesto | Tabelle di input e output, revisione e differenze | IE-ARC esegue, RV-ARC verifica su A-17/r2 |
| CHK-02 | CAT-13 | CA-02 · F-ARC, ogni voce testuale ha lingua compilata nel manifesto | Almeno un testo | Confrontare le celle lingua con la condizione «presente» | Zero celle lingua mancanti | Valori del manifesto e ID delle righe | IE-ARC esegue, RV-ARC verifica sulle versioni |
| CHK-03 | CAT-10 | CA-03 · F-ARC, ogni immagine ha una descrizione | Almeno un’immagine nel manifesto verificato | Contare le immagini prive di descrizione | Zero immagini senza descrizione | Manifesto e riscontro per riga quando applicabile | IE-ARC esegue, RV-ARC verifica sulle versioni |

**Profilo di verifica.** Impatto limitato all’archivio interno e reversibile. Complessità moderata per le due fonti dipendenti, con incertezza sulla corrispondenza dei metadati fino al confronto e rischio residuo di un manifesto incompleto. Si confrontano tutte le righe e si separa la verifica dalla decisione AP. Per la copertura specifica si verifica anche il catalogo esterno. Metodi equivalenti e campionamento non applicabili, per la completezza richiesta da F-ARC.

## D4 Aggregazione e passaggio

- **Aggregazione e blocchi** AG01–AG07. Un controllo richiesto scoperto mantiene PRO insoddisfatta. AUT e LIB vengono accertate nel lifecycle.
- **Interfaccia lifecycle** TE08 e PRO. REV è richiesta, NAPR documentata in F-ARC. La ripresa TE17 usa un’accettazione propria per il controllo coperto. Una chiusura TE12 richiede rivalutazione e un’accettazione che copra quel passaggio.
- **Derogabilità** F-ARC §X consente esclusivamente la deviazione temporanea da CA-02, nel ramo TESTI, per la singola riga indicata dall’atto. CA-01 e CA-03 restano soggetti alle regole ordinarie.
- **Regime locale** Il catalogo K17/r1 deve riportare per lo stesso ID, revisione e file la lingua mancante. La verifica compensativa richiede confronto dei quattro campi e una sola riga corrispondente. Si applica QG-04, con scadenza e rischio documentati.

## D5 Rivalutazione e storico

- **Delta e riuso** Cambi a fonti, manifesto, archivio, catalogo, metodo, regime o validità richiedono valutazione d’impatto QG-05. RV-ARC verifica le relazioni. AP-ARC rivaluta la copertura nel perimetro del proprio atto e RA-ARC la base del passaggio.
- **Storico** 0.1.0, prima definizione illustrativa, titolare M-ARC-01.
- **Impatto o migrazione** Non applicabile — nessuna precedente edizione.

## E1 Identità e quadro

| Campo | Riscontro |
| --- | --- |
| GR e gate | GR-902-01 · G-902 0.1.0 G902-1 |
| Data o ordine | Quadro SQ-902-1 all’ordine t6 |
| Esecuzione, oggetto e versione | E-ARC-17 · A-17/r2, M17/r2, K17/r1 |
| Mandato e baseline | M-ARC-01, F-ARC 1.0.0, DEC-019/026/031 |
| Passaggio e guardia | TE08 · origine E3 · PRO · decisione P-ARC-08 |
| Esecutore e verificatore | IE-ARC produce riscontri. RV-ARC verifica. AP-ARC e RA-ARC operano nei rispettivi ambiti |
| Relazioni | R-ARC-02 per il controllo fallito, I-ARC-02 per la causa e le risoluzioni |

## E2 Applicabilità e ingresso

- **Gate e prerequisiti** A. Manifesto M17/r2 e archivio A-17/r2 riferiti allo stesso oggetto. Il catalogo K17/r1 è disponibile. F-ARC esclude l’approvazione ordinaria della consegna.
- **Controlli richiesti** CHK-01 e CHK-02 applicabili. CHK-03 escluso dalla condizione sulla presenza di immagini. Insieme verificato.
- **Rami o limiti** TESTI, per entrambe le righe con estensioni testuali. Il riscontro si limita ai campi di D3.

## E3 Risultati dei controlli

| ID | Voce di manifesto M17/r2 | Nome osservato in A-17/r2 | Lingua nel manifesto |
| --- | --- | --- | --- |
| T1 | manuale.txt | manuale.txt | it |
| T2 | nota.md | nota.md | assente |

Catalogo compensativo K17/r1, unica riga per T2. T2 · A-17/r2 · nota.md · it.

| CHK | Applicabilità | Esito storico e versione | Metodo, atteso e osservato | Prova e provenienza | Validità corrente o riuso | Verificatore e contributo |
| --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | A · F-ARC CA-01 | PASS su A-17/r2 | Confronto ID e nomi. Due corrispondenze, nessuna riga estranea | EV-ARC-01, tabella sopra da IE-ARC | VALID, confronto sulla revisione attuale | RV-ARC, SOSTENUTO CC03 |
| CHK-02 | A · F-ARC CA-02 | FAIL R-ARC-02 su A-17/r2 e M17/r2 | Attese zero celle assenti. Una assenza, T2 | EV-ARC-02, tabella da IE-ARC e controllo di RV-ARC | VALID, esito storico resta FAIL | RV-ARC verifica la carenza. RA-ARC accerta COPERTO CC04 con gli atti di E4 |
| CHK-03 | N · F-ARC CA-03 e manifesto senza immagini | Esito di esecuzione assente, ramo inattivo | Atteso applicabile solo per immagini. Osservate zero immagini | EV-ARC-03, inventario M17/r2 e confronto di CHK-01 | NOT EVALUATED per la verifica esclusa. Il fondamento è corrente | RV-ARC, ESCLUSO CC01 |

## E4 Trattamenti eccezionali

- **Regime** È coperta unicamente la carenza CHK-02 T2 in A-17/r2 nel ramo TESTI. R-ARC-02 conserva FAIL. Atto e accettazione si riferiscono a TE08 e alla decisione P-ARC-08.
- **Atti e copertura** A t1 AP-ARC autorizza preventivamente W-ARC-02 nei limiti di F-ARC §X e con perimetri TE17 e TE08. A t2 il Project Owner documenta in RISK-ARC-1 il rischio di consultare un manifesto privo della lingua in T2 e lo accetta per uso interno, fino a prima di t9, con rinvio obbligatorio al catalogo per quella voce. A t3, prima dei passaggi, EV-COMP-02 registra T2, A-17/r2, nota.md e it in K17/r1. Sono quattro dati coerenti e una sola riga, osservata da IE-ARC e verificata da RV-ARC. A t4 RA-ARC registra TI03 per I-ARC-02 usando W-ARC-02, RISK-ARC-1 ed EV-COMP-02, con R-ARC-02 preservato. A t5 AP-ARC registra due accettazioni esplicite sul solo CHK-02 e A-17/r2. ACC-ARC-17 riguarda l’operazione da riprendere in TE17 e ACC-ARC-08 riguarda la decisione P-ARC-08 in TE08. Gli atti valgono all’ordine t6, per uso interno, fino a prima di t9. F-ARC rende inapplicabile l’approvazione ordinaria della consegna.

## E5 Aggregato e interfaccia

- **Gate Result** PASS_WITH_EXCEPTION, AG06. CHK-01 SOSTENUTO, CHK-02 COPERTO, CHK-03 ESCLUSO. Neg 0, Dub 0, Attivi 1, Cop 1.
- **Guardia e restrizione** PRO = V per TE08 sul quadro SQ-902-1 alle condizioni di E4. RV-ARC ha documentato giudizio adeguato RV-ARC-17 su A-17/r2. Prima di TE08, RA-ARC registra la ripresa con TE17 dopo aver accertato risoluzione dell’unica causa pertinente, sospensioni cessate, AUT, riscontri e ACC-ARC-17. LIB dipende da quell’atto e dalle sue condizioni correnti. La sola copertura non esegue TE08.
- **Rivalutazione** Da t9, o dopo un cambio di versione, rivalutare. Se la carenza permane senza copertura valida, CHK-02 passa a NEGATIVO per il nuovo passaggio, AG02 e PRO = F. Per TE12 ricontrollare ambito e atti applicabili, compresa l’accettazione AP limitata a TE08, e ottenere un nuovo atto se si continua a fare affidamento su una copertura.

## E6 Registrazione e storia

- **Registro** GR-902-01 a t6 collega EV-ARC-01/02/03, EV-COMP-02, R-ARC-02, le decisioni e I-ARC-02. RV-ARC risponde del confronto, RA-ARC del quadro e della ripresa. Il caso mostra i valori e l’ordine, con atti simulati.
- **Atti di decisione** W-ARC-02, RISK-ARC-1, ACC-ARC-17, ACC-ARC-08 e RV-ARC-17 sono atti illustrativi. P-ARC-08 è la decisione richiesta, la sua registrazione finale resta una valutazione del lifecycle.
