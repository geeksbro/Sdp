# Turni — revisioni illustrative A3 e percorso positivo

Tutti i mandati, atti umani, riscontri di prodotto e persone citati in questo dossier sono **simulati**. I riscontri sono ispezioni di specifiche. Resta futura qualsiasi prova su iOS. Gli esempi storici conservano le proprie versioni e valutazioni.

## Indice delle versioni e delibere

`turni-fixture::BASE-A3@1` fissa le sette versioni correnti qui identificate, la Foundation 0.1.0 e le adozioni DEC-060, DEC-066, DEC-071, DEC-076 e DEC-081. Ogni nuova istanza ha perimetro di definizione, ruoli e giudizi designati separatamente. L’assegnazione ASG-A3-RCV dà sola lettura e segnalazione sul fascicolo.

| Passaggio | Ingresso e oggetto esatto | Titolo simulato e storia |
| --- | --- | --- |
| P00 | Idea SRC-A, Vision `turni::ART-VISION@r1` | MAN-A, GR-A-001, REV-A-001, APP-A-001 e chiusura E6. [Dossier P00](../../../protocols/p00/examples/A-TURNI.md) |
| Ponte P00/P01 | `turni-fixture::ART-001@1` è il riferimento di catalogo all’estratto illustrativo, risolto a `turni::ART-VISION@r1` tramite ALIAS-A1 | Estratto e documento hanno identità diverse. ALIAS-A1, atto simulato del custode anteriore a MAN-001@1, fissa entrambi, obiettivo personale/offline e APP-A-001 come prova della Vision. APP-101 è l’iscrizione nel registro derivato, priva di potere autonomo. [Contesto](../../../artifacts/examples/CASO-A-TURNI.md) |
| P01 | Vision r1 → PRD `turni-fixture::ART-002@2` | MAN-001@1, G-001 e approvazione simulata del PRD. Criteri CA-01@2 e CA-02/03/04/05@1. [Dossier](../../../artifacts/prd/examples/CASO-A-TURNI.md) |
| P02 | PRD @2 → Flow `turni-fixture::ART-003@2` e DS `turni-fixture::ART-004@2` | MAN-011@1, G-002 e adozione simulata della coppia @2 tramite APP-201. ST-LIST rappresenta la precedente lettura. Usa la precisazione temporale qui sotto quando si attraversa INT-EMPTY. [Dossier](../../../artifacts/experience/examples/turni/ESECUZIONE.md) |
| P03 precedente | TRD/Data @2 | Il [GR storico](../../../artifacts/architecture/examples/turni/ESECUZIONE.md) è preservato. I riferimenti incompleti rilevati in WP-013 e il chiarimento temporale impongono riesame prima del riuso nella catena integrata. |
| P03 nuova revisione | TRD `turni-fixture::ART-005@3` e Data `turni-fixture::ART-006@3`, sezioni sotto. Le righe di @2 restanti valgono per rinvio, con conferma esplicita di compatibilità nella simulazione | MAN-A3-ARCH per il delta CH-A3, G-003-A3, REV-A3-ARCH, SNAP-A3-ARCH e APP-A3-ARCH adottano la coppia @3. [Mappa interfacce](WP-014-E2E.md) |
| P04 precedente | Plan @2 | Il [GR storico](../../../artifacts/planning/examples/turni/ESECUZIONE.md) approva un piano condizionato. P-DATI-A e P-COMMIT-A restavano aperti. |
| P04 nuova revisione | Plan `turni-fixture::ART-007@3`, sezione sotto | MAN-A3-PLAN, G-004-A3, REV-A3-PLAN, SNAP-A3-PLAN e APP-A3-PLAN adottano il piano @3. I titoli riguardano il piano, il giudizio e la sua adozione. |

