# REPORT-004 — Lifecycle & State Machine

**SDP 0.1.0 (Foundation)** · 30 novembre 2026 · **READY FOR REVIEW**

## Stato iniziale e mandato

All’avvio Git indicava `D:/Brain/04-Experiments/ex` come radice, ramo `main`, working tree pulita, nessun remote e HEAD `45092fe1ea3f70dfc69879762530bbb149b618c8`. WP-003-R1 era consegnato per revisione. Il Project Owner ha comunicato REVIEW PASSED, approvazione e adozione del Protocol Standard, e ha autorizzato esclusivamente WP-004. Il commit `6ad056da31402a6e8d549235f21a020611452459` registra l’atto in DEC-026. Le fonti adottate sono i blob del Master Protocol `d5c51e924e13cd168523bb6a9e608254e1c29978` e del Protocol Standard `2a2757d4b8bcf223b22188b6996362b5f6623c6b`. [Mandato](../work-packages/WP-004-LIFECYCLE-STATE-MACHINE.md) · [Decisioni](../DECISIONS.md) · [Stato](../PROJECT-STATUS.md)

## Analisi delle fonti

| Fonte | Riscontro usato nel modello |
| --- | --- |
| [Master Protocol](../MASTER-PROTOCOL.md) e consegne [WP-002](REPORT-002-MASTER-PROTOCOL.md), [WP-002-R1](REPORT-002-R1-MASTER-PROTOCOL-REVISION.md) | MP-04 distingue avvio, verifiche e chiusure. MP-05 determina fatti e condizioni di passaggio. MP-07 preserva esiti per versione e impedisce il riuso automatico. MP-09 richiede un esito per ogni causa e la ripresa accertata a parte. MP-10 conserva l’autorità umana anche per eccezione, rischio e nuovo mandato. |
| [Protocol Standard](../protocols/PROTOCOL-STANDARD.md), [template](../protocols/PROTOCOL-TEMPLATE.md) e [istruzioni](../protocols/COMPILAZIONE-E-VALIDAZIONE.md) | Le sezioni 03–11 forniscono input, ruoli, procedura, condizioni di uscita, evidenze, impedimenti e decisioni applicabili. L’identità dell’edizione è distinta dall’istanza di esecuzione. |
| [Rapporti WP-003](REPORT-003-PROTOCOL-STANDARD.md) e [WP-003-R1](REPORT-003-R1-PROTOCOL-STANDARD-REFINEMENT.md), [P90](../protocols/examples/P90-dossier-documentale.md) e [P91](../protocols/examples/P91-verifica-pacchetto.md) | Applicabilità e inattività hanno prove esplicite. P90 prova la necessità di un percorso con controlli ed esito finale senza giudizi di esecuzione ulteriori. P91 distingue conclusione prevista, condizione di ripresa e approvazione applicabile al solo avviso. |
| [Rapporto WP-001](REPORT-001-REPOSITORY-INITIALIZATION.md), [istruzioni del repository](../AGENTS.md), [indice dei mandati](../work-packages/README.md) e [registro delle decisioni](../DECISIONS.md) | Baseline adottata, confine operativo, cronologia e consegna per revisione. Il mandato precedente non autorizza il successivo. |

## Modello adottato e alternative

| Decisione | Motivazione | Alternativa valutata |
| --- | --- | --- |
| DEC-027 · Mandato M, esecuzione E e impedimento I | Ogni istanza ha identità e storia proprie. Eseguito, verificato, revisionato e approvato descrivono fatti associati al perimetro e alla versione. Il completamento positivo è un passaggio distinto. | Un solo stato globale avrebbe accorpato l’autorità, l’attività corrente e cause concorrenti. Una catena obbligatoria dei quattro fatti avrebbe forzato passaggi inapplicabili. |
| DEC-028 · Guardie a tre valori e quadro atteso | Identità, autorità, prove e ordine documentato permettono di replicare la decisione. L’informazione insufficiente lascia il lavoro in attesa. | Considerare falso ogni dato mancante confonderebbe divieto accertato e assenza di prova. L’ordine del solo orario dichiarato potrebbe appianare un conflitto concorrente irrisolto. |
| DEC-029 · Correzione autorizzata e ripresa separata | La fase resta consultabile durante il fermo. Il rientro correttivo conserva il mandato e la storia. La risoluzione per causa prepara la ripresa, che richiede altre prove e un mandato efficace. | Uno stato indistinto «Bloccato» perderebbe la fase e i dati per la ripresa. Sbloccare al primo esito favorevole ignorerebbe le altre cause. |
| DEC-030 · Catalogo Markdown autorevole | Stati, guardie e transizioni sono leggibili come tabelle. Matrice e Mermaid sono confrontati voce per voce. Uno strumento in sola lettura controlla anche i dati degli scenari. | Un secondo catalogo JSON o YAML aggiungerebbe due fonti editabili. Un motore di transizione di produzione aggiungerebbe persistenza e applicazione tecnica fuori mandato. |

