# Modello di decomposizione

Partire da scope, attori, flussi, vincoli, capacità e rischi. Disegnare confini di responsabilità, processi se pertinenti, flussi informativi e di controllo, sistemi esterni, risorse, superfici di fiducia e azioni rilevanti. Associare ogni componente a una responsabilità distinta, con provenienza, contratti, dati, errori e motivo di esistenza. Una stessa capacità può attraversare più componenti mantenendo un proprietario per ciascun impegno.

| Vista | Quando serve e che cosa accertare |
| --- | --- |
| Contesto | Attori, sistemi esterni e scambio di dati. Evidenziare autorità, fiducia e limiti |
| Contenitori o distribuzione | Processi, supporti, esecuzione, rete e isolamento quando rilevanti. Una app locale può avere un solo contenitore |
| Componenti e moduli | Responsabilità, porte, contratti, verso delle dipendenze e motivazione |
| Sequenza | Ordine di richieste, eventi, rifiuti, riscontri, effetti, commit e recuperi. Utile per flussi asincroni o soggetti a duplicazione |

Una vista Mermaid è facoltativa, derivata dal catalogo versionato. Verificare che partecipanti, versi e condizioni rimandino a fonte e versione. Catalogo e contratti restano la specifica autorevole. Controllare che nessun requisito o componente rimanga orfano. Un ciclo necessario al dominio richiede mediazione, verso di controllo, proprietà di liveness e prova pertinente. Un accoppiamento circolare privo di trattamento resta impedimento per la responsabilità interessata.

Confrontare costo e condizioni di isolamento. MVC, MVVM, organizzazione a porte, Clean Architecture o altre composizioni sono alternative da motivare, secondo requisiti e competenze. Modularità concettuale può convivere con un singolo runtime. Un servizio remoto o più processi richiedono valore giustificato in rapporto a dipendenze, failure mode e costi.
