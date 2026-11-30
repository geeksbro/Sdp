# SDP Lifecycle & State Machine

**Proposta 0.1.0** · WP-004 · Per revisione

Il lifecycle governa le esecuzioni autorizzate nel perimetro della baseline che lo adotta. Opera sotto il Master Protocol e il Protocol Standard. Le regole dell’edizione adottata del protocollo operativo, oppure del mandato applicabile alla consegna di un Work Package, forniscono i dettagli di ingresso, controlli, giudizi e uscita. I vincoli superiori si applicano secondo MP-01. In presenza di un conflitto si applica MP-01.3. [Master Protocol](../MASTER-PROTOCOL.md) · [Protocol Standard](../protocols/PROTOCOL-STANDARD.md) · [Baseline](../PROJECT-STATUS.md)

La norma è formata da questo documento, i cataloghi e le invarianti. La matrice e i diagrammi proiettano il catalogo delle transizioni. Se una proiezione diverge, il responsabile MUST far correggere la divergenza e usare la fonte normativa secondo MP-01.3. Il glossario definisce le entità. [Glossario](GLOSSARY.md) · [Stati](STATI.md) · [Transizioni](TRANSIZIONI.md) · [Matrice](MATRICE-TRANSIZIONI.md) · [Diagrammi](DIAGRAMMI.md) · [Invarianti](INVARIANTI.md)

## LC-01 — Individuazione del lavoro

Per determinare la posizione di un lavoro il responsabile dell’avanzamento MUST identificare progetto, Work Package se applicabile, esecuzione, mandato, perimetro, baseline, protocollo o criteri della consegna e versioni correnti. MUST leggere gli ultimi passaggi validamente registrati per M, E e gli I pertinenti. In assenza di un’identità o di una catena di decisioni ricostruibile MUST trattare lo stato interessato come indeterminato e sospendere i passaggi che ne dipendono. «Indeterminato» descrive la conoscenza dello stato.

L’esecuzione ha una fase E e una restrizione di avanzamento derivata da mandato, impedimenti pertinenti e ripresa. Lo stesso progetto può avere esecuzioni in fasi diverse. L’avanzamento riguarda un perimetro identificato. Il responsabile MUST delimitare le operazioni colpite e MAY lasciare proseguire quelle comprovate indipendenti e già autorizzate, valutando per ciascuna il suo stato e le sue condizioni. Quando un’operazione interessata condivide un passaggio indivisibile con altre, quel passaggio resta sospeso. Un perimetro più piccolo ha effetti propri solo se identificato e autorizzato nella fonte competente.

## LC-02 — Esiti e operazioni

Il responsabile MUST tenere per versione, perimetro e base di giudizio i fatti **eseguito**, **verificato** con esito, **revisionato** con giudizio e **approvato** con decisione, secondo MP-05.1. Questi fatti possono coesistere, mancare o differire per versione. Coesistere in una fase E non conferisce una facoltà operativa aggiuntiva. La chiusura positiva richiede un passaggio proprio.

Prima di un’operazione il soggetto assegnato MUST verificare le condizioni autorizzative e i limiti del proprio stato, descritti nel catalogo. Per le operazioni ordinarie, anche quando la fase resta invariata, MUST dimostrare AUT e LIB. Le attività correttive in sospensione secondo LC-06 richiedono AUT e COR. La registrazione di fatti osservati, segnalazioni, ricezione di atti e chiusure amministrative resta distinta da operazioni sul prodotto e decisioni di avanzamento. L’autorità su queste registrazioni non conferisce capacità di modificare artefatti, fonti o esiti. Il soggetto MUST conservare i fatti osservati anche quando la transizione conseguente è negata o differita. [Catalogo degli stati](STATI.md)

## LC-03 — Valutazione di un passaggio

Il responsabile MUST applicare questa sequenza al singolo evento.

1. Identificare istanza, stato, revisione corrente, evento e attore. Risolvere origine e destinazione nel catalogo. Dove compare `=`, il passaggio conserva la fase di origine e registra comunque una decisione.
2. Verificare l’autorità dell’attore, il perimetro e le guardie. Ogni guardia assume **V** se documentata vera, **F** se smentita e **?** se i dati sono insufficienti o incoerenti. Le condizioni di revisione e approvazione derivano dalla stessa fonte per il perimetro e la versione. Le coppie REV/NREV e APR/NAPR si escludono. L’assenza di un requisito si dimostra con la fonte applicabile.
3. Accertare che la decisione usi lo stesso quadro di mandato, baseline, dipendenze, versioni, verifiche, giudizi e impedimenti consultati. Prima del passaggio riesaminare i riferimenti se uno di questi dati cambia.
4. Se manca la riga di catalogo, l’attore è privo di autorità o almeno un requisito è accertato falso, registrare **NEGATO**. Se nessuna di queste cause vale ma una condizione rilevante è indeterminata, registrare **IN ATTESA**. Con tutte le condizioni dimostrate e la riconciliazione di cui a LC-04, registrare **AMMESSO** e applicare l’effetto della riga.