Il ponte ALIAS-A1 risolve la discontinuità tra namespace senza trasferire esiti tra versioni. Il limite di 8 s proviene da CA-01@2 del PRD, osservabile nelle dieci selezioni del profilo dichiarato. Le verifiche di prodotto sono PLANNED con L07 da ciascun criterio e L27 dalle revisioni documentali necessarie. Le ispezioni eseguite qui fissano la revisione realmente osservata con L08.

## Data Architecture @3

Eredita il [modello e le regole @2](../../../artifacts/architecture/examples/turni/DATA.md). Tutti i campi persistenti restano identici. Le seguenti precisazioni spettano alla custodia Data.

| Identità | Fonte e semantica |
| --- | --- |
| ENT-TURNO.id/day/start/end/note/rev | Identità generata; giorno civile locale del record; orari conferiti in minuti; nota del record anche esplicitamente assente; revisione dell’autorità di commit. Il record intero è l’insieme dei sei campi. |
| ENT-LETTURA.contesto/esito | Contesto volatile di una selezione attiva, custode UI, e risultato del dominio riferito a quell’identità. Un riferimento discordante è tardivo per il consumo, anche se il valore è valido per la richiesta precedente. |
| INPUT-ESITO-PRECEDENTE | Riscontro del confine di commit oppure interruzione esplicitamente osservata in precedenza. Fonte volatile del custode store per il confronto e per il piano di prova. L’ultima revisione confermata ricostruibile proviene dallo snapshot dello store, con recupero conservativo in caso di incertezza. Nessuna colonna aggiuntiva. |
| INV-01/02/03 | Identità e nota stabili, intervallo nello stesso giorno, lettura dell’ultima versione intera applicabile. Titolarità e applicatori @2 invariati. |

## TRD @3

Eredita i componenti, i vincoli e le decisioni [@2](../../../artifacts/architecture/examples/turni/TRD.md). Specifica la mappa completa dei quattro contratti.

| Contratto | Input e campo di controllo | Effetti e output |
| --- | --- | --- |
| CTR-READ | ENT-TURNO.id in selezione, ENT-LETTURA.contesto e ENT-LETTURA.esito dal dominio. Confronta il contesto prima di accedere alla proiezione corrente. | ENT-TURNO.id/day/start/end/note se il record è valido e pertinente. In esito incompleto, errore, assenza o riposo il valore attribuito di ENT-LETTURA.esito decide il ramo. Nessuna scrittura. |
| CTR-EMPTY | ST-LIST e riepilogo precedente sono riferimento volatile di Flow, ENT-LETTURA.contesto e ENT-LETTURA.esito sono dati della nuova lettura. | Solo un esito certamente vuoto e pertinente porta a ST-EMPTY. Cambia la vista, conserva il record e distingue riposo, incompleto e errore. |
| CTR-EDIT | ENT-TURNO.id/day/rev letti dallo store prima del commit, start/end proposti e note dal record. Intervallo nello stesso giorno e revisione uguale. | Scrive start/end/rev in un commit intero, conserva id/day/note e conferma solo dopo riscontro. Rev discordante, giorno cambiato, orario inverso o guasto lasciano l’ultimo intero. |
| CTR-RECOVER | Riapertura, autorizzazione locale, INPUT-ESITO-PRECEDENTE e ENT-TURNO.rev catturata al confine del commit. | Rende disponibile ENT-TURNO.id/day/start/end/note/rev dell’ultima versione intera. Prima del commit resta quella precedente, dopo un commit confermato quella corrente. Errore leggibile, nessuna scrittura derivata. |

Non si riutilizza il GR @2 per adottare @3. La matrice dei quattro contratti, gli esempi temporali e il controllo del perimetro documentano G-003-A3; il riscontro tecnico P-COMMIT-A resta futuro. D1 basi e mandate esatti, D2 allineamento e vincoli conservati, D3 scenario nominale e guasto risolti nella mappa, D4 fonti e prove attribuite. Il ramo di cambio è attivo. Il riesame conserva le motivazioni e le premesse già valide del profilo iOS. La simulazione non contiene risultati misurati sul dispositivo.

