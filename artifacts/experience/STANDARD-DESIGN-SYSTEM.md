# Standard Design System

Proposta WP-011/P02-R1. Il DS governa presentazione e identità, criteri di uso, coerenza dei controlli, risorse, componenti e regole di resa. Il Flow conserva l’autorità sugli effetti e sugli stati osservabili, il PRD su obblighi e soglie. Il [profilo strutturale WP-009](../STANDARD.md) determina il riferimento comune. [Template](TEMPLATE-DESIGN-SYSTEM.md)

| Livello | Responsabilità | Regola di tracciamento |
| --- | --- | --- |
| Design Principles | Intenti di progettazione e compromessi motivati per attori e vincoli | Attribuire requisito, obiettivo, decisione o ipotesi e spiegare effetti |
| Design Foundations | Regole di percezione, significato, impaginazione e coerenza per il canale | Per ogni scelta applicabile registrare condizione, valore o riferimento, alternative e criterio d’ispezione |
| Primitive Token | Valore atomico esplicito, con tipo, unità e profilo | Può essere citato da semantic token. Conserva ruolo di valore |
| Semantic Token | Ruolo contestuale come testo, superficie, attenzione, successo o attesa | Alias a primitiva o valore autorizzato per tema, con fallback motivato |
| Component Token | Punto di configurazione di un componente quando serve isolare un’eccezione | Riferisce un semantic token o eccezione motivata. Il componente conserva responsabilità |
| Component, variant e state | Elemento, differenza ammessa e risposta di presentazione a condizione Flow | Riferire CMP, regola, variante e token esatti per punto d’uso |
| Pattern e layout | Pattern combina più componenti per una necessità ricorrente. Layout ordina contenuto e relazioni di spazio, anche responsivamente | Documentare caso, zone e priorità. Rinvio alle superfici e agli effetti Flow |
| Motion e accessibilità | Regole di segnale temporale e percezione/uso, su ruoli, stati, canali e limiti | Riferire trigger, output e verifiche. La resa rispetta il contratto Flow e il criterio PRD |

## Design foundations

| Famiglia | Che cosa registrare e quando |
| --- | --- |
| Colore e temi | Palette, ruoli semantici, associazioni a stati, coppie testo/sfondo, contrasto previsto, temi chiari o scuri supportati e alternativa non cromatica |
| Tipografia e gerarchia | Ruoli di testo, scala, famiglia o vincolo di sistema se pertinente, ordine, peso, leggibilità e adattamento |
| Spaziatura, griglie, dimensioni e densità | Unità e regole per allineamento e raggruppamento, dimensioni d’uso relative al canale e comportamento quando spazio o testo variano |
| Forme, bordi e raggi | Ruolo, coerenza, identificabilità, limiti di densità e contrasto dove applicabile |
| Elevazione, ombre e materiali | Funzione di separazione o profondità, alternative in modalità ridotte o tema, eventuali limiti di resa |
| Iconografia e illustrazioni | Intento, sistema di significati, accordo con testo ed etichette, origine e condizione decorativa o informativa |
| Adattabilità | Regole a dimensione, orientamento, dispositivo, modalità, input o canale diversi. Se layout visivo non applicabile, definire ordine e densità del messaggio del canale |

Nessuna palette, dimensione o durazione universale. La scheda O include meta, principi, profilo, regole pertinenti, fonti, limiti, tracciabilità e storia. I cataloghi, temi, motion e allegati sono C dove il fatto li rende attivi. Per un canale senza grafica usare un DS minimo con convenzioni di presentazione testuale, sonora o strutturata e motivare le famiglie escluse. [Token](TOKEN.md) · [Componenti](COMPONENTI.md) · [Motion](MOTION.md) · [Accessibilità](ACCESSIBILITA.md)
