# Registro delle decisioni

Questo registro è la fonte di riferimento per le decisioni architetturali e metodologiche. Ogni voce identifica il Work Package, la motivazione e l’effetto di una futura revisione. Le decisioni sostituite rimangono consultabili con il riferimento alla voce che le supera.

| ID | WP | Decisione e motivazione | Reversibilità e impatto |
| --- | --- | --- | --- |
| DEC-001 | WP-001 | Inizializzare un repository indipendente in `ex`, con ramo iniziale `main` e senza template Git. In questo modo SDP ha un perimetro e una cronologia propri, e l’inizializzazione evita i file di esempio di Git. Registrare la Foundation in un commit locale. | Nome del ramo e template sono scelte reversibili. Il confine del repository e il commit iniziale costituiscono la base della cronologia. Un trasferimento nel repository padre richiederebbe una migrazione. |
| DEC-002 | WP-001 | Tenere in radice i documenti trasversali e usare `work-packages/` e `reports/` per i documenti legati alle singole consegne. In questa fase sono sufficienti un indice dei WP e un registro delle decisioni in Markdown. | Reversibile con spostamento dei file e aggiornamento dei collegamenti. |
| DEC-003 | WP-001 | Identificare i Work Package con `WP-NNN`, in sequenza da `WP-001`, e usare lo stesso numero nel nome dei rapporti. Identificare le decisioni con `DEC-NNN`. Gli identificativi rendono rintracciabili le consegne e le decisioni anche quando i titoli cambiano. | La convenzione è modificabile. Cambiare identificativi già assegnati può rompere riferimenti nei documenti e nella cronologia. |
| DEC-004 | WP-001 | Usare l’italiano per la documentazione e conservare in inglese il nome del progetto, i titoli ufficiali dei Work Package e i nomi dei file richiesti. | Reversibile. Una traduzione richiederebbe aggiornare la documentazione e mantenere coerenti i termini. |
| DEC-005 | WP-001 | Registrare la versione Foundation nel documento di stato e nel changelog, con un commit Git locale come riferimento storico. | Reversibile. Un tag può essere aggiunto in seguito alla revisione, se richiesto. |
