# Catalogo degli stati

Le colonne «Consentito» e «Vietato» si leggono insieme alle autorizzazioni e alle guardie. Durante un impedimento le sole attività correttive ammesse seguono LC-06. La colonna «Raggiungibili» include le transizioni dirette, comprese quelle che conservano la fase. L’assenza di una destinazione in tabella indica uno stato terminale. [Norma](LIFECYCLE.md) · [Transizioni](TRANSIZIONI.md) · [Matrice](MATRICE-TRANSIZIONI.md)

## Ruoli nel modello

| Sigla | Attore e competenza |
| --- | --- |
| PO | Project Owner o delegato umano esplicitamente competente per l’atto. Il rischio a carico del progetto segue MP-08.2 |
| AV | Responsabile dell’avvio designato secondo MP-04.1 |
| RA | Responsabile dell’avanzamento o registrazione nel perimetro assegnato. Verifica le guardie. La sua designazione non conferisce approvazione |
| IE | Implementation Engineer assegnato |
| RV | Reviewer idoneo per oggetto, versione, evidenze e giudizio secondo MP-02.2 |
| AP | Approver umano competente e indipendente secondo MP-02.2 e MP-10.2. La competenza e i limiti della delega si accertano per ciascun atto |
| RI | Soggetto che osserva la causa e la segnala secondo MP-09.1 |

## Stati effettivi

| ID | Stato | Ingresso | Consentito | Vietato | Ruoli | Evidenze | Permanenza | Uscita | Raggiungibili | Terminale |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M0 | Proposto | TM00, proposta identificata | Istruire confini, validità richiesta e deleghe | Usare la proposta per avviare lavoro | PO e contributori autorizzati | Proposta con ID e perimetro | Fino a decisione del PO | Concessione o ritiro/rifiuto | M1,M3 | No |
| M1 | Concesso | TM01 o TM03, atto efficace | Usare il mandato nel solo perimetro e periodo validi, se lo stato operativo lo consente | Usarlo fuori perimetro, durante restrizioni applicabili o oltre scadenza | PO per il mandato e soggetti delegati per le attività | Atto umano, limiti, deleghe e validità | Finché efficace e non sospeso. Oltre scadenza AUT è falso anche prima della registrazione di cessazione | Sospensione, cessazione o scadenza accertata | M2,M3 | No |
| M2 | Sospeso | TM02, atto con effetti restrittivi | Registrare atti e, se espressamente lasciato praticabile, svolgere le sole attività coperte da un’autorizzazione valida distinta | Usare il mandato sospeso come base per l’avanzamento o la correzione | PO per decisioni, RA per fermo e perimetro | Atto di sospensione, oggetto, ampiezza e decorrenza | Finché resta efficace la sospensione | Riattivazione esplicita nello stesso mandato valido oppure cessazione/scadenza | M1,M3 | No |
| M3 | Cessato | TM04, TM05 o TM06 | Consultare l’atto e conservare la storia | Usare o riattivare l’ID cessato | PO e custodi della registrazione | Motivo, atto o scadenza accertata | Permanente per lo stesso ID | Un eventuale nuovo mandato ha un ID distinto | — | Sì |
| E0 | Preparazione | TE00, ID e responsabilità identificati | Istruire proposta e dati d’ingresso. Collegare mandato valido. Registrare rinunce e fatti | Iniziare operazioni sul prodotto prima di TE01 | AV, RA e PO per i rispettivi atti | Identità, perimetro, designazione di avvio | Finché ingresso o autorizzazione sono insufficienti oppure l’avvio non è stato deciso | Avvio oppure annullamento. Collegamento e ripresa mantengono la fase | E0,E1,E5 | No |
| E1 | Esecuzione | TE01 o rientro TE06/TE15 | Svolgere le attività del protocollo e preparare la consegna entro AUT e LIB. Se sospesa, solo operazioni correttive ammesse da COR | Saltare verifica o ampliare mandato e versioni fissate | IE e ruoli locali, RA per il passaggio | Ingresso autorizzato o motivo di rientro, riferimenti della versione | Finché manca consegna eseguita o passaggio ammesso | Consegna a verifica, rientro interno o annullamento. Collegamento e ripresa mantengono la fase | E1,E2,E5 | No |
| E2 | Verifica | TE02, consegna identificata e fatto eseguito registrato | Compiere e registrare verifiche applicabili. Se sospesa, analisi, correzione e controlli ammessi da COR | Inoltrare con esito richiesto fallito, mancante, invalido o ignoto, salvo risoluzione eccezionale valida | IE o verificatori delegati e RA | Versione, criteri, metodo, esiti e limiti | Finché verifiche, autorità o applicabilità del percorso sono insufficienti | Invio a revisione o decisione, preparazione della chiusura, rientro o annullamento | E1,E2,E3,E4,E5 | No |
| E3 | Revisione | TE03, verifica adeguata e revisione richiesta | Valutare l’oggetto e documentare giudizi. Conservare rilievi e preparare un rientro | Attribuire approvazione al giudizio di revisione o procedere senza esito adeguato | RV indipendente, RA per i passaggi | Oggetto, provenienza, delega, esiti di verifica e giudizio | Finché manca una revisione adeguata, oppure un esito richiede correzioni | Invio all’Approver, preparazione della chiusura, rientro o annullamento | E1,E3,E4,E5 | No |
| E4 | Decisione | TE04 o TE07, approvazione richiesta | Decidere entro delega e sul perimetro identificato. Registrare rinvio o rifiuto con motivo | Accettare con un soggetto AI, con giudizio improprio o con guardie di passaggio non dimostrate | AP umano indipendente, RA per ricezione e avanzamento | Versione, verifiche, revisione richiesta, rischio, delega e decisione | Finché la decisione manca o è rinviata | Decisione favorevole o rifiuto, rientro su mutamento, oppure annullamento | E1,E4,E5 | No |
| E5 | Chiusura | TE05, TE08, TE09, TE11 o TE14, intento dichiarato | Registrare e ricontrollare dati della conclusione. Trattare un mutamento prima della chiusura positiva | Dichiarare successo in assenza di condizioni correnti. Riprendere il lavoro con esito negativo già disposto | RA per chiusura, PO per annullamento, AP per l’atto di rifiuto in E4 | Intento, versione, prove o atto umano e problemi residui | Finché la registrazione di esito non è ammessa | Conclusione positiva o negativa, rientro se intento non negativo, oppure annullamento ammissibile | E1,E5,E6 | No |
| E6 | Conclusa | TE12 o TE13, esito POSITIVO, RIFIUTATO o ANNULLATO registrato | Consultare e aggiungere riferimenti storici identificati | Riaprire l’istanza o usare la conclusione per autorizzare altro lavoro | RA e custodi della registrazione | Atto finale con causa, perimetro, versioni, decisioni e pendenze | Permanente per l’ID di esecuzione | Nuova esecuzione con identità e avvio propri se autorizzata | — | Sì |
| I0 | Aperto | TI01, causa e impatto registrati | Delimitare, analizzare e aggiornare la causa. Correggere soltanto nel perimetro già autorizzato | Trattare una causa ignota, parzialmente risolta o derogata senza titolo come risolta | RI, IE nei limiti autorizzati, RA per risoluzione e perimetro | Identità, riscontro iniziale, perimetro e stato delle prove | Finché manca risoluzione documentata | TI02 o TI03. TI04 aggiorna il record mantenendolo aperto | I0,I1 | No |
| I1 | Risolto | TI02 o TI03, risoluzione relativa alla causa e al perimetro | Consultare la storia e usare il riscontro entro validità. Registrare una nuova causa collegata se ricorre | Convertire retroattivamente un esito negativo o dedurne una ripresa automatica | RA e custodi della registrazione | Fondamento ordinario o eccezionale, esito, versione e condizioni | Permanente come esito storico per questa occorrenza | Una ricorrenza apre una nuova istanza I | — | Sì |

