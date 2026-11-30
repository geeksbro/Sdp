# REPORT-005 — Quality Gate System

**SDP 0.1.0 (Foundation)** · 30 novembre 2026 · **READY FOR REVIEW**

## Stato iniziale e adozione

All’avvio Git indicava `D:/Brain/04-Experiments/ex` come radice, ramo `main`, working tree pulita, nessun remote e HEAD `f80cc54caadc72f3683e87d8589af3e6f74714b1`. Il Project Owner ha comunicato REVIEW PASSED e approvazione di WP-004, ha adottato l’edizione Lifecycle 0.1.0, testo WP-004, e ha autorizzato WP-005. Il commit `c9da68fd058ed8a60de5434218aeae92fd8f70f0` registra la decisione DEC-031, compreso il tree approvato `398f4d48eff96b7854514cb9fd873b53b19a7e23`. Le fonti Master Protocol e Protocol Standard risultano identiche ai blob adottati in DEC-019 e DEC-026. [Mandato](../work-packages/WP-005-QUALITY-GATE-SYSTEM.md) · [Registro delle decisioni](../DECISIONS.md) · [Stato](../PROJECT-STATUS.md)

## Fonti, modello e scelte

| Fonte riesaminata | Dipendenza del Quality Gate System |
| --- | --- |
| [Master Protocol](../MASTER-PROTOCOL.md), [WP-002](REPORT-002-MASTER-PROTOCOL.md) e [WP-002-R1](REPORT-002-R1-MASTER-PROTOCOL-REVISION.md) | Autorità e indipendenza, qualità delle prove, precedenza, non conformità, eccezioni e giudizi di passaggio. Il sistema conserva la distinzione fra esito tecnico, conformità e approvazione. |
| [Protocol Standard](../protocols/PROTOCOL-STANDARD.md), [template](../protocols/PROTOCOL-TEMPLATE.md), [guida](../protocols/COMPILAZIONE-E-VALIDAZIONE.md), [WP-003](REPORT-003-PROTOCOL-STANDARD.md) e [WP-003-R1](REPORT-003-R1-PROTOCOL-STANDARD-REFINEMENT.md) | CA, EV, riscontri di applicabilità, criteri osservabili, versioni, blocchi e responsabilità vengono riusati nel gate e nel GR. |
| [Lifecycle](../lifecycle/LIFECYCLE.md), [stati](../lifecycle/STATI.md), [catalogo delle transizioni](../lifecycle/TRANSIZIONI.md), [invarianti](../lifecycle/INVARIANTI.md), [controllo adottato](../lifecycle/checks/validate_model.py) e [WP-004](REPORT-004-LIFECYCLE-STATE-MACHINE.md) | Il gate alimenta guardie localizzate. Il lifecycle mantiene la decisione, il fermo, la ripresa, le autorità e il quadro corrente. Il validatore originale è stato rieseguito come controllo di regressione. |
| [P90](../protocols/examples/P90-dossier-documentale.md) e [P91](../protocols/examples/P91-verifica-pacchetto.md) | P90 permette il confronto diretto di due righe. P91 mostra dipendenza versionata, due rami, ripresa e decisioni distinte. Il suo divieto di deroga per le prescrizioni locali resta applicabile. |
| [AGENTS.md](../AGENTS.md), [WP-001](REPORT-001-REPOSITORY-INITIALIZATION.md), [indice dei mandati](../work-packages/README.md) e [decisioni](../DECISIONS.md) | Radice Git, perimetro di intervento, conservazione dell’adozione e separazione tra consegna, revisione e autorizzazione ai mandati successivi. |

| Decisione | Motivazione | Alternativa valutata |
| --- | --- | --- |
| DEC-032 · Esiti distinti e precedenza AG | La prova mancante, l’incertezza, un FAIL reale e una sospensione hanno conseguenze diverse. AG02 impedisce il passaggio quando è accertata una carenza, anche con molti controlli favorevoli. | Un unico stato per qualità, validità, blocco e avvio occultava il motivo. Una media positiva avrebbe compensato requisiti obbligatori. |
| DEC-033 · Accettazione del controllo coperto | Il controllo storico resta FAIL. L’autorizzazione preventiva e l’accettazione per il passaggio hanno ambito e ordine documentati, anche se vale NAPR. | Trattare la decisione sulla consegna come implicita accettazione avrebbe lasciato scoperti i percorsi senza approvazione ordinaria. Rendere PASS il FAIL avrebbe cancellato un dato storico. |
| DEC-034 · Definizione G e registrazione GR | Mantiene metodo e criterio stabili durante l’esecuzione, conserva storia e portata probatoria. Profili di verifica proporzionati cambiano la profondità delle prove, conservando i requisiti. | Un documento unico aggiornato a ogni esecuzione avrebbe reso opaco il confronto delle versioni. Lo stesso carico di verifica per modifiche tipografiche e autenticazione avrebbe trascurato il rischio. |
| DEC-035 · Markdown e controllo in sola lettura | L’aggregazione usa la tabella documentale e il controllo verifica riferimenti, compatibilità con la fonte lifecycle e combinazioni simulate. | Un runtime o un secondo catalogo editabile avrebbe aumentato la possibilità di divergenza e richiesto persistenza, autenticazione e configurazione operative. |

