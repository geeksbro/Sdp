# SDP Protocol Standard

**Edizione proposta 0.1.0** · Revisione WP-003-R1 · Per revisione

Questo standard disciplina la redazione, la revisione e la manutenzione dei protocolli operativi subordinati di SDP, dopo approvazione e adozione. La fonte superiore è il Master Protocol identificato nella baseline applicabile. Le clausole PS regolano la struttura del documento e i riferimenti necessari per applicarlo. [Master Protocol](../MASTER-PROTOCOL.md) · [Baseline Foundation](../PROJECT-STATUS.md)

## PS-01 — Autorità e linguaggio

L’autore MUST identificare il Master Protocol applicabile e usare le parole chiave, la forma delle prescrizioni e il trattamento delle ambiguità di MP-03. L’autore MUST richiamare le clausole superiori pertinenti per le regole generali già definite. L’autore MAY specificare i dettagli locali lasciati alla fonte subordinata secondo MP-01.1. Per conflitti tra fonti si applica MP-01.3. Definizioni, esempi e note di compilazione hanno le funzioni definite in MP-03.

## PS-02 — Struttura e applicabilità dei campi

L’autore MUST usare un titolo di livello 1 nella forma `Pnn — Titolo operativo` e includere, in ordine, i dodici titoli di livello 2 della seguente tabella. I titoli e le classificazioni sono la struttura canonica. Il [template](PROTOCOL-TEMPLATE.md) ne fornisce la copia da compilare.

- **O** indica un campo obbligatorio per ogni protocollo. L’autore MUST compilarlo con informazioni verificabili. Nelle famiglie ripetibili delle sezioni 04, 07 e 09 l’autore MUST dichiarare almeno una voce O, comune alle applicazioni previste.
- **C** indica un campo o una famiglia condizionale. L’autore MUST verificare la condizione applicabile indicata nella tabella e nelle clausole di dettaglio.
- **F** indica un campo facoltativo. L’autore MAY ometterlo senza motivazione.

| Titolo canonico | O | C | F |
| --- | --- | --- | --- |
| 01 Metadati | Identità, stato redazionale, titolarità e assegnazione, standard e fonti applicabili | Revisione se il testo è una proposta. Decisione o attivazione per ogni atto disponibile | Sommario |
| 02 Obiettivo e applicabilità | Obiettivo, applicabilità, esclusioni | Definizioni locali se il protocollo usa termini con significato specifico | Esempi esplicativi |
| 03 Prerequisiti, dipendenze e ingresso | Condizioni di ingresso | Prerequisiti oltre al contesto di avvio e dipendenze specifiche quando necessari | — |
| 04 Input | Input comuni richiesti | Famiglia di input richiesti solo in determinati rami o condizioni | Input di supporto |
| 05 Ruoli e responsabilità | Ruoli, compiti e punti decisionali | Ruoli aggiuntivi per attività condizionali | — |
| 06 Procedura operativa | Prescrizioni operative, ordine e conclusione delle attività | Rami alternativi se il protocollo prevede percorsi differenti | Esempi esplicativi |
| 07 Output e artefatti | Output comuni richiesti | Famiglia di output richiesti solo in determinati rami, inclusa la chiusura senza esito positivo se prevista | Output di supporto |
| 08 Uscita e accettazione | Condizioni di uscita, criteri e responsabilità della decisione | Conclusioni alternative se definite. Decisioni aggiuntive quando il protocollo le richiede | — |
| 09 Evidenze e tracciabilità | Specifiche delle evidenze comuni, legami con prescrizioni e criteri, regola di registrazione per esecuzione | Famiglia di evidenze richieste solo per determinati rami, rischi o impedimenti | — |
| 10 Impedimenti ed eccezioni | Blocco, escalation e ripresa con richiamo al Master, dichiarazione di derogabilità | Impedimenti specifici se richiedono una gestione locale. Regole locali per le deroghe ammesse | Esempi esplicativi |
| 11 Revisione e approvazione | Riferimenti e responsabilità per la revisione del documento, mantenimento e decisione | Riferimento alla revisione o decisione quando disponibile | Note per i revisori |
| 12 Storico delle modifiche | Riga per l’edizione proposta e per le edizioni precedenti | Decisioni e altri riscontri disponibili, edizione sostituita, impatti, ID ritirati, adozione, migrazione e deprecazione, secondo PS-09 | Note editoriali |

