# Piano di misurazione su un prodotto reale

Da eseguire dopo pubblicazione e mandato separato. Obiettivo: capire dove SDP cambia qualità e costo della definizione, dell’handoff e dello sviluppo a parità di compito. Nessuna osservazione di prodotto raccolta in WP-014.

## Disegno

1. Prima di assegnare i gruppi, selezionare coppie di unità con rischio, dimensione, dipendenze, criteri di accettazione e tecnologia simili. Fissare baseline, ambiente riproducibile, modello/versione e modalità di accesso per entrambi i gruppi. Descrivere il processo ordinario privo di SDP. Aggiungere i soli obblighi già imposti da sicurezza, legge o progetto a entrambi.
2. Assegnare casualmente all’interno di ogni coppia o alternare controbilanciando l’ordine quando il campione è piccolo. Evitare che la soluzione della prima unità passi alla seconda; registrare apprendimento e contaminazioni. Conservare complessità, esperienza dell’operatore, accessi e vincoli confrontabili.
3. Definire prima le unità di conta, gravità, soglie, finestre e orari. Conservare sia tempo attivo sia trascorso. Affidare la classificazione dei bug e il confronto con un riferimento a un giudice che, se possibile, ignora quale gruppo ha prodotto l'unità.
4. Per ogni unità conservare fatti, versione, prova e limitazioni. Confrontare risultati a coppie sui criteri comuni, riportando differenze ed eterogeneità, variabilità e dati mancanti. Con 1–2 coppie, trattare i risultati come casi osservati. Ripetere prima di estendere conclusioni.
5. Affidare una ripresa a una sessione nuova con input fissato e stesso incarico. Osservare ricostruzione, richieste aggiuntive, tempo e infrazioni. Con SDP dare il dossier; nel confronto dare i documenti normalmente disponibili al ricevente.

## Raccolta

| Indicatore | Definizione e fonte |
| --- | --- |
| Bug per funzionalità | Difetti unici confermati per funzionalità consegnata, a gravità e finestra di scoperta uguali, con criterio e riproduzione nel registro. |
| Regressioni | Comportamento valido nella baseline che fallisce dopo un incremento, con prova prima/dopo e differenza attribuita. |
| Requisiti mancanti | Criteri nuovi emersi dopo ingresso operativo e necessari per accettare la funzionalità iniziale. Distinguere ampliamenti deliberati. |
| Cambi tardivi e riscritture | Contare decisioni che cambiano artefatti adottati dopo l'inizio del lavoro e registrare tempo aggiuntivo, perimetro del diff e causa. Il volume di file o righe serve soltanto come descrizione. |
| Tempi | Durata totale su compito equivalente, tempo attivo per definizione/documenti, revisione, implementazione, correzione e attese. Cronologia e registrazioni attribuite. |
| Interventi del PO | Numero, durata e tipo di richieste correttive, chiarimenti e decisioni sostanziali, con fonte di origine. |
| Violazioni del mandato | Atti fuori scope, tentativi e attività realmente avviate senza titolo, con esito della verifica attribuita. |
| Coerenza | Quota di criteri applicabili soddisfatti nel collaudo indipendente e violazioni documentate di contratti/invarianti. |
| Ripresa | Tempo fino a descrizione verificata di baseline, scope, impedimenti, next action, e numero di correzioni. Esercitare anche uno stop corretto. |

Controllare asimmetrie di osservazione, qualità dei casi, dipendenza tra unità, deriva del modello e perdita di prove. Quantità di documenti o passaggi contano come costo e non sostituiscono qualità. Il rapporto futuro presenta dati mancanti, incertezze e limiti di generalizzazione senza attribuire una riduzione dei bug prima della misura.