## Materiale consegnato

- [Norma QG-01–QG-07](../quality/QUALITY-GATE-SYSTEM.md) e [glossario](../quality/GLOSSARY.md).
- [Standard con checklist](../quality/STANDARD.md), [template di definizione](../quality/DEFINITION-TEMPLATE.md) e [template di registrazione](../quality/EXECUTION-TEMPLATE.md).
- [Modello dei risultati e matrice AG](../quality/RESULTS.md), [matrice di integrazione lifecycle](../quality/LIFECYCLE-INTEGRATION.md) e [catalogo iniziale](../quality/CONTROL-CATALOG.md).
- [Esempio G-901](../quality/examples/G-901-DOSSIER.md), [esempio G-902](../quality/examples/G-902-ARCHIVIO.md), [scenari](evidence/WP-005-SCENARI.md), [risultati e checklist eseguita](evidence/WP-005-RISCONTRI.md) e [validatore locale](../quality/checks/validate_model.py).
- Aggiornati decisioni, stato, changelog, indice dei Work Package e README. Il nuovo ZIP usa il commit di consegna.

## Matrice di tracciabilità normativa

| Fonte | Vincolo e punto di applicazione | Riscontro |
| --- | --- | --- |
| MP-01 e MP-03 | Precedenza, conflitti, condizione determinabile e prescrizione identificata in QG-01 e CC01–CC02 | Q07, Q09, Q29, Q41 |
| MP-02 | Indipendenza, delega e oggetto della decisione in QG-02, profili RIV e APP, atti QG-04 | Q22, Q31, Q34 |
| MP-04 e MP-05 | AVV, ESE, PRO, RIV, APP, POS e distinzione tra prova, esito e passaggio in QG-03 | Q23, Q24, Q31–Q34, Q36 |
| MP-06 | Sufficienza e provenienza, valore limitato della dichiarazione, atteso e osservato in QG-02, E3 e CC03–CC06 | Q01, Q03–Q06, Q10, Q30 |
| MP-07 | Delta, versioni e riuso motivato in QG-05, TE06 o TE15 quando pertinenti | Q18–Q21 |
| MP-08 | Ammissibilità, atto preventivo, competenza, rischio, compensazioni, scadenza e ambito in QG-04 | Q11–Q17, Q38 |
| MP-09 | Nuove cause, restrizioni, risoluzione ordinaria o eccezionale e ripresa governata in QG-04–QG-05 e RIP | Q03, Q13, Q28, Q35, Q40 |
| MP-10 | Riserva umana, verifica indipendente quando richiesta, AUT e competenza autonome dal gate in QG-02–QG-04 | Q22, Q24, Q31, Q37, Q38 |
| MP-11 e MP-12 | Edizione e validità per versione. Esiti composti e tracciabilità di portata e deroghe in QG-02, QG-05 e RESULTS | Q10, Q13, Q18–Q21, Q29 |
| PS-06 e PS-07 | Criterio, atteso, metodo, prove E3 e collegamento ad oggetto/versione | G-901 e G-902, Q04–Q06, Q08 |
| PS-08 e PS-09 | Impedimenti, derogabilità, riesame, indipendenza e atti distinti in D4, E4 e profili RIV/APP | G-902, Q12–Q17, Q34, Q38, Q40 |
| LC-02–LC-04 | Esiti distinti, guardie ternarie, valutazione prima del passaggio e quadro coerente | Tutte le 16 coppie, Q19, Q22–Q24, Q29, Q30 |
| LC-05–LC-07 | Iterazione interna, effetti di nuova versione, ripresa e chiusura distinti | Q13, Q17, Q18–Q21, Q28, Q35, Q36 |

## Controlli eseguiti

Dalla radice eseguire `python quality/checks/validate_model.py` e `python lifecycle/checks/validate_model.py` con Python 3 senza ottimizzazione. I comandi operano in sola lettura e usano la libreria standard. Le guardie e l’autorità delle transizioni sono lette dal catalogo adottato.

