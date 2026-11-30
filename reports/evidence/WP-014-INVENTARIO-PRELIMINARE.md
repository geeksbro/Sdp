# Inventario preliminare per WP-014

Prodotto da WP-013 come materiale per un futuro mandato. P04, Implementation Plan Standard e G-004 sono candidati. L’eventuale ingresso WP-014 richiede adozioni, identità e mandato propri. Le verifiche qui elencate sono da eseguire.

| Catena | Protocollo | Fonte di autorità | Quality Gate |
| --- | --- | --- | --- |
| Inizio | [P00](../../protocols/P00-product-initiation.md) | [Product Vision e registri](../../protocols/p00/TEMPLATES.md#product-vision-e-registri-di-lavoro) | [G-000](../../protocols/p00/G0-CONCEPT-REVIEW.md) |
| Requisiti | [P01](../../protocols/P01-requirements-engineering.md) | [PRD Standard](../../artifacts/prd/STANDARD.md) | [G-001](../../protocols/p01/G001-REQUIREMENTS-REVIEW.md) |
| Esperienza | [P02](../../protocols/P02-experience-design.md) | [Flow Standard](../../artifacts/experience/STANDARD-FLOW.md), [DS Standard](../../artifacts/experience/STANDARD-DESIGN-SYSTEM.md) | [G-002](../../protocols/p02/G002-DESIGN-REVIEW.md) |
| Architettura | [P03](../../protocols/P03-technical-architecture.md) | [TRD Standard](../../artifacts/architecture/STANDARD-TRD.md), [Data Standard](../../artifacts/architecture/STANDARD-DATA.md) | [G-003](../../protocols/p03/G003-ARCHITECTURE-REVIEW.md) |
| Pianificazione | [P04](../../protocols/P04-implementation-planning.md) | [Plan Standard](../../artifacts/planning/STANDARD-PLAN.md) | [G-004](../../protocols/p04/G004-IMPLEMENTATION-READINESS-REVIEW.md) |

## Dipendenze, invarianti e prove da predisporre

| Area | Invariante o rischio | Prova futura richiesta |
| --- | --- | --- |
| Autorità | Adozione, chiusura del gate, DoR e mandato operativo restano distinti | Percorso integrato Vision→Plan su revisioni vigenti, tentativo senza mandato e caso di baseline esistente ma respinta |
| Titolarità | Vision e sei artefatti rimangono fonti distinte | Seguire requisito e criteri in andata e ritorno fino ai test pianificati, senza duplicare decisioni |
| Versioni e cambi | Nessun riuso automatico dopo cambio di requisiti, Flow/DS, contratti o dati | Delta a monte, propagazione L17/L27, impatto sulle unità, rifiuto di evidenza precedente e corretta ripianificazione |
| Semantica temporale | Stato precedente, evento, rivalutazione, effetto e risultato distinti | Varianti CTR-EMPTY e CTR-READ, riposo, ritardo, errore e buona fonte. Esplorare ingressi concorrenti e recuperi fittizi |
| Dati e integrazione | Commit e identità, correlazione, accessi e dati attribuiti | Turni da consultazione a salvataggio e recupero. Ritiri da consenso a ripetizione, callback concorrente, idempotenza, audit e verifica di accesso fittizia |
| Prerequisiti | Nessun attraversamento di prova empirica o veto irrisolto | Piano favorevole condizionato e piano negativo che tenta un bypass. Mostrare differenza fra ispezione documentale e prova di esecuzione |
| Handoff | Il destinatario risolve con contesto minimo esatto, autorità e limiti | Ripresa tra persone o agenti, staleness, prova riservata e unità con fonti mancanti |
| Indipendenza | RM-009-01, contributo materiale e autorità effettiva | Caso personale con unico umano in conflitto, approvazione separata e verifica di RV indipendente. Provider diverso come dato insufficiente |

[Osservazioni OBS-020–022](WP-013-OSSERVAZIONI.md) · [RM-009-01](WP-009-INDIPENDENZA.md) · [Titolarità e dipendenze WP-009](../../artifacts/DIPENDENZE.md)

## Portabilità, limiti e condizioni di release

- Ripetere CLI e mutazioni con Python 3.10 e versioni correnti nei profili autorizzati, inclusi Windows e almeno un ambiente con percorsi e impostazioni diverse. Verificare line endings, Unicode, archivi, link, assenza di prerequisiti di rete e conservazione dei digest. Registrare ogni ambiente effettivamente esercitato.
- I validatori trattano struttura, riferimenti e casi fittizi. Non concludono su qualità semantica generale, prove empiriche o atti umani. Rivedere a mano i casi ambigui e i falsi positivi, oltre alla convalida automatica. Per una release richiedere identità/digest, baseline coerente, registri e risultati riproducibili, portabilità, esito indipendente, atto di approvazione e mandato di pubblicazione.
- Conservare la release v0.1.0, gli ZIP revisionati e i casi negativi. L’inventario non assegna stati o autorizzazioni al futuro WP-014.