## Implementation Plan @3

Eredita [unità, grafo, rischi, ordine e prove @2](../../../artifacts/planning/examples/turni/PLAN.md), ricollegati a TRD/Data @3 con L27. Riesame esplicito CH-A3 su UNIT-STORE/READ/EDIT/INTEGRATE, e retroverifica del contesto UNIT-PREP/POC. P-DATI-A è **risolto nel dossier simulato** da G-003-A3 e APP-A3-ARCH. TI02 registra il rimedio alla sola causa con riferimenti allo storico; nessuna ripresa operativa, perché P-COMMIT-A rimane irrisolto e manca il mandato operativo di ogni unità.

| Unità e dipendenze @3 | Stato documentale | Riscontri futuri |
| --- | --- | --- |
| UNIT-PREP | READY sui dati documentali. Autorità operativa pendente. | Compatibilità del profilo VFY-470 secondo CA-05@1. |
| UNIT-POC ← PREP | CONDITIONAL alla disponibilità dell’ambiente e alla preparazione. | VFY-471 con arresti e record fittizi. Titolo di PoC distinto. |
| UNIT-STORE ← POC | BLOCKED dal riscontro empirico P-COMMIT-A. | VFY-472/473, stesso giorno e ultimo intero, tutti i campi. |
| UNIT-READ ← STORE | BLOCKED dalla precedenza e dalla prova empirica. | VFY-474/475, contesti, riposo/errore/assenza e completezza del record. |
| UNIT-EDIT ← STORE | BLOCKED dalla precedenza e dalla prova empirica. | VFY-473/475, rev concorrente, nota assente e atomicità prima/dopo. |
| UNIT-INTEGRATE ← READ, EDIT | BLOCKED da entrambe le slice. | VFY-475/476/477, prove d’accessibilità, offline, profilo PRD. |

I controlli G-004-A3 ispezionano basi, scope, unità, ordine, separazione DoR/mandato, confini, regressioni, attestazioni e passaggio dati. Il ramo CHK-24 è attivo, con mappa CH-A3, revisione e nuove relazioni. La conclusione favorevole riguarda l’adeguatezza del piano condizionato. L07/L27 mantengono le prove in PLANNED. Il contatore di risultati storici rimane append-only.

## Walkthrough temporale

| Precedente | Evento | Rivalutazione | Effetto | Risultante |
| --- | --- | --- | --- | --- |
| ST-LIST contiene l’ultimo elenco coerente, richiesta R2 pendente | Arriva risultato vuoto per R1 | Contesto R1 diverso da R2 | Ignora l’effetto della risposta; tiene la precedente vista | ST-LIST con R2 pendente |
| ST-LIST da lettura precedente, R2 attiva | R2 conclude vuoto certo | Pertinenza, completezza e assenza accertate | CTR-EMPTY e INT-EMPTY presentano assenza e rientro, nessuna scrittura | ST-EMPTY |
| ST-LIST, R2 attiva | R2 restituisce un record senza end | Dato incompleto | Segnala incompleto e mantiene il contesto precedente | Rientro a elenco con indicazione, non ST-EMPTY |
| ST-LIST, R2 attiva | R2 attesta riposo esplicito | Riscontro distinto da assenza | Mostra riposo | Dettaglio riposo |
| ST-LIST, R2 attiva | R2 restituisce errore | Assenza non dimostrata | Rientro conservativo con errore | ST-LIST con errore |
| ST-LIST, R2 attiva | R2 restituisce record intero di un turno | Contesto, presenza e proiezione coerenti | Mostra data, intervallo e nota | Dettaglio turno |

Qui ST-LIST può precedere una lettura che dimostra vuoto. La nuova lettura non rende simultanei «elenco precedente popolato» e «nuovo elenco vuoto». Le eccezioni alimentano VFY-474 come casi futuri, senza risultati di prodotto.
