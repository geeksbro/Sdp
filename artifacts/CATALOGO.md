# Catalogo degli artefatti e fonti autorevoli

Ogni tipo governa un insieme di informazioni. Le altre viste citano versione, sezione e scopo. Quando una proiezione è utile, registra anche il metodo o la trasformazione e la data di estrazione. Identità divergenti o conflitto di significato si riportano alla fonte responsabile. L’ultima modifica e la copia più visibile non conferiscono precedenza. [Standard comune](STANDARD.md) · [Modifiche](DIPENDENZE.md)

## Catalogo

| Artefatto | Contenuti e confini | Controllo indicativo |
| --- | --- | --- |
| Product Vision | P00 governa problema, destinatari, missione, promessa, valore, principi e confini iniziali. PRD riprende quella direzione con obiettivi misurabili e requisiti. Il contenuto P00 non viene duplicato | Risalire all’oggetto e alla versione approvati secondo P00 e G-000 |
| PRD | Risultati attesi, priorità, vincoli e criteri di accettazione. Requisito funzionale indica capacità o risposta. Requisito non funzionale indica qualità osservabile con carico, soglia o condizioni. Un vincolo limita spazio di soluzione, indicandone fonte e autorità. Le soluzioni ingegneristiche stanno nel TRD | Seguire obiettivo→requisito→criterio con ambito e priorità motivati |
| Application Flow | Comportamenti, eventi, condizioni, stati, navigazione, interazioni, percorsi ordinari, alternativi e di errore. Possono esserci transizioni senza UI e stati di attesa o ripresa. Schermate grafiche sono una vista del comportamento | Leggere condizioni, esiti e recupero sullo stesso flusso. Collegare un requisito quando applicabile |
| Design System | Principi visivi, token, componenti, varianti, tipografia, colori, spaziatura, iconografia, motion, accessibilità e composizione se applicabili. Le regole di rendering e le semantiche dei componenti sono verificabili. Un mockup può illustrare la combinazione | Risalire da token e variante a uso motivato, stati e prove. Il design visuale mantiene i criteri di prodotto citati |
| TRD | Confini e contratti tecnici, requisiti tecnici derivati, vincoli, componenti architetturali, tecnologie, integrazioni, sicurezza, prestazioni e decisioni ingegneristiche. Esplicita adattatori, dipendenze esterne e condizioni | Confrontare decisioni con i criteri PRD e i contratti interessati. Segnalare incompatibilità come proposta di cambio della fonte |
| Data Architecture | Entità, identità, relazioni, attributi, ownership, flussi, trasformazioni, persistenza, integrità, retention e migrazioni se applicabili. L’architettura tecnica della piattaforma resta nel TRD | Collegare entità a responsabilità, finalità e vincoli pertinenti. Controllare il confine fra identità, relazione, archiviazione e ciclo di vita |
| Implementation Plan | Unità di lavoro, dipendenze, sequenza, milestone, verifiche, completamento e integrazione. Riporta versioni e assunzioni, readiness e attività pianificate. L’autorizzazione di ogni unità resta nel mandato applicabile | Ogni unità ha requisito o motivazione verificabile, predecessori, esito atteso e prove pianificate |

## Matrice delle responsabilità informative

| Informazione | Fonte autorevole | Riferimento o vista derivata |
| --- | --- | --- |
| Identità del prodotto, destinatari, missione e perimetro di valore | Vision P00 | Intestazioni e indici provengono dalla versione Vision |
| Obiettivi di prodotto e misura | Vision per finalità, PRD per obiettivo operativo, indicatori e soglie | Flow, TRD e piano citano gli ID pertinenti. Ogni soglia deriva dal campo PRD applicabile |
| Requisiti, priorità, vincoli di prodotto e criteri di accettazione | PRD per classi funzionali, non funzionali e vincoli | Verifiche ETS citano il criterio. Flow, DS, TRD, Data e piano citano il requisito senza rideterminarlo |
| Comportamenti, stati, azioni, percorsi, navigazione e recupero | Application Flow | Diagrammi e mockup sono proiezioni. Il piano riferisce la versione dei percorsi |
| Regole visive, composizione e motion | Design System | Flow e mockup citano varianti e fallback. Motion si applica alle superfici pertinenti |
| Componenti di interfaccia, varianti e design token | Design System | Mapping Flow indica posizionamento e stato. Implementazione e librerie referenziano il token/versione senza introdurre una seconda definizione |
| Accessibilità | PRD per risultato verificabile, Flow per interazione e recupero, DS per comportamento presentazionale del componente | TRD e piano citano risultati e controlli. In caso di conflitto il responsabile apre un cambio sulla fonte titolare |
| Architettura tecnica, vincoli e contratti di integrazione | TRD | Flow consuma capacità/limiti esposti, Data consuma contratti tecnici pertinenti, piano riporta dipendenze operative |
| Modello e semantica dei dati, identità e integrità | Data Architecture | TRD cita le entità e le interfacce applicabili. PRD mantiene bisogni, vincoli e criteri |
| Persistenza, retention, flussi di dati e migrazioni | Data Architecture per regole e mapping, TRD per piattaforma e contratti di integrazione | Piano contiene sequenza e verifica riferita alla migrazione, con criteri e sistemi di provenienza versionati |
| Sicurezza | PRD per requisiti e criteri, TRD per controlli/architettura, Data Architecture per classificazione, ciclo di vita e vincoli delle informazioni, Flow per esperienza e recupero su azione negata | Le soglie e le responsabilità rimangono nella rispettiva fonte. I record di prova citano tutte le versioni pertinenti |
| Prestazioni | PRD per soglia osservabile di prodotto e carico, TRD per budget sottosistemi, Data Architecture per regole di consistenza che incidono sulla misura | Il piano collega test e contesto. Una misurazione è un’evidenza ETS, non modifica una soglia |
| Dipendenze di implementazione, milestone e strategia di integrazione | Implementation Plan per ordine operativo previsto | TRD mantiene le dipendenze tecniche semantiche. La baseline fissa versioni. Il mandato autorizza l’operazione concreta |

Una schermata, un mockup e una tabella di export possono essere reperti utili. Il nome del file non stabilisce la responsabilità. Per controllare duplicazioni, confrontare chiave informativa, ambito e versioni. Due copie concordanti possono essere mantenute come proiezioni attribuite. Due definizioni concorrenti di una stessa informazione generano un rilievo e il giudizio sulle parti dipendenti attende la risoluzione.
