# WP-006 — Scenari riproducibili

S01–S30 coprono le richieste del mandato. S31–S39 aggiungono gate negativi, indeterminatezza, copertura mancante e altri difetti referenziali. La colonna «Quadro e dati» identifica il grafo iniziale. Semplice indica il dossier P90 con G-901. Complesso indica l’archivio fittizio con HF-001. Ogni caso parte da una copia nuova. Il file dei casi contiene per ciascun ID le modifiche, le relazioni con chiavi esatte e i dati attesi. [Casi strutturati](WP-006-CASI.json) · [Dati e relazioni](../../evidence/examples/FIXTURES.json) · [Registro degli esiti osservati](WP-006-RISCONTRI.md)

| Caso | Quadro e dati, modifica e riferimenti principali | Esito atteso | Fondamento |
| --- | --- | --- | --- |
| S01 · Catena completa | Semplice. P90-ILL-2, dossier r1 e GR-901-01. Le due vie, da criterio e da implementazione, convergono sulla verifica e raggiungono la decisione. | `CATENA_COMPLETA` | ETS-03, MP-06, PS-07 |
| S02 · Ricostruzione inversa | Semplice. Partire da DC-001, usare L15, L14, L13 e le relazioni di verifica, poi raggiungere la fonte, il criterio, il mandato e la versione. | `ORIGINE_RICOSTRUITA` | ETS-03, MP-12.1 |
| S03 · Requisito senza verifica | Semplice. Aggiungere un requisito e un criterio applicabili, con fonte e implementazione ma senza una verifica per CA-02. | `REQ_WITHOUT_VERIFICATION` | ETS-03, PS-06 |
| S04 · Verifica senza criterio | Semplice. Togliere L07 fra CA-01 e VFY-001. Il metodo e l’oggetto restano registrati. | `REQ_WITHOUT_VERIFICATION,VERIFICATION_NO_CRITERION` | ETS-03, PS-06 |
| S05 · Risultato senza prova | Semplice. Togliere L10, lasciando a portata il record dell’esecuzione e VR-001. | `RESULT_NO_EVIDENCE` | ETS-02, MP-06.2 |
| S06 · Prova di versione diversa | Semplice. EV-01 è trasferita a r2 mentre VFY-001 e VR-001 valutano r1. | `EVIDENCE_WRONG_VERSION` | ETS-02, MP-07.2 |
| S07 · Identità duplicata | Semplice. Includere una seconda riga con la stessa chiave EV-01. | `DUPLICATE_ID` | ETS-03 |
| S08 · Riferimento inesistente | Semplice. Aggiungere una relazione verso la chiave assente dossier::VR-X. | `UNRESOLVED_LINK` | ETS-03 |
| S09 · Riscontro insufficiente | Semplice. Il reperto è consultabile e pertinente a r1, ma il giudizio di sufficienza è negativo. | `EVIDENCE_INSUFFICIENT` | ETS-02, MP-06.2 |
| S10 · Sola dichiarazione | Semplice. La prova è sostituita da una dichiarazione del produttore. Il riferimento e il risultato dichiarato rimangono. | `DECLARATION_ONLY` | ETS-01, MP-06.1 |
| S11 · Test ripetuto | Semplice. Avviare un processo separato sul dataset dossier. Attesi due ID in ordine, zero divergenze, SHA-256 coincidente ed exit code 0. | `TEST_RIPRODOTTO` | ETS-02, MP-06.2 |
| S12 · Test non riproducibile | Semplice. Simulare indisponibilità della dipendenza richiesta per ripetere VFY-001. Lo storico resta consultabile e il nuovo esito non viene affermato. | `NON_RIPRODUCIBILE` | ETS-02, MP-06.2 |
| S13 · Hash corrispondente e dato errato | Semplice. Ripetere sul dataset broken. Le righe osservate hanno l’hash dichiarato ma D-01 contiene 1.1.0 anziché 1.0.0. Attesi una divergenza ed exit code 1. | `INTEGRO_MA_ERRATO` | ETS-02, MP-06.1 |
| S14 · Impatto circoscritto | Complesso. Il cambiamento riguarda il metodo di confronto dei metadati. Si raggiungono il relativo risultato e i suoi usi, non il risultato indipendente di inventario. È una selezione da valutare, non una decisione automatica di invalidazione. | `IMPATTO_CIRCOSCRITTO` | ETS-04, MP-07.2, QG-05 |
| S15 · Impatto trasversale | Complesso. La modifica riguarda K17/r1 condiviso da entrambe le verifiche. Si raggiungono entrambi i risultati e il quadro. | `IMPATTO_TRASVERSALE` | ETS-04, LC-05, QG-05 |
| S16 · Impatto indeterminato | Semplice. È ignoto se il delta tra r1 e r2 cambi il confronto. Il nuovo uso attende una verifica. | `RIUSO_IN_ATTESA` | ETS-04, MP-07.2 |
| S17 · Riuso dimostrato | Semplice. È disponibile un giudizio sintetico di RV. Il criterio e il metodo restano quelli di VFY-001, la sola presentazione di r2 cambia e EV-01 resta utilizzabile per l’uso dichiarato. | `RIUSO_PERTINENTE` | ETS-04, MP-07.2, QG-05 |
| S18 · Riuso illegittimo | Semplice. La nota di non impatto non è stata accertata dall’autorità competente. Un PASS precedente non giustifica il nuovo uso. | `RIUSO_NEGATO` | ETS-04, MP-07.2 |
| S19 · Invalidazione di un positivo | Semplice. Agganciare un record distinto che invalida VR-001 all’ordine 4. Il PASS resta registrato ma non si può usare al tempo successivo. | `POSITIVO_INUTILIZZABILE_STORICO_CONSERVATO` | ETS-04, MP-07.2, LC-05 |
| S20 · Fallimento storico conservato | Complesso. R-ARC-02 è FAIL. La copertura attuale appartiene al passaggio TE08 e alla versione r2. Il risultato storico rimane FAIL. | `FAIL_CONSERVATO_CON_COPERTURA` | ETS-04, QG-04, MP-09.2 |
| S21 · Rettifica documentata | Complesso. Aggiungere una nota corretta con ID distinto, motivo e legame L18. Verificare entrambe le versioni della registrazione. | `RETTIFICA_CON_ORIGINALE` | ETS-04, MP-11.2 |
| S22 · Risoluzione ordinaria | Complesso. Registrare per la seconda causa un accertamento ordinario di RA con prova pertinente e un nuovo riscontro. È un fondamento per RIP, non un atto di ripresa. | `RISOLUZIONE_ORDINARIA_ACCERTATA` | ETS-05, MP-09.2, LC-06 |
| S23 · Risoluzione eccezionale | Complesso. Atto preventivo, rischio accettato, compensazione e TI03 sono dichiarati nel caso. L’AP ha accettato per TE08 allo stesso oggetto e versione. | `COPERTURA_ECCEZIONALE_VALIDA` | ETS-05, MP-08, MP-09.2, QG-04 |
| S24 · Deroga scaduta | Complesso. Rivalutare il quadro all’ordine 9. La copertura cessa al suo limite e R-ARC-02 resta storico. | `COPERTURA_ECCEZIONALE_SCADUTA` | MP-08.2, QG-04, LC-06 |
| S25 · Autorità inidonea | Semplice. Un IE è registrato come decisore TE05. Il catalogo adottato richiede RA. | `AUTORITA_INIDONEA` | ETS-05, MP-02.2, MP-10.2 |
| S26 · Quadro obsoleto | Semplice. Il quadro dispone di r1 e revisione attesa sq-01. Prima del passaggio sono rilevati r2 e sq-02. Il confronto individua entrambe le differenze. | `SNAPSHOT_OBSOLETO` | ETS-05, LC-04 |
| S27 · Più Quality Gate | Complesso. GR-902 coperto, GR-903 favorevole e GR-904 escluso con fondamento. L’insieme è completo. PRO è V mentre LIB resta F. | `PRO_V_SENZA_AUTORIZZAZIONE_IMPLICITA` | ETS-05, QG-03, QG-04 |
| S28 · Riscontro parzialmente accessibile | Semplice. Un derivato è consultabile per identità, mentre il verificatore non può consultare la proprietà necessaria. Il custode è noto e il PASS non è utilizzabile. | `EVIDENCE_NOT_ACCESSIBLE` | ETS-06, MP-06.2 |
| S29 · Verifica mai eseguita dichiarata completa | Semplice. Il registro VFY indica NOT_EXECUTED e permane un esito positivo dichiarato. Un riferimento con dati non attesta l’esecuzione. | `RESULT_WITHOUT_EXECUTION` | ETS-01, ETS-02, MP-10.1 |
| S30 · Handoff senza chat | Complesso. Avviare un nuovo processo in sola lettura con HF-001 e riferimenti della consegna. Ricostruire mandato, versione, giudizio, blocco, operazione correttiva e condizioni di TE17. | `HANDOFF_RICOSTRUITO_CON_BLOCCO` | ETS-07, MP-10.1, LC-06 |
| S31 · Gate negativo isolato | Complesso. GR-903 registra FAIL. Il GR coperto e l’esclusione documentata non compensano la carenza. | `PRO_F` | QG-03, MP-05.2 |
| S32 · Gate indeterminato | Complesso. GR-903 è INDETERMINATE e gli altri restano verificabili. La guardia attende. | `PRO_IGNOTA` | QG-03, LC-03 |
| S33 · Artefatto senza mandato | Semplice. Togliere L04 dall’implementazione. Le versioni restano presenti ma la catena al mandato è interrotta. | `VERSION_NO_MANDATE` | ETS-03, MP-01.2 |
| S34 · Cambio privo di motivazione | Complesso. Svuotare la motivazione di CH-001 conservando le versioni e il riferimento. | `CHANGE_NO_REASON` | ETS-04, MP-07.1 |
| S35 · Relazione obsoleta | Semplice. La relazione prova–risultato è marcata come obsoleta nel quadro corrente. L’ID e la storia restano. | `OBSOLETE_LINK` | ETS-03, MP-07.2 |
| S36 · Requisito privo di implementazione | Semplice. La relazione L03 viene rimossa. La verifica esistente non prova la catena di implementazione del requisito. | `REQ_WITHOUT_IMPLEMENTATION` | ETS-03, PS-07 |
| S37 · Decisione con fondamento interrotto | Semplice. Rimuovere l’unico riferimento L15 fra lo snapshot e la decisione. Il valore dichiarato non costituisce base. | `DECISION_NO_BASIS` | ETS-05, LC-04 |
| S38 · Insieme dei gate incompleto | Complesso. GR-903 resta atteso ma il collegamento allo snapshot manca e non è accertato alcun esito negativo pertinente. | `PRO_IGNOTA` | ETS-05, QG-01, QG-03 |
| S39 · Evidenza orfana | Semplice. Togliere L09. Il riferimento L10 usato dal risultato resta, ma il collegamento con l’acquisizione non è più risolvibile. | `EVIDENCE_ORPHAN` | ETS-03, MP-06.2 |

## Ripetizione e limiti

Dalla radice usare `python evidence/checks/validate_model.py` su Windows o `python3 evidence/checks/validate_model.py` su macOS, con Python 3.10 o successivo. Il controllo legge solo file della consegna. Per ogni caso applica le modifiche in memoria al quadro dichiarato, calcola il riscontro e lo confronta con l’atteso e con il registro osservato. S11 e S13 ripetono in un processo separato il confronto deterministico delle righe. S30 avvia un processo che ricostruisce il contesto soltanto dai file del pacchetto e dal catalogo adottato. Le condizioni esatte, i ruoli e le chiavi del caso sono nel dato strutturato.

Gli atti e i valori di qualità e autorizzazione negli esercizi sono illustrativi. Il calcolo controlla riferimenti, struttura e decisioni astratte sui dati dichiarati. S12 riproduce la classificazione documentale di una ripetizione non disponibile. S28 non accede a un reperto riservato. I casi di impatto individuano record candidati al riesame e non invalidano un risultato reale. L’autorità e l’autenticità degli atti, i giudizi di non impatto e l’accesso a prove reali si accertano nel contesto competente.
