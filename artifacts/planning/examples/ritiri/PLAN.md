# Ritiri coordinati — Implementation Plan

**Simulazione documentale.** Tutti gli atti, ruoli e casi sono fittizi. Le unità e le prove di prodotto sono future e il piano non attribuisce un titolo operativo. [Esecuzione P04](ESECUZIONE.md) · [Dossier per unità](DOSSIER.md)

## Identità, baseline e mandato

`ritiri-fixture::ART-007@2`, proposta fissata all’ordine 20, IE e custode simulati. `ritiri-fixture::ART-400@1` e `ritiri-fixture::MAN-013@1` autorizzano pianificazione. Norme Foundation e DEC-060/066/071/076, P04 candidato. Adozioni di prodotto risolte nel caso tramite atti esatti.

| Fonte | Versione | Riferimento |
| --- | --- | --- |
| Vision | `ritiri-fixture::ART-001@1` | [Vision ritiri](../../../examples/CASO-B-RITIRI.md) |
| PRD | `ritiri-fixture::ART-002@3` | [PRD B corretto](../../../experience/examples/ritiri/PRD-CORRETTO.md) |
| Flow | `ritiri-fixture::ART-003@3` | [Esperienza B corretta](../../../architecture/examples/ritiri/EXPERIENCE-CORRETTA.md) |
| DS | `ritiri-fixture::ART-004@3` | [Esperienza B corretta](../../../architecture/examples/ritiri/EXPERIENCE-CORRETTA.md) |
| TRD | `ritiri-fixture::ART-005@3` | [Architettura B corretta](ARCHITETTURA-CORRETTA.md) |
| Data | `ritiri-fixture::ART-006@3` | [Architettura B corretta](ARCHITETTURA-CORRETTA.md) |

Pianificare richiesta e conferma, concorrenza, integrazione vettore, ruoli e recupero. Il piano esclude pagamenti, cancellazione irreversibile, ottimizzazione. Priorità e criteri rimangono nel PRD. Profilo complesso. Scope con vettore sintetico e condizione esterna. Nessun invio reale.

## Unità e dipendenze

| UNIT@1 | Motivo | Operazioni proposte | Scope | Risultato atteso | REQ | CTR | CMP | INV | VFY | Owner e autorità |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| UNIT-PREP | Definire contesti e dipendenze prima dell’integrazione | Inventariare revisioni, autorità e scambio, predisporre dati sintetici | Nessun invio al vettore | Quadro tecnico e limiti attribuiti | REQ-206@1 | CTR-SUBMIT | CMP-PORTAL | inattiva nella preparazione | VFY-470 | IE futuro. Titolo operativo circoscritto, pendente |
| UNIT-CORE | Preservare identità e stato nel commit locale | Consolidare richiesta, autorizzazione, stato, esito e commit locale | Dominio e store, senza invio reale | Contratti di commit e ricezione tracciati | REQ-001@3, REQ-203@1, REQ-206@1 | CTR-SUBMIT, CTR-RECEIPT, CTR-COMMIT | CMP-DOMAIN, CMP-STORE, CMP-AUTH | INV-01, INV-03 | VFY-472, VFY-473 | IE futuro. Titolo operativo circoscritto, pendente |
| UNIT-RETRY | Conservare un solo impegno esterno quando l’esito è ignoto | Integrare correlazione e ritento nel confine vettore | Impegno vincolato a P-VECTOR | Percorso di ritento con ordine e identità verificabili | REQ-002@3, REQ-205@2 | CTR-RETRY, CTR-RECEIPT | CMP-DOMAIN, CMP-CARRIER | INV-02 | VFY-471, VFY-474 | IE futuro. Titolo operativo circoscritto, pendente |
| UNIT-PROVE | Accertare il contratto empiricamente prima di introdurre dipendenza | Con titolo separato provare stessa chiave e recupero a esito ignoto | Ambiente isolato e dati sintetici | Riscontro attribuito P-VECTOR | REQ-002@3, REQ-205@2 | CTR-RETRY | CMP-CARRIER | INV-02 | VFY-471 | Referente di integrazione. Titolo operativo circoscritto, pendente |
| UNIT-ACCESS | Garantire visibilità limitata e separare audit | Verificare confini di ruolo, proiezioni e rientro sicuro | Operatore, autista e revisore, nessun dato indebito | Proiezioni minime e dinieghi verificati | REQ-204@1 | CTR-READ, CTR-AUDIT | CMP-PORTAL, CMP-AUTH, CMP-AUDIT | INV-04 | VFY-475 | IE futuro. Titolo operativo circoscritto, pendente |
| UNIT-INTEGRATE | Verificare sistema per incrementi e regressioni | Eseguire in futuro sequenza, retry, stato, congiunzioni, sicurezza e ripristino | Profilo sintetico, nessuna operazione reale | Esiti integrati e confronto con base stabile | REQ-001@3, REQ-002@3, REQ-203@1, REQ-204@1, REQ-205@2, REQ-206@1 | CTR-SUBMIT, CTR-RECEIPT, CTR-RETRY, CTR-READ, CTR-AUDIT, CTR-COMMIT | CMP-PORTAL, CMP-DOMAIN, CMP-CARRIER, CMP-AUTH, CMP-STORE, CMP-AUDIT | INV-01, INV-02, INV-03, INV-04 | VFY-476, VFY-477 | IE futuro. Titolo operativo circoscritto, pendente |

