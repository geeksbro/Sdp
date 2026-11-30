# Rapporto WP-009 — Product Context Architecture

**SDP v0.2.0 · Product & Engineering Definition · 2026-11-30 · READY FOR REVIEW**

## Stato iniziale e perimetro

Il repository era pulito su `main`, coincidente con `origin/main` e il commit `0373072a1fe3a911189e23bff93e6a60da3add40` di `v0.1.0`. Il tag annotato aveva oggetto `bd814f172ad1c6bd9bc74ba919e029b3560d2951`. La storia era completa. Il remoto autorizzato `geeksbro/Sdp` risultava privato con branch predefinito `main`. Il branch `development/v0.2.0` risultava assente in locale e sul remoto. L’ho creato in locale dal tag. Gli ZIP storici e il rapporto locale della release risultavano esclusi secondo la configurazione preesistente.

Il mandato riguarda la sola architettura comune, roadmap, esempi e riscontri. Il riesame iniziale ha preso in esame AGENTS, MP-01–MP-12, PS-01–PS-09, Lifecycle e guardie, QG, ETS, P00, G-000, atti di adozione, report precedenti e rapporto della release. DEC-056 circoscrive l’inapplicabilità di un nuovo P00, poiché WP-009 estende la copertura prevista per la stessa finalità di governo. Gli eventi, gli approvatori e le decisioni presenti negli esempi sono simulati. [Mandato e responsabilità](../work-packages/WP-009-PRODUCT-CONTEXT-ARCHITECTURE.md) · [Registro decisioni](../DECISIONS.md)