Per un **campo C esplicito**, l’autore MUST compilare il dato o indicare `Non applicabile — motivo` nel campo. Se il campo raggruppa più condizioni, l’autore MUST dare conto delle parti attive e di quelle inattive. L’autore MAY usare una sola motivazione quando copre tutte le parti citate.

Per ciascuna **famiglia C ripetibile** nelle sezioni 04, 07 e 09 l’autore MUST inserire le voci C previste oppure, se la famiglia è vuota, una sola dichiarazione `Non applicabile — motivo` sotto la tabella della famiglia, con la relativa etichetta del template. Una voce C MUST riportare una condizione osservabile o il riferimento univoco a una condizione osservabile già definita. Una voce prevista nella definizione del protocollo MUST essere presente anche quando in una singola esecuzione la sua condizione è falsa. L’inapplicabilità in esecuzione si registra secondo PS-07. Il silenzio, una cella vuota e una condizione indeterminabile non dimostrano l’inapplicabilità.

L’autore MAY mantenere tabelle brevi o usare elenchi equivalenti, conservando i campi richiesti, i riferimenti e le dodici sezioni. L’autore MAY aggiungere spiegazioni o esempi riconoscibili nella sezione pertinente. L’autore MAY usare un riferimento univoco alla fonte quando lo stesso dato serve in più campi.

## PS-03 — Identità, versioni e riferimenti

Il Project Owner MUST assegnare un identificativo univoco e una titolarità secondo MP-01.2. L’identificativo ha prefisso `P` e numero decimale con almeno due cifre. Da zero a nove si scrive `P00`–`P09`, poi `P10` e così via, fino a `P99`, `P100` e oltre. `P00` è riservato al mandato WP-007. L’autore MUST salvare il protocollo come `protocols/Pnn-slug.md`, con uno slug descrittivo ASCII in minuscolo, in cui le parole sono separate da trattini. Il titolo e l’ID nel file MUST corrispondere ai metadati. La titolarità identifica il ruolo o l’autorità assegnata, con riferimento al record di assegnazione.

L’autore MUST attribuire a ogni prescrizione locale un ID `Pnn.n` con suffisso intero positivo, univoco nel protocollo, e pubblicarla sotto un titolo di livello 3 `Pnn.n — Titolo breve` nella sezione pertinente. Un ID identifica la stessa regola nel tempo. Un chiarimento o una modifica che conserva la stessa regola conserva l’ID, con la versione che distingue il testo. Per una regola nuova o sostitutiva l’autore MUST usare un suffisso successivo al più alto già assegnato e conservare il riferimento alle regole ritirate nello storico. L’autore MUST NOT riutilizzare ID ritirati. Le prescrizioni applicabili richiamate da altre fonti conservano l’ID originario. Ogni richiamo normativo MUST identificare la fonte, l’edizione determinabile nella baseline e la clausola pertinente, usando un collegamento quando il documento è raggiungibile.

La versione ha forma `MAJOR.MINOR.PATCH` con interi decimali senza zeri iniziali. La prima edizione usa `0.1.0`. La classificazione segue MP-11.1. Per un cambio editoriale l’autore MUST incrementare PATCH. Per un cambio normativo compatibile MUST incrementare MINOR e azzerare PATCH. Per un cambio incompatibile MUST incrementare MAJOR e azzerare MINOR e PATCH. Un cambio normativo compatibile preserva la validità dei percorsi, degli input, dei risultati e delle evidenze ammessi prima, alle condizioni precedenti. Quando una precedente applicazione valida richiede nuove condizioni o cambia esito con la nuova edizione, il cambio è incompatibile. In caso di incertezza si applica MP-11.1.

L’autore MUST identificare nei metadati ID, titolo, edizione, stato redazionale, titolarità, versione dello standard applicato ed edizioni delle fonti normative applicabili. L’autore MAY risolvere le singole edizioni tramite una baseline versionata se consente di ricostruirle univocamente. Gli stati redazionali del documento sono `Bozza`, `Per revisione`, `Approvato` e `Deprecato`. Per ogni proposta l’autore MUST indicare il riferimento immutabile o il numero univoco di revisione. Il titolare MUST collegare i riscontri di approvazione, adozione o deprecazione alla versione cui si riferiscono quando le decisioni sono disponibili. Il riferimento MAY essere mantenuto nel registro di adozione e decisione, così da conservare il testo valutato. Le edizioni approvate e le decisioni rimangono ricostruibili secondo MP-11. Identificativi e stati redazionali hanno funzione documentale.

