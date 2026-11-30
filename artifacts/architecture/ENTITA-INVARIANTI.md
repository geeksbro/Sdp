# Entità, relazioni e invarianti

Un’entità descrive un oggetto concettuale. Un attributo descrive una proprietà. Un identificativo conserva equivalenza tra versioni dove richiesto. Una relazione lega entità con ruolo e cardinalità minima/massima in ambo i versi. Un vincolo delimita valori, relazioni o cambi. Un’enumerazione identifica significati ammessi. Un derivato dichiara funzione e fonte.

| Tipo di dato | Come specificarlo |
| --- | --- |
| Obbligatorio | Presente per le condizioni definite, con gestione dell’assenza e origine risolvibile |
| Facoltativo | Ammessa distinzione esplicita tra valore assente e presente. Anche l’assenza può avere significato |
| Sconosciuto | Significato diverso da assenza o da default. Definire chi e quando può risolverlo |
| Temporaneo e persistente | Durata, custodia e condizioni di ricostruzione o conservazione |
| Sensibile | Classificazione, motivo, ruoli e portata delle operazioni ammesse |

Per attributo esplicitare significato, tipo, unità, precisione, nullabilità, default o motivo di assenza, unicità, riferimenti, tempo (es. istante, data civile o intervallo), sensibilità e provenienza. Nella specifica logica motivare dove si risolve l’identità e cosa accade in caso di collisione. La vista fisica è una scelta successiva o una rappresentazione già decisa nel TRD con mapping esplicito.

Un’invariante INV esprime una regola verificabile indipendente dalla UI, con identità, fonte, entità, campo, applicatore, punto di commit o rifiuto, esito di recupero, verificatore e prova. Esempi di famiglie sono integrità referenziale, unicità, intervalli, coerenza tra entità, conservazione dell’identità, aggiornamento intero, massimo un effetto e perdita ammessa. Presentazione offre feedback e controlli rapidi. Il dominio conserva validazione autorevole degli effetti e la persistenza applica vincoli, identità e commit quando pertinenti. Una scrittura concorrente, incompleta o duplicata richiede comportamento e prova in condizioni esplicite.

Per ogni dato richiesto dal Flow risolvere fonte logica o derivazione e proprietà di freschezza. Valutare la copertura anche al contrario per minimizzare dati inutilizzati. [Contratti](CONTRATTI.md)