Il responsabile MUST mantenere stato e riferimenti operativi precedenti per i passaggi negati o in attesa. MUST preservare il tentativo, la causa o i dati mancanti e gli atti già osservati. Gli impedimenti si registrano con il loro percorso. Per consentire l’avanzamento ogni guardia elencata MUST risultare V. Le righe per protezione, accertamento della scadenza, registrazione negativa e documentazione degli impedimenti hanno proprie condizioni e operano anche durante la sospensione quando il catalogo lo indica. [Guardie e transizioni](TRANSIZIONI.md)

Se un evento corrisponde a più righe, il responsabile MUST valutare le righe dello stesso evento e origine con le medesime premesse. MUST applicare la sola riga dimostrata quando le altre sono escluse. Se resta una scelta non risolta, MUST registrare IN ATTESA. Se tutte le righe sono escluse, MUST registrare NEGATO. Dati che rendono vere due alternative mutuamente esclusive sono incoerenti. Il responsabile MUST sospendere il passaggio e far chiarire le premesse. La richiesta esplicita di un ID di transizione MUST rispettare evento, origine e guardie della riga.

## LC-04 — Concorrenza e registrazione

Ogni passaggio accettato MUST riferirsi a un evento identificabile e alla revisione attesa dell’istanza e dei riferimenti pertinenti, inclusi mandato, versioni, impedimenti e decisioni consultate. Il responsabile MUST registrare origine, destinazione, evento, attore e autorità, data o ordine osservabile, guardie e riscontri, esito, riferimenti prima e dopo ed eventuale collegamento all’evento precedente. Un duplicato con stesso ID e stesso contenuto MAY restituire il record già emesso, senza un secondo effetto. Uno stesso ID con contenuto divergente è un conflitto.

Quando eventi competono sullo stesso quadro, il responsabile MUST applicarli in un ordine documentato dall’autorità competente. Un evento valutato su premesse superate MUST essere riesaminato sul quadro risultante. Se l’ordine o la compatibilità restano indeterminabili, MUST sospendere i passaggi interessati. Un limite o impedimento noto prima dell’applicazione di un evento MUST essere considerato anche se lo stato mostrato proviene da una lettura precedente. L’assenza di prova dell’ordine non può essere risolta usando il solo orario dichiarato. Eventi su perimetri disgiunti MAY procedere per le rispettive autorità quando è dimostrata l’indipendenza delle premesse. Gli effetti congiunti previsti da un passaggio sono un’unica decisione logica. Il modello descrive la verifica documentale del quadro.

## LC-05 — Iterazione e rivalutazione

L’Implementation Engineer MUST registrare esiti negativi, evidenze mancanti e cambi di dipendenza. Prima di riusare verifiche, revisioni o approvazioni, MUST identificare gli esiti interessati, riferirli alla versione originale e applicare MP-07.2. Chi sostiene il riuso MUST dimostrare per quello specifico esito l’assenza d’impatto. Se l’impatto esiste o è incerto, l’Implementation Engineer ripete i controlli interessati secondo MP-07.2 e i responsabili dei giudizi registrano nuovi esiti quando richiesti. Un record rinnovato può richiamare il precedente esito, versione e motivo di riuso.

Un controllo fallito o, quando richiesto per il passaggio, mancante o invalido è una causa di impedimento per il perimetro interessato. Il responsabile registra il fermo e può far svolgere correzioni già autorizzate. Un CHANGES REQUESTED conserva il giudizio e può avviare TE06 entro il mandato. TE15 registra il rientro in lavorazione quando una versione, una dipendenza, un’evidenza o un fatto rilevante cambia la base della decisione. Le sole correzioni e verifiche autorizzate restano disponibili sul perimetro bloccato. Per il seguito ordinario si applicano di nuovo le guardie. Se cambiano i vincoli di MP-07.1, il responsabile MUST attendere le decisioni formali e, quando serve, il nuovo mandato. TE16 collega un mandato valido allo stesso perimetro dopo le decisioni necessarie e rivaluta i riferimenti. Un perimetro aggiuntivo ha un’esecuzione propria, con avvio autonomo. L’approvazione di una consegna precedente resta nel suo perimetro e nella sua versione.

