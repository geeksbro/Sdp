# Standard di definizione e registrazione

Una definizione descrive il controllo ripetibile. Un GR registra ciò che è avvenuto in una singola valutazione. I [template di definizione](DEFINITION-TEMPLATE.md) e [di esecuzione](EXECUTION-TEMPLATE.md) contengono i campi rispettivi. Un documento illustrativo può collocarli consecutivamente con identificativi distinti. [Norma](QUALITY-GATE-SYSTEM.md)

Il titolare della fonte competente MUST assegnare un ID G-nnn univoco, con almeno tre cifre decimali, e una denominazione. La versione segue la convenzione di PS-03, con impatti e compatibilità secondo MP-07 e MP-11. L’autore MUST conservare gli ID CHK-nn delle regole mantenute e MUST NOT riutilizzare ID ritirati. CHK è locale all’edizione del gate, mentre l’ID del criterio resta quello della fonte. Chi registra MUST identificare univocamente il GR e le sue eventuali rettifiche correlate, senza sovrascrivere i riscontri precedenti.

## Sezioni canoniche

Ogni sezione **O** è obbligatoria. I dati **C** sono richiesti quando la condizione indicata vale. L’autore MUST compilare ciascun campo C attivo o motivare la sua inapplicabilità nel relativo blocco. I dati **F** possono essere omessi. Il template conserva le sezioni anche quando un dato C è inattivo.

| Sezione di definizione | O | C | F |
| --- | --- | --- | --- |
| D1 Identità e fonte | G, titolo, edizione, stato, titolare, fonti, obiettivo | Sostituzione o decisioni disponibili | Sintesi |
| D2 Perimetro e prerequisiti | Oggetto e regola di selezione della versione, ambito, condizione di applicabilità, ingresso, dipendenze e fonte del passaggio | Vincoli o dati specifici di ramo | Esempi di ingresso |
| D3 Controlli | CHK, criterio, categoria, condizione, metodo, atteso, prova minima, verificatore e requisiti d’indipendenza | Metodo equivalente o campione se ammessi e giustificati | Prove integrative |
| D4 Aggregazione e passaggio | Matrice AG, guardie, condizioni bloccanti, dichiarazione di derogabilità | Regime delle eccezioni ammesse con fonte e ambito | Riferimenti esplicativi |
| D5 Rivalutazione e storico | Trigger, responsabilità, criteri di riuso, prima edizione o cronologia | Edizione sostituita, impatti, migrazione, decisioni efficaci | Note editoriali |

| Sezione di esecuzione | O | C | F |
| --- | --- | --- | --- |
| E1 Identità e quadro | GR, fonte/edizione del gate, data o ordine, esecuzione, oggetto e versione, baseline, mandato, transizione e guardia, attori e deleghe | Riferimento al GR rettificato | Etichette di ricerca |
| E2 Applicabilità e ingresso | Fonte e fatti osservati, esito di applicabilità, prerequisiti, insieme dei requisiti | Rami attivi o fattori ignoti con riscontri | Contesto informativo |
| E3 Risultati dei controlli | CHK, applicabilità, storico, validità, prova, contributo, autorità e limiti | Osservato e metodo se eseguito, dati di riuso se invocato, motivazione di esclusione o mancanza | Riscontri ulteriori |
| E4 Trattamenti eccezionali | Regime e sintesi del trattamento | Atti e copertura QG-04 quando invocati, limiti, atti respinti o scaduti | Note di contesto |
| E5 Aggregato e interfaccia | Gate Result, riga AG, contributi e cause, guardia e limiti, riferimenti a restrizioni | Provvedimenti e nuovi controlli quando dovuti | Metriche descrittive non vincolanti |
| E6 Registrazione e storia | Attore, provenienza, ordine, legami e stato della valutazione | Rinvii a revisione, approvazione e passaggio se intervenuti | Commenti di lettura |

I controlli elencati nella definizione sono tutti richiesti quando le rispettive condizioni sono vere. Le categorie del catalogo sono selezionate secondo QG-06. Osservazioni facoltative sono registrabili separatamente e le eventuali non conformità osservate seguono MP-09. L’applicabilità di ciascun controllo MUST avere un fondamento risolvibile e percorribile verso il criterio. Nessun criterio può essere modificato implicitamente dal metodo di verifica.

## Checklist di conformità

| ID | Verifica da ripetere | Criterio di accettazione |
| --- | --- | --- |
| QV01 | Confrontare definizione con D1–D5 | Identità, titolarità, edizioni, sezioni O e condizioni C risolvibili |
| QV02 | Seguire ID di controllo e criterio verso la fonte | Ogni CHK è univoco nel gate e il criterio resta identificabile nella fonte |
| QV03 | Applicare prerequisiti, versione e selezione all’oggetto | Fonte riconoscibile, dati e partecipanti adeguati al perimetro, condizioni valutabili |
| QV04 | Percorrere atteso, metodo e riscontro minimo | Confronto replicabile e prove richieste definite prima della registrazione dell’esito |
| QV05 | Verificare responsabilità e rischio | Ruoli e deleghe determinabili, profondità proporzionata, vincoli di indipendenza tracciati |
| QV06 | Confrontare aggregazione, scadenza e passaggio | Matrice AG e guardie richiamate, condizioni di blocco e derogabilità esplicite |
| QV07 | Confrontare esecuzione con E1–E6 | GR, versione, attori, insieme dei requisiti e riferimenti alle prove correnti |
| QV08 | Distinguere applicabilità, storico, validità e contributo | Ogni esclusione motivata, ogni esito non utilizzabile classificato senza perdere la storia |
| QV09 | Verificare prova e provenienza di ciascun PASS | Riscontri diversi da una mera dichiarazione, pertinenti al metodo e alla versione |
| QV10 | Ricalcolare il Gate Result | Intero insieme, prima riga AG applicabile e contributi coerenti |
| QV11 | Ricostruire la copertura eccezionale | Atti preventivi, rischio, compensazioni, risoluzione, accettazione e validità, anche con NAPR |
| QV12 | Verificare riuso, versione e regressioni | Assenza d’impatto dimostrata o nuovo controllo. Esiti precedenti conservati |
| QV13 | Verificare effetti su guardie e decisioni | Gate e valore della guardia collegati. Atti, AUT, LIB e decisione del lifecycle restano autonomi |
| QV14 | Controllare provenienza, residui e rinvii | Registro ripetibile, limiti espliciti, passaggio e decisioni associati quando disponibili |

Per ripeterla, verificare una singola coppia gate–GR sulla versione indicata, procedere da QV01 a QV14 e conservare il punto di riscontro, atteso, osservato e limite. I campi condizionali inattivi sono valutati per la motivazione. [Esempio semplice](examples/G-901-DOSSIER.md) · [Esempio complesso](examples/G-902-ARCHIVIO.md)
