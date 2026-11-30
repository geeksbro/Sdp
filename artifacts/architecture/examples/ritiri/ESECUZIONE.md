# Esecuzione illustrativa P03 — Ritiri coordinati

**Simulazione.** Tutti gli atti umani, incarichi, dati di prodotto e risultati documentali di caso sono fittizi. [TRD](TRD.md) · [Data Architecture](DATA.md) · [Fixture ETS](../FIXTURES.json)

## E1 Identità e quadro

`ritiri-fixture::E-P03-301`, mandato `ritiri-fixture::MAN-012@1`, coppia `ritiri-fixture::ART-005@2` e `ritiri-fixture::ART-006@2`. GR `ritiri-fixture::GR-301`, G-003 0.1.0 WP-012/P03-R1. Snapshot `ritiri-fixture::SNAP-301` ordine 60, premesse a giudizio. AV/RA e verifica IE assegnati. RV e AP distinti da IE quando intervengono.

## E2 Applicabilità e ingresso

Sul design storico @2, l’istanza amministrativa E-P03-300 si ferma in E0 con AVV falsa. G-002 FAIL e annullamento sono conservati. La distinta coppia correttiva @3 è adottata nella simulazione, con nuovo titolo P03 e ingresso accertato. RA registra TE00, TE01, TE02 nel perimetro ordinario complesso.

## E3 Risultati dei controlli

[Metodi G-003](../../../../protocols/p03/G003-ARCHITECTURE-REVIEW.md). Le righe attive riferiscono VFY-3nn, EV-3nn e VR-3nn. L08 indica oggetti documentali e L07 criteri. L09–L13 collegano osservazione, risultato e GR.

| Check | Osservazione | Giudizio e contributo |
| --- | --- | --- |
| CHK-01 | Mandato MAN-012@1 e distinta coppia correttiva @3 adottata nella simulazione. La coppia @2 resta respinta. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-02 | Sei requisiti adottati mappati a contratti, entità, responsabilità e piani. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-03 | CTR-RETRY usa una nuova chiave quando l’esito è ignoto. Contraddice il ritento sicuro di INT-RETRY. | A · FAIL, VALID, sufficiente, NEGATIVO |
| CHK-04 | Le regole DS di ruoli, messaggi, stati e campi minimi sono riferite con la versione corretta. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-05 | Confini di client, servizio, persistenza e vettore distinti con accessi attribuiti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-06 | Responsabilità affidate ai sei componenti e ai rispettivi proprietari. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-07 | Una nuova chiave dopo timeout può produrre una seconda assegnazione. CTR-RETRY non è compatibile con CON-301. | A · FAIL, VALID, sufficiente, NEGATIVO |
| CHK-08 | Le dipendenze documentali e di controllo sono acicliche. La regola candidata di invio resta difettosa ed è trattata in CHK-07. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-09 | DEC-501 ha alternative, criterio e controesempio documentato. DEC-502 delimita la scelta tecnica locale. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-10 | Soglia 30 s di stato provvisorio conservata. Nessuna misura effettiva. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-11 | Il caso sintetico consente giudizio sul contratto. Fattibilità e misure operative rimangono da provare. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-12 | Entità, titolari, tipi e cardinalità definiscono richieste, tentativi e audit. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-13 | INV-02 richiede chiave stabile ed esito accertato. Il meccanismo candidato CTR-RETRY viola entrambe le condizioni. | A · FAIL, VALID, sufficiente, NEGATIVO |
| CHK-14 | Fonti locali ed esterne, commit intero e recupero attribuiti nella Data Architecture. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-15 | MIG-01 è un piano con backup, backfill, ripresa e verifica. Nessuna migrazione eseguita. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-16 | Ruoli, segreti senza valori in configurazione e proiezione audit minima sono progettati. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-17 | Il recupero locale non risolve l’impegno esterno già accettato. Il ritento dopo timeout non preserva un esito utilizzabile. | A · FAIL, VALID, sufficiente, NEGATIVO |
| CHK-18 | Contratti, ADR, entità, invarianti e verifiche collegati alle fonti adottate. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-19 | Quadro distinto per coppia adottata @3 e precedente G-002 negativo @2. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-20 | Profilo complesso con ruoli, scambio e rischi. La persistenza e l’integrazione hanno custodie distinte. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-21 | Prove documentali e piani di test e migrazione distinti con L08/L27. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-22 | Storico Flow/DS @2 conservato. Correzione d’ingresso e riesame di modifiche tecniche tracciati. | A · PASS, VALID, sufficiente, SOSTENUTO |

## E4 Trattamenti eccezionali

IMP-301-P03 registra la violazione di INV-02 e PRD. Per nuovo giudizio occorrono correzione autorizzata, verifica esito e chiave stabile sul retry. La rimozione della causa e la ripresa passano da TI02 e TE17 sulle condizioni pertinenti. G-003 non ammette copertura eccezionale.

## E5 Aggregato e interfaccia

AG02 FAIL, 18 sostenuti e quattro negativi. TE03 negata. Il PO annulla con atto simulato DC-301-P03 via TE14 e RA registra E6 ANNULLATO via TE13. Rischio, decisione proposta e pendenze conservati.

## E6 Registrazione e storia

L14 fissa mandato, baseline, riferimenti, versioni e GR sullo Snapshot. L15 lega DC-301-P03. L24 collega il difetto tecnico a IMP-301-P03. L12 riferisce il risultato CHK-07 quale fondamento diretto dell’atto. Le condizioni residue sono registrate.

### Traccia e piani

Da Vision `ritiri-fixture::ART-001@1` a PRD `ritiri-fixture::ART-002@3` con L27 e con fonti e criteri L01/L02 del PRD. REQ-205@2/CA-05@2 → Flow INT-RETRY → CTR-RETRY → CMP-CARRIER → DEC-501 → ENT-TENTATIVO → INV-02 → CHK-07/13 e piani VFY-364/366. Inversamente, rifare la traccia da prova o regola al criterio e alla fonte. VFY-360 e seguenti identificano piani con L07 e dipendenza L27. L08 si aggiunge quando l’oggetto specifico è identificabile. Nessuna prova futura è già eseguita.

### Cambi e impatto

Delta che richiederebbe proposta PRD. Se una futura prova accertasse che il vettore non permette identità persistente ed esito risolto, una soluzione di prodotto alternativa potrebbe ammettere riconciliazione manuale o rivedere il perimetro del ritento. CHANGE-B-P01 registra il quesito, il controesempio e la proposta da inviare a P01 con inerzia per i vincoli vigenti. Rivalutare REQ-002/205, Flow, DS, TRD, Data, rischi, CA e piani dopo eventuale atto. Il dossier attuale resta negativo e la modifica resta candidata.
