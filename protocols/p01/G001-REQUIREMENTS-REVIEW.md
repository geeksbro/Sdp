# G-001 — Requirements Review

## D1 Identità e fonte

**Edizione e stato** 0.1.0 · WP-010/P01-R1 · Per revisione. **Titolare** Project Owner di SDP. **Fonte** DEC-060, [P01](../P01-requirements-engineering.md), [Quality Gate System](../../quality/QUALITY-GATE-SYSTEM.md) 0.1.0 WP-005, DEC-036 e [standard PRD](../../artifacts/prd/STANDARD.md). **Obiettivo** stabilire se la revisione candidata descrive requisiti adeguatamente definiti e verificabili per la revisione. La prova riguarda il documento, le sue fonti e i suoi metodi di accettazione.

## D2 Perimetro e prerequisiti

G-001 è richiesto per ogni percorso positivo P01. Il verificatore assegnato registra il riferimento ETS della definizione, il PRD immutabile in E2, il mandato, la Vision, i ruoli e lo Snapshot corrente. AV e RA accertano i propri atti indipendentemente. Il verificatore accerta l’applicabilità di ciascun controllo condizionale con fonte, fatto e motivazione. L’insieme richiesto e l’evidenza dipendono dal perimetro. Per assenza di un ramo registrare N con fondamento. Se manca la condizione per decidere, registrare ?. [Standard QG](../../quality/STANDARD.md)

## D3 Controlli

| ID | Categoria | Criterio P01-R1 | Condizione | Metodo | Atteso | Prova minima | Verificatore |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CAT-01 | CA-01 | Tutti | Confronta mandato con ruoli, operazioni e perimetro | Mandato efficace e pertinente | Atto, assegnazioni, confronto motivato | IE o verificatore assegnato |
| CHK-02 | CAT-13 | CA-01 | Tutti | Risolve Vision e adozione P00 e verifica le premesse | Titolo, versione, limiti ed efficacia coerenti | Vision, atto e riscontri ingresso | IE o verificatore assegnato |
| CHK-03 | CAT-02 | CA-02 | Tutti | Percorre obiettivi e bisogni in andata e ritorno | Copertura o esclusione motivata, inclusi casi limite pertinenti | Mappa e controesempi esaminati | IE o verificatore assegnato |
| CHK-04 | CAT-14 | CA-02 | Tutti | Risale da ogni requisito all’origine dichiarata | Fonte legittima, risolvibile e attribuita | Catena L01 con revisione e limiti | IE o verificatore assegnato |
| CHK-05 | CAT-02 | CA-03 | Tutti | Rilegge enunciati nei contesti ordinari e limite | Esiti univoci, scomponibili e orientati al prodotto | Esiti della contestazione con testo e alternative | IE o verificatore assegnato |
| CHK-06 | CAT-02 | CA-03 | Tutti | Confronta sovrapposizioni, obiettivi e condizioni di conflitto | Duplicati riconciliati e contraddizioni risolte | Mappa del conflitto o del controllo incrociato | IE o verificatore assegnato |
| CHK-07 | CAT-02 | CA-03 | Tutti | Prova a decidere successo e fallimento con i soli criteri | Ogni requisito applicabile ha un CA osservabile e un piano | Criterio, casi, metodo e limiti | IE o verificatore assegnato |
| CHK-08 | CAT-14 | CA-03 | Tutti | Riesamina la provenienza di soglie e regole qualitative | Soglie motivate, metodo esplicito o lacuna qualificata | Fonte, condizioni e responsabilità | IE o verificatore assegnato |
| CHK-09 | CAT-13 | CA-03 | Tutti | Applica la tavola NFR e verifica i criteri pertinenti | Categorie giustificate e qualità applicabili verificabili | Mappa NFR, esclusioni e tracce | IE o verificatore assegnato |
| CHK-10 | CAT-01 | CA-03 | Tutti | Riconcilia priorità, rischio, dipendenze e scope | Classi motivate per versione e condizioni dichiarate | Perimetro e registro decisioni | IE o verificatore assegnato |
| CHK-11 | CAT-13 | CA-03 | Con dipendenze o dubbi di fattibilità | Confronta versioni, responsabilità, compatibilità e alternative | Fattibilità preliminare adeguata al giudizio oppure dubbio esplicito | Contratto o fonte, matrice e limiti | IE o verificatore assegnato |
| CHK-12 | CAT-01 | CA-03 | Con vincoli, preferenze o regole | Risolve autorità, fatti, norma esterna e conflitti | Distinzione corretta e parere pertinente dove necessario | Atto o fonte, limiti e contestazione | IE o verificatore assegnato |
| CHK-13 | CAT-14 | CA-03 | Tutti | Controlla ipotesi, incognite e attribuzione dei fatti | Dichiarazioni qualificate e piano di risoluzione | Registro con effetto, responsabile e termine | IE o verificatore assegnato |
| CHK-14 | CAT-13 | CA-04 | Tutti | Accerta campi, versioni e usabilità della consegna | Elementi O e C attivi risolti secondo standard | Checklist riferita al PRD preciso | IE o verificatore assegnato |
| CHK-15 | CAT-13 | CA-04 | Tutti | Percorre relazioni ETS e risolve versioni e attualità | Catene complete, nei due versi e con atti applicabili | Tracce L01/L02, L07–L15 e L27 pertinenti | IE o verificatore assegnato |
| CHK-16 | CAT-14 | CA-04 | Tutti | Controlla provenienza, metodo, risultato, versione e piani | Riscontri documentali validi e assenza di esiti impropri per piani | Registro delle verifiche e prove accessibili | IE o verificatore assegnato |
| CHK-17 | CAT-06 | CA-05 | Se cambia una base giudicata | Confronta delta, impatto, atti e riuso dei giudizi | I risultati restano storici finché il loro riuso è motivato e provato | L17/L27, versioni ed evidenza della rivalutazione | IE o verificatore assegnato |

