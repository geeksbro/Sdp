# Ritiri coordinati — baseline di esperienza correttiva @3

**Fascicolo simulato.** La coppia WP-011 `ritiri-fixture::ART-003@2` e `ritiri-fixture::ART-004@2` ha G-002 FAIL e annullamento. Il suo stato rimane negativo. Il tentativo di ingresso P03 E-P03-300 su tale coppia è fermato in E0. [Consegna negativa WP-011](../../../experience/examples/ritiri/ESECUZIONE.md)

## Specifica distinta e delta

`ritiri-fixture::ART-003@3` (Flow) e `ritiri-fixture::ART-004@3` (DS) sono versioni simulate fissate da CHANGE-401, IE P02, ordine 7. Mandato di correzione simulato MAN-401@1. PRD `ritiri-fixture::ART-002@3` adottato separatamente nella simulazione WP-011. [PRD corretto](../../../experience/examples/ritiri/PRD-CORRETTO.md)

Le versioni @3 ereditano i contenuti per riferimento esatto alle due versioni @2 e sovrascrivono i seguenti punti localizzati. Il riuso del contenuto e il giudizio sui risultati sono registrati separatamente. [Flow @2](../../../experience/examples/ritiri/FLOW.md) · [DS @2](../../../experience/examples/ritiri/DESIGN-SYSTEM.md)

| Oggetto | Delta autorizzato nel caso | Condizioni conseguenti |
| --- | --- | --- |
| Flow INT-AUDIT e ST-AUDITDETAIL | Revisore con titolo vede solo sequenza locale, atti e stato. Indirizzo escluso. | Il permesso viene rivalutato prima della proiezione. In caso di negazione mostra rientro senza dati |
| DS CMP-01 in audit e AX-02 | Variante di audit ammette solo campi dalla proiezione autorizzata. Focus e lettura mantengono la sequenza. | Contesti di coda e manifesti conservano le proprie regole e accessi |
| Decisione sulla variante | Conserva il conflitto originario e l’impatto su REQ-204@1 e CA-04@1. | Piani software restano futuri. L’autorità del PRD e i due esiti rimangono distinti |

Gli altri compiti, percorsi, contratti, vincoli e regole sono confermati sullo stesso PRD, compresi attesa entro 30 s, ricevuta prima di conferma finale e ritento sicuro con correlazione. Esaminati i punti d’uso rimasti invariati perché compatibili con le condizioni sopra.

## Giudizio simulato e adozione

Il verificatore applica G-002 alla nuova coppia, dopo TE00, TE01 e TE02 nel mandato di correzione. GR-401, ordine 8. Le righe sostengono una pretesa documentale.

| CHK | Osservato | Contributo |
| --- | --- | --- |
| CHK-01 | Mandato limitato a correzione su PRD @3. Coppia @2 negativa conservata. | A · PASS, VALID, SOSTENUTO |
| CHK-02 | Sei requisiti PRD del caso restano coperti e limitati per ruolo. | A · PASS, VALID, SOSTENUTO |
| CHK-03 | Percorsi originari e ritorni conservati, audit corretto senza indirizzo. | A · PASS, VALID, SOSTENUTO |
| CHK-04 | Audit ha responsabilità di traccia minima. | A · PASS, VALID, SOSTENUTO |
| CHK-05 | Gli stati e le guardie applicabili sono mantenuti. | A · PASS, VALID, SOSTENUTO |
| CHK-06 | Il recupero audit e l’accesso negato restano descritti. | A · PASS, VALID, SOSTENUTO |
| CHK-07 | Il conflitto WP-011 è rimosso nella fonte competente. | A · PASS, VALID, SOSTENUTO |
| CHK-08 | Gerarchia per revisore e ruolo preservata. | A · PASS, VALID, SOSTENUTO |
| CHK-09 | Riepiloghi e stati conservano i ruoli di resa. | A · PASS, VALID, SOSTENUTO |
| CHK-10 | CMP-01 specializzato alla proiezione minima, nessun nuovo token. | A · PASS, VALID, SOSTENUTO |
| CHK-11 | Motion inattivo in entrambi i canali. | N · ESCLUSO |
| CHK-12 | Focus e lettura dei dati ammessi restano nella specifica. | A · PASS, VALID, SOSTENUTO |
| CHK-13 | Profilo complesso e separazione ruoli conservati. | A · PASS, VALID, SOSTENUTO |
| CHK-14 | REQ-204@1 e CA-04@1 risolti fino al punto d’uso corretto. | A · PASS, VALID, SOSTENUTO |
| CHK-15 | @3 fissa fonte PRD vigente e compatibilità di coppia. | A · PASS, VALID, SOSTENUTO |
| CHK-16 | Tutte le osservazioni riferiscono il delta applicato a @3, nessuna prova empirica. | A · PASS, VALID, SOSTENUTO |
| CHK-17 | Il precedente esito è conservato, nessun riuso automatico. | A · PASS, VALID, SOSTENUTO |
| CHK-18 | L’accesso del revisore è limitato a sequenza, atti e stato, indirizzo escluso. | A · PASS, VALID, SOSTENUTO |

AG07 PASS, 17 sostenuti e uno escluso. REV-401, giudizio indipendente simulato REVIEW PASSED, ordine 9. L14 fissa PRD, revisione Flow/DS, GR e REV in SNAP-401 all’ordine 10. DC-401 e APP-401, ordine 11, sono atto di approvazione e adozione del PO umano idoneo simulato, su questa coppia esatta. RA registra TE03, TE07, TE09 e TE12, E6 POSITIVO. L22 lega la sola @3. MAN-012@1 è distinto e successivo all’adozione. [P03 del caso](ESECUZIONE.md)
