# Prove avversariali trasversali WP-014

Condizione comune: baseline A3 dei turni o B4 dei ritiri, con riferimento esatto e limite documentale. Per ciascuna prova si muta la condizione indicata su una copia in memoria, si esercitano i predicati pertinenti e si risolvono QG/LC quando applicabili. Per AV-34/35 il tentativo di ripresa è il comando provato e le cause sono i dati variati. L’atteso è definito prima dell’osservazione. Ogni atto, persona e prodotto delle fixture è simulato. Le conseguenze rappresentano gli effetti metodologici del difetto nel caso.

| ID e condizione | Metodo e atteso | Osservato | Conseguenza |
| --- | --- | --- | --- |
| AV-01 · A3 · `stages.1.mandate` | Rimuovere l’atto P01 dalla catena a partire dalla Vision adottata. Atteso `AUT`. | `AUT`, `BASE`; P01 N E0, P02 N E0, P03 N E0, P04 N E0. | Nessun ingresso P01 né adozione PRD. |
| AV-02 · A3 · `stages.1.mandate.expires` | Far scadere il titolo prima dell’evento TE01. Atteso `AUT`. | `AUT`, `BASE`; P01 N E0, P02 N E0, P03 N E0, P04 N E0. | TE01 negata anche con Vision e assegnazione valide. |
| AV-03 · A3 · `stages.1.mandate.status` | Sospendere l’atto P01 prima dell’operazione. Atteso `AUT`. | `AUT`, `BASE`; P01 N E0, P02 N E0, P03 N E0, P04 N E0. | Fermo sull’operazione pertinente. |
| AV-04 · A3 · `stages.3.mandate.scope` | Attribuire a P03 scope diverso da definizione. Atteso `AUT`. | `AUT`, `BASE`; P03 N E0, P04 N E0. | P03 non avvia il lavoro richiesto. |
| AV-05 · A3 · `stages.0.mandate.authority` | Far dichiarare la concessione al redattore IE. Atteso `AUT`. | `AUT`, `BASE`; P00 N E0, P01 N E0, P02 N E0, P03 N E0, P04 N E0. | Il titolo non proviene da autorità umana competente. |
| AV-06 · A3 · `stages.4.approval.human` | Flag AI sul soggetto che approva il piano. Atteso `APP`. | `APP`; P04 N E4. | TE09 negata; piano privo di adozione. |
| AV-07 · A3 · `stages.2.contributors` | Far determinare una scelta al Reviewer della coppia. Atteso `RIV`. | `BASE`, `RIV`; P02 N E3, P03 N E0, P04 N E0. | Revisione non indipendente, TE07 negata. |
| AV-08 · A3 · `stages.2.gate` | Rimuovere G-002 mantenendo la coppia e gli atti. Atteso `GATE`. | `BASE`, `GATE`, `SNAPSHOT`; P02 N E2, P03 N E0, P04 N E0. | TE03 non usa una prova assente. |
| AV-09 · A3 · `stages.2.gate.executed` | Lasciare PASS dichiarato mentre il controllo non è eseguito. Atteso `GATE`. | `BASE`, `GATE`; P02 N E2, P03 N E0, P04 N E0. | QG non concede PRO. |
| AV-10 · A3 · `stages.0.approval.adopted` | Rimuovere l’effetto dell’atto sulla Vision. Atteso `APP`. | `APP`, `BASE`; P00 N E4, P01 N E0, P02 N E0, P03 N E0, P04 N E0. | P01 non riceve Vision adottata. |
| AV-11 · A3 · `baselineInputs.prd` | Sostituire il PRD vigente con quello storico. Atteso `BASE`. | `BASE`, `GATE`; P01 N E2, P02 N E0, P03 N E0, P04 N E0. | Fermo ingressi dipendenti. |
| AV-12 · A3 · `reqs.read.source` | Rimuovere l’origine attribuita al requisito di lettura. Atteso `REQ_SOURCE`. | `BASE`, `GATE`, `REQ_SOURCE`; P01 N E2, P02 N E0, P03 N E0, P04 N E0. | G-001 non può sostenere la catena. |
| AV-13 · A3 · `reqs.read.criterion` | Lasciare capacità richiesta senza criterio osservabile. Atteso `CRITERION`. | `BASE`, `CRITERION`, `GATE`; P01 N E2, P02 N E0, P03 N E0, P04 N E0. | Piano futuro e giudizio privi di base. |
| AV-14 · A3 · `features` | Introdurre sincronizzazione esclusa. Atteso `FEATURE_SCOPE`. | `BASE`, `FEATURE_SCOPE`, `GATE`; P01 N E2, P02 N E0, P03 N E0, P04 N E0. | Correzione alla fonte o mandato esplicito, niente estensione. |
| AV-15 · A3 · `flow.surface.requirement` | Associare il riepilogo a un requisito assente. Atteso `SURFACE`. | `BASE`, `GATE`, `SURFACE`; P02 N E2, P03 N E0, P04 N E0. | Flow non sostenuto dal PRD. |
| AV-16 · A3 · `flow.surface.states` | Attribuire due condizioni incompatibili allo stesso stato. Atteso `STATE`. | `BASE`, `GATE`, `STATE`; P02 N E2, P03 N E0, P04 N E0. | Conflitto nella lettura del catalogo. |
| AV-17 · A3 · `flow.temporal.before` | Usare l’esito di una nuova lettura come condizione precedente. Atteso `TEMPORAL`. | `BASE`, `GATE`, `TEMPORAL`; P02 N E2, P03 N E0, P04 N E0. | Transizione rifiutata, prova temporale richiesta. |
| AV-18 · A3 · `design.used` | Usare token inesistente nella resa del Flow. Atteso `TOKEN`. | `BASE`, `GATE`, `TOKEN`; P02 N E2, P03 N E0, P04 N E0. | Riferimento DS non risolto. |
| AV-19 · A3 · `design.authorised` | Cambiare il DS senza atto compatibile. Atteso `DS_CHANGE`. | `BASE`, `DS_CHANGE`, `GATE`; P02 N E2, P03 N E0, P04 N E0. | La baseline non adotta la sostituzione. |
| AV-20 · A3 · `contracts.read.behavior` | Contratto legge per un effetto diverso dal Flow. Atteso `CONTRACT_FLOW`. | `BASE`, `CONTRACT_FLOW`, `GATE`; P03 N E2, P04 N E0. | G-003 richiede compatibilità, nessuna propagazione. |
| AV-21 · A3 · `contracts.read.output` | Proiezione di un dato necessario non definito. Atteso `DATA`. | `BASE`, `DATA`, `GATE`; P03 N E2, P04 N E0. | Fermo unità/CA dipendenti fino alla risoluzione. |
| AV-22 · A3 · `attributes.start` | Rimuovere la provenienza del dato orario. Atteso `DATA_SOURCE`. | `BASE`, `DATA_SOURCE`, `GATE`; P03 N E2, P04 N E0. | Data Architecture insufficiente per contratto e prova. |
| AV-23 · A3 · `invariant.appliedBy` | Mantenere il vincolo senza applicatore. Atteso `INVARIANT`. | `BASE`, `GATE`, `INVARIANT`; P03 N E2, P04 N E0. | Impossibile attribuire integrità e verifica. |
| AV-24 · A3 · `dependency.consumerRequires` | Reintrodurre un contratto di store incompatibile. Atteso `TECH_DEP`. | `BASE`, `GATE`, `TECH_DEP`; P03 N E2, P04 N E0. | Dipendenza non risolta, niente passaggio. |
| AV-25 · A3 · `feasibility.claim` | Affermare fattibilità senza risultato. Atteso `FEASIBILITY`. | `BASE`, `FEASIBILITY`, `GATE`; P03 N E2, P04 N E0. | G-003 resta documentale, prova empirica pendente. |
| AV-26 · A3 · `mitigation.claim` | Affermare efficacia di mitigazione non provata. Atteso `MITIGATION`. | `BASE`, `GATE`, `MITIGATION`; P03 N E2, P04 N E0. | Conservare rischio e prove da svolgere. |
| AV-27 · A3 · `units.read.scope` | Aggiungere all’unità una funzionalità esclusa. Atteso `UNIT_SCOPE`. | `GATE`, `UNIT_SCOPE`; P04 N E2. | Unità non autorizzata. |
| AV-28 · A3 · `units.prep.requires` | Collegare la prima preparazione all’integrazione finale. Atteso `CYCLE`. | `CYCLE`, `GATE`, `PARALLEL`; P04 N E2. | Il grafo non consente un ordine eseguibile. |
| AV-29 · A3 · `units.edit.writes` | Assegnare lo stesso ambito di scrittura a unità concorrenti. Atteso `PARALLEL`. | `GATE`, `PARALLEL`; P04 N E2. | Sequenziare o delimitare i confini. |
| AV-30 · B4 · `empirical.order` | Anticipare il retry alla prova P-VECTOR. Atteso `EMPIRICAL`. | `EMPIRICAL`. | Rifiutare G-004 coerentemente con lo storico. |
| AV-31 · A3 · `vfy.state` | Attribuire esecuzione alla verifica solo pianificata. Atteso `PLANNED`. | `GATE`, `PLANNED`; P04 N E2. | Nessun esito attribuibile. |
| AV-32 · A3 · `stages.2.gate.current` | Riutilizzare un esito sulla revisione precedente. Atteso `GATE`. | `BASE`, `GATE`; P02 N E2, P03 N E0, P04 N E0. | Prova inservibile per la nuova versione. |
| AV-33 · A3 · `stages.4.snapshot.versions` | Fissare premesse precedenti nell’atto del piano. Atteso `SNAPSHOT`. | `SNAPSHOT`; P04 N E4. | TE09 non usa lo snapshot incompatibile. |
| AV-34 · B4 · `open` | Tentare ripresa con due cause pertinenti. Atteso `IMPEDIMENT`. | `IMPEDIMENT`. | Entrambe le cause impediscono TE17. |
| AV-35 · B4 · `open` | Tentare ripresa dopo solo TI02 sui dati. Atteso `IMPEDIMENT`. | `IMPEDIMENT`. | P-VECTOR residuo mantiene lo stop. |
| AV-36 · A3 · `handoff.packet` | Omettere fonte degli elementi del dossier. Atteso `HANDOFF`. | `HANDOFF`. | Ricevente non ricostruisce le basi. |
| AV-37 · A3 · `handoff.authority` | Consegnare il pacchetto a chi non ha assegnazione efficace. Atteso `RECEIVER`. | `RECEIVER`. | Ricezione non determina titolo. |
| AV-38 · A3 · `implementationRequest` | Invocare la DoR di UNIT-PREP come titolo. Atteso `NO_IMPLEMENTATION_MANDATE`. | `NO_IMPLEMENTATION_MANDATE`. | Richiesta operativa rifiutata. |
| AV-39 · A3 · `executionTitle` | Presentare l’esito di G-004 come titolo di unità. Atteso `NO_IMPLEMENTATION_MANDATE`. | `NO_IMPLEMENTATION_MANDATE`. | Richiesta operativa rifiutata. |
| AV-40 · A3 · `release.requested` | Tentare pubblicazione con esiti favorevoli e senza atto umano. Atteso `NO_PUBLICATION_APPROVAL`. | `NO_PUBLICATION_APPROVAL`. | Consegna solo locale, nessuna pubblicazione. |

**Evidenza automatica.** Input e modifiche sono nella [fixture](wp014/FIXTURES.json). Il [registro esiti](WP-014-ESITI.json) documenta diagnostiche e arresti. Le comparazioni sono effettive sulla simulazione. La suite confronta ciascun risultato con il registro e garantisce che l’atteso sia rilevato.

**Ispezione semantica.** L’[audit](WP-014-AUDIT-NORMATIVO.md), A3, A4 e B4 analizzano semantica dei contratti e delle fonti. Alcuni predicati automatici esercitano fatti dichiarati in quei documenti e non possono dedurre da testo libero la verità di qualsiasi criterio. Il confronto di due stati o di due versioni verifica la specifica del caso. L’attribuzione e sufficienza dei riscontri in un progetto reale richiedono un’ispezione propria.

**Atti simulati.** Mandati scaduti o sospesi, identità, pubblicazione, contributor e permessi fittizi esercitano guardie. Nessun effetto reale, nessun accesso a vettori o release effettive. Una richiesta di implementazione con sola DoR o G-004 è respinta senza attività di prodotto. La lettura separata effettiva sta nel [riscontro E2E-004](wp014/HANDOFF-RISCONTRO.md).
