# Rapporto WP-007 — P00 Product Initiation

**SDP 0.1.0 Foundation · 2026-11-30 · READY FOR REVIEW**

## Mandato e baseline

Il Project Owner ha comunicato **REVIEW PASSED** e approvazione di WP-006, ha adottato l’Evidence & Traceability System 0.1.0 e ha assegnato P00 con titolarità normativa al Project Owner. [Mandato scritto](../work-packages/WP-007-PRODUCT-INITIATION.md#mandato-del-project-owner) · [Registro DEC-042](../DECISIONS.md)

La consegna adottata è il commit `aeda04f846c14c792e4ec538b536c7d16c789ff6`, tree `15c7c78beee517720537f3a9e2b8270e98256f8e`, blob ETS `715ca84f3e9b2179e2051b475a5e358623455a6f`. Lo ZIP WP-006 conserva SHA-256 `d87693b32aba592b4e404acfa6a970c0fa9e603ae80550441064ec39238b976b`. DEC-019, DEC-026, DEC-031 e DEC-036 identificano le altre edizioni adottate. I tre validatori iniziali hanno riprodotto 110 scenari complessivi con esito atteso.

Sono stati ricontrollati i mandati, i rapporti storici e le fonti adottate. P90 ha fornito il riferimento per una compilazione breve. P91 ha fornito il caso condizionale e il limite tra rami. G-901 e G-902 hanno fornito la separazione tra definizione ed esecuzione, insieme di gate, esiti e atti. HF-001 ha fornito il riferimento per il recupero di causa, autorità e ripresa da registri portabili.

## Consegna

- [Protocollo P00](../protocols/P00-product-initiation.md), prima edizione 0.1.0, revisione WP-007/P00-R1, con le 12 sezioni canoniche e 16 criteri di accettazione.
- [Quick Start](../protocols/p00/QUICK-START.md), [guida operativa](../protocols/p00/OPERATING-GUIDE.md) e [template](../protocols/p00/TEMPLATES.md) per dossier, giudizi, consuntivo e registrazione G0.
- [Definizione G-000](../protocols/p00/G0-CONCEPT-REVIEW.md) e [matrici](../protocols/p00/INTEGRATION.md) con passaggi, guardie, prescrizioni e prove. Artefatti, origini, versioni e decisioni ricostruibili mediante relazioni ETS adottate.
- [Caso A sui turni iOS](../protocols/p00/examples/A-TURNI.md) e [caso B sulla proposta ambigua](../protocols/p00/examples/B-AMBIGUO.md). Il primo mantiene la decisione limitata alla visione e conserva il dubbio empirico. Il secondo documenta blocco, passaggio di responsabilità e annullamento.
- [Scenari e ripetizione](evidence/WP-007-SCENARI.md), [riscontri e checklist V01–V16](evidence/WP-007-RISCONTRI.md), [inventario preliminare Foundation](evidence/WP-007-INVENTARIO-FOUNDATION.md) e registri SDP aggiornati.

## Decisioni e alternative valutate

| Decisione | Scelta e motivo | Alternativa considerata e conseguenze |
| --- | --- | --- |
| DEC-043 · Identità e giudizi | Proporre G0 come G-000, con REV e APR esplicite sul percorso positivo. Rendere obbligatoria la critica come parte del dossier | Un nome privo di ID rende incerto il riferimento a un GR. Un percorso privo di giudizio indipendente avrebbe lasciato senza verifica l’indipendenza sulle scelte di prodotto |
| DEC-044 · Dossier e proporzione | Un dossier con sezioni citabili è la forma leggera. Identità e provenienza degli atti restano separate. Documentazione più profonda per rischio o perimetro | Un insieme fisso di file genererebbe copie e scostamenti. Un testo senza riferimenti di versione renderebbe fragile la verifica |
| DEC-045 · Sviluppo e autorità | Due effetti distinti per orientamenti del PO e giudizio di AP. Nessuna deroga locale ai passaggi e ai controlli di P00 | La promozione automatica di una scelta o l’approvazione da parte di chi l’ha determinata avrebbe annullato l’accertamento richiesto |
| DEC-046 · Prove | Validatore in sola lettura, fonti Markdown, JSON per ripetere i dati e le mutazioni. Riutilizzo degli strumenti LC e QG per decisione e aggregazione | Una checklist esclusivamente manuale non avrebbe verificato a ogni ripetizione rifiuto, stato, versioni e insieme dei controlli. Un runtime di produzione avrebbe aggiunto dipendenze e autorità fuori mandato |

## Verifiche ripetibili

Ambiente effettivo Windows con Python 3.14.6. Da radice usare `python` seguito da ciascun percorso. Su macOS usare `python3` con Python 3.10 o successivo. File UTF-8, percorsi relativi, dati fissi e libreria standard. Nessuna dipendenza da Xcode per questo lavoro documentale. La compatibilità macOS è progettata e resta da verificare sul dispositivo.

| Comando o prova | Esito osservato |
| --- | --- |
| `protocols/p00/checks/validate_p00.py` | Codice 0. 12 sezioni, 8 clausole, 16 criteri, 12 controlli G0, 29 transizioni e 7 profili di guardia. 42 scenari, inclusi i 30 richiesti. Entrambi i percorsi e le due catene inverse esercitati |
| `protocols/p00/checks/validate_p00.py --handoff` | Codice 0. E-B in E2, r1, MAN-B, GR-B-001 FAIL, I-B-01/I-B-02 aperti. IE C ha ambito di lettura, verifica e domande autorizzate. TE17 richiede RA e AUT/RIP/APER |
| `protocols/p00/checks/negative_mutations.py` | Codice 0. Tutte le 15 alterazioni rilevate con codice non zero e diagnostica attesa |
| `lifecycle/checks/validate_model.py` | Codice 0. 13 stati, 29 transizioni, 50 archi, 34 guardie, 13 invarianti, 30 scenari e 93 passi |
| `quality/checks/validate_model.py` | Codice 0. 7 regole AG, 25 combinazioni, 16 coppie, 15 categorie, 41 scenari e 53 controlli |
| `evidence/checks/validate_model.py` | Codice 0. 27 relazioni, 29 transizioni, 7 guardie QG, 8 template, 39 scenari, due confronti e un handoff ripetibili |
| Riesame documentale | Checklist V01–V16 applicata. Quick Start percorso sui riferimenti del caso A, con riscontri S01–S03, S22, S27, S30 e S42. Esercizio su documenti e dati simulati |

Il registro contiene le 42 righe effettive, le mutazioni e l’output dedicato dell’handoff. Gli esempi sono illustrativi e gli atti umani sono simulati. L’analisi dell’IE non costituisce revisione indipendente. Il validatore accerta struttura, proiezioni, collegamenti e conseguenze sulle premesse fittizie. Le persone e la qualità di un dossier reale richiedono riscontri appropriati.

## Riscontro dei criteri di accettazione

| Condizione del mandato | Evidenza |
| --- | --- |
| Struttura canonica e identità | P00 §01–12, V01–V04 e DEC-042 |
| Dall’idea alla decisione con contestazione e classificazione | P00.1–P00.8, V05–V11 e S01–S16 |
| Artefatti proporzionati, template e guide | Dossier, atti e registri, S17/S18, S38, Quick Start e caso A |
| G0 e integrazioni LC/QG/ETS | G-000 D1–D5, matrici, V12–V16, S19/S20 e S22–S25 |
| Due esecuzioni illustrative e handoff ricostruibile | A, B, S21, S27, S32 e l’output di processo indipendente dalla chat |
| Decisione umana ed esiti alternativi | S26–S37, inclusi rinvio, rifiuto, correzione, stop senza nuovo mandato e ripresa |
| Risultati riproducibili, preservazione e prontezza | 42 scenari, 15 mutazioni, tre regressioni e verifiche dello ZIP. Nessuna contraddizione nota nel perimetro riesaminato |
| Preparazione alla validazione integrata | Inventario preliminare di interfacce, invarianti, prove semantiche, rischi, portabilità e pubblicazione |

## Pacchetto e stato finale

Dalla radice, `git -c core.autocrlf=false archive --format=zip --output=SDP-0.1.0-WP-007-review.zip HEAD` ricrea il pacchetto dal commit di consegna. Il commento dello ZIP identifica il commit. Per la verifica confrontare l’inventario e i byte con Git, controllare CRC, risolvere i link e le ancore dalla copia estratta e ripetere i comandi sopra. I risultati del pacchetto riguardano l’estrazione completa, comprensiva delle fonti necessarie alla verifica.

| Controllo del pacchetto | Esito osservato |
| --- | --- |
| Integrità | 88 file, di cui 79 Markdown, 5 Python e 4 JSON. Inventario, CRC e byte verificati rispetto alla copia Git |
| Navigazione | 595 collegamenti interni risolti, 131 con ancora. Riferimenti portabili e nessuna collisione di percorso senza distinzione tra maiuscole e minuscole |
| Copia estratta | Quattro validatori riusciti. Tutte le 15 mutazioni negative rilevate. Sintassi dei cinque file verificata con grammatica Python 3.10 |
| Conservazione | Cinque fonti adottate, rapporti e mandati storici con identità Git invariata. CRC e SHA-256 dei sette ZIP precedenti verificati |

**Foundation su otto pacchetti**, conteggio non ponderato con revisioni nel pacchetto originario. Implementazione **7/8 (87,5%)**, revisione conclusa **6/8 (75%)**, approvazione **6/8 (75%)**. P00 attende revisione indipendente e gli atti competenti sulla sua adozione. Restano da provare portabilità sul nuovo Mac, indipendenza delle assegnazioni in un progetto reale, gestione di accessi e ordine tra atti concorrenti. Foundation Validation e pubblicazione richiedono il rispettivo mandato.
