# P91 — Verifica di un pacchetto documentale

## 01 Metadati

| Campo | Valore |
| --- | --- |
| ID | P91 |
| Titolo | Verifica di un pacchetto documentale |
| Versione | 0.1.0 |
| Revisione della proposta | P91-ILL-1 |
| Stato redazionale | Per revisione |
| Titolare e assegnazione | Project Owner del caso, assegnazione M-P91 |
| Standard applicato | Protocol Standard 0.1.0, candidato WP-003-R1 |
| Fonti normative applicabili | Master Protocol 0.1.0, testo WP-002-R1, identificato in DEC-019 |
| Decisione e attivazione | Non applicabile — il documento illustrativo è privo di decisione e attivazione |

**Contesto M-P91.** P91, assegnazioni, pacchetti e decisioni sono fittizi e illustrativi. Il caso simula un documento destinato a `protocols/P91-verifica-pacchetto.md`. Il Project Owner del caso assegna P91 e la titolarità, designa i responsabili di avvio e avanzamento e assegna i perimetri della sezione 05. Le decisioni simulate di esecuzione riguardano i singoli pacchetti. L’ID illustrativo è disponibile per assegnazioni reali. [Protocol Standard](../PROTOCOL-STANDARD.md) · [Master Protocol](../../MASTER-PROTOCOL.md) · [Registro delle decisioni](../../DECISIONS.md)

## 02 Obiettivo e applicabilità

- **Obiettivo** Registrare l’esito di una richiesta di catalogazione o di restituzione di un pacchetto documentale interno.
- **Applicabilità** Una richiesta e un pacchetto identificato per esecuzione. Il profilo in IN-01 determina il ramo. L’istruttoria di restituzione richiede anche la scheda IN-03.
- **Esclusioni e limiti** L’esame riguarda identificativi, nomi e codici del catalogo. Pubblicazione, distribuzione esterna e valutazione di merito dei documenti sono fuori perimetro.
- **Definizioni locali** `CATALOGA` richiede l’iscrizione del pacchetto nel catalogo interno. `RESTITUISCI` richiede un avviso di restituzione con un motivo codificato. `G2` è la versione prescritta del catalogo di supporto in M-P91.

## 03 Prerequisiti, dipendenze e ingresso

**Prerequisiti e dipendenze**

| Prerequisito o dipendenza | Fonte o fornitore | Versione o condizione di disponibilità | Ramo | Ruolo che verifica |
| --- | --- | --- | --- | --- |
| Catalogo di supporto disponibile | Referente del catalogo di M-P91 | Istantanea G2 accessibile in sola lettura. Contiene estensioni e motivi ammessi | Entrambi | Responsabile dell’avvio all’ingresso e Implementation Engineer prima dell’uso |

**Condizioni di ingresso**

| Condizione | Riscontro di ingresso | Ruolo che verifica |
| --- | --- | --- |
| Contesto di avvio identificato secondo MP-04.1 | M-P91 con DEC-019, assegnazioni, G2 previsto e CA-01–CA-03 | Responsabile dell’avvio |
| IN-01 e IN-02 identificati e compatibili | Richiesta versionata con uno dei due profili definiti, pacchetto e revisione corrispondente al manifesto non vuoto | Responsabile dell’avvio |
| G2 disponibile all’ingresso | Etichetta di versione osservata sul catalogo del Referente | Responsabile dell’avvio |
| IN-03 valido se IN-01 indica RESTITUISCI | Scheda identificata per lo stesso pacchetto, motivo ammesso in G2 e descrizione osservabile | Responsabile dell’avvio |

## 04 Input

| ID e nome | Categoria e condizione | Provenienza | Contenuto minimo o formato | Validità e ruolo che verifica | Controllo d’ingresso |
| --- | --- | --- | --- | --- | --- |
| IN-01 Richiesta | O | Gruppo richiedente secondo M-P91 | ID e revisione, profilo, ID e revisione del pacchetto | Responsabile dell’avvio verifica ID, profilo e corrispondenza al manifesto | IN-01 e IN-02 identificati e compatibili |
| IN-02 Manifesto | O | Gruppo richiedente secondo M-P91 | ID e revisione del pacchetto, lista ordinata di nomi univoci | Responsabile dell’avvio verifica ID, revisione e lista popolata senza ripetizioni | IN-01 e IN-02 identificati e compatibili |
| IN-03 Scheda di restituzione | C — IN-01 indica RESTITUISCI | Gruppo richiedente secondo M-P91 | ID e revisione della scheda, pacchetto e revisione, codice motivo e fatto osservato | Responsabile dell’avvio verifica corrispondenza al pacchetto, codice ammesso e descrizione presente | IN-03 valido se IN-01 indica RESTITUISCI |
| IN-04 Recapito informativo | F | Gruppo richiedente secondo M-P91 | Alias interno per copia di cortesia | Implementation Engineer verifica, per l’eventuale invio di cortesia, che sia un alias del gruppo dichiarato in M-P91 | — |

