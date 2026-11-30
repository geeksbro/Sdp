# Esecuzione illustrativa P04 — Ritiri coordinati

**Simulazione documentale.** Tutti gli atti, ruoli e casi sono fittizi. Le unità e le prove di prodotto sono future e il piano non attribuisce un titolo operativo. [Implementation Plan](PLAN.md) · [Dossier](DOSSIER.md) · [Fixture ETS](../FIXTURES.json)

## E1 Identità e quadro

`ritiri-fixture::E-P04-401`, mandato `ritiri-fixture::MAN-013@1`, piano `ritiri-fixture::ART-007@2`. GR `ritiri-fixture::GR-401-P04`, G-004 0.1.0 WP-013/P04-R1. Snapshot `ritiri-fixture::SNAP-401-P04` ordine 60, premesse a giudizio. AV/RA e verifica IE assegnati. RV/AP distinti da IE quando intervengono.

## E2 Applicabilità e ingresso

L’istanza amministrativa E-P04-400 sulla coppia tecnica @2 si ferma in E0 con AVV falsa. Il FAIL G-003 e l’annullamento originali sono conservati. La distinta coppia correttiva @3 è adottata nella simulazione. Solo il nuovo mandato P04 sulla base @3 consente TE01 e TE02 per questa istanza.

## E3 Risultati dei controlli

[Metodi G-004](../../../../protocols/p04/G004-IMPLEMENTATION-READINESS-REVIEW.md). Le righe attive riferiscono VFY-4nn, EV-4nn e VR-4nn. L08 indica il Plan esatto per l’ispezione e L07 il criterio. L09–L13 collegano osservazione, risultato e GR.

| Check | Osservazione | Giudizio e contributo |
| --- | --- | --- |
| CHK-01 | MAN-013@1 autorizza solo pianificazione. La distinta coppia tecnica @3 è adottata nella simulazione. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-02 | Baseline di esperienza e architettura vigente. Il FAIL storico @2 è conservato. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-03 | Versioni pertinenti risolte in un quadro distinto. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-04 | Scope circoscritto a richiesta, ruoli, recupero e verifica. Esclusioni mantenute. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-05 | Sei requisiti coperti e criteri collegati a prove future. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-06 | Sei unità attribuite con output, responsabile e limiti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-07 | Separati dominio, ruoli, confine esterno, prova, preparazione e integrazione. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-08 | Il grafo dichiara il prerequisito empirico. La violazione della sua precedenza è valutata nel controllo successivo. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-09 | La sequenza candidata antepone UNIT-RETRY al riscontro prodotto da UNIT-PROVE. | A · FAIL, VALID, sufficiente, NEGATIVO |
| CHK-10 | P-VECTOR è documentato, ma la proposta ne disattiva lo stop prima di UNIT-RETRY. | A · FAIL, VALID, sufficiente, NEGATIVO |
| CHK-11 | DoR applicata ai fatti dichiarati. UNIT-PREP pronta senza titolo operativo. Le unità dipendenti restano condizionate o bloccate. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-12 | DoD futura con output, prove, evidenza, regressioni e condizioni. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-13 | Integrazioni incrementali per ruolo, dominio e contratto esterno. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-14 | Prove prima/dopo, restore condizionale e parallelo su confini separati. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-15 | Piani di compatibilità, persistenza, sicurezza, concorrenza e integrazione senza risultati anticipati. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-16 | Regressioni su contratti, dati, invarianti, permessi, continuità e migrazione. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-17 | Tre ruoli di lavoro, rischio residuo attribuito e stime rese ignote. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-18 | Una fattibilità ancora indeterminata del vettore viene aggirata dalla sequenza proposta. | A · FAIL, VALID, sufficiente, NEGATIVO |
| CHK-19 | Catena dal PRD e dall’esperienza alle unità con fonti, criteri, versioni ed esiti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-20 | Autorità per prove e sviluppo sempre separate dal mandato P04. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-21 | Il piano candidato consente un’operazione prima che P-VECTOR sia risolto. | A · FAIL, VALID, sufficiente, NEGATIVO |
| CHK-22 | Profilo complesso con ruoli, integrazione esterna e confini di fiducia. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-23 | OBS-021/022 attribuite. CR-DATI-B mantiene lo stop per dati non risolti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-24 | Il dossier conserva revisioni, handoff condizionato e storia negativa. | A · PASS, VALID, sufficiente, SOSTENUTO |

## E4 Trattamenti eccezionali

IMP-401-P04 registra il bypass di P-VECTOR. L’eventuale correzione rende vincolante la prova e ripianifica la precedenza, con nuovo giudizio competente. TI01 registra la causa. TI02 e TE17 sono possibili solo con riscontri e titolo su un’esecuzione aperta.

## E5 Aggregato e interfaccia

AG02 FAIL, 20 sostenuti e quattro negativi. TE03 negata. Il PO annulla con atto simulato DC-401-P04 via TE14 e RA registra TE13 ed E6 ANNULLATO. Limiti, riscontri e causa conservati.

## E6 Registrazione e storia

L14 fissa mandato, baseline, fonti, Plan e GR sullo Snapshot. L15 lega DC-401-P04. L24 collega il difetto a IMP-401-P04. L12 riferisce CHK-09 quale fondamento diretto dell’atto. Il dossier conserva il piano candidato con cause e limiti e non è una ricevuta di esecuzione.

### Traccia, readiness e variazioni

Vision → PRD (L27), requisiti e criteri (L01/L02 in PRD) → Flow/DS → TRD/Data → Plan esatto (L27) → UNIT e VFY (contenuto e L07/L27). REQ-205@2/CA-05@2 → INT-RETRY e condizioni di stato DS → CTR-RETRY e INV-02 → UNIT-PROVE e UNIT-RETRY → VFY-471/476. L07 e L27 fissano i riferimenti del piano, nessun esito anticipato.

UNIT-PREP ha DoR disponibile sul quadro. UNIT-PROVE è condizionata. UNIT-CORE e UNIT-RETRY sono fermate da condizioni correnti, indipendentemente dal tentativo di aggirarle nel piano. Tutte le unità sono senza mandato d’implementazione. Per un cambio, CR-DATI e le [osservazioni](../../../../reports/evidence/WP-013-OSSERVAZIONI.md) selezionano Plan, dati, contratti e prove esposte (L17). Conservare esiti e quadro prima di ripianificare.