## Condizioni del mandato e del lavoro

| Condizione richiesta | Rappresentazione |
| --- | --- |
| Pianificazione, attesa di autorizzazione, autorizzazione | Preparazione E0 e proposta M0 sono indipendenti. TM01 è la concessione esplicita. M1 efficace soddisfa la parte di mandato di AUT |
| Preparazione e prontezza | E0 è una fase. La prontezza deriva dalla verifica delle guardie di TE01 |
| Esecuzione e verifica | E1 ed E2 rappresentano attività prevalenti. Un riscontro di verifica può essere raccolto anche in correzione autorizzata |
| Attesa di revisione e revisione | E3 comprende presa in carico e attività del Reviewer. L’invio, la presa in carico e il giudizio hanno atti distinti |
| Correzioni richieste | Giudizio registrato di RV. TE06 è il rientro operativo autorizzato |
| Attesa di approvazione e approvazione | E4 è una fase che può restare in attesa. L’approvazione è l’atto di AP in TE09. Il rinvio resta in E4 |
| Blocco e sospensione | I0 è lo stato della singola causa. M2 è la sospensione del mandato. La restrizione risultante è indipendente dalla fase E |
| Completamento, rifiuto e annullamento | E5 raccoglie l’intento di chiusura. E6 è terminale e conserva uno degli esiti POSITIVO, RIFIUTATO o ANNULLATO |
