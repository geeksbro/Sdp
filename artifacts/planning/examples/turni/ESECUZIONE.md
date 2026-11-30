# Esecuzione illustrativa P04 — Turni personali su iOS

**Simulazione documentale.** Tutti gli atti, ruoli e casi sono fittizi. Le unità e le prove di prodotto sono future e il piano non attribuisce un titolo operativo. [Implementation Plan](PLAN.md) · [Dossier](DOSSIER.md) · [Fixture ETS](../FIXTURES.json)

## E1 Identità e quadro

`turni-fixture::E-P04-401`, mandato `turni-fixture::MAN-013@1`, piano `turni-fixture::ART-007@2`. GR `turni-fixture::GR-401-P04`, G-004 0.1.0 WP-013/P04-R1. Snapshot `turni-fixture::SNAP-401-P04` ordine 60, premesse a giudizio. AV/RA e verifica IE assegnati. RV/AP distinti da IE quando intervengono.

## E2 Applicabilità e ingresso

Vision, PRD, Flow, DS, TRD e Data Architecture adottati e atti simulati risolti. RA registra TE00, TE01, TE02 nel perimetro ordinario. La conoscenza incompleta dei campi limita l’attuabilità, con owner e stop espliciti.

## E3 Risultati dei controlli

[Metodi G-004](../../../../protocols/p04/G004-IMPLEMENTATION-READINESS-REVIEW.md). Le righe attive riferiscono VFY-4nn, EV-4nn e VR-4nn. L08 indica il Plan esatto per l’ispezione e L07 il criterio. L09–L13 collegano osservazione, risultato e GR.

| Check | Osservazione | Giudizio e contributo |
| --- | --- | --- |
| CHK-01 | MAN-013@1 consente pianificazione sul perimetro locale. Titolo operativo futuro assente. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-02 | Vision, PRD, Flow, DS, TRD e Data Architecture adottati nel caso, con atti risolti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-03 | Baseline e revisioni esatte, riscontro L27 per ogni fonte pertinente. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-04 | Consultazione e correzione esistenti, nessun inserimento, cancellazione o sincronizzazione. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-05 | Cinque requisiti coperti dalle unità e dalle verifiche corrispondenti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-06 | Sei esiti distinti con owner, prova, deliverable e stop verificabili. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-07 | Tre livelli locali, prove esplorative prima dello store e due slice verificabili. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-08 | Grafo senza cicli. Dipendenze tecniche e prerequisiti documentali ed empirici distinguibili. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-09 | Ordine pone PoC e mappa dati prima dell’uso dello store e delle prove dipendenti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-10 | P-DATI-A e P-COMMIT-A hanno responsabile, riscontro e stop vincolante. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-11 | UNIT-PREP è documentalmente pronta. UNIT-POC è condizionata. UNIT-STORE resta bloccata. Nessuna è autorizzata. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-12 | Output e criteri DoD attestabili dopo operazioni future autorizzate. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-13 | Punti INT-P01/02 prima della congiunzione, con esiti per singola slice. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-14 | Confini vista separati, integrazione su store stabile. Base conservata per ripristino. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-15 | VFY-470–477 indicano futuro oggetto, metodo ed evidenza con L07 e L27. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-16 | Regressioni attraversano contratti, entità, invarianti, accessibilità e feedback. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-17 | Rischi attribuiti. Stime ignote con condizioni di riesame, senza date arbitrarie. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-18 | P-COMMIT-A è condizione empirica. Nessuna prova futura è già riuscita. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-19 | Tracce da Vision a unità, contratti, invarianti e verifiche. Contesto minimo risolvibile. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-20 | Owner distinti per fonti e giudizi. Il piano non assegna autorità operativa. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-21 | Pause vincolanti a prerequisiti, condizioni e scope. Riesame della validità prima di riprendere. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-22 | Profilo semplice con incrementi brevi e nessuna integrazione esterna. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-23 | OBS-021 e OBS-022 attribuite. Mappa campi richiesta via CR-DATI-A e arresto efficace. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-24 | Il dossier anticipa handoff con ricevuta separata. Il contesto resta riferito al piano esatto. | A · PASS, VALID, sufficiente, SOSTENUTO |

## E4 Trattamenti eccezionali

Il piano registra un impedimento per l’eventuale attuazione di unità dipendenti, senza affermare perdita della validità del piano. P-DATI-A e P-COMMIT-A richiedono riscontri prima della futura attività pertinente. G-004 resta inderogabile.

## E5 Aggregato e interfaccia

AG07 PASS, 24 sostenuti. PRO sostiene l’inoltro. REV-401-P04 e APP-401-P04 simulati sostengono TE07/TE09, e RA registra TE12 fino a E6 POSITIVO. Le unità e le prove restano future, con prontezza documentale distinta.

## E6 Registrazione e storia

L14 fissa mandato, baseline, fonti, Plan e GR sullo Snapshot. L15 lega DC-401-P04. APP-401-P04 e REV-401-P04 riferiscono il Plan con L22/L21. Il PO ha espresso vincoli senza redigere il piano o produrre prove. Il dossier anticipa handoff limitato alla lettura.

### Traccia, readiness e variazioni

Vision → PRD (L27), requisiti e criteri (L01/L02 in PRD) → Flow/DS → TRD/Data → Plan esatto (L27) → UNIT e VFY (contenuto e L07/L27). REQ-102@1/CA-02@1 → INT-SAVE e feedback DS → CTR-EDIT e INV-01/02 → UNIT-STORE/EDIT → VFY-472/473/475. Da UNIT-READ si risale a CTR-READ e alla fonte tramite REQ-001.

UNIT-PREP ha DoR disponibile sul quadro. UNIT-POC è condizionata alla preparazione e UNIT-STORE alle condizioni P-DATI-A/P-COMMIT-A. Le slice e l’integrazione restano ferme per gli stessi vincoli indiretti. Tutte le unità sono senza mandato d’implementazione. Per un cambio, CR-DATI e le [osservazioni](../../../../reports/evidence/WP-013-OSSERVAZIONI.md) selezionano Plan, dati, contratti e prove esposte (L17). Conservare esiti e quadro prima di ripianificare.
