# Profilo strutturale comune dei Product Artifact

**Proposta WP-009.** Il profilo si applicherà agli artefatti governati dai futuri protocolli adottati. Per la Vision l’indice riprende i riferimenti di P00, senza aggiungere campi obbligatori al suo artefatto. O indica dato necessario nel perimetro applicabile, C dato richiesto quando scatta la condizione, F contenuto utile facoltativo. I dati possono essere registrati una sola volta nella fonte indicata e richiamati con riferimento univoco. I futuri standard di tipo precisano forma interna, condizioni e prove, secondo PS e MP. [Identità ETS](../evidence/IDENTIFICATION.md) · [Protocol Standard](../protocols/PROTOCOL-STANDARD.md)

| Campo | Classe | Contenuto e controllo |
| --- | --- | --- |
| Identità e tipo | O | Chiave logica `namespace::ART-nnn` o ID ETS già adottato. Tipo dal catalogo, identità di prodotto e namespace senza collisioni |
| Revisione | O | `namespace::ART-nnn@revisione` immutabile dopo la fissazione. Fonte risolvibile, ad esempio commit, file relativo e sezione o registro riservato con custode |
| Titolarità e provenienza | O | Fonte responsabile della categoria, contributori per perimetro, autore/ruolo, ordine o data, origine di dati e atti. L’assegnazione di ruolo si verifica nel mandato |
| Mandato e perimetro | O | Riferimento al mandato e all’istanza applicabile, perimetro dell’artefatto e limiti d’uso. Se acquisito, registra anche fonte e scopo d’ingresso |
| Norme applicabili | O | Baseline normativa e identificativi delle fonti, edizioni, clausole, eventuale standard di tipo |
| Stato redazionale | O | Dato di redazione leggibile. In una proposta sono riferiti stato, revisione e contenuti ancora aperti. Il lifecycle e gli esiti hanno registri distinti |
| Adozione | C · interviene un giudizio o un atto che la determina | Atto competente, versione, efficacia, perimetro, condizioni, sostituzione ed eventuale invalidazione. Prima dell’atto resta chiaro il suo stato di proposta |
| Dipendenze e riferimenti | C · contenuto dipendente da altra fonte o condiviso | Versioni esatte, ancore, ambito, dipendenze L27 e motivo. Le viste derivate indicano fonte e trasformazione |
| Decisioni pertinenti | C · giudizi o decisioni esistenti per la versione | Riferimenti alle decisioni attive o storiche, ai limiti, agli impedimenti e a eventuali decisioni ancora attese |
| Criteri di accettazione | O | Identità, fonte, applicabilità, metodo o requisito di prova, versione e ruolo. I criteri di requisiti rimangono nel PRD. Il criterio di conformità di un artefatto rimanda al proprio standard/protocollo |
| Evidenze e risultati | C · giudizio, verifica o affermazione provata pertinente | Riferimento ETS a metodo, esecuzione, prova, esito e attualità. Un’esecuzione pianificata resta tale. Prova riservata con custode e accessibilità effettiva |
| Storico | O | Riga iniziale, revisioni e motivi. C se esiste un cambio, registra delta, relazioni, analisi d’impatto, assenza d’impatto dimostrata, atti e fondamento del riuso |
| Viste e annotazioni | F | Indici, figure, sintesi, pratiche di rappresentazione. Le viste precisano stampa, versione/origine e grado di trasformazione quando derivano da una fonte |

Su una condizione C inattiva registrare il fatto che la rende inapplicabile quando è prevista per il tipo. Se entrambe applicabilità e prova sono incerte, il giudizio richiesto resta in attesa. I campi C attivi non sono sostituibili con segnaposto. O rimane necessario anche nel profilo semplice. Le condizioni di ambito per viste estranee al progetto seguono [Proporzionalità](PROPORZIONALITA.md).

## Revisione e validità

Identifica il documento e ogni sua revisione separatamente. Fissa i contenuti pertinenti prima di verifiche e decisioni. Le bozze di lavoro possono iterare con attribuzione e ordine. Il riferimento su cui si giudica rimane immutabile. Il Git del progetto può conservare un singolo file con più sezioni indipendenti. Per ciascuna sezione scegli un’ancora stabile e una versione risolvibile. Un aggiornamento condiviso richiede analisi d’impatto per ciascun oggetto coinvolto o incerto.

Se cambia un vincolo formale, applica MP-07.1 alla richiesta e alle autorità pertinenti. Per ogni modifica MP-07.2 governa la rivalutazione. La sostituzione di una versione e il cambiamento di significato di una norma sono decisioni diverse. MP-11.1 classifica le edizioni normative. La revisione locale di un Product Artifact usa la convenzione ETS del progetto e non implica semantic versioning della Foundation.

Per controllare la conformità di una futura consegna, leggi metadati e fonti, verifica classi e applicabilità, risolvi i riferimenti esatti, segui almeno una traccia completa a monte e a valle e confronta stato, revisioni, prove e decisioni nella Baseline. Se il perimetro richiede più tracce, la prova di una sola non basta. Approvazioni e GR restano attribuiti al giudizio e all’autorità competente. [Baseline](BASELINE.md) · [Relazioni](TRACCIABILITA.md)
