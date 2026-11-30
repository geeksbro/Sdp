# G-901 — Corrispondenza del dossier

Esempio fittizio tratto dai dati illustrativi di P90. G-901 e GR-901-01 sono identificativi didattici. Gli atti di ruolo e avanzamento descrivono soltanto il caso. [P90](../../protocols/examples/P90-dossier-documentale.md) · [Standard](../STANDARD.md)

## D1 Identità e fonte

- **Edizione e stato** G-901 0.1.0, revisione illustrativa G901-1.
- **Titolare e assegnazione** Project Owner fittizio, assegnazione M-ILL di P90 estesa nel caso alla definizione del gate.
- **Fonte applicabile** P90 0.1.0 P90-ILL-2, sezioni 03, 08 e 09. Master e Lifecycle secondo DEC-019 e DEC-031. Modello Quality Gate candidato 0.1.0.
- **Obiettivo** Accertare CA-01 prima di usare PRO in TE05.
- **Decisioni o sostituzione** Non applicabile — prima definizione illustrativa senza decisioni o precedenti.

## D2 Perimetro e prerequisiti

- **Oggetto e versione** Dossier OUT-01, identificato con ID di esecuzione e revisione stabile. I riferimenti di IN-01 e IN-02 sono parte dell’oggetto verificato.
- **Perimetro e passaggio** Titoli, versioni e ordine delle righe. TE05 nella fase E2. Fuori perimetro il contenuto dei documenti censiti.
- **Applicabilità** Richiesta interna assegnata secondo P90 e intenzione di usare CA-01 per predisporre la chiusura.
- **Prerequisiti** M-ILL, richiesta versionata e registro R1 accessibile. Il ruolo verificatore riceve il dossier identificato e il responsabile d’avvio conferma l’ingresso.
- **Rami e vincoli** Non applicabile — P90 ha un solo ramo locale.

## D3 Controlli

| ID | Categoria | Criterio e fonte | Condizione | Metodo | Atteso osservabile | Prova minima | Verificatore |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CAT-05 | P90-ILL-2 CA-01 | Uscita positiva di P90 | Estrarre gli ID nell’ordine di IN-01, confrontarli con OUT-01 e confrontare titolo e versione riga per riga con IN-02 | Stesso ordine, zero divergenze e un’unica riga di registro per ID | Versioni di richiesta, registro e dossier, tabella dei confronti | Implementation Engineer assegnato per la verifica in M-ILL. RA accerta il passaggio |

**Profilo di verifica.** Dossier interno, portata limitata, dipendenze note, complessità e incertezza basse. Il confronto integrale delle due righe è proporzionato a impatto, rischio e reversibilità. Metodo equivalente e campionamento non applicabili, poiché CA-01 richiede tutte le righe.

## D4 Aggregazione e passaggio

- **Aggregazione e blocchi** AG01–AG07. Una singola divergenza accertata o una prova necessaria assente rende il gate insoddisfatto.
- **Interfaccia lifecycle** PRO in TE05. RA verifica AUT, LIB, NREV e NAPR secondo il lifecycle.
- **Derogabilità** P90 §10 dichiara indisponibili alla deroga tutte le prescrizioni locali.
- **Regime locale** Non applicabile — nessun controllo copribile con deroga in questo esempio.

## D5 Rivalutazione e storico

- **Delta e riuso** Cambi di richiesta, registro, dossier, criterio o metodo richiedono verifica d’impatto secondo QG-05. L’Implementation Engineer registra i confronti. RA riesamina l’uso ai fini del passaggio.
- **Storico** 0.1.0, prima definizione, ordine iniziale del caso, titolare M-ILL.
- **Impatto o migrazione** Non applicabile — prima definizione.

## E1 Identità e quadro

| Campo | Riscontro |
| --- | --- |
| GR e gate | GR-901-01 · G-901 0.1.0 G901-1 |
| Data o ordine | Dopo il confronto E-01/CA-01/r1, prima del passaggio TE05 |
| Esecuzione, oggetto e versione | E-01 · OUT-01 E-01/dossier/r1 |
| Mandato e baseline | M-ILL · DEC-019 e DEC-031 · criterio P90-ILL-2 |
| Passaggio e guardia | TE05 · E2 · PRO · quadro fittizio SQ-901-1 |
| Esecutore e verificatore | IE del caso M-ILL acquisisce e confronta. RA accerta per TE05 |
| Relazioni | Non applicabile — primo GR per il dossier r1 |

## E2 Applicabilità e ingresso

- **Gate e prerequisiti** Gate A. Ingresso e versione accertati secondo P90 §§03–04 nel caso.
- **Controlli richiesti** CHK-01 applicabile, perché la richiesta è interna e mira all’uscita positiva. Insieme completo.
- **Rami o limiti** Non applicabile — un solo ramo.

## E3 Risultati dei controlli

IN-01 `REQ-01/r1` richiede D-02 e D-01 in quest’ordine. IN-02 è `R1`. Il dossier è `E-01/dossier/r1`.

| ID | Titolo e versione attesi in R1 | Titolo e versione osservati in OUT-01 r1 |
| --- | --- | --- |
| D-02 | Indice, 2.0.0 | Indice, 2.0.0 |
| D-01 | Registro, 1.0.0 | Registro, 1.0.0 |

| CHK | Applicabilità | Esito storico e versione | Metodo, atteso e osservato | Prova e provenienza | Validità corrente o riuso | Verificatore e contributo |
| --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | A · P90 §08 | PASS · OUT-01 r1 | Confronto integrale. Attesi ordine e zero divergenze. Osservati D-02, D-01 e zero divergenze su due righe | EV-01 `E-01/CA-01/r1`, tabella sopra e riscontro P90 §09. Provenienza IE del caso, limita il giudizio ai campi elencati | VALID, stesse versioni. Riuso inattivo | IE, SOSTENUTO CC03 |

## E4 Trattamenti eccezionali

- **Regime** P90 §10. Nessuna eccezione invocata.
- **Atti e copertura** Non applicabile — controllo ordinario superato e caso privo di derogabilità.

## E5 Aggregato e interfaccia

- **Gate Result** PASS, AG07. CHK-01 SOSTENUTO, Neg 0, Dub 0, Attivi 1, Cop 0.
- **Guardia e restrizione** PRO = V per la versione e il perimetro indicati e l’insieme completo CA-01. M-ILL e P90 §08 forniscono le condizioni di non applicabilità della revisione e dell’approvazione dell’esecuzione. La prova del mandato e delle altre condizioni resta nel quadro del lifecycle.
- **Rivalutazione** Inattiva in SQ-901-1. Una modifica alla versione o alle prove attiva D5.

## E6 Registrazione e storia

- **Registro** L’IE del caso registra il GR dopo il confronto, con le tre versioni e il riferimento a EV-01. Il risultato è ripetibile ordinando la richiesta e confrontando le due righe.
- **Atti di decisione** Il risultato è destinato al RA. L’atto di passaggio e i giudizi sulla definizione del gate non sono oggetto del GR illustrato.
