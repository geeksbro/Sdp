# Standard Technical Requirements Document

Proposta WP-012/P03-R1. Il TRD governa l’organizzazione tecnica, i contratti, i componenti, i confini, le tecnologie e le decisioni ingegneristiche. Applica il [profilo comune WP-009](../STANDARD.md). I dati O sono obbligatori, C sono necessari quando la condizione è attiva, F sono facoltativi. Il compilatore usa riferimenti esatti a fonti autorevoli. [Template](TEMPLATE-TRD.md)

| Sezione | Classe e minimo |
| --- | --- |
| Identità e fonti | O · tipo e ART@rev, prodotto e custodia, assegnazioni, scope, redazione, ordine, baseline, vincoli autorizzati, storia. C · adozione, atti, delta e prove quando intervenuti |
| Requisiti e modello di responsabilità | O · PRD, soglie, Flow e DS applicabili, responsabilità tecniche e ragioni. Per quanto inapplicabile indicare fatto e fonte |
| Decomposizione | O · contesto, domini, componenti, confini, responsabilità, dipendenze, controllo, dati e condizioni di errore. C · sistemi esterni, separazione di processo, integrazioni, concorrenza |
| Contratti e qualità | O · parti, versioni, precondizioni, operazioni, input, esiti, responsabilità, metodo e criteri. C · autorizzazioni, proprietà asincrone, compatibilità, fallimenti e limiti di servizio pertinenti |
| Tecnologie, ADR e fattibilità | O · criteri, scelta e alternative, dipendenze/versioni quando rilevanti e questioni con risoluzione. C · ADR separato, prove empiriche realmente eseguite, licenze o costi esterni |
| Dati e sicurezza | O · riferimenti alla Data Architecture, meccanismi responsabili, confini di fiducia e limiti. C · credenziali, segreti, autorizzazioni, audit, infrastrutture, recupero |
| Interfaccia e rischi | O · limiti e informazioni per P04, piani di prova, blocchi, decisioni aperte e responsabilità. F · diagrammi derivati con fonte |

## Istruzioni di compilazione

1. Fissare baseline, input e perimetro. Associare ogni requisito pertinente a componente, contratto o scelta autorizzata. Se la tecnologia produce un effetto diverso dal PRD, registrare il conflitto e riportare proposta motivata all’autorità PRD.
2. Descrivere componenti e interfacce a un livello in cui proprietà di qualità, errori, dipendenze e cambi hanno responsabili. Lasciare all’implementazione le decisioni locali compatibili con contratti e invarianti adottati.
3. Per ogni NFR pertinente risolvere fonte, condizioni, soglia o criterio, soluzione proposta, verifica futura e responsabile. Esplicitare requisiti trasversali e controlli locali su prestazioni, affidabilità, disponibilità, sicurezza, riservatezza, integrità, accessibilità, offline, scalabilità, energia, recuperabilità, manutenzione e osservabilità. Budget interni motivati possono derivare dalle soglie. La soglia di prodotto rimane nel PRD.
4. Analizzare tecnologia e fattibilità con le [regole dedicate](FATTIBILITA.md). Fissare rischi, dipendenze e novità. Identificare i problemi che impediscono il giudizio e quelli trasmissibili a P04 con condizioni esplicite.

Profilo semplice con tabella di moduli e responsabilità, pochi contratti e fonti locali. Profilo medio con vista contesto, confini, contratti per dominio e responsabilità per NFR. Profilo complesso con viste per distribuzione, dipendenze, canali e fiducia, contratti indipendenti e relativa compatibilità. La profondità segue rischio e responsabilità. [Proporzionalità](../PROPORZIONALITA.md)