**Profilo.** Adeguare la profondità a rischio, incertezza, reversibilità, impatto, complessità e dipendenze. Un campione di esempi può corroborare il metodo, mentre la copertura dei requisiti applicabili include il perimetro intero. Documentare la natura documentale dei riscontri anche quando la categoria riguarda una qualità del futuro prodotto. RV e AP esercitano giudizi distinti e indipendenti sull’oggetto pertinente.

## D4 Aggregazione e passaggio

Applicare [CC01–CC06 e AG01–AG07](../../quality/RESULTS.md) con applicabilità, stato di esecuzione, validità, prova e contributo per controllo. AG07 supporta PRO per G-001 se corrente e riferito alla stessa revisione. Un difetto accertato prevale su un dubbio indipendente (AG02). Una questione rilevante irrisolta, in assenza di carenze già accertate, produce INDETERMINATE. Carenze richieste accertate, mancata prova certa e omissioni applicabili bloccano il passaggio. Un difetto non accertato resta distinto dall’assenza certa di riscontro.

G-001 contribuisce a PRO in TE03, TE07, TE09 e TE12. I retest possono contribuire a RIP per l’operazione pertinente. Mantengono valore autonomo AUT, LIB, RIV, FAV, APP e le altre guardie. La definizione locale non ammette deroghe ai check applicabili. PASS_WITH_EXCEPTION e NOT_APPLICABLE non forniscono il contributo richiesto per la conclusione positiva di P01. FAIL o INDETERMINATE resta registrato e, se ostacola il passaggio, attiva il trattamento LC/MP-09. PASS non attesta il soddisfacimento del prodotto, né costituisce REV o APR. [Integrazione](INTEGRAZIONE.md) · [Registro GR](TEMPLATE-GR.md)

## D5 Rivalutazione e storico

Variazioni di Vision, mandato, versione del PRD, portata, fonte, criterio, prova, applicabilità o validità impongono rivalutazione. Il verificatore MUST fissare esiti e basi originarie. L’uso per un quadro successivo richiede QG-05, L17/L27 e prova di validità, con nuovo GR per il nuovo giudizio. L’atto spetta all’autorità del passaggio. Nessuna migrazione di edizioni adottate è implicita.

| Edizione e revisione | Ordine | Modifica |
| --- | --- | --- |
| 0.1.0 · WP-010/P01-R1 | 2026-11-30 | Prima definizione per revisione, IE su DEC-060 |
