# P90 — Preparazione di un dossier documentale

## 01 Metadati

| Campo | Valore |
| --- | --- |
| ID | P90 |
| Titolo | Preparazione di un dossier documentale |
| Versione | 0.1.0 |
| Revisione della proposta | P90-ILL-2 |
| Stato redazionale | Per revisione |
| Titolare e assegnazione | Project Owner del caso illustrativo, assegnato in M-ILL |
| Standard applicato | Protocol Standard 0.1.0, candidato WP-003-R1 |
| Fonti normative applicabili | Master Protocol 0.1.0, testo WP-002-R1, identificato in DEC-019 |
| Decisione e attivazione | Non applicabile — la proposta illustrativa è priva di decisione e attivazione |

**Contesto illustrativo M-ILL.** Le assegnazioni e l’esecuzione sono fittizie. L’esempio ha funzione didattica. Il Project Owner del caso assegna P90 e la sua titolarità, nomina chi cura avvio e avanzamento e assegna redazione, verifica, revisione e decisione sul documento nei perimetri della sezione 05. Il file rappresenta il candidato da collocare in `protocols/P90-dossier-documentale.md` in quel caso. L’assegnazione illustrativa lascia disponibile P90 per eventuali assegnazioni reali. [Protocol Standard](../PROTOCOL-STANDARD.md) · [Master Protocol](../../MASTER-PROTOCOL.md) · [Registro delle decisioni](../../DECISIONS.md)

## 02 Obiettivo e applicabilità

- **Obiettivo** Consegnare al gruppo di lavoro un dossier che elenchi titoli e versioni dei documenti richiesti.
- **Applicabilità** Richieste interne di censimento di documenti consultabili nel registro ricevuto con il mandato. Si applica a una richiesta per esecuzione.
- **Esclusioni e limiti** L’attività riguarda la corrispondenza di titoli e versioni. Restano fuori ambito la valutazione del contenuto, la pubblicazione esterna e l’approvazione dei documenti elencati.
- **Definizioni locali** Non applicabile — i termini hanno significato ordinario.

## 03 Prerequisiti, dipendenze e ingresso

**Prerequisiti e dipendenze**

| Prerequisito o dipendenza | Fonte o fornitore | Versione o condizione di disponibilità | Ramo | Ruolo che verifica |
| --- | --- | --- | --- | --- |
| Registro documenti accessibile | Referente documentale indicato in M-ILL | Istantanea R1 in sola lettura con un titolo e una versione per ID | Tutte le esecuzioni | Responsabile dell’avvio |

**Condizioni di ingresso**

| Condizione | Riscontro di ingresso | Ruolo che verifica |
| --- | --- | --- |
| Contesto di avvio identificato secondo MP-04.1 | M-ILL con baseline DEC-019, assegnazioni, dipendenza e riferimento a CA-01 | Responsabile dell’avvio |
| IN-01 valido e risolvibile in IN-02 | Richiesta versionata con almeno un ID distinto e per ogni ID una corrispondenza nel registro R1 | Responsabile dell’avvio |

## 04 Input

| ID e nome | Categoria e condizione | Provenienza | Contenuto minimo o formato | Validità e ruolo che verifica | Controllo d’ingresso |
| --- | --- | --- | --- | --- | --- |
| IN-01 Richiesta | O | Gruppo di lavoro tramite M-ILL | ID e revisione della richiesta, lista di ID documentali | Responsabile dell’avvio verifica lista popolata con ID distinti tutti risolti in IN-02 | IN-01 valido e risolvibile in IN-02 |
| IN-02 Registro | O | Referente documentale di M-ILL | Istantanea R1 con righe ID, titolo, versione | Responsabile dell’avvio verifica presenza dell’istantanea e per ciascun ID richiesto una sola riga con titolo e versione valorizzati | IN-01 valido e risolvibile in IN-02 |

**Input condizionali** Non applicabile — la richiesta e il registro bastano per l’unico percorso locale.

## 05 Ruoli e responsabilità

