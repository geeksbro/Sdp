# Turni personali su iOS — Implementation Plan

**Simulazione documentale.** Tutti gli atti, ruoli e casi sono fittizi. Le unità e le prove di prodotto sono future e il piano non attribuisce un titolo operativo. [Esecuzione P04](ESECUZIONE.md) · [Dossier per unità](DOSSIER.md)

## Identità, baseline e mandato

`turni-fixture::ART-007@2`, proposta fissata all’ordine 20, IE e custode simulati. `turni-fixture::ART-400@1` e `turni-fixture::MAN-013@1` autorizzano pianificazione. Norme Foundation e DEC-060/066/071/076, P04 candidato. Adozioni di prodotto risolte nel caso tramite atti esatti.

| Fonte | Versione | Riferimento |
| --- | --- | --- |
| Vision | `turni-fixture::ART-001@1` | [P00 turni](../../../../protocols/p00/examples/A-TURNI.md) |
| PRD | `turni-fixture::ART-002@2` | [PRD turni](../../../prd/examples/CASO-A-TURNI.md) |
| Flow | `turni-fixture::ART-003@2` | [Flow turni](../../../experience/examples/turni/FLOW.md) |
| DS | `turni-fixture::ART-004@2` | [DS turni](../../../experience/examples/turni/DESIGN-SYSTEM.md) |
| TRD | `turni-fixture::ART-005@2` | [TRD turni](../../../architecture/examples/turni/TRD.md) |
| Data | `turni-fixture::ART-006@2` | [Data turni](../../../architecture/examples/turni/DATA.md) |

Preparazione, modello locale, lettura, correzione di turni esistenti, offline, accessibilità e recupero. Il piano esclude inserimento, cancellazione, sincronizzazione. Priorità e criteri rimangono nel PRD. Profilo semplice. Profilo locale e campioni sintetici. Nessuna operazione esterna.

## Unità e dipendenze

| UNIT@1 | Motivo | Operazioni proposte | Scope | Risultato atteso | REQ | CTR | CMP | INV | VFY | Owner e autorità |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| UNIT-PREP | Fissare ambiente e vincoli prima delle prove | Accertare titoli futuri, profilo, versioni, fonti e domanda empirica | Preparazione tecnica locale | Scheda di ambiente e basi risolte | REQ-103@1, REQ-105@1 | CTR-RECOVER | CMP-STORE | INV-03 | VFY-470 | IE futuro. Titolo operativo circoscritto, pendente |
| UNIT-POC | Ridurre l’incertezza del supporto locale prima di dipenderne | Preparare e, solo con titolo, eseguire prova circoscritta di commit e recupero | Supporto locale fittizio, dati sintetici | Riscontro di capacità e limiti per P-COMMIT-A | REQ-105@1 | CTR-RECOVER | CMP-STORE | INV-03 | VFY-471 | Verificatore futuro. Titolo operativo circoscritto, pendente |
| UNIT-STORE | Offrire un confine intero di persistenza e dominio | Allineare modello, ID e revisione. Realizzare in futuro validazione e custode secondo CTR | Store e dominio locali, nessuna sincronizzazione | Confine di lettura, modello e commit verificati | REQ-102@1, REQ-103@1, REQ-105@1 | CTR-EDIT, CTR-RECOVER | CMP-DOMAIN, CMP-STORE | INV-01, INV-02, INV-03 | VFY-472, VFY-473 | IE futuro. Titolo operativo circoscritto, pendente |
| UNIT-READ | Integrare prima lettura e casi temporali del turno | Unire lettura e vista, associare prima/evento/rivalutazione/effetto/dopo | Elenco e dettaglio, assenza e riposo | Vertical slice di consultazione verificata | REQ-001@2, REQ-104@1 | CTR-READ, CTR-EMPTY | CMP-UI, CMP-DOMAIN | INV-01 | VFY-474, VFY-475 | IE futuro. Titolo operativo circoscritto, pendente |
| UNIT-EDIT | Chiudere la rettifica sullo stesso record con feedback | Unire modifica, errore, riscontro accessibile e ritorno dopo salvataggio | Vista di modifica di turno esistente | Vertical slice modifica e recupero verificata | REQ-102@1, REQ-103@1, REQ-104@1, REQ-105@1 | CTR-EDIT, CTR-RECOVER | CMP-UI, CMP-DOMAIN | INV-01, INV-02, INV-03 | VFY-473, VFY-475 | IE futuro. Titolo operativo circoscritto, pendente |
| UNIT-INTEGRATE | Confrontare l’esperienza combinata con la baseline | Integrare incrementi, ripetere verifica con rete assente e regressioni sull’insieme | Congiunzione lettura/modifica, benchmark del perimetro | Quadro integrato e regole di regressione verificate | REQ-001@2, REQ-102@1, REQ-103@1, REQ-104@1, REQ-105@1 | CTR-READ, CTR-EDIT, CTR-RECOVER | CMP-UI, CMP-DOMAIN, CMP-STORE | INV-01, INV-02, INV-03 | VFY-476, VFY-477, VFY-475 | IE futuro. Titolo operativo circoscritto, pendente |