## 05 Ruoli e responsabilità

| Ruolo | Compiti, controlli o decisioni | Riferimento di assegnazione |
| --- | --- | --- |
| Project Owner | Titolare, assegna ruoli e baseline | M-P91 §05 |
| Responsabile dell’avvio | Verifica ingresso e seleziona il profilo da IN-01 | M-P91 §05 |
| Referente del catalogo | Fornisce G2 e ne ripristina l’accesso quando necessario | M-P91 §05 |
| Implementation Engineer | Registra ingresso, verifica la versione del catalogo, prepara e confronta gli output. In fase di redazione compila la checklist del documento | M-P91 §05 |
| Responsabile dell’avanzamento | Gestisce blocco e ripresa, accerta criteri ed esiti e registra la conclusione | M-P91 §05 |
| Reviewer del documento | Valuta il candidato e la verifica strutturale secondo MP-02 e MP-04 | M-P91 §05 |
| Approver del documento | Decide sull’edizione proposta dopo revisione | M-P91 §05 |

**Ruoli aggiuntivi** L’Approver di esecuzione, assegnato in M-P91 §05 e indipendente dagli artefatti di restituzione, valuta il ramo RESTITUISCI. Il Reviewer di esecuzione, assegnato in M-P91 §05 e indipendente dagli stessi artefatti, riesamina il pacchetto di restituzione e CA-03 prima della decisione.

## 06 Procedura operativa

### P91.1 — Selezione del ramo

Quando l’ingresso è soddisfatto, il responsabile dell’avvio MUST identificare il ramo dal profilo verificato in IN-01.

### P91.2 — Apertura del registro

Dopo la selezione, l’Implementation Engineer MUST aprire OUT-01 con ID e revisioni degli input applicabili, profilo e riferimenti al riscontro d’ingresso EV-01.

### P91.3 — Controllo della versione del catalogo

Prima di produrre OUT-02 o OUT-03, l’Implementation Engineer MUST verificare la versione effettivamente disponibile e registrare in EV-01 la versione G2 poi usata.

### P91.4 — Segnalazione della versione indisponibile

Se G2 è indisponibile o è esposta una versione diversa, l’Implementation Engineer MUST segnalare il blocco al responsabile dell’avanzamento con il riscontro iniziale in EV-04.

### P91.5 — Ripristino del catalogo

Quando il blocco è aperto, il Referente del catalogo MUST ripristinare l’accesso a G2 e documentare l’intervento in EV-04.

### P91.6 — Prosecuzione dopo il blocco

Nel ramo bloccato il responsabile dell’avanzamento MUST accertare il ripristino documentato in EV-04 e consentire la prosecuzione secondo MP-09.2 dopo una nuova osservazione di G2.

### P91.7 — Catalogazione

Se il ramo selezionato è CATALOGA e G2 è disponibile, l’Implementation Engineer MUST produrre OUT-02 dal manifesto verificando CA-02 e registrando in EV-02 il confronto di nomi ed estensioni.

### P91.8 — Copia di cortesia

In CATALOGA, dopo il superamento di CA-02 e con IN-04 valido, l’Implementation Engineer MAY usare l’alias per una copia di cortesia della scheda interna entro M-P91, registrando l’invio in OUT-01.

### P91.9 — Restituzione motivata

Se il ramo selezionato è RESTITUISCI e G2 è disponibile, l’Implementation Engineer MUST produrre OUT-03 con ID e revisione del pacchetto, codice e fatto dalla scheda IN-03, verificando CA-03 e registrando i dati in EV-03.

### P91.10 — Revisione dell’avviso

