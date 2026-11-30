# Standard dei contratti tecnici

Per ogni CTR indicare ID e revisione, chiamante e responsabile, responsabilità, tipo, fonte, operazioni, input e output, effetti, dipendenze, errori, autorizzazioni, compatibilità, metodo di verifica ed eventuali limiti di prestazione. Un contratto interno descrive cooperazione. I contratti esterni descrivono autorità, accesso, versione e degrado. I contratti osservabili derivati dal Flow documentano gli impegni che la composizione tecnica deve preservare, con rinvii agli effetti autorevoli.

| Parte temporale | Domanda |
| --- | --- |
| Condizioni precedenti | Quale stato, versione, possesso e titolo esiste prima di ricevere l’evento? |
| Evento attivante | Quale azione, fatto o risultato segnala che si valuta l’operazione? Chi lo può produrre? |
| Condizioni rivalutate | Quali condizioni si ricontrollano prima dell’effetto? La risposta riguarda quale revisione o richiesta? |
| Effetti | Quale evento o scrittura avviene, con quale limite, in quale ordine e con quale modalità di fallimento? |
| Condizioni risultanti | Quale esito e stato sono osservabili per successo, errore, interruzione, ritardo o cambio concorrente? |

Esplicitare concorrenza quando richieste o scritture si sovrappongono, idempotenza quando l’operazione può essere ripetuta, consistenza quando più viste governano un esito, timeout per attese e retry solo con identità e sicurezza del nuovo tentativo. Per cancellazione descrivere cosa è reversibile prima e dopo l’effetto e quale esito precedente prevale. Per ciascun ramo attivo indicare input di prova, esito osservabile, prova necessaria e limiti. Un rollback è applicabile solo alle trasformazioni che lo consentono. Descrivere assenze, errori trasferibili, ripresa e compatibilità per versione. [OBS-021](../../reports/evidence/WP-012-OSSERVAZIONI.md)

La precondizione storica, il fatto attivante e il controllo a ridosso dell’effetto hanno significati distinti. Se un dato cambia tra lettura e scrittura, il contratto attribuisce il confronto effettuato e l’esito di conflitto.
