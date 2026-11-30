# Standard dei componenti

Ogni componente espone identità e revisione, responsabilità distinta, contesti ammessi, anatomia, varianti, proprietà, stati e comportamenti di resa. Registrare token, composizione, associazione a stato Flow, visibilità, regole di accessibilità, limitazioni, esempio corretto ed esempio scorretto. Funzioni, risultati del prodotto e autorizzazioni hanno fonte negli artefatti competenti. [DS](STANDARD-DESIGN-SYSTEM.md)

| Scelta | Metodo |
| --- | --- |
| Granularità | Componente per responsabilità riusabile. Pattern per una composizione con scopo ricorrente. Superficie per il contesto d’uso e la responsabilità applicativa |
| Variante o proprietà | Esporre insieme il significato, differenze invarianti e limiti. Una proprietà parametrica è adatta al dato variabile. Una variante è utile se cambia configurazione semantica o condizioni di uso |
| Composizione | Dichiarare parti richieste e opzionali, allineamento, ordine semantico, elementi compatibili o esclusi, ambiente e fallback |
| Stato | Associare ordinarietà, focus, selezione, attesa, non disponibilità, errore e successo se applicabili. Descrivere effetti di resa. Rinviare la transizione al Flow |
| Accessibilità | Fissare ruolo percepito, nome, valore, ordine, alternative e modalità di prova per le varianti attive |
| Consolidamento | Confrontare ambiti, anatomia, varianti, comportamento e vincoli. Accorpare responsabilità equivalenti quando sostenibile preservando gli ID nel registro storico |

Mostrare almeno un esempio d’uso coerente con fonte e stato e uno incoerente con la ragione. Se un riuso spinge verso un effetto di prodotto diverso, aprire richiesta alla fonte proprietaria.