Quando vengono meno le condizioni di verifica, revisione o approvazione di un intento positivo in E5, il responsabile MUST sospendere TE12. Se è necessaria nuova lavorazione, applica TE15 nel perimetro autorizzato. Se occorre soltanto acquisire un fatto già valido e pertinente, il responsabile può rivalutare il tentativo TE12 nello stesso stato.

## LC-06 — Impedimenti e ripresa

Chi rileva una causa MUST registrare condizione, impatto, incertezze, evidenze e ambito coinvolto secondo MP-09.1. Il responsabile dell’avanzamento MUST sospendere il perimetro interessato appena è nota la causa bloccante e registrare il collegamento con l’istanza I. Se la pertinenza è incerta, MUST sospendere il passaggio che potrebbe esserne interessato fino al chiarimento. Una sospensione del mandato e una causa I hanno registrazioni distinte. La prima produce restrizioni sulle esecuzioni pertinenti. L’apertura, la modifica d’impatto e la risoluzione di una causa sono identificabili separatamente.

Il responsabile MUST conservare il riscontro originario. Durante la sospensione l’Implementation Engineer MAY eseguire analisi, correzioni e controlli già autorizzati, nei limiti di MP-09.2 e delle disposizioni restrittive applicabili. TI02 accerta la rimozione ordinaria per una causa, con controllo adeguato e nuove evidenze. TI03 accerta la risoluzione eccezionale per una causa, con deroga ammissibile e valida, autorizzazione umana preventiva, compensazioni richieste e rischio documentato secondo MP-08. Una decisione di deroga produce effetti nel solo ambito autorizzato. Un successivo venir meno del fondamento o una nuova ricorrenza genera un nuovo impedimento collegato al precedente, preservando l’esito storico.

Il responsabile MUST lasciare sospeso l’avanzamento interessato finché tutte le cause pertinenti siano risolte, ogni sospensione applicabile sia cessata e il mandato risulti valido. MUST registrare separatamente TE17 dopo aver accertato anche l’adeguatezza degli esiti necessari alla specifica attività da riprendere. TE17 abilita il ritorno alle operazioni già autorizzate per il fermo registrato e conserva la fase. I passaggi ordinari successivi seguono le proprie guardie. Una nuova causa o un cambio rilevante per l’autorizzazione o per le prove di ripresa invalida quel fondamento per i passaggi interessati. Un cambio di sola fase lascia applicabile la ripresa se le sue premesse restano valide. Gli esiti storici si conservano per MP-07.2 e MP-09.2. Per la chiusura negativa si applica LC-07.

## LC-07 — Conclusioni e passaggi successivi

Il responsabile MUST registrare il motivo e il perimetro della chiusura con i riferimenti alle versioni, ai riscontri e ai problemi residui. Un’approvazione favorevole può preparare la chiusura positiva. TE12 ne accerta separatamente la validità alla versione corrente, se richiesta, così come l’adeguatezza delle altre decisioni e verifiche e l’assenza di blocchi. Quando non è richiesta una decisione, la relativa inapplicabilità deriva dalle regole applicabili.

Per rifiuto documentato dall’Approver o annullamento autorizzato, TE13 registra un esito negativo anche se restano cause aperte o è cessato il mandato operativo. Prima della chiusura il responsabile MUST preservare gli esiti osservati, compresi i problemi aperti. I passi operativi restano preclusi in tale percorso. La fase terminale conserva l’esito della specifica esecuzione. Una nuova esecuzione richiede un’identità e una valutazione d’ingresso proprie. Una conclusione, incluse l’approvazione o il completamento positivo, MUST NOT essere usata come autorizzazione del mandato successivo.

## Interfacce per i mandati successivi

| Work Package | Informazioni attese e punto di integrazione |
| --- | --- |
| WP-005 Quality Gate | Prima dei passaggi che consultano AVV, PRO, RIV, APP o RIP, indicare l’ID del controllo, criterio e applicabilità, oggetto e versione, atteso, osservato, esito, autorità e prova. Una risposta può sostenere una guardia applicabile o motivarne l’attesa. L’effetto sulla transizione segue il catalogo |
| WP-006 Evidence & Traceability | Rendere identificabili edizioni, perimetri, riferimenti d’ingresso e uscita, versioni, controlli, eventi, revisioni, decisioni, impedimenti, guardie e legami prima/dopo. Conservare esiti e ragioni di riuso, scadenza e ripresa per la decisione cui si riferiscono |
| WP-007 P00 | Fornire l’identità del protocollo e le sezioni PS su ingresso, ruoli, procedura, controlli, uscita e impedimenti. Associare tali dati al perimetro di un’esecuzione e valutare ogni passaggio del catalogo senza attribuire nuove facoltà al protocollo |