## PS-04 — Obiettivo, avvio e input

L’autore MUST definire il risultato atteso e i soggetti, gli oggetti e le condizioni per cui il protocollo si applica, con esclusioni o limiti espliciti. L’autore MUST indicare condizioni di ingresso verificabili prima dell’esecuzione, con ruolo responsabile del controllo e riscontro richiesto. Per il contesto di avvio si applica MP-04.1. I prerequisiti locali sono condizioni che devono già valere. Le dipendenze sono fonti, risorse, processi o output altrui necessari al protocollo. Per ciascuna dipendenza locale l’autore MUST indicare la fonte o il fornitore identificabile, la versione o condizione di disponibilità applicabile, il ramo interessato e il ruolo che la verifica.

Per ciascun input l’autore MUST indicare ID locale `IN-nn`, nome, categoria O/C/F con condizione per C, provenienza, contenuto minimo o formato, e criterio di validità con ruolo che lo verifica. Per O e C attivo, l’autore MUST collegare il controllo d’ingresso pertinente. Un input F è di supporto e resta facoltativo durante ogni esecuzione.

## PS-05 — Ruoli e procedura

L’autore MUST assegnare un ruolo a ogni azione prescritta, controllo e decisione locale, compresi avvio, attribuzione delle evidenze, avanzamento e gestione degli impedimenti. I ruoli locali MUST avere ambito e responsabilità espliciti. La designazione delle persone o degli agenti di una specifica esecuzione avviene mediante il mandato o la fonte di assegnazione, secondo MP-02, MP-04.1 e MP-10.2. Quando una revisione o un’approvazione è richiesta, il protocollo MUST identificare il relativo oggetto e il riferimento alla decisione richiesta.

L’autore MUST descrivere una sequenza applicabile a partire dall’ingresso, collegando le azioni prescritte a input, decisioni e output pertinenti. Quando ci sono alternative, l’autore MUST identificare condizione osservabile di scelta, chi la verifica e dove ciascun ramo prosegue o termina. L’autore MUST distinguere istruzioni normative, definizioni operative ed esempi secondo MP-03.

## PS-06 — Output, uscita e accettazione

Per ciascun output l’autore MUST indicare ID locale `OUT-nn`, nome, categoria O/C/F con condizione per C, ruolo che lo produce, contenuto minimo, modalità di identificazione dell’artefatto o dell’esito, e destinatario o destinazione. Gli output inclusi in più rami MAY avere una sola definizione con le rispettive condizioni.

Per ogni conclusione prevista l’autore MUST esplicitare condizioni di uscita, output richiesti, criteri applicabili, eventuali decisioni e ruolo che accerta e registra l’esito. L’autore MUST subordinare l’uscita positiva agli esiti adeguati per il passaggio, alla risoluzione dei blocchi e alle decisioni richieste secondo MP-04.3 e MP-05. Per controlli coperti da una risoluzione eccezionale si applicano MP-05.2 e MP-09.2. Una chiusura mediante annullamento o rifiuto segue MP-04.3. L’autore MUST descrivere eventuali limiti locali di chiusura.

Per ogni criterio di accettazione l’autore MUST indicare ID locale `CA-nn`, condizione di applicabilità, oggetto e versione da osservare, metodo o confronto, esito atteso osservabile, ruolo che verifica ed evidenza richiesta. Una valutazione qualitativa è verificabile se descrive caratteristiche osservabili e regola di giudizio. Le verifiche, la revisione e la decisione di approvazione hanno le funzioni distinte di MP-04–MP-05.

## PS-07 — Evidenze e tracciabilità

L’autore MUST definire quali evidenze servono per ciascun criterio e in quali condizioni. Ogni specifica di evidenza MUST indicare ID locale `EV-nn`, tipo secondo MP-06.1, categoria O o C, condizione per C, esito o controllo documentato, contenuto minimo, produttore e luogo o modalità di reperimento. Il protocollo MUST indicare come registrare, per un’esecuzione, versione effettivamente valutata, metodo, risultato osservato, limiti significativi e riferimento al riscontro secondo MP-06.2. Un risultato atteso o uno schema da compilare descrive l’evidenza richiesta. Il riscontro dell’esecuzione documenta quella effettivamente acquisita.

