# Standard del Product Requirements Document

**Edizione candidata WP-010/P01-R1.** Applica il [profilo comune WP-009](../STANDARD.md), il [catalogo](../CATALOGO.md), la [proporzionalità](../PROPORZIONALITA.md) e P01. O indica dato necessario, C indica condizione, F indica opzione. Un dato può essere richiamato per versione e ancora. Se la condizione C è inattiva, registrare il fatto che la rende inattiva. [Template](TEMPLATE.md)

| Blocco | Classe e contenuto minimo |
| --- | --- |
| Identità e controllo | O · ART, tipo PRD, prodotto, revisione immutabile e posizione, mandato, norme versionate, titolarità, contributori, ordine, stato redazionale, limiti e storico |
| Vision, obiettivi e attori | O · Vision adottata e atto, destinatari e obiettivi di Vision mediante rinvio. Obiettivi operativi di competenza PRD e bisogni con fonte. Attori e responsabilità in relazione al prodotto |
| Perimetro | O · inclusioni, limiti ed esclusioni motivati per la versione di prodotto |
| Cataloghi FR e NFR | O · copertura FR e esame applicabilità NFR. C · dettaglio di ciascuna categoria applicabile, condizioni e limiti. Motivare settori senza requisiti |
| Vincoli, regole, dipendenze e preferenze | C · se occorrono, fonte, autorità, tipo, ambito e revisione. Un conflitto aperto include operazione condizionata e responsabile |
| Priorità | O · classe, ragione e valore, rischio, prerequisiti, costo/complessità anche ignoti e scadenza se pertinente |
| Criteri e piano | O · criteri di ogni requisito applicabile, metodo e verifica futura identificata. C · se eseguita, riferimento a prova, osservazione e validità |
| Ipotesi, rischi e quesiti | C · se emersi, fonte, attribuzione, effetto, responsabile, metodo e scadenza o gate per risolverli |
| Traccia e decisioni | O · copertura bidirezionale con fonti e criteri, revisioni esatte oggetto-dipendenza. C · esiti, decisioni e adozione effettivamente intervenuti, Snapshots e cambi |
| Viste e appendici | F · mappe, esempi e viste derivate con fonte e grado di trasformazione |

## Scheda requisito e criterio

Per ogni REQ registrare identità, revisione, tipo, fonte legittima e obiettivo associato o giustificazione distinta, capacità o qualità attesa, contesto, condizioni e risultato. Registrare attore se pertinente, dipendenze, limiti, criteri applicabili, priorità, stato redazionale, rinvio ad atto ed eventuale soddisfacimento provato. Scomporre cambi indipendenti quando ciò rende verificabile l’intento. Esporre le prescrizioni di piattaforma o tecnologia soltanto con fonte autorizzata. Per gli FR usare caso d’uso ed effetti osservabili, incluse inapplicabilità ed errori pertinenti. [Modello](MODELLO.md)

Per ogni CA registrare ID e revisione, REQ esatto, condizione di applicabilità, precondizioni, input, riscontro atteso, metodo, condizioni di successo e fallimento, limiti ed evidenza futura richiesta. Una soglia indica unità, popolazione o campione, contesto operativo, criterio di aggregazione quando serve e provenienza della scelta. Una qualità valutata senza numeri indica rubriche o azioni osservabili, chi può giudicare e come risolvere divergenze. Given–When–Then è una forma facoltativa. Ogni esecuzione di verifica ha ordine, esecutore, oggetto, metodo, ambiente, prove, osservazione ed esito in ETS.

## Applicabilità dei NFR

| Categoria | Esame della condizione |
| --- | --- |
| Prestazioni, efficienza delle risorse | Attese temporali o carico misurabile. Budget di memoria, energia o rete se la risorsa limita un uso previsto |
| Affidabilità, disponibilità | Frequenza o conseguenza di errori, continuità attesa, fasce e dipendenze esterne |
| Sicurezza, riservatezza, integrità | Ruoli con accessi distinti, informazioni protette, effetti di perdita o alterazione |
| Accessibilità, usabilità | Attori e compiti, capacità e strumenti di accesso pertinenti, costo degli errori, autonomia nel compito |
| Compatibilità, portabilità | Ambienti supportati, interoperabilità, trasferimento o sostituzione rilevante |
| Manutenibilità | Obblighi di assistenza, aggiornamento o trasferimento a operatori o titolari |
| Recuperabilità, offline | Guasti e disconnessione ragionevolmente attesi, dati o attività da ripristinare, comportamento degradato |

Per ciascuna categoria valutare persistenza, attori, impatto e dipendenze. Registrare la ragione di una classe esclusa, l’eventuale revisione che la riattiva e chi deve chiarire un valore aperto. Una soglia ignota che impedisce di decidere il successo per un requisito applicabile lascia G-001 indeterminato, salvo carenza certa rilevata da un altro controllo.

## Uso per complessità

- **Semplice**. Tabelle uniche con riferimenti e breve nota su esclusioni, casi limite e prova.
- **Medio**. Cataloghi e matrice di copertura distinti per area, condizioni più articolate e proprietari espliciti delle dipendenze.
- **Complesso**. Separare sezioni versionate per dominio e custodia, dichiarare dipendenze e compatibilità, coordinare criteri trasversali, soglie e contratti. Una vista aggregata indica fonte e revisione di ogni dato.

La copertura dei dati O e C attivi rimane necessaria. Il PRD possiede gli obiettivi operativi, i requisiti, le priorità, i vincoli di prodotto, i criteri e le soglie pertinenti. Vision mantiene identità e finalità. Gli altri artefatti citano il PRD esatto secondo la [matrice WP-009](../TRACCIABILITA.md) e le [interfacce](../INTERFACCE-P01-P04.md). Un cambio viene governato nella fonte competente.