| Ruolo | Compiti, controlli o decisioni | Riferimento di assegnazione |
| --- | --- | --- |
| Project Owner | Titolare e autorità sulle assegnazioni e sulla baseline | M-ILL, caso illustrativo |
| Responsabile dell’avvio | Controlla ingresso e disponibilità degli input | M-ILL, caso illustrativo |
| Referente documentale | Fornisce il registro R1 | M-ILL, caso illustrativo |
| Implementation Engineer | Produce il dossier, verifica CA-01 e registra EV-01. Esegue anche il controllo strutturale della proposta | M-ILL, caso illustrativo |
| Responsabile dell’avanzamento | Riceve segnalazioni, gestisce blocco e ripresa e registra la conclusione dell’esecuzione | M-ILL, caso illustrativo |
| Reviewer | Revisiona la proposta a partire da testo, checklist ed evidenze strutturali | M-ILL, caso illustrativo |
| Approver | Decide sull’edizione proposta del documento dopo revisione | M-ILL, caso illustrativo |

**Ruoli aggiuntivi** Non applicabile — il caso usa i ruoli elencati.

## 06 Procedura operativa

### P90.1 — Formazione del dossier

Una volta soddisfatte le condizioni di ingresso, l’Implementation Engineer MUST creare OUT-01 inserendo una riga per ogni ID in IN-01 con titolo e versione corrispondenti in IN-02, nell’ordine della richiesta.

### P90.2 — Verifica del dossier

Dopo la creazione di OUT-01, l’Implementation Engineer MUST eseguire CA-01 e registrare il risultato in EV-01 per quella versione di OUT-01.

**Sequenza** P90.1, poi P90.2, poi il controllo dell’uscita positiva. Gli impedimenti seguono la sezione 10.

**Rami alternativi** Non applicabile — la procedura prevede una sola uscita positiva. Un eventuale rifiuto o annullamento segue MP-04.3.

## 07 Output e artefatti

| ID e nome | Categoria e condizione | Ruolo produttore | Contenuto minimo | Identificazione | Destinatario o destinazione |
| --- | --- | --- | --- | --- | --- |
| OUT-01 Dossier | O | Implementation Engineer | Riferimenti a IN-01 e IN-02 e tabella ID, titolo, versione | ID di esecuzione e revisione immutabile del dossier | Gruppo di lavoro tramite il registro dell’esecuzione |

**Output condizionali** Non applicabile — l’unico output locale è il dossier.

## 08 Uscita e accettazione

| Conclusione | Condizioni, output e criteri applicabili | Decisioni richieste | Chi accerta e registra |
| --- | --- | --- | --- |
| Positiva | OUT-01 identificato, CA-01 soddisfatto con EV-01 e blocchi risolti secondo MP-09 | — | Responsabile dell’avanzamento |
| Alternativa | Non applicabile — il caso ha una sola conclusione locale. Per rifiuto o annullamento si applica MP-04.3 | — | — |

**Decisioni aggiuntive** Non applicabile — M-ILL affida la sola registrazione dell’uscita al responsabile dell’avanzamento.

| ID | Applicabilità | Oggetto e versione | Metodo o confronto | Esito atteso osservabile | Ruolo che verifica | Evidenze |
| --- | --- | --- | --- | --- | --- | --- |
| CA-01 | Per l’uscita positiva | Revisione di OUT-01 associata alle versioni registrate di IN-01 e IN-02 | Confrontare in ordine gli ID di OUT-01 con IN-01, poi confrontare titolo e versione di ogni riga con l’unica riga corrispondente in IN-02 | Stessi ID nello stesso ordine e nessuna divergenza di titolo o versione | Implementation Engineer | EV-01 |

## 09 Evidenze e tracciabilità

| ID e tipo MP-06.1 | Categoria e condizione | Criterio o controllo | Contenuto minimo | Ruolo produttore | Reperimento |
| --- | --- | --- | --- | --- | --- |
| EV-01 Risultato di test | O | CA-01, confronto documentale per OUT-01 | Riferimenti a dossier e input, confronto riga per riga, esito atteso e osservato, limiti significativi | Implementation Engineer | Scheda CA-01 nel registro dell’esecuzione identificato in M-ILL |

