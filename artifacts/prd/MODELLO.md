# Glossario e modello dei requisiti

Le chiavi seguono [ETS](../../evidence/IDENTIFICATION.md). I nomi FR e NFR qualificano il tipo e la rappresentazione del requisito nel PRD. La chiave REQ rimane stabile anche se cambia la rappresentazione.

| Concetto | Definizione e rappresentazione | Identità e autorità |
| --- | --- | --- |
| Product Objective | Risultato operativo atteso in un perimetro, collegato alle finalità della Vision | Sezione stabile del PRD, SOURCE versionata quando individua requisiti |
| User Need | Necessità osservata, riferita o ipotizzata di un attore in un contesto | SOURCE con provenienza e tipo. Un bisogno con più attestazioni conserva ciascuna fonte |
| Requirement | Risultato o proprietà attesa del prodotto entro condizioni definite | REQ-nnn con revisione e custodia PRD. L’atto competente determina adozione e applicabilità |
| Functional Requirement | Capacità o regola di comportamento richiesta al prodotto | REQ-nnn, tipo FR. Specifica attore e condizioni pertinenti |
| Non-Functional Requirement | Attributo di qualità o proprietà trasversale rispetto a condizioni esprimibili | REQ-nnn, tipo NFR, categoria e metodo. Un requisito può avere più categorie pertinenti |
| Constraint | Limite efficace sul prodotto o sulle opzioni ammissibili | Riferimento alla decisione o SOURCE. REQ-nnn se costituisce un obbligo osservabile del prodotto |
| Business Rule | Regola di dominio che governa permessi, risultati o invarianti | SOURCE con ambito. REQ-nnn se il prodotto deve applicarla. Il PRD conserva il rinvio alla regola |
| Acceptance Criterion | Condizione osservabile con cui decidere se un requisito di prodotto è soddisfatto | CA-nn versionato nell’autorità PRD. Può avere più VFY pertinenti |
| Assumption | Affermazione ancora da corroborare usata entro un limite dichiarato | ID locale o SOURCE se individua requisiti. Stato, responsabile, prova prevista e data o passaggio di risoluzione |
| Dependency | Necessità di una fonte, versione, requisito o comportamento esterno per decidere o operare | Relazione con tipo, verso, ambito e motivo. L27 per versioni. Una dipendenza incerta registra condizione e proprietario |
| Priority | Classe proposta o adottata di inclusione per una versione di prodotto | Attributo versionato di scope, con ragione e fonte |
| Verification Method | Procedura o regola di giudizio con input, contesto, osservazione e limite | Campo del criterio o riferimento al metodo comune. VFY identifica una verifica pianificata o effettuata |
| Requirement Status | Stato redazionale dell’enunciato, es. bozza, da giudicare, consolidato o ritirato | Attributo e storico. Effetti dell’adozione solo mediante atto competente |
| Requirement Change | Delta attribuito a fonte con effetti da valutare su obbligo, criterio, priorità, fonti e dipendenze | CHANGE ETS e L17, con decisione, ordine e motivazione. Il ritiro riserva la chiave |

**Assi indipendenti.** Sullo stesso requisito possono coesistere priorità per versione, stato redazionale, validità corrente della fonte, stato di adozione e soddisfacimento. Registrare validità e adozione nei registri appropriati. Il soddisfacimento resta ignoto fino a una verifica di prodotto valida per versione, perimetro e condizioni. Gli stati E sono quelli di un’esecuzione del [Lifecycle](../../lifecycle/LIFECYCLE.md).

**Classi informative.** Una preferenza esprime un orientamento. Una decisione adottata registra atto e ambito. Una limitazione tecnica riporta riscontro, condizioni e incertezza. Un vincolo inderogabile richiede autorità e perimetro. Una regola esterna specialistica cita la fonte e la versione o l’indisponibilità documentata. Prima di decidere la conformità acquisire interpretazione pertinente con responsabile e metodo. Una proposta aperta resta registrata come proposta. [Standard](STANDARD.md) · [Guida](../../protocols/p01/GUIDA.md)
