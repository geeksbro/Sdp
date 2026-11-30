# Glossario tecnico e identità

Usare [ETS](../../evidence/IDENTIFICATION.md) per chiavi e revisioni, [WP-009](../STANDARD.md) per titolarità. Gli ID locali sono autonomi quando un oggetto viene verificato, sostituito o citato separatamente. Altrimenti usare attributi o riferimenti nell’oggetto titolare. Una chiave di contenuto rimane riferibile dalla versione ART che la governa.

| Concetto | Significato | Identità e sede |
| --- | --- | --- |
| Architecture | Organizzazione, proprietà e confini tecnici che realizzano requisiti in un contesto | TRD ART@rev, con Data Architecture esatta |
| Architecture Principle | Criterio orientativo per valutare scelte, motivato dal contesto | Sezione o ID se richiamato da più scelte |
| Architecture Decision | Scelta attribuita, con quadro, vincoli e autorità | DECISION ETS, con L15 da SNAPSHOT |
| Technical Requirement | Obbligo tecnico derivato o vincolo efficacemente adottato per ottenere un risultato di prodotto | Riferimento PRD e ID locale TR se verificato autonomamente |
| Constraint | Limite adottato o esterno con provenienza, autorità e ambito | Fonte versionata risolvibile, distinta dal rispetto dimostrato |
| Component | Unità architetturale titolare di una responsabilità | CMP nel TRD |
| Module | Raggruppamento tecnico coerente. Unità di distribuzione solo se il contesto lo richiede | Campo CMP o ID se collegato indipendentemente |
| Service | Capacità invocabile con contratto di servizio. Può essere interna o remota | ID CMP o ID specifico nella vista pertinente |
| Interface | Punto di comunicazione con operazioni e direzioni di uso | IFC o attributo del contratto |
| Contract | Impegno tra parti, condizioni ed effetti verificabili | CTR versionato nel TRD, rinvia al Flow per effetti di prodotto |
| Dependency | Necessità di una fonte, componente o fornitore in condizioni dichiarate | Relazione locale con verso e ragione, L27 per versioni documentali |
| Boundary | Separazione di responsabilità, distribuzione, fiducia o protezione | Attributo o ID riferibile se attraversato da più contratti |
| Runtime | Ambiente di esecuzione con capacità e limiti | Versione di fonte o voce nelle tecnologie del TRD |
| Execution Environment | Condizioni dichiarate di dispositivo, sistema, rete, runtime, dati e risorse | Profilo versionabile o parte della verifica |
| External System | Sistema esterno alla titolarità con interfacce e autorità proprie | SYS e rinvio al contratto vigente |
| Data Entity | Oggetto con significato, identificazione, responsabilità e relazione nel dominio | ENT in Data Architecture |
| Data Model | Insieme di significati, strutture logiche e invarianti | Versione logica in Data Architecture |
| Repository | Porta di responsabilità per accesso e conservazione, secondo il contratto tecnico | CMP o interfaccia del TRD se rilevante |
| Data Store | Supporto che conserva una categoria di dati con semantica e durata definite | STORE nella Data Architecture, tecnologia scelta nel TRD |
| Migration | Passaggio governato tra versioni di schema o semantica | MIG, versioni, piano, prova e possibili atti |
| Failure Mode | Condizione osservabile di guasto, propagazione, effetto e recupero | ID di rischio/contratto o attributo nel relativo oggetto |
| Technical Risk | Incertezza attribuita per portata, probabilità qualitativa, effetto, rimedio ed esito | RISK ETS se entra nel quadro decisionale |
| Technical Debt | Limite intenzionalmente accettato con costo atteso, responsabile e condizioni di riesame | Riferimento al rischio e alla decisione competente |
| Architecture Decision Record | Rappresentazione dell’unico atto tecnico in ETS, con problema, alternative, criteri, esito e limiti | L’ADR può risiedere nel TRD o in documento autonomo. La chiave DECISION rimane unica |

Una preferenza implementativa offre opzioni. Un’ipotesi conserva condizione, metodo e dubbio. Una decisione implica atto idoneo e perimetro. Una previsione documentata non diventa misura. [Fattibilità](FATTIBILITA.md)