[Norma](../lifecycle/LIFECYCLE.md) · [Glossario](../lifecycle/GLOSSARY.md) · [Catalogo degli stati](../lifecycle/STATI.md) · [Catalogo delle transizioni](../lifecycle/TRANSIZIONI.md) · [Matrice](../lifecycle/MATRICE-TRANSIZIONI.md) · [Diagrammi Mermaid](../lifecycle/DIAGRAMMI.md) · [Invarianti](../lifecycle/INVARIANTI.md)

| Ciclo | Stati effettivi | Catalogo transizioni | Terminale |
| --- | --- | --- | --- |
| Mandato | M0 Proposto, M1 Concesso, M2 Sospeso, M3 Cessato | TM00–TM06, 7 righe | M3 |
| Esecuzione | E0 Preparazione, E1 Esecuzione, E2 Verifica, E3 Revisione, E4 Decisione, E5 Chiusura, E6 Conclusa | TE00–TE17, 18 righe | E6 con esito POSITIVO, RIFIUTATO o ANNULLATO |
| Impedimento | I0 Aperto, I1 Risolto | TI01–TI04, 4 righe | I1 per l’occorrenza identificata |

Le 29 righe espandono 50 archi al variare dell’origine dichiarata. Ogni stato ha un ingresso effettivamente osservato almeno una volta nei dati di scenario. WP-005, WP-006 e WP-007 hanno soltanto punti di integrazione documentali nella norma.

## Matrice di tracciabilità

