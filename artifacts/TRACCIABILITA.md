# Tracciabilità trasversale con ETS

La catena leggibile va da Vision e obiettivi a requisiti, comportamenti e componenti, poi a decisioni tecniche, modelli dei dati, unità e verifiche secondo applicabilità. Un requisito può richiedere vari comportamenti, un componente può essere riusato da più percorsi e una verifica può coprire più criteri. Il percorso è un grafo. [Identificazione ETS](../evidence/IDENTIFICATION.md) · [Tipi di relazione ETS](../evidence/RELATIONS.md)

| Passaggio | Rappresentazione e responsabilità |
| --- | --- |
| Vision → obiettivo → requisito | La versione della Vision fissa l’obiettivo. La sezione o l’atto utilizzato si risolve come SOURCE con chiave propria e riferimento alla revisione. L01 collega SOURCE al REQUIREMENT PRD. Il PRD collega il criterio con L02 |
| Requisito → comportamento e schermate | Il Flow registra ID locali stabili per comportamento, stato, percorso o schermata, con requisiti/criteri citati esattamente. L27 da PRD a Flow rappresenta la dipendenza tra versioni. La schermata riferisce lo stato o l’azione che la giustifica |
| Comportamento → componenti e token | Flow o mapping espone il punto di utilizzo, l’ID di variante DS, lo stato e il riferimento esatto. Il DS conserva responsabilità su rappresentazione. L27 da Flow a DS se il DS consuma il contratto di interazione. Una dipendenza da una versione DS già fissata può operare anche in senso inverso quando è il Flow a consumarne il contratto |
| Comportamento → decisioni tecniche e dati | TRD e Data Architecture citano requisito, comportamento o condizione pertinente nel contesto di una versione. Una decisione vera usa DECISION e ha base SNAPSHOT via L15. Le versioni che la consumano riferiscono l’atto e la prova. L27 riguarda dipendenze tra versioni, ad esempio TRD→Data |
| Artefatti → unità | Il piano registra ID locali per unità pianificate, obiettivi o motivazione e riferimenti esatti a requisiti, fatti e precedenti. L03 e L04 si usano per lavoro attuativo realmente individuato e coperto, L05 per versione effettivamente prodotta. Una proposta in piano non crea IMPLEMENTATION autorizzata |
| Verifiche → prove e decisione | L07 da criterio e L08 da versione convergono sulla verifica. L09 acquisisce EV, L10 e L11 fondano RESULT. L13 collega GR. L14 fissa fonti, versioni, esiti, atti e giudizi già disponibili. L15 lega la decisione al quadro precedente. L21 e L22 conservano le versioni degli atti. L17 e L18 sostengono modifiche e storia |

Le citazioni d’elemento in una versione sono riferimenti documentali, con ancora o ID, motivo, perimetro e provenienza. Un componente, un comportamento, un’entità o un’unità pianificata non diventa automaticamente una classe di nodo ETS. Si può ancorare un record ETS esistente quando ha la semantica dichiarata, per esempio `REQUIREMENT`, `CRITERION`, `DECISION`, `ARTIFACT_VERSION`, `VERIFICATION`. Le relazioni ETS restano tipizzate dagli estremi originali. Un cambio ancora discusso si registra come proposta o CHANGE in base alla sua natura. Non si riusa L18 per indicare ogni impatto o riferimento.

## Controlli delle lacune

| Lacuna cercata | Percorso di controllo |
| --- | --- |
| Requisito senza comportamento pertinente | Partire dal requisito e confrontare la sua applicabilità. Cercare almeno un ID Flow collegato se il comportamento è richiesto |
| Schermata senza motivazione o funzionalità senza requisito | Partire dallo stato/azione o funzionalità del Flow e risalire a comportamento, esigenza e requisito. Motivi speciali si registrano nella fonte competente |
| Componente senza utilizzo giustificato | Percorrere Flow e usi autorizzati. Un riuso previsto o un componente comune può avere motivazione documentata e un diverso ambito, senza fingere uso effettivo |
| Entità senza responsabilità | Cercare owner e finalità nel modello, quindi accessi, vincoli e contratto pertinenti |
| Decisione tecnica priva di fondamento | Risalire alla versione, al quadro L15 e alle premesse L14. Un riferimento editoriale alla decisione non supplisce al quadro |
| Unità senza requisito o motivazione | Risalire dall’unità di piano a criterio/requisito o motivo autorizzato, ad esempio migrazione. Tenere distinta la futura autorità operativa |
| Requisito senza verifica | Seguire L02/L07, distinguere piano, verifica eseguita e risultati disponibili. La dichiarazione pronta richiede prova pertinente |
| Versione obsoleta | Risolvere chiave, versione e ambito. Confrontare snapshot e Baseline applicabile, valutare L17/L27 e atti di invalidazione. La storia resta leggibile |

Leggere anche a ritroso da decisione, unità o prova fino alla fonte di requisito e Vision. Documentare i casi in cui un arco o un controllo non è pertinente, con ragione e autorità. Un controllo strutturale accerta presenza, forma, cardinalità e risoluzione nel modello. La pertinenza delle prove e la coerenza del contenuto richiedono valutazione documentale.
