# Scenari e riscontri WP-010

I dati, gli atti e le attività di prodotto sono simulati. Eseguire `python tools/validate_wp010.py --json` dalla radice. Le funzioni di scenario applicano i dati in memoria su copie indipendenti. Il [registro JSON](WP-010-ESITI.json) contiene gli esiti registrati durante l’esecuzione locale. Il validatore li confronta a ogni nuova esecuzione. [Fixture A/B](../../artifacts/prd/examples/FIXTURES.json) · [Validatore](../../tools/validate_wp010.py)

I casi semantici applicano rilievi espliciti del caso. Il codice verifica che evidenza, classificazione e decisione si propaghino in modo coerente. L’ispezione del testo e delle fonti resta un compito del verificatore competente. Gli esiti `A TE…` indicano passaggio ammesso, `N E…` passaggio negato con fase invariata.

| Scenario | Condizione e dati | Percorso e metodo | Atteso | Osservato | Evidenza pertinente | Limiti |
| --- | --- | --- | --- | --- | --- | --- |
| S01 · Mandato P01 efficace | A, mandato P01 efficace, Vision e ruoli risolti | AVV/AUT/LIB → TE01, modello LC | `A TE01 E1` | `A TE01 E1` | MAN-001@1, ART-001@1 | Efficacia, ruolo e atti simulati |
| S02 · Mandato assente | A, disattiva MAN-001@1 | AUT falsa → TE01, modello LC | `N E0` | `N E0` | A con campo effective falso | Assenza esercitata come nessun titolo efficace |
| S03 · Vision non adottata | A, revoca il fatto di adozione nell’input | AVV falsa → TE01, modello LC | `N E0` | `N E0` | ART-001@1 con adopted falso | Test del dato dichiarato |
| S04 · Requisito con fonte legittima | A, catena di REQ-001@2 e del resto del catalogo | L01, L02 e controlli strutturali | `STRUTTURA_PRD_VALIDA` | `STRUTTURA_PRD_VALIDA` | Fonti e requisiti A | Titolo della fonte valutato nel dossier |
| S05 · Requisito privo di fonte | A, toglie L01 per REQ-001@2 | Risalita dall’obbligo, errore di copertura | `REQUISITO_SENZA_FONTE` | `REQUISITO_SENZA_FONTE` | Grafo A senza arco | Rileva l’assenza strutturale |
| S06 · Obiettivo senza copertura | A, introduce obiettivo senza requisiti | Confronto insiemi di obiettivi e copertura | `OBIETTIVO_NON_COPERTO` | `OBIETTIVO_NON_COPERTO` | Copia A con obiettivo aggiuntivo | Non valuta qualità della copertura |
| S07 · Enunciato ambiguo accertato | A, richiesta «rapidamente» senza effetto distinguibile | CHK-05 → QG CC05 | `NEGATIVO` | `NEGATIVO` | Riscontro simulato EV-105 modificato | Difetto deciso dall’osservatore del caso |
| S08 · Duplicato accertato | A, due schede con identità semantica | CHK-06 → QG CC05 | `NEGATIVO` | `NEGATIVO` | EV-106 con confronto simulato | Equivalenza fornita come giudizio |
| S09 · Contraddizione sul medesimo stato | B, conferma a 30 s e ricevuta obbligatoria a 120 s | Confronto al secondo 31, CHK-06 → CC05 | `NEGATIVO` | `NEGATIVO` | CA-01@2, CA-03@1, EV-106 | Confronto documentale |
| S10 · FR con criterio verificabile | A, FR correzione con caso valido e non valido | Risoluzione CA, CHK-07 → CC03 | `SOSTENUTO` | `SOSTENUTO` | REQ-102@1, CA-02@1, EV-107 | Capacità di verifica sulla carta |
| S11 · NFR con criterio verificabile | A, NFR accessibilità, integrità e offline | Risoluzione CA, CHK-09 → CC03 | `SOSTENUTO` | `SOSTENUTO` | REQ-103–105, EV-109 | Valutazione delle specifiche |
| S12 · Soglia arbitraria accertata | A, soglia di convenienza senza fonte | CHK-08 → CC05 | `NEGATIVO` | `NEGATIVO` | EV-108 con giudizio simulato | La macchina non inferisce arbitrarietà |
| S13 · Criterio di accettazione mancante | A, elenco CA vuoto per REQ-001@2 | Controllo campi e copertura | `REQUISITO_INCOMPLETO` | `REQUISITO_INCOMPLETO` | REQ-001@2 senza CA | Caso in perimetro applicabile |
| S14 · Metodo qualitativo esplicito | A, VoiceOver con checklist, input e giudizio | CHK-08 → CC03 | `SOSTENUTO` | `SOSTENUTO` | CA-04@1, EV-108 | Procedura ispezionata, uso non osservato |
| S15 · Piano di verifica senza esecuzione | A, VFY-201 solo pianificata | Verifica struttura, L07/L27 e assenza L09/L11 | `STRUTTURA_PRD_VALIDA` | `STRUTTURA_PRD_VALIDA` | VFY-201 e CA-01@2 | Soddisfacimento ancora ignoto |
| S16 · Piano presentato come verifica con esito | A, aggiunge PASS a VFY-201 | Verifica coerenza del piano | `PIANO_CON_ESITO_INDEBITO` | `PIANO_CON_ESITO_INDEBITO` | VFY-201 con esito indebito | Rileva esito dichiarato |
| S17 · Ipotesi presentata come fatto | A, classifica ipotesi come FACT | Validazione del tipo dichiarato | `IPOTESI_PRESENTATA_COME_FATTO` | `IPOTESI_PRESENTATA_COME_FATTO` | Prima ipotesi di A alterata | Semantica valutata dal caso |
| S18 · Preferenza elevata a vincolo | A, riepilogo imposto come vincolo privo di atto | CHK-12 → CC05 | `NEGATIVO` | `NEGATIVO` | EV-112 con controesempio simulato | Competenza valutata dal caso |
| S19 · Priorità equiparata a deroga | A, priorità desiderabile usata per sopprimere CA | CHK-10 → CC05 | `NEGATIVO` | `NEGATIVO` | EV-110 con decisione errata simulata | Non automatizza le priorità |
| S20 · Prescrizione di soluzione senza fonte | A, requisito lega tecnologia senza atto | CHK-05 → CC05 | `NEGATIVO` | `NEGATIVO` | EV-105 modificata | Autorità e neutralità decise nel caso |
| S21 · Fattibilità indeterminata | B, contratto su callback e retry ignoto | CHK-11 → CC06 | `DUBBIO` | `DUBBIO` | EV-111, contratto SRC-206 | Indeterminazione limitata alla fattibilità preliminare |
| S22 · Cambia un requisito adottato | A, delta autorizzato su REQ-001@2 dopo l’adozione simulata | Nuova versione e rifiuto di uso GR precedente | `NUOVA_REVISIONE_GIUDIZI_DA_RIVALUTARE` | `NUOVA_REVISIONE_GIUDIZI_DA_RIVALUTARE` | CHANGE, APP-001 e GR-001 storici | Nessuna adozione del nuovo PRD |
| S23 · Cambia un criterio di accettazione | A, delta autorizzato su CA-01@2 | Nuova versione e rifiuto di uso GR precedente | `NUOVA_REVISIONE_GIUDIZI_DA_RIVALUTARE` | `NUOVA_REVISIONE_GIUDIZI_DA_RIVALUTARE` | CA preservato, CHANGE e GR-001 | Non misura la nuova soglia |
| S24 · GR di versione obsoleta | A, GR riferisce ART-002@1 | Controllo associazione GR e versione | `GR_VERSIONE_OBSOLETA` | `GR_VERSIONE_OBSOLETA` | Registro GR modificato | Riuso non dichiarato |
| S25 · Propagazione di impatto oltre il PRD | A, varia soglia PRD come in WP-009 | Propagazione WP-009 delle dipendenze | `PRD->DATA,DS,FLOW,PLAN,TRD; RIESAME; STORICO_INTEGRO` | `PRD->DATA,DS,FLOW,PLAN,TRD; RIESAME; STORICO_INTEGRO` | Fixture storica A e matrice L27 | Seleziona riesame, non dimostra impatto semantico |
| S26 · G-001 favorevole | A, tutti i controlli attivi sostenuti | QG CC/AG sul GR corrente | `AG07 PASS` | `AG07 PASS` | GR-001 e 17 riscontri | Evidenza di ispezione simulata |
| S27 · G-001 negativo con dubbio indipendente | B, contratto ignoto e difetto indipendente | QG: precedenza del negativo su dubbio | `AG02 FAIL` | `AG02 FAIL` | GR-001, CHK-06 e 11 | Oggetto documentale fittizio |
| S28 · G-001 indeterminato, conflitto risolto | B, giudizio su contrasto risolto, il contratto resta ignoto | QG su esito CHK-06 variato e CHK-11 dubbio | `AG04 INDETERMINATE` | `AG04 INDETERMINATE` | Fixture con risoluzione assunta | Isola l’aggregazione, richiede nuovo PRD per uso effettivo |
| S29 · Reviewer coinvolto nelle prove | A, RV ha contribuito alle prove | RIV falsa → TE07 | `N E3` | `N E3` | Registro contributori alterato | Conflitto per questa attività |
| S30 · Tentativo di avvio P02 senza mandato | A, richiede avvio P02 pur avendo concluso P01 | AUT falsa → TE01 | `N E0` | `N E0` | Scope MAN-001@1 | Operazione verificata solo nel modello LC |
| S31 · Tentativo di implementazione senza mandato | A, richiede sviluppo software | AUT falsa → TE01 | `N E0` | `N E0` | Scope MAN-001@1 | Operazione verificata solo nel modello LC |
| S32 · Reviewer indipendente | A, RV separato da autori e prove | RIV vera → TE07 | `A TE07 E4` | `A TE07 E4` | Designazioni e contributori A | Altre guardie assunte vere nell’isolamento |
| S33 · Approver umano idoneo, proponente del bisogno | A, PO proponente e AP designato, redazione IE | FAV simulata → TE09 | `A TE09 E5` | `A TE09 E5` | APP-001 e registro dei contributi | Altre guardie assunte vere nell’isolamento |
| S34 · Approver non umano | A, nessun AP umano idoneo | FAV falsa → TE09 | `N E4` | `N E4` | Elenco umano vuoto | Limitato al ruolo giudicante |
| S35 · Unico umano autore dei criteri | A, unico umano è contributore materiale | FAV falsa → TE09 | `N E4` | `N E4` | PO unico umano, contributi sui criteri | Condizione RM-009-01 simulata |
| S36 · Chiusura positiva con prove software pianificate | A, atti, GR applicabile e cinque piani senza esito | TE00–TE12 sul percorso positivo | `E6_POSITIVO_CON_PROVE_PRODOTTO_PIANIFICATE` | `E6_POSITIVO_CON_PROVE_PRODOTTO_PIANIFICATE` | Grafo PRD, REV-001, APP-001 e piani VFY | Verifiche di prodotto pendenti |
| S37 · Annullamento motivato dopo FAIL | B, FAIL e annullamento umano | E2, TI01, TE14 e TE13 | `E6_ANNULLATO_DOPO_AG02` | `E6_ANNULLATO_DOPO_AG02` | GR-001, IMP-001, DC-001 | Annullamento distinto dal FAIL |
| S38 · Delta formale privo di autorizzazione | A, variazione formale richiesta senza titolo | Controllo del presupposto MP-07 | `CAMBIO_FORMALE_NON_AUTORIZZATO` | `CAMBIO_FORMALE_NON_AUTORIZZATO` | Copia A, atto assente | Non decide competenze reali |

Indipendenza. S29 e S32–S35 esercitano la separazione tra proposta, redazione e giudizi constatando l’effetto sulle guardie. S35 rende concreto [RM-009-01](WP-009-INDIPENDENZA.md). Nessuna decisione reale di approvazione è implicata.

Prove pianificate. S15/S16 esercitano la rappresentazione ETS e il rifiuto di un esito inventato. S36 esercita separatamente il percorso documentale completo con i cinque piani di prodotto pendenti. S27 e S37 mostrano che un mancato giudizio positivo e una chiusura negativa sono fatti distinti.
