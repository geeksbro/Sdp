# Disposizione OBS-020–022

## OBS-020

Rilettura delle due righe in [P01](../../protocols/p01/INTEGRAZIONE.md#matrice-ets), [ETS](../../evidence/RELATIONS.md), [richiesta WP-011](WP-011-OBS-020.md) e dei piani P01/P02–P04. L’inciso nella riga L08 è effettivamente ambiguo anche se la seconda frase distingue l’oggetto. La regola ETS prevale e rende decidibile il caso. Il test prospettico che attribuisce al PRD L08 senza un oggetto software stabilito è respinto (AV-31 e mutazioni storiche L08); un’ispezione effettiva del PRD usa L08; un piano usa L07/L27 per criterio e dipendenza. [Rettifica CR-SDP-020](wp014/P01-INTEGRAZIONE-R2-CANDIDATA.md)

Disposizione: esito editoriale candidato, aperto per l’adozione. La guida di integrazione richiama la semantica vigente. Un uso che dichiari prova sulla versione sbagliata impedisce quel passaggio. La rettifica locale non è prerequisito della release finché l’interpretazione vigente è applicabile e l’esempio difforme ha un rimedio attribuito o è storico.

## OBS-021

[ST-LIST e INT-EMPTY](../../artifacts/experience/examples/turni/FLOW.md), [CTR-READ e CTR-EMPTY](../../artifacts/architecture/examples/turni/TRD.md) e [Delta A3](wp014/TURNI-R3.md#walkthrough-temporale). ST-LIST attesta l’ultima lettura coerente. L’evento è l’arrivo di un nuovo risultato, successivo alla vista precedente. La rivalutazione distingue il contesto attivo e qualità dell’esito; l’effetto modifica la vista, non un record persistente. Solo il risultato vuoto certo e pertinente permette ST-EMPTY. Esiti effettivi modellati in [registro JSON](WP-014-ESITI.json).

| Variante | Prima, evento e rivalutazione | Effetto e risultato |
| --- | --- | --- |
| LET-1 tardiva | ST-LIST, R2 attiva, risposta vuota di R1 → contesto diverso | Nessun effetto, ST-LIST e R2 ancora attiva |
| LET-2 vuoto certo | ST-LIST, R2 vuota → corrispondenza e assenza accertate | Presenta assenza e ritorno, ST-EMPTY |
| LET-3 parziale | ST-LIST, R2 con orario finale mancante → record incompleto | Preserva vista utilizzabile, segnala incompleto e consente rientro |
| LET-4 riposo | ST-LIST, R2 con esito esplicito riposo → dato distinto da vuoto | Rende riposo a dettaglio |
| LET-5 errore | ST-LIST, R2 errore → impossibile inferire assenza | Segnala errore e ripresa controllata |
| LET-6 nominale | ST-LIST, R2 con tutti i campi → contesto e campi verificati | Mostra turno corrente con intervallo e nota |

Disposizione: chiarimento esercitato sulla revisione illustrativa; la riga sintetica del Flow storico resta nella sua versione. Una transizione che interpreta le condizioni come simultanee richiede correzione prima dell’uso nel prodotto. Nessuna prova del comportamento effettivamente implementato.

## OBS-022

Mappa completa di [TRD A @2](../../artifacts/architecture/examples/turni/TRD.md), [DATA A @2](../../artifacts/architecture/examples/turni/DATA.md), [TRD B @2](../../artifacts/architecture/examples/ritiri/TRD.md), [DATA B @2](../../artifacts/architecture/examples/ritiri/DATA.md) e del [riesame WP-013](WP-013-OSSERVAZIONI.md#obs-022--corrispondenza-tra-contratti-e-dati). Baseline illustrative A3 e B4 sono nuove proposte adottate soltanto nei casi attraverso mandati, revisioni e approvazioni simulati. I contratti storici sono mantenuti come reperti.

| Contratto | Input e origine confrontati | Output, effetto e riferimento nella nuova revisione | Impatto |
| --- | --- | --- | --- |
| A · CTR-READ | Selezione id e contesto UI, esito dominio, giorno e orari dal turno, nota preservata | A3 usa ENT-LETTURA.contesto/esito e ENT-TURNO.id/day/start/end/note. Distingue vuoto, riposo, parziale ed errore. Sola lettura. | UNIT-READ, CA-01, VFY-474/477 |
| A · CTR-EMPTY | Stato precedente Flow, contesto UI, esito dominio attribuito | A3 riferisce entrambe le fonti temporali tramite ST-LIST e ENT-LETTURA. La proiezione non ha effetto persistente. | UNIT-READ, VFY-474 |
| A · CTR-EDIT | ID, giorno, orari e nota con proprietà già in ENT-TURNO. Richiesta include rev nota, confronto a commit | A3 aggiunge il giorno alla mappa e definisce campi scritti, immutati, controllo rev prima di commit e conferma dopo. | UNIT-STORE/EDIT, INV-01/02, VFY-472/473 |
| A · CTR-RECOVER | Riapertura, turno e rev di store, prova volatile del riscontro procedente | A3 mappa INPUT-ESITO-PRECEDENTE e tutti i sei campi dell’ultimo intero. Nessuna scrittura derivata. | UNIT-STORE/EDIT e integrazione, INV-03, VFY-471/473 |
| B · CTR-SUBMIT | Sessione e operatore attribuiti dal servizio identità, bozza ENT-RICHIESTA.id/state; conferma legata a revisione e riepilogo osservato in Flow | B4 usa id/state/rev. Atto CONFERMA-RITIRO è input attribuito e delimitato, non inferito alla presenza del riepilogo. Un impegno, attesa provvisoria, nessuna conferma senza fonte vettore. | UNIT-CONSENT, INV-01/02, piano di abbinamento conferma/record e riscontro pendente |
| B · CTR-RECEIPT | Risposta CON-301 con identità servizio; ENT-TENTATIVO.external_key/attempt_id → REL-01 → id richiesta; verifica ordine ENT-EVENTO.sequence | B4 lega event_id/sequence/state/rev e usa assignee solo dove la decisione di assegnazione è pertinente. Duplicata o tardiva conserva l’impegno e la traccia senza riapplicare. | UNIT-POC/RETRY, INV-01/02/03; prova di correlazione e P-VECTOR |
| B · CTR-RETRY | id/rev/state e attempt_id/key, esito interrogato da fonte vettore, titolo operatore e stesso ambito | B4 mantiene correlazione stabile di @3. Nessun nuovo effetto se esito ignoto, duplicato o già confermato. Aggiorna il solo stato attribuito, non simula esito vettore. | UNIT-POC poi RETRY e integrazione, INV-02; P-VECTOR indeterminato |
| B · CTR-READ | id assegnazione, assignee e address; autorizzazioni e sessione dal confine servizio | B4 limita manifesto a id/address dell’incarico corrente e al solo soggetto assegnato. Campo mancante o sessione persa nega accesso. | UNIT-SEC, INV-04; proiezioni di successo e diniego |
| B · CTR-AUDIT | Revisore e scope dal servizio ruoli. event_id/sequence da ENT-EVENTO, state da ENT-RICHIESTA attraverso REL-02 | B4 esplicita proiezione event_id/sequence/state e riferimento di decisione del registro, senza indirizzo o chiavi esterne. Diniego fuori scope. | UNIT-SEC, INV-03/04; prova di minimizzazione e dominio |
| B · CTR-COMMIT | Richiesta id/rev/state, evento identificato, ordine e relazione attribuiti | B4 include ENT-EVENTO.event_id/sequence e REL-02. Commit locale intero senza invio. Errore/conflitto non lascia stato od evento orfani. | UNIT-RETRY e integrazione, INV-01/03; prova prima/dopo commit |

B4 Data precisa le fonti non persistenti SESSIONE-AUTORIZZATA, CONFERMA-RITIRO e RISCONTRO-CON-301, rispettivamente dal servizio di attribuzione di ruolo, dall’azione confermata sul riepilogo della revisione e dal vettore identificato. Si risolvono l’attore, l’ambito, la correlazione e l’ordine prima di applicare commit. Custodia valida del tentativo resta all’architettura dei dati; decisioni su rischi e permessi rimangono attribuite. L’aggiunta non deduce nuove colonne o accessi.

### Esercizi e giudizio

- Nominale, turno incompleto, risposta tardiva, assenza e riposo sono esercitati nella proiezione temporale. Per CTR-EDIT e CTR-RECOVER il modello percorre sei casi. Valido e arresto dopo commit recuperano rev 2 con stesso ID, giorno e nota assente. Conflitto, giorno diverso, orario inverso e arresto prima del commit recuperano rev 1 intera. VFY-471/472/473 rimangono prove future su dispositivo.
- Per B, caso illustrativo con richiesta 7, chiave K7, esito ignoto e due eventi d’ordine 13 e 12. Il vincolo di ordine scarta 12 dopo 13, e il solo timeout non autorizza un impegno. Un revisore vede evento e stato, l’autista assegnato vede l’indirizzo sintetico, un autista diverso non riceve campi. Eventi duplicati o mancanti non producono commit aggiuntivi nel walkthrough. Il dossier rende identificabile quale fatto manca al passaggio, [B4](wp014/RITIRI-R4.md).
- CR-DATI-A/B risolte nel perimetro documentale illustrativo tramite A3/B4. P-COMMIT-A e P-VECTOR sospendono le unità pertinenti; P-F-COMMIT nel caso filtri è distinto. L’eventuale applicazione a prodotto vero richiede profilo, autorità e prova. Il caso reale resterebbe bloccato nelle unità dipendenti, mentre il candidato metodologico può essere esaminato con storici chiaramente etichettati ed esercizi corretti.
