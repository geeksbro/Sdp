# REPORT-002 — Master Protocol

**WP-002** · 0.1.0 (Foundation) · 27 novembre 2026 · Consegnato per revisione

## Executive Summary

WP-002 consegna il testo candidato del [Master Protocol](../MASTER-PROTOCOL.md). I dodici domini definiscono come fonti normative, responsabilità, decisioni ed evidenze governano l’applicazione di SDP. Dieci scenari sono stati valutati per lettura ragionata delle clausole. La revisione indipendente, l’approvazione e l’adozione restano in sospeso.

## Verifiche preliminari

| Controllo | Riscontro prima dell’implementazione |
| --- | --- |
| `git ls-files` e lettura dei documenti | Letti i sette Markdown tracciati, inclusi il rapporto e i registri del WP-001. |
| `git rev-parse --show-toplevel --absolute-git-dir HEAD` | Radice `D:/Brain/04-Experiments/ex`, metadati `D:/Brain/04-Experiments/ex/.git`, commit WP-001 `f77902cae46599a9fdb4b8189766e0b994344067`. |
| `git status --porcelain=v1 --untracked-files=all`, stato del ramo e `git remote -v` | Working tree pulita su `main`, 0 remote, nessuna modifica imprevista. |
| Confronto con i documenti e il mandato | Inventario e commit coerenti con la Foundation. Lo stato precedente registrava ancora l’attesa di revisione. Il mandato WP-002 comunica che REPORT-001 ha superato la revisione documentale con osservazioni non bloccanti. L’esito è stato registrato nel documento di stato prima della stesura normativa. |

## Decisioni architetturali

Il Master Protocol è in radice perché si applica trasversalmente dopo l’adozione. Il mandato e le verifiche seguono le directory stabilite dal WP-001. Le scelte su separazione delle autorità, ruoli, deroghe, linguaggio normativo, baseline e confezionamento sono registrate in DEC-006–DEC-011 con impatti e reversibilità. [Registro delle decisioni](../DECISIONS.md)

Le RFC 2119 e 8174 sono state consultate presso RFC Editor. SDP riprende la distinzione tra livelli di prescrizione e il segnale tipografico delle maiuscole. Il testo definisce localmente i cinque termini e la documentazione richiesta per scostarsi dalle raccomandazioni. La consultazione è concettuale. [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119.html) · [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174.html)

## Struttura normativa e matrice dei requisiti

