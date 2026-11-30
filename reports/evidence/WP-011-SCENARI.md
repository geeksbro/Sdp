# Scenari e riscontri WP-011

I casi usano dati, ruoli e atti fittizi. Eseguire `python tools/validate_wp011.py --json` dalla radice. Il [registro JSON osservato](WP-011-ESITI.json) viene confrontato a ogni esecuzione. Le condizioni modificate sono esercitate su copie indipendenti in memoria. A indica passaggio ammesso nella notazione LC, N passaggio negato con fase invariata.

Le classificazioni semantiche di progetto sono attribuite ai dossier e ai giudizi simulati. Il codice controlla struttura, percorsi, vincoli dichiarati, prove, relazioni ed effetti dei giudizi. [Fixture A/B](../../artifacts/experience/examples/FIXTURES.json) · [Validatore](../../tools/validate_wp011.py)

| Scenario | Condizione e dati | Metodo | Atteso | Osservato | Evidenza | Limiti |
| --- | --- | --- | --- | --- | --- | --- |
| S01 · Mandato P02 efficace | A, titolo efficace e PRD @2 adottato | AUT/LIB/AVV → TE01 | `A TE01 E1` | `A TE01 E1` | MAN-011, APP-001 | Atti simulati |
| S02 · Mandato assente | A, disattiva titolo | AUT falsa → TE01 | `N E0` | `N E0` | Mandato alterato | Stesso perimetro |
| S03 · PRD non adottato, caso B storico | B, copia storica PRD @2 con FAIL | AVV falsa → TE01 | `N E0` | `N E0` | Registro WP-010, prima ricezione B | Nessuna adozione implicita |
| S04 · Versione PRD obsoleta | A, indica @1 a fronte di @2 atteso | Confronto versioni all’ingresso | `N E0` | `N E0` | Versioni della baseline | La storia resta consultabile |
| S05 · Requisito senza copertura | A, toglie REQ-102@1 da tutti i compiti | Confronto copertura | `REQ_COMPORTAMENTALE_SCOPERTO` | `REQ_COMPORTAMENTALE_SCOPERTO` | Catalogo TASK mutato | Copertura strutturale |
| S06 · Superficie senza motivazione | A, VIEW-02 senza compiti | Risalita a ragione e fonte | `SUPERFICIE_NON_MOTIVATA` | `SUPERFICIE_NON_MOTIVATA` | Superficie mutata | Non valuta opportunità estetica |
| S07 · Flusso ordinario completo | A, consultazione nominale | Attraversa FLOW-01 | `LIST→LOAD→READ→LIST` | `LIST→LOAD→READ→LIST` | INT-OPEN, READ, EXIT | Sequenza documentale |
| S08 · Alternativa per turno assente | A, turno scomparso | Attraversa FLOW-ALT-01 | `LIST→LOAD→MISSING→LIST` | `LIST→LOAD→MISSING→LIST` | INT-OPEN, MISS, BACK | Dati fittizi |
| S09 · Stato vuoto con informazione distinta | A, elenco accertato vuoto | Controlla classe ST e condizione | `STATO_VUOTO_RISOLTO` | `STATO_VUOTO_RISOLTO` | INT-EMPTY | Distinzione nel testo, non d’uso |
| S10 · Attesa precede la lettura | A, avvio di lettura | Risolvi stato intermedio | `LIST→LOAD→READ→LIST` | `LIST→LOAD→READ→LIST` | ST-LOAD nel FLOW-01 | Tempo reale non osservato |
| S11 · Errore di orari | A, intervallo non valido | Controlla ramo di errore | `ERRORE_RISOLTO` | `ERRORE_RISOLTO` | INT-BAD | Verifica della descrizione |
| S12 · Recupero da errore | A, correzione di un errore e uscita | Attraversa FLOW-ALT-02 | `READ→EDIT→INVALID→EDIT→READ` | `READ→EDIT→INVALID→EDIT→READ` | INT-BAD, FIX, ABANDON | Focus e dati specificati |
| S13 · Salva offline | A, salvataggio senza rete | Controlla condizione e copertura | `OFFLINE_RISOLTO` | `OFFLINE_RISOLTO` | INT-SAVE e REQ-103 | Nessuna prova di rete |
| S14 · Permesso negato e ritorno | B, collegamento fuori assegnazione | Attraversa FLOW-ALT-01 | `DRIVER→DENIED→DRIVER` | `DRIVER→DENIED→DRIVER` | INT-DENY e DRIVERBACK | Nessun servizio di autorizzazione esercitato |
| S15 · Interruzione e ripristino | A, interruzione e riapertura | Attraversa FLOW-03 | `EDIT→INTERRUPT→RESTORE→LIST` | `EDIT→INTERRUPT→RESTORE→LIST` | INT-INTR, RESUME e HOME | Nessuna esecuzione su telefono |
| S16 · Invio irreversibile con conferma e alternativa | B, invio già sottoposto a riepilogo | Conferma e via di rientro | `PROTEZIONE_RISOLTA` | `PROTEZIONE_RISOLTA` | INT-SEND e ABORT | Effetto irreversibile simulato |
| S17 · Interazione ripetuta con singolo effetto | B, ripete conferma mentre attende | Controlla transizione con stato invariato | `RIPETIZIONE_RISOLTA` | `RIPETIZIONE_RISOLTA` | INT-REPEAT e CON-301 | Un singolo effetto è regola documentata |
| S18 · Navigazione senza uscita valida | A, rimuove uscita dall’errore | Raggiungibilità inversa da stati usabili | `NAVIGAZIONE_SENZA_USCITA` | `NAVIGAZIONE_SENZA_USCITA` | INT-BACK assente | Condizioni del grafo |
| S19 · Stato applicabile non definito | A, rimuove stato LOAD | Risoluzione estremi | `STATO_NON_DEFINITO` | `STATO_NON_DEFINITO` | ST-LOAD assente | Controllo strutturale |
| S20 · Interazione incompatibile con PRD | B, proposta espone indirizzo al revisore | Confronto di fatto, CHK-07 e CC05 | `NEGATIVO` | `NEGATIVO` | INT-AUDIT e REQ-204@1 | Conflitto dichiarato nel dossier |
| S21 · Token semantico valido | A, TOK-TEXT risolve primitiva | Risoluzione alias su due temi | `DS_STRUTTURA_VALIDA` | `DS_STRUTTURA_VALIDA` | TOK-TEXT e TOK-INK | Valori e riferimenti |
| S22 · Alias verso token inesistente | A, alias a voce non inventariata | Risoluzione degli estremi | `TOKEN_INESISTENTE` | `TOKEN_INESISTENTE` | TOK-ASSENTE | Pretesa strutturale |
| S23 · Alias in ciclo | A, due semantici con dipendenza reciproca | Ricerca ciclo per tema | `CICLO_TOKEN` | `CICLO_TOKEN` | TOK-TEXT e TOK-STATUS mutati | Il token non viene materializzato |
| S24 · Componente privo di responsabilità | A, cancella responsabilità CMP-01 | Controllo campi richiesti | `COMPONENTE_SENZA_RESPONSABILITA` | `COMPONENTE_SENZA_RESPONSABILITA` | Componente mutato | Adeguatezza semantica da giudicare |
| S25 · Variante incoerente | A, aggiunge stato inesistente | Riferimento variante a stato | `VARIANTE_INCOERENTE` | `VARIANTE_INCOERENTE` | CMP-02 alterato | Controllo della dichiarazione |
| S26 · Duplicazione di responsabilità di componente | A, nuova chiave, responsabilità identica | Confronto della responsabilità esplicita | `COMPONENTE_DUPLICATO` | `COMPONENTE_DUPLICATO` | Duplicato CMP-99 | Sinonimi richiedono giudizio |
| S27 · Tema alternativo incompleto | A, sopprime tema scuro per un token | Completezza di tutti i temi dichiarati | `TEMA_INCOMPLETO` | `TEMA_INCOMPLETO` | TOK-STATUS alterato | Nessuna analisi della resa |
| S28 · Regola di accessibilità mancante | A, rimuove AX per i compiti | Copertura strutturale | `REGOLA_ACCESSIBILITA_MANCANTE` | `REGOLA_ACCESSIBILITA_MANCANTE` | Regole AX assenti | Accessibilità reale da provare |
| S29 · Feedback affidato solamente al colore | A, lascia solo canale cromatico | Regola di sufficienza modalità | `SEGNALE_SOLO_COLORE` | `SEGNALE_SOLO_COLORE` | INT-SAVE alterata | Non misura contrasto o percezione |
| S30 · Finalità Motion documentata | A, riscontro di conferma associato a scopo | Controlla MOT, trigger e condizioni | `DS_STRUTTURA_VALIDA` | `DS_STRUTTURA_VALIDA` | MOT-01 | Finalità dichiarata |
| S31 · Nuova azione interrompe animazione | A, nuovo comando mentre il riscontro è attivo | Risolvi ramo su evento | `INTERRUZIONE_MOTION_RISOLTA` | `INTERRUZIONE_MOTION_RISOLTA` | INT-LEAVE e MOT-01 | Nessuna durata misurata |
| S32 · Profilo ridotto documentato | A, modalità ridotta esplicita | Controlla il profilo e il fallback | `DS_STRUTTURA_VALIDA` | `DS_STRUTTURA_VALIDA` | MOT-01, 0 ms e annuncio | Resa futura |
| S33 · Cambio di requisito adottato rende la base obsoleta | A, ipotizza PRD @3 come vigente | Blocca base @2 e propaga WP-009 | `PRD->DATA,DS,FLOW,PLAN,TRD; RIESAME; STORICO_INTEGRO` | `PRD->DATA,DS,FLOW,PLAN,TRD; RIESAME; STORICO_INTEGRO` | Cambio simulato e registro @2 | Selezione d’impatto, non adozione @3 del caso A |
| S34 · Cambio di token condiviso | A, varia TOK-STATUS in un tema | Attraversa alias, CMP e INT | `ALIAS_COMPONENTI_SUPERFICI_PROVE_DA_RIVALUTARE` | `ALIAS_COMPONENTI_SUPERFICI_PROVE_DA_RIVALUTARE` | TOK-FEEDBACK, CMP-02, CMP-03 e usi | Rivalutazione di resa e prove, non riuso automatico |
| S35 · Impatto trasversale WP-009 da Flow | B WP-009, delta sulla versione Flow | Attraversa dipendenze documentali | `FLOW->DATA,DS,PLAN,TRD; RIESAME; STORICO_INTEGRO` | `FLOW->DATA,DS,PLAN,TRD; RIESAME; STORICO_INTEGRO` | Matrice d’impatto WP-009 | Riesame a valle, senza modifiche reali |
| S36 · G-002 favorevole | A, 16 check attivi, due esclusi | Applica CC e AG | `AG07 PASS` | `AG07 PASS` | GR-201 e riscontri | Adeguatezza documentale |
| S37 · G-002 negativo | B, due carenze documentali accertate | Applica CC e AG | `AG02 FAIL` | `AG02 FAIL` | CHK-07/18, GR-201 | Difetti nel caso fittizio |
| S38 · G-002 indeterminato per riscontro ignoto | A, rende ignoto il riscontro CHK-12 | QG AG04 | `AG04 INDETERMINATE` | `AG04 INDETERMINATE` | VR-212 mutato | Isola l’aggregazione |
| S39 · Reviewer in conflitto con la prova | A, RV aggiunto ai contributori | RIV falsa → TE07 | `N E3` | `N E3` | Registro ruoli alterato | Altre guardie fissate |
| S40 · P03 senza mandato proprio | A, richiesta P03 | AUT falsa → TE01 | `N E0` | `N E0` | Mandato P02 | Operazioni solo di modello |
| S41 · Implementazione senza mandato proprio | A, richiesta di sviluppo | AUT falsa → TE01 | `N E0` | `N E0` | Mandato P02 | Operazioni solo di modello |
| S42 · Chiusura documentale con piani pendenti | A, GR, REV, APP e piani futuri | TE00–TE12 con atti distinti | `E6_POSITIVO_CON_PROVE_FUTURE` | `E6_POSITIVO_CON_PROVE_FUTURE` | Coppia A e GR/REV/APP | Soddisfacimento software aperto |
| S43 · PRD B corretto con atto e base distinti | B, nuovo PRD corretto @3 | Risolvi precedente FAIL e adozione simulata @3 | `A TE01 E1` | `A TE01 E1` | CHANGE-301, SNAP-301 e APP-301 | Nessuna sostituzione silenziosa della storia |
| S44 · Annullamento P02 dopo il FAIL | B, causa aperta con annullamento umano | TI01, TE03 negata, TE14 e TE13 | `E6_ANNULLATO_DOPO_FAIL` | `E6_ANNULLATO_DOPO_FAIL` | IMP-201, DC-201 | FAIL e chiusura distinti |
| S45 · L08 indebito su piano software senza oggetto | A, aggiunge L08 improprio su un piano | Confronto relazioni e tipo di VFY | `PIANO_L08_O_ESITO_INDEBITO` | `PIANO_L08_O_ESITO_INDEBITO` | VFY-260 e L08 fittizio | Oggetto software assente |
| S46 · Riduzione movimento omessa | A, rimuove comportamento ridotto | Controllo condizionale MOT | `MOTION_SENZA_RIDUZIONE` | `MOTION_SENZA_RIDUZIONE` | MOT-01 mutato | Prova su dispositivo futura |
| S47 · Approver unico umano e autore | A, unico AP umano è autore | FAV falsa → TE09 | `N E4` | `N E4` | Ruoli alterati e RM-009-01 | Giudizio simulato |
| S48 · Correzione richiesta e autorizzata | A, RV chiede correzioni con mappa d’impatto | TE06 con tutte le guardie V | `A TE06 E1` | `A TE06 E1` | Fixture LC e base di correzione | Ramo alternativo riprodotto |
| S49 · Correzione senza analisi del delta | A, manca mappa d’impatto | CAM falsa → TE06 | `N E3` | `N E3` | Fixture LC | Fase di revisione conservata |
| S50 · Ripresa con causa aperta | B, causa pertinente ancora aperta | RIP falsa → TE17 | `N E2` | `N E2` | Fixture LC senza rimedio | Istanza alternativa, nessuna ripresa del caso chiuso |
| S51 · Risoluzione e ripresa ordinaria nel medesimo stato | B, rimedio ordinario e nuovo riscontro validi | TI02 e poi TE17 | `A TI02 I1 / A TE17 E2` | `A TI02 I1 / A TE17 E2` | Fixture LC con ORD/RIP e AUT | Ramo controfattuale, la fase E2 non avanza |