| Controllo | Esito osservato |
| --- | --- |
| Regole AG e struttura | 7 righe AG su 25 combinazioni astratte. Le carenze indipendenti impediscono esiti favorevoli, la sola incertezza resta INDETERMINATE e un gate applicabile vuoto non passa. |
| Matrice e categorie | 16 coppie transizione–guardia corrispondenti al catalogo, tutte e 7 le guardie esercitate, 15 categorie e modelli D/E coerenti. |
| Esercizi documentali con calcolo locale | 41 scenari, inclusi Q01–Q25 richiesti, 53 controlli. 8 passaggi simulati ammessi, 26 negati e 7 in attesa. Ogni esito osservato coincide con quello atteso. |
| Confronto illustrativo | G-901, due righe in ordine con titoli e versioni coincidenti. G-902, due corrispondenze inventariali, una mancanza di lingua, zero immagini e quattro dati compensativi coincidenti. QV01–QV14 percorse in entrambi i casi. |
| Prove negative in copie temporanee | Dieci alterazioni rilevate, comprese omissione di una guardia, passaggio favorevole con carenza, inapplicabilità senza base, autorità indebita e accettazione mancante con NAPR. |
| Regressione WP-004 | Codice 0. 13 stati, 29 transizioni, 50 archi, 34 guardie, 13 invarianti, 30 scenari e 93 passi con 54 ammessi, 36 negati e 3 in attesa. |

I risultati individuali, gli identificativi, le mutazioni e la lettura documentale sono nei [riscontri osservati](evidence/WP-005-RISCONTRI.md). Le condizioni qualitative sono dati dichiarati nei casi astratti. I due esempi espongono valori confrontabili e delimitano gli atti fittizi.

**Riproduzione del pacchetto.** Generare da Git con `git -c core.autocrlf=false archive --format=zip --output=SDP-0.1.0-WP-005-review.zip HEAD`. Il commento ZIP identifica il commit. Ripetere entrambi i comandi dalla copia estratta e confrontare inventario, CRC e byte con `git ls-tree -r --name-only <commit>` e `git show <commit>:<percorso>`. Per i rimandi interni risolvere ciascun percorso dal documento di origine e confrontare le ancore con i titoli della destinazione. La regressione verifica anche l’identità delle fonti adottate e degli archivi storici.

| Controllo tecnico della confezione | Esito osservato |
| --- | --- |
| Spaziatura del delta Git | `git diff --cached --check` ha restituito codice 0. |
| Riferimenti interni | 50 Markdown, 332 collegamenti interni risolti, di cui 49 con ancora. |
| Integrità | 52 file, inclusi i due validatori Python. Inventario, CRC e byte corrispondenti ai blob Git. |
| Ripetizione dalla copia estratta | Entrambi i validatori hanno riprodotto le rispettive serie di risultati registrate. |
| Fonti ed evidenze storiche | Identità dei due blob e del tree lifecycle adottati accertata. Rapporti e mandati precedenti coincidono con HEAD iniziale. Cinque ZIP storici con SHA-256 invariato e CRC valide. |

## Accettazione, limiti e stato

| Criterio | Riscontro |
| --- | --- |
| Sistema formalizzato, strutture canoniche ed esiti univoci | QG-01–QG-07, D1–D5, E1–E6, checklist, livelli del risultato e condizioni CC. |
| Aggregazione, integrazione e autorizzazioni | AG01–AG07, profili e 16 coppie corrispondenti al lifecycle, Q22–Q28 e Q31–Q39. I valori tecnici restano distinti dalla decisione. |
| Deroghe storiche, regressioni e proporzionalità | QG-04–QG-06, G-902, esercizi Q11–Q21 e Q38. Il FAIL coperto resta storico. La profondità dipende dal fattore più esigente tra quelli motivati. |
| Scenari, esempi e ripetibilità | 41 riscontri con atteso, osservato, motivazione e decisione. I due esempi soddisfano la checklist nel perimetro illustrativo. |
| Fonti preservate e regressione lifecycle | Commit e byte adottati accertati. Validatore WP-004 rieseguito. |
| Coerenza e prontezza per la revisione | Il confronto delle fonti, degli esempi e degli scenari non ha rilevato divergenze residue nel perimetro verificato. |

La verifica locale controlla la semantica astratta e la struttura. La validità di un mandato, l’efficacia di una deroga, l’indipendenza di un ruolo e il contenuto di una prova operativa dipendono dai riscontri concretamente accertati. Rischi residui includono classificazione inesatta della fonte, evidenze obsolete non riconosciute e valutazioni di profondità troppo deboli. QG-01, QG-02, QG-05 e QG-06 indicano chi li valuta e con quali dati. L’applicazione automatizzata in produzione richiederà controlli configurati sulle decisioni effettive. WP-006 e WP-007 hanno ricevuto soltanto interfacce documentali.

Avanzamento per conteggio non ponderato degli otto Work Package, con le revisioni incluse nel pacchetto originario. **Implementazione 5/8 (62,5%)**, **revisione conclusa 4/8 (50%)**, **approvazione 4/8 (50%)**. WP-005 è consegnato per revisione indipendente. La decisione di approvazione e l’adozione spettano al Project Owner. WP-006 richiede un mandato distinto.