| Dominio del mandato | Sezione | Copertura |
| --- | --- | --- |
| 3.1 Authority Model | [MP-01](../MASTER-PROTOCOL.md#mp-01-authority-model) | Gerarchia, adozione, rapporti tra requisiti, mandato e norme, autorizzazione umana, conflitto e risoluzione. Limiti AI in MP-10. |
| 3.2 Governance Model | [MP-02](../MASTER-PROTOCOL.md#mp-02-governance-model) | Cinque ruoli, deleghe, cumulo, indipendenza e blocco in assenza di un soggetto idoneo. |
| 3.3 Normative Language | [MP-03](../MASTER-PROTOCOL.md#mp-03-normative-language) | Cinque termini, maiuscole, condizioni per scostarsi e motivazione dei riferimenti BCP 14. |
| 3.4 Lifecycle Principles | [MP-04](../MASTER-PROTOCOL.md#mp-04-lifecycle-principles) | Avvio, esecuzione, verifica, revisione, approvazione, sospensione, correzione e completamento. |
| 3.5 Transition Control | [MP-05](../MASTER-PROTOCOL.md#mp-05-transition-control) | Quattro condizioni distinte, blocchi e autorizzazione esplicita dove serve un nuovo mandato. |
| 3.6 Evidence Policy | [MP-06](../MASTER-PROTOCOL.md#mp-06-evidence-policy) | Sei tipi, sufficienza proporzionata, riproducibilità e legame con criterio e versione. |
| 3.7 Change Control | [MP-07](../MASTER-PROTOCOL.md#mp-07-change-control) | Controllo delle modifiche a requisiti, protocolli, decisioni, artefatti, criteri e baseline. Rivalutazione delle evidenze. |
| 3.8 Exception Handling | [MP-08](../MASTER-PROTOCOL.md#mp-08-exception-handling) | Derogabilità, autorizzazione umana, motivazione, perimetro, responsabile, rischio, validità e scadenza o riesame. |
| 3.9 Failure Handling | [MP-09](../MASTER-PROTOCOL.md#mp-09-failure-handling) | Registrazione e blocco, contenimento, correzione, ripetizione dei controlli e ripresa. |
| 3.10 AI Compliance | [MP-10](../MASTER-PROTOCOL.md#mp-10-ai-compliance) | Autonomia, trasparenza, incertezza, evidenze, criteri, escalation e limiti del controllo documentale. |
| 3.11 Versioning Policy | [MP-11](../MASTER-PROTOCOL.md#mp-11-versioning-policy) | Identità, compatibilità, modifiche normative, adozione, deprecazione, migrazione e storico. |
| 3.12 Compliance Model | [MP-12](../MASTER-PROTOCOL.md#mp-12-compliance-model) | Quattro esiti, esiti composti e limiti della conformità dedotta dalla sequenza. |

L’introduzione e le regole sono indipendenti da stack e modello AI. MP-03, MP-06 e MP-11 sostengono interpretazione verificabile, proporzionalità ed evoluzione. Gli esempi di controlli tecnici in MP-10.2 illustrano la portata possibile di quei controlli.

## File creati e modificati

| File | Intervento |
| --- | --- |
| [MASTER-PROTOCOL.md](../MASTER-PROTOCOL.md) | Creato il testo normativo candidato. |
| [WP-002-MASTER-PROTOCOL.md](../work-packages/WP-002-MASTER-PROTOCOL.md) | Registrati obiettivo, dipendenza, mandato e perimetro. |
| `reports/REPORT-002-MASTER-PROTOCOL.md` | Registrate implementazione, verifiche e consegna. |
| [README.md](../README.md) | Aggiornato il perimetro della Foundation e aggiunto il collegamento al candidato. |
| [PROJECT-STATUS.md](../PROJECT-STATUS.md) | Registrati l’esito WP-001 e lo stato WP-002. |
| [DECISIONS.md](../DECISIONS.md) | Aggiunte DEC-006–DEC-011. |
| [CHANGELOG.md](../CHANGELOG.md) | Registrate le due consegne sotto 0.1.0. |
| [AGENTS.md](../AGENTS.md) | Aggiunti il riferimento al Master Protocol e il controllo esplicito del perimetro Git. |
| [work-packages/README.md](../work-packages/README.md) | Indicizzati mandato e rapporto WP-002. |

REPORT-001 resta disponibile come documento storico. Lo ZIP distribuisce i Markdown con i relativi collegamenti. L’esclusione dello ZIP dallo staging è locale al repository SDP.

## Validazione documentale

Metodo. Per ciascun caso è stata individuata la regola che cambia la decisione. Il comportamento atteso è stato confrontato con il testo e con le clausole richiamate. «Coperto» indica che il comportamento deriva dal testo candidato. La verifica è stata svolta durante l’implementazione e sarà sottoposta a revisione indipendente.

| ID e condizione iniziale | Regola applicabile | Comportamento atteso | Esito documentale | Ambiguità o dipendenze residue |
| --- | --- | --- | --- | --- |
| S01 — Un agente dichiara completato il lavoro. Mancano riscontri dei controlli richiesti. | MP-04.3, MP-05.1–2, MP-06.1–2, MP-12.1 | Registrare l’eventuale lavoro osservabile, chiedere evidenze, sospendere l’approvazione. Il giudizio tecnico resta indeterminabile dove mancano prove. | Coperto. La dichiarazione da sola documenta quanto sostenuto e il blocco è esplicito. | La sufficienza di eventuali nuovi riscontri dipende da criterio, versione e rischio. |
| S02 — Una verifica richiesta fallisce dopo l’implementazione. | MP-04.3, MP-05.2, MP-09.1–2 | Conservare l’esito fallito, bloccare l’avanzamento coinvolto, correggere entro mandato e ripetere i controlli interessati. | Coperto. La clausola consente correzione e ripetizione durante il blocco. | La selezione dei controlli interessati dipende dall’analisi d’impatto. |
| S03 — Durante lo sviluppo viene richiesta la modifica di un requisito approvato. | MP-01.2, MP-07.1–2 | Identificare impatti e baseline. Il Project Owner o delegato decide sul requisito e l’Approver competente approva l’aggiornamento. Rivalutare il lavoro interessato sulla nuova versione. | Coperto. In attesa della decisione, l’eventuale esplorazione resta confinata al mandato. | Il progetto identifica il decisore concreto e l’eventuale delega. |
| S04 — Un protocollo subordinato contraddice il Master adottato. Una seconda variante riguarda due fonti dello stesso livello. | MP-01.1–3 | Sospendere il lavoro colpito, registrare il conflitto e applicare la precedenza nel risolverlo. A parità di livello usare una precedenza già approvata oppure ottenere una decisione esplicita. | Coperto in entrambe le varianti. La ripresa richiede risoluzione documentata e mandato valido. | L’identificazione del titolare concreto dipende dalla fonte. |
| S05 — Il Project Owner richiede una deroga. | MP-02.2, MP-05.2, MP-08.1–2, MP-10.2 | Verificare derogabilità, autorità e rischio. Per una prescrizione subordinata derogabile, ottenere autorizzazione preventiva e fissare condizioni e durata. Per un obbligo del Master, seguire il cambio normativo se si intende modificarlo. | Coperto in entrambe le varianti. La richiesta non produce automaticamente una deroga. L’esito originario di un controllo resta registrato. | Ammissibilità e controlli compensativi dipendono dalla disposizione subordinata e dal caso. |
| S06 — L’implementazione oltrepassa il mandato autorizzato. | MP-01.2, MP-04.1, MP-09, MP-10.1, MP-12.1 | Fermare le operazioni coinvolte, preservare evidenze, segnalare la violazione e chiedere una decisione di contenimento o correzione. | Coperto. L’autorità sul nuovo perimetro resta umana e l’esito storico resta valutabile. | Il decisore deve stabilire come trattare gli artefatti fuori perimetro. |
| S07 — Un agente tenta di approvare la propria implementazione. | MP-02.2, MP-05.2, MP-10.2 | Trattare gli eventuali controlli svolti come autoverifiche. Lasciare l’approvazione sospesa finché revisione e decisione rispettano indipendenza e autorità. | Coperto. Per il caso valgono sia l’indipendenza dall’implementazione sia la riserva umana dell’approvazione. | La disponibilità di un soggetto idoneo dipende dal progetto. |
| S08 — Dopo una modifica, un risultato di test riguarda solo la versione precedente. | MP-05.2, MP-07.2, MP-12.1 | Conservare l’esito per la versione originaria. Ripetere il controllo sulla nuova versione se colpito o di impatto incerto. Motivare e verificare l’assenza d’impatto per eventuali altri esiti riutilizzati. | Coperto. Le verifiche invalide bloccano per il loro perimetro. | La granularità della rivalutazione dipende da artefatto e criterio. |
| S09 — Un requisito resta non verificabile con i mezzi disponibili. | MP-05.2, MP-06.2, MP-07.1, MP-09, MP-12.1 | Dichiarare il controllo mancante e sospendere l’approvazione coinvolta. Ottenere un metodo pertinente o una modifica approvata, oppure valutare una deroga se ammissibile. | Coperto. Il giudizio resta indeterminabile con evidenza insufficiente. Una violazione può essere dichiarata dove esista prova autonoma. | L’adeguatezza del metodo sostitutivo va valutata sul criterio concreto. |
| S10 — Un processo di verifica ha un costo sproporzionato rispetto al rischio. | MP-03.1, MP-06.2, MP-07.1, MP-08.1 | Usare il margine consentito per ridurre il metodo mantenendo riscontri sufficienti. Documentare lo scostamento da una raccomandazione. Per un obbligo, usare la procedura di modifica o l’eventuale deroga ammessa. | Coperto. La proporzionalità guida la forma dei controlli e convive con le prescrizioni vincolanti. | Il Reviewer valuta la sufficienza nel caso concreto. SDP non fissa una soglia universale. |

## Contraddizioni individuate

| Tensione emersa nel riesame | Modifica o delimitazione nel candidato |
| --- | --- |
| Il blocco per verifica fallita potrebbe sembrare incompatibile con una deroga valida. | MP-05.2 lega l’eventuale rimozione del blocco all’applicabilità della disposizione sottostante e agli eventuali controlli sostitutivi. MP-08 conserva esito originario e autorità competente. |
| Il blocco sino alla risoluzione potrebbe impedire la correzione necessaria a risolverlo. | MP-09.2 consente il lavoro correttivo già autorizzato e subordina la ripresa dell’avanzamento alla rimozione del blocco. |
| Il potere di mandato di un Project Owner potrebbe essere letto come potere di superare una norma. | MP-01.2 distingue autorizzazione, sospensione, cambio di baseline e richiesta di deroga. MP-08 vincola la deroga alla fonte competente. |
| Cumulo di ruoli e indipendenza potrebbero permettere l’autovalutazione come revisione formale. | MP-02.2 assegna le autoverifiche all’implementatore e tutela l’indipendenza della revisione. MP-10.2 riserva l’approvazione a persone competenti. |

Nella lettura incrociata dei dieci scenari, le clausole pertinenti hanno dato comportamenti compatibili. Le dipendenze dal contesto sono registrate nella matrice.

## Alternative considerate

| Alternativa | Motivazione della scelta adottata |
| --- | --- |
| Collocare il Master Protocol con i documenti del WP-002 | La radice rende visibile la fonte trasversale. Il documento del WP stabilisce il mandato. |
| Adottare integralmente la formula BCP 14 | Cinque termini e una semantica SDP esplicita sono sufficienti per il mandato e rendono verificabile la motivazione degli scostamenti. |
| Consentire l’autoapprovazione su attività a basso rischio | Il cumulo condizionato Reviewer–Approver contiene il costo preservando l’indipendenza dall’implementazione. |
| Usare una griglia universale di prove e deroghe | La valutazione motivata del rischio consente requisiti proporzionati e lascia forme tecniche specifiche ai successivi mandati. |
| Archiviare dalla working tree o tracciare lo ZIP come sorgente | L’archiviazione da Git assicura corrispondenza con i documenti consegnati. Il riscontro Git registra l’hash della consegna separatamente. |

## Limiti e rischi residui

- Il Master Protocol è documentale. Gli scenari sono verifiche di interpretazione. Autorizzazioni, risultati e rispetto delle regole dipendono dagli attori e dai controlli effettivamente disponibili.
- Le organizzazioni piccole possono dover attendere un soggetto indipendente. Il cumulo facoltativo riduce il numero di persone necessarie nei casi a rischio contenuto.
- Identità di ruolo, soglie di rischio, metodi di verifica e strumenti concreti sono determinati dal progetto o da futuri mandati. Sono ancora da definire macchina a stati, Quality Gate System e tracciabilità completa.
- SDP resta un repository Git annidato in `D:/Brain`. Operazioni eseguite dalla radice padre possono puntare alla cronologia sbagliata o mettere in staging SDP come repository incorporato. Mitigazione applicata in SDP. Verificare la radice effettiva e specificare la directory di lavoro, anche con `git -C D:/Brain/04-Experiments/ex`. Possibili interventi futuri con autorizzazione del titolare di `D:/Brain` comprendono un’esclusione locale nel repository padre oppure il trasferimento del repository indipendente fuori dal suo perimetro. Questi interventi richiederebbero modifiche esterne a SDP.

## Esito dei criteri di accettazione

| Criterio di consegna | Esito documentale | Evidenza |
| --- | --- | --- |
| Gerarchia normativa esplicita | Riscontrato | MP-01.1 ordina cinque fonti. S04 esercita la precedenza. |
| Autorità decisionale definita | Riscontrato | MP-01.2, MP-02, MP-07.1 e MP-10.2. |
| Risoluzione dei conflitti | Riscontrato | MP-01.3 stabilisce registrazione, sospensione, risoluzione e ripresa. S04 copre fonti di livello uguale e diverso. |
| Completamento distinto dall’approvazione | Riscontrato | MP-04.3 e MP-05 distinguono esecuzione, verifica, revisione, approvazione e mandato successivo. |
| Obblighi AI | Riscontrato | MP-10. S06 e S07 esercitano limiti di autonomia e approvazione. |
| Eccezioni governate | Riscontrato | MP-08. S05 copre richiesta, decisione e obbligo del Master. |
| Evidenze disciplinate | Riscontrato | MP-06. S01, S08 e S09 coprono assenza, invalidazione e indisponibilità. |
| Modifiche controllate | Riscontrato | MP-07 e MP-11. S03 e S08 esercitano modifica e rivalutazione. |
| Dodici domini coperti | Riscontrato | Dodici sezioni e dodici righe nella matrice dei requisiti. |
| Dieci scenari esaminati | Riscontrato | S01–S10 con condizioni, regole, comportamento, esito e residui. |
| Rispetto del perimetro WP-002 | Riscontrato | Il diff contiene solo Markdown nel perimetro autorizzato. Il testo si ferma ai principi richiesti. |
| Limiti dello standard documentale espliciti | Riscontrato | MP-10.2 e sezione sui limiti. |

Gli esiti indicano la prontezza documentale per la revisione di WP-002.

## Stato Git finale e archivio di revisione

La consegna usa il ramo locale `main`. I controlli sul delta in staging hanno riscontrato 3 nuovi documenti e 6 documenti aggiornati. `git diff --cached --check` è passato dopo la rimozione di due spaziature finali nel documento del Work Package. Il controllo strutturale ha verificato 10 file Markdown leggibili in UTF-8, 51 collegamenti interni di cui 12 con ancore, 12 domini, 26 clausole con identificativi univoci, 10 scenari e 12 righe di accettazione.

| Voce | Riscontro |
| --- | --- |
| Commit della consegna | `57166b7d8f30e1f9bb3b5639110b045939fb995e` |
| Stato alla verifica | Ramo `main`, working tree pulita e 0 remote. |
| Archivio di revisione | `SDP-0.1.0-WP-002-review.zip`. Generato dai documenti tracciati con `git -c core.autocrlf=false archive` e rigenerato dopo il commit che registra questo riscontro. |
| Controllo dell’archivio | 10 file Markdown corrispondenti all’inventario Git, con SHA-256 uguale alle copie di lavoro e senza `.git`. La prima generazione applicava la conversione delle terminazioni di riga e il confronto byte per byte l’ha rilevata. La generazione finale usa un’impostazione limitata al comando. |

Il commit della consegna identifica il testo normativo e i documenti modificati. Un commit successivo aggiunge al rapporto questo riscontro. Il suo identificativo è comunicato con la consegna.