**Evidenze condizionali** Non applicabile — EV-01 copre la verifica dell’unico percorso locale.

| Clausola locale | Criterio o verifica | Evidenza richiesta |
| --- | --- | --- |
| P90.1 | CA-01, verifica corrispondenza e ordine delle righe | EV-01 con riferimenti alle versioni confrontate |
| P90.2 | Controllo della presenza e dei campi di EV-01 sul CA-01 applicabile | EV-01 e riferimento al suo deposito nel registro dell’esecuzione |

**Registrazione per esecuzione.** Nella scheda CA-01 si riportano le versioni confrontate, il metodo applicato, il confronto osservato, l’esito, gli eventuali limiti e i riferimenti ai tre artefatti. Il responsabile dell’avanzamento usa quella scheda per accertare l’uscita. Il caso prevede un solo percorso locale.

### Riscontro illustrativo

Il registro fittizio di esecuzione E-01 riporta IN-01 `REQ-01/r1` con la lista ordinata `D-02, D-01`. IN-02 è l’istantanea `R1`. OUT-01 è `E-01/dossier/r1`.

| ID | Titolo e versione in IN-02 R1 | Titolo e versione in OUT-01 r1 |
| --- | --- | --- |
| D-02 | Indice, 2.0.0 | Indice, 2.0.0 |
| D-01 | Registro, 1.0.0 | Registro, 1.0.0 |

Per il controllo CA-01, il riscontro EV-01 `E-01/CA-01/r1` registra l’ordine osservato `D-02, D-01`, due corrispondenze e zero divergenze, con riferimento ai tre artefatti. Il riscontro copre titoli, versioni e ordine. Le assegnazioni, l’assenza di blocchi e l’ingresso soddisfatto sono dati del caso. Il responsabile dell’avanzamento registra la conclusione positiva in `E-01/chiusura/r1` con riferimento a OUT-01 e a EV-01.

## 10 Impedimenti ed eccezioni

- **Impedimenti** Il responsabile dell’avanzamento riceve le segnalazioni e registra blocco e ripresa nel registro dell’esecuzione. Il registro associa l’ID di esecuzione, le versioni degli input e del dossier e il relativo EV-01 se disponibile. Si applicano MP-09 e, per conflitti di fonte, MP-01.3.
- **Impedimenti specifici** Non applicabile — il caso rinvia alla gestione generale di MP-09 per i blocchi.
- **Derogabilità** Il protocollo dichiara tutte le proprie prescrizioni locali prive di derogabilità.
- **Deroga locale** Non applicabile — il caso non ammette deroghe alle prescrizioni locali.

## 11 Revisione e approvazione

- **Perimetro e titolare** Documento P90 0.1.0, proposta P90-ILL-2, con titolare indicato in M-ILL. Il giudizio riguarda il documento.
- **Controlli e decisioni sul documento** L’Implementation Engineer compila la checklist, il Reviewer valuta il candidato e i riscontri e l’Approver umano decide secondo MP-02, MP-04, MP-05 e MP-10.2. I dettagli di assegnazione sono in M-ILL.
- **Mantenimento e registrazione** Il titolare cura il mantenimento. La scheda del documento in M-ILL identifica i verbali. Se intervengono, approvazione e adozione si registrano nella baseline illustrativa.
- **Riscontro** Non applicabile — la proposta illustrativa è in revisione.

## 12 Storico delle modifiche

| Versione e data | Classificazione | Sintesi e clausole | Atti, edizione precedente e impatti |
| --- | --- | --- | --- |
| 0.1.0 · 2026-11-29 | Prima edizione | Definizione del dossier e della verifica, P90.1 e P90.2. La revisione P90-ILL-2 esplicita i campi condizionali | Non applicabile — proposta della prima edizione, senza precedenti edizioni, atti di revisione o decisioni |