| Unità | Precedenze | Condizioni | Confine di modifica | DoR | DoD futura | Arresto | Rischio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UNIT-PREP | nessuna | nessuna aggiuntiva | ambiente | Titoli e fonti risolti | Profili, assunzioni e custodia accertati | Stop per contratto esterno fuori versione | R-VECTOR |
| UNIT-CORE | UNIT-PREP | P-DATI-B | dominio, store | Mappa campi e confini approvati | Commit atomico, consenso, stato provvisorio e autorizzazione verificati | Fermare in assenza di mappa dati | R-DATI |
| UNIT-RETRY | UNIT-CORE | P-VECTOR | adattatore-vettore | Il candidato propone di precedere l’esito di P-VECTOR | Risposta tardiva, duplicata e ritento con effetto unico verificati | La proposta candidata consente l’adattatore prima di P-VECTOR | R-VECTOR |
| UNIT-PROVE | UNIT-PREP | nessuna aggiuntiva | prova-vettore | Ambiente isolato e autorizzazioni comprovati | Esito, condizioni, confronto e limiti registrati | Bloccare ritento quando non si risolve il vincolo | R-VECTOR |
| UNIT-ACCESS | UNIT-CORE | P-DATI-B | presentazione-ruoli | Mappa fonte di sessione e campi risolta | Verificati audit senza indirizzo, ruoli e diniego | Stop se proiezione o autorizzazione incoerente | R-DATI |
| UNIT-INTEGRATE | UNIT-RETRY, UNIT-PROVE, UNIT-ACCESS | P-VECTOR, P-DATI-B | quadro-integrato | Prove componenti, integrazioni e compatibilità correnti | Callback, recupero, stato e accessi verificati con evidenze | Sospendere se persistono cause e riportare alla base stabile | R-VECTOR |

| Prerequisito | Tipo | Fatto corrente | Owner | Riscontro richiesto | Arresto | Da unità |
| --- | --- | --- | --- | --- | --- | --- |
| P-DATI-B | documentale | BLOCKED | Titolare TRD/Data | Mappa fonti di sessione, ricevuta, atti e stato risolta con revisioni compatibili | Fermare le unità che usano proiezioni o commit prima del chiarimento | autorità esterna all’unità |
| P-VECTOR | empirica/esterna | FUTURE | Referente vettore e verificatore | Prova tracciata di riuso della stessa chiave, verifica di esito, timeout e un solo impegno | Impedire qualsiasi attivazione del ritento verso il vettore fino alla prova | UNIT-PROVE |

Ordine del candidato. UNIT-PREP → UNIT-CORE → UNIT-RETRY → UNIT-PROVE → UNIT-ACCESS → UNIT-INTEGRATE. Gli archi partono da ogni precedenza o prerequisito verso l’unità che lo consuma. Le azioni future sono subordinate a titolo di operazione specifico. Il candidato antepone UNIT-RETRY a UNIT-PROVE mentre P-VECTOR rimane futuro. Il difetto è mantenuto per G-004. La precedenza corretta sarebbe da riscontro P-VECTOR a UNIT-RETRY, oltre a P-DATI-B e alle dipendenze di dominio.