| Unità | Precedenze | Condizioni | Confine di modifica | DoR | DoD futura | Arresto | Rischio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UNIT-PREP | nessuna | nessuna aggiuntiva | ambiente | Profili e limiti disponibili | Scheda attribuita e conferma delle attività consentite | Fermare la futura esecuzione se titolo o versione non coincidono | R-LOCALE |
| UNIT-POC | UNIT-PREP | nessuna aggiuntiva | prova-isolata | Conferma ambiente e titolo di prova | Esito con oggetto, riscontro di arresto e limiti, oppure stop motivato | Fermare uso della scelta se manca il riscontro | R-LOCALE |
| UNIT-STORE | UNIT-POC | P-DATI-A, P-COMMIT-A | dominio, store | Mappa dati e prova locale risolte | Intervallo, ID, nota, arresto, rientro e commit preservati e verificati | Mappa o prova assente impediscono l’avvio | R-LOCALE |
| UNIT-READ | UNIT-STORE | P-DATI-A | vista-lettura | Prerequisiti store e dati del contratto accertati | Nominale, assenza, tardivo, riposo e accessibilità tracciati | Stop se contesto/orari non risolti o confine store non verificato | R-DATI |
| UNIT-EDIT | UNIT-STORE | P-DATI-A | vista-modifica | Confine dominio e mappa TRD/Data vigenti | Salvataggio, convalida, assistenza, errore e recupero dimostrati | Stop per dati o commit incompleti | R-DATI |
| UNIT-INTEGRATE | UNIT-READ, UNIT-EDIT | nessuna aggiuntiva | quadro-integrato | Esiti delle due slice e baseline coerenti | Esiti prima/dopo, soglia PRD, regressioni ed evidenze approvate | Ripristinare la base e sospendere se soglia o invarianti non sostenute | R-DATI |

| Prerequisito | Tipo | Fatto corrente | Owner | Riscontro richiesto | Arresto | Da unità |
| --- | --- | --- | --- | --- | --- | --- |
| P-DATI-A | documentale | BLOCKED | Titolare TRD con custode Data | Mappa input/output/effetti completa, versionata e con conferma di compatibilità | Fermare store, lettura, modifica e prove dipendenti fino a risoluzione | autorità esterna all’unità |
| P-COMMIT-A | empirica | FUTURE | Verificatore del profilo locale | Riscontro su arresti controllati e commit intero nel profilo iOS autorizzato | Fermare uso dello store e integrazione fino a riscontro | UNIT-POC |

Ordine del candidato. UNIT-PREP → UNIT-POC → UNIT-STORE → UNIT-READ → UNIT-EDIT → UNIT-INTEGRATE. Gli archi partono da ogni precedenza o prerequisito verso l’unità che lo consuma. Le azioni future sono subordinate a titolo di operazione specifico. I riscontri della preparazione e della PoC riducono la prima incertezza tecnica. Lo store e le slice dipendenti restano fermati da P-DATI-A. Dal confine comune derivano lettura e modifica, verificabili separatamente, prima della congiunzione.