La suite originale prima del cambio branch ha restituito codice 0 su Windows con Python 3.14.6, 112 digest, 686 link interni di cui 137 con ancora, 51 ID normativi, 54 decisioni, 7 adozioni e 12 controlli PASS. Includeva 152 scenari dei quattro validatori, 15 mutazioni P00, 25 scenari avversariali, tre percorsi integrati e cinque giudizi simulati di autorità. L’esito INDETERMINATO su atti reali e piattaforme ulteriori è un limite dichiarato della suite. [Baseline pubblicata](https://github.com/geeksbro/Sdp/releases/tag/v0.1.0)

## Scelte e alternative valutate

| Decisione | Scelta | Alternativa e trade-off |
| --- | --- | --- |
| DEC-055 | Linea locale di sviluppo e roadmap con WP-009 come unico lavoro autorizzato | Lavorare su `main` avrebbe mescolato candidato e riferimento stabile |
| DEC-056 | Confermare la finalità esistente della Foundation, con verifica esplicita di applicabilità P00 | Una nuova Product Initiation sarebbe necessaria se cambiasse sostanzialmente lo scopo o la promessa. Qui il mandato estende la copertura già pianificata |
| DEC-057 | Involucro condiviso con estensioni di tipo future e authority map | Un nuovo sistema normativo autonomo raddoppierebbe MP, PS ed ETS. Sei file obbligatori alzerebbero il costo per progetti semplici. Profili completamente indipendenti renderebbero fragili le baselines |
| DEC-058 | Distingue prerequisiti, interazioni e riferimenti d’elemento. Le dipendenze di versione e i giudizi seguono ETS | Una sequenza sempre rigida impedirebbe iterazioni con contratti reciproci. Un tipo di legame per ogni concetto introdurrebbe una seconda semantica |
| DEC-059 | Fixture fittizie, convalidatore strutturale e inventario di sviluppo separato dal manifest di release | Aggiornare l’inventario Foundation confonderebbe la versione stabile. Una suite riscritta potrebbe divergere dagli scenari già adottati. Il runner carica la suite originale con il solo inventario del candidato |

## Riscontro dei criteri

| Criteri WP-009 | Riscontro |
| --- | --- |
| CA-01 | [Roadmap v0.2.0](../docs/ROADMAP-v0.2.0.md) con sei WP e confini |
| CA-02/03 | [Catalogo](../artifacts/CATALOGO.md) con sette responsabilità inclusa Vision e matrice delle fonti |
| CA-04/05 | [Dipendenze e impatto](../artifacts/DIPENDENZE.md) con grafo, cicli, cambi formali e matrice. S09–S14, S23–S24 |
| CA-06 | [Architettura](../artifacts/README.md), [glossario](../artifacts/GLOSSARIO.md) e [profilo comune](../artifacts/STANDARD.md). Riscontro D03 |
| CA-07 | [Tracciabilità ETS](../artifacts/TRACCIABILITA.md), catene nei due esempi e prova strutturale degli estremi |
| CA-08 | [Interfacce P01–P04 e gate proposti](../artifacts/INTERFACCE-P01-P04.md). Confronto identità con P00, G-000 e gate già presenti |
| CA-09/10 | [Product Baseline](../artifacts/BASELINE.md) e [Context Loading](../artifacts/CONTEXT-LOADING.md). S14/S15/S18 |
| CA-11/12 | [Proporzionalità](../artifacts/PROPORZIONALITA.md), [Caso A](../artifacts/examples/CASO-A-TURNI.md) e [Caso B](../artifacts/examples/CASO-B-RITIRI.md). S16/S17/S25 |
| CA-13 | [Registro](evidence/WP-009-SCENARI.md) e [dati osservati](evidence/WP-009-ESITI.json). 28 verifiche automatiche e cinque documentali |
| CA-14 | [Uso individuale e RM-009-01](evidence/WP-009-INDIPENDENZA.md), S19/S28 e D04 |
| CA-15 | Le sette identità adottate, i validatori e gli scenari Foundation restano tali. Suite completa dal candidato con inventario separato. [Ripetizione](../docs/VALIDAZIONE-v0.2.0.md) |
| CA-16 | Registri aggiornati, presente rapporto, commit e `SDP-0.2.0-WP-009-review.zip` |

## Verifiche e limiti

Dal candidato eseguire `python tools/validate_wp009.py --json` per riprodurre il registro. Formati, collisioni, versioni, alcune regole di completezza, impatto, blocco del mandato e handoff hanno riscontri eseguibili. Autorità e prove effettive, adeguatezza del contenuto, compatibilità di decisioni non riducibili a una metrica, mitigazioni e assenza d’impatto richiedono giudizi e atti. Le interazioni reali fra più agenti restano da accertare in un progetto. La prova di ricezione locale usa un secondo processo. L’uso individuale rimane vincolato a indipendenza e approvazione umana secondo MP-02.2 e MP-10.2.

Eseguire `python tools/validate_wp009.py --foundation` con l’inventario di sviluppo per riprodurre l’intera suite sul candidato. Il [manifest Foundation](../release/MANIFEST.json) e i validatori preesistenti conservano i byte di release. L’inventario di sviluppo contiene le voci del candidato. Il comando originale `python tools/validate_foundation.py` resta il riferimento sul tag stabile. Sintassi Python 3.10 e libreria standard sono sottoposte a controllo. Windows con 3.14.6 è l’ambiente di questa nuova esecuzione. I risultati Linux e macOS della v0.1.0 restano evidenze storiche. La prova del candidato sulle altre piattaforme resta da eseguire.

Il pacchetto si riproduce dal commit di consegna con `git -c core.autocrlf=false archive --format=zip --output=SDP-0.2.0-WP-009-review.zip HEAD` da `development/v0.2.0`. Il commento ZIP identifica il commit. L’inventario contiene le fonti necessarie a ripetere i controlli da estrazione. Gli archivi precedenti e il rapporto di release locale conservano la loro funzione storica.

| Prova | Riscontro di consegna |
| --- | --- |
| Regressione nel repository e nel clone locale | Suite Foundation con inventario di sviluppo e 12 controlli PASS. 134 digest, 782 link interni, 141 con ancora, 51 ID normativi, 59 decisioni e 7 identità adottate |
| Tag stabile da clone locale pulito | Suite originale con 12 controlli PASS e 112 digest. Sette identità ed esiti storici preservati |
| ZIP estratto | 135 file, CRC e contenuti confrontati con Git. 28 scenari concordi e 11 controlli Foundation PASS. «Storia Git» dichiarato NON_ESEGUITO nella copia senza Git |
| Mutazione di una copia | Il cambio della latenza nella sola proiezione del caso A genera `PROIEZIONE_DIVERGENTE` in S01 e uscita 1 |
| Confini Git | `main` e `v0.1.0` sulle identità iniziali. CRC e SHA-256 dei nove ZIP storici verificati |

## Avanzamento e condizioni residue

**v0.2.0**, conteggio lineare sui sei WP pianificati. Consegna implementata per revisione 1/6 (16,7%), revisione indipendente conclusa 0/6 (0%), approvazione 0/6 (0%). La Foundation rimane 8/8 approvata e pubblicata. Il candidato WP-009 attende giudizio indipendente e atto dell’Approver competente. RM-009-01 documenta il vincolo di indipendenza nell’uso individuale. I futuri protocolli dovranno definire dettagli semantici, criteri, efficacia e responsabilità dei tipi e dei gate. Qualsiasi nuova fase richiede il proprio mandato.
