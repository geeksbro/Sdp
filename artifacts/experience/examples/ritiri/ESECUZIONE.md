# Esecuzione illustrativa P02 — Ritiri coordinati

**Simulazione.** Tutti gli atti e gli incarichi di prodotto sono fittizi. Le osservazioni riguardano il contenuto dei dossier. [Application Flow](FLOW.md) · [Design System](DESIGN-SYSTEM.md) · [Registro strutturato](../FIXTURES.json)

## E1 Identità e quadro

Istanza `ritiri-fixture::E-P02-201`, mandato `ritiri-fixture::MAN-011@1`, coppia `ritiri-fixture::ART-003@2` e `ritiri-fixture::ART-004@2`. GR `ritiri-fixture::GR-201`, G-002 0.1.0 WP-011/P02-R1. Snapshot `ritiri-fixture::SNAP-201` ordine 60, premesse a giudizio. Assistenza AV/RA e verifica IE assegnata. RV e AP distinti da IE quando intervengono.

## E2 Applicabilità e ingresso

Sul PRD storico @2, il tentativo distinto E-P02-200 registra E0 via TE00. TE01 è negata con AVV falsa. Il GR P01 FAIL e l’annullamento restano nel quadro storico. Questa istanza di P02 parte dopo la distinta adozione simulata di PRD @3, con nuovo mandato scelto su @3 e AVV accertata. RA registra TE00, TE01, TE02. Profilo complesso. CHK-11 escluso.

## E3 Risultati dei controlli

Metodi nella [definizione G-002](../../../../protocols/p02/G002-DESIGN-REVIEW.md). Per le righe attive la verifica documentale è VFY-2nn, con riscontro EV-2nn e risultato VR-2nn. Il riscontro è il confronto citato in tabella per gli oggetti fissati nelle relazioni L08. L07 riferisce il CA P02, L09–L13 collegano osservazione, esito e GR.

| Check | Osservazione | Giudizio e contributo |
| --- | --- | --- |
| CHK-01 | PRD @2 resta FAIL e blocca E0. La distinta adozione simulata @3 e MAN-011@1 coprono questa istanza. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-02 | Le sei fonti PRD @3 sono mappate. Il conflitto d’effetto sui dati è rilevato da CHK-07 e CHK-18. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-03 | Normali e alternativi percorribili. Stato provvisorio e finale sono distinti. Rientri da errore e permesso definiti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-04 | Coda, riepilogo, manifesti e audit hanno compiti e responsabilità e ingressi per ruolo. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-05 | Vuoto, attesa, errore, permesso, sessione, conferma ed esito distinguibili nella specifica. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-06 | Esiti tardivi e timeout hanno recupero attribuito al contratto CON-301. La conferma ripetuta non crea secondo invio. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-07 | INT-AUDIT propone indirizzo al revisore e viola REQ-204@1. Il requisito rimane invariato. | A · FAIL, VALID, sufficiente, NEGATIVO |
| CHK-08 | Gerarchia per attore e compiti attribuita come scelta progettuale. Sconosciuta la misura del carico cognitivo in campo. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-09 | Regole Web/app con temi e significati comuni, collocazione distinta per ruolo. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-10 | Il DS riusa tre componenti. Gli alias si risolvono in entrambi i temi e il testo rimane disponibile. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-11 | Il profilo non adotta movimento. Cambi di stato immediati e comando asincrono comunicato con testo. | N · ESCLUSO |
| CHK-12 | Le regole AX-01 e AX-02 coprono tastiera, focus, ruolo e rientro. Prove reali ancora pianificate. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-13 | Profilo complesso con ruoli, canali, custodia indipendente e dipendenza vettore versionata. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-14 | Tracce da PRD @3 a contratti, componenti e prove. Limiti e rischio di conflitto attribuiti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-15 | Coppia sulla nuova baseline @3 e Snapshot distinto dal caso P01 negativo @2. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-16 | Riscontri sull’oggetto documentale e piano futuro di prodotto distinto. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-17 | Riesame tracciato da correzione PRD @2→@3. Conservato FAIL precedente e nuove prove simulate. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-18 | La variante di audit espone un dato fuori ambito e CHK-18 è negativo. Il rientro testuale del manifesto negato è descritto. | A · FAIL, VALID, sufficiente, NEGATIVO |

## E4 Trattamenti eccezionali

Il conflitto di INT-AUDIT genera IMP-201 (TI01). Rimuovere il dato, tenere la traccia esatta, rivalutare Flow, DS, regole accessibili e prove. Accertare TI02 e TE17 solo al verificarsi di condizioni e mandato pertinenti. G-002 non ammette copertura eccezionale.

## E5 Aggregato e interfaccia

AG02 FAIL, 15 sostenuti, due negativi e uno escluso. TE03 negata. Il PO annulla con atto simulato DC-201 (TE14). RA registra E6 ANNULLATO con TE13, mantenendo carenze e pendenze.

## E6 Registrazione e storia

L14 fissa mandato, baseline, PRD adottato, revisioni e GR sullo Snapshot. L15 lega DC-201. L24 collega il rilievo negativo e IMP-201. L12 collega il risultato CHK-07 all’atto che lo usa direttamente. Il PO e RA registrano causa e chiusura. L’analisi propone, su un nuovo mandato, variante senza indirizzo, riesame del punto d’uso e nuova verifica G-002.

### Prove pianificate e tracciabilità

Da Vision `ritiri-fixture::ART-001@1`, L27 lega la base PRD e da questa Flow e DS. L01/L02 e REQ/CA del PRD legano le fonti e i criteri. Il [catalogo Flow](FLOW.md) collega il compito a percorso, superficie, interazione e componenti DS. Il [catalogo DS](DESIGN-SYSTEM.md) risolve regole, token, MOT e AX. VFY-260 e seguenti identificano piani di prova software in cui L07 lega il criterio di prodotto pertinente e L27 i riferimenti documentali PRD/Flow/DS. L08 sarà associata alla specifica versione oggetto quando questa sarà identificabile. Nessun risultato o evidenza futura è registrato. A titolo di esempio, REQ-204@1/CA-04@1 → TASK-03 e TASK-04 → FLOW-03 e FLOW-04 → VIEW-03 e VIEW-04 → INT-DENY e INT-AUDIT → CMP-02 e AX-02 → verifica documentale CHK-18 e piano CA-04.

### Cambi e impatto

Il cambio PRD @2→@3 conserva gli ID pertinenti, rivaluta soglie, ricevuta, retry e il nuovo requisito di conferma. Dall’effetto in audit si risale a REQ-204@1, senza inventare un requisito sostitutivo. Il riesame coinvolge comportamento, variante CMP-01, eventuale mappatura dati e piano di verifica. Versioni e giudizi prima/dopo restano distinti.
