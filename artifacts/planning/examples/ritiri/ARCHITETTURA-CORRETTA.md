# Ritiri coordinati — baseline tecnica correttiva @3

**Fascicolo simulato.** La coppia WP-012 `ritiri-fixture::ART-005@2` e `ritiri-fixture::ART-006@2` ha G-003 FAIL e annullamento. Lo storico e il motivo restano invariati. [Esito WP-012](../../../architecture/examples/ritiri/ESECUZIONE.md)

## Specifica distinta e delta

`ritiri-fixture::ART-005@3` e `ritiri-fixture::ART-006@3` sono versioni simulate fissate da CHANGE-601. Mandato MAN-601@1 di correzione, ordine 7. Vision, PRD, Flow e DS restano sulle revisioni già adottate nella simulazione. [PRD @3](../../../experience/examples/ritiri/PRD-CORRETTO.md) · [Flow/DS @3](../../../architecture/examples/ritiri/EXPERIENCE-CORRETTA.md)

Le versioni @3 ereditano per riferimento esatto le versioni @2 e sovrascrivono i seguenti punti. Tutti gli altri contratti, entità, limiti e vincoli sono ricontrollati per compatibilità. [TRD @2](../../../architecture/examples/ritiri/TRD.md) · [Data @2](../../../architecture/examples/ritiri/DATA.md)

| Oggetto | Delta tecnico | Condizione, effetto e verifica |
| --- | --- | --- |
| CTR-RETRY | Conserva la stessa chiave per la richiesta. L’evento di ritento non consente invio finché esito e autorizzazione non siano risolti | Con effetto già esistente restituisce l’esito senza ripetere l’impegno. Se esito ignoto ferma e conserva lo stato. Un nuovo tentativo richiede esito compatibile e stessa correlazione. P-VECTOR deve provare compatibilità prima dell’uso |
| DEC-501 e INV-02 | Sostituire la proposta di nuova chiave con decisione sulla correlazione stabile e verifica dell’esito, custodia nel TRD @3 con modello e invariante Data @3 | Rigettare il doppio impegno osservato nel caso documentale @2. Mantiene ordine, fonte esterna e riscontro attribuito al confine |
| Mapping dei dati e verifiche | Conserva relazioni e campi autorizzati. Richiede riscontro OBS-022 prima delle unità che consumano dati non risolti | Finché le fonti della mappa non sono confermate da TRD/Data proseguono soltanto scelte e preparazione indipendenti. Nessuna prova futura eseguita |

Gli effetti rimangono sotto le soglie e condizioni PRD applicabili. La compatibilità del vettore è ancora empiricamente indeterminata e viene trasferita solo come condizione vincolante P-VECTOR. Il giudizio favorevole sulla specifica è ristretto a questa strategia condizionata.

## Giudizio simulato e adozione

Il verificatore applica G-003 alla nuova coppia dopo TE00, TE01 e TE02 nel mandato di correzione. GR-601 ordine 8. I riscontri sono giudizi documentali, senza prova empirica.

| CHK G-003 | Osservato | Contributo |
| --- | --- | --- |
| CHK-01 | Mandato limitato a correzione CTR-RETRY con base vigente. | A · PASS, VALID, SOSTENUTO |
| CHK-02 | Requisiti e criteri coperti nella stessa base. | A · PASS, VALID, SOSTENUTO |
| CHK-03 | Ritento ora dipendente dal riscontro di esito richiesto da Flow. | A · PASS, VALID, SOSTENUTO |
| CHK-04 | Stati e accessi DS non cambiano. | A · PASS, VALID, SOSTENUTO |
| CHK-05 | Confini e componenti conservati. | A · PASS, VALID, SOSTENUTO |
| CHK-06 | Responsabilità di riscontro esterno attribuita. | A · PASS, VALID, SOSTENUTO |
| CHK-07 | Quando l’esito è ignoto non nasce un secondo impegno. | A · PASS, VALID, SOSTENUTO |
| CHK-08 | Separati contratto esterno e dipendenze locali. | A · PASS, VALID, SOSTENUTO |
| CHK-09 | ADR sostitutivo sulla correlazione stabile e arresto. | A · PASS, VALID, SOSTENUTO |
| CHK-10 | Soglie e NFR di PRD preservati. | A · PASS, VALID, SOSTENUTO |
| CHK-11 | Compatibilità empirica dichiarata da verificare prima di attivare il ritento. | A · PASS, VALID, SOSTENUTO |
| CHK-12 | Modello a identità stabile e custodite. | A · PASS, VALID, SOSTENUTO |
| CHK-13 | INV-02 coerente col nuovo contratto e con le altre invarianti. | A · PASS, VALID, SOSTENUTO |
| CHK-14 | Persistenza e fonti distinte risolte. | A · PASS, VALID, SOSTENUTO |
| CHK-15 | Piano di migrazione preservato con prove future. | A · PASS, VALID, SOSTENUTO |
| CHK-16 | Custodia, ruoli e proiezioni minime confermati. | A · PASS, VALID, SOSTENUTO |
| CHK-17 | Timeout, ripetizioni, conflitti e recupero hanno rami espliciti. | A · PASS, VALID, SOSTENUTO |
| CHK-18 | Traccia da REQ/Flow fino a CTR, INV e prove. | A · PASS, VALID, SOSTENUTO |
| CHK-19 | Coppia distinta @3 e quadro corrente. | A · PASS, VALID, SOSTENUTO |
| CHK-20 | Profilo complesso coerente con più confini. | A · PASS, VALID, SOSTENUTO |
| CHK-21 | Riscontri di specifica distinti da futura verifica vettore. | A · PASS, VALID, SOSTENUTO |
| CHK-22 | FAIL precedente conservato e nuova versione rivalutata. | A · PASS, VALID, SOSTENUTO |

AG07 PASS. REV-601 REVIEW PASSED, giudizio indipendente simulato, ordine 9. L14 fissa PRD, Flow, DS, TRD/Data @3, GR e REV in SNAP-601 all’ordine 10. DC-601 e APP-601 all’ordine 11 attribuiscono approvazione e adozione umana simulata alla sola coppia @3 con L22. RA esercita TE03, TE07, TE09 e TE12, E6 POSITIVO. La pianificazione usa MAN-013@1 separato. [Esecuzione P04](ESECUZIONE.md)