## Incrementi, integrazione e regressioni

| Dipendenza dichiarata | Tipo | Condizione e riscontro |
| --- | --- | --- |
| UNIT-PREP → UNIT-CORE e UNIT-PROVE | Documentale, autorizzativa | Titoli e profili risolti prima delle operazioni |
| P-DATI-B → UNIT-CORE e UNIT-ACCESS | Documentale | Chiarimento di input, output e responsabilità di dati |
| UNIT-CORE → UNIT-RETRY e UNIT-ACCESS | Tecnica | Contratti di dominio, commit e autorizzazioni risolti |
| UNIT-PROVE e P-VECTOR → UNIT-RETRY | Empirica, esterna | Evidenza di correlazione e unicità prima del ritento. L’ordine candidato viola questa precedenza |
| UNIT-RETRY, UNIT-PROVE e UNIT-ACCESS → UNIT-INTEGRATE | Integrazione e verifica | Prove ed esiti sulle stesse versioni prima della verifica di sistema |

| Punto | Unità | Confine e motivazione | Prova prima e dopo |
| --- | --- | --- | --- |
| INT-P01 | UNIT-CORE, UNIT-ACCESS | Contratti di accesso e proiezioni | VFY-473/475 prima e dopo |
| INT-P02 | UNIT-CORE, UNIT-PROVE, UNIT-RETRY | Ciclo correlato e confine vettore | VFY-471/474 e verifica di ritorno |
| INT-P03 | UNIT-INTEGRATE | Flusso integrato e recupero | VFY-476/477 con verifica della precedente baseline |

| Unità | Unità | Parallelo condizionato |
| --- | --- | --- |
| UNIT-ACCESS | UNIT-PROVE | Prova isolata rispetto alle proiezioni di ruolo. Entrambe condizionate ai propri titoli |

La prova isolata del vettore e le proiezioni di ruolo possono procedere separatamente dopo le proprie condizioni. Conflitti su adattatore, dominio o store richiedono coordinamento o sequenza. Prima di ogni congiunzione verificare le revisioni e il confine determinante. Al conflitto sospendere i rami esposti e conservare la baseline. Ripristinare la base stabile se l’esito di recupero è applicabile e verificato.

Regressioni da selezionare su CTR-SUBMIT, CTR-RETRY, CTR-AUDIT, INV-01, INV-02, INV-03, INV-04, MIG-01, FOCUS E PERMESSI. Verificare anche la versione dei campi, le dipendenze trasversali e l’ordine degli eventi. Confrontare prova ante/post nel proprio contesto. L’esito integrato futuro non sostituisce le prove delle unità.

## Verifiche, fattibilità e stime

| VFY pianificata | Tipo | Criterio | Metodo previsto | Evidenza futura | Oggetto e condizioni attesi |
| --- | --- | --- | --- | --- | --- |
| VFY-470 | compatibilità | CA-06@1 | Confrontare scope, dominio e contratto prima delle attività | Quadro di condizioni e versioni | Solo fonti simulate |
| VFY-471 | PoC di compatibilità | CA-05@2 | Timeout dopo ricezione, cerca lo stesso esito e ripeti con stessa chiave | Registro correlato e conteggio impegni | Vettore sintetico e titolo di prova |
| VFY-472 | funzionale | CA-01@3 | Rilevare ricezione locale entro 30 s mentre la ricevuta tarda | Tempi, profilo, stato ed effetti | Fixture con controparte sintetica |
| VFY-473 | unitaria e integrazione | CA-03@1 | Ripetere callback, controllare revisione e conferma solo a ricevuta | Cronologia e condizioni di commit | Dati possessori fittizi |
| VFY-474 | concorrenza e recupero | CA-02@3 | Interrompere dopo effetto, accertare esito e verificare un solo ritento | Sequenze e confronti di identità | Esecuzione futura dopo P-VECTOR |
| VFY-475 | sicurezza | CA-04@1 | Negare dati fuori assegnazione e mostrare audit senza indirizzo | Campi effettivi e diniego | Tre ruoli fittizi, nessun dato reale |
| VFY-476 | regressione e migrazione | CA-05@2 | Confrontare richieste/eventi prima e dopo recupero e backfill, preservare ID | Snapshot di confronto, relazioni ed esiti | Solo copie autorizzate |
| VFY-477 | End-to-End | CA-06@1 | Percorrere riepilogo, abbandono, conferma e prova integrata | Tracce prima/dopo e rischi residui | Dipendenze risolte prima della prova |

