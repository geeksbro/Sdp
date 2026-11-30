# Persistenza, evoluzione e recupero

Per categoria decidere fonte autorevole, durata, località e trattamento degli errori. Confrontare volatile, file locali, database, cache, archivi, storage sicuro, remoto, sincronizzazione, backup e ripristino. Ubicazione, accesso, forma logica, modalità offline, coerenza, costo, limite e responsabilità guidano la scelta. Una cache è derivata se può essere ricostruita dalla fonte e dichiara freschezza e accessi. Una strategia offline-first esplicita operazioni disponibili e differite, riconciliazione se pertinente e limiti. Un prodotto locale può restare privo di rete.

| Condizione | Comportamento e decisioni da specificare |
| --- | --- |
| Scrittura fallita o interruzione | Definire cosa si può confermare, cosa resta, come riprendere e come scartare parziali o metterli in custodia |
| Chiusura e riapertura | Distinguere stato UI volatile, stato dominio, autorità persistente e derivazioni. Stabilire quale versione intera forma la base |
| Connessione persa o risorsa non disponibile | Indicare limiti, azioni consentite, fallback, dati presenti e criterio di ripresa |
| Aggiornamenti incompatibili | Attribuire identità, concorrenza, confronto di versione, rifiuto, riconciliazione o policy di priorità. Dichiarare se l’operazione è rimasta in sospeso |
| Backup e rientro | Definire perimetro, autorizzazioni, esportazioni, perdita accidentale o recupero, modalità di verifica e limiti, anche quando il prodotto non offre backup autonomo |

Con dati persistenti o integrazioni versionate accertare versione origine/destinazione, compatibilità, trasformazione e backfill, mappatura conservativa, ordini, profili e limiti. Specificare criterio sulle cardinalità o sui controlli di integrità, policy di rifiuto, protezione in caso di fallimento parziale, idempotenza, checkpoint pertinente, copia preliminare quando necessaria e verifica successiva. Rollback è condizionale e richiede prova e limiti espliciti. Se non è possibile, motivare stop, custodia e ripristino alternativo. Un’incompatibilità accertata o perdita non gestita blocca il giudizio pertinente. Un piano di migrazione non è una prova di migrazione. Un prodotto privo di dati persistenti o un primo schema senza dati pregressi documenta il fatto e l’eventuale futura condizione di attivazione.
