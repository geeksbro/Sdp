# Standard Data Architecture

Proposta WP-012/P03-R1. Governa significato, struttura, integrità, provenienza, accesso, tempo, persistenza e ciclo di vita. Applica il [profilo strutturale WP-009](../STANDARD.md). I dati O sono obbligatori, C sono necessari quando la condizione è attiva, F sono facoltativi. Per un ramo inattivo documentare fatto e fonte. [Template](TEMPLATE-DATA.md)

| Sezione | Classe e minimo |
| --- | --- |
| Identità e fonti | O · tipo, ART@rev, perimetro, autore, custodia, baseline, ruoli, norme, ordine, fonti e storia. C · adozione, delta, prove o migrazioni quando intervengono |
| Modello concettuale e logico | O · significati, titolari, identità, attributi, provenienza, entità, relazioni, cardinalità, regole temporali. C · mapping e classificazioni di scambio |
| Invarianti e operazioni | O · regole, responsabilità di applicazione e verifica, errori e recupero. C · vincoli di collegamento, concorrenza, duplicazione o atomicità |
| Persistenza e fonti autorevoli | O · distinzione per categoria tra effettivo, derivato, temporaneo e persistente, durata, proprietà, recupero. C · cache, remoti, backup, offline e sincronizzazione |
| Evoluzione | C · versioni schema, compatibilità, migrazioni e relative prove quando ci sono dati o contratti da mantenere |
| Protezione e verifiche | O · classificazione, accessi pertinenti, limiti, verifiche e riferimenti. C · conservazione, cancellazione e garanzie di ripristino secondo il perimetro |
| Viste | F · diagrammi e dizionari derivati con fonte e revisione |

## Istruzioni di compilazione

- Partire dai dati richiesti da REQ, Flow e contratti. Definire nel modello concettuale oggetti, termini e relazioni di dominio. Specificare modello logico indipendente dalla forma fisica, con attributi, cardinalità, tipi, unità, precisione, valori, default, nullabilità e provenienza. Dichiarare semantica temporale, stati, identità e unicità. Dove sono necessarie scelte fisiche rimandare alla tecnologia TRD e attribuire le rappresentazioni con le loro versioni.
- Collegare entità, operazioni e invarianti a chi governa, applica e verifica la regola. Stabilire confini dei dati e dei loro derivati. Valutare perdita di dati, visibilità, accessi, backup, ripristino e responsabilità con prove future identificabili.
- Proporzionare la forma. Un archivio personale può avere entità e invarianti in due tabelle. Un prodotto medio aggiunge schemi logici per gruppi di dati e piano di compatibilità con fonti. Per sistemi articolati separare domini, versioni, custodi e contratti di scambio con un indice e quadro per valutare nuovi delta.

[Modello entità e invarianti](ENTITA-INVARIANTI.md) · [Persistenza e migrazioni](PERSISTENZA-MIGRAZIONI.md)
