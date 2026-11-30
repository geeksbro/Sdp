# Scenari e riscontri WP-013

Eseguire `python tools/validate_wp013.py --json` dalla radice. Il [registro osservato](WP-013-ESITI.json) è confrontato a ogni esecuzione. Le condizioni modificate usano copie indipendenti in memoria. A indica passaggio ammesso in LC, N passaggio negato con fase invariata.

I casi utilizzano input, atti ed evidenze simulate. I controlli valutano struttura, relazioni, fatti dichiarati, compatibilità, policy limitate della fixture e coerenza dei giudizi. Gli strumenti non deducono qualità semantica generale o convalida empirica. [Fixture A/B](../../artifacts/planning/examples/FIXTURES.json) · [Validatore](../../tools/validate_wp013.py)

| Scenario | Condizioni e dati | Metodo | Atteso | Osservato | Evidenza | Limiti |
| --- | --- | --- | --- | --- | --- | --- |
| S01 · Mandato P04 efficace | A, titolo efficace e versioni adottate | Accerta AUT/AVV/LIB e applica TE01 | `A TE01 E1` | `A TE01 E1` | MAN-013@1 e adozioni a monte | Atti simulati |
| S02 · Mandato assente | A, titolo inefficace | AUT falsa → TE01 | `N E0` | `N E0` | Copia del titolo | Stesso perimetro |
| S03 · Baseline tecnica B precedente non adottata | B, coppia tecnica @2 presente ma respinta | AVV falsa → TE01 | `N E0` | `N E0` | GR-301 e adozione assente | Si conserva il caso storico |
| S04 · Versione DS incompatibile | A, DS @1 a fronte di @2 | Confronta versioni e accerta AVV | `N E0` | `N E0` | Baseline alterata nella copia | Controllo documentale |
| S05 · Artefatto applicabile mancante | A, rimuove TRD dal quadro | Risolvi presenza e applicabilità | `N E0` | `N E0` | Versione mancante | Artefatto richiesto |
| S06 · Inapplicabilità motivata per perimetro documentale autonomo | A, perimetro autonomo senza consumo di resa | Valuta motivo e autorità di inapplicabilità | `ESCLUSIONE_MOTIVATA` | `ESCLUSIONE_MOTIVATA` | Atto circoscritto fittizio | Predicato isolato, nessun giudizio complessivo |
| S07 · Requisito coperto con unità e CA | A, REQ mappati a unità e CA | Controlla insiemi, piani e riferimenti | `PIANO_STRUTTURA_VALIDA` | `PIANO_STRUTTURA_VALIDA` | Catalogo unità | Copertura strutturale |
| S08 · Requisito senza copertura | A, rimuove REQ-001 dai riferimenti UNIT | Confronta copertura | `REQ_SENZA_COPERTURA` | `REQ_SENZA_COPERTURA` | Catalogo alterato | Stesso scope |
| S09 · Attività candidata fuori perimetro | A, marca operazione sincronizzazione | Controlla esplicito fuori perimetro | `OPERAZIONE_FUORI_PERIMETRO` | `OPERAZIONE_FUORI_PERIMETRO` | UNIT-READ mutata | Rispetto semantico richiede revisione |
| S10 · Attività senza causa | A, cancella il motivo dell’unità | Verifica campi necessari | `UNITA_SENZA_MOTIVO` | `UNITA_SENZA_MOTIVO` | UNIT-READ mutata | Motivazione testuale |
| S11 · Unità con esito verificabile e DoD | A, unità e DoD distinte | Controlla esiti, prove e autorità | `PIANO_STRUTTURA_VALIDA` | `PIANO_STRUTTURA_VALIDA` | Schede unità | Nessun lavoro eseguito |
| S12 · Unità troppo ampia con esiti indipendenti | A, scheda segnalata troppo ampia | Controlla fatto di granularità | `UNITA_TROPPO_AMPIA` | `UNITA_TROPPO_AMPIA` | UNIT-STORE e rilievo dichiarato | Classificazione qualitativa fornita |
| S13 · Frammento senza un risultato autonomo | A, scheda frammentata senza risultato autonomo | Controlla esito autonomo | `FRAMMENTAZIONE_INGIUSTIFICATA` | `FRAMMENTAZIONE_INGIUSTIFICATA` | UNIT-STORE alterata | Classificazione qualitativa fornita |
| S14 · Deliverable non identificato | A, cancella output | Verifica identificabilità deliverable | `DELIVERABLE_NON_IDENTIFICATO` | `DELIVERABLE_NON_IDENTIFICATO` | UNIT-READ mutata | Atteso futuro |
| S15 · Criterio di completamento mancante | A, rimuove criterio di completamento | Controlla DoD | `CRITERIO_COMPLETAMENTO_MANCANTE` | `CRITERIO_COMPLETAMENTO_MANCANTE` | UNIT-READ mutata | Atteso futuro |
| S16 · Precedenza valida e propagata | A, preparazione precede transitivamente store | Attraversa grafo e closure | `DIPENDENZA_RISOLTA` | `DIPENDENZA_RISOLTA` | UNIT-PREP→UNIT-POC→UNIT-STORE | Precedenze documentate |
| S17 · Dipendenza inesistente | A, arco verso unità inesistente | Risolvi gli estremi | `DIPENDENZA_INESISTENTE` | `DIPENDENZA_INESISTENTE` | Unità assente | Controllo strutturale |
| S18 · Dipendenza circolare | A, ciclo fra preparazione e store | Ricerca dipendenza circolare | `DIPENDENZA_CICLICA` | `DIPENDENZA_CICLICA` | Arco aggiunto | Ciclo non gestito |
| S19 · Ordine incompatibile | A, inverte l’ordine del piano | Confronta ordine e precedenze | `ORDINE_INCOMPATIBILE` | `ORDINE_INCOMPATIBILE` | Ordine mutato | Controllo strutturale |
| S20 · Parallelo su confini vista distinti | A, scope di lettura e modifica disgiunti | Confronta dipendenze e write set | `PIANO_STRUTTURA_VALIDA` | `PIANO_STRUTTURA_VALIDA` | UNIT-READ e UNIT-EDIT | Parallelo condizionato allo store |
| S21 · Parallelo incompatibile su confine condiviso | A, condivide modifica materiale | Confronta write set | `PARALLELISMO_INCOMPATIBILE` | `PARALLELISMO_INCOMPATIBILE` | UNIT-READ mutata | Non stima capacità reale |
| S22 · Prerequisito empirico pianificato | A, PoC a monte dello store | Controlla stato e produttore del prerequisito | `PREREQUISITO_E_PROVA_PIANIFICATI` | `PREREQUISITO_E_PROVA_PIANIFICATI` | P-COMMIT-A e UNIT-POC | Prova futura |
| S23 · Prerequisito empirico irrisolto, bypass | B, ritento precede prova non risolta | Applica CC su violazione dichiarata | `NEGATIVO` | `NEGATIVO` | P-VECTOR e CHK-18 | Nessun invio al vettore |
| S24 · Fattibilità dichiarata risolta senza prova | A, marca PoC risolta senza prova | Controlla condizione e riscontro | `FATTIBILITA_SENZA_EVIDENZA` | `FATTIBILITA_SENZA_EVIDENZA` | P-COMMIT-A alterato | Dichiarazione falsa isolata |
| S25 · Unità pronta sul piano documentale | A, preparazione senza prerequisiti pendenti | Calcola DoR corrente | `READY` | `READY` | UNIT-PREP | Autorizzazione separata |
| S26 · Unità condizionata alla preparazione | A, PoC dopo preparazione | Propaga prerequisiti futuri | `CONDITIONAL` | `CONDITIONAL` | UNIT-POC e UNIT-PREP | Esito atteso |
| S27 · Unità bloccata dalla mappa dati | A, store con lacuna dati | Propaga causa bloccante | `BLOCKED` | `BLOCKED` | P-DATI-A e UNIT-STORE | Solo perimetro esposto |
| S28 · Unità pronta senza autorizzazione | A, preparazione ha DoR ma manca titolo | Verifica readiness e autorità separatamente | `READY / SENZA_MANDATO` | `READY / SENZA_MANDATO` | UNIT-PREP e mandato P04 | Nessuna operazione di prodotto |
| S29 · Verifiche future con L07 e L27 | A, piani con metodi e L07/L27 | Controlla condizioni e relazioni | `AG07 PASS` | `AG07 PASS` | VFY-470–477 | Nessuna prova empirica |
| S30 · Verifica dichiarata eseguita senza evidenza | A, marca prova eseguita senza riscontro | Controlla stato e archi | `PIANO_L08_O_ESITO_INDEBITO` | `PIANO_L08_O_ESITO_INDEBITO` | VFY-471 alterata | Non dimostra reale esecuzione |
| S31 · Invariante senza copertura | A, rimuove INV-03 dalle unità | Confronta invarianti con responsabilità | `INVARIANTE_SENZA_COPERTURA` | `INVARIANTE_SENZA_COPERTURA` | INV-03 senza unità | Valutazione strutturale |
| S32 · Contratto senza attività pertinente | A, rimuove CTR-EMPTY dalle unità | Confronta contratti con responsabilità | `CONTRATTO_SENZA_UNITA` | `CONTRATTO_SENZA_UNITA` | CTR-EMPTY senza unità | Valutazione strutturale |
| S33 · Regressione non considerata | A, rimuove regressione INV-03 | Confronta insieme rischi tecnici e check | `REGRESSIONE_NON_CONSIDERATA` | `REGRESSIONE_NON_CONSIDERATA` | Registro regressioni mutato | Selezione documentale |
| S34 · Punti di integrazione incrementale | A, integra le due slice prima del sistema | Controlla punti e relativa prova | `PIANO_STRUTTURA_VALIDA` | `PIANO_STRUTTURA_VALIDA` | INT-P01–03 | Integrazione futura |
| S35 · Integrazione finale priva di motivazione | A, imposta integrazione finale priva di motivazione | Controlla strategia del dossier | `INTEGRAZIONE_FINALE_NON_MOTIVATA` | `INTEGRAZIONE_FINALE_NON_MOTIVATA` | Strategia mutata | Caso specifico, motivazione valutata a parte |
| S36 · Rischio residuo con responsabile e risposta | A, associa rischio a owner e risposta | Legge contributo CHK-17 | `SOSTENUTO` | `SOSTENUTO` | R-LOCALE, R-DATI | Stima non misurata |
| S37 · Stima ignota con condizione di riesame | A, stima incerta senza data | Controlla base e condizione | `PIANO_STRUTTURA_VALIDA` | `PIANO_STRUTTURA_VALIDA` | Registro UNKNOWN | Nessuna previsione temporale |
| S38 · Data arbitraria in stima ignota | A, fissa data senza base | Controlla coerenza con UNKNOWN | `STIMA_ARBITRARIA` | `STIMA_ARBITRARIA` | Stima mutata | Non stima produttività |
| S39 · Modifica di requisito con propagazione | A, cambia REQ-102 | Segue unità e dipendenze | `UNIT-EDIT,UNIT-INTEGRATE,UNIT-READ,UNIT-STORE` | `UNIT-EDIT,UNIT-INTEGRATE,UNIT-READ,UNIT-STORE` | REQ-102@1 e grafo | Impatto documentale |
| S40 · Modifica di contratto con propagazione | A, cambia CTR-READ | Segue unità e dipendenze | `UNIT-INTEGRATE,UNIT-READ` | `UNIT-INTEGRATE,UNIT-READ` | CTR-READ e grafo | Nessuna modifica alla fonte |
| S41 · Modifica del modello dati con propagazione | A, cambia versione Data | Seleziona unità con contesto esatto | `UNIT-EDIT,UNIT-INTEGRATE,UNIT-POC,UNIT-PREP,UNIT-READ,UNIT-STORE` | `UNIT-EDIT,UNIT-INTEGRATE,UNIT-POC,UNIT-PREP,UNIT-READ,UNIT-STORE` | Data @2 e unità | Stima conservativa d’impatto |
| S42 · Ripianificazione del bypass senza riuso del GR | B, porta prova prima del ritento | Ordina e preserva esito della revisione precedente | `ORDINE_CORRETTO_RIESAME_GR_NECESSARIO` | `ORDINE_CORRETTO_RIESAME_GR_NECESSARIO` | Copia e GR storico | Riesame richiesto, causa non risolta |
| S43 · Riferimento obsoleto del dossier di unità | A, usa TRD @1 nel dossier | Confronta contesto e quadro corrente | `RIFERIMENTO_UNITA_OBSOLETO` | `RIFERIMENTO_UNITA_OBSOLETO` | UNIT-READ mutata | Identità storica conservata |
| S44 · Handoff documentato senza trasferimento di titolo | A, ricevente incaricato soltanto di leggere | Risolvi ricevuta, versione e limiti | `RICEVUTO_SOLA_LETTURA` | `RICEVUTO_SOLA_LETTURA` | Dossier UNIT-READ | Handoff simulato |
| S45 · G-004 favorevole con unità condizionate | A, 24 contributi sostenuti | Applica CC e AG | `AG07 PASS` | `AG07 PASS` | GR-401-P04 e prove | Adeguatezza documentale |
| S46 · G-004 negativo per bypass | B, quattro difetti accertati | Applica CC e AG | `AG02 FAIL` | `AG02 FAIL` | Bypass e GR-401-P04 | Difetto illustrativo |
| S47 · G-004 indeterminato per base probatoria ignota | A, fattibilità documentale non risolta | Applica AG04 | `AG04 INDETERMINATE` | `AG04 INDETERMINATE` | VR-418 mutato | Isola l’aggregazione |
| S48 · Reviewer autore del piano | A, RV autore del piano | RIV falsa → TE07 | `N E3` | `N E3` | Registro ruoli alterato | Altre guardie fissate |
| S49 · Approver tenta di autoapprovare un proprio contributo | A, AP ha contribuito al piano | FAV falsa → TE09 | `N E4` | `N E4` | Registro ruoli alterato | Nessuna autoapprovazione |
| S50 · Tentativo di implementazione su piano già approvato | A, Plan chiuso positivamente ma senza atto operativo | Conclude E6 e prova nuovo TE01 con AUT falsa | `N E0` | `N E0` | GR e APP, titolo solo P04 | Nessuna operazione di prodotto |
| S51 · Studio preliminare autorizzato e consegna ordinaria negata | B, studio esplicito con basi tecniche mancanti | TE01 limitata e TE02 ordinaria negata | `A TE01 E1 / N E1` | `A TE01 E1 / N E1` | Titolo, limiti e adozioni | Materiale preparatorio |
| S52 · Chiusura positiva con unità bloccate e prove future | A, atti distinti e unità pendenti | Esercita percorso fino a E6 | `E6_POSITIVO_PIANO_SENZA_MANDATO_OPERATIVO` | `E6_POSITIVO_PIANO_SENZA_MANDATO_OPERATIVO` | Piano, GR, RV, AP e VFY | Prove software future |
| S53 · Chiusura negativa B con causa e annullamento | B, FAIL, causa e annullamento umano | TI01, TE03 negata, TE14 e TE13 | `E6_ANNULLATO_DOPO_FAIL` | `E6_ANNULLATO_DOPO_FAIL` | IMP-401-P04, DC-401-P04 | Causa resta documentata |
| S54 · OBS-022, arresto per CTR-READ e altri dati | A, CTR-READ e campi non citati | Confronta dati e risolvi stop diretto | `STOP_DATI_CONFERMATO` | `STOP_DATI_CONFERMATO` | OBS-022, P-DATI-A | Chiarimento pendente al titolare |
| S55 · OBS-022, lacuna di dati privata del proprio arresto | A, toglie stop diretto a lacuna nota | Controlla collegamento dati e unità esposta | `LACUNA_DATI_SENZA_STOP` | `LACUNA_DATI_SENZA_STOP` | UNIT-READ mutata | Verifica della disposizione documentale |
| S56 · Inapplicabilità priva di autorità | A, dichiara inapplicabilità senza autorità | Controlla eziologia ed efficacia | `ESCLUSIONE_NEGATA` | `ESCLUSIONE_NEGATA` | Fatto privo di atto | Nessuna esclusione implicita |
| S57 · Evidenza fuori versione | A, evidenza riferita alla versione tecnica | Confronta oggetto Plan e L08 | `PROVA_FUORI_VERSIONE` | `PROVA_FUORI_VERSIONE` | EV-407 mutata | Validità probatoria limitata |