Dopo il controllo del ramo RESTITUISCI, il Reviewer di esecuzione MUST riesaminare OUT-03 ed EV-03 e registrarvi il giudizio.

### P91.11 — Decisione sull’invio

Dopo la revisione di OUT-03, l’Approver di esecuzione MUST registrare in EV-03 la decisione sull’invio dell’avviso secondo MP-02, MP-04, MP-05 e MP-10.2.

### P91.12 — Registrazione della conclusione

Il responsabile dell’avanzamento MUST accertare il soddisfacimento delle condizioni della sezione 08 e registrare in OUT-01 la conclusione corrispondente, con riferimenti agli output e ai riscontri applicabili.

**Sequenza** P91.1, P91.2 e P91.3. Se G2 è assente o diverso, P91.4–P91.6 e nuova verifica P91.3. Con G2 disponibile si esegue il ramo selezionato, poi P91.12.

**Rami alternativi** Il responsabile dell’avvio verifica il profilo in IN-01. CATALOGA prosegue con P91.7 ed eventualmente P91.8 e conduce alla conclusione positiva. RESTITUISCI prosegue con P91.9–P91.11 e conduce alla conclusione alternativa dopo decisione favorevole. Un rifiuto, un annullamento o un blocco irrisolto seguono MP-04.3 e MP-09 e preservano l’esito effettivo.

## 07 Output e artefatti

| ID e nome | Categoria e condizione | Ruolo produttore | Contenuto minimo | Identificazione | Destinatario o destinazione |
| --- | --- | --- | --- | --- | --- |
| OUT-01 Registro | O | Implementation Engineer per apertura e riscontri, responsabile dell’avanzamento per ripresa e chiusura | Richiesta, pacchetto, profilo, riscontri e conclusione | ID esecuzione e revisione append-only dei record | Registro interno M-P91 |
| OUT-02 Scheda catalogo | C — profilo CATALOGA | Implementation Engineer | ID e revisione pacchetto, lista ordinata dei nomi | ID esecuzione e revisione della scheda | Catalogo interno del gruppo |
| OUT-03 Avviso restituzione | C — profilo RESTITUISCI | Implementation Engineer | ID e revisione pacchetto, codice motivo e fatto osservato | ID esecuzione e revisione dell’avviso | Gruppo richiedente dopo esito favorevole della decisione in 08 |

## 08 Uscita e accettazione

| Conclusione | Condizioni, output e criteri applicabili | Decisioni richieste | Chi accerta e registra |
| --- | --- | --- | --- |
| Positiva | OUT-01 e OUT-02 identificati, CA-01 e CA-02 soddisfatti, blocchi risolti | — | Responsabile dell’avanzamento |
| Alternativa | OUT-01 e OUT-03 identificati, CA-01 e CA-03 soddisfatti, blocchi risolti | Revisione e decisione favorevole sull’invio in EV-03 | Responsabile dell’avanzamento |

**Decisioni aggiuntive** Per RESTITUISCI, il Reviewer di esecuzione e l’Approver di esecuzione sono quelli assegnati in M-P91 §05. EV-03 contiene la revisione e la decisione sul solo OUT-03 identificato. Per CATALOGA queste decisioni sono inattive perché non è prodotto un avviso di restituzione.

| ID | Applicabilità | Oggetto e versione | Metodo o confronto | Esito atteso osservabile | Ruolo che verifica | Evidenze |
| --- | --- | --- | --- | --- | --- | --- |
| CA-01 | Entrambe le conclusioni | Record d’ingresso e d’uso del catalogo in OUT-01, riferiti agli input identificati | Confrontare identità e profilo registrati con richiesta, manifesto ed eventuale scheda, poi verificare la versione del catalogo all’ingresso e all’uso | ID, revisioni e profilo corrispondono. Versione G2 all’ingresso e all’uso | Responsabile dell’avanzamento | EV-01 |
| CA-02 | CATALOGA | OUT-02 identificato e IN-02, con G2 usato | Confrontare ID e revisione del pacchetto e lista ordinata dei nomi. Verificare le estensioni con G2 | Tutte e sole le righe di IN-02 nell’ordine originale, estensioni ammesse, pacchetto corrispondente | Implementation Engineer | EV-02 |
| CA-03 | RESTITUISCI | OUT-03 identificato, IN-03 e G2 usato | Confrontare ID, revisione, codice e fatto osservato con IN-03. Confrontare il codice con G2 | Campi corrispondenti e codice ammesso | Implementation Engineer, seguito dal Reviewer di esecuzione | EV-03 |

