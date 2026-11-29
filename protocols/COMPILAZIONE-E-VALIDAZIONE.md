# Compilazione e validazione di un protocollo SDP

Usa il [Protocol Standard](PROTOCOL-STANDARD.md) come fonte dei requisiti. Parti dal [template Markdown](PROTOCOL-TEMPLATE.md). Confronta [P90](examples/P90-dossier-documentale.md) per una compilazione minima, [P91](examples/P91-verifica-pacchetto.md) per una procedura a rami e i [casi di validazione](examples/CASI-NON-CONFORMI.md) per riesaminare gli errori e le condizioni al confine.

## Compila

1. **Identifica la fonte.** Recupera ID, titolarità, mandato di redazione e baseline. Registra edizione e revisione del candidato. Nella revisione di un documento esistente, confronta la versione approvata e classifica gli effetti prima di assegnare il nuovo numero secondo PS-03. Se mancano un’assegnazione o una fonte applicabile, registra il dato mancante e mantieni la bozza in lavorazione.
2. **Descrivi l’applicazione.** Compila obiettivo, applicabilità, esclusioni, condizioni di ingresso e input. Abbina a ciascuna condizione un fatto verificabile e un ruolo. Per ogni dipendenza, identifica chi la fornisce, quando serve e come si riconosce che è disponibile. Assegna compiti e giudizi ai ruoli previsti dal mandato. In un’attività semplice, il mandato stesso può essere un input e una voce registrata può essere l’output.
3. **Scrivi procedura e uscite.** Per ogni passo indica l’azione, il ruolo e il risultato. Assegna l’ID della clausola e la parola chiave coerente con MP-03. Per ogni ramo, parti dal fatto che lo attiva e seguilo fino a un’altra clausola o a una conclusione definita. Per ciascuna uscita elenca output, criteri e decisioni. Fai riferimento alle clausole del Master Protocol per le regole generali.
4. **Rendi ripetibili i controlli.** Per ciascun criterio scrivi l’oggetto e come si identifica la versione, il metodo, cosa osservare, chi verifica e quale riscontro resta. Compila le due tabelle delle evidenze e dei collegamenti. Segui ogni clausola locale fino al controllo e alla prova e poi ogni criterio a ritroso. Indica dove registrare gli esiti effettivi per esecuzione, compresi i rami non applicabili.
5. **Completa gestione e storico.** Registra dove confluiscono impedimenti, evidenze di ripresa e decisioni. Se una regola locale è derogabile, identifica la clausola che lo prevede e le condizioni ammesse per sottoporre un caso all’Approver. Chiudi con il perimetro della revisione documentale e la riga di storico. Per una prima edizione usa la classificazione `Prima edizione`.
6. **Ripulisci e riesamina.** Sostituisci tutti i segnaposto e togli le marcature di compilazione. Compila ogni campo C esplicito o motiva le sue parti inattive. Nelle sezioni 04, 07 e 09 compila le voci C con condizioni verificabili. Se una famiglia è vuota, usa una sola nota motivata sotto la sua tabella, mantenendo l’etichetta del template. Ometti i campi F assenti. Mantieni i dodici titoli canonici e registra gli esiti di V01–V16 sulla versione da consegnare al Reviewer.

## Checklist di validazione strutturale

Identifica il protocollo con ID, edizione, revisione e baseline. Per ogni controllo registra clausola, metodo, posizione del riscontro, atteso, osservato, esito, motivi di inapplicabilità e limiti o rilievi. Valuta le parti applicabili anche se una sottocondizione è inattiva. Usa il fatto osservato o un riferimento univoco per motivare un ramo inattivo in un’esecuzione. Se la condizione è indeterminabile, registra il dato mancante come rilievo. In presenza di un difetto o di un riscontro mancante limita la conclusione al perimetro effettivamente verificato secondo MP-12. Revisione, approvazione e adozione seguono il Master Protocol.