| Fonte adottata | Vincolo applicato | Elemento del modello | Riscontro |
| --- | --- | --- | --- |
| [MP-01](../MASTER-PROTOCOL.md#mp-01-authority-model) | Precedenza, autorità sul mandato e gestione dei conflitti | LC-01, LC-03, TM00–TM06, AUT, INV01/02/09 | S02, S15, S18, S21–S23, S29 |
| [MP-02](../MASTER-PROTOCOL.md#mp-02-governance-model) | Ruoli per decisione e indipendenza dal contributo materiale | RV, AP, RIV, FAV, TE06, TE09–TE11, INV03 | S05, S06, S16, S24 |
| [MP-03](../MASTER-PROTOCOL.md#mp-03-normative-language) | Condizioni e autorità verificabili | LC-03, congiunzione delle guardie, fonti di inapplicabilità | S19, S28, S29 |
| [MP-04](../MASTER-PROTOCOL.md#mp-04-lifecycle-principles) | Ingresso, verifiche, motivazioni e chiusure | AVV, ESE, TE01/02/12/13/14, LC-07 | S01, S02, S03, S06, S17 |
| [MP-05](../MASTER-PROTOCOL.md#mp-05-transition-control) | Fatti indipendenti, riscontri adeguati e divieto di autorizzazione implicita | LC-02/03/07, PRO, APP, INV07–INV10 | S01, S03, S06, S18, S19, S24 |
| [MP-06](../MASTER-PROTOCOL.md#mp-06-evidence-policy) | Evidenze sufficienti per oggetto, versione e metodo | ESE, PRO, LC-04, INV05 | S03, S07, S08, S12 |
| [MP-07](../MASTER-PROTOCOL.md#mp-07-change-control) | Iterazioni interne, decisioni formali e rivalutazione per versione | LC-05, COR, CAM, COL, TE06/15/16, INV02/05/06 | S04, S05, S07, S14, S15, S20, S22, S26 |
| [MP-08](../MASTER-PROTOCOL.md#mp-08-exception-handling) | Ammissibilità, autorizzazione preventiva, rischio e compensazioni | ECC, FAV, TI03, INV03/06/11 | S12, S13 |
| [MP-09](../MASTER-PROTOCOL.md#mp-09-failure-handling) | Fermo per perimetro, correzione già autorizzata, risoluzione e ripresa | LC-06, I0/I1, ORD, RIP, TI01–TI04, TE17, INV04/11/12 | S04, S09–S13, S17, S21, S26 |
| [MP-10](../MASTER-PROTOCOL.md#mp-10-ai-compliance) | Autonomia delimitata, riserve umane e riscontri reali | AUT, PO, AP, LC-02/03/07, INV01/02/03/09 | S02, S15, S16, S18 |
| [MP-11](../MASTER-PROTOCOL.md#mp-11-versioning-policy) | Edizioni, efficacia e storia ricostruibile | LC-01/04/05, CAM e INV05/06/12 | S07, S20, S22, S26 |
| [MP-12](../MASTER-PROTOCOL.md#mp-12-compliance-model) | Giudizio limitato ai fatti, al perimetro e alla versione | LC-03/04, attesa e registrazione, INV07/13 | S08, S19, S27, S29 |
| PS-01–PS-03 | Fonte superiore, applicabilità e identità dell’edizione | LC-01/03, GLOSSARY e CAM | P90/P91 sulle sezioni 01 e 12, S07 |
| PS-04 e PS-05 | Avvio, dipendenze, ruoli e biforcazioni locali | AVV, E0/E1, TE00/01 e COR | S01, S02, S14, S23 e P91 03–06 |
| PS-06 e PS-07 | Output, esiti di uscita, criteri, tracciabilità e fatti registrati | ESE, PRO, LC-02/04/07, TE02/12/13 | S01, S03, S06, S08, S17, S20 e P90 07–09 |
| PS-08 e PS-09 | Impedimenti, eccezioni, revisione e responsabilità decisionali | LC-06, TI01–TI04, TE03/06/07/09/17 | S05, S09–S13 e P91 10–11 |

## Validazione e riproduzione

**Controllo locale in sola lettura.** Dalla radice eseguire `python lifecycle/checks/validate_model.py` con Python 3. Usa la sola libreria standard e i cataloghi, la matrice, i diagrammi e le tabelle del pacchetto. Confronta gli archi e gli ingressi, cerca stati irraggiungibili e uscite assenti, verifica la disgiunzione dei percorsi concorrenti di inoltro, l’esistenza delle fonti normative citate e la presenza delle guardie di autorità e di verifica sui passaggi critici. Esegue gli scenari a partire dai fatti esplicitati. Il comando integro ha dato codice 0, **13 stati, 29 transizioni, 50 archi, 34 guardie e 13 invarianti dichiarate**. [Controllo](../lifecycle/checks/validate_model.py)

**Dati ed esiti.** S01–S20 coprono i venti casi del mandato. S21–S30 estendono la copertura a scadenza, riattivazione, concorrenza, scelta esplicita incompatibile e percorsi senza uno dei giudizi. Nei 30 scenari sono stati esercitati **93 passi**, di cui **54 ammessi, 36 negati e 3 in attesa**. Per ogni passo l’esito osservato coincide con l’atteso, inclusi origine conservata e destinazione. Tutte le 29 transizioni sono state ammesse almeno una volta. Dieci modifiche deliberate in copie temporanee sono state rilevate, comprese alterazioni di destinazione, autorizzazione, terminalità, disgiunzione, diagrammi, matrice e riferimenti. [Scenari riproducibili](evidence/WP-004-SCENARI.md) · [Esiti osservati e modifiche di prova](evidence/WP-004-RISCONTRI.md)

**Valutazione documentale.** È stata riesaminata la semantica di autorizzazione, obsolescenza e storia (INV01–INV06), delle decisioni e dei terminali (INV07–INV10 e INV12), nonché della ripresa e della concorrenza (INV11 e INV13). La prova strutturale esercita il modello sulle guardie date. La ricostruzione di guardie e autorità da atti reali, la conservazione storica in un archivio e la riconciliazione di scritture concorrenti richiedono osservanza e controlli configurati. Il confronto documentale usa i riscontri E-01, E-11 ed E-12 per verificare l’interpretazione del Protocol Standard. [Riscontri documentali](evidence/WP-004-RISCONTRI.md) · [Invarianti e fonti](../lifecycle/INVARIANTI.md)

**Pacchetto.** Generare lo ZIP dal commit di consegna con `git -c core.autocrlf=false archive --format=zip --output=SDP-0.1.0-WP-004-review.zip HEAD`. Il commento ZIP identifica il commit. Confrontare inventario e byte con `git ls-tree -r --name-only <commit>` e `git show <commit>:<percorso>`, quindi verificare le CRC ed eseguire il controllo locale da una copia estratta. Confrontare i blob delle fonti con DEC-019 e DEC-026. I rapporti storici si leggono negli ZIP corrispondenti con le loro versioni originali.

| Controllo tecnico | Esito osservato |
| --- | --- |
| `git diff --cached --check` | Codice 0. |
| Collegamenti dalla radice estratta | 36 documenti Markdown, 252 collegamenti interni risolti, di cui 46 con ancora. I riferimenti relativi sono risolti rispetto al documento di origine e le ancore confrontate con i titoli della destinazione. |
| Inventario, CRC e contenuto | 37 file, compreso il controllo Python. Tutte le CRC e i confronti con i byte dei blob Git hanno dato esito valido. |
| Verifica dalla copia estratta | Il comando ha replicato le 30 tracce osservate e i risultati strutturali registrati. |
| Fonti adottate e consegne storiche | Entrambe le fonti identiche ai blob adottati. Rapporti e mandati storici coincidenti con HEAD iniziale. Quattro archivi storici con SHA-256 invariato e CRC valide. |

## Criteri di accettazione

| Criterio | Esito |
| --- | --- |
| Modello determinabile, stati e transizioni identificabili | LC-01–LC-04, cataloghi, matrice e diagrammi confrontati. I casi senza fatti determinanti restano in attesa. |
| Esiti indipendenti e autorità esplicite | LC-02 e LC-07, ruolo per riga, S01, S06, S16 e S24. |
| Iterazione, impedimenti, invarianti e mancanza di bypass | LC-05 e LC-06, catalogo INV01–INV13, casi di rientro e fermo e controlli sulle copie alterate. |
| Venti esercizi richiesti e riscontri riproducibili | S01–S20, registro osservato per ogni passo e controllo eseguito dalla copia estratta. |
| Fonti preservate e riferimenti coerenti | Blob delle fonti adottate, cronologia di adozione, controlli dei riferimenti e matrice di tracciabilità. |
| Assenza di contraddizioni note e prontezza per revisione | Il confronto del catalogo, della baseline e degli scenari non ha evidenziato divergenze residue nel perimetro verificato. |

## Limiti, avanzamento e stato finale

La validazione dei diagrammi confronta nodi e archi delle sorgenti Mermaid. La verifica delle guardie dipende dall’applicabilità del Master Protocol e della baseline e dalla qualità dei riscontri disponibili. Rimane da valutare in mandati successivi come accertare automaticamente autorità, identità, versioni, efficacia e ordine degli eventi. Il controllo locale opera sui documenti e sugli scenari del pacchetto.

Avanzamento calcolato per conteggio non ponderato degli otto Work Package della roadmap. Le revisioni correttive concorrono al Work Package originale. **Implementazione 4/8 (50%)**, con WP-001–WP-004 consegnati. **Revisione conclusa 3/8 (37,5%)** e **approvazione 3/8 (37,5%)** comprendono WP-001, WP-002 tramite R1 e WP-003 tramite R1. La revisione indipendente del WP-004 resta da svolgere.

**WP-004 è READY FOR REVIEW.** Approvazione e adozione del modello attendono la decisione umana. WP-005 richiede un mandato distinto.
