# Storia, validità e analisi d’impatto

## Conservazione e rettifiche

Chi registra MUST mantenere ID, tempo o ordine, versione, autore e riferimenti originari di artefatti, evidenze, risultati, decisioni, approvazioni, rilievi, deroghe e impedimenti. Un record usato in uno snapshot è fissato per quel riferimento. Un artefatto può cambiare revisione mantenendo la sua identità logica. La sequenza distingue l’ordine di registrazione dal momento del fatto e dalla decorrenza di un atto.

| Evento | Registrazione richiesta e effetto |
| --- | --- |
| Rettifica | Nuovo ID, autore, motivo, campo corretto, fonte e legame col precedente. Eventuali decisioni già prese conservano la base usata. Se la correzione incide sul giudizio, nuova valutazione |
| Sostituzione o retest | Nuovo record e versione, criterio e prova. L’esito precedente resta consultabile, anche se fallito o riferito a un’altra versione |
| Invalidazione | Record distinto con oggetto, validità precedente, causa, perimetro, momento d’effetto, autorità e prove. Quadro storico ricostruibile. La condizione corrente è rivalutata |
| Rimozione o accesso ristretto | Motivazione e riferimento di custodia quando legittimamente mantenibile. Eventuali prove non più consultabili sono dichiarate come limite |
| Deroga efficace o scaduta | Atto, condizioni, rischio, compensazioni e accettazione per passaggio. Il risultato originario resta associato alla sua verifica. La copertura si rivaluta secondo QG-04 |
| Risoluzione di impedimento | Identità I, causa originale, prove e decisione di risoluzione. L’atto di ripresa mantiene propria identità secondo LC-06 |

## Metodo d’impatto

L’Implementation Engineer MUST delimitare delta, motivazione, fonte o versione precedente e nuova, dipendenze, requisiti e condizioni potenzialmente coinvolte. Se cambia un vincolo formale, MUST registrare i riferimenti alle decisioni richieste da MP-07.1. Il responsabile MUST applicare questi passi.

1. Partire dagli oggetti effettivamente cambiati. Se cambia una fonte, risolvere le edizioni e le clausole toccate prima di elencare requisiti, criteri, metodi e condizioni di applicabilità coinvolti.
2. Percorrere le relazioni di dipendenza, implementazione, verifica, uso dei risultati e decisione. Seguire anche le dipendenze condivise in altre esecuzioni. Un reperto condiviso può sostenere più criteri. Identificare per ciascuno ambito e significato del legame.
3. Classificare ciascun elemento raggiunto come **impattato**, **assenza d’impatto dimostrata** o **impatto indeterminato**. La raggiungibilità identifica elementi da valutare. L’assenza di un collegamento necessario è una lacuna e non prova indipendenza.
4. Chi propone il riuso MUST registrare versione prima/dopo, delta analizzato, criterio e metodo, dipendenze e condizioni rimaste equivalenti, fonte, evidenza e verificatore. Il verificatore competente MUST accertare l’assenza d’impatto per il singolo esito. L’autorità competente rinnova decisioni e copertura quando richiesto.
5. Per un elemento impattato o incerto il responsabile MUST accantonarne l’uso corrente e ricondurre il lavoro ai nuovi controlli, giudizi, quadri o alla gestione di un impedimento pertinente. MP-07.2, LC-05 e QG-05 guidano la rivalutazione. Il passaggio attende una base sufficiente.

Un cambiamento riguarda, secondo il nesso accertato, requisiti, criteri, artefatti, dipendenze, verifiche, prove, Quality Gate, revisioni, approvazioni, deroghe e guardie. Una variazione di sola presentazione può lasciare un metodo applicabile se si dimostra che contenuto osservato, condizioni e riscontri sono equivalenti. Un risultato perso già dimostrato si documenta come regressione, senza inferire la validità di altri esiti. Il documento conserva anche i rami che risultano estranei all’impatto e la prova del motivo. [Template](TEMPLATES.md#analisi-dimpatto) · [Quadri](SNAPSHOTS.md)