## Incrementi, integrazione e regressioni

| Dipendenza dichiarata | Tipo | Condizione e riscontro |
| --- | --- | --- |
| UNIT-PREP → UNIT-POC | Documentale, autorizzativa | Scheda ambiente e titolo di prova risolti |
| UNIT-POC e P-COMMIT-A → UNIT-STORE | Empirica, verifica | Proprietà del commit e riscontro pertinente sul profilo |
| P-DATI-A → UNIT-STORE, UNIT-READ e UNIT-EDIT | Documentale | Chiarimento TRD/Data e versioni compatibili prima del lavoro |
| UNIT-STORE → UNIT-READ e UNIT-EDIT | Tecnica, funzionale | Confine comune e risultati precedenti accertati |
| UNIT-READ e UNIT-EDIT → UNIT-INTEGRATE | Integrazione e verifica | Esiti delle slice risolti prima del confronto integrato |

| Punto | Unità | Confine e motivazione | Prova prima e dopo |
| --- | --- | --- | --- |
| INT-P01 | UNIT-STORE, UNIT-READ | Prima integrazione dominio/lettura | VFY-474 e riscontro store prima e dopo |
| INT-P02 | UNIT-STORE, UNIT-EDIT | Confine modifica/custodia | VFY-473 e retroverifica lettura |
| INT-P03 | UNIT-INTEGRATE | Quadro di sistema dopo le slice | VFY-476/477, prove AX e rollback a base stabile |

| Unità | Unità | Parallelo condizionato |
| --- | --- | --- |
| UNIT-READ | UNIT-EDIT | Confini vista separati e stessa revisione stabile del contratto. Nessuna modifica concorrente allo store |

Le due slice possono essere preparate in parallelo su confini vista distinti dopo lo store e con fonti risolte. Se toccano insieme dominio, store o DS condiviso, sequenziare e riaprire il riesame. Prima di ogni congiunzione verificare le revisioni e il confine determinante. Al conflitto sospendere i rami esposti e conservare la baseline. Ripristinare la base stabile se l’esito di recupero è applicabile e verificato.

Regressioni da selezionare su CTR-READ, CTR-EDIT, CTR-RECOVER, INV-01, INV-02, INV-03, AX-01/02, TEMA E FEEDBACK DS. Verificare anche la versione dei campi, le dipendenze trasversali e l’ordine degli eventi. Confrontare prova ante/post nel proprio contesto. L’esito integrato futuro non sostituisce le prove delle unità.

## Verifiche, fattibilità e stime

| VFY pianificata | Tipo | Criterio | Metodo previsto | Evidenza futura | Oggetto e condizioni attesi |
| --- | --- | --- | --- | --- | --- |
| VFY-470 | compatibilità | CA-05@1 | Confrontare profilo iOS, configurazione, scelta e limiti prima della PoC | Scheda attribuita e riscontri | Dispositivo e toolchain autorizzati |
| VFY-471 | PoC | CA-05@1 | Arrestare prima e dopo commit e riaprire in una prova isolata | Oggetto, sequenze, versioni e limiti | Dati sintetici e titolo separato |
| VFY-472 | unitaria e persistenza | CA-02@1 | Confrontare parità, stesso giorno, intervallo inverso, nota e identità | Esiti di dominio e record con versioni | Copia locale sintetica |
| VFY-473 | recupero e integrazione | CA-05@1 | Modifica, revisione concorrente, rifiuto, arresto e ultima versione intera | Record, transizioni e riscontri | Esecuzione futura nel profilo scelto |
| VFY-474 | funzionale | CA-01@2 | Esercitare apertura, attesa, vuoto certo, riposo e riscontro precedente tardivo | Campione, eventi e campi restituiti | Fixture di lettura e contesto correlato |
| VFY-475 | accessibilità | CA-04@1 | Provare lettura e modifica con VoiceOver e movimento ridotto | Checklist, osservazioni e ambiente | Dispositivo e impostazioni richiesti |
| VFY-476 | regressione e riservatezza | CA-03@1 | Esercitare lettura/modifica offline e verificare eventuale flusso di dati nel profilo con rete | Confronti ante/post e riscontro controllato | Campione sintetico e profili previsti |
| VFY-477 | prestazioni e End-to-End | CA-01@2 | Misurare da selezione a dettaglio leggibile rispetto agli 8 s e al campione PRD | Configurazione, campione, misure e limiti | Profilo WP-010, senza derivare soglie nuove |