## 09 Evidenze e tracciabilità

| ID e tipo MP-06.1 | Categoria e condizione | Criterio o controllo | Contenuto minimo | Ruolo produttore | Reperimento |
| --- | --- | --- | --- | --- | --- |
| EV-01 Osservazione | O | CA-01, ingresso e catalogo prima dell’uso | Versioni degli input applicabili, profilo verificato, versione del catalogo all’ingresso e all’uso, riferimenti all’uscita | Implementation Engineer e responsabile dell’avanzamento per accertamento e chiusura | OUT-01, record ingresso e chiusura |
| EV-02 Risultato di test | C — profilo CATALOGA | CA-02 | Versioni, confronto riga per riga, estensioni e risultato | Implementation Engineer | OUT-01, record catalogazione |
| EV-03 Risultato di test e decisione documentata | C — profilo RESTITUISCI | CA-03 e decisione sull’invio | Versioni, confronto dei campi, esito della revisione, decisione dell’Approver e versione cui si riferisce | Implementation Engineer, Reviewer di esecuzione, Approver di esecuzione | OUT-01, record restituzione |
| EV-04 Osservazione | C — versione osservata diversa da G2 o G2 indisponibile prima dell’uso | Controllo della versione e della ripresa | Riscontro iniziale, perimetro bloccato, azione di ripristino, nuova osservazione e decisione di ripresa | Implementation Engineer, Referente del catalogo e responsabile dell’avanzamento | OUT-01, record impedimento con cronologia |
| EV-05 Osservazione | C — invio di cortesia esercitato secondo P91.8 | Controllo di alias valido e invio effettivo | Riferimenti a IN-04 e alla scheda, esito della verifica dell’alias e riscontro dell’invio | Implementation Engineer | OUT-01, record invio di cortesia |

| Clausola locale | Criterio o verifica | Evidenza richiesta |
| --- | --- | --- |
| P91.1, P91.2 | CA-01. Corrispondenza del profilo per P91.1, apertura con ID e versioni per P91.2 | EV-01 |
| P91.3 | CA-01 per la versione usata | EV-01 |
| P91.4, P91.5, P91.6 | Verifica degli eventi distinti nel registro. Segnalazione e versione osservata per P91.4, ripristino per P91.5, accertamento e prosecuzione autorizzata per P91.6 | EV-04, quando si attiva il blocco |
| P91.7 | CA-02 | EV-02 |
| P91.8 | Per la copia di cortesia, alias valido e invio effettivo se eseguito | EV-05, se esercitata |
| P91.9, P91.10, P91.11 | CA-03 per P91.9, riscontro del giudizio per P91.10 e decisione riferita a OUT-03 per P91.11 | EV-03 |
| P91.12 | Confronto del record di chiusura con criteri e output del ramo | EV-01 con riferimenti ai riscontri del ramo, a EV-04 se attivo e alla conclusione |

**Registrazione per esecuzione.** OUT-01 conserva versioni, metodo, risultato osservato, limiti, riferimenti e conclusione. Il profilo osservato in EV-01 motiva l’inattività del ramo opposto e delle relative voci IN, OUT, CA ed EV. Se alla verifica prima dell’uso è disponibile G2 e non si è osservato un impedimento, EV-01 documenta il fatto che rende inattivo EV-04. Il registro conserva il riscontro iniziale quando l’impedimento si è verificato.

### Dati ed esiti illustrativi

Il catalogo G2 ammette le estensioni `.md` e `.txt` e il codice di restituzione `META`. G1 è una versione precedente. IN-04 è omesso in entrambe le esecuzioni.

| Esecuzione | IN-01 | IN-02 | IN-03 | Sequenza di versioni del catalogo |
| --- | --- | --- | --- | --- |
| E-11 | REQ-11/r1 · CATALOGA · PK-10/r1 | PK-10/r1 · indice.md, nota.txt | Non applicabile — CATALOGA | G2 all’ingresso, G1 alla prima verifica prima dell’uso, G2 dopo ripristino |
| E-12 | REQ-12/r1 · RESTITUISCI · PK-11/r1 | PK-11/r1 · bozza.md | RET-12/r1 · PK-11/r1 · META · Campo autore assente | G2 all’ingresso e prima dell’uso |

