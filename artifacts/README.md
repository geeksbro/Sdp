# Product Context Architecture

**Candidato WP-009 per SDP v0.2.0.** L’architettura propone un profilo documentale comune per PRD, Application Flow, Design System, TRD, Data Architecture e Implementation Plan. La Product Vision resta prodotta e governata da [P00](../protocols/P00-product-initiation.md). La visione adottata fornisce direzione e confini. I sei artefatti stabiliscono i riferimenti che un agente può usare per un determinato giudizio o incarico. Autorità, transizioni, evidenze e decisioni rimangono nelle fonti Foundation.

## Strati e confini

| Strato | Fonte e responsabilità |
| --- | --- |
| Governo | Master Protocol e baseline normativa stabiliscono autorità e vigenza. PS disciplina la redazione dei protocolli. LC registra fasi e guardie, QG giudizi per passaggio, ETS identità e fondamento |
| Documento di prodotto | Standard e schede dei tipi stabiliscono responsabilità e punti di collegamento. Una versione compilata contiene i fatti di un solo progetto, con provenienza propria |
| Lavoro autorizzato | I protocolli producono, verificano e mantengono documenti. Il mandato definisce quale lavoro si può svolgere. Snapshot e atti umani mantengono la propria identità |
| Consultazione | Baseline di prodotto e indice permettono lettura selettiva. Le proiezioni sono rigenerabili dai riferimenti autorizzati e dichiarano la versione della fonte |

La proposta introduce un profilo strutturale comune, subordinato alla Foundation, con efficacia eventuale dopo gli atti competenti. Aggiunge le informazioni che servono per coordinare più documenti, senza introdurre stati, ruoli o tipi di relazione ETS. Una nuova norma trasversale autonoma ripeterebbe identità, versioni, cambi e controlli già trattati. Schemi completamente indipendenti renderebbero più difficile costruire una baseline coerente. [Standard comune](STANDARD.md) · [Glossario](GLOSSARIO.md)

## Navigazione

- [Catalogo e fonti autorevoli](CATALOGO.md)
- [Dipendenze e analisi d’impatto](DIPENDENZE.md) · [Tracciabilità ETS](TRACCIABILITA.md)
- [Baseline di prodotto](BASELINE.md) · [Context Loading](CONTEXT-LOADING.md)
- [Interfacce P01–P04](INTERFACCE-P01-P04.md) · [Proporzionalità](PROPORZIONALITA.md)
- [Caso A · Turni personali](examples/CASO-A-TURNI.md) · [Caso B · Ritiri coordinati](examples/CASO-B-RITIRI.md)

## Repository

Nella v0.2.0, `artifacts/` ospita il profilo comune e, quando autorizzati, gli standard specifici, i template, le istruzioni, gli esempi e i criteri di conformità, per tipo. Le guide o gli esempi brevi possono condividere il documento del tipo. `protocols/` mantiene i protocolli canonici PS. `quality/`, `evidence/` e `lifecycle/` restano riferimenti distinti. I gate associati possono essere collegati all’area del protocollo, come G-000. `reports/` ospita riscontri e consegne, `work-packages/` gli atti e l’indice, `docs/` le guide e roadmap. Qui gli esempi sono fittizi e parziali. I documenti compilati, gli indici di Baseline e le prove operative di un prodotto appartengono al repository o alla custodia autorizzata di quel prodotto.