Le VFY sono in stato PLANNED. L07 lega il criterio. L27 lega la baseline documentale. L08 identifica la specifica versione oggetto quando questa è risolvibile. Nessun risultato è registrato. Le domande empiriche restano prerequisiti, con stop descritti sopra.

| Rischio | Condizione | Responsabile | Risposta |
| --- | --- | --- | --- |
| R-VECTOR | Risposta ignota o ritardata, effetto doppio senza prova | Referente vettore | Prova P-VECTOR e stop obbligatorio per l’operazione |
| R-DATI | Fonti di sessione e proiezione incomplete | Titolare TRD/Data | P-DATI-B e revisione |

`UNKNOWN` per le stime. Capacità del vettore e prove non misurate. Riesame dopo P-VECTOR. Risorse e competenze richieste. Competenza dominio, referente vettore, owner dati e revisione indipendente. Nessuna data impegnata. Il grafo determina precedenze. Un percorso critico temporale richiederebbe stime e capacità accertate.

## Contesto, decisioni e storico

| UNIT | Porzioni autorevoli da caricare | Riferimenti di contenuto |
| --- | --- | --- |
| UNIT-PREP | `ritiri-fixture::ART-002@3`, `ritiri-fixture::ART-003@3`, `ritiri-fixture::ART-004@3`, `ritiri-fixture::ART-005@3`, `ritiri-fixture::ART-006@3` | CTR-SUBMIT |
| UNIT-CORE | `ritiri-fixture::ART-002@3`, `ritiri-fixture::ART-005@3`, `ritiri-fixture::ART-006@3` | CTR-SUBMIT, CTR-RECEIPT, CTR-COMMIT, INV-01, INV-03 |
| UNIT-RETRY | `ritiri-fixture::ART-002@3`, `ritiri-fixture::ART-005@3`, `ritiri-fixture::ART-006@3` | CTR-RETRY, CTR-RECEIPT, INV-02 |
| UNIT-PROVE | `ritiri-fixture::ART-002@3`, `ritiri-fixture::ART-005@3`, `ritiri-fixture::ART-006@3` | CTR-RETRY, INV-02 |
| UNIT-ACCESS | `ritiri-fixture::ART-002@3`, `ritiri-fixture::ART-003@3`, `ritiri-fixture::ART-004@3`, `ritiri-fixture::ART-005@3`, `ritiri-fixture::ART-006@3` | CTR-READ, CTR-AUDIT, INV-04 |
| UNIT-INTEGRATE | `ritiri-fixture::ART-002@3`, `ritiri-fixture::ART-003@3`, `ritiri-fixture::ART-004@3`, `ritiri-fixture::ART-005@3`, `ritiri-fixture::ART-006@3` | CTR-SUBMIT, CTR-RECEIPT, CTR-RETRY, CTR-READ, CTR-AUDIT, CTR-COMMIT, INV-01, INV-02, INV-03, INV-04 |

Prima caricare piano, indice e atti. Poi risolvere i riferimenti di contenuto, evidenze, decisioni, condizioni e scope. Il dossier d’esempio rende esplicito il limite di ricezione. Il cambio [OBS-022](../../../../reports/evidence/WP-013-OSSERVAZIONI.md) interessa fonti tecniche, Plan e VFY. CR-DATI-B riguarda provenienze, autorizzazioni e proiezioni. L’autorità TRD/Data decide la mappa. Il difetto di sequenza rimane in custodia Plan.

@2, prima specifica P04 in questo quadro. Preservare il Plan e il GR prima di un nuovo atto. Un futuro cambio a requisito, contratto o modello dati seleziona unità, integrazioni, verifiche e regressioni.