L’autore MUST rendere navigabile il collegamento da ogni prescrizione locale applicabile al criterio o alla modalità di verifica e alle evidenze richieste, e da ciascun criterio alle prescrizioni corrispondenti. Una stessa riga MAY coprire più clausole quando il controllo le distingue quanto basta per attribuire l’esito. Per un divieto, la verifica riguarda l’osservanza del divieto. Per una raccomandazione, riguarda la condotta prevista o il trattamento dello scostamento secondo MP-03. Per una facoltà, riguarda le sue condizioni quando esercitata. L’autore MUST indicare come registrare il fatto osservato che rende inattivo un ramo o riscontro C nell’esecuzione. Il responsabile della registrazione MAY riferire più voci allo stesso fatto osservato quando è identificabile a quali voci si applica. L’assenza di un riscontro in un ramo applicabile rimane un risultato mancante secondo MP-06.2. Gli ID locali IN, OUT, CA ed EV usano un numero positivo con almeno due cifre, unico per il relativo prefisso nello stesso protocollo.

## PS-08 — Impedimenti ed eccezioni

L’autore MUST indicare chi riceve le segnalazioni, chi gestisce il perimetro bloccato, dove sono registrati impedimento e ripresa e quali riscontri locali servono per applicare MP-09. Un impedimento richiede gestione specifica quando il protocollo stabilisce un accertamento, un intervento o un prerequisito di ripresa ulteriore rispetto alla gestione generale di MP-09. Per quel caso l’autore MUST specificare il fatto osservabile, il perimetro bloccato, il responsabile e la condizione documentata di ripresa, anche tramite riferimenti alle sezioni operative e ai riscontri. Per i conflitti di fonte si applica MP-01.3. L’autore MUST dichiarare se esistono prescrizioni locali derogabili secondo la fonte competente. Per ciascuna deroga ammissibile, l’autore MUST identificare la clausola locale, la base di ammissibilità, il campo, le condizioni e gli eventuali riscontri compensativi da verificare. L’ammissibilità nel protocollo è un presupposto per la valutazione dell’eccezione. Autorizzazione preventiva, rischio residuo, validità e decisione per il singolo caso seguono MP-08, MP-09.2 e MP-10.2.

## PS-09 — Revisione, approvazione e storico

L’autore MUST identificare nell’edizione il titolare, il perimetro sottoposto a revisione, le responsabilità per verifica strutturale, revisione e approvazione e il luogo o riferimento dei verbali e delle decisioni. La verifica strutturale e la revisione del testo sono prerequisiti per la decisione di approvazione dell’edizione. Prima della revisione, il responsabile della verifica strutturale MUST applicare PS-01–PS-09 e le fonti pertinenti alla versione sottoposta a giudizio e registrare gli esiti. Il Reviewer MUST esaminare il testo e i riscontri della verifica strutturale per quella versione. Le decisioni e l’indipendenza seguono MP-02, MP-04, MP-05 e MP-10.2. L’autore MUST distinguere la revisione del documento dai controlli e dalle decisioni su un’esecuzione. L’efficacia normativa di un protocollo dipende da approvazione e applicabilità nella baseline secondo MP-01, MP-07 e MP-11.

Per ogni edizione l’autore MUST mantenere nello storico la versione, data, classificazione o prima edizione, sintesi e clausole coinvolte. L’autore MUST collegare gli atti di revisione, approvazione e adozione disponibili. Per un aggiornamento rispetto a una precedente edizione, l’autore MUST identificare l’edizione sostituita e l’impatto sui protocolli subordinati e sulle baseline, collegare eventuali ID ritirati e documentare gli atti di migrazione o deprecazione quando previsti secondo MP-07 e MP-11. La [checklist](COMPILAZIONE-E-VALIDAZIONE.md) guida il riesame della struttura e il [rapporto WP-003-R1](../reports/REPORT-003-R1-PROTOCOL-STANDARD-REFINEMENT.md) documenta i riscontri del candidato.

## Interfacce documentali per i mandati successivi

Le condizioni di ingresso e uscita offrono al lifecycle gli oggetti e le decisioni da identificare. I criteri e gli esiti forniscono i punti di integrazione per i controlli di qualità. I riferimenti tra versione, clausola, criterio e riscontro danno al sistema di evidenze e tracciabilità unità riconoscibili. P00 può usare la convenzione di identificazione e il template quando il rispettivo mandato sarà autorizzato.