| Esecuzione e riscontro | Dati osservati e conclusione |
| --- | --- |
| E-11 · EV-01 · `E-11/ingresso/r1` | REQ-11/r1, PK-10/r1 e CATALOGA corrispondono agli input. G2 all’ingresso e G2 usato dopo ripresa. Il profilo rende inattivi IN-03, OUT-03, CA-03 ed EV-03. IN-04 è assente e la copia di cortesia non è stata eseguita, quindi EV-05 è inattivo. CA-01 soddisfatto |
| E-11 · EV-04 · `E-11/blocco/r1–r2` | r1 registra la segnalazione di G1 e la sospensione di OUT-02. r2 conserva r1, indica il ripristino di G2 da parte del Referente e la nuova osservazione di G2, cui segue la ripresa autorizzata di CATALOGA |
| E-11 · EV-02 · `E-11/catalogo/r1` | OUT-02 `E-11/scheda/r1` contiene PK-10/r1 e nell’ordine indice.md, nota.txt. Entrambe le estensioni sono ammesse in G2. CA-02 soddisfatto. OUT-01 `E-11/chiusura/r1` registra conclusione positiva dopo ripresa con i tre riscontri |
| E-12 · EV-01 · `E-12/ingresso/r1` | REQ-12/r1, PK-11/r1, RET-12/r1 e RESTITUISCI corrispondono, G2 usato. Il profilo rende inattivi OUT-02, CA-02, EV-02 ed EV-05. G2 è presente a ogni controllo e il blocco specifico non si è attivato, quindi EV-04 è inattivo. CA-01 soddisfatto |
| E-12 · EV-03 · `E-12/restituzione/r1` | OUT-03 `E-12/avviso/r1` contiene PK-11/r1, META e «Campo autore assente», uguali a RET-12/r1. META è ammesso in G2. CA-03 soddisfatto. La scheda include la revisione fittizia REV-12 e la decisione favorevole fittizia DEC-ILL-12, entrambe riferite all’avviso r1. OUT-01 `E-12/chiusura/r1` registra restituzione motivata al richiedente |

I dati consentono il confronto dei nomi, dei campi, dei codici e delle versioni mostrate. Il caso assume gli attori e i riscontri documentati a fini illustrativi.

## 10 Impedimenti ed eccezioni

- **Impedimenti** Il responsabile dell’avanzamento riceve le segnalazioni, delimita il blocco e registra blocco e ripresa in OUT-01. EV-04 documenta il problema locale. Si applicano MP-09 e, per conflitti di fonte, MP-01.3.
- **Impedimenti specifici** G2 indisponibile o versione osservata diversa da G2 prima dell’uso blocca la produzione nel ramo scelto. Il Referente ripristina l’accesso e il responsabile dell’avanzamento autorizza la ripresa documentata in EV-04 dopo l’osservazione di G2 come previsto in P91.3–P91.6.
- **Derogabilità** Le prescrizioni locali di P91 sono prive di derogabilità.
- **Deroga locale** Non applicabile — il caso usa la risoluzione ordinaria del blocco.

## 11 Revisione e approvazione

- **Perimetro e titolare** Documento P91 0.1.0, proposta P91-ILL-1, titolare M-P91. Il giudizio riguarda il documento.
- **Controlli e decisioni sul documento** L’Implementation Engineer registra la verifica strutturale, il Reviewer del documento esamina candidato e riscontri e l’Approver del documento decide. Si applicano MP-02, MP-04, MP-05 e MP-10.2.
- **Mantenimento e registrazione** Il titolare mantiene il documento. La scheda del documento in M-P91 identifica i verbali e le decisioni per la proposta. L’eventuale adozione è registrata nella baseline illustrativa.
- **Riscontro** Non applicabile — il candidato illustrativo è privo di esito di revisione e decisione sull’edizione.

## 12 Storico delle modifiche

| Versione e data | Classificazione | Sintesi e clausole | Atti, edizione precedente e impatti |
| --- | --- | --- | --- |
| 0.1.0 · 2026-11-30 | Prima edizione | Due rami documentali, controllo di G2 e ripresa, P91.1–P91.12 | Non applicabile — proposta della prima edizione senza atti e senza edizione precedente |