Le VFY sono in stato PLANNED. L07 lega il criterio. L27 lega la baseline documentale. L08 identifica la specifica versione oggetto quando questa è risolvibile. Nessun risultato è registrato. Le domande empiriche restano prerequisiti, con stop descritti sopra.

| Rischio | Condizione | Responsabile | Risposta |
| --- | --- | --- | --- |
| R-LOCALE | Compatibilità commit/ripristino non dimostrata | Verificatore del profilo | P-COMMIT-A e stop |
| R-DATI | Campi e semantica incompleti | Titolare TRD/Data | P-DATI-A, risoluzione attribuita |

`UNKNOWN` per le stime. Mancano misure su profilo e capacità. Riesame dopo prova autorizzata. Risorse e competenze richieste. Competenze iOS, verifica documentale e di dispositivo, custodia delle copie. Nessuna data impegnata. Il grafo determina precedenze. Un percorso critico temporale richiederebbe stime e capacità accertate.

## Contesto, decisioni e storico

| UNIT | Porzioni autorevoli da caricare | Riferimenti di contenuto |
| --- | --- | --- |
| UNIT-PREP | `turni-fixture::ART-002@2`, `turni-fixture::ART-005@2`, `turni-fixture::ART-006@2` | CTR-RECOVER, INV-03 |
| UNIT-POC | `turni-fixture::ART-002@2`, `turni-fixture::ART-005@2`, `turni-fixture::ART-006@2` | CTR-RECOVER, INV-03 |
| UNIT-STORE | `turni-fixture::ART-002@2`, `turni-fixture::ART-005@2`, `turni-fixture::ART-006@2` | CTR-EDIT, CTR-RECOVER, INV-01, INV-02, INV-03 |
| UNIT-READ | `turni-fixture::ART-002@2`, `turni-fixture::ART-003@2`, `turni-fixture::ART-004@2`, `turni-fixture::ART-005@2`, `turni-fixture::ART-006@2` | CTR-READ, CTR-EMPTY, INV-01 |
| UNIT-EDIT | `turni-fixture::ART-002@2`, `turni-fixture::ART-003@2`, `turni-fixture::ART-004@2`, `turni-fixture::ART-005@2`, `turni-fixture::ART-006@2` | CTR-EDIT, CTR-RECOVER, INV-01, INV-02, INV-03 |
| UNIT-INTEGRATE | `turni-fixture::ART-002@2`, `turni-fixture::ART-003@2`, `turni-fixture::ART-004@2`, `turni-fixture::ART-005@2`, `turni-fixture::ART-006@2` | CTR-READ, CTR-EDIT, CTR-RECOVER, INV-01, INV-02, INV-03 |

Prima caricare piano, indice e atti. Poi risolvere i riferimenti di contenuto, evidenze, decisioni, condizioni e scope. Il dossier d’esempio rende esplicito il limite di ricezione. Il cambio [OBS-022](../../../../reports/evidence/WP-013-OSSERVAZIONI.md) interessa fonti tecniche, Plan e VFY. CR-DATI-A riguarda campo orari/contesto, giorno nella modifica e completamento del record. La risoluzione appartiene a TRD/Data.

@2, prima specifica P04 in questo quadro. Preservare il Plan e il GR prima di un nuovo atto. Un futuro cambio a requisito, contratto o modello dati seleziona unità, integrazioni, verifiche e regressioni.
