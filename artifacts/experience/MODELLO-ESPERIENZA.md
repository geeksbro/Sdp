# Glossario e modello dell’esperienza

Usare chiavi ETS della fonte e revisioni esatte. I nomi locali sono esemplificativi. Un identificativo autonomo è utile se l’oggetto viene citato, riusato, verificato o modificato separatamente. Una rappresentazione semplice può mantenere gli ID in una tabella unica. [WP-009](../TRACCIABILITA.md) · [ETS](../../evidence/IDENTIFICATION.md)

| Termine | Significato | Rappresentazione |
| --- | --- | --- |
| User Journey | Percorso di intenti, contesto e tappe del bisogno, anche fuori dal prodotto | Sezione o ID stabile JRN se argomento di più compiti o giudizi |
| User Task | Obiettivo operativo di un attore e criterio che rende riconoscibile la conclusione | ID TASK con fonti REQ e condizioni |
| User Flow | Sequenza e alternative per un compito e un ruolo | ID FLOW con ingresso, rami e uscita |
| Application Flow | Fonte dei contratti osservabili, superfici e relazioni di navigazione e interazione | ART versione, aggrega flussi, View e transizioni |
| Screen | Superficie del canale grafico con responsabilità autonoma | Tipo di VIEW. Modale, finestra, area di pagina, prompt e comando possono avere stesso ruolo informativo |
| View | Superficie osservabile in cui l’attore riceve dati o può agire | VIEW con identità e motivazione. Le sottoregioni condividono la chiave se prive di funzione autonoma |
| Navigation | Possibilità di raggiungere, lasciare, ritrovare o approfondire una destinazione | Relazioni fra VIEW e passaggi. Include ingressi contestuali e ritorni, protocolli vocali e testuali |
| Interaction | Contratto fra iniziativa, contesto e risposta osservabile | INT stabile se referenziato. Contiene trigger, guardie, effetto e feedback |
| Action | Facoltà esposta all’attore | Attributo o ID riferibile se riusato. Il comando utente è solo una classe di evento |
| Event | Fato esterno, iniziativa o esito che abilita l’esame di una transizione | Attributo o ID condiviso quando necessario. Segnalare i vincoli di ordine senza protocolli tecnici |
| Feedback | Riscontro percepibile di stato, esito o azione | Testo, visuale, audio o aptica per scenari pertinenti. Attributo con funzione, canale e alternativa |
| Application State | Condizione del dominio che cambia ciò che il prodotto offre nell’ambito del PRD | Attributo o ID di contratto osservabile nel Flow. La semantica dei dati rimanda al futuro documento competente |
| Interface State | Condizione percepibile o operativa di una superficie | ID ST nell’autorità Flow se è oggetto di transizioni o verifiche. La resa è DS |
| Empty, Loading, Error, Success State | Assenza accertata di contenuto, attesa, errore e conferma di esito | Classi condizionali di ST. Registrare il fatto di attivazione, il significato e il percorso disponibile |
| Component | Elemento riutilizzabile con responsabilità di presentazione o interazione | CMP nel DS, con uso e riferimento alla regola |
| Component Variant | Configurazione ammessa con differenza di significato, vincolo visivo o set di proprietà | ID subordinato se citato, altrimenti attributo del componente |
| Design Token | Valore versionato o rinvio con significato e contesto di risoluzione | TOK stabile nel DS, con tipo, ruolo e dipendenze |
| Motion | Regola temporale di presentazione a scopo funzionale, estetico o ambientale | MOT se applicata o verificata separatamente |
| Accessibility | Condizioni e metodi per percepire, comprendere e usare i compiti nei contesti pertinenti | Regole attribuite e criterio/controllo identificabile secondo PRD, Flow e DS |
| Design Decision | Scelta attribuita, motivata, riferita a quadro e versioni | DECISION ETS con L15 da Snapshot, data/ordine, autorità, perimetro e cambi |

LC indica stati e transizioni di esecuzione SDP. Le classi ST descrivono condizioni di prodotto e sono indipendenti dalle fasi E del protocollo. Le entità locali sono riferimenti di contenuto delle rispettive versioni ART. [Lifecycle](../../lifecycle/LIFECYCLE.md)
