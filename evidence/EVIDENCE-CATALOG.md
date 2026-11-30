# Catalogo delle evidenze e provenienza

I sei tipi sono quelli di MP-06.1. Lo stesso reperto può sostenere affermazioni diverse con valutazioni di portata separate. La sufficienza si valuta rispetto al criterio e al giudizio secondo MP-06.2. [Norma](EVIDENCE-TRACEABILITY-SYSTEM.md) · [Registro](TEMPLATES.md#registro-delle-evidenze)

| Tipo | Dato minimo e limiti probatori |
| --- | --- |
| Dichiarazione | Identifica chi sostiene cosa, ruolo, oggetto e versione. Attesta la pretesa. Come unica prova non sostiene l’esito di una verifica richiesta |
| Osservazione | Dato osservato, condizioni d’osservazione, oggetto, versione, autore, tempo e metodo conoscibile. Vale nel contesto osservato |
| Risultato di test | Verifica, criterio, metodo, versione, input, risultato atteso, osservato e limiti. L’esecuzione fallita o incompleta è conservata. Il dato copre solo ciò che è stato esercitato |
| Artefatto prodotto | Identità, revisione, fonte e confronto d’integrità quando applicabile. Dimostra disponibilità o contenuto secondo il riscontro. La correttezza dipende dai controlli pertinenti |
| Verifica riproducibile | Istruzioni, ambiente, input, riferimenti, esito e limiti consentono a un soggetto separato di ripetere il controllo o usarne un equivalente documentato. Ripetibilità non implica validità universale del metodo |
| Approvazione documentata | Atto, ruolo, autorità, oggetto, versione, condizioni, efficacia e fonte. Attesta la decisione nell’ambito dichiarato. La qualità tecnica dipende dalle prove a cui l’atto si riferisce |

## Campi e valutazioni

Ogni registrazione identifica ID, tipo, origine e produttore, oggetto e versione, data o ordine, contesto, riferimento al reperto e limiti. Chi produce MUST aggiungere metodo, ambiente, input, osservato e criterio quando il tipo di prova li richiede. Quando rilevanti MUST registrare relazioni con altre prove e il metodo d’accertamento dell’integrità. Il verificatore MUST registrare giudizio e motivazione per pertinenza, sufficienza e validità rispetto al singolo uso. I giudizi sono collegati al reperto e al quadro, senza modificare il record originale.

| Verifica del riscontro | Accertamento richiesto |
| --- | --- |
| Identità e integrità | Il contenuto corrisponde al riferimento atteso. Per un file fissato usare versione o hash con algoritmo e origine del valore atteso. Ambito limitato ai byte o contenuti confrontati |
| Provenienza | Produttore, azione e contesto riconducibili alla catena documentata. L’hash non attribuisce l’autore |
| Pertinenza | Oggetto, versione, criterio, ambiente e metodo corrispondono alla pretesa |
| Sufficienza | Il riscontro copre quanto necessario per sostenere il giudizio per quel rischio e perimetro |
| Validità corrente | Il quadro e la relazione conservano efficacia. Un cambiamento usa la valutazione d’impatto |
| Accessibilità | Il verificatore autorizzato può consultare la parte necessaria. Riferimenti, limiti e derivati seguono ETS-06 |

## Esecuzione e riproduzione

Per un test riproducibile l’esecutore MUST registrare codice e versione, comando o azione eseguita, directory relativa iniziale, piattaforma e interprete o strumento, configurazione rilevante, dipendenze, dati, parametri, atteso, osservato, codice di uscita quando disponibile, estratto di log pertinente e limiti. Una configurazione senza valore operativo per la prova può essere indicata come inapplicabile con motivo. Il registro distingue **pianificato**, **tentato**, **non eseguito** ed **eseguito**, e indica se si tratta di verifica automatizzata, osservazione manuale, valutazione documentale o giudizio umano. Un esito ammesso dal metodo proviene da un riscontro di esecuzione. Un comando scritto in un documento indica istruzioni.

Se una ripetizione identica non è possibile, il verificatore MUST dichiarare le differenze, proporre un equivalente con metodo, atteso e limiti, valutare la copertura del criterio e conservare il nuovo riscontro con ID distinto. L’equivalenza incerta resta tale. Una prova scollegata dal criterio non guadagna sufficienza dalla sola ripetizione. Le procedure con dati riservati forniscono istruzioni consultabili a chi è autorizzato e una descrizione minimizzata per la consegna.
