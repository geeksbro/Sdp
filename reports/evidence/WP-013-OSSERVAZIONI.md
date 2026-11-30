# Osservazioni aperte e riscontro per WP-014

## OBS-020 e OBS-021

La [richiesta editoriale P01](WP-011-OBS-020.md) rimane pendente. P04 usa L08 per la versione specifica oggetto di verifica e L27 per la dipendenza dalla baseline documentale. Le verifiche future restano prive di evidenze o esiti di esecuzione. [Matrice ETS](../../protocols/p04/INTEGRAZIONE.md)

[OBS-021](WP-012-OSSERVAZIONI.md#obs-021) stabilisce condizione precedente, evento, rivalutazione, effetto e stato risultante. Per CTR-EMPTY, il piano turni conserva contesto precedente, pertinenza del nuovo riscontro e distinzione fra vuoto certo, riposo, risposta tardiva e lettura fallita. Per CTR-EDIT, il riscontro futuro isola versione precedente, richiesta, confronto di versione prima di commit, atomicità ed esito dopo riapertura. Per CTR-RETRY, ordina esito ignoto, richiesta di nuovo tentativo, riscontro di correlazione, decisione di inviare o fermarsi e stato risultante. L’ordine è parte dei criteri futuri delle unità.

## OBS-022 — Corrispondenza tra contratti e dati

Revisione comparativa di tutte le righe CTR nei due TRD WP-012 a fronte delle rispettive Data Architecture. Il controllo distingue riferimento puntuale, dato presente ma omesso dalla colonna Dati, termine derivato e concetto ancora senza fonte esplicita. Le osservazioni riguardano il materiale illustrativo originale. I contratti adottati restano nella propria custodia. [TRD A](../../artifacts/architecture/examples/turni/TRD.md) · [Data A](../../artifacts/architecture/examples/turni/DATA.md) · [TRD B](../../artifacts/architecture/examples/ritiri/TRD.md) · [Data B](../../artifacts/architecture/examples/ritiri/DATA.md)

| Contratto | Input, output ed effetti confrontati | Esito e disposizione |
| --- | --- | --- |
| A · CTR-READ | Selezione, contesto, turno con ID, giorno, orari e nota oppure assenza, senza scritture | ID, day e note citati. ENT-TURNO.start/end ed ENT-LETTURA.contesto/esito esistono ma non sono citati. CR-DATI-A chiede al titolare TRD la mappa nominale, di assenza e di contesto. Fermare UNIT-READ e dipendenti fino a risoluzione |
| A · CTR-EMPTY | Contesto e risultato recente, riposo distinto, aggiornamento solo della vista | ENT-LETTURA.contesto/esito citati e coerenti. La relazione con la precedente vista è un input transitorio da rendere esplicito nella prova. Nessun nuovo campo persistente dedotto |
| A · CTR-EDIT | ID, revisione, orari e nota immutata, vincolo di stesso giorno e commit | Cinque campi citati. ENT-TURNO.day è presente e necessario per la condizione di dominio, ma non citato. CR-DATI-A chiede perimetro del controllo pre-commit. UNIT-EDIT e dipendenti fermi |
| A · CTR-RECOVER | Riapertura, ultima versione intera e riscontro, nessuna scrittura derivata | ID, note e rev citati. Il record intero include day/start/end già esistenti. La fonte della conferma precedente e l’ambito del record intero richiedono riscontro. CR-DATI-A condiziona UNIT-STORE e prove integrate |
| B · CTR-SUBMIT | Identità, bozza, sessione, conferma, impegno e stato provvisorio | id/state esistono e sono citati. Correlazione del riepilogo, operatore e attestazione di conferma richiedono fonte di input o atto. Non dedurre colonne persistenti |
| B · CTR-RECEIPT | Chiave, ordine, validità, assegnazione, ricevuta e cronologia | external_key/sequence/state citati. Assignee, event_id e correlazione a richiesta esistono per riferimento nel modello, ma non sono tutti citati. Esito e autorità della ricevuta richiedono mapping al contratto vettore |
| B · CTR-RETRY | Identità, ultimo tentativo, esito ignoto e nuovo impegno | external_key e id citati. Versione e stato del tentativo vanno risolti. La nuova chiave è il difetto G-003 pregresso. La coppia illustrativa correttiva @3 usa correlazione stabile e conferma prima del ritento. L’effettiva compatibilità del vettore resta prerequisito |
| B · CTR-READ | Identità azione, assegnazione, indirizzo, altri campi ammessi o diniego | assignee/address citati. Identità richiesta e campi del manifesto da rendere espliciti. Sessione e ruoli sono fonti di autorizzazione, non attributi assegnati autonomamente |
| B · CTR-AUDIT | Sequenza, atti, stato, senza indirizzo | sequence/state citati ed event_id presente. Fonte degli atti e relazione fra stato storico ed effettivo richiedono chiarimento. Nessun campo extra entra in audit |
| B · CTR-COMMIT | Richiesta, revisione, evento, atomico e stato risultante | id/rev/sequence citati. state ed event_id esistenti devono essere associati esplicitamente all’effetto. Il vincitore del confronto e il rientro restano criteri della futura prova |

**Esito operativo.** CR-DATI-A e CR-DATI-B sono proposte illustrate alla fonte tecnica. Registri di unità indicano proprietario, esito richiesto e arresto con P-DATI-A/B. Conservare autorità TRD per contratto e Data Architecture per dato. Può proseguire la preparazione indipendente coperta dal titolo. Un’unità dipendente richiede mappa accertata, revisione compatibile, prove aggiornate e nuovo accertamento DoR. La proposta non modifica WP-012.

## Riscontro da portare a WP-014

- Esercitare CTR-READ con due selezioni ravvicinate, risposta tardiva, assenza certa, dato parziale e orari distinti, confrontando i campi restituiti con Data Architecture e CA-01.
- Esercitare CTR-EDIT e CTR-RECOVER con stesso giorno, versione concorrente, nota assente, arresto prima/dopo commit e confronto di tutti i campi conservati.
- Esercitare i contratti B su dati fittizi, autorità di sessione, provenienza delle ricevute, stessa chiave, audit minimo e confini di persistenza. Rifiutare i dati senza fonte e la ripresa che omette i riscontri.
- Verificare che un cambio ai campi citati selezioni unità, regressioni e piani pertinenti e conservi l’oggetto della prova effettiva. Le osservazioni rimangono aperte nella fonte adottata fino a decisione competente.