| ID | Controllo e riscontro richiesto | Clausola |
| --- | --- | --- |
| V01 | Titolo H1 conforme e 12 H2 canonici in ordine. Campi O compilati, campi C espliciti compilati o motivati. Per 04, 07 e 09, almeno una voce O per tabella e voci C con condizione determinabile oppure nota di famiglia vuota. L’assenza di F è ammessa. Segnaposto assenti. | PS-02 |
| V02 | ID, nome del file, titolo, edizione, stato, titolarità, assegnazione e fonti corrispondono. La revisione rende la proposta individuabile. Decisione ed efficacia sono riferite quando disponibili. | PS-03 |
| V03 | Ogni prescrizione locale ha un ID unico e stabile, un soggetto, una parola chiave MP-03, una condotta e condizioni interpretabili. Le descrizioni e gli esempi sono riconoscibili. | PS-01, PS-03, PS-05 |
| V04 | Storico e numero di versione corrispondono alla classe di modifica. Confronto con l’edizione precedente quando esiste. Impatti, clausole ritirate e migrazione sono rintracciabili quando pertinenti. | PS-03, PS-09 |
| V05 | Obiettivo, soggetti, oggetti, condizioni ed esclusioni consentono di decidere se il protocollo si applica a un caso. | PS-04 |
| V06 | Prerequisiti e dipendenze dichiarati quando necessari, con origine, disponibilità o versione, ramo, verifica e ruolo. L’ingresso ha riscontri osservabili. | PS-04 |
| V07 | Input con ID, categoria, fonte, contenuto, validità e ruolo di verifica. Ogni C definito ha condizione e controllo d’ingresso, anche se inattivo in un’esecuzione. | PS-02, PS-04 |
| V08 | Ogni azione, controllo, registrazione e giudizio ha un ruolo dichiarato e un riferimento di assegnazione. I giudizi identificano l’oggetto. | PS-05, PS-09 |
| V09 | Procedura applicabile dall’ingresso fino a una conclusione. Ciascun ramo ha condizione osservabile, ruolo di scelta e destinazione. | PS-05 |
| V10 | Ogni output ha ID, categoria, produttore, contenuto, identificazione e destinazione. Se C, è indicato il fatto o il ramo osservabile che lo richiede. | PS-02, PS-06 |
| V11 | Ogni conclusione collega condizioni, output, criteri, eventuali decisioni e chi registra. L’uscita positiva tiene conto di blocchi e decisioni richieste. | PS-06 |
| V12 | Per ogni criterio si possono individuare versione, metodo, esito osservabile, verificatore e prova. Due lettori possono risalire alla stessa regola di giudizio applicandola al medesimo riscontro. | PS-06 |
| V13 | Ogni evidenza ha tipo, categoria, condizione se C, contenuto, controllo, produttore e luogo di reperimento. Per ogni clausola e criterio si seguono i rimandi alle evidenze, al metodo e all’esito. In esecuzione, un fatto osservato distingue una voce C inattiva da un riscontro richiesto ma mancante. | PS-02, PS-07 |
| V14 | Impedimenti e ripresa hanno destinatario, responsabile, luogo e riscontri. Impedimenti specifici e deroga locale sono compilati o motivati separatamente. Una deroga applicata è supportata dalle decisioni e dalle condizioni di MP-08 e MP-09.2. | PS-02, PS-08 |
| V15 | La sezione di revisione distingue il documento dall’esecuzione, identifica perimetro, manutenzione, responsabilità, luogo dei verbali e decisioni disponibili. | PS-09 |
| V16 | Le regole superiori sono richiamate con fonte, edizione e ID. Ogni regola locale è compatibile con i vincoli del Master Protocol e le fonti applicabili. | PS-01, PS-03 |

Per ripetere una verifica di redazione, usa una copia pulita del template e compila la stessa attività descritta nell’esempio. Confronta le dodici sezioni e i collegamenti tra clausole, criteri e riscontri. Per ripetere la verifica dei difetti, applica una sola modifica alla copia dell’esempio e cerca prima il controllo indicato, poi gli effetti sugli altri controlli.
